"""Compare both hero classes with actual renders; no owner saves."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
import os,sys
root=Path('hero-design-screenshots');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for mode,w,h in [('webgl',844,540),('webgl-portrait',390,844),('classic',390,844)]:
  result={}
  for name,source in [('before',sys.argv[2] if mode=='classic' else sys.argv[1]),('after','knight.html' if mode=='classic' else 'index.html')]:
   for k in [0,1]:
    a=b.new_page(viewport={'width':w,'height':h},has_touch=w<500)
    errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
    a.add_init_script("window.requestAnimationFrame=()=>{}")
    a.goto(Path(source).resolve().as_uri())
    a.evaluate(f"""()=>{{if(!p||p.k!=={k})start({k});sound=false;reduced=false;world=()=>{{}};mobs=[];time=5;p.x=cx=0;p.y=cy=0;document.getElementById('starting')?.setAttribute('hidden','');cameraIndex=2;resize();hud.hidden=true;draw()}}""")
    a.wait_for_timeout(150)
    for scene in ['front','back','run','strike','equipped']:
     data=a.evaluate("""scene=>{time=5;heading=face=scene==='back'?-Math.PI/2:Math.PI/2;stride=scene==='run'?1.2:0;speed=scene==='run'?.9:0;vx=scene==='run'?150:0;vy=0;swing=scene==='strike'?.23:0;combo=1;special=0;
      if(scene==='equipped'){p.worn=[[0,3,8,0],[1,4,8,0],[2,2,6,0]];p.style=p.k?2:2}
      draw();draw();return {mode:!!view3(),runtimeFault,metrics:view3()?engine.metrics():null,bones:view3()?engine.rig().skeleton.bones.length:null}}""",scene)
     assert data['mode']==(mode!='classic') and not data['runtimeFault'],data
     if data['mode']:assert data['bones']>=18
     f=root/f'{mode}-{k}-{name}-{scene}.png';a.screenshot(path=str(f));result[(k,name,scene)]=(f,data)
    assert not errors,errors
    a.close()
  for k in [0,1]:
   for scene in ['front','back','run','strike','equipped']:
    old,om=result[(k,'before',scene)];new,nm=result[(k,'after',scene)]
    diff=ImageChops.difference(Image.open(old).convert('RGB'),Image.open(new).convert('RGB'))
    assert diff.getbbox() and max(ImageStat.Stat(diff).mean)>.015,(mode,k,scene)
    if nm['metrics']:assert nm['metrics']['triangles']-om['metrics']['triangles']<500,(mode,k,scene,om,nm)
    print(mode,k,scene,'PASS visual asset changed',om,nm,flush=True)
 b.close()
