"""Exercise combat timing directly, with rendering checked in both modes."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=['--enable-unsafe-swiftshader'])
 a=b.new_page(viewport={'width':844,'height':390},has_touch=True)
 a.add_init_script("window.requestAnimationFrame=()=>{}")
 errors=[]
 a.on('pageerror',lambda e:errors.append(e.stack))
 a.goto(Path('index.html').resolve().as_uri())
 js=a.evaluate
 js("""start(0);sound=false;save=()=>true
 window.ensure=(pass,msg)=>{if(!pass)throw Error(msg)}
 window.setup=(type,d=140)=>{
  mobs=[];p.x=cx=500;p.y=cy=400;vx=vy=dash=0;shield=riposte=0;p.hp=life();evade=null
  spawn(500-d,400,type,1);let m=harden(mobs[0]);m.arrival=m.wait=m.leapWait=m.blockWait=0
  foe(m,.02);return m
 }
 window.advance=(m,n)=>{while(n--){time+=.02;foe(m,.02)}}
 """)
 print(js("""()=>{
 let losses=[]
 for(let d of [83,144,201]){
  let m=setup(5,d);ensure(m.cast.leap,'no pounce')
  advance(m,22);ensure(m.x===500-d&&posture(m).coil>.98,'coil')
  advance(m,7);ensure(Math.abs(posture(m).arc-1)<.001,'apex')
  advance(m,6);ensure(p.hp===life()&&m.x<485,'early damage')
  advance(m,1);ensure(p.hp<life()&&!m.cast&&m.x===485&&posture(m).rest===1,'impact '+JSON.stringify([m,p.hp,life(),posture(m)]))
 }
 let m=setup(5);advance(m,30);evade={x:p.x,y:p.y,time};shield=.2;advance(m,6)
 ensure(riposte&&p.hp===life(),'evade')
 m=setup(5);p.y+=97;advance(m,36);ensure(p.hp===life()&&m.y===400,'homing')
 m=setup(5);m.x=280;m.y=260;p.x=421;p.y=260;m.cast=null;m.leapWait=0;foe(m,.02);ensure(!m.cast,'pillar')
 m.y=p.y=296;foe(m,.02);ensure(m.cast?.leap,'open lane');advance(m,36);ensure(p.hp<life(),'lane miss')
 p.style=2
 for(heading of [0,Math.PI]){m=setup(5);advance(m,36);losses.push(life()-p.hp)}
 ensure(losses[0]>losses[1],'block '+losses)
 m=setup(5);for(let i=1;i<4;i++){spawn(360,400+i*9,5,i);let w=harden(mobs.at(-1));w.arrival=w.leapWait=0;foe(w,.02)}
 for(let i=0;i<36;i++){time+=.02;for(let w of mobs)foe(w,.02);makeSpace(.02)}
 ensure(mobs.every(w=>w.landed===time&&Number.isFinite(w.x)),'pack')
 return losses
 }"""))
 assert not errors,errors
 print(js("""()=>{
 let m=setup(2);ensure(m.cast.bash&&m.guard>time,'brace')
 advance(m,34);ensure(m.x===360,'guard slid')
 advance(m,9);ensure(p.hp===life(),'early bash')
 advance(m,1);ensure(p.hp<life()&&m.x===464,'bash contact')
 m=setup(2);hit(m,1,true);ensure(!m.cast&&!m.guard&&posture(m).hit>0,'break')
 m=setup(3,201);ensure(m.cast.spots.length===2,'twin')
 p.x+=112;advance(m,44);ensure(p.hp===life(),'early hex')
 advance(m,1);ensure(p.hp<life(),'second mark')
 m=setup(3);p.y+=90;advance(m,45);ensure(p.hp===life(),'escape')
 for(let k of [2,3,5]){
  m=setup(k);m.hp=0;impact(m,false);time+=.25
  ensure(posture(fallenBodies.at(-1)).fall>.5,'fall')
  time+=.65;battleFrame(.02);ensure(!fallenBodies.length,'cleanup')
 }
 return 'Guard, break, twin marks, recovery and cleanup passed'
 }"""))
 js("""notice.textContent='';fx=[];embers=[];wince=0;focus=null;p.style=0
 let wolf=setup(5,132);for(let [x,y,k] of [[625,425,2],[555,279,3]]){
 spawn(x,y,k,5);let m=harden(mobs.at(-1));m.arrival=m.wait=m.blockWait=0;foe(m,.02)}
 for(let m of mobs)advance(m,19);draw()""")
 for w,h in [(844,390),(360,800),(390,844),(1366,768)]:
  a.set_viewport_size({'width':w,'height':h})
  for classic in [False,True]:
   js('v=>{low=v;resize();draw();ensure(!!view3()!==v,"renderer")}',classic)
   if os.getenv('SCREENSHOTS'):a.screenshot(path=f'phase2-{w}-{int(classic)}.jpg')
 js('low=false;mobs[1].x=p.x;mobs[1].y=p.y+26;draw();ensure(engine.rig().children.some(c=>c.isSkinnedMesh&&c.visible),"occluded hero")')
 if os.getenv('SCREENSHOTS'):a.screenshot(path='crowd.jpg')
 js("""menu()""")
 a.get_by_role("button",name="Settings",exact=True).tap()
 a.get_by_text("Display & controls",exact=True).tap()
 a.get_by_text("Effects · Full",exact=True).tap()
 assert js("reduced&&localStorage.getItem('ashReduced')==='1'")
 js('resume();draw()')
 a.reload()
 assert js('reduced')
 assert not errors,errors
 print('PASS four sizes, WebGL, Classic, crowd, persistent reduced effects')
 import json
 a.on('dialog',lambda d:d.accept())
 for hero in json.loads(Path('first-light-2026-12-30.json').read_text()):
  a.set_input_files('#file',dict(name='old.json',mimeType='application/json',buffer=json.dumps(hero).encode()))
  a.wait_for_function('!busy')
  assert js('JSON.parse(encode(snapshot()))')==hero,'import mismatch'
  a.reload()
  assert js('k=>slots[k]',hero['k'])==hero,'reload mismatch'
 print('PASS both First Light exports including Watchers, style, relics, loot and spells')
 js('start(0);low=true;draw()')
 a.keyboard.down('d')
 assert js('keys.d')
 a.keyboard.up('d')
 a.mouse.move(830,390)
 a.mouse.down(button='right')
 assert js('!!steering')
 a.mouse.up(button='right')
 a.mouse.move(831,390)
 assert js('!steering')
 print(js("""async()=>{
 let old=audio;sound=true
 for(let type of [2,3,5])for(let side of [-1,1]){
  let ctx=new OfflineAudioContext(2,48000,48000)
  // Queue the actual sound graph before the offline clock starts.
  audio=new Proxy(ctx,{get(target,key){
   if(key==='state')return 'running'
   const value=target[key]
   return typeof value==='function'?value.bind(target):value
  }})
  cue({type,x:p.x+side*160,y:p.y},false)
  let out=await ctx.startRendering(),energy=i=>out.getChannelData(i).reduce((s,v)=>s+v*v,0)
  if(!(energy(side>0?1:0)>energy(side>0?0:1)*2))throw Error('stereo '+type)
 }
 audio=old;return 'PASS keyboard, right mouse and stereo direction for all three cues'
 }"""))
 assert not errors,errors
