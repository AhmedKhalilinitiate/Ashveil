"""Regression for first-frame failure with a Focus equipped in Glacier Ruins."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'))
 for page in sys.argv[1:] or ('knight.html','index.html'):
  a=b.new_page(viewport=dict(width=393,height=770),has_touch=True,is_mobile=True,device_scale_factor=2.75)
  a.set_default_timeout(12000)
  errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.goto(Path(page).resolve().as_uri()+'?hero=knight&classic=1')
  a.wait_for_function('live&&time>.1')
  assert a.evaluate('''()=>{p.x=2300;p.y=0;p.vale=false;p.seed=31415;p.gold=786;p.l=6;p.worn[2]=[2,2,3,0];return save()}''')
  a.reload()
  a.wait_for_function('live&&p.gold===786&&p.l===6&&p.worn[2]?.[2]===3&&zone()===2')
  a.wait_for_timeout(600)
  print(page,errors,a.evaluate('[p.x,p.y,time,regions[zone()]]'),flush=True)
  assert not errors,errors
  a.wait_for_function('time>.25&&info.textContent.includes("Cinder Knight")')
  if os.getenv('SCREENSHOTS'):a.screenshot(path=page+'.jpg')
  a.touchscreen.tap(270,390)
  a.wait_for_function('p.x>2310')
  assert not errors,errors
  print('PASS equipped hero walks',flush=True)
  a.close()
