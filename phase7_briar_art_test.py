"""Compare authored wolf in actual Classic and WebGL browsers; no owner saves."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
import os,sys
root=Path('briar-screenshots');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for mode,w,h in [('webgl',844,540),('webgl-portrait',390,844),('classic',390,844)]:
  results={}
  for version,src in [('before',sys.argv[2] if mode=='classic' else sys.argv[1]),('after','knight.html' if mode=='classic' else 'index.html')]:
   a=b.new_page(viewport={'width':w,'height':h},has_touch=w<500)
   errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
   a.add_init_script("window.requestAnimationFrame=()=>{}")
   a.goto(Path(src).resolve().as_uri())
   a.evaluate("""()=>{if(!p)start(0);sound=false;reduced=false;p.x=cx=-110;p.y=cy=-97;time=5;world=()=>{};mobs=[];spawn(-185,-97,5,0);mobs[0].arrival=0;mobs[0].facing=0;hud.hidden=true;document.getElementById('starting')?.setAttribute('hidden','');draw()}""")
   a.wait_for_timeout(150)
   for state in ['idle','stride','tell','pounce','hit','death']:
    data=a.evaluate("""state=>{let m=mobs[0];m.hp=m.max;m.cast=null;m.hit=0;m.pace=0;m.step=0;fallenBodies=[];
    if(state==='stride'){m.pace=.9;m.step=1.1}
    if(state==='tell')m.cast={x:p.x,y:p.y,r:57,duration:.72,t:.28,leap:true};
    if(state==='pounce')m.cast={x:p.x,y:p.y,r:57,duration:.72,t:.14,leap:true};
    if(state==='hit')m.hit=.12;
    if(state==='death'){m.hp=0;fallenBodies=[{...m,died:time-.23,hit:0,pace:0,cast:null}]}
    draw();return {mode:!!view3(),runtimeFault,metrics:view3()?engine.metrics():null}}""",state)
    assert data['mode']==(mode!='classic') and not data['runtimeFault'],data
    file=root/f'{mode}-{version}-{state}.png';a.screenshot(path=str(file))
    results[(version,state)]=(file,data)
   assert not errors,errors
   a.close()
  for state in ['idle','stride','tell','pounce','hit','death']:
   old,om=results[('before',state)];new,nm=results[('after',state)]
   diff=ImageChops.difference(Image.open(old).convert('RGB'),Image.open(new).convert('RGB'))
   assert diff.getbbox() and max(ImageStat.Stat(diff).mean)>.005,(mode,state)
   if nm['metrics']:
    assert nm['metrics']['triangles']-om['metrics']['triangles']<350,(mode,state,om,nm)
   print(mode,state,'PASS baseline vs authored wolf',om,nm,flush=True)
 b.close()
