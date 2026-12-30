"""Short lab comparison. No physical input or display timing is inferred."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=['--enable-unsafe-swiftshader'])
 page=b.new_page(viewport={'width':844,'height':390})
 page.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>{}")
 page.goto(Path(sys.argv[1] if len(sys.argv)>1 else 'index.html').resolve().as_uri())
 print(b.version,flush=True)
 for scene in ['pack','watchers','nightfall']:
  print(scene,page.evaluate("""async scene=>{
  start(0);sound=false;save=()=>true;p.l=6;p.hp=life();p.night=scene==='nightfall'
  if(scene==='watchers'){enterLight();world()}else{
   for(let j=0;j<(p.night?9:4);j++){spawn(Math.cos(j*2.4)*142,Math.sin(j*2.4)*142,p.night?[2,3,5][j%3]:5,j);mobs.at(-1).elite=p.night&&j%3===0}
  }
  mobs.forEach(m=>{m.arrival=0;m.pace=.86})
  draw();engine.economy()
  let work=[],frame=[],input=[],raf=window.realRAF
  for(let j=0;j<23;j++){
   let start=performance.now()
   await new Promise(resolve=>raf(resolve))
   let t=performance.now();time+=.016;mobs.forEach(m=>m.step+=.18)
   let old=p.x;keys.d=1;move(.016);let changed=p.x!==old
   draw()
   if(j>4){work.push(performance.now()-t);frame.push(performance.now()-start);if(changed)input.push(performance.now()-t)}
  }
  let stats=a=>{a.sort((x,y)=>x-y);return [a[8],a[17]].map(x=>+x.toFixed(2))}
  return {submit:stats(work),frame:stats(frame),movementFrames:input.length}
 }""",scene),flush=True)
