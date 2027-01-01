"""Aftertone eligibility and mark expiry in isolated #32 fixture."""
from pathlib import Path
import os,sys,json
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'p1-journey'))
from browser_test import attach
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for classic in (False,True):
  for k in (0,1):
   p=b.new_page(viewport={'width':390,'height':844},has_touch=True)
   attach(p,'index.html',classic)
   r=p.evaluate("""k=>{
     start(k);sound=false;frame(0);draw();p.x=cx=-160;p.y=cy=-90;world();let m=mobs.find(m=>m.hp>0);
     m.x=p.x-30;m.y=p.y;m.arrival=0;let flag={v:1,accepted:true,bound:false,found:127,tracking:false};
     p.bell=flag; Resonance.reset(); BellJournal.perfect(m);let unbound=!Resonance.anchor()
     p.bell={...flag,bound:true}; m.arrival=1;BellJournal.perfect(m);let arrival=!Resonance.anchor()
     m.arrival=0;let hp=m.hp;m.hp=0;BellJournal.perfect(m);let dead=!Resonance.anchor();m.hp=hp;
     m.x=p.x-500;BellJournal.perfect(m);m.x=p.x-30;let far=!Resonance.anchor()
     const original=obstruction;obstruction=()=>true;BellJournal.perfect(m);obstruction=original;let blocked=!Resonance.anchor()
     p.vale=false;BellJournal.perfect(m);p.vale=true;let domain=!Resonance.anchor()
     const before=time;BellJournal.perfect(m);let allowed=Resonance.anchor()===m
     time=before+3.9;BellJournal.perfect(m);let prior=Resonance.anchor()===m
     time=before+4.01;let noRefresh=!Resonance.anchor()
     return {unbound,arrival,dead,far,blocked,domain,allowed,prior,noRefresh,classic:!view3()}
   }""",k)
   assert all(v for a,v in r.items() if a!='classic') and r['classic']==classic,r
   print(k,classic,json.dumps(r),flush=True);p.close()
 b.close()
