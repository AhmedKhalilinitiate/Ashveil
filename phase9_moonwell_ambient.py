"""Actual ambient encounters during an on-level Moonwell route, two synthetic heroes."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for k in [0,1]:
  a=b.new_page(viewport={'width':844,'height':390})
  a.add_init_script('window.requestAnimationFrame=()=>{};let seedSim=17;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296)')
  a.goto(Path('index.html').resolve().as_uri())
  r=a.evaluate("""k=>{
   start(k);save=()=>true;sound=false;p.l=6;p.t=[2,2,1];p.gear=[2,1,1];p.worn=[[0,2,4,0],[1,2,3,3],null];p.hp=life();p.vale=true;p.x=cx=0;p.y=cy=0;
   let route=[moonSpec.shrine,...moonSpec.stones,moonSpec.shrine],segments=[];
   for(let site of route){
    resume();let before=p.kills,t=time,rolls=0,i=0;
    for(;i<3000&&live&&dist(site)>75;i++){
     let enemies=mobs.filter(m=>m.hp>0&&!(m.arrival>0)).sort((a,b)=>dist(a)-dist(b));
     let m=enemies[0],threat=enemies.find(m=>m.cast&&m.cast.t<.16&&(m.cast.spots||[m.cast]).some(z=>dist(z)<z.r&&dist(z)>=(z.inner||0)));
     if(p.hp<life()*.44&&p.flask&&cd[0]<=0)act(0)
     if(threat&&cd[1]<=0){let z=(threat.cast.spots||[threat.cast]).find(z=>dist(z)<z.r&&dist(z)>=(z.inner||0));vx=vy=0;face=atan2(p.y-z.y,p.x-z.x);act(1);rolls++}
     if(m&&dist(m)<175){target=m;keys.j=1;if(p.mp>=spellCost()&&cd[2]<=0)act(2)}
     else{keys={};target={x:site.x,y:site.y}}
     step(.02)
    }
    keys={};target=null;
    segments.push({id:site.id,reached:dist(site)<100&&live,kills:p.kills-before,seconds:+(time-t).toFixed(2),rolls,hp:p.hp});
    if(!live||dist(site)>=100)return {ok:false,segments,level:p.l,fault:runtimeFault};
    if(site.id!=='shrine'&&!moonAttune(site.id))return {ok:false,segments,level:p.l,fault:runtimeFault};
   }
   let gold=p.gold;let ok=moonClaim();return {ok,claimed:p.moonwell.claimed,goldDelta:p.gold-gold,segments,level:p.l,fault:runtimeFault}
  }""",k)
  print('AMBIENT_MOONWELL',k,r,flush=True)
  assert r['ok'] and r['claimed'] and r['goldDelta']==85 and not r['fault'],r
  a.close()
 b.close()
