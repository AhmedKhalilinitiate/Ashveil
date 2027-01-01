"""P2 matched High shadows: diagnostic variants only, no production change."""
import os,sys,json,subprocess,statistics
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path("evidence/p2-shadow-profile");out.mkdir(parents=True,exist_ok=True)
original=Path("realm.js").read_text()
src=original.replace("if(last&&now-last>52&&now-last<1900)slow++","if(false)slow++")
probe="""const glProbe=r.getContext(), gpuExt=glProbe.getExtension('EXT_disjoint_timer_query_webgl2');
window.__gpuCap=!!gpuExt;window.__gpuSamples=[];window.__shadowSamples=[];
let pendingGPU=[], shadowRender=r.shadowMap.render.bind(r.shadowMap);
r.shadowMap.render=(...args)=>{let q=null;
 if(window.__gpuMode&&gpuExt){for(let old of pendingGPU.slice()){if(glProbe.getQueryParameter(old,glProbe.QUERY_RESULT_AVAILABLE)){if(!glProbe.getParameter(gpuExt.GPU_DISJOINT_EXT))window.__gpuSamples.push(glProbe.getQueryParameter(old,glProbe.QUERY_RESULT)/1e6);glProbe.deleteQuery(old);pendingGPU.splice(pendingGPU.indexOf(old),1)}} if(pendingGPU.length<16){q=glProbe.createQuery();glProbe.beginQuery(gpuExt.TIME_ELAPSED_EXT,q)}}
 let a=performance.now(),c=r.info.render.calls,t=r.info.render.triangles;shadowRender(...args);let b=performance.now(); if(q){glProbe.endQuery(gpuExt.TIME_ELAPSED_EXT);pendingGPU.push(q)}
 window.__shadowSamples.push({ms:b-a,calls:r.info.render.calls-c,triangles:r.info.render.triangles-t});
};"""
src=src.replace("r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap","r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap\n"+probe)
src=src.replace(" r.render(scene,cam)"," if(window.__shadowMode==='frozen'){r.shadowMap.autoUpdate=false;r.shadowMap.needsUpdate=!window.__frozenPrimed;window.__frozenPrimed=true} if(window.__shadowMode==='static-only')people.castShadow=false; if(window.__shadowMode==='off'){r.shadowMap.enabled=false} r.render(scene,cam)")
assert src!=original and "__shadowMode==='frozen'" in src
Path("realm.js").write_text(src)
subprocess.run(["node","build.mjs"],check=True)
pages={("standard","high"):out/"diagnostic.html"}
pages[("standard","high")].write_bytes(Path("index.html").read_bytes())
Path("realm.js").write_text(original)
subprocess.run(["node","build.mjs"],check=True)
subprocess.run(["git","diff","--exit-code","--","realm.js","index.html"],check=True)
def stats(v):
    x=sorted(v);return [round(statistics.median(x),2),round(x[max(0,int(.95*len(x)+.999)-1)],2)]
results=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=["--enable-unsafe-swiftshader"])
    for cls,scene,w,h in ((0,"hunt",844,540),(1,"frost",390,844),(0,"salt",844,540),(1,"heat",844,540)):
        for tier in ("high",):
          for repeat in range(2):
            for variant in (["none","frozen","static-only","off"] if repeat==0 else ["off","static-only","frozen","none"]):
                a=b.new_page(viewport={"width":w,"height":h},device_scale_factor=1)
                a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>0;let seedProbe=5273;Math.random=()=>((seedProbe=seedProbe*16807%2147483647)/2147483647)")
                a.goto(pages[("standard",tier)].resolve().as_uri()+"?hero="+("frostweaver" if cls else "knight"))
                a.wait_for_function("Array.from([ground,sprites]).every(x=>x.complete)",polling=100)
                a.evaluate("""({cls,scene,variant,tier})=>{sound=false;start(cls);window.__probe="none";p.l=7;p.hp=life();p.x=cx=scene==='frost'?-110:scene==='heat'?960:scene==='salt'?0:-118;p.y=cy=scene==='frost'?-560:scene==='salt'?1250:-30;world();for(let i=0;i<4;i++){spawn(p.x+Math.cos(i*2.4)*142,p.y+Math.sin(i*2.4)*142,[2,3,5,6][i],i+80);mobs.at(-1).arrival=0}mobs.forEach(m=>m.arrival=0);world=()=>{};draw();if(tier!=="high")engine.economy();draw();if(!view3()||engine.metrics().pixelRatio!==({high:1,balanced:.86,performance:.72}[tier]))throw Error('ratio/renderer');}""",{"cls":cls,"scene":scene,"variant":variant,"tier":tier})
                # Fixed input sequence and fixed game frame timestamps; wall intervals measured separately.
                a.keyboard.down("d")
                times=[];cpu=[];counts=[];trace=[];sh=[]
                a.evaluate("window.__ft=performance.now();window.__shadowMode="+json.dumps(variant)+";window.__shadowSamples=[];window.__gpuMode=false")
                for i in range(45):
                    if i==12:a.keyboard.up("d");a.keyboard.down("w")
                    if i==24:a.keyboard.up("w");a.keyboard.press("q")
                    if i==40:a.keyboard.press(" ")
                    r=a.evaluate("""async()=>{let t=await new Promise(resolve=>realRAF(resolve)), c=performance.now();window.__ft+=16.6666667;frame(window.__ft);return {t,cpu:performance.now()-c,shadow:window.__shadowSamples.at(-1),metrics:engine.metrics(),trace:[p.x,p.y,p.hp,time,mobs.length,cd.slice()]}}""")
                    if i>=20:
                        times.append(r["t"]);cpu.append(r["cpu"]);counts.append(r["metrics"]);trace.append(r["trace"]);sh.append(r["shadow"])
                assert all(x["pixelRatio"]=={"high":1,"balanced":.86,"performance":.72}[tier] for x in counts)
                a.screenshot(path=str(out/f"{cls}-{scene}-{tier}-{repeat}-{variant}.png"))
                cap=a.evaluate("window.__gpuCap");a.evaluate("window.__gpuMode=true");a.evaluate("""async()=>{for(let i=0;i<8;i++){await new Promise(resolve=>realRAF(resolve));window.__ft+=16.6666667;frame(window.__ft)} }""");gpu=a.evaluate("window.__gpuSamples");row=dict(shadow=sh,shadowMs=stats([x["ms"] for x in sh]),shadowCalls=stats([x["calls"] for x in sh]),shadowTriangles=stats([x["triangles"] for x in sh]),gpu=gpu,cap=cap,hero=cls,scene=scene,tier=tier,repeat=repeat,variant=variant,frame=stats([y-x for x,y in zip(times,times[1:])]),cpu=stats(cpu),calls=stats([x["calls"] for x in counts]),triangles=stats([x["triangles"] for x in counts]),trace=trace)
                results.append(row);print({k:v for k,v in row.items() if k not in ("trace","shadow")},flush=True)
                a.close()
    b.close()
from PIL import Image,ImageChops,ImageStat
(out/"results.json").write_text(json.dumps(results,indent=2))
for hero,scene,tier in {(r["hero"],r["scene"],r["tier"]) for r in results}:
    g=[r for r in results if r["hero"]==hero and r["scene"]==scene and r["tier"]==tier]
    for repeat in range(2):
        s=[r for r in g if r["repeat"]==repeat];baseline=next(r for r in s if r["variant"]=="none")
        for r in s:
            base=Image.open(out/f"{hero}-{scene}-{tier}-{repeat}-none.png").convert("RGB");cand=Image.open(out/f"{hero}-{scene}-{tier}-{repeat}-{r['variant']}.png").convert("RGB")
            diff=ImageChops.difference(base,cand);changed=sum(any(px) for px in diff.getdata());mean=sum(ImageStat.Stat(diff).mean)/3
            assert r["trace"]==baseline["trace"];print("parity",hero,scene,tier,repeat,r["variant"],r["trace"]==baseline["trace"],"pixel_delta",changed,"mean_abs",round(mean,4),flush=True)
