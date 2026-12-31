"""Check pickup order, pack limits, tap targets and durable recovery on both pages."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for page,w,h in [('index.html',1200,740),('index.html',320,640),('knight.html',390,844),('knight.html',844,390)]:
  a=b.new_page(viewport=dict(width=w,height=h),has_touch=True,is_mobile=w<900)
  a.set_default_timeout(5000)
  errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.6')
  a.goto(Path(page).resolve().as_uri())
  js=a.evaluate
  js("""()=>{
   sound=false;start(0);frame(0);p.vale=true;p.kills=6
   p.pack=Array.from({length:22},()=>[2,1,1,0])
   p.floorLoot=[{x:0,y:0,a:[0,1,8,0],zone:0,seconds:15},
    {x:20,y:0,a:[1,2,9,1],zone:4,seconds:2},
    {x:30,y:0,a:[2,1,6,3],zone:0,seconds:4}]
   for(let i=0;i<9;i++)scatter({x:-50+i*15,y:2,elite:true})
   draw()
  }""")
  assert js('tagsOnFloor[0].d.seconds===4')
  js('lost()')
  assert js('!live&&panel.scrollWidth<=panel.clientWidth&&panel.querySelector(".loot-line em").textContent==="2s"')
  assert js('Array.from(panel.querySelectorAll("button")).every(b=>b.offsetHeight>=44)')
  if os.getenv('CAPTURE'):a.screenshot(path=f'loot-{w}.jpg',quality=90)
  rescue=a.get_by_role('button',name='Collect timed · 2 of 3',exact=True)
  if w>900:rescue.press('Enter')
  else:rescue.tap()
  assert js('p.pack.length===24&&p.pack[0][2]===9&&p.pack[1][2]===6&&p.floorLoot.length===10')
  assert js('!panel.querySelector(".loot-rescue")&&panel.textContent.includes("Pack full")&&p.floorLoot[0].seconds===15')
  assert js('collectTimed();p.pack.length===24&&p.gold===0&&p.floorLoot.filter(d=>!d.seconds).length===9')
  a.reload()
  assert js('start(0);frame(0);p.pack.length===24&&p.floorLoot.length===10&&p.floorLoot[0].seconds===15')
  js('p.pack.pop();lost()')
  a.get_by_role('button',name='Collect',exact=True).nth(1).tap()
  assert js('p.pack.length===24&&p.floorLoot.filter(d=>d.seconds===15).length===1&&p.floorLoot.length===9')
  js('resume();expireDrops(15)')
  assert js('p.floorLoot.length===8&&p.pack.length===24')
  assert not errors,errors
  print('PASS',page,w,flush=True)
  a.close()
 b.close()
