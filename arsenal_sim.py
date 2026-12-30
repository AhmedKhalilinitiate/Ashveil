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
 for(let k of [0,1])for(let style of (k?[0,1,2]:[0,1,2,3]))for(let night of [false,true])for(let use of [true]){
 let rooms=[0,0,0],counters=0
 for(let seed=1;seed<=5;seed++){
 seedSim=seed;start(k);p.style=style;p.night=night;p.l=6;p.gear=[3,2,1];p.hp=life();advanceRoom()
 for(let i=0;i<4500&&live&&p.room;i++){
 let m=mobs.filter(m=>m.hp>0).sort((a,b)=>dist(a)-dist(b))[0]
 if(m){target=m;if(dist(m)<174)act(2);if(p.hp<life()*.58)act(0)}
 if(use&&mobs.some(m=>[m.cast,m.bolt].some(a=>a&&a.t<=.15&&(a.spots||[a]).some(z=>dist(z)<z.r&&dist(z)>=(z.inner||0)))))act(1)
 step(.02)
 if(riposte===2.5)counters++
 if(clearRoom()){rooms[p.room-1]++;advanceRoom()}
 }
 }
 out.push([stance()[0],night?'Nightfall':'Hunt',use?'dodge':'stand',rooms,counters])
 }return out}"""))
