"""Isolated Chapter II browser regression. No user saves or physical hardware used."""
import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=["--enable-unsafe-swiftshader"])
 a=b.new_page(viewport={"width":844,"height":390},has_touch=True)
 a.add_init_script("window.requestAnimationFrame=()=>{}")
 a.on("dialog",lambda d:d.accept())
 errors=[]
 a.on("pageerror",lambda e:errors.append(e.stack))
 a.goto(Path("index.html").resolve().as_uri())
 js=a.evaluate
 old=json.loads(Path("first-light-2026-12-30.json").read_text())
 for hero in old:
  a.set_input_files("#file",dict(name="old.json",mimeType="application/json",buffer=json.dumps(hero).encode()))
  a.wait_for_function("!busy")
  assert js("JSON.parse(encode(snapshot()))")==hero
 for k in [0,1]:
  js("k=>{start(k);p.dawns=1;p.light=2;p.x=0;p.y=0;p.l=7;p.hp=life();p.room=0;p.fallen=0;p.origin=null;delete p.archive;save();enterLight();p.fallen=7;save()}",k)
  js("enterArchive(false)")
  assert js("p.room===4&&!p.archive")
  js("p.x=0;p.y=-235;archiveMenu()")
  a.get_by_text("Enter the Drowned Archive",exact=True).tap()
  assert js("p.room===5&&p.archive.stage==='sluice'&&!p.archive.shortcut")
  js("world();openSluice()")
  assert js("p.archive.stage==='sluice'&&mobs.length===0")
  js("p.x=0;p.y=128;archiveMenu()")
  a.get_by_text("Open sluice",exact=True).tap()
  js("world();mobs[0].arrival=0;draw()")
  assert js("p.archive.stage==='causeway'&&mobs[0].archive==='serpent'")
  js("mobs[0].wait=0;archiveFight(mobs[0],.01);draw()")
  assert js("mobs[0].cast.kind==='ripple'")
  js("hit(mobs[0],99999);save()")
  assert js("p.fallen===1&&p.archive.stage==='keeper'&&p.floorLoot.some(x=>x.zone===6)")
  a.reload()
  js("k=>{start(k);world()}",k)
  assert js("p.room===5&&p.fallen===1&&p.archive.stage==='keeper'&&mobs.length===0")
  js("p.x=0;p.y=-235;archiveMenu()")
  a.get_by_text("Descend to the keeper",exact=True).tap()
  js("world();mobs[0].arrival=0;draw()")
  assert js("p.room===6&&p.archive.stage==='keeper'&&mobs[0].archive==='keeper'")
  assert js("""()=>{let m=mobs[0];m.phase=0;m.wait=0;p.x=230;shield=0;archiveFight(m,.01);let h=p.hp;draw();archiveFight(m,3);if(p.hp!==h)return false
  m.phase=0;m.wait=0;p.x=0;shield=0;archiveFight(m,.01);archiveFight(m,3);return p.hp<h}""")
  js("p.hp=life();mobs[0].phase=0;mobs[0].wait=0;p.x=0;shield=0;archiveFight(mobs[0],.01);cd[1]=0;act(1);archiveFight(mobs[0],3)")
  assert js("riposte===2.5&&p.hp===life()")
  js("low=true;draw();low=false;hit(mobs[0],99999);save();draw()")
  assert js("p.archive.stage==='complete'&&p.archive.clears===1&&p.archive.shortcut&&p.floorLoot.some(x=>x.zone===7)")
  a.reload()
  js("k=>{start(k);world();archiveMenu()}",k)
  assert js("p.room===6&&p.fallen===1&&p.archive.shortcut&&mobs.length===0")
  a.get_by_text("Return to the sanctuary",exact=True).tap()
  assert js("p.room===0&&here()&&p.archive.shortcut&&p.floorLoot.some(x=>x.zone===7)")
  exported=js("encode(snapshot())")
  # A fresh browser profile, not a query-string alias sharing production storage.
  c=b.new_context(viewport={"width":390,"height":844},has_touch=True)
  f=c.new_page()
  f.add_init_script("window.requestAnimationFrame=()=>{}")
  f.on("dialog",lambda d:d.accept())
  f.on("pageerror",lambda e:errors.append(e.stack))
  f.goto(Path("index.html").resolve().as_uri())
  f.set_input_files("#file",dict(name="archive.json",mimeType="application/json",buffer=exported.encode()))
  f.wait_for_function("!busy")
  assert f.evaluate("JSON.parse(encode(snapshot()))")==json.loads(exported)
  f.reload()
  assert f.evaluate("k=>slots[k]",k)==json.loads(exported)
  f.evaluate("k=>{start(k);archiveMenu()}",k)
  f.get_by_text("Use sanctuary shortcut",exact=True).tap()
  assert f.evaluate("p.room===5&&p.archive.stage==='causeway'&&p.archive.shortcut")
  c.close()
  print("PASS class",k,"Court, sluice, serpent, keeper, tide, evade, reload, export/import, shortcut and loot")
 assert not errors,errors
 b.close()
