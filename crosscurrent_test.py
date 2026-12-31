"""Exercise both waves independently of hero damage output."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=['--enable-unsafe-swiftshader'])
 for page,w,h in [('index.html',1100,690),('knight.html',390,844)]:
  for k in range(2):
   a=b.new_page(viewport=dict(width=w,height=h),has_touch=True)
   errors=[]
   a.on('pageerror',lambda e:errors.append(str(e)))
   a.add_init_script("window.requestAnimationFrame=()=>0;Math.random=()=>.6")
   a.goto(Path(page).resolve().as_uri())
   j=a.evaluate
   j("""k=>{sound=false;start(k);frame(0);p.vale=true;p.y=1440;p.kills=4;world();step(.02)
   window.v=mobs.find(m=>m.tidekeeper);mobs=[v];v.hp=v.max*.49
   v.x=0;v.y=1340;p.x=cx=0;p.y=cy=1440;v.wait=v.arrival=shield=0
   p.hp=life();window.hp0=p.hp;tideFight(v,.02);draw();hudText()}""",k)
   assert j('v.cast.breaker&&v.cast.spots.length===7')
   if os.getenv('CAPTURE'):a.screenshot(path=f'crest-{k}-{w}.jpg')
   assert j('p.x+=65;p.y+=65;tideFight(v,1.17);v.cast.second&&v.cast.x===0&&v.cast.y===1440&&p.hp===hp0')
   assert j('tideFight(v,.85);!v.cast&&p.hp===hp0&&!Resonance.anchor()')
   assert j('v.wait=0;tideFight(v,.02);v.cast.inner===69')
   assert j('v.cast=null;v.wait=0;p.x=0;p.y=1440;tideFight(v,.02);evade={x:p.x,y:p.y,time};p.x=70;p.y+=65;tideFight(v,1.17);tideFight(v,.85);Resonance.anchor()===v&&p.hp===hp0')
   assert j('v.cast=breakerCast(p.x,p.y,0,false);shield=0;tideFight(v,1.17);p.hp<hp0')
   # Spells leave the opening intact. One weapon hit consumes it.
   j('v.hp=500;v.openUntil=time+1.65;hit(v,20);draw()')
   assert j('v.hp===480&&v.openUntil>time')
   assert j('hit(v,20,false,undefined,true);draw();v.hp===450&&v.openUntil===0')
   assert j('hit(v,20,false,undefined,true);v.hp===430')
   assert j('v.openUntil=time;hit(v,20,false,undefined,true);v.hp===410')
   j("""()=>{for(const kind of ['sword','twins','shield','pistol','staff','wands','lance']){
    impact(v,true,kind);draw()
   }reduced=true;draw()}""")
   assert not errors,errors
   print('PASS',page,k)
   a.close()
 b.close()
