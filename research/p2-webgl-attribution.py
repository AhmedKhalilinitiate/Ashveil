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
for variant in ("standard","no-msaa"):
    Path("realm.js").write_text(src if variant=="standard" else src.replace("antialias:true","antialias:false"))
    subprocess.run(["node","build.mjs"],check=True)
    pages[variant]=out/(variant+".html")
    pages[variant].write_bytes(Path("index.html").read_bytes())
Path("realm.js").write_text(original)
subprocess.run(["node","build.mjs"],check=True)
subprocess.run(["git","diff","--exit-code","--","realm.js","index.html"],check=True)
def stats(v):
    x=sorted(v);return [round(statistics.median(x),2),round(x[max(0,int(.95*len(x)+.999)-1)],2)]
results=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=["--enable-unsafe-swiftshader"])
    for cls,scene,w,h in ((0,"hunt",844,540),(1,"hunt",390,844),(1,"frost",844,540)):
        for repeat in range(2):
            for variant in (["none","floor-off","scenery-off","torch-off","no-msaa"] if repeat==0 else ["no-msaa","torch-off","scenery-off","floor-off","none"]):
                a=b.new_page(viewport={"width":w,"height":h},device_scale_factor=1)
                a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>0;let seedProbe=5273;Math.random=()=>((seedProbe=seedProbe*16807%2147483647)/2147483647)")
                a.goto(pages["no-msaa" if variant=="no-msaa" else "standard"].resolve().as_uri()+"?hero="+("frostweaver" if cls else "knight"))
                a.wait_for_function("Array.from([ground,sprites]).every(x=>x.complete)",polling=100)
                a.evaluate("""({cls,scene,variant})=>{sound=false;start(cls);window.__probe=variant;p.l=7;p.hp=life();p.x=cx=scene==='frost'?-110:-118;p.y=cy=scene==='frost'?-560:-30;world();for(let i=0;i<4;i++){spawn(p.x+Math.cos(i*2.4)*142,p.y+Math.sin(i*2.4)*142,[2,3,5,6][i],i+80);mobs.at(-1).arrival=0}mobs.forEach(m=>m.arrival=0);world=()=>{};draw();engine.economy();draw();if(!view3()||engine.metrics().pixelRatio!==.72)throw Error('ratio/renderer');}""",{"cls":cls,"scene":scene,"variant":variant})
                # Fixed input sequence and fixed game frame timestamps; wall intervals measured separately.
                a.keyboard.down("d")
                times=[];cpu=[];counts=[];trace=[]
                a.evaluate("window.__ft=performance.now()")
                for i in range(60):
                    if i==12:a.keyboard.up("d");a.keyboard.down("w")
                    if i==24:a.keyboard.up("w");a.keyboard.press("q")
                    if i==40:a.keyboard.press(" ")
                    r=a.evaluate("""async()=>{let t=await new Promise(resolve=>realRAF(resolve)), c=performance.now();window.__ft+=16.6666667;frame(window.__ft);return {t,cpu:performance.now()-c,metrics:engine.metrics(),trace:[p.x,p.y,p.hp,time,mobs.length,cd.slice()]}}""")
                    if i>=30:
                        times.append(r["t"]);cpu.append(r["cpu"]);counts.append(r["metrics"]);trace.append(r["trace"])
                assert all(x["pixelRatio"]==.72 for x in counts)
                a.screenshot(path=str(out/f"{cls}-{scene}-{repeat}-{variant}.jpg"),quality=87)
                row=dict(hero=cls,scene=scene,repeat=repeat,variant=variant,frame=stats([y-x for x,y in zip(times,times[1:])]),cpu=stats(cpu),calls=stats([x["calls"] for x in counts]),triangles=stats([x["triangles"] for x in counts]),trace=trace)
                results.append(row);print({k:v for k,v in row.items() if k!="trace"},flush=True)
                a.close()
    b.close()
(out/"results.json").write_text(json.dumps(results,indent=2))
for hero,scene in {(r["hero"],r["scene"]) for r in results}:
    g=[r for r in results if r["hero"]==hero and r["scene"]==scene]
    for repeat in range(2):
        s=[r for r in g if r["repeat"]==repeat];baseline=next(r for r in s if r["variant"]=="none")
        for r in s:
            print("parity",hero,scene,repeat,r["variant"],r["trace"]==baseline["trace"],flush=True)
