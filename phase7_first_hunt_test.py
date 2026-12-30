"""Opening beat and shared attack contact, real browser isolated saves."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path('first-hunt-screenshots');root.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for path,k,w,h in [('index.html',0,1366,768),('index.html',1,390,844),('knight.html',0,390,844)]:
  a=b.new_page(viewport={'width':w,'height':h},has_touch=w<500)
  errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
  a.add_init_script("window.requestAnimationFrame=()=>{}")
  a.goto(Path(path).resolve().as_uri())
  a.evaluate(f"if(!p)start({k});sound=false;world();draw();hudText()")
  assert a.locator('#goal').inner_text().lower().startswith('first hunt'),a.locator('#goal').inner_text()
  assert a.evaluate("!!firstHunt()&&goal.classList.contains('first-hunt')")
  a.screenshot(path=str(root/f'{Path(path).stem}-{k}-opening.png'))
  result=a.evaluate("""()=>{
   const q=weaponBeat(ATTACK_CONTACT),pre=weaponBeat(ATTACK_DURATION),post=weaponBeat(0);
   if(Math.abs(q.slash+1)>1e-8||q.force!==1||pre.force||post.force||post.slash)throw Error('pose contact')
   let m=mobs.find(m=>m.id===0);m.arrival=0;p.x=m.x+75;p.y=m.y;cx=p.x;cy=p.y;face=heading=Math.PI;m.wait=5;
   focus=target=m;shield=5;hudText();draw();return firstHunt().title
  }""")
  assert result=='Hunt the Briar Wolf',result
  a.evaluate("mobs.find(m=>m.id===0).cast={x:p.x,y:p.y,r:53,t:.1,duration:.53};hudText();draw()")
  assert 'Read the attack' in a.locator('#goal').inner_text()
  a.screenshot(path=str(root/f'{Path(path).stem}-{k}-tell.png'))
  # Real input and attack clock; synthetic placement isolates the target.
  a.evaluate("let m=mobs.find(m=>m.id===0);m.cast=null;m.wait=9;shield=4;cd[3]=0;queued=null;swing=0")
  a.keyboard.down('j')
  a.evaluate("step(.02)")
  a.keyboard.up('j')
  assert a.evaluate("!!queued")
  a.evaluate("target=null;for(let i=0;i<4;i++)step(.02)")
  assert a.evaluate("!!queued")
  a.evaluate("for(let i=0;i<3;i++)step(.02);draw()")
  assert not a.evaluate("!!queued")
  a.screenshot(path=str(root/f'{Path(path).stem}-{k}-contact.png'))
  # Exercise the existing kill/reward path, then collection and reload.
  a.evaluate("let m=mobs.find(m=>m.id===0);if(m&&m.hp>0)hit(m,999);hudText();draw()")
  assert a.evaluate("p.kills===1&&p.floorLoot.length===1")
  assert 'Claim your first reward' in a.locator('#goal').inner_text()
  a.screenshot(path=str(root/f'{Path(path).stem}-{k}-reward.png'))
  a.evaluate("take(p.floorLoot[0]);hudText();draw()")
  assert 'Return to Sunfall' in a.locator('#goal').inner_text()
  a.reload();a.evaluate(f"if(!p)start({k});world();hudText();draw()")
  assert a.evaluate("p.kills===1&&p.pack.length===1&&p.floorLoot.length===0")
  assert 'Return to Sunfall' in a.locator('#goal').inner_text()
  a.evaluate("p.x=p.y=0;hudText();draw()")
  assert not a.evaluate("!!firstHunt()")
  assert not errors,errors
  print(path,k,'PASS opening, tell, attack threshold, reward, pickup, reload, return')
  a.close()
 b.close()
