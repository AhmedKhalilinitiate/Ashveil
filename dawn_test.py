"""Browser checks for First Light progression, both renderers and spell persistence."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page(viewport={'width':990,'height':650},has_touch=True)
 errors=[]
 a.on('pageerror',lambda e:errors.append(e.stack))
 a.add_init_script('window.requestAnimationFrame=()=>{}')
 a.goto(Path('index.html').resolve().as_uri())
 js=a.evaluate
 js('start(0);p.l=6;p.x=82;p.y=44;p.hp=life();menu()')
 a.get_by_role('button',name='Journey',exact=True).tap()
 a.get_by_text('Court of First Light · Chapter I',exact=True).tap()
 a.get_by_text('Enter court',exact=True).tap()
 js('world();mobs.forEach(m=>m.arrival=0);draw()')
 assert js('view3()&&dawn()&&mobs.length===2')
 if os.getenv('SCREENSHOTS'):a.screenshot(path='watchers.jpg')
 js('hit(mobs[0],9999);menu()')
 a.reload()
 js('start(0);world()')
 assert js('[p.room,p.fallen,mobs.length]')==[4,1,1]
 js('mobs[0].arrival=0;hit(mobs[0],9999);world();window.deity=mobs[0];deity.arrival=0;deity.wait=0;shield=0;dawnFight(deity,.01);draw()')
 if os.getenv('SCREENSHOTS'):a.screenshot(path='eclipse.jpg')
 assert js("""()=>{let m=deity,h=p.hp;p.x=m.cast.x;p.y=m.cast.y;dawnFight(m,2);if(h!==p.hp)return false
 m.phase=0;m.wait=0;dawnFight(m,.01);dawnFight(m,2);return p.hp<h}""")
 js('low=true;draw();low=false;hit(deity,9999);world();draw();temple()')
 assert js('clearRoom()&&p.dawns===1&&p.light===2&&p.floorLoot.length===1')
 a.get_by_text('Still water',exact=False).first.tap()
 a.get_by_text('Return with the dawn',exact=True).tap()
 a.reload()
 js('start(0)')
 assert js('[p.room,p.x,p.y,p.dawns,p.light,p.floorLoot[0].zone]')==[0,82,44,1,0,5]
 assert js("""()=>{for(let k of [0,1]){
 start(k);p.dawns=1
 for(let i=0;i<3;i++){
 p.light=i;p.hp=30;p.rune=1;mobs=[];spawn(p.x+40,p.y,2,1);let m=mobs[0];m.arrival=0;m.hp=5000
 queued={area:true};strike()
 if(Math.abs(p.hp-(30+life()*[.12,0,.06][i]))>.001)return false
 let base=power()*2.3*[1,1.3,1.15][i]*1.35
 if(![Math.round(base),Math.round(base*1.8)].includes(5000-m.hp))return false
 }}return true}""")
 assert not errors,errors
 print('PASS entry, Watcher recovery, eclipse safe zone and damage, classic, victory, return, spell effects and loot')
