"""Exercise actual browser controls with a fixed simulation clock and stationary target."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for touch in [False,True]:
  a=b.new_page(viewport=dict(width=390 if touch else 1200,height=844 if touch else 720),has_touch=touch,is_mobile=touch)
  errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.add_init_script('window.requestAnimationFrame=()=>0;let testSeed=13;Math.random=()=>((testSeed=testSeed*16807%2147483647)/2147483647)')
  a.goto(Path('index.html').resolve().as_uri()+('?classic=1' if touch else ''))
  js=a.evaluate
  dev=a.context.new_cdp_session(a)
  def point(selector,i):
   box=a.locator(selector).nth(i).bounding_box()
   return dict(x=box['x']+box['width']/2,y=box['y']+box['height']/2,id=i+1)
  def send(kind,*points):
   dev.send('Input.dispatchTouchEvent',dict(type=kind,touchPoints=list(points)))
  def press(i,steer=False):
   if touch:
    points=[]
    if steer:
     stick=point('#stick',0)
     stick['y']-=35
     send('touchStart',stick)
     points.append(stick)
    send('touchStart',*points,point('#actions button',i))
   else:
    if steer:a.keyboard.down('w')
    a.keyboard.down('j' if i==3 else 'Space')
  def release(i):
   if touch:send('touchEnd')
   else:
    a.keyboard.up('j' if i==3 else 'Space')
    a.keyboard.up('w')
  js("""()=>{
    sound=false;world=()=>{}
    window.tick=n=>{for(let i=0;i<n;i++)step(.02)}
    window.setup=(k,s)=>{
     slots[k]=fresh(k);start(k);p.style=s;p.vale=true;paintActions()
     shield=swing=dash=speed=vx=vy=face=combo=0;queued=focus=target=null;fields=[]
     p.x=cx=-470;p.y=cy=0;spawn(p.x+70,p.y,2,34)
     Object.assign(mobs[0],{arrival:0,hp:5000,max:5000,stun:time+10})
     notice.textContent='';draw()
    }
    window.warn=()=>{mobs[0].cast={x:p.x,y:p.y,r:65,t:.20,duration:.88};draw()}
  }""")
  for k,s in [(0,i) for i in range(4)]+[(1,i) for i in range(3)]:
   js(f'setup({k},{s})')
   press(3)
   row=js("""()=>{
    if(!queued)throw Error('attack')
    let cd0=cd[3],contact=0,release=0
    for(let i=1;i<=55;i++){
     tick(1)
     if(!release&&!queued)release=i
     if(!contact&&mobs[0].hp<5000)contact=i
     if(combo===2)return [stance()[0],release,contact,i,cd0]
    }
   }""")
   release(3)
   print(touch,row,flush=True)
   assert row and row[1]==7 and row[2]>=7 and abs(row[3]*.02-row[4])<.021
   js('warn()')
   q=js('FrostStep.landing()')
   assert bool(q)==(k==1 and s==2)
   if q and os.getenv('CAPTURE'):a.screenshot(path=f'blink-{touch}.jpg')
   press(1)
   release(1)
   assert js('!queued&&dash===.235&&cd[1]===1.65')
   js('tick(12)')
   if q:assert js('q=>dist(q)<.001',q)
  js('setup(1,2);warn()')
  press(1,True)
  release(1)
  assert js('tick(12);p.y< -136'),js('[direction,p.x,p.y]')
  js('setup(1,2);warn();fields=[{...FrostStep.landing(),r:50,t:2}]')
  assert js('dist(fields[0],FrostStep.landing())>58')
  assert js("mobs[0].cast=null;fields=[{x:p.x,y:p.y,r:79,t:3}];dist(fields[0],FrostStep.landing())>87")
  assert js('fields=[];p.x=-1450;mobs[0].x=-1380;warn();FrostStep.landing().x>=-1490')
  assert js('p.x=-270;p.y=-148;mobs[0].x=-200;mobs[0].y=-148;warn();!obstruction(p,FrostStep.landing(),36)')
  assert js('mobs[0].type=4;!FrostStep.landing()')
  assert js('mobs[0].type=2;duel={};!FrostStep.landing()')
  assert not errors,errors
  a.close()
 b.close()
