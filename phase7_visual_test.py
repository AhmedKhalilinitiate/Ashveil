"""Rendering smoke and tier shader checks. Not visual-quality acceptance."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=['--enable-unsafe-swiftshader'])
 a=b.new_page(viewport={'width':844,'height':390})
 a.add_init_script("window.requestAnimationFrame=()=>{}")
 errors=[]
 a.on('pageerror',lambda e:errors.append(str(e)))
 a.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
 a.goto(Path('index.html').resolve().as_uri())
 for k in [0,1]:
  data=a.evaluate("""k=>{start(k);p.vale=true;p.worn=[[0,3,8,0],[1,4,8,3],[2,2,6,1]];const out=[];for(let style=0;style<(k?3:4);style++){p.style=style;for(let [x,y] of [[0,0],[-920,0],[920,0],[0,-770]]){p.x=cx=x;p.y=cy=y;draw();const geo=engine.rig().geometry,s=geo.getAttribute('surface');out.push([k,style,x,y,geo.attributes.position.count,s.count,engine.metrics()])}}return out}""",k)
  assert len(data)==(12 if k else 16) and all(row[4]==row[5] and row[6]['triangles']>0 for row in data),data
  assert a.evaluate("view3()&&!runtimeFault")
  print('PASS',len(data),'actual GPU scene renders, both hero materials and four terrain regions',flush=True)
  print(data[0],flush=True)
 assert not errors,errors
 b.close()
