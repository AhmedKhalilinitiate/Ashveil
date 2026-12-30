"""Deterministic fixed-gear Chapter II replays for every spell option.
Two weapon styles per class, both difficulty modes, three seeds each.
No real-player win-rate or FPS claim.
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page()
 a.add_init_script("""let seedSim=1;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296);window.requestAnimationFrame=()=>{}""")
 a.goto(Path('index.html').resolve().as_uri())
 rows=a.evaluate("""()=>{
 save=()=>true;sound=false;let out=[],dmg=0,healed=0
 const realHit=hit,realStrike=strike
 hit=function(m,n,c){let before=max(0,m.hp);realHit(m,n,c);dmg+=max(0,before-max(0,m.hp))}
 strike=function(){if(queued?.area&&p.dawns){let s=currentSpell(),r=(rank()>=3?230:196)+(learned(3)?55:0)+s.radius
 if(mobs.some(e=>e.hp>0&&!(e.arrival>0)&&dist(e)<r&&!obstruction(p,e)))healed+=min(max(0,life()-p.hp),life()*s.heal)}
 realStrike()}
 for(let k of [0,1])for(let style of [0,2])for(let night of [false,true])for(let path=0;path<3;path++)for(let choice=0;choice<3;choice++){
  let wins=0,deaths=0,seconds=0,damage=0,healing=0
  for(let seed=1;seed<=3;seed++){
   seedSim=seed;start(k);p.style=style;p.night=night;p.l=7;p.gear=[3,2,1];p.hp=life();p.dawns=1;p.light=path;p.rune=2;p.worn=[null,null,null]
   p.origin=[0,0,true];p.vale=true;p.room=5;p.fallen=0;p.archive={v:1,stage:'causeway',clears:1,shortcut:true}
   p.craft=CraftRules.selectBranch(undefined,k,path,choice)
   p.x=0;p.y=205;relocate('Spellcraft seeded replay');dmg=0;healed=0
   let elapsed=0
   for(let i=0;i<5500&&live&&archiveRoom();i++){
    let m=mobs.find(e=>e.hp>0)
    if(m){
     let z=m.cast
     if(z?.kind==='tide'&&ArchiveRules.dangerAt(z,p)){target=ArchiveRules.nearestShelf(p)}
     else if(z?.kind==='tide'&&!ArchiveRules.dangerAt(z,p)){target=null;if(dist(m)<=range())act(3)}
     else if(z&&ArchiveRules.dangerAt(z,p)){
      if(z.t<.16)act(1)
      else if(z.kind==='current')target={x:p.x,y:clamp(z.center.y+(p.y>=z.center.y?1:-1)*(z.halfWidth+23),-245,245)}
      else if(z.kind==='ripple'){let t=atan2(p.y-z.center.y,p.x-z.center.x);target={x:clamp(z.center.x+cos(t)*(z.radius+28),-340,340),y:clamp(z.center.y+sin(t)*(z.radius+28),-245,245)}}
     }else{target=m;if(dist(m)<174)act(2)}
     if(p.hp<life()*.58)act(0)
    }
    step(.02);elapsed+=.02
    if(p.room===5&&clearRoom()){p.x=0;p.y=-235;enterKeeper()}
    if(p.room===6&&clearRoom()){wins++;seconds+=elapsed;break}
   }
   if(!live&&p.room)deaths++
   damage+=dmg;healing+=healed
  }
  out.push([k,stance()[0],night?'Nightfall':'Hunt',CraftRules.SPELLCRAFT[path][choice].name,wins,deaths,wins?+(seconds/wins).toFixed(2):null,+(damage/3).toFixed(1),+(healing/3).toFixed(1)])
 }return out
 }""")
 for row in rows:print(row,flush=True)
 assert len(rows)==72,rows
 for k in [0,1]:
  viable=[r for r in rows if r[0]==k and r[2]=='Hunt' and r[4]>=2]
  assert len(set((r[1],r[3]) for r in viable))>=2,rows
 print("PASS at least two viable Hunt builds per class; table: class, style, difficulty, spell, wins/3, deaths, mean successful seconds, mean effective damage, mean effective spell heal")
 b.close()
