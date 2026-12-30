"""Browser checks for trail saves, encounter boundaries, rematches and rewards."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=['--enable-unsafe-swiftshader'])
 a=b.new_page(viewport={'width':844,'height':390},has_touch=True)
 a.add_init_script('window.requestAnimationFrame=()=>{}')
 errors=[]
 a.on('pageerror',lambda e:errors.append(e.stack))
 a.on('dialog',lambda d:d.accept())
 a.goto(Path('index.html').resolve().as_uri())
 js=a.evaluate
 def reload():
  old=js("JSON.parse(encode(p))")
  a.reload()
  assert js('k=>slots[k]',old['k'])==old
  js('k=>start(k)',old['k'])
 def shot(name):
  js('draw()')
  if os.getenv('SCREENSHOTS'):a.screenshot(path=name+'.jpg')
 def wave():
  js('world();mobs.forEach(m=>m.arrival=0);for(let m of mobs)hit(m,99999)')
  assert js("mobs.filter(m=>m.hp>0).length===1")
  js("trailTick(1);p.y=-200;trailTick(2);for(let m of mobs)hit(m,99999)")
  assert js("save()")
 for k,h in enumerate(json.loads(Path('observatory-fixtures.json').read_text())):
  a.set_input_files('#file',dict(name='hero.json',mimeType='application/json',buffer=json.dumps(h).encode()))
  a.wait_for_function('!busy',polling=50)
  assert js("JSON.parse(encode(p))")==h
  a.set_viewport_size(dict(width=390,height=844) if k else dict(width=844,height=390))
  js("resize();menu()")
  a.get_by_role("button",name="Journey",exact=True).tap()
  a.get_by_text("Shifting Wilds · Expeditions",exact=True).tap()
  a.get_by_text("Begin expedition",exact=True).tap()
  assert js("onTrail()&&p.fallen===0")
  reload()
  js("world();mobs.forEach(m=>m.arrival=0);trailTick(1);cy=p.y=70")
  shot('trail'+str(k))
  assert js("view3()&&!!warningZone")
  js('low=true;draw();low=false;hit(mobs[0],999999)')
  reload()
  assert js("world();mobs.length===2")
  wave()
  assert js('p.fallen===7&&!p.trail.second')
  reload()
  js('hudText()')
  if k:
   js('target={x:0,y:-219};for(let i=0;i<200&&!p.trail.second;i++)step(.02)')
  else:
   a.locator('#gateBtn').tap()
   a.get_by_text('Cross the ridge',exact=True).tap()
  reload()
  assert js("p.trail.second")
  js('world();p.hp=0;step(.02)')
  assert js("!live&&p.hp===life()&&p.fallen===7")
  reload()
  wave()
  assert js("p.fallen===63&&p.trail.clears===1&&p.floorLoot.at(-1).zone===9")
  reload()
  js('window.record=encode(p)')
  for i in [1,2,3]:
   js('i=>{p=decode(record);relocate("test");callEcho(i);world()}',i)
   assert js('mobs.length===1&&mobs[0].echo')==i
   js("mobs[0].arrival=mobs[0].wait=0;step(.02)")
   shot('echo'+str(i))
   js("mobs[0].phase=4;hit(mobs[0],99999);callEcho(2);world()")
   assert js("p.fallen===127&&p.trail.bosses===1&&!mobs.length&&save()")
   assert js("p.ash")==h['ash'] and js("p.archive")==h['archive'] and js("p.craft")==h['craft']
  reload()
  js('exitTrail()')
  reload()
  assert js('here()&&p.trail.clears===1&&p.trail.bosses===1')
  assert js("""()=>{let obj=JSON.parse(encode(p));obj.trail.bosses=3;try{decode(JSON.stringify(obj));return false}catch{return true}}""")
  js('startTrail();world();p.hp=life();shield=0;trailTick(1);trailTick(2)')
  assert js('p.hp<life()&&p.trail.resolved===1&&p.trail.clean===0')
  js('exitTrail()')
  js('enterArchive(true);world();draw()')
  assert js('view3()&&archiveRoom()')
  js('returnArchive(false)')
  print('PASS',k,'saves, death, both camps, all rematches, validation, exit')
 assert not errors,errors
