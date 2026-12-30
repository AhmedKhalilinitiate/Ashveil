"""Exercise real class selection, automatic launch and restore in Chromium."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 url=Path('index.html').resolve().as_uri()
 for mode in ['touch','classic','legacy','protected','restricted','desktop','gpu']:
  a=b.new_page(viewport={'width':390 if mode!='desktop' else 1140,'height':844},has_touch=True,is_mobile=mode!='desktop')
  errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.on('dialog',lambda d:d.accept())
  if mode=='legacy':a.add_init_script('window.structuredClone=undefined')
  if mode=='restricted':a.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('private')}})")
  if mode=='protected':a.add_init_script("localStorage.setItem('ashveil.2.0','unreadable')")
  if mode!='gpu':a.add_init_script("const orig=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(k,...args){return k.startsWith('webgl')?null:orig.call(this,k,...args)}")
  a.goto(url+('?hero=knight&classic=1' if mode in ['classic','protected'] else ''))
  if mode=='protected':
   assert a.locator('#panel').is_visible() and a.evaluate("localStorage.getItem('ashveil.2.0')")== 'unreadable'
  else:
   if mode=='touch':
    a.screenshot(path='homeLaunch.jpg')
    a.touchscreen.tap(53,105)
   elif mode=='desktop':a.locator('#classes button').first.click()
   elif mode!='classic':a.locator('#classes button').first.tap()
   a.wait_for_function("live&&p.k===0&&time>0&&info.textContent.includes('Cinder Knight')",timeout=20000)
   if mode=='gpu':
    assert a.evaluate('!!view3()')
    a.evaluate("engine.render=()=>{throw Error('render failure')};true")
    a.wait_for_function("low&&depth.hidden")
   if mode=='restricted':assert a.evaluate("storageDenied[0]&&!warning.hidden")
   if mode=='touch':
    a.evaluate('p.gold=132;p.l=6;save()')
    a.goto(url+'?hero=knight&classic=1')
    a.wait_for_function("live&&low&&p.l===6&&p.gold===132&&time>0")
    a.evaluate('heroSelect()')
    a.locator('#classes button').last.tap()
    assert a.evaluate('live&&p.k===1')
  assert not errors,errors
  print(mode,'passed',flush=True);a.close()
