"""Run from the repo root with Playwright. Synthetic frame timestamps, real browser input."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),
                                 args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(has_touch=True, viewport={"width": 1000, "height": 700})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(Path("index.html").resolve().as_uri())
    js = page.evaluate
    js("window.requestAnimationFrame=()=>{};start(0);low=true;sound=false")
    page.wait_for_timeout(200)
    samples = js("""()=>{
      const render=draw, populate=world
      draw=world=()=>{}
      let rows=[]
      for(let hz of [30,60,90,120,144]){
        start(0);last=0;stride=0;keys={d:1}
        let n=0,run=count=>{while(count--)frame(++n*1000/hz)}
        run(hz);let x=p.x,lag=p.x-cx
        keys={a:1};run(hz/6)
        if(vx>-190||Math.abs(turn(heading,Math.PI))>.08)throw Error('turn')
        run(hz/3);keys={};run(hz/2)
        rows.push([hz,x,lag,p.x,cx,stride])
      }
      draw=render;world=populate
      return rows
    }""")
    print(samples)
    for col in list(zip(*samples))[1:]:
        assert max(col)-min(col)<0.25
    assert 196 < samples[0][1] < 198
    js("start(0);draw()")
    page.mouse.move(710,350)
    page.mouse.down()
    assert js("!!mouseSteer && target.x>p.x")
    page.mouse.move(290,350)
    assert js("target.x<p.x")
    page.keyboard.down("d")
    js("frame(last+25)")
    assert js("!mouseSteer&&!target&&vx>0")
    page.keyboard.up("d")
    page.mouse.up()
    js("start(0);draw()")
    page.mouse.click(630,350)
    assert js("!mouseSteer&&target.x>p.x")
    js("menu()")
    page.get_by_text("Weapon · Single sword").click()
    page.locator('button[value="guns"]').click()
    page.reload()
    js("window.requestAnimationFrame=()=>{};start(0)")
    assert js("p.style==='guns'")
    print(js("""()=>{
      let results=[]
      for(let k of [0,1]){
        start(k);p.x=p.y=0
        let old={...p};delete old.style
        if(decode(JSON.stringify(old)).style!==(k?'staff':'sword'))throw Error('migration')
        for(let side of [-1,1]){
          if(recoil(side,side,.49)<.98||recoil(-side,side,.49)!==0)throw Error('recoil')
          if(handMotion('dual',side,side)<=handMotion('dual',-side,side))throw Error('lead hand')
        }
        for(let id of ['guard','sword','dual','guns']){
          equipStyle(id);resume()
          if(decode(encode(p)).style!==id)throw Error('persistence')
          p.hp=life();injury(40)
          if(life()-p.hp!==(id==='guard'?30:40))throw Error('mitigation')
          shots=[];mobs=[];spawn(100,0,2,1)
          let m=mobs[0];m.arrival=0;m.hp=1000;cd[3]=0;act(3);strike()
          if((m.hp<1000)!==['guard','sword'].includes(id))throw Error('reach')
          if(id==='guns'){
            if(!shots[0]?.bullet)throw Error('no bullet')
            for(let i=0;i<12;i++)step(.01)
            if(m.hp>=1000)throw Error('bullet missed')
          }
          if(id==='dual'){
            m.x=60;queued={angle:0};strike()
            if(m.hp>=1000)throw Error('cuts')
          }
          results.push([k,id,cd[3]])
        }
      }
      return results
    }"""))
    page.set_viewport_size({"width":390,"height":844})
    js("start(0);draw()")
    box = page.locator("#stick").bounding_box()
    session = page.context.new_cdp_session(page)
    session.send("Input.dispatchTouchEvent", {"type":"touchStart","touchPoints":[
        {"x":box["x"]+91,"y":box["y"]+55}]})
    assert js("joy[0]>.9 && !mouseSteer")
    session.send("Input.dispatchTouchEvent", {"type":"touchEnd","touchPoints":[]})
    assert js("joy[0]===0")
    print(js("""()=>{
      let counts=[]
      for(let k of [0,1]){
        start(k)
        for(let w of weapons){
          if(!k&&w.id==='staff')continue
          equipStyle(w.id);resume();swing=.25;low=true;draw();low=false;draw()
          let rig=engine.rig(),bones=rig.skeleton.bones
          if(bones.length!==(['dual','guns'].includes(w.id)?19:18)||
            !bones.every(b=>b.matrixWorld.elements.every(Number.isFinite)))throw Error('rig '+w.id)
          counts.push([w.id,rig.geometry.attributes.position.count])
        }
      }
      return counts
    }"""))
    assert not errors, errors
    print("PASS movement, mouse, keyboard, weapon styles and saves")
