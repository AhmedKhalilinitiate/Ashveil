"""Run deterministic encounter simulations in an isolated Playwright profile."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page()
 a.add_init_script("""let seedSim=1;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296);window.requestAnimationFrame=()=>{}""")
 a.on("dialog",lambda d:d.accept())
 a.goto(Path(sys.argv[1] if len(sys.argv)>1 else 'index.html').resolve().as_uri())
 if os.getenv('ASH_TEST_LEGACY')=='1': a.evaluate("()=>{if(typeof Resonance!=='undefined'){Resonance.reset();Resonance.mark=()=>{};Resonance.release=()=>[];Resonance.paint=()=>{}}}")
 print(a.evaluate("""()=>{
 save=()=>true;sound=false;let results=[]
 function walk(x,y){
  target={x,y}
  for(let i=0;i<230&&live&&hypot(p.x-x,p.y-y)>8;i++)step(.02)
  target=null
 }
 function fight(){
  for(let i=0;i<8500&&live&&p.fallen!==127;i++){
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
  return live&&p.fallen===127
 }
 for(let rank of [4,8])for(let k of [0,1])for(let style of (k?[0,1,2]:[0,1,2,3]))for(let night of [false,true])for(let echo of [1,2,3]){
  let wins=0,reward=0,times=0
  for(let seed=1;seed<=2;seed++){
   time=0;lastImpact=-1;seedSim=seed;start(k);stylePick(style);p.seed=700+seed;p.l=rank===8?20:14;p.skill=rank===8?120:72;p.gear=rank===8?[8,7,6]:[5,4,3];p.hp=life();p.night=night
   p.dawns=1;p.light=2;p.archive={v:1,stage:'complete',clears:1,shortcut:true};p.ash={v:1,heard:3,oath:1,won:true}
   p.trail={...freshTrail(),clears:(rank-1)*2};startTrail()
   p.fallen=63;p.trail.second=true;p.trail.resolved=p.trail.clean=3;p.trail.clears++
   const before=p.gold,t=time;callEcho(echo)
   if(fight()){wins++;reward+=p.gold-before}
   times+=time-t
  }
  results.push([rank,stance()[0],night?'Nightfall':'Hunt',echo,wins,reward/2,Math.round(times/2)])
 }
 return results
 }"""))
