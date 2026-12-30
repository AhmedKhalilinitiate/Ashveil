"""Actual browser screenshots in idle, anticipation, hit and death states."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
from io import BytesIO
import os
root=Path('boss-screenshots');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for mode,file in [('webgl','index.html'),('classic','knight.html')]:
  a=b.new_page(viewport={'width':844,'height':540},has_touch=True)
  a.add_init_script("window.requestAnimationFrame=()=>{}")
  errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
  a.goto(Path(file).resolve().as_uri())
  a.evaluate("""()=>{if(!p)start(0);p.vale=true;p.x=0;p.y=120;cx=cy=0;time=5;reduced=false;hud.hidden=true;document.getElementById('starting')?.setAttribute('hidden','');draw()}""")
  assert a.evaluate('!!view3()')==(mode=='webgl')
  for typ in [1,2,3]:
   a.evaluate("""typ=>{time=5;mobs=[];fallenBodies=[];fx=[];spawn(0,-70,4,0);let m=mobs[0];m.divine=['','Oruun','Neris','Vael'][typ];if(typ===2)m.archive='keeper';if(typ===3)m.vael=true;m.hp=m.max=200;m.home={x:m.x,y:m.y};m.arrival=0;m.pace=0;m.facing=1.57;m.hit=0;focus=null;draw()}""",typ)
   imgs=[]
   for state in ['idle','windup','hit','death']:
    a.evaluate("""state=>{let m=mobs[0];if(state==='windup')m.cast={x:0,y:120,r:55,duration:1,t:.2,leap:m.type===5,bash:m.type===2};if(state==='hit'){m.cast=null;m.hit=.12}if(state==='death'){m.hp=0;fallenBodies=[{...m,died:time-.22,hit:0,pace:0,cast:null}]}draw()}""",state)
    raw=a.screenshot(path=str(root/f'{mode}-{typ}-{state}.png'))
    imgs.append(Image.open(BytesIO(raw)).convert('RGB'))
   assert all(ImageChops.difference(imgs[0],im).getbbox() for im in imgs[1:]),(mode,typ)
   assert a.evaluate('!runtimeFault')
   print('PASS',mode,typ,'idle, anticipation, hit, death screenshots differ',flush=True)
  assert not errors,errors
  a.close()
 b.close()
