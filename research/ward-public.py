"""Actual public L/touch Aegis at sanctuary using a disposable imported test hero; no in-page state mutation."""
import os,json,hashlib,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('live-playtest');out.mkdir(exist_ok=True)
base='https://ahmedkhalilinitiate.github.io/Ashveil/'
expected='cc3fe2f47831b17974e56d3b2e7a13013b167d63'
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
  fresh=export();fixture=dict(fresh,l=8,skill=24,xp=0,style=2,x=0,y=0,hp=220,mp=100,boss=1,kills=4,bell=dict(v=1,accepted=True,found=127,bound=True,tracking=False))
  a.set_input_files('#file',dict(name='disposable-ward.json',mimeType='application/json',buffer=json.dumps(fixture).encode()))
  a.wait_for_function('p.skill===24&&p.style===2&&live&&p.bell?.bound',timeout=30000)
  btn=a.locator('#weaponTechnique')
  assert 'Aegis II' in btn.get_attribute('aria-label')
  if mode=='desktop':a.keyboard.press('l')
  else:btn.tap()
  a.wait_for_function('techWardUntil>time&&document.querySelector("#weaponTechnique").classList.contains("ward-active")',timeout=10000)
  status=btn.locator('small').text_content();assert status.startswith('Ward ') and 'CD ' in status
  a.wait_for_function('techWardUntil>time&&techWardUntil-time<1.2',timeout=10000)
  assert btn.locator('small').text_content().startswith('Ward ')
  a.screenshot(path=str(out/f'{mode}-ward-persistent.png'))
  a.wait_for_function('techWardUntil<=time&&!document.querySelector("#weaponTechnique").classList.contains("ward-active")',timeout=10000)
  assert btn.locator('small').text_content().startswith('CD ')
  a.screenshot(path=str(out/f'{mode}-ward-expired.png'))
  saved=export();assert saved['bell']['bound'] and saved['style']==2 and saved['skill']==24
  a.reload();a.wait_for_function('!!p&&live&&p.bell?.bound&&p.style===2&&p.skill===24',timeout=30000)
  assert 'Ward' not in a.locator('#weaponTechnique small').text_content()
  assert not errs,errs
  print('LIVE WARD PASS',mode,status,'expiry, no replay, bound save reload',flush=True)
  a.close()
 b.close()
