"""Real discovery, three boss encounters, reload/import, protected God-tier inventory."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path('godfall-screenshots');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for mode,src,w,h in [('webgl','index.html',844,540),('classic','knight.html',390,844)]:
  for k in [0,1]:
   for style in range(3 if k else 4):
    a=b.new_page(viewport={'width':w,'height':h},has_touch=mode=='classic',accept_downloads=True)
    a.add_init_script("window.requestAnimationFrame=()=>{}")
    errors=[];a.on('pageerror',lambda e:errors.append(str(e)));a.on('dialog',lambda d:d.accept())
    a.goto(Path(src).resolve().as_uri())
    a.evaluate("""({k,style})=>{if(!p||p.k!==k)start(k);sound=false;reduced=true;p.l=14;p.t=[5,5,0];p.gear=[5,5,5];p.worn=[[0,3,12,0],[1,3,12,3],null];p.hp=life();p.style=style;paintActions();p.x=cx=-475;p.y=cy=820;document.getElementById('starting')?.setAttribute('hidden','');world=()=>{};keys.a=1;for(let i=0;i<50;i++)step(.02);keys={};save();draw()}""",{'k':k,'style':style})
    assert a.evaluate('!!p.abyss&&abyssNear()&&p.abyss.cleared===0')
    a.reload();a.evaluate(f"if(!p||p.k!=={k})start({k});sound=false;reduced=true;document.getElementById('starting')?.setAttribute('hidden','');atlasMenu()")
    assert a.locator('#panel').get_by_text('Secret discovered',exact=False).is_visible()
    if style==0:a.screenshot(path=str(root/f'{mode}-{k}-atlas.png'))
    a.get_by_role('button',name='Godfall Vault · guide').click()
    a.get_by_role('button',name='Enter hidden vault').click()
    assert a.evaluate('inAbyss()&&p.room===9')
    for stage in range(3):
     if style==0:
      a.evaluate('world();for(let i=0;i<90;i++)step(.02);draw();hudText()')
      a.screenshot(path=str(root/f'{mode}-{k}-guardian-{stage+1}.png'))
     result=a.evaluate("""stage=>{world();let initial=mobs.find(x=>x.abyss);let limits=0;while(!clearRoom()&&limits++<5500){
      if(!live)resume();let m=mobs.find(x=>x.hp>0);if(m&&m.arrival<=0){target=m;keys.j=1;if(p.hp<life()*.35&&p.flask)act(0);
      if(m.cast&&m.cast.t<.13&&cd[1]<=0&&m.cast.spots.some(z=>dist(z)<z.r&&dist(z)>=(z.inner||0))){face=atan2(p.y-m.y,p.x-m.x);act(1)}}
      step(.02)
      }keys={};target=null;draw();hudText();return {cleared:p.abyss.cleared,fallen:p.fallen,hp:initial.max,resolved:initial.resolved,steps:limits,gold:p.gold,room:p.room,fault:runtimeFault}
     }""",stage)
     assert result['cleared']==stage+1 and result['fallen']==1 and result['resolved']>=stage+1 and not result['fault'],(mode,k,style,stage,result)
     if style==0:a.screenshot(path=str(root/f'{mode}-{k}-stage-{stage+1}.png'))
     print(mode,k,style,'boss',stage+1,result,flush=True)
     # Save/reload after every kill: no respawn or repeat payout.
     assert a.evaluate('save()'),a.evaluate('({warning:warning.textContent,blocked,failures})')
     before=a.evaluate('[p.abyss,p.floorLoot,p.gold,p.xp,p.kills]')
     a.reload();a.evaluate(f"if(!p||p.k!=={k})start({k});sound=false;document.getElementById('starting')?.setAttribute('hidden','');world();draw();hudText()")
     after=a.evaluate('[p.abyss,p.floorLoot,p.gold,p.xp,p.kills]')
     assert after==before,(before,after)
     assert a.evaluate('clearRoom()&&!mobs.some(m=>m.hp>0)')
     if stage==0 and style==0:
      a.evaluate('exitAbyss()')
      assert a.evaluate('p.room===0&&p.abyss.cleared===1&&abyssNear()')
      a.evaluate('enterAbyss()')
      assert a.evaluate('p.room===10&&p.fallen===0')
     elif stage<2:
      a.evaluate("resume();target={x:0,y:-214};for(let i=0;i<300&&!abyssExitNear();i++)step(.02);target=null;draw();hudText()")
      assert a.evaluate('abyssExitNear()')
      a.evaluate('abyssMenu()')
      a.get_by_role('button',name='Descend to the next guardian').click()
    # Walk away first; direct remote claim must not award anything.
    a.evaluate("resume();target={x:0,y:209};for(let i=0;i<300&&dist({x:0,y:209})>30;i++)step(.02);target=null")
    assert a.evaluate('!abyssExitNear()&&!claimAbyss()&&!p.abyss.claimed')
    a.evaluate("resume();target={x:0,y:-214};for(let i=0;i<300&&!abyssExitNear();i++)step(.02);target=null;draw();hudText()")
    assert a.evaluate('abyssExitNear()')
    if style==0:a.screenshot(path=str(root/f'{mode}-{k}-physical-cache.png'))
    # full pack preserves the final reward; no duplicate even after reload
    a.evaluate('window.spacer=copyHeroData(p.pack);while(p.pack.length<24)p.pack.push([2,1,1,0]);save();abyssMenu()')
    a.get_by_role('button',name='Claim relic and return').click()
    assert a.get_by_text('Divine cache held').is_visible() and a.evaluate('!p.abyss.claimed&&clearRoom()')
    a.evaluate('p.pack=window.spacer;save();abyssMenu()')
    a.get_by_role('button',name='Claim relic and return').click()
    assert a.evaluate("p.abyss.claimed&&p.room===0&&p.pack.filter(x=>x[1]===5).length===1")
    assert a.evaluate("()=>{let n=p.pack.findIndex(x=>x[1]===5),g=p.gold;sellAt(n);return p.gold===g&&p.pack[n][1]===5}")
    a.evaluate('if(!godEquipped())equipAt(p.pack.findIndex(x=>x[1]===5));resume();draw()')
    assert a.evaluate('godEquipped()&&!runtimeFault')
    # Exact decoder rejects fabricated and duplicate relics
    assert a.evaluate("""()=>{let a=JSON.parse(encode(p));a.pack.push(AbyssRules.godItem(p.k));try{decode(JSON.stringify(a));return false}catch{return true}}""")
    if style==0:a.screenshot(path=str(root/f'{mode}-{k}-god-tier.png'))
    if style==0:
     # Genuine export and file import in a fresh isolated browser context.
     with a.expect_download() as d:a.evaluate('downloadSave()')
     path=root/f'{mode}-{k}-export.json';d.value.save_as(path)
     c=b.new_page(viewport={'width':w,'height':h},has_touch=mode=='classic')
     c.add_init_script("window.requestAnimationFrame=()=>{}")
     c.on('dialog',lambda dialog:dialog.accept())
     c.goto(Path(src).resolve().as_uri())
     c.locator('#file').set_input_files(str(path.resolve()))
     c.wait_for_function('p&&p.abyss?.claimed&&godEquipped()')
     assert c.evaluate('p.room===0&&p.abyss.cleared===3&&godEquipped()')
     c.close();path.unlink()
    assert not errors,errors
    a.close()
 b.close()
