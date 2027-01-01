"""Disposable public Classic hero: export/import synthetic rank23 starting fixture, actual kill to rank2 then mastered cast. In-page evaluations read-only; no real user save or fixture mutation after import."""
import os,time,json,hashlib,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path('live-playtest');root.mkdir(exist_ok=True)
url='https://ahmedkhalilinitiate.github.io/Ashveil/?classic=1&hero=knight&v='+os.getenv('ASHVEIL_RELEASE','techniques')
with urllib.request.urlopen(url,timeout=40) as r:raw=r.read()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()=='3fa6889ec962a3aa9aace99bd38e3b0d7adf23ae'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)
 errors=[];a.on('pageerror',lambda e:errors.append(str(e)));a.on('dialog',lambda d:d.accept())
 a.goto(url,wait_until='domcontentloaded');a.wait_for_function('typeof p!=="undefined"&&live&&time>0',timeout=30000)
 j=a.evaluate
 def state():
  return j("""()=>({x:p.x,y:p.y,l:p.l,xp:p.xp,kills:p.kills,skill:p.skill,banner:$('levelCelebration').textContent,hp:p.hp,maxhp:life(),mana:p.mp,live,levelVisible:!$('levelCelebration').hidden,techniqueReady,now:time,nearest:mobs.filter(m=>m.hp>0&&!(m.arrival>0)&&dist(m)<620&&!obstruction(p,m)).sort((a,b)=>dist(a)-dist(b)).map(m=>({x:m.x,y:m.y,d:dist(m),screen:place(m.x,m.y,34)}))[0]||null,cast:!!queued?.technique,fault:runtimeFault,modal:modal.hidden?'':panel.innerText.slice(0,160)})""")
 def walk(dx,dy,ms):
  keys=(['a' if dx<0 else 'd'] if abs(dx)>.25 else [])+(['w' if dy<0 else 's'] if abs(dy)>.25 else [])
  for key in keys:a.keyboard.down(key)
  a.wait_for_timeout(ms)
  for key in keys:a.keyboard.up(key)
 def approach(v,n,ms=250):
  d=max(1,n['d']);walk((n['x']-v['x'])/d,(n['y']-v['y'])/d,ms)
 # Export a disposable fresh hero, import a synthetic rank23 pre-mastery fixture via real UI.
 a.locator('#bag').tap();a.get_by_role('button',name='Settings',exact=True).click();a.get_by_role('button',name='Save & heroes',exact=True).click()
 with a.expect_download() as dl:a.get_by_role('button',name='Export save',exact=True).click()
 source=json.loads(dl.value.path().read_text());fixture=dict(source,l=8,skill=23,xp=0,x=0,y=0,hp=220)
 a.set_input_files('#file',dict(name='pre-mastery-disposable.json',mimeType='application/json',buffer=json.dumps(fixture).encode()))
 a.wait_for_function('p.skill===23&&live&&time>0',timeout=30000)
 a.screenshot(path=str(root/'fresh-01-pre-mastery.png'))
 assert ' II' not in a.locator('#weaponTechnique').get_attribute('aria-label')
 print('LIVE_SYNTHETIC_START',state(),flush=True)
 walk(-1,0,1200)
 start=time.monotonic();level_seen=False
 while time.monotonic()-start<60:
  v=state()
  if v['fault'] or not v['live']:raise RuntimeError(v)
  if v['skill']>=24:
   assert v['levelVisible'] and 'Weapon mastery II' in v['banner'],v
   assert ' II' in a.locator('#weaponTechnique').get_attribute('aria-label')
   a.screenshot(path=str(root/'fresh-02-level-up.png'))
   print('LIVE_ACTUAL_MASTERY',v,flush=True);level_seen=True;break
  if v['hp']<v['maxhp']*.55:a.keyboard.press('q')
  if a.locator('.evade-now').count():a.keyboard.press('Space')
  n=v['nearest']
  if n and n['d']>100:approach(v,n)
  elif not n:walk(-1 if v['x']>-490 else 1,0,200)
  else:
   a.keyboard.down('j');a.wait_for_timeout(180);a.keyboard.up('j')
 assert level_seen
 # Stop basic input. Actual L/touch technique requires target and no queued attack.
 cast_seen=False;start=time.monotonic()
 while time.monotonic()-start<40:
  v=state()
  if not v['live'] or v['fault']:raise RuntimeError(v)
  if v['hp']<v['maxhp']*.6:a.keyboard.press('q')
  n=v['nearest']
  if not n:walk(-1 if v['x']>-490 else 1,0,220);continue
  if n['d']>145:approach(v,n);continue
  a.locator('#weaponTechnique').tap()
  a.wait_for_timeout(100)
  if state()['techniqueReady']>state()['now']:
   a.wait_for_function('fx.some(f=>f.techArt&&f.targets.length>0)',timeout=4000)
   hit_count=j('fx.find(f=>f.techArt&&f.targets.length>0).targets.length')
   a.screenshot(path=str(root/'fresh-03-technique.png'))
   print('LIVE_ACTUAL_TECHNIQUE',state(),'actual target count',hit_count,flush=True);cast_seen=True;break
  a.wait_for_timeout(160)
 assert cast_seen
 before=state()
 a.locator('#bag').tap()
 a.get_by_role('button',name='Settings',exact=True).click()
 a.get_by_role('button',name='Save & heroes',exact=True).click()
 with a.expect_download() as dl:a.get_by_role('button',name='Export save',exact=True).click()
 exported=json.loads(dl.value.path().read_text())
 assert exported['skill']==before['skill'] and exported['l']==before['l'] and exported['xp']==before['xp'] and exported['kills']==before['kills']
 a.reload();a.wait_for_function('typeof p!=="undefined"&&live&&time>0',timeout=30000)
 after=state()
 assert after['skill']==before['skill'] and ' II' in a.locator('#weaponTechnique').get_attribute('aria-label') and after['l']==before['l'] and after['xp']==before['xp'] and after['kills']==before['kills'] and not after['levelVisible'],(before,after)
 assert not errors,errors
 a.screenshot(path=str(root/'fresh-04-reload.png'))
 print('LIVE_ACTUAL_LEVEL_RELOAD',before,after,flush=True)
 (root/'fresh-mastery-report.json').write_text(json.dumps({'before':before,'after':after,'errors':errors},indent=2))
 b.close()
