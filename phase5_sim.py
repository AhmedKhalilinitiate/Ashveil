"""Run deterministic encounter simulations in an isolated Playwright profile."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page()
 a.add_init_script("""let seedSim=1;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296);window.requestAnimationFrame=()=>{}""")
 a.on("dialog",lambda d:d.accept())
 a.goto(Path('index.html').resolve().as_uri())
 print(a.evaluate("""()=>{
 save=()=>true;sound=false;let results=[]
 function walk(x,y){
  target={x,y}
  for(let i=0;i<230&&live&&hypot(p.x-x,p.y-y)>8;i++)step(.02)
  target=null
 }
 function fight(){
  for(let i=0;i<8500&&live&&!clearRoom();i++){
   let m=mobs.filter(m=>m.hp>0).sort((a,b)=>dist(a)-dist(b))[0]
   if(m){
    let z=m.cast
    target=m
    if(m.vael&&z){
     if(z.kind==='sun'||z.kind==='union')target={x:z.x,y:z.y}
     else if(z.kind==='tide')target={x:p.x<0?-216:216,y:p.y}
     else target={x:p.x,y:z.spots[1].y+(z.spots[1].y<0?104:-104)}
    }else if(m.archive&&z){
     if(z.kind==='tide')target={x:p.x<0?-220:220,y:p.y}
     else target={x:z.center.x,y:z.center.y+(z.center.y<0?130:-130)}
    }else if(z?.eclipse)target={x:z.x,y:z.y}
    if(dist(m)<135&&(!z||target===m))act(2)
    if(p.hp<life()*.58)act(0)
    if(mobs.some(e=>e.cast&&e.cast.t<.13&&(e.vael?ashUnsafe(e.cast,p):e.archive?ArchiveRules.dangerAt(e.cast,p):(e.cast.spots||[e.cast]).some(s=>dist(s)<s.r&&dist(s)>=(s.inner||0)))))act(1)
   }
   step(.02)
  }
  return live&&clearRoom()
 }
 for(let k of [0,1])for(let style of (k?[0,1,2]:[0,1,2,3])){
  let counts=[0,0,0,0]
  for(let seed=1;seed<=4;seed++){
   seedSim=seed;start(k);stylePick(style);enterLight()
   if(!fight())continue
   counts[0]++;walk(0,-238);enterArchive(false);walk(0,128);openSluice()
   if(p.room!==5||!fight())continue
   counts[1]++;walk(0,-231);enterKeeper()
   if(p.room!==6||!fight())continue
   counts[2]++;returnArchive(true);enterAsh()
   for(let [i,t] of testimony.entries()){walk(t.x,t.y);hearAsh(i);resume()}
   walk(0,0);bindAsh(1+seed%2)
   if(p.room===7&&fight()&&p.ash.won)counts[3]++
  }
  results.push([stance()[0],counts])
 }
 return results
 }"""))
