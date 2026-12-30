"""Run deterministic encounter simulations in an isolated Playwright profile."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page()
 a.add_init_script("""let seedSim=1;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296);window.requestAnimationFrame=()=>{}""")
 a.goto(Path(sys.argv[1] if len(sys.argv)>1 else 'index.html').resolve().as_uri())
 print(a.evaluate("""()=>{
 save=()=>true;sound=false;let out=[]
 for(let k of [0,1])for(let use of [false,true]){
 let total=0,dmg=0,casts=0,wins=0
 for(let seed=1;seed<=12;seed++){
 seedSim=seed;start(k);p.l=6;p.gear=[3,2,1];p.hp=life();advanceRoom()
 let begun=new Set()
 for(let i=0;i<1500&&live&&!clearRoom();i++){
 let m=mobs.filter(m=>m.hp>0).sort((a,b)=>dist(a)-dist(b))[0]
 if(m){target=m;if(dist(m)<174)act(2)}
 if(use&&mobs.some(m=>m.cast&&m.cast.t<=.15&&(m.cast.spots||[m.cast]).some(z=>dist(z)<z.r)))act(1)
 let hp=p.hp;step(.02);total+=.02;dmg+=max(0,hp-p.hp)
 for(let m of mobs)if(m.cast)begun.add(m.cast)
 }
 casts+=begun.size;wins+=+clearRoom()
 }
 out.push([names[k],use?'dodge':'no dodge',wins,+(total/12).toFixed(2),+(dmg/12).toFixed(1),+(casts/12).toFixed(1)])
 }return out}"""))
