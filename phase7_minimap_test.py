"""Compare actual composited map pixels and cache invalidation on isolated browser profiles."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
from io import BytesIO
import sys,os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 imgs=[]
 for path in sys.argv[1:3]:
  a=b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=1)
  a.add_init_script("window.requestAnimationFrame=()=>{}")
  errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.goto(Path(path).resolve().as_uri())
  a.evaluate("""()=>{start(0);low=true;p.vale=true;p.seed=31415;p.x=cx=100;p.y=cy=50;heading=0;time=5;mobs=[];spawn(170,180,5,0);mobs[0].arrival=0;draw()}""")
  imgs.append(Image.open(BytesIO(a.screenshot())).convert('RGB').crop((280,67,378,131)))
  if a.evaluate("typeof mapCacheBuilds!=='undefined'"):
   count=a.evaluate("mapCacheBuilds")
   a.evaluate("for(let i=0;i<30;i++){p.x+=2;draw()}")
   assert a.evaluate("mapCacheBuilds")==count
   a.set_viewport_size({'width':430,'height':844})
   a.evaluate("resize();draw()")
   assert a.evaluate("mapCacheBuilds")==count+1
   a.evaluate("draw()")
   assert a.evaluate("mapCacheBuilds")==count+1
   print('PASS static cache reused 30 frames, rebuilt once on resize',flush=True)
  assert not errors,errors
  a.close()
 diff=ImageStat.Stat(ImageChops.difference(*imgs)).mean
 print('Actual map crop before/after mean channel differences',diff,flush=True)
 assert max(diff)<4,diff
 b.close()
