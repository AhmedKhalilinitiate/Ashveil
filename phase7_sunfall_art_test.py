"""Actual software-rendered before/after sanctuary and west-road images; isolated saves."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
import os,sys
root=Path('sunfall-screenshots');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for mode,w,h in [('webgl',1366,768),('webgl-mobile',390,844),('classic',390,844)]:
  result={}
  for name,source in [('before',sys.argv[2] if mode=='classic' else sys.argv[1]),('after','knight.html' if mode=='classic' else 'index.html')]:
   a=b.new_page(viewport={'width':w,'height':h},has_touch=w<500)
   errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
   a.add_init_script("window.requestAnimationFrame=()=>{}")
   a.goto(Path(source).resolve().as_uri())
   a.evaluate("if(!p)start(0);sound=false;reduced=true;world=()=>{};mobs=[];frame(1000)")
   a.wait_for_timeout(150)
   for scene,x,y in [('hearth',0,0),('west-road',-142,-76)]:
    data=a.evaluate("""({x,y})=>{p.x=cx=x;p.y=cy=y;draw();draw();return {mode:!!view3(),runtimeFault,pick:view3()?dist({x:x+25,y:y-28},engine.pick(...place(x+25,y-28))):0,metrics:view3()?engine.metrics():null}}""",{'x':x,'y':y})
    assert not data['runtimeFault'] and data['mode']==(mode!='classic') and data['pick']<4,data
    if name=='after':assert a.evaluate("sunfallFacets.length===27&&sunfallWaymarks.length===3")
    file=root/f'{mode}-{name}-{scene}.png';a.screenshot(path=str(file))
    result[(name,scene)]=(file,data)
   assert not errors,errors
   a.close()
  for scene in ['hearth','west-road']:
   old,olddata=result[('before',scene)];new,newdata=result[('after',scene)]
   diff=ImageChops.difference(Image.open(old).convert('RGB'),Image.open(new).convert('RGB'))
   bounds=diff.getbbox();mean=ImageStat.Stat(diff).mean
   assert bounds and max(mean)>.10,(mode,scene,mean)
   if newdata['metrics']:
    assert newdata['metrics']['triangles']-olddata['metrics']['triangles']<150,(olddata,newdata)
   print(mode,scene,'PASS pixel difference',mean,'baseline',olddata,'candidate',newdata,flush=True)
 b.close()
