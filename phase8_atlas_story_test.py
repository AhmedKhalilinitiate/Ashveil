"""Cartography and story checks, with actual desktop and mobile screenshots."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageOps,ImageDraw
import base64,os
root=Path('atlas-proof'); root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for src,w,h in [('index.html',844,540),('knight.html',390,844)]:
  a=b.new_page(viewport={'width':w,'height':h},has_touch='knight' in src)
  a.add_init_script('window.requestAnimationFrame=()=>{}')
  errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
  a.goto(Path(src).resolve().as_uri())
  a.evaluate("start(0);sound=false;p.vale=true;p.x=0;p.y=0;p.abyss=null;p.room=0;document.getElementById('starting')?.setAttribute('hidden','');atlasMenu()")
  assert a.locator('svg[data-atlas-secret]').count()==0
  assert a.locator('[data-atlas-secret]').count()==0
  assert a.locator('[data-atlas-marker=current]').get_attribute('transform')=='translate(1500 1060)'
  assert a.get_by_text('Hollow Crypt · north · 940 map units').is_visible()
  a.screenshot(path=str(root/f'{src}-hidden.png'))
  a.evaluate("p.x=-650;p.y=820;abyssFind();atlasMenu()")
  assert a.locator('[data-atlas-secret=revealed]').is_visible()
  assert a.locator('[data-atlas-marker=current]').get_attribute('transform')=='translate(850 1880)'
  assert a.get_by_text('Godfall stair · Nearby').is_visible()
  assert a.get_by_text('Secret discovered',exact=False).is_visible()
  a.screenshot(path=str(root/f'{src}-discovered.png'))
  a.get_by_text('Read the Chronicle of the First Sky').click()
  assert a.get_by_text('The buried oath').is_visible()
  assert a.get_by_text('The stonebound',exact=True).count()==0
  a.evaluate("p.abyss.cleared=2;p.origin=[-650,820,true];p.room=11;p.x=0;p.y=209;atlasMenu()")
  assert a.locator('[data-atlas-marker=return]').get_attribute('transform')=='translate(850 1880)'
  a.get_by_text('Read the Chronicle of the First Sky').click()
  assert a.get_by_text('The hollow warden',exact=True).is_visible()
  assert a.get_by_text('The unmaking',exact=True).count()==0
  assert a.evaluate("document.querySelector('#panel').scrollWidth<=document.querySelector('#panel').clientWidth+1")
  assert not errors,errors
  a.close()
 b.close()
names=['index.html-hidden.png','index.html-discovered.png','knight.html-hidden.png','knight.html-discovered.png']
canvas=Image.new('RGB',(1000,780),'#10151b')
d=ImageDraw.Draw(canvas)
for i,name in enumerate(names):
 im=Image.open(root/name).convert('RGB')
 im.thumbnail((485,360))
 x=(i%2)*500+(500-im.width)//2;y=(i//2)*390+24
 canvas.paste(im,(x,y));d.text(((i%2)*500+8,(i//2)*390+4),name,fill='#e5d8ac')
out=root/'Ashveil-Atlas-Story.jpg';canvas.save(out,quality=75)
encoded=base64.b64encode(out.read_bytes()).decode()
for i in range(0,len(encoded),7000):print('ATLAS_B64:'+encoded[i:i+7000],flush=True)
