"""Real keyboard and touch UI, local-only, fresh isolated browser profiles."""
import json,os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for page,touch in [('index.html',False),('knight.html',True)]:
  a=b.new_page(viewport={'width':390 if touch else 844,'height':844 if touch else 540},has_touch=touch,is_mobile=touch,accept_downloads=True)
  net=[];errors=[];a.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None);a.on('pageerror',lambda e:errors.append(str(e)))
  a.goto(Path(page).resolve().as_uri()+'?hero=knight',wait_until='load')
  a.wait_for_function('()=>!!p&&live',timeout=30000)
  if not touch:a.keyboard.press('i')
  else:a.locator('#bag').tap()
  a.get_by_role('button',name='Settings',exact=True).click()
  a.get_by_role('button',name='Display & controls',exact=True).click()
  a.get_by_role('button',name='Device diagnostics',exact=True).click()
  assert a.evaluate('Diagnostics.report()') is None
  before=a.evaluate('encode(p)')
  keys=a.evaluate('Object.keys(localStorage).sort()')
  a.get_by_role('button',name='Start new capture',exact=True).click()
  a.wait_for_timeout(700)
  if not touch:a.keyboard.press('i')
  else:a.locator('#bag').tap()
  a.get_by_role('button',name='Display & controls',exact=True).click()
  a.get_by_role('button',name='Device diagnostics',exact=True).click()
  a.get_by_role('button',name='Stop capture',exact=True).click()
  assert a.evaluate('encode(p)')==before, 'standing capture changed hero state'
  assert a.evaluate('Object.keys(localStorage).sort()')==keys
  first=a.evaluate('Diagnostics.report()')
  assert first['status']=='manual' and first['frameCount']>0 and first['renderer']['renderer'] in ['WebGL','Classic']
  a.get_by_role('button',name='Start new capture',exact=True).click()
  if not touch:a.keyboard.press('Space');a.wait_for_timeout(200);a.keyboard.press('j')
  else:
   for i in [1,3]:
    r=a.locator('#actions button').nth(i).bounding_box()
    a.touchscreen.tap(r['x']+r['width']/2,r['y']+r['height']/2)
    a.wait_for_timeout(200)
  a.wait_for_timeout(600)
  if not touch:a.keyboard.press('i')
  else:a.locator('#bag').tap()
  a.get_by_role('button',name='Display & controls',exact=True).click()
  a.get_by_role('button',name='Device diagnostics',exact=True).click()
  a.get_by_role('button',name='Stop capture',exact=True).click()
  with a.expect_download() as download:a.get_by_role('button',name='Download JSON',exact=True).click()
  f=download.value.path();r=json.loads(f.read_text())
  assert r['schema']=='ashveil.playtest.v1' and r['status']=='manual' and r['frameCount']>0
  assert r['actions'][1]['requested']>=1 and r['actions'][1]['matched']>=1
  assert r['actions'][3]['requested']>=1
  assert set(r)=={'schema','status','activeSeconds','frameCount','frameMs','simulationMs','droppedWallMs','deliberateHitStopMs','otherUnadvancedMs','renderer','rendererChanges','qualityChanges','runtimeFault','perfectEvades','actions'}
  assert not net, net
  assert not any('diag' in k.lower() or 'playtest' in k.lower() for k in a.evaluate('Object.keys(localStorage)'))
  assert not errors,errors
  a.get_by_role('button',name='Discard capture',exact=True).click();assert a.evaluate('Diagnostics.report()') is None
  a.reload();assert a.evaluate('Diagnostics.report()') is None
  # Explicitly inject a synthetic frame fault only in this isolated test.
  a.wait_for_function('()=>!!p&&live',timeout=30000)
  a.evaluate("pauseOnFault(new Error('synthetic fixture, no capture'))")
  assert a.locator('#recovery').is_visible() and not a.locator('#recoveryDiagnostics').is_visible()
  a.reload();a.wait_for_function('()=>!!p&&live',timeout=30000)
  if not touch:a.keyboard.press('i')
  else:a.locator('#bag').tap()
  a.get_by_role('button',name='Settings',exact=True).click()
  a.get_by_role('button',name='Display & controls',exact=True).click()
  a.get_by_role('button',name='Device diagnostics',exact=True).click()
  a.get_by_role('button',name='Start new capture',exact=True).click()
  a.wait_for_timeout(400)
  saved=a.evaluate('Object.entries(localStorage).sort()')
  a.evaluate("pauseOnFault(new Error('synthetic fixture, captured'))")
  assert a.locator('#recoveryDiagnostics').is_visible()
  with a.expect_download() as fault_download:a.locator('#recoveryDiagnostics').click()
  fault=json.loads(fault_download.value.path().read_text())
  assert fault['status']=='runtime-fault' and fault['runtimeFault'] and fault['frameCount']>0
  assert a.evaluate('Object.entries(localStorage).sort()')==saved
  assert not any('synthetic fixture' in str(v) for v in fault.values())
  assert not net,net
  a.reload();assert a.evaluate('Diagnostics.report()') is None
  print('RECOVERY_CAPTURE',page,'synthetic fault with/without capture, direct download, no raw error or storage mutation',flush=True)
  print(page,'actual UI capture/stop/download/touch-or-keyboard/discard/reload/no network/no save mutation',r,flush=True)
  a.close()
 b.close()
