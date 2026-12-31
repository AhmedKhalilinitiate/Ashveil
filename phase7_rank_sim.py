"""Run deterministic encounter simulations in an isolated Playwright profile."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 results=[]
 for rank in [1,4,5,8]:
  a=b.new_page()
  a.add_init_script("""let seedSim=1;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296);window.requestAnimationFrame=()=>{}""")
  a.on("dialog",lambda d:d.accept())
  a.goto(Path(sys.argv[1] if len(sys.argv)>1 else 'index.html').resolve().as_uri())
  if os.getenv('ASH_TEST_LEGACY')=='1': a.evaluate("()=>{if(typeof Resonance!=='undefined'){Resonance.reset();Resonance.mark=()=>{};Resonance.release=()=>[];Resonance.paint=()=>{}}}")
  results.extend(a.evaluate("""rank=>{
 let out=[];save=()=>true;sound=false
 function clearCamp(aware){
  let complete=p.trail.second?63:7
  for(let i=0;i<4000&&live&&p.fallen!==complete;i++){
   let m=mobs.filter(m=>m.hp>0).sort((a,b)=>dist(a)-dist(b))[0]
   if(m){
    target=m
    let z=warningZone
    if(aware&&z&&z.spots.some(s=>dist(s)<s.r+8)){
     let a=z.spots[floor(z.spots.length/2)]
     if(z.k===2)a=z.spots[4]
     target={x:a.x+(z.k===2?(a.x>0?-95:95):0),y:a.y+(a.y>0?-116:116)}
    }
    if(target===m&&dist(m)<143)act(2)
    if(p.hp<life()*.56)act(0)
    if(aware&&mobs.some(e=>e.cast&&e.cast.t<.16&&(e.cast.spots||[e.cast]).some(s=>dist(s)<s.r&&dist(s)>=(s.inner||0))))act(1)
   }
   step(.02)
  }
  return p.fallen===complete&&live
 }
 for(let k of [0,1])for(let style of (k?[0,1,2]:[0,1,2,3]))for(let night of [false,true])for(let aware of [true,false]){
  let wins=0,clean=0,gold=0,xp=0,seconds=0
  for(let i=0;i<5;i++){
   time=0;lastImpact=-1;seedSim=i+1;start(k);p.style=style;p.seed=700+i;p.l=[0,8,0,0,14,16,0,0,20][rank];p.skill=rank===8?120:rank*12;p.gear=rank===8?[8,7,6]:rank===1?[3,2,1]:rank===4?[5,4,3]:[6,5,4];p.hp=life();p.night=night
   p.dawns=1;p.light=2;p.archive={v:1,stage:'complete',clears:1,shortcut:true}
   p.ash={v:1,heard:3,oath:1,won:true}
   if(rank>1)p.trail={...freshTrail(),clears:(rank-1)*2,nightWins:rank-1};let before=p.gold,t=time;startTrail()
   if(clearCamp(aware)){
    nextCamp()
    if(clearCamp(aware)){wins++;if(p.trail.clean===3)clean++;gold+=p.gold-before;xp+=p.xp}
   }
   seconds+=time-t
  }
  out.push(['rank'+rank,stance()[0],night?'Nightfall':'Hunt',aware?'react':'attack',wins,clean,gold/5,xp/5,Math.round(seconds/5)])
 }
 return out
 }""",rank))
  a.close()
 print(results)
