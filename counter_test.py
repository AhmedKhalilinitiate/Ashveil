"""Playwright smoke tests for rigging, movement, held controls and combat timing."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page(viewport={'width':390,'height':844},has_touch=True)
 errors=[]
 a.on('pageerror',lambda e:errors.append(e.stack))
 a.goto(Path('index.html').resolve().as_uri())
 js=a.evaluate
 js('window.requestAnimationFrame=()=>{};start(0)')
 a.wait_for_timeout(450)
 print(js("""()=>{
 let out=[]
 for(let k of [0,1]){
 start(k);p.x=cx=340;p.y=cy=300;draw()
 let body=engine.rig(),bones=body.skeleton.bones
 if(!body.isSkinnedMesh||bones.length<18)throw Error('rig')
 let old=bones[5].quaternion.clone();keys.d=1;move(.1);draw()
 if(!old.angleTo(bones[5].quaternion))throw Error('frozen')
 keys={};p.x=cx=340;vx=vy=speed=0;shield=0;face=0;p.mp=40
 spawn(300,300,4,'king');let m=mobs.at(-1);m.arrival=0;m.wait=0
 foe(m,.02);m.cast.t=.1;act(1)
 for(let i=0;i<6;i++){time+=.02;move(.02);foe(m,.02)}
 if(!riposte||p.hp!==life()||p.mp!==55)throw Error('perfect evade')
 dash=0;queued={area:false,angle:Math.PI};combo=1;let hp=m.hp;strike()
 if(riposte||(k?!shots[0].surge:hp-m.hp<2*power()))throw Error('counter')
 m.wait=0;p.x=340;shield=0;foe(m,.02)
 if(m.cast.inner!==74)throw Error('ring')
 m.cast.t=.01;foe(m,.02);if(p.hp!==life())throw Error('ring center')
 m.wait=0;foe(m,.02);if(!m.cast.spots)throw Error('line')
 p.y=383;m.cast.t=.01;foe(m,.02);if(p.hp!==life())throw Error('sidestep')
 m.wait=0;m.cast={x:p.x,y:p.y,r:80,t:.01,duration:.9};foe(m,.02)
 if(p.hp===life())throw Error('missing damage')
 out.push([bones.length,body.geometry.attributes.position.count])
 }
 start(0);mobs=[];spawn(184,0,2,0);mobs[0].arrival=0;draw()
 return out
 }"""))
 a.keyboard.down('j')
 js('for(let i=0;i<12;i++)step(.02)')
 assert js('p.x>10&&assisted===target&&!!target')
 a.keyboard.up('j')
 js('step(.02);draw()')
 assert js('!target')
 a.locator('#actions button').nth(1).tap()
 assert js('dash>0')
 if os.getenv('SCREENSHOTS'):a.screenshot(path='phonecheck.jpg')
 assert js("""()=>{for(let n of [0,1,2]){setCamera(n);let t={x:p.x+35,y:p.y-80};if(dist(t,engine.pick(...place(t.x,t.y)))>3)return false}return true}""")
 assert not errors,errors
 print('PASS both hero skins, movement, dodge, counter, ring, line, hold and release, touch evade')
