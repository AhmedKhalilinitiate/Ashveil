"""Run with before.html and candidate index.html paths. Probe a temporary copy only."""
from pathlib import Path
import re,json,sys,os,tempfile
from playwright.sync_api import sync_playwright
root=Path('evidence/p1-motion');root.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw,tempfile.TemporaryDirectory() as tmp:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for tag,path in zip(['before','after'],sys.argv[1:]):
  if path=='-':continue
  src=Path(path).read_text()
  src,n=re.subn(r'(for\(let\{s:\w+,thigh:.*?,foot:([\w$]+),upper:.*?\}of \w+\)\{)',r'\1window.boot=\2;',src)
  assert n==1
  page=Path(tmp)/'pose.html';page.write_text(src)
  a=b.new_page(viewport={'width':960,'height':600})
  a.add_init_script('window.requestAnimationFrame=()=>0; Math.random=()=>.6')
  a.goto(page.as_uri())
  j=a.evaluate
  j("""()=>{start(0);sound=false;time=4;frame(0);p.x=cx=-110;p.y=cy=-97;shield=0;heading=face=Math.PI;
  document.querySelector('#starting')?.setAttribute('hidden','');notice.textContent='';draw()}""")
  a.keyboard.down('a')
  trace=j("""()=>Array.from({length:12},()=>{step(.02);return [time,p.x,p.y,speed,stride]})""")
  a.keyboard.up('a')
  j("""()=>{heading=face=0;vx=205;vy=0;speed=1;p.y=cy=-97;mobs=[];for(let i=0;i<6;i++){time+=.12;draw()}}""")
  feet=j("""()=>[4,9,14,19,24,29,34,39].map(d=>{p.x=-150+d;stride=d*.062832;time+=.025;draw();let v=boot.getWorldPosition(boot.position.clone());return [d,v.x,v.z,v.y]})""")
  assert j('!!view3()')
  slip=max(x[1] for x in feet)-min(x[1] for x in feet)
  print(tag,feet,slip,flush=True)
  if tag=='after':assert slip<2
  j("""()=>{p.x=cx=-110;vx=speed=0;heading=face=Math.PI;for(const [x,y,type] of [[-187,-97,5],[-224,-20,2],[-225,-170,3]]){
  spawn(x,y,type,mobs.length);let m=mobs.at(-1);m.arrival=0;m.wait=9;m.home={x,y};m.elite=false}
  time+=.5;draw();hudText()}""")
  a.keyboard.down('j');j('step(.02);draw()');a.keyboard.up('j')
  for i in range(6):j('step(.02)')
  j('draw()')
  a.screenshot(path=str(root/(tag+'.jpg')),quality=92)
  j('reduced=true;draw()')
  assert j('!!view3()&&!runtimeFault')
  data=dict(input=trace,boots=feet,slip=slip)
  (root/(tag+'.json')).write_text(json.dumps(data,indent=2))
  if tag=='after':assert trace==json.loads((root/'before.json').read_text())['input']
  a.close()
 b.close()
# Exercise active warnings in reduced motion without altering cast coordinates.
if 'index.html' in sys.argv:
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
  for name,src in [('webgl','index.html'),('classic','knight.html')]:
   a=b.new_page(viewport={'width':844,'height':540},has_touch=True,reduced_motion='reduce')
   a.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.6')
   a.goto(Path(src).resolve().as_uri())
   assert a.evaluate("""()=>{start(0);frame(0);sound=false;time=4;p.x=cx=-110;p.y=cy=-97;shield=0;
   notice.textContent='';mobs=[];spawn(-205,-97,5,0);let m=mobs[0];m.arrival=0;m.home={x:m.x,y:m.y};m.wait=m.leapWait=0;
   foe(m,.02);if(!m.cast?.leap)return false
   const cast=JSON.stringify(m.cast);draw();hudText()
   return reduced&&!enemyRecoil(m)&&cast===JSON.stringify(m.cast)&&!runtimeFault}""")
   assert a.evaluate('!!view3()')==(name=='webgl')
   a.screenshot(path=str(root/(name+'-reduce.jpg')),quality=92)
   a.close()
  b.close()
