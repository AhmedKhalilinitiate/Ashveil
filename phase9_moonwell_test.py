"""Actual ordered Moonwell exploration, transactional reward, both classes/renderers.
Travel uses engine target/step after isolating encounters; combat is verified separately.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import os,base64
root=Path('moonwell-proof');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for mode,src,w,h in [('webgl','index.html',844,540),('classic','knight.html',390,844)]:
  for k in [0,1]:
   a=b.new_page(viewport={'width':w,'height':h},has_touch=mode=='classic',accept_downloads=True)
   a.add_init_script("window.requestAnimationFrame=()=>{}")
   errors=[];a.on('pageerror',lambda e:errors.append(str(e)));a.on('dialog',lambda d:d.accept())
   a.goto(Path(src).resolve().as_uri())
   a.evaluate("""k=>{start(k);sound=false;p.l=6;p.hp=life();p.vale=true;p.x=cx=0;p.y=cy=0;document.getElementById('starting')?.setAttribute('hidden','');mobs=[];world=()=>{};draw();hudText()}""",k)
   assert a.evaluate("()=>{let raw=encode(p);return !('moonwell' in decode(raw))&&encode(decode(raw))===raw}")
   a.evaluate('atlasMenu()')
   assert a.locator('[data-moonwell-map]').count()==0
   assert a.evaluate("!moonClaim()&&!moonAttune('root')&&!p.moonwell")
   def walk(site):
    r=a.evaluate("""id=>{resume();let s=id==='shrine'?moonSpec.shrine:moonSpec.stones.find(x=>x.id===id);target={x:s.x,y:s.y};let i=0;for(;i<1300&&dist(s)>72;i++)step(.02);target=null;draw();hudText();return {d:dist(s),steps:i,fault:runtimeFault,site:moonNearSite()?.id}}""",site)
    assert r['d']<100 and r['site']==site and not r['fault'],(mode,k,site,r)
    print('MOONWALK',mode,k,site,r,flush=True)
   walk('shrine')
   assert a.evaluate("p.moonwell?.step===0&&!p.moonwell.claimed&&save()")
   a.evaluate("atlasMenu()")
   assert a.locator('[data-moon-marker=shrine]').is_visible() and a.locator('[data-moon-marker=root]').is_visible()
   assert a.locator('[data-moon-marker=water]').count()==0
   if k==0:a.screenshot(path=str(root/f'{mode}-atlas.png'))
   walk('moon')
   a.locator('#gateBtn').click()
   a.get_by_role('button',name='Attune moon stone').click()
   assert a.get_by_text('no progress was lost',exact=False).is_visible()
   assert a.evaluate('p.moonwell.step===0&&p.gold===0&&p.xp===0')
   walk('root')
   a.locator('#gateBtn').click()
   if k==0:a.screenshot(path=str(root/f'{mode}-root.png'))
   a.get_by_role('button',name='Attune root stone').click()
   assert a.evaluate('p.moonwell.step===1&&save()')
   a.reload()
   a.evaluate(f"if(!p||p.k!=={k})start({k});sound=false;document.getElementById('starting')?.setAttribute('hidden','');mobs=[];world=()=>{{}};draw();hudText()")
   assert a.evaluate("p.moonwell.step===1&&!moonAttune('water')&&!moonClaim()")
   a.evaluate('atlasMenu()')
   assert a.locator('[data-moon-marker=water]').is_visible()
   walk('water');a.locator('#gateBtn').click();a.get_by_role('button',name='Attune water stone').click()
   assert a.evaluate('p.moonwell.step===2')
   walk('moon');a.locator('#gateBtn').click();a.get_by_role('button',name='Attune moon stone').click()
   assert a.evaluate('p.moonwell.step===3&&!p.moonwell.claimed')
   walk('shrine')
   if k==0:a.screenshot(path=str(root/f'{mode}-shrine.png'))
   a.evaluate("window.backpack=copyHeroData(p.pack);while(p.pack.length<24)p.pack.push([1,1,1,0]);save();moonMenu()")
   a.get_by_role('button',name='Receive Moonwell gift').click()
   assert a.get_by_text('Free one pack slot',exact=False).is_visible() and a.evaluate('!p.moonwell.claimed')
   a.evaluate("p.pack=window.backpack;save()")
   assert a.evaluate("""()=>{let orig=save,calls=0,before=encode(p);save=()=>++calls===1?orig():false;let ok=moonClaim();save=orig;return !ok&&encode(p)===before&&!p.moonwell.claimed}""")
   a.evaluate('moonMenu()')
   a.get_by_role('button',name='Receive Moonwell gift').click()
   assert a.evaluate("p.moonwell.claimed&&p.gold===85&&p.xp===140&&p.pack.length===1&&p.pack[0].join()===moonSpec.reward.item.join()")
   assert a.evaluate('!moonClaim()')
   a.reload();a.evaluate(f"if(!p||p.k!=={k})start({k});sound=false;document.getElementById('starting')?.setAttribute('hidden','');mobs=[];world=()=>{{}}")
   assert a.evaluate('p.moonwell.claimed&&p.gold===85&&p.pack.length===1&&!moonClaim()')
   # Selling an existing-domain reward cannot reset the quest or receive it twice.
   a.evaluate('sellAt(0)')
   assert a.evaluate('p.pack.length===0&&p.moonwell.claimed&&!moonClaim()&&save()')
   with a.expect_download() as dl:a.evaluate('downloadSave()')
   savepath=root/f'{mode}-{k}.json';dl.value.save_as(savepath)
   c=b.new_page(viewport={'width':w,'height':h})
   c.add_init_script('window.requestAnimationFrame=()=>{}')
   c.on('dialog',lambda d:d.accept());c.goto(Path(src).resolve().as_uri())
   c.locator('#file').set_input_files(str(savepath.resolve()))
   c.wait_for_function('p&&p.moonwell?.claimed')
   assert c.evaluate('p.moonwell.step===3&&p.pack.length===0&&!moonClaim()')
   c.close();savepath.unlink()
   assert not errors,errors
   print('PASS Moonwell discovery, ordered puzzle, wrong/remote rejection, full-pack and storage rollback, one-time existing reward, reload/export/import',mode,k,flush=True)
   a.close()
 b.close()
canvas=Image.new('RGB',(1000,1000),'#10151b');d=ImageDraw.Draw(canvas)
for j,n in enumerate(['atlas','root','shrine']):
 for i,mode in enumerate(['webgl','classic']):
  im=Image.open(root/f'{mode}-{n}.png').convert('RGB');im.thumbnail((485,305));x=i*500+(500-im.width)//2;y=j*333+22;canvas.paste(im,(x,y));d.text((i*500+8,j*333+4),f'{mode} {n}',fill='#e5d8ac')
out=root/'Ashveil-Moonwell.jpg';canvas.save(out,quality=73)
enc=base64.b64encode(out.read_bytes()).decode()
for i in range(0,len(enc),7000):print('MOON_B64:'+enc[i:i+7000],flush=True)
