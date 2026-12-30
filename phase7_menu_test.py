"""Real pause-menu captures and layout/navigation assertions at target screen sizes."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
root=Path('menu-screenshots');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for version,path in [('before',sys.argv[1]),('after','index.html'),('mobile','knight.html')]:
  for w,h in [(360,800),(390,844),(844,390),(1366,768)]:
   a=b.new_page(viewport={'width':w,'height':h},has_touch=w<1000)
   a.add_init_script("window.requestAnimationFrame=()=>{}")
   errors=[]
   a.on('pageerror',lambda e:errors.append(str(e)))
   a.goto(Path(path).resolve().as_uri())
   a.evaluate("""()=>{if(!p)start(0);low=true;document.getElementById('starting')?.setAttribute('hidden','');draw();menu()}""")
   if version=='before':
    print('OLD menu button count',w,h,a.locator('#panel button').count(),flush=True)
    a.screenshot(path=str(root/f'{version}-{w}x{h}.png'));a.close();continue
   for section in ['Character','Journey','Settings']:
    a.get_by_role('button',name=section,exact=True).click()
    assert a.evaluate("""()=>{let r=document.querySelector('.pause-footer button').getBoundingClientRect(),body=document.querySelector('.pause-body');return r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth&&body.scrollWidth<=body.clientWidth+1}"""),(version,w,h,section)
    assert a.locator('.pause-card').count()<=6
    assert a.get_by_role('button',name='Resume',exact=True).is_visible()
    assert a.get_by_role('button',name=section,exact=True).get_attribute('aria-pressed')=='true'
    a.screenshot(path=str(root/f'{version}-{w}x{h}-{section}.png'))
   a.get_by_text('Save & heroes',exact=True).click()
   assert a.locator('#panel').get_by_text('Save vault',exact=True).is_visible()
   a.get_by_role('button',name='Back',exact=True).click()
   a.get_by_text('Audio · 100%',exact=True).click()
   a.get_by_role('button',name='Back',exact=True).click()
   a.get_by_role('button',name='Character',exact=True).click()
   a.get_by_text('Talents & forge',exact=True).click()
   assert a.get_by_text('Gear upgrades',exact=True).is_visible()
   a.get_by_role('button',name='Back',exact=True).click()
   a.get_by_role('button',name='Resume',exact=True).click()
   assert a.evaluate('live&&!runtimeFault')
   assert not errors,errors
   print('PASS',version,w,h,'all 3 tabs, no horizontal overflow, visible Resume, saves/audio/talents flow')
   a.close()
 b.close()
