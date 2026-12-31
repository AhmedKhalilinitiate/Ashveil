"""Actual frame loop in three new chambers and existing crypt; equal resolution, same runner, synthetic saves."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for w,h in [(844,390),(390,844)]:
  for version,source,rooms in [('baseline',sys.argv[1],[1]),('candidate','index.html',[1,9,10,11])]:
   for room in rooms:
    a=b.new_page(viewport={'width':w,'height':h})
    a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>{}")
    a.goto(Path(source).resolve().as_uri())
    result=a.evaluate("""async room=>{start(0);sound=false;save=()=>true;p.l=12;p.hp=life();p.worn=[[0,3,8,0],[1,4,8,3],null];p.origin=[0,0,true];p.room=room;p.fallen=0;p.x=cx=0;p.y=cy=180;
     if(room>=9)p.abyss={v:1,cleared:room-9,claimed:false};world();mobs.forEach(m=>m.arrival=0);world=()=>{};reduced=true;draw();engine.economy();
     let stamps=[],cpu=[],startStamp=0,simStart=0,prev=0;for(let i=0;i<66;i++){let t=await new Promise(resolve=>window.realRAF(resolve));shield=10;let c=performance.now();frame(t);if(i===35){startStamp=t;simStart=time}if(i>35){stamps.push(t-prev);cpu.push(performance.now()-c)}prev=t;}
     let stat=x=>{x.sort((a,b)=>a-b);return [x[Math.floor(x.length*.5)],x[Math.ceil(x.length*.95)-1],x.at(-1)].map(v=>+v.toFixed(2))};
     return {room,metrics:engine.metrics(),frame_ms:stat(stamps),submit_ms:stat(cpu),simulation_to_wall:+((time-simStart)*1000/(prev-startStamp)).toFixed(3),fault:runtimeFault}
    }""",room)
    assert not result['fault'] and result['simulation_to_wall']>.99,result
    print(w,h,version,result,flush=True);a.close()
 b.close()
