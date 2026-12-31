"""Verify earned God-tier weapon appearance changes without combat/save regression."""
import os,sys,base64
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
root=Path('relic-art-proof');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 matrix={}
 for mode,w,h in [('webgl',844,540),('classic',390,844)]:
  for k in [0,1]:
   for style in range(3 if k else 4):
    for version,src in [('before',sys.argv[1] if mode=='webgl' else sys.argv[2]),('after','index.html' if mode=='webgl' else 'knight.html')]:
     a=b.new_page(viewport={'width':w,'height':h},has_touch=mode=='classic')
     a.add_init_script("window.requestAnimationFrame=()=>{};let seedSim=13;Math.random=()=>((seedSim=Math.imul(seedSim,1664525)+1013904223>>>0)/4294967296)")
     errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
     a.goto(Path(src).resolve().as_uri())
     result=a.evaluate("""({k,style})=>{start(k);sound=false;p.l=14;p.seed=700;p.x=cx=0;p.y=cy=0;p.style=style;p.vale=true;p.abyss={v:1,cleared:3,claimed:true};p.worn[0]=AbyssRules.godItem(k);p.hp=life();mobs=[];shots=[];fx=[];Z=1.85;document.getElementById('starting')?.setAttribute('hidden','');paintActions();draw();if(view3()){engine.economy();draw()}hudText();let data={power:power(),range:range(),stance:stance(),encoded:encode(p),god:godEquipped(),metrics:view3()?engine.metrics():null,view3:!!view3()};return data}""",{'k':k,'style':style})
     assert result['god'] and bool(result['view3'])==(mode=='webgl') and not errors,(mode,k,style,result,errors)
     if (mode=='webgl' and ((k==0 and style in [0,3]) or (k==1 and style in [0,2]))) or (mode=='classic' and style==0):
      a.screenshot(path=str(root/f'{mode}-{k}-{style}-{version}.png'))
     key=(mode,k,style)
     if version=='before':matrix[key]=result
     else:
      old=matrix[key]
      for field in ['power','range','stance','encoded','god']:assert old[field]==result[field],(key,field,old[field],result[field])
      if mode=='webgl':
       m,n=old['metrics'],result['metrics'];assert m['calls']==n['calls'] and m['pixelRatio']==n['pixelRatio'] and n['triangles']<=m['triangles']+700,(key,m,n)
       print('RELIC_ART',key,'calls',n['calls']-m['calls'],'triangles',n['triangles']-m['triangles'],flush=True)
     a.close()
 b.close()
names=[('webgl',0,0),('webgl',0,3),('webgl',1,0),('webgl',1,2),('classic',0,0),('classic',1,0)]
canvas=Image.new('RGB',(1040,6*270),'#10151b');d=ImageDraw.Draw(canvas)
for j,(m,k,s) in enumerate(names):
 for i,v in enumerate(['before','after']):
  im=Image.open(root/f'{m}-{k}-{s}-{v}.png').convert('RGB');im.thumbnail((510,245));x=i*520+(520-im.width)//2;y=j*270+22;canvas.paste(im,(x,y));d.text((i*520+8,j*270+4),f'{m} class {k} style {s} {v}',fill='#e5d8ac')
out=root/'Ashveil-God-Relic-Art.jpg';canvas.save(out,quality=73)
encoded=base64.b64encode(out.read_bytes()).decode()
for i in range(0,len(encoded),7000):print('RELICART_B64:'+encoded[i:i+7000],flush=True)
