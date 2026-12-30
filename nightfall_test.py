"""Verify difficulty selection, save compatibility, elite rewards and telegraphed attacks."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 page=b.new_page(viewport={'width':920,'height':600},has_touch=True)
 errors=[]
 page.on('pageerror',lambda e:errors.append(e.stack))
 page.add_init_script("window.requestAnimationFrame=()=>{}")
 page.goto(Path('index.html').resolve().as_uri())
 js=page.evaluate
 js('start(0);menu()')
 page.get_by_role('button',name='Settings',exact=True).tap()
 page.get_by_text('Difficulty · Hunt',exact=True).tap()
 page.get_by_text('Enter Nightfall',exact=True).tap()
 assert js('p.night&&decode(encode(p)).night&&decode(JSON.stringify(fresh(0))).night===false')
 assert js("""()=>{try{decode(JSON.stringify({...p,night:1}));return false}catch{return true}}""")
 page.reload()
 js('start(0);sound=false;p.l=7;p.hp=life();advanceRoom();world();changeHunt()')
 assert js('p.night&&mobs.filter(m=>m.elite).length===2')
 js('for(let i=0;i<121;i++)step(.02);draw()')
 assert js('mobs.some(m=>m.bolt)')
 if os.getenv('SCREENSHOTS'):page.screenshot(path='storm.jpg')
 assert js("""()=>{
 let m=mobs.find(m=>m.bolt);p.x=m.bolt.x;p.y=m.bolt.y;shield=0;let hp=p.hp,before=wounds
 storm(m,1.3)
 if(p.hp>=hp||wounds!==min(4,before+1))return false
 for(let i=0;i<6;i++)injury(1)
 if(wounds!==4)return false
 evade={x:p.x,y:p.y,time};dodgeTest(m,[{x:p.x,y:p.y,r:53}])
 if(wounds||riposte<=0)return false
 m.type=2;m.guard=time+.8;m.cast={t:.8};m.hp=500
 hit(m,10,true)
 if(m.guard||m.cast)return false
 p.floorLoot=[];hit(m,2000)
 return p.floorLoot.length===1&&p.floorLoot[0].a[1]>=2
 }""")
 js('save()')
 page.reload()
 assert js('start(0);world();p.night&&p.room===1&&p.floorLoot.length===1&&mobs.length===3')
 assert not errors,errors
 print("PASS difficulty toggle, legacy migration, elite bolt, wounds, guard break, loot and chamber reload")
