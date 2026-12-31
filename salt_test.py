"""Salt Meridian, two-stage attack, timed drops and durable import coverage."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for page,w,h in [('index.html',1000,630),('knight.html',390,844)]:
  a=b.new_page(viewport=dict(width=w,height=h),has_touch=True)
  errs=[];a.on('pageerror',lambda e:errs.append(str(e)))
  a.add_init_script("window.requestAnimationFrame=()=>0;Math.random=()=>.6")
  a.goto(Path(page).resolve().as_uri())
  js=a.evaluate
  js("""()=>{
   sound=false;start(0);frame(0);p.vale=true;p.kills=4;p.x=cx=12;p.y=cy=1090
   window.tick=n=>{for(let i=0;i<n;i++)step(.02)}
   world();tick(80);notice.textContent='';draw();hudText()
  }""")
  assert js('biome()==="Salt Meridian"&&!!mobs.find(m=>m.tidekeeper&&m.elite)')
  assert js('!!view3()')==(page=='index.html')
  if os.getenv('CAPTURE'):a.screenshot(path='meridian-'+page+'.jpg',quality=88)
  js('atlasMenu()')
  assert a.locator('[data-salt=meridian]').count()==1
  assert js('resume();p.x=cx=0;p.y=cy=1340;save()')
  a.reload()
  assert js('start(0);p.vale&&p.y===1340&&biome()==="Salt Meridian"')
  js("""()=>{
   world();window.v=mobs.find(m=>m.tidekeeper);mobs=[v]
   p.y=cy=1490;notice.textContent='';v.wait=0;v.arrival=shield=0;v.cast=null;p.hp=life()
   tideFight(v,.02);frame(0);window.hp0=p.hp;draw();hudText()
  }""")
  assert js('v.cast.inner===69')
  if os.getenv('CAPTURE'):a.screenshot(path='eye-'+page+'.jpg',quality=88)
  assert js('tideFight(v,1.31);p.hp===hp0&&!v.cast.inner')
  assert js('tideFight(v,1.01);p.hp<hp0&&!v.cast')
  js("""()=>{
    p.hp=life();shield=0;v.wait=0;tideFight(v,.02);p.x+=100;tideFight(v,1.31)
  }""")
  assert js('p.hp<hp0')
  assert js('shield=0;p.hp=life();tideFight(v,1.01);p.hp===hp0')
  assert js('v.hp=1;hit(v,9999);p.floorLoot.some(d=>d.a[1]>=2&&d.seconds===undefined)')
  assert not errs,errs
  print('PASS',page,flush=True)
  a.close()
 b.close()
