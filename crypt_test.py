"""Synthetic save tests and playable combat simulations for both classes."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
    page=browser.new_page(viewport={'width':980,'height':620},has_touch=True)
    errors=[]
    page.on('pageerror',lambda e:errors.append(e.stack))
    page.goto(Path('index.html').resolve().as_uri())
    page.set_default_timeout(25000)
    js=page.evaluate
    js('start(0);p.l=6;p.hp=life();p.x=56;p.y=-829;menu()')
    page.get_by_role('button',name='Journey',exact=True).click()
    page.get_by_text('Hollow Crypt',exact=True).first.click()
    page.get_by_text('Enter crypt',exact=True).click()
    page.wait_for_function('mobs.length===4')
    if os.getenv('SCREENSHOTS'):page.screenshot(path='crypt.jpg')
    js('mobs[0].arrival=0;hit(mobs[0],10000);take(p.floorLoot[0]);menu()')
    page.reload()
    page.locator('#classes button').first.tap()
    page.wait_for_function('mobs.length>0')
    assert js('[p.room,p.fallen,mobs.length,p.pack.length]')==[1,1,3,1]
    js('inventory()')
    page.get_by_text('Equip',exact=True).first.tap()
    js('paths()')
    page.get_by_text('Keen edge',exact=False).first.tap()
    page.get_by_text('Execution',exact=False).first.tap()
    assert js('[p.tree,p.worn.filter(Boolean).length]')==[3,1]
    if os.getenv('SCREENSHOTS'):page.screenshot(path='paths.jpg')
    assert js("""()=>{let a={x:-188,y:110};collide(a);return a.x===-152&&!!obstruction({x:80,y:110},{x:300,y:110})}""")
    result=js("""()=>{
    let out=[];Math.random=()=>.45
    for(let k of [0,1]){
      if(k===1){start(1);p.x=56;p.y=-829;p.l=6;p.hp=life();advanceRoom()}
      resume();p.gear=[3,2,1];p.flask=3
      for(let i=1;i<=3;i++){
        for(let n=0;n<2100&&live&&!clearRoom();n++){
          let near=mobs.filter(m=>m.hp>0).sort((x,y)=>dist(x)-dist(y))[0]
          if(near){target=near;if(dist(near)<174)act(2);if(p.hp<life()*.6)act(0)}
          step(.02)
        }
        if(!clearRoom())return [false,k,i,p.hp,p.x,p.y,mobs.map(m=>[m.hp,m.x,m.y])]
        advanceRoom()
      }
      out.push([k,p.room,p.runs,p.x,p.y,p.pack[0][1],p.pack.length])
    }return out}""")
    print(result,errors)
    assert all(row[:6]==[k,0,1,56,-829,3] for k,row in enumerate(result))
    js('inventory()')
    if os.getenv('SCREENSHOTS'):page.screenshot(path='items.jpg')
    assert not errors,errors
    js('p.gold=1000;p.pack=[[2,1,2,3],[1,2,5,1]];equipAt(0);temper(2);sellAt(0)')
    assert js('[p.worn[2],p.gold,p.pack.length]')==[[2,2,4,3],932,0]
    js('advanceRoom();p.fallen=15;p.pack=Array.from({length:24},()=>[0,1,2,1]);advanceRoom()')
    assert js('[p.room,p.pack.length,clearRoom()]')==[1,24,True]
    js('sellAt(0);resume();p.x=0;p.y=-240;step(.02);draw()')
    assert js('[p.room,p.pack.length,p.pack[0][1]]')==[2,24,2]
    assert not errors,errors
    print('PASS both classes, chamber recovery, equipment, paths, blocked projectiles, cache protection and gate transition')
