"""Chapter III checkpoints, old saves, arena rules and real browser controls."""
import os,json
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page(viewport={'width':390,'height':844},has_touch=True)
 a.set_default_timeout(15000)
 a.add_init_script('window.requestAnimationFrame=()=>{}')
 errors=[]
 a.on('pageerror',lambda e:errors.append(e.stack))
 a.on('dialog',lambda d:d.accept())
 js=a.evaluate
 a.goto(Path('index.html').resolve().as_uri())
 def checkpoint():
  before=js("JSON.parse(encode(snapshot()))")
  a.reload()
  assert js('k=>slots[k]',before['k'])==before
  js('k=>start(k)',before['k'])
 for k,hero in enumerate(json.loads(Path('seal-forge-fixtures.json').read_text())):
  a.set_input_files('#file',dict(name='hero.json',mimeType='application/json',buffer=json.dumps(hero).encode()))
  a.wait_for_function('!busy',polling=50)
  assert js('JSON.parse(encode(snapshot()))')==hero
  js('menu()')
  a.get_by_role('button',name='Journey',exact=True).tap()
  a.get_by_text('Observatory of Ash · Chapter III',exact=True).tap()
  a.get_by_text('Ascend to the Observatory',exact=True).tap()
  assert js("p.room===7&&p.ash.heard===0")
  checkpoint()
  js('hearAsh(0);bindAsh(1);world()')
  assert js('!p.ash.heard&&!p.ash.oath&&!mobs.length')
  for i in [k,1-k]:
   js("""i=>{target={...testimony[i]};for(let t=0;t<165;t++)step(.02);hudText()}""",i)
   assert js('i=>byTablet(i)',i)
   a.locator('#gateBtn').tap()
   a.get_by_text('Listen to '+['Oruun','Neris'][i],exact=True).tap()
   assert js('i=>!!(p.ash.heard&(1<<i))',i)
   checkpoint()
  js("target={x:0,y:0};for(let t=0;t<120;t++)step(.02);hudText()")
  a.locator('#gateBtn').tap()
  a.get_by_text(['Rekindle the sun · Heal','Release the river · Gain'][k]).tap()
  assert js('p.ash.oath')==k+1
  checkpoint()
  js('world();p.hp=0;step(.02)')
  assert js('!live&&p.hp===life()&&!p.fallen&&p.ash.oath')
  checkpoint()
  js('world();window.boss=mobs[0];boss.arrival=0;boss.wait=0;ashFight(boss,.02);draw()')
  assert js('view3()&&boss.cast.kind==="sun"')
  for w,h in [(1366,768),(844,390),(360,800),(390,844)]:
   a.set_viewport_size(dict(width=w,height=h))
   js('resize();hudText();draw()')
   assert js('orders.hidden&&gateBtn.offsetTop===64')
   if os.getenv('SCREENSHOTS'):a.screenshot(path=f'ash-{w}.jpg')
  if os.getenv('SCREENSHOTS'):a.screenshot(path='ash-phone.jpg')
  js('low=true;draw()')
  for phase in range(4):
   result=js("""i=>{
    let m=boss;m.phase=i;m.cast=null;m.wait=0;p.x=p.y=0;shield=0;ashFight(m,.02)
    let z=m.cast;let safe=z.kind==='stars'?{x:0,y:88}:z.kind==='tide'?{x:176,y:0}:z
    let bad=z.kind==='stars'||z.kind==='tide'?{x:0,y:0}:{x:320,y:220}
    if(ashUnsafe(z,safe)||!ashUnsafe(z,bad))throw Error(z.kind)
    hit(m,50000);if(!m.hp)throw Error('skipped seal')
    draw();let before=p.hp;p.x=bad.x;p.y=bad.y;ashFight(m,z.t)
    return [before-p.hp,m.phase]
   }""",phase)
   assert result[0]>0 and result[1]==phase+1,result
  js('hit(boss,99999);world();draw()')
  assert js('clearRoom()&&p.ash.won&&p.floorLoot.at(-1).zone===8&&p.floorLoot.at(-1).a[1]===4')
  checkpoint()
  before=js('[p.gold,p.kills,p.floorLoot.length]')
  js('leaveAsh();enterAsh();world();ashMenu()')
  assert js('!mobs.length&&p.ash.won')
  assert js('[p.gold,p.kills,p.floorLoot.length]')==before
  js('leaveAsh()')
  checkpoint()
  assert js('p.craft')==hero['craft']
  assert js("""()=>{let raw=JSON.parse(encode(p));raw.ash.heard=1;try{decode(JSON.stringify(raw));return false}catch{return true}}""")
  js('p.hp=40;p.mp=20;evade={x:0,y:0,time};dodgeTest({x:0,y:0},[{x:0,y:0,r:35}])')
  assert js('p.hp>40&&p.mp===35' if not k else 'p.hp===40&&p.mp===47')
  print('PASS',hero['k'],'imports, witnesses, oath, death, casts, ending, return, blessing')
 assert not errors,errors
