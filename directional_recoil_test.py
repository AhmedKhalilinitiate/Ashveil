"""Live input and render-only directional recoil comparison for 7 weapon styles."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
from io import BytesIO
import os,sys
root=Path('recoil-screenshots');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader','--no-sandbox'])
 for mode,w,h in [('webgl',844,540),('classic',390,844)]:
  baseline={}
  for version,src in ([('before',sys.argv[2] if mode=='classic' else sys.argv[1])] if len(sys.argv)>1 else [])+[('after','knight.html' if mode=='classic' else 'index.html')]:
   for k in [0,1]:
    for style in range(3 if k else 4):
     a=b.new_page(viewport={'width':w,'height':h},has_touch=mode=='classic')
     errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
     a.add_init_script("window.requestAnimationFrame=()=>{};window.rseed=123456;Math.random=()=>((window.rseed=(Math.imul(window.rseed,1664525)+1013904223)>>>0)/4294967296)")
     a.goto(Path(src).resolve().as_uri())
     a.evaluate("""({k,style})=>{if(p&&p.k!==k)start(k);if(!p)start(k);p.style=style;paintActions();sound=false;reduced=false;world=()=>{};p.x=cx=-110;p.y=cy=-97;time=5;shield=5;face=heading=Math.PI;focus=target=null;mobs=[];spawn(-185,-97,5,0);let m=mobs[0];m.arrival=0;m.hp=m.max=500;m.wait=9;m.leapWait=99;m.home={x:m.x,y:m.y};document.getElementById('starting')?.setAttribute('hidden','');draw();window.rseed=123456}""",{'k':k,'style':style})
     a.wait_for_timeout(100)
     if mode=='classic':a.locator('#actions button').nth(3).tap()
     else:a.keyboard.down('j')
     a.evaluate("step(.02);draw()")
     if mode=='classic':a.evaluate("keys={};held={}")
     else:a.keyboard.up('j')
     a.evaluate("target=null;assisted=null")
     for _ in range(30):
      if a.evaluate("mobs[0].hp<500"):break
      a.evaluate("step(.02)")
     assert a.evaluate("mobs[0].hp<500")
     a.evaluate("step(.02);step(.02);draw()")
     data=a.evaluate("""()=>({hp:mobs[0].hp,x:mobs[0].x,y:mobs[0].y,mp:p.mp,combo,cd:cd.map(x=>+x.toFixed(6)),xp:p.xp,kills:p.kills,queued:!!queued,shotCount:shots.length,rng:window.rseed,stutter,live,runtimeFault,mode:!!view3()})""")
     raw=a.screenshot(path=str(root/f'{mode}-{k}-{style}-{version}.png'))
     if version=='before':baseline[k,style]=(data,raw)
     else:
      if baseline:
       old,im=baseline[k,style]
       assert data==old,(mode,k,style,data,old)
       delta=ImageChops.difference(Image.open(BytesIO(im)).convert('RGB'),Image.open(BytesIO(raw)).convert('RGB'))
       assert delta.getbbox(),(mode,k,style)
       print(mode,k,style,'identical combat outcome; rendered difference pixels',sum(x!=(0,0,0) for x in delta.getdata()),flush=True)
      # Verify recoil direction, grounded root, reduced effect and protected combat states.
      assert a.evaluate("""()=>{let m=mobs[0],r=enemyRecoil(m);if(!r)return false;let [x,y,z]=r([0,0,72]),f=m.facing,d=m.contact.angle; let dot=(x*sin(f)+y*cos(f))*cos(d)+(y*sin(f)-x*cos(f))*sin(d);return dot>0&&z<72&&JSON.stringify(r([0,0,0]))==='[0,0,0]'&&[...r([0,0,72])].every(Number.isFinite)}""")
      assert a.evaluate("""()=>{let m=mobs[0];reduced=true;let ok=!enemyRecoil(m);reduced=false;for(const [k,v] of [['cast',{}],['guard',time+1],['dashTime',1],['elite',true],['divine',true],['type',4],['hp',0],['died',time]]){let old=m[k];m[k]=v;ok&&=!enemyRecoil(m);m[k]=old}return ok}""")
     print(mode,k,style,version,"PASS",flush=True)
     assert not errors,errors
     a.close()
 b.close()
