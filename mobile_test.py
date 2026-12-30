"""Run with python mobile_test.py after building knight.html."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'))
 for w,h in [(393,873),(844,390)]:
  a=b.new_page(viewport=dict(width=w,height=h),has_touch=True,is_mobile=True,device_scale_factor=2.75)
  a.set_default_timeout(9000)
  errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.add_init_script("""window.structuredClone=undefined; window.WebGLRenderingContext=undefined; window.WebGL2RenderingContext=undefined""")
  a.goto(Path('knight.html').resolve().as_uri())
  js=a.evaluate
  print(w,errors,js("document.querySelector('#stage').textContent"),flush=True)
  a.wait_for_function('document.querySelector("#starting").hidden&&live&&p.k===0&&time>.2')
  assert js('!engine&&low&&info.textContent.includes("Cinder Knight")')
  assert js('new Set(g.getImageData(W/2-30,H/2-70,60,70).data).size>100')
  if os.getenv("SCREENSHOTS"):a.screenshot(path=f'knight{w}.jpg')
  a.touchscreen.tap(w//2+64,h//2+12)
  a.wait_for_function('p.x>18')
  a.locator('#actions button').nth(1).tap()
  assert js('cd[1]>0')
  js('p.gold=786;p.l=6;save()')
  a.reload()
  a.wait_for_function('live&&p.gold===786&&p.l===6&&time>.15')
  a.locator('#bag').tap()
  a.get_by_text('Resume',exact=True).tap()
  assert js('live') and not errors, errors
  print('PASS canvas, walk, roll, saved progress and resume',flush=True)
  a.close()
