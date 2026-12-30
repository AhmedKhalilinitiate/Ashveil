"""Measure actual game's frame function on the same headless runner.
Frame interval != displayed FPS or physical input latency. No user saves.
"""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
equipped="--equipped" in sys.argv
paths=[x for x in sys.argv[1:] if x!="--equipped"] or ["index.html"]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=["--enable-unsafe-swiftshader"])
 print("Chromium", b.version)
 for path in paths:
  a=b.new_page(viewport={"width":844,"height":390})
  a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>{}")
  a.goto(Path(path).resolve().as_uri())
  for scene in ["tusk","witch","rimewing","crownless","mixed"]:
   result=a.evaluate("""async ({scene,equipped})=>{
      let realWorld=world;start(0);sound=false;save=()=>true;p.l=7;p.hp=life();p.night=scene==='nightfall'
      if(equipped){p.worn=[[0,3,8,0],[1,4,8,3],[2,2,6,1]];p.hp=life();if(typeof CraftRules!=='undefined'){p.dawns=1;p.light=2;p.archive={v:1,stage:'complete',clears:1,shortcut:true};p.craft={v:1,branches:[0,0,2],shards:0,forged:1}}}
      if(scene==='serpent'||scene==='keeper'){
        p.dawns=1;p.light=2;p.origin=[0,0,true];p.vale=true;p.room=scene==='serpent'?5:6;p.fallen=0;p.archive={v:1,stage:scene==='serpent'?'causeway':'keeper',clears:equipped?1:0,shortcut:equipped};p.x=0;p.y=205;relocate('Archive software profile');world()
      }else if(scene==='watchers'){enterLight();world()}else{for(let i=0;i<(scene==='crownless'?1:scene==='mixed'?9:4);i++){let type=({tusk:6,witch:7,rimewing:8,crownless:4})[scene]||[2,3,5,6,7,8][i%6];spawn(Math.cos(i*2.4)*142,Math.sin(i*2.4)*142,type,i);let m=mobs.at(-1);m.home={x:m.x,y:m.y};m.hp=m.max=250}}
      mobs.forEach(m=>{m.arrival=0;m.pace=.86});world=()=>{};reduced=false;draw();engine.economy()
      let raf=window.realRAF, stamps=[],cpu=[],ratio=0,stampStart=0,oldTime=0,previous=0
      for(let i=0;i<66;i++){
        let t=await new Promise(resolve=>raf(resolve));shield=10
        let c=performance.now();frame(t)
        if(i===35){stampStart=t;oldTime=time}
        if(i>35){stamps.push(t-previous);cpu.push(performance.now()-c)}
        previous=t
      }
      ratio=(time-oldTime)*1000/(previous-stampStart)
      let stat=x=>{x.sort((a,b)=>a-b);return [x[Math.floor(x.length*.5)],x[Math.ceil(x.length*.95)-1],x.at(-1)].map(v=>+v.toFixed(2))}
      world=realWorld;return {scene,quality:engine.quality(),metrics:engine.metrics?.()||null,frame_ms_p50_p95_max:stat(stamps),submit_ms_p50_p95_max:stat(cpu),simulation_to_wall:+ratio.toFixed(3)}
   }""",{"scene":scene,"equipped":equipped})
   print(Path(path).name,"equipped" if equipped else "default",result,flush=True)
  a.close()
 b.close()
