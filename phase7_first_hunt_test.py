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

# Full scene probe: exact game step, collision, spawn, damage and obstruction.
# Teleport fixtures isolate the edge; route fixtures use matched key input.
from json import dumps
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for path,k,w,h in [('index.html',0,1366,768),('index.html',1,390,844),('knight.html',0,390,844)]:
  for name,x,y,keyspec in [('west',-155,-65,''),('edge-west',59,-100,''),('edge-east',61,-100,''),('east',160,0,''),('walk-west',0,0,'aw'),('walk-ne',0,0,'dw'),('walk-east',0,0,'d')]:
   a=b.new_page(viewport={'width':w,'height':h},has_touch=w<500)
   a.add_init_script("window.requestAnimationFrame=()=>{};let seed=731;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}")
   errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
   a.goto(Path(path).resolve().as_uri())
   result=a.evaluate("""([k,x,y,keyspec])=>{
    if(!p)start(k);sound=false;world();p.x=x;p.y=y;cx=x;cy=y;
    let maxAll=0,maxHit=0,first=null,firstClear=null,prev=0,peak=[],lastPoint=null,steps=0,damageTaken=0;
    for(let i=0;i<240;i++){
     let before=p.hp;
     for(let key of keyspec)keys[key]=i<45?1:0;
     step(1/60);steps++;
     damageTaken+=Math.max(0,before-p.hp);
     const all=mobs.flatMap(m=>m.hp>0&&m.arrival<=0?[m.cast,m.bolt].filter(Boolean).map(a=>[m,a]):[]),
       h=all.filter(([m,a])=>!obstruction(m,p)&&!a.blocked&&(a.spots||[a]).some(z=>dist(z)<z.r&&dist(z)>=(z.inner||0)));
     if(h.length&&first===null)first=(i+1)/60;
     if(!h.length&&prev&&firstClear===null)firstClear=(i+1)/60;
     prev=h.length;
     if(h.length>maxHit){maxHit=h.length;peak=h.map(([m,a])=>[m.id,m.type,a.label||'bolt']);lastPoint=[p.x,p.y]}
     maxAll=Math.max(maxAll,all.length);
     if(!live)break;
    }
    draw();return {maxAll,maxHit,first,firstClear,peak,peakPosition:lastPoint,end:[p.x,p.y],HP:p.hp,live,steps,damageTaken,kills:p.kills}
   }""",[k,x,y,keyspec])
   assert result['steps']==240 and result['live'] and not errors,errors
   assert result['first'] is not None and result['firstClear'] is not None,result
   assert result['maxHit']==1 and result['maxAll']==1,result
   assert result['damageTaken']>0,result # no immunity for idle players
   # The admission rule must never apply to the modes or deliberate pulls below.
   assert a.evaluate("""()=>{
      let m=mobs.find(e=>e.home&&e.type!==4&&!e.tidekeeper&&e.hp>0);
      p.x=160;p.y=0;p.l=1;p.kills=0;p.night=false;openingRecovery=time+10;
      if(openingAdmit(m))return false;
      m.aggro=time+1;if(!openingAdmit(m))return false;m.aggro=0;
      p.night=true;if(!openingAdmit(m))return false;p.night=false;
      p.l=2;if(!openingAdmit(m))return false;p.l=1;
      p.kills=1;if(!openingAdmit(m))return false;p.kills=0;
      p.x=301;if(!openingAdmit(m))return false;p.x=160;
      m.type=4;if(!openingAdmit(m))return false;
      return true
   }""")
   print('FIRST_HUNT_PROBE',dumps({'page':path,'class':k,'route':name,**result}),flush=True)
   a.close()
 b.close()
