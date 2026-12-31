"""Actual interleaved software-render frame profile for the largest added relic geometry."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for w,h in [(844,390),(390,844)]:
  for k in [0,1]:
   pair=[]
   for source in [sys.argv[1],'index.html']:
    a=b.new_page(viewport={'width':w,'height':h})
    a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>{};let seedSim=13;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296)")
    a.goto(Path(source).resolve().as_uri())
    r=a.evaluate("""async k=>{start(k);sound=false;p.l=14;p.seed=700;p.x=cx=0;p.y=cy=0;p.vale=true;p.style=1;p.abyss={v:1,cleared:3,claimed:true};p.worn[0]=AbyssRules.godItem(k);p.hp=life();mobs=[];shots=[];fx=[];document.getElementById('starting')?.setAttribute('hidden','');draw();engine.economy();draw();let metrics=engine.metrics(),frames=[],cpu=[],prev=0;for(let i=0;i<20;i++){let t=await new Promise(resolve=>realRAF(resolve));let c=performance.now();draw();if(i>4){frames.push(t-prev);cpu.push(performance.now()-c)}prev=t}let stat=x=>{x.sort((a,b)=>a-b);return [+x[Math.floor(x.length*.5)].toFixed(2),+x[Math.ceil(x.length*.95)-1].toFixed(2)]};return {metrics,after:engine.metrics(),frame:stat(frames),cpu:stat(cpu),fault:runtimeFault}}""",k)
    assert not r['fault'],r
    pair.append(r);a.close()
   old,new=pair
   print('RELIC_PROFILE',w,h,k,old,new,flush=True)
   assert old['metrics']['pixelRatio']==new['metrics']['pixelRatio'] and old['after']['pixelRatio']==new['after']['pixelRatio'],pair
   assert new['frame'][1]<=old['frame'][1]*1.20+16.7,('frame gate',w,h,k,pair)
 b.close()
