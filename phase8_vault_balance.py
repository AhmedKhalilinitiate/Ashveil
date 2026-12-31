"""Measure indicative on-level Godfall difficulty, not a human playthrough."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,statistics,os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page(viewport={'width':844,'height':390})
 a.add_init_script('let seedSim=1;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296);window.requestAnimationFrame=()=>{}')
 a.goto(Path('index.html').resolve().as_uri())
 result=a.evaluate("""()=>{
 let matrix=[],origDamage=damage,origSave=save;save=()=>true;sound=false;
 for(let stage=0;stage<3;stage++)for(let k of [0,1])for(let style=0;style<(k?3:4);style++)for(let night of [false,true])for(let aware of [false,true])for(let seed=1;seed<=3;seed++){
   seedSim=seed;start(k);p.seed=700+seed;
   p.l=[5,8,11][stage];p.t=[[2,1,1],[3,2,2],[4,3,3]][stage];p.gear=[[2,1,1],[3,2,2],[4,3,3]][stage];p.worn=[[0,2,2+stage*2,0],[1,2,2+stage,3],null];
   p.hp=life();p.mp=100;p.flask=3;p.style=style;p.dawns=stage?1:0;p.light=2;p.night=night;p.vale=true;p.origin=[-650,820,true];p.abyss={v:1,cleared:stage,claimed:false};p.room=9+stage;p.fallen=0;p.x=cx=0;p.y=cy=209;
   fields=[];mobs=[];shots=[];fx=[];cd=[0,0,0,0];clearCombat();shield=0;time=0;lastImpact=-1;world();let boss=mobs[0],hits=0,dmg=0,flasks=0,rolls=0,ticks=0;
   damage=(n,source)=>{let before=p.hp;origDamage(n,source);let d=before-p.hp;if(d>0){hits++;dmg+=d}};
   for(;ticks<4500&&live&&!clearRoom();ticks++){
    let m=mobs.find(e=>e.hp>0);
    if(m&&m.arrival<=0){
      target=m;
      if(p.hp<life()*.46&&p.flask&&cd[0]<=0){act(0);flasks++}
      const unsafe=m.cast?.spots.some(z=>dist(z)<z.r&&dist(z)>=(z.inner||0));
      if(aware&&unsafe&&m.cast.t<.16&&cd[1]<=0){
       let spot=m.cast.spots.find(z=>dist(z)<z.r&&dist(z)>=(z.inner||0));
       let angle=atan2(p.y-spot.y,p.x-spot.x);if(dist(spot)<2)angle=atan2(p.y-m.y,p.x-m.x)+1.2;
       if(spot.inner)angle=atan2(spot.y-p.y,spot.x-p.x);
       vx=vy=0;face=angle;act(1);rolls++
      }
      if(cd[2]<=0&&p.mp>=spellCost()&&dist(m)<182)act(2);
      keys.j=1
    }
    step(.02)
   }
   keys={};let win=clearRoom()&&p.abyss.cleared===stage+1;
   matrix.push({stage:stage+1,k,style,night,aware,seed,win,seconds:+(ticks*.02).toFixed(2),hits,dmg,rolls,flasks,patterns:boss.resolved,gold:p.gold,level:p.l,fault:runtimeFault});
   damage=origDamage
 }
 save=origSave;return matrix
 }""")
 assert len(result)==252,len(result)
 assert not any(x['fault'] for x in result)
 assert all(x['patterns']>=x['stage'] for x in result if x['win'])
 for stage in [1,2,3]:
  for night in [False,True]:
   for aware in [False,True]:
    a1=[x for x in result if x['stage']==stage and x['night']==night and x['aware']==aware]
    print('GODFALL_ONLEVEL',stage,'Nightfall' if night else 'Hunt','reactive' if aware else 'attack', 'wins',sum(x['win'] for x in a1),'of',len(a1),'median seconds',round(statistics.median(x['seconds'] for x in a1),2),'hits',round(statistics.mean(x['hits'] for x in a1),2),'damage',round(statistics.mean(x['dmg'] for x in a1),2),'flasks',round(statistics.mean(x['flasks'] for x in a1),2),flush=True)
 Path('godfall-onlevel.json').write_text(json.dumps(result,indent=2))
 # Targeted acceptance: the first guardian teaches rather than blocks;
 # at the final Nightfall encounter, reactive play must outperform spam.
 first=[x for x in result if x['stage']==1 and x['aware']]
 final=[x for x in result if x['stage']==3 and x['night']]
 aware=[x for x in final if x['aware']];attack=[x for x in final if not x['aware']]
 assert sum(x['win'] for x in first)>=38,'First guardian learning gate became too harsh'
 assert sum(x['win'] for x in aware)>=18,'Final Nightfall reactive clear rate fell below 18/21'
 assert sum(x['win'] for x in attack)<=14,'Final Nightfall attack-only route too forgiving'
 assert statistics.median(x['seconds'] for x in aware)>=12,'Final Nightfall fight too short'
 assert statistics.mean(x['dmg'] for x in aware)<statistics.mean(x['dmg'] for x in attack)*.4,'Reactive evasion did not meaningfully reduce damage'
 print('PASS on-level Vault tactical incentive and accessible first guardian',flush=True)
 b.close()
