"""Read-only synthetic economy stress test: fixed Sunfall route, all styles; no production save."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from statistics import median
import os,json
out=[]
seeds=[int(x) for x in os.getenv('ECONOMY_SEEDS','13,71').split(',')]
page=os.getenv('ECONOMY_PAGE','index.html');label=os.getenv('ECONOMY_LABEL','default');output=os.getenv('ECONOMY_OUT','economy-proof.json')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for k,styles in [(0,4),(1,3)]:
  a=b.new_page(viewport={'width':844,'height':390})
  a.add_init_script("window.requestAnimationFrame=()=>{};let simSeed=13;Math.random=()=>((simSeed=Math.imul(simSeed,1664525)+1013904223>>>0)/4294967296);window.setSimSeed=n=>{simSeed=n}")
  a.goto(Path(page).resolve().as_uri())
  for style in range(styles):
   for level in [1,5,10,25]:
    for night in [False,True]:
     for seed in seeds:
      r=a.evaluate("""({k,style,level,night,seed})=>{
       sound=false;time=0;setSimSeed(seed);save=()=>true;slots[k]=fresh(k);start(k);time=0;p.l=level;p.x=cx=0;p.y=cy=0;p.seed=seed;p.boss=0;p.skill=(level-1)*3;p.style=style;p.night=night;p.vale=true;p.rest=0;
       let spent=level-1;p.t=[Math.floor(spent*.45),Math.floor(spent*.35),0];p.t[2]=spent-p.t[0]-p.t[1];
       p.gear=[Math.floor((level-1)/5),Math.floor((level-1)/7),Math.floor((level-1)/8)];
       p.worn=level>=5?[[0,level>=10?2:0,Math.floor(level/3),0],[1,level>=10?2:0,Math.floor(level/4),3],null]:[null,null,null];
       p.hp=life();p.mp=100;paintActions();let fixture={talents:[...p.t],gear:[...p.gear],worn:p.worn,power:power(),life:life()};
       let route=[{x:-1250,y:0},{x:-950,y:650},{x:0,y:0}],ri=0,reached=0,evades=0,heal=0,harm=0,keys0=0;
       let orig=injury;injury=(amount,source)=>{let hp=p.hp;orig(amount,source);harm+=Math.max(0,hp-p.hp)};
       try{
        for(let i=0;i<3000&&live;i++){
         let site=route[ri];if(dist(site)<90){ri=(ri+1)%route.length;reached++;site=route[ri]}
         let en=mobs.filter(m=>m.hp>0&&!(m.arrival>0)).sort((a,b)=>dist(a)-dist(b)),m=en[0];
         let threat=en.find(m=>m.cast&&m.cast.t<.17&&(m.cast.spots||[m.cast]).some(z=>dist(z)<z.r&&dist(z)>=(z.inner||0)));
         let bz=en.find(m=>m.bolt&&m.bolt.t<.17&&dist(m.bolt)<m.bolt.r);
         if(p.hp<life()*.44&&p.flask&&cd[0]<=0){act(0);heal++}
         if((threat||bz)&&cd[1]<=0){let z=threat?(threat.cast.spots||[threat.cast]).find(z=>dist(z)<z.r&&dist(z)>=(z.inner||0)):bz.bolt;vx=vy=0;face=atan2(p.y-z.y,p.x-z.x);act(1);evades++}
         if(m&&dist(m)<Math.max(175,range()+45)){target=m;keys.j=1;if(p.mp>=spellCost()&&cd[2]<=0&&dist(m)<230)act(2)}
         else{keys={};target={...site}}
         if(p.pack.length<24){let d=p.floorLoot.find(q=>q.zone===domain()&&dist(q)<130);if(d)take(d)}
         step(.02)
        }
       }finally{injury=orig}
       keys={};target=null;let earned=p.xp;for(let l=level;l<p.l;l++)earned+=50+20*l;
       return {k,style,weapon:arsenals[k][style][0],level,night,seed,fixture,seconds:+time.toFixed(2),endLevel:p.l,kills:p.kills,gold:p.gold,xp:earned,boss:p.boss,pack:p.pack.length,ground:p.floorLoot.length,reached,evades,heal,harm,finalLife:Math.max(0,p.hp),alive:live,fault:runtimeFault}
      }""",{'k':k,'style':style,'level':level,'night':night,'seed':seed})
      assert not r['fault'] and r['gold']>=0 and r['xp']>=0,r
      out.append(r)
      print('ECONOMY_CASE',label,json.dumps(r,separators=(',',':')),flush=True)
  a.close()
 b.close()
assert len(out)==56*len(seeds),len(out)
if os.getenv('ECONOMY_ASSERT_REPEAT')=='1':
 seen={}
 for row in out:
  key=(row['k'],row['style'],row['level'],row['night'],row['seed'])
  if key in seen:assert seen[key]==row,('nondeterministic repeat',seen[key],row)
  else:seen[key]=row
 assert len(seen)==56,'repeat fixture requires one duplicated seed'
 print('DETERMINISTIC_REPEAT',label,len(out),'cases, identical paired repeats',flush=True)
Path(output).write_text(json.dumps(out,indent=2))
for lv in [1,5,10,25]:
 for night in [False,True]:
  r=[v for v in out if v['level']==lv and v['night']==night]
  print('ECONOMY_SUMMARY',label,lv,night,'n',len(r),'alive',sum(v['alive'] for v in r),'kills_med',median(v['kills'] for v in r),'levels_med',median(v['endLevel']-lv for v in r),'xp_med',median(v['xp'] for v in r),'gold_med',median(v['gold'] for v in r),'harm_med',median(v['harm'] for v in r),'seconds_med',median(v['seconds'] for v in r),flush=True)
