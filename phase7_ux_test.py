"""Keyboard menu/action handling and local audio preferences on both builds."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for file in ('index.html','knight.html'):
  a=b.new_page(viewport={'width':393,'height':770},has_touch=True,is_mobile=True)
  errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.goto(Path(file).resolve().as_uri()+'?hero=knight&classic=1')
  a.wait_for_function('live&&time>.1')
  a.locator('#bag').focus()
  a.keyboard.press('Enter')
  assert a.evaluate('!live&&document.activeElement===panel')
  a.keyboard.press('Tab')
  assert a.evaluate('panel.contains(document.activeElement)')
  a.keyboard.press('Shift+Tab')
  assert a.evaluate('panel.contains(document.activeElement)')
  a.get_by_role('button',name='Settings',exact=True).click()
  a.get_by_text('Audio · 100%',exact=True).click()
  a.get_by_role('button',name='25%',exact=True).click()
  assert a.evaluate("audioLevel===.25&&sound&&localStorage.getItem('ashAudio')==='0.25'")
  a.get_by_role('button',name='Resume',exact=True).click()
  assert a.evaluate('live&&document.activeElement===bag')
  a.locator('#actions button').nth(1).focus()
  a.keyboard.press('Enter')
  assert a.evaluate('cd[1]>0')
  a.reload()
  a.wait_for_function('live&&time>.1')
  assert a.evaluate('audioLevel===.25&&sound')
  a.evaluate('menu()')
  a.get_by_role('button',name='Settings',exact=True).click()
  assert a.get_by_text('Audio · 25%',exact=True).is_visible()
  a.get_by_text('Audio · 25%',exact=True).click()
  a.get_by_role('button',name='Mute',exact=True).click()
  assert a.evaluate("audioLevel===0&&!sound&&localStorage.getItem('ashAudio')==='0'")
  assert not errors,errors
  print('PASS',file,'keyboard menu focus, tab containment, action, persisted volume and mute')
  a.close()
 b.close()
