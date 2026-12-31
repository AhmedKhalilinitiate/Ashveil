"""Matched viewport Moonwell overlay cost against current production."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for w,h in [(844,390),(390,844)]:
  pair=[]
  for src in [sys.argv[1],'index.html']:
   a=b.new_page(viewport={'width':w,'height':h})
   a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>{};let seedSim=13;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296)")
   a.goto(Path(src).resolve().as_uri())
   r=a.evaluate("""async()=>{start(0);sound=false;p.vale=true;p.seed=700;p.x=cx=-1360;p.y=cy=710;if(typeof QuestRules!=='undefined')p.moonwell=QuestRules.freshOrderedQuest();mobs=[];draw();engine.economy();draw();let m=engine.metrics(),frames=[],cpu=[],prev=0;for(let i=0;i<20;i++){let t=await new Promise(resolve=>realRAF(resolve));let c=performance.now();draw();if(i>4){frames.push(t-prev);cpu.push(performance.now()-c)}prev=t}let stat=x=>{x.sort((a,b)=>a-b);return [+x[Math.floor(x.length*.5)].toFixed(2),+x[Math.ceil(x.length*.95)-1].toFixed(2)]};return {m,after:engine.metrics(),frame:stat(frames),cpu:stat(cpu),fault:runtimeFault}}""")
   assert not r['fault'],r
   pair.append(r);a.close()
  old,new=pair;print('MOON_PROFILE',w,h,old,new,flush=True)
  assert old['m']['pixelRatio']==new['m']['pixelRatio'] and old['after']['pixelRatio']==new['after']['pixelRatio'] and old['m']['calls']==new['m']['calls'] and old['m']['triangles']==new['m']['triangles'],pair
  assert new['frame'][1]<=old['frame'][1]*1.2+16.7,('frame budget',w,h,pair)
 b.close()
