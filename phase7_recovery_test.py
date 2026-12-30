"""Fault isolation and equipped-character rendering on both actual entry points."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for file in ('index.html','knight.html'):
  a=b.new_page(viewport={'width':393,'height':770},has_touch=True,is_mobile=True,accept_downloads=True)
  errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.goto(Path(file).resolve().as_uri()+'?hero=knight&classic=1')
  a.wait_for_function('live&&time>.1')
  records=a.evaluate("""()=>{let n=0;for(let style=0;style<4;style++)for(let q=0;q<5;q++){p.style=style;p.worn[2]=[2,q,3,0];for(let x of [0,1100,2300,3100]){p.vale=false;p.x=cx=x;p.y=cy=0;draw();n++}}return n}""")
  assert records==80 and not errors
  a.evaluate("p.gold=786;p.l=6;save()")
  raw=a.evaluate("localStorage.getItem(active(0))")
  a.evaluate("()=>{draw=()=>{p.gold=123;throw Error('synthetic frame failure')};return true}")
  a.locator('#recovery').wait_for(state='visible')
  assert a.evaluate("runtimeFault&&!live&&!save()")
  assert a.evaluate("localStorage.getItem(active(0))")==raw
  with a.expect_download() as d:a.get_by_text('Download last saved hero').click()
  assert Path(d.value.path()).read_text()==raw
  with a.expect_navigation(wait_until='load'):a.get_by_text('Retry in Classic mode').click()
  a.wait_for_function("typeof live!=='undefined'&&live&&low&&!runtimeFault&&p.gold===786")
  assert not errors,errors
  print('PASS',file,records,'equipped renders; injected frame fault, byte-identical download and safe reload',flush=True)
  a.close()
 b.close()
