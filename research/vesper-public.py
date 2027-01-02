"""Actual live controls with disposable imported hero; no mutation of page state."""
import os,json,hashlib,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('live-playtest');out.mkdir(exist_ok=True)
base='https://ahmedkhalilinitiate.github.io/Ashveil/'
expected='82f002b4640ef37d1d67d2de7e2f54a86e97d4b1'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for mode,size in [('desktop',(960,600)),('classic-touch',(390,844))]:
  url=base+'?hero=knight&v='+os.environ['ASHVEIL_RELEASE']+('&classic=1' if mode=='classic-touch' else '')
  with urllib.request.urlopen(url,timeout=40) as r:raw=r.read()
  assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==expected
  a=b.new_page(viewport={'width':size[0],'height':size[1]},has_touch=mode=='classic-touch',is_mobile=mode=='classic-touch',reduced_motion='reduce' if mode=='classic-touch' else 'no-preference')
  errs=[];a.on('pageerror',lambda e:errs.append(str(e)));a.on('dialog',lambda d:d.accept())
  a.goto(url,wait_until='domcontentloaded');a.wait_for_function('!!p&&live&&time>0',timeout=30000)
  assert a.evaluate('!!view3()')==(mode=='desktop')
  def export():
   a.locator('#bag').click();a.get_by_role('button',name='Settings',exact=True).click();a.get_by_role('button',name='Save & heroes',exact=True).click()
   with a.expect_download() as dl:a.get_by_role('button',name='Export save',exact=True).click()
   return json.loads(dl.value.path().read_text())
  fresh=export();fixture=dict(fresh,l=12,skill=24,tree=48,xp=0,style=3,x=0,y=1450,hp=450,mp=100,boss=8,kills=4,t=[0,11,0],bell=dict(v=1,accepted=True,found=127,bound=True,tracking=False))
  a.set_input_files('#file',dict(name='disposable-vesper.json',mimeType='application/json',buffer=json.dumps(fixture).encode()))
  a.wait_for_function('p.skill===24&&p.style===3&&p.tree===48&&live&&p.bell?.bound',timeout=30000)
  v='mobs.find(m=>m.tidekeeper&&m.hp>0)'
  a.wait_for_function(f'!!{v}&&!(({v}).arrival>0)',timeout=30000)
  def act(i,key):
   if mode=='desktop':a.keyboard.press(key)
   else:a.locator('#actions button').nth(i).tap()
  for j in range(90):
   s=a.evaluate(f'(()=>{{let m={v};return m?{{hp:m.hp,max:m.max,dist:dist(m),ph:p.hp,ready:cd[3],cast:!!m.cast}}:null}})()')
   assert s,'Vesper died before opening'
   if s['hp']<s['max']*.5:break
   if s['ph']<140:act(0,'q')
   if s['ready']<=0:act(3,'j')
   a.wait_for_timeout(350)
  else:raise AssertionError('could not reach half health')
  a.wait_for_function(f'!!({v})?.cast?.breaker',timeout=30000)
  a.screenshot(path=str(out/f'{mode}-crosscurrent.png'))
  # Observe natural waves and use actual dodge input to stay alive; no fixture edits.
  for second in ['false','true']:
   a.wait_for_function(f'!!({v})?.cast?.breaker&&({v}).cast.second==={second}&&({v}).cast.t<.21',timeout=30000)
   act(1,'Space')
   a.wait_for_timeout(230)
  # Opening is granted by the normal second-wave resolution. No basic input from here.
  a.wait_for_function(f'({v})?.openUntil>time&&dash<=0&&techniqueReady<=time&&p.mp>=activeTechnique().cost&&dist({v})<activeTechnique().reach&&!obstruction(p,{v})',polling='raf',timeout=10000)
  prior=a.evaluate(f'({v}).hp')
  a.screenshot(path=str(out/f'{mode}-open.png'))
  if mode=='desktop':a.keyboard.press('l')
  else:a.locator('#weaponTechnique').tap()
  a.wait_for_function('techniqueReady>time',timeout=4000)
  a.wait_for_function('!queued',timeout=5000)
  assert a.evaluate(f'({v})?.openUntil===0&&({v}).hp<{prior}'),'did not consume actual opening'
  a.screenshot(path=str(out/f'{mode}-consumed.png'))
  saved=export();assert saved['bell']['bound'] and saved['style']==3
  a.reload();a.wait_for_function('!!p&&live&&p.bell?.bound&&p.style===3',timeout=30000)
  assert not errs,errs
  print('LIVE VESPER PASS',mode,'actual two waves and weapon technique; save reload',flush=True)
  a.close()
 b.close()
