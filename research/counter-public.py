"""Live counter technique: real browser input and imported disposable fixture, no state injection."""
import os,json,hashlib,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('live-playtest');out.mkdir(exist_ok=True)
base='https://ahmedkhalilinitiate.github.io/Ashveil/'
expected='68023f78dd4c5ae62918fc4eafb9e7c38668570c'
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
  fresh=export();fixture=dict(fresh,l=12,skill=24,tree=48,xp=0,style=3,x=-185,y=-97,hp=220,mp=100,boss=1,kills=4,bell=dict(v=1,accepted=True,found=127,bound=True,tracking=False))
  a.set_input_files('#file',dict(name='disposable-counter.json',mimeType='application/json',buffer=json.dumps(fixture).encode()))
  a.wait_for_function('p.skill===24&&p.style===3&&p.tree===48&&live&&p.bell?.bound',timeout=30000)
  btn=a.locator('#weaponTechnique')
  assert 'Piercing shot II' in btn.get_attribute('aria-label')
  # Observe a real enemy countdown through read-only runtime state; input when the normal evade window opens.
  credit=False
  for attempt in range(6):
   a.wait_for_function('!!closingThreat()&&closingThreat().cast.t>.06',polling='raf',timeout=30000)
   if mode=='desktop':a.keyboard.press('Space')
   else:a.locator('#actions button').nth(1).tap()
   try:a.wait_for_function('riposte>0&&dash<=0',polling='raf',timeout=4000)
   except Exception:continue
   if not a.evaluate("techniqueReady<=time&&p.mp>=activeTechnique().cost&&mobs.some(m=>m.hp>0&&!(m.arrival>0)&&dist(m)<activeTechnique().reach&&!obstruction(p,m))"):continue
   a.wait_for_function("document.querySelector('#weaponTechnique small').textContent.includes('Counter')",timeout=3000)
   a.screenshot(path=str(out/f'{mode}-counter-ready.png'))
   if mode=='desktop':a.keyboard.press('l')
   else:btn.tap()
   a.wait_for_function('techniqueReady>time',timeout=3000)
   a.wait_for_function('!queued',timeout=5000)
   if a.evaluate('riposte===0&&techniqueReady-time>0&&techniqueReady-time<=activeTechnique().cool-2'):
    credit=True;break
  assert credit,'No actual positive cooldown reduction observed'
  status=a.evaluate('({riposte,cooldown:techniqueReady-time,base:activeTechnique().cool})')
  a.screenshot(path=str(out/f'{mode}-counter-spent.png'))
  saved=export();assert saved['bell']['bound'] and saved['style']==3 and saved['skill']>=24 and saved['tree']==48
  a.reload();a.wait_for_function('!!p&&live&&p.bell?.bound&&p.style===3&&p.tree===48',timeout=30000)
  assert a.evaluate('riposte===0&&techniqueReady===0')
  assert not errs,errs
  print('LIVE COUNTER PASS',mode,status,'actual perfect-evade, weapon input, save reload',flush=True)
  a.close()
 b.close()
