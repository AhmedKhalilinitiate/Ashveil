"""Controlled matched-scene frame overhead; software-renderer timing, not phone FPS."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for w,h in [(844,390),(390,844)]:
  results=[]
  for source,capture in [(sys.argv[1],False),('index.html',False),('index.html',True)]:
   a=b.new_page(viewport={'width':w,'height':h})
   a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>{};let seedSim=13;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296)")
   a.goto(Path(source).resolve().as_uri())
   r=a.evaluate("""async capture=>{
    start(0);save=()=>true;sound=false;p.vale=true;p.seed=700;p.x=cx=0;p.y=cy=0;draw();engine.economy();draw();last=null;
    if(capture)Diagnostics.start();
    let frames=[],cpu=[],prev=0,m=engine.metrics();
    for(let i=0;i<30;i++){
     let t=await new Promise(resolve=>realRAF(resolve));let begin=performance.now();frame(i*16.7);if(i>5){frames.push(t-prev);cpu.push(performance.now()-begin)}prev=t;
    }
    let stat=x=>{x.sort((a,b)=>a-b);return [+x[Math.floor(x.length*.5)].toFixed(2),+x[Math.ceil(x.length*.95)-1].toFixed(2)]};
    return {m,after:engine.metrics(),frame:stat(frames),cpu:stat(cpu),fault:runtimeFault,record:capture?Diagnostics.report().frameCount:0}
   }""",capture)
   assert not r['fault'],r
   results.append(r);a.close()
  old,disabled,active=results
  print('CAPTURE_PROFILE',w,h,old,disabled,active,flush=True)
  assert active['record']>0 and not disabled['record']
  for i in [disabled,active]:
   assert i['m']['pixelRatio']==old['m']['pixelRatio'] and i['after']['pixelRatio']==old['after']['pixelRatio']
   assert i['after']['calls']==old['after']['calls'] and i['after']['triangles']==old['after']['triangles'],results
   assert i['frame'][1]<=old['frame'][1]*1.35+16.7,('frame budget',w,h,results)
 b.close()
