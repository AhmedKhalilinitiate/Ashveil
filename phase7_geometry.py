"""Same geometry pose, viewport and pixel ratio: count submitted triangles and compare screen picking."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys,math
def capture(b,path):
 a=b.new_page(viewport={'width':844,'height':390})
 a.add_init_script("window.requestAnimationFrame=()=>{}")
 errors=[]
 a.on('pageerror',lambda e:errors.append(str(e)))
 a.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
 a.goto(Path(path).resolve().as_uri())
 data=a.evaluate("""()=>{start(0);p.worn=[[0,3,8,0],[1,4,8,3],[2,2,6,1]];p.vale=true;
 draw();engine.economy();let out=[];
 for(let [x,y,n] of [[0,0,0],[0,0,4],[0,0,9],[-920,0,4],[920,0,4],[0,-770,4]]){
 p.x=cx=x;p.y=cy=y;mobs=[];p.night=n===9;
 for(let j=0;j<n;j++){spawn(x+Math.cos(j*2.4)*142,y+Math.sin(j*2.4)*142,n===9?[2,3,5][j%3]:5,j);mobs.at(-1).arrival=0}
 draw();let pick=engine.pick(W/2,H/2);out.push({x,y,n,pick,metrics:engine.metrics()});
 }return out}""")
 assert not errors,errors
 a.close();return data
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 old,new=[capture(b,p) for p in sys.argv[1:3]]
 for a,z in zip(old,new):
  assert a['metrics']['pixelRatio']==z['metrics']['pixelRatio']==.86,(a,z)
  assert z['metrics']['triangles']<a['metrics']['triangles'],(a,z)
  assert math.dist([a['pick']['x'],a['pick']['y']],[z['pick']['x'],z['pick']['y']])<1e-6,(a,z)
  print('PASS equal ratio, unchanged picking and fewer submitted triangles',a,z,flush=True)
 b.close()
