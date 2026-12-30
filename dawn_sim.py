"""Run deterministic encounter simulations in an isolated Playwright profile."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page()
 a.add_init_script("""let seedSim=1;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296);window.requestAnimationFrame=()=>{}""")
 a.goto(Path('index.html').resolve().as_uri())
 print(a.evaluate("""()=>{
 save=()=>true;sound=false;let out=[]
 for(let k of [0,1])for(let style of (k?[0,1,2]:[0,1,2,3])){
 let wins=0,elapsed=0
 for(let seed=1;seed<=5;seed++){
 seedSim=seed;start(k);p.style=style;p.l=5;p.gear=[2,1,0];p.hp=life();enterLight()
 for(let i=0;i<3000&&live&&!clearRoom();i++){
 let m=mobs.filter(m=>m.hp>0).sort((a,b)=>dist(a)-dist(b))[0]
 if(m){
 if(m.cast?.eclipse&&dist(m.cast)>60)target={x:m.cast.x,y:m.cast.y}
 else if(!m.cast?.eclipse||dist(m)<range())target=m
 if(dist(m)<174)act(2);if(p.hp<life()*.55)act(0)
 if(mobs.some(e=>e.cast&&e.cast.t<.16&&(e.cast.spots||[e.cast]).some(z=>dist(z)<z.r&&dist(z)>=(z.inner||0))))act(1)
 }
 step(.02);elapsed+=.02
 }
 if(clearRoom()&&p.dawns===1)wins++
 }
 out.push([stance()[0],wins,+(elapsed/5).toFixed(2)])
 }return out}"""))
