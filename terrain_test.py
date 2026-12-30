"""Run from repository root with Python Playwright and Chromium."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
    page=browser.new_page(viewport={'width':860,'height':540},has_touch=True)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(Path('index.html').resolve().as_uri())
    page.set_default_timeout(30000)
    page.evaluate('start(0)')
    page.wait_for_function('!!engine')
    results=page.evaluate("""()=>{
      let hits=[], accuracy=[], areas=[]
      for(let [x,y] of [[0,0],[1040,0],[-1010,0],[0,-750],[0,680]]){
        p.x=cx=x;p.y=cy=y;world();engine.begin();areas.push(biome())
        let pt=place(x,y);accuracy.push(dist(engine.pick(...pt)))
      }
      for(let i of [6,7,8]){
        mobs=[];fields=[];p.hp=life();shield=chill=0
        p.x=0;p.y=700;spawn(-170,700,i,0)
        let m=mobs[0];m.home={x:m.x,y:m.y};m.wait=0;m.hp=m.max=90
        monster(m,.02)
        let count=m.cast.spots?.length||1
        for(let k=0;k<85;k++)monster(m,.02)
        if(i===7)step(.01)
        hits.push([i,count,p.hp<life(),fields.length,chill>0])
      }
      fields=[];mobs=[];p.x=cx=1010;p.y=cy=200;p.hp=life();save()
      return {hits,accuracy,areas}
    }""")
    print(results)
    assert max(results['accuracy'])<10
    assert len(set(results['areas']))==5
    assert results['hits']==[[6,7,True,0,False],[7,1,True,1,False],[8,3,True,0,True]]
    page.reload()
    page.locator('#classes button').first.tap()
    assert page.evaluate('[p.x,p.y,p.vale]')==[1010,200,True]
    page.evaluate('low=true;draw()')
    assert page.evaluate('depth.hidden')
    assert not errors,errors
    print('PASS 3D picking, five areas, charge, poison, chill, eastern save reload, classic mode')
