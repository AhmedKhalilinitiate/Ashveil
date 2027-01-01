"""P2 controlled WebGL attribution; temporary diagnostic variants, not feature patches."""
import os,sys,json,subprocess,statistics
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path("evidence/p2-webgl-profile");out.mkdir(parents=True,exist_ok=True)
root=Path.cwd(); original=Path("realm.js").read_text()
# Force a common *existing* economy tier and inject only diagnostic toggles.
src=original.replace("budgetRatio=.86","budgetRatio=.72")
src=src.replace("if(last&&now-last>52&&now-last<1900)slow++","if(false)slow++")
src=src.replace(" r.render(scene,cam)"," if(window.__probe==='floor-off')terrainTiles.visible=false; if(window.__probe==='scenery-off'){scenery.visible=coast.visible=inland.visible=false} if(window.__probe==='torch-off')torch.intensity=0; r.render(scene,cam)")
assert src!=original and "window.__probe==='floor-off'" in src
pages={}
def terrain_branches(s):
    s=s.replace(' vec2 course=',' if(approach>0.){\n vec2 course=').replace(' float pool=',' }\n if(salt>0.){\n float pool=').replace('salt*.9);','salt*.9);\n }')
    return s
for variant in ("standard","medium-tiles"):
  for tier in ("high","balanced","performance"):
    candidate=src.replace("budgetRatio=.72","budgetRatio=.86") if tier=="balanced" else src
    if variant in ("small-tiles","both"):candidate=candidate.replace("Math.floor(x/340)+','+Math.floor(z/340)","Math.floor(x/170)+','+Math.floor(z/170)")
    Path("realm.js").write_text(candidate)
    subprocess.run(["node","build.mjs"],check=True)
    pages[(variant,tier)]=out/(variant+"-"+tier+".html")
    pages[(variant,tier)].write_bytes(Path("index.html").read_bytes())
Path("realm.js").write_text(original)
subprocess.run(["node","build.mjs"],check=True)
subprocess.run(["git","diff","--exit-code","--","realm.js","index.html"],check=True)
def stats(v):
    x=sorted(v);return [round(statistics.median(x),2),round(x[max(0,int(.95*len(x)+.999)-1)],2)]
results=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=["--enable-unsafe-swiftshader"])
    for cls,scene,w,h in ((0,"hunt",844,540),(1,"frost",390,844),(0,"salt",844,540)):
        for tier in ("performance","balanced","high"):
          for repeat in range(2):
            for variant in (["none","medium-tiles"] if repeat==0 else ["medium-tiles","none"]):
                a=b.new_page(viewport={"width":w,"height":h},device_scale_factor=1)
                a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>0;let seedProbe=5273;Math.random=()=>((seedProbe=seedProbe*16807%2147483647)/2147483647)")
                a.goto(pages[("standard" if variant=="none" else variant,tier)].resolve().as_uri()+"?hero="+("frostweaver" if cls else "knight"))
                a.wait_for_function("Array.from([ground,sprites]).every(x=>x.complete)",polling=100)
                a.evaluate("""({cls,scene,variant,tier})=>{sound=false;start(cls);window.__probe=variant;p.l=7;p.hp=life();p.x=cx=scene==='frost'?-110:scene==='heat'?960:scene==='salt'?0:-118;p.y=cy=scene==='frost'?-560:scene==='salt'?1250:-30;world();for(let i=0;i<4;i++){spawn(p.x+Math.cos(i*2.4)*142,p.y+Math.sin(i*2.4)*142,[2,3,5,6][i],i+80);mobs.at(-1).arrival=0}mobs.forEach(m=>m.arrival=0);world=()=>{};draw();if(tier!=="high")engine.economy();draw();if(!view3()||engine.metrics().pixelRatio!==({high:1,balanced:.86,performance:.72}[tier]))throw Error('ratio/renderer');}""",{"cls":cls,"scene":scene,"variant":variant,"tier":tier})
                # Fixed input sequence and fixed game frame timestamps; wall intervals measured separately.
                a.keyboard.down("d")
                times=[];cpu=[];counts=[];trace=[]
                a.evaluate("window.__ft=performance.now()")
                for i in range(45):
                    if i==12:a.keyboard.up("d");a.keyboard.down("w")
                    if i==24:a.keyboard.up("w");a.keyboard.press("q")
                    if i==40:a.keyboard.press(" ")
                    r=a.evaluate("""async()=>{let t=await new Promise(resolve=>realRAF(resolve)), c=performance.now();window.__ft+=16.6666667;frame(window.__ft);return {t,cpu:performance.now()-c,metrics:engine.metrics(),trace:[p.x,p.y,p.hp,time,mobs.length,cd.slice()]}}""")
                    if i>=20:
                        times.append(r["t"]);cpu.append(r["cpu"]);counts.append(r["metrics"]);trace.append(r["trace"])
                assert all(x["pixelRatio"]=={"high":1,"balanced":.86,"performance":.72}[tier] for x in counts)
                a.screenshot(path=str(out/f"{cls}-{scene}-{tier}-{repeat}-{variant}.png"))
                row=dict(hero=cls,scene=scene,tier=tier,repeat=repeat,variant=variant,frame=stats([y-x for x,y in zip(times,times[1:])]),cpu=stats(cpu),calls=stats([x["calls"] for x in counts]),triangles=stats([x["triangles"] for x in counts]),trace=trace)
                results.append(row);print({k:v for k,v in row.items() if k!="trace"},flush=True)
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
            print("parity",hero,scene,tier,repeat,r["variant"],r["trace"]==baseline["trace"],"pixel_delta",changed,"mean_abs",round(mean,4),flush=True)
