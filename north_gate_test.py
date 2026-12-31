"""Exercise the real controls and motion solver with ambient combat isolated."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for w,h,touch in [(360,800,True),(844,390,True),(1200,740,False)]:
  a=b.new_page(viewport=dict(width=w,height=h),is_mobile=touch,has_touch=touch,reduced_motion='reduce')
  errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.55')
  a.goto(Path('index.html').resolve().as_uri()+('?classic=1' if touch else ''))
  js=a.evaluate
  js("""()=>{
   sound=false
   const simulate=world
   world=()=>{}
   window.setup=(k=1,s=2,x=-810,y=405)=>{
    slots[k]=fresh(k);start(k);p.style=s;p.vale=true;p.hunt=8;p.kills=8;paintActions()
    p.x=cx=x;p.y=cy=y;shield=dash=swing=vx=vy=speed=0;queued=target=focus=null
    simulate();mobs=mobs.filter(e=>e.id==='king')
    notice.textContent='';hudText()
   }
   window.tick=n=>{for(let i=0;i<n;i++)step(.02);hudText()}
   setup();draw()
  }""")
  def go():
   if touch:a.locator('#northHunt').tap(timeout=2500)
   else:a.keyboard.press('g')
  assert js('!northHunt.hidden&&northHunt.offsetHeight>=44')
  go()
  assert js('tick(15);draw();!!target?.gateOrder')
  if os.getenv('CAPTURE'):a.screenshot(path=f'gate-{w}.jpg')
  go()
  assert js('!target')
  go()
  a.keyboard.down('a');js('tick(1)');a.keyboard.up('a')
  assert js('!target')
  go()
  if touch:a.locator('#actions button').nth(1).tap()
  else:a.keyboard.press('Space')
  assert js('!target&&dash>0')
  js('setup();p.hunt=7;hudText()')
  assert js('northHunt.hidden')
  js('setup();p.room=1;hudText()')
  assert js('northHunt.hidden')
  for k,s in [(0,i) for i in range(4)]+[(1,i) for i in range(3)]:
   js(f'setup({k},{s})')
   go()
   assert js('tick(300);northHunt.hidden&&!target&&mobs[0].arrival<=0&&mobs[0].hp===mobs[0].max'),js('[p.x,p.y,target?.x,northHunt.hidden,mobs[0].arrival,mobs[0].hp,mobs[0].max]')
  js('setup(1,2,0,-616);target=mobs[0];tick(26)')
  assert js('mobs[0].arrival<1.65')
  if not touch:
   stuck=js("""()=>{
    let bad=[],total=0
    for(let x=-1400;x<=1400;x+=200)for(let y=-1000;y<=1000;y+=200){
     if(hypot(x,y+266)<=290)continue
     setup(1,2,x,y);GateHunt.toggle();total++
     for(let j=0;j<620&&target;j++)step(.02)
     if(dist(mobs[0])>290)bad.push([x,y,p.x,p.y])
    }
    return [total,bad]
   }""")
   print(stuck[0],len(stuck[1]),stuck[1][:3],flush=True)
   assert not stuck[1]
  assert not errors,errors
  print('PASS',w,flush=True)
  a.close()
 b.close()
