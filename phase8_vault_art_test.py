"""Real same-viewport before/after chamber art and static geometry measurement."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import os,sys,base64
root=Path('vault-art-proof');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 matrix={}
 for w,h in [(844,540),(390,844)]:
  for stage in range(3):
   for version,src in [('before',sys.argv[1]),('after','index.html')]:
    a=b.new_page(viewport={'width':w,'height':h},has_touch=w<500)
    a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>{}")
    errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
    a.goto(Path(src).resolve().as_uri())
    m=a.evaluate("""stage=>{start(0);sound=false;save=()=>true;p.l=14;p.abyss={v:1,cleared:stage,claimed:false};p.origin=[-650,820,true];p.room=9+stage;p.fallen=0;p.x=110;p.y=70;cx=20;cy=-60;Z=1.08;document.getElementById('starting')?.setAttribute('hidden','');world();mobs[0].arrival=0;focus=mobs[0];toast=0;draw();engine.economy();draw();hudText();return engine.metrics()}""",stage)
    assert m['pixelRatio']==.86,(version,stage,m)
    if w==844:a.screenshot(path=str(root/f'{version}-{stage}.png'))
    result=a.evaluate("""async()=>{let frames=[],cpu=[],prev=0;for(let i=0;i<20;i++){let t=await new Promise(resolve=>realRAF(resolve));let c=performance.now();draw();if(i>4){frames.push(t-prev);cpu.push(performance.now()-c)}prev=t}let stat=x=>{x.sort((a,b)=>a-b);return [+x[Math.floor(x.length*.5)].toFixed(2),+x[Math.ceil(x.length*.95)-1].toFixed(2)]};return {frame:stat(frames),cpu:stat(cpu),metrics:engine.metrics(),fault:runtimeFault}}""")
    assert not result['fault'] and not errors,(version,stage,result,errors)
    matrix[(w,h,version,stage)]=(m,result)
    print('VAULT_ART',w,h,version,stage,m,result,flush=True);a.close()
 for w,h in [(844,540),(390,844)]:
  for stage in range(3):
   old,o=matrix[(w,h,'before',stage)];new,n=matrix[(w,h,'after',stage)]
   assert old['pixelRatio']==new['pixelRatio'] and new['calls']<=old['calls']+1 and new['triangles']<=old['triangles']+5000,(stage,old,new)
   print('GEOMETRY_DELTA',w,h,stage,'calls',new['calls']-old['calls'],'tris',new['triangles']-old['triangles'],flush=True)
   assert o['metrics']['pixelRatio']==n['metrics']['pixelRatio'],(stage,o,n)
   assert n['frame'][1]<=o['frame'][1]*1.20+16.7,('frame pressure',w,h,stage,o,n)
 b.close()
canvas=Image.new('RGB',(1020,1050),'#10151b');d=ImageDraw.Draw(canvas)
for stage in range(3):
 for i,version in enumerate(['before','after']):
  im=Image.open(root/f'{version}-{stage}.png').convert('RGB');im.thumbnail((500,325));x=i*510+(510-im.width)//2;y=stage*350+24;canvas.paste(im,(x,y));d.text((i*510+8,stage*350+4),f'{version} chamber {stage+1}',fill='#e5d8ac')
out=root/'Ashveil-Vault-Architecture.jpg';canvas.save(out,quality=74)
encoded=base64.b64encode(out.read_bytes()).decode()
for i in range(0,len(encoded),7000):print('VAULTART_B64:'+encoded[i:i+7000],flush=True)
