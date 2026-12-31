"""Run each real weapon attack in isolated browser contexts and compare simulation outcomes."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
import os,sys
root=Path('combat-presentation-screenshots');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for mode,w,h in [('webgl',844,540),('classic',390,844)]:
  records={}
  for version,src in [('before',sys.argv[2] if mode=='classic' else sys.argv[1]),('after','knight.html' if mode=='classic' else 'index.html')]:
   for k in [0,1]:
    for style in range(3 if k else 4):
     a=b.new_page(viewport={'width':w,'height':h},has_touch=mode=='classic')
     errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
     a.add_init_script("window.requestAnimationFrame=()=>{};window.rseed=123456;Math.random=()=>((window.rseed=(Math.imul(window.rseed,1664525)+1013904223)>>>0)/4294967296)")
     a.goto(Path(src).resolve().as_uri())
     a.evaluate("""({k,style})=>{if(p&&p.k!==k)start(k);if(!p)start(k);p.style=style;paintActions();sound=false;reduced=false;world=()=>{};p.x=cx=-110;p.y=cy=-97;time=5;shield=5;face=heading=Math.PI;focus=target=null;mobs=[];spawn(-185,-97,5,0);let m=mobs[0];m.arrival=0;m.hp=m.max=500;m.wait=9;m.leapWait=99;m.home={x:m.x,y:m.y};document.getElementById('starting')?.setAttribute('hidden','');draw();window.rseed=123456;window.sfx=[];const original=soundFx;soundFx=(...args)=>{window.sfx.push(args);return original(...args)}}""",{'k':k,'style':style})
     a.wait_for_timeout(100)
     if mode=='classic':a.locator('#actions button').nth(3).tap()
     else:a.keyboard.down('j')
     # Real touch or keyboard input, then the simulation advances on its normal clock.
     a.evaluate("step(.02);draw()")
     if mode=='classic':a.evaluate("keys={};held={}")
     else:a.keyboard.up('j')
     a.evaluate("target=null;assisted=null")
     assert a.evaluate("!!queued")
     imgs=[]
     for stage,n in [('windup',2),('contact',5),('recovery',6),('hit',7)]:
      a.evaluate(f"for(let i=0;i<{n};i++)step(.02);draw()")
      file=root/f'{mode}-{k}-{style}-{version}-{stage}.png';a.screenshot(path=str(file));imgs.append(file)
     data=a.evaluate("""()=>({hp:mobs[0].hp,mp:p.mp,combo,cd:cd.map(x=>+x.toFixed(6)),xp:p.xp,kills:p.kills,queued:!!queued,shotCount:shots.length,rng:window.rseed,stutter,live,runtimeFault,mode:!!view3()})""")
     assert data['hp']<500 and data['combo']==1 and not data['runtimeFault'] and data['mode']==(mode=='webgl'),data
     if version=='after':
      assert a.evaluate("window.sfx.length>=2")
      old,oldimgs=records[(k,style)]
      assert data==old,(mode,k,style,data,old)
      assert any(ImageChops.difference(Image.open(x).convert('RGB'),Image.open(y).convert('RGB')).getbbox() for x,y in zip(oldimgs,imgs))
     else:records[(k,style)]=(data,imgs)
     assert not errors,errors
     print(mode,k,style,version,'PASS attack and contact',data,flush=True)
     a.close()
 b.close()
