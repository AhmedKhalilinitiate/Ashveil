"""Sunfall: deterministic input cadence, encounter, recovery and accessibility checks."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'))
 for k in [0,1]:
  a=b.new_page(viewport=dict(width=390,height=844),has_touch=True,is_mobile=True,reduced_motion='reduce')
  errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.add_init_script('window.requestAnimationFrame=()=>0;let laneSeed=13;Math.random=()=>((laneSeed=laneSeed*16807%2147483647)/2147483647)')
  a.goto(Path('index.html').resolve().as_uri()+'?classic=1&hero='+['knight','frostweaver'][k])
  js=a.evaluate
  js("""()=>{sound=false;window.tick=n=>{for(let j=0;j<n;j++)step(.02)}
    world();tick(120);draw()
    if(!reduced||!here())throw Error('settings')
  }""")
  a.keyboard.down('a')
  js('tick(33)')
  a.keyboard.up('a')
  assert js('mobs.filter(m=>m.cast).map(m=>m.id)')==[0]
  js('window.wolf=mobs.find(m=>m.id===0);for(let j=0;j<48&&wolf.cast.t>.20;j++)tick(1);draw()')
  assert js('wolf.cast.duration===.96&&!!closingThreat()&&!!document.querySelector(".evade-now")')
  assert js("document.querySelector('#huntSpeech').textContent.includes('counter')")
  a.locator('#actions button').nth(1).tap()
  js('tick(14);draw()')
  assert js('riposte>2&&p.hp===life()&&!wolf.cast&&wolf.wait>0&&!document.querySelector(".evade-now")')
  a.keyboard.down('j')
  js('for(let i=0;i<70&&!queued;i++)tick(1)')
  a.keyboard.up('j')
  assert js('queued!==null'),js('[p.x,wolf.x,dash,dist(wolf),riposte,swing]')
  js('tick(4)')
  assert js('queued!==null'),js('[p.x,wolf.x,dash,dist(wolf),riposte,swing]')
  js('tick(3)')
  assert js('!queued&&riposte===0')
  js('tick(28)')
  if js('wolf.hp>0'):
   a.keyboard.down('j');js('tick(24)');a.keyboard.up('j')
  assert js('p.kills===1&&p.floorLoot.length===1&&p.xp>0'),js('[p.x,p.y,wolf.hp,p.kills,p.xp]')
  js('draw();hudText()')
  point=js('[tagsOnFloor[0].X,tagsOnFloor[0].Y]')
  a.touchscreen.tap(*point)
  assert js('p.pack.length===1&&p.floorLoot.length===0')
  a.keyboard.down('d');js('for(let i=0;i<90&&!here();i++)tick(1)');a.keyboard.up('d')
  assert js('here()&&save()'),js('p.x')
  a.reload()
  assert js('p.pack.length===1&&p.kills===1&&here()')
  print('PASS road, dodge, counter, pickup, sanctuary, reload',k,flush=True)
  js("""()=>{sound=false;world();for(let j=0;j<120;j++)step(.02);p.x=cx=-120;p.y=cy=-30;shield=0;
   let w=mobs.find(m=>m.id===0);w.leapWait=0;foe(w,.02);if(!w.cast?.leap)throw Error('no pounce')
   let hp=p.hp
   for(let i=0;i<50&&w.cast;i++)foe(w,.02)
   if(hp-p.hp!==21||w.wait!==.66)throw Error('damage')
   let x=w.x,y=w.y;for(let i=0;i<15;i++){time+=.02;foe(w,.02)}
   if(w.x!==x||w.y!==y||w.cast)throw Error('recovery')
   p.x=-430;p.y=0;p.kills=3
   let pair=mobs.filter(m=>m.id===1||m.id===2)
   pair.forEach((m,i)=>{m.x=p.x+(i?115:-115);m.y=0;m.leapWait=0;m.cast=null;m.arrival=0;foe(m,.02)})
   if(pair.filter(m=>m.cast).length!==1||!pair[1].walk)throw Error('flank')
  }""")
  js("""()=>{mobs=[];target=null;cd=[0,0,0,0];swing=0;dash=0;p.mp=100;queued=null;act(3);command(2)
   for(let j=0;j<14;j++){time+=.02;battleFrame(.02);move(.02)}
   if(!queued?.area||p.mp!==70)throw Error('buffer')
  }""")
  for width,height in [(320,640),(390,844),(844,390),(667,375)]:
   a.set_viewport_size(dict(width=width,height=height))
   js("p.kills=0;p.l=1;resize();hudText()")
   assert js("""()=>{
    const rects=[info,goal,bag,orders,stick,...actions.children].map(n=>n.getBoundingClientRect()).filter(r=>r.width>0)
    return rects.every((r,i)=>r.width>=44&&r.height>=44&&r.left>=0&&r.right<=W&&r.bottom<=H&&rects.slice(i+1).every(t=>t.right<=r.left||t.left>=r.right||t.top>=r.bottom||t.bottom<=r.top))
   }"""),(width,js('[info,goal,bag,orders,stick,...actions.children].map(n=>{let r=n.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})'))
  assert not errors,errors
  print('PASS damage, recovery, flanking, buffered spell, four HUD sizes',k,flush=True)
  a.close()
