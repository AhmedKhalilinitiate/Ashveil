from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page(viewport={'width':920,'height':600},has_touch=True)
 errors=[]
 a.on('pageerror',lambda e:errors.append(e.stack))
 a.goto(Path('index.html').resolve().as_uri())
 js=a.evaluate
 js('window.requestAnimationFrame=()=>{};start(0)')
 a.wait_for_timeout(450)
 js('start(0);heading=1.14;draw()')
 print(js('[!!engine,!!view3()]'),errors)
 js("""()=>{let rand=Math.random;Math.random=()=>0;spawn(78,15,4,0);let m=mobs[0];hit(m,9999);if(m.hp!==m.max)throw Error('premature hit');m.arrival=0;hit(m,9999);Math.random=rand;if(p.floorLoot.length!==1)throw Error("missing drop");p.floorLoot=[];scatter(m,true,0);save();draw()}""")
 assert js('[p.floorLoot.length,p.pack.length,p.floorLoot[0].a[1]]')==[1,0,4]
 a.screenshot(path='floor.jpg')
 a.reload()
 js('window.requestAnimationFrame=()=>{};start(0);draw()')
 a.wait_for_timeout(600)
 js('draw()')
 x,y=js('[tagsOnFloor[0].X,tagsOnFloor[0].Y]')
 a.touchscreen.tap(x,y)
 assert js('[p.floorLoot.length,p.pack.length,p.pack[0][1]]')==[0,1,4]
 js('equipAt(0);resume();p.pack=Array.from({length:24},()=>[0,2,5,2]);scatter(p,true);take(p.floorLoot[0]);save()')
 assert js('p.worn.some(v=>v?.[1]===4)&&p.floorLoot.length===1&&decode(encode(p)).worn.some(v=>v?.[1]===4)')
 js('p.pack.pop();take(p.floorLoot[0]);save()')
 assert js('p.pack.length===24&&!p.floorLoot.length')
 assert not errors,errors
 print('PASS spawn protection, Unique drop, reload, touch pickup, equip, full pack, serialization')
