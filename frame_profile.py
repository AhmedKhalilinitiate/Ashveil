"""Measure actual game's frame function on the same headless runner.
Frame interval != displayed FPS or physical input latency. No user saves.
"""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
paths=sys.argv[1:] or ["index.html"]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=["--enable-unsafe-swiftshader"])
 print("Chromium", b.version)
 for path in paths:
  a=b.new_page(viewport={"width":844,"height":390})
  a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>{}")
  a.goto(Path(path).resolve().as_uri())
  for scene in ["pack","watchers","nightfall"] + (["serpent","keeper"] if Path(path).name=="index.html" else []):
   result=a.evaluate("""async scene=>{
      let realWorld=world;start(0);sound=false;save=()=>true;p.l=7;p.hp=life();p.night=scene==='nightfall'
      if(scene==='serpent'||scene==='keeper'){
        p.dawns=1;p.light=2;p.origin=[0,0,true];p.vale=true;p.room=scene==='serpent'?5:6;p.fallen=0;p.archive={v:1,stage:scene==='serpent'?'causeway':'keeper',clears:0,shortcut:false};p.x=0;p.y=205;relocate('Archive software profile');world()
      }else if(scene==='watchers'){enterLight();world()}else{for(let i=0;i<(p.night?9:4);i++){spawn(Math.cos(i*2.4)*142,Math.sin(i*2.4)*142,p.night?[2,3,5][i%3]:5,i);mobs.at(-1).elite=p.night&&i%3===0}}
      mobs.forEach(m=>{m.arrival=0;m.pace=.86});world=()=>{};reduced=true;draw();engine.economy()
      let raf=window.realRAF, stamps=[],cpu=[],ratio=0,stampStart=0,oldTime=0,previous=0
      for(let i=0;i<36;i++){
        let t=await new Promise(resolve=>raf(resolve));shield=10
        let c=performance.now();frame(t)
        if(i===5){stampStart=t;oldTime=time}
        if(i>5){stamps.push(t-previous);cpu.push(performance.now()-c)}
        previous=t
      }
      ratio=(time-oldTime)*1000/(previous-stampStart)
      let stat=x=>{x.sort((a,b)=>a-b);return [x[Math.floor(x.length*.5)],x[Math.ceil(x.length*.95)-1],x.at(-1)].map(v=>+v.toFixed(2))}
      world=realWorld;return {scene,frame_ms_p50_p95_max:stat(stamps),submit_ms_p50_p95_max:stat(cpu),simulation_to_wall:+ratio.toFixed(3)}
   }""",scene)
   print(Path(path).name,result,flush=True)
  a.close()
 b.close()
