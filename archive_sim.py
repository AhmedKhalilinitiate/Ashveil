"""Scripted Archive combat across all seven styles and both difficulties.
These are deterministic logic seeds, not human clears or frame-rate metrics.
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=["--enable-unsafe-swiftshader"])
 a=b.new_page()
 a.add_init_script("""let seedSim=1;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296);window.requestAnimationFrame=()=>{}""")
 a.goto(Path("index.html").resolve().as_uri())
 rows=a.evaluate("""()=>{
 save=()=>true;sound=false;let out=[]
 for(let k of [0,1])for(let style of (k?[0,1,2]:[0,1,2,3]))for(let night of [false,true]){
   let wins=0,serpents=0,total=0,evades=0
   for(let seed=1;seed<=5;seed++){
    seedSim=seed;start(k);p.style=style;p.night=night;p.l=7;p.gear=[3,2,1];p.hp=life();p.dawns=1;p.light=2
    p.origin=[0,0,true];p.vale=true;p.room=5;p.fallen=0;p.archive={v:1,stage:'causeway',clears:0,shortcut:false}
    p.x=0;p.y=205;relocate('Archive seeded simulation')
    for(let i=0;i<5500&&live&&archiveRoom();i++){
     let m=mobs.find(e=>e.hp>0)
     if(m){
      let z=m.cast
      if(z?.kind==='tide'&&ArchiveRules.dangerAt(z,p)){target=ArchiveRules.nearestShelf(p)}
      else if(z?.kind==='tide'&&!ArchiveRules.dangerAt(z,p)){target=null;if(dist(m)<=range())act(3)}
      else if(z&&ArchiveRules.dangerAt(z,p)){
       if(z.t<.16){act(1);evades++}
       else if(z.kind==='current')target={x:p.x,y:clamp(z.center.y+(p.y>=z.center.y?1:-1)*(z.halfWidth+23),-245,245)}
       else if(z.kind==='ripple'){let a=atan2(p.y-z.center.y,p.x-z.center.x);target={x:clamp(z.center.x+cos(a)*(z.radius+28),-340,340),y:clamp(z.center.y+sin(a)*(z.radius+28),-245,245)}}
      }else{target=m;if(dist(m)<174)act(2)}
      if(p.hp<life()*.58)act(0)
     }
     step(.02);total+=.02
     if(p.room===5&&clearRoom()){serpents++;p.x=0;p.y=-235;enterKeeper()}
     if(p.room===6&&clearRoom()){wins++;break}
    }
   }
   out.push([stance()[0],night?'Nightfall':'Hunt',serpents,wins,+(total/5).toFixed(2),evades])
 }
 return out
 }""")
 for row in rows: print(row,flush=True)
 assert len(rows)==14,rows
 assert all(row[2]>=4 and row[3]>=4 for row in rows if row[1]=="Hunt"),rows
 print("PASS each Hunt style clears both encounters in at least 4/5 seeds; Nightfall measured separately")
 b.close()
