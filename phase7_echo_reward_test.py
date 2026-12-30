"""Preview fixed reward amounts, defeat once, reload, reject repeat."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page()
 a.add_init_script("window.requestAnimationFrame=()=>{}")
 a.on('dialog',lambda d:d.accept())
 a.goto(Path('index.html').resolve().as_uri())
 for k in [0,1]:
  for boss in [1,2,3]:
   a.evaluate("""([k,boss])=>{start(k);p.vale=true;p.x=p.y=p.room=p.fallen=0;p.origin=null;p.dawns=1;p.light=2;p.archive={v:1,stage:'complete',clears:1,shortcut:true};p.ash={v:1,heard:3,oath:1,won:true};p.trail={...freshTrail(),clears:6};startTrail();p.fallen=63;p.trail.clears=7;p.trail.second=true;p.trail.resolved=p.trail.clean=3;trailMenu()}""",[k,boss])
   payout=a.evaluate("b=>echoRewards(trailPlan().rank,p.night,b)",boss)
   assert str(payout['gold']) in a.locator(f'button[onclick="callEcho({boss})"]').inner_text()
   gold=a.evaluate("p.gold")
   a.locator(f'button[onclick="callEcho({boss})"]').click()
   a.evaluate("world();mobs[0].arrival=0;mobs[0].phase=4;hit(mobs[0],9999999)")
   assert a.evaluate("p.fallen===127&&save()")
   assert a.evaluate("p.gold")==gold+payout['gold']
   raw=a.evaluate("encode(p)")
   a.reload()
   a.evaluate("k=>start(k)",k)
   assert a.evaluate("encode(p)")==raw
   a.evaluate("world();callEcho(1);world()")
   assert a.evaluate("!mobs.length&&p.fallen===127&&p.gold")==gold+payout['gold']
   print('PASS payout preview, award, reload, no duplicate',k,boss,payout,flush=True)
 b.close()
