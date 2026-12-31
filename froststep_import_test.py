"""Import old-build exports through the file input, then verify a reload. Use isolated contexts."""
from playwright.sync_api import sync_playwright
import os,sys
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'))
 for k in [0,1]:
  a=b.new_page()
  a.add_init_script('window.requestAnimationFrame=()=>0')
  a.goto(Path(sys.argv[1]).resolve().as_uri())
  raw=a.evaluate(f'start({k});p.gold=217;p.style=2;p.kills=12;p.xp=23;encode(snapshot())')
  a.close()
  a=b.new_page()
  a.add_init_script('window.requestAnimationFrame=()=>0')
  a.goto(Path('index.html').resolve().as_uri())
  a.set_input_files('#file',dict(name='hero.json',mimeType='application/json',buffer=raw.encode()))
  a.wait_for_function('!!p && live',polling=100,timeout=3500)
  assert a.evaluate('raw=>localStorage.getItem(active(p.k))===raw',raw)
  a.reload()
  assert a.evaluate(f'start({k});[p.k,p.style,p.gold,p.kills,p.xp]')==[k,2,217,12,23]
  print('restored and reloaded',k)
  a.close()
 b.close()
