"""Exercise actual weapon contact, target selection and spell resolution."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for name in ['knight.html','index.html']:
  a=b.new_page(viewport=dict(width=844,height=390),is_mobile=True,has_touch=True)
  errors=[]
  a.on('pageerror',lambda err:errors.append(str(err)))
  a.add_init_script('window.requestAnimationFrame=()=>0')
  a.goto(Path(name).resolve().as_uri()+'?hero=knight')
  a.wait_for_timeout(250)
  a.evaluate('value=>window.isWebgl=value',name=='index.html')
  for k in [0,1]:
   a.evaluate("""k=>{
    if(document.querySelector('#starting'))document.querySelector('#starting').hidden=true;start(k);p.vale=window.isWebgl;p.x=p.y=cx=cy=0;p.style=0;p.mp=100;time=10;shield=0
    const check=(x,s)=>{if(!x)throw Error(s)}
    mobs=[];shots=[];fx=[];cd=[0,0,0,0]
    for(let [x,y] of [[70,0],[219,0],[270,126],[340,0],[0,250]]){
     spawn(x,y,2,mobs.length);Object.assign(mobs[mobs.length-1],{arrival:0,hp:4000,max:4000})
    }
    let m=mobs[0]
    const swingOnce=()=>{
     queued={enemy:m,angle:0,area:false};strike()
     if(k)for(let i=0;i<8;i++)projectiles(.02)
    }
    swingOnce();check(!Resonance.anchor(),'premature')
    time+=3;swingOnce();check(!Resonance.anchor(),'expired first contact')
    time+=.6;swingOnce();check(Resonance.anchor()===m,'mark')
    p.x=-500;check(!Resonance.anchor(),'range');p.x=0
    p.vale=true;p.x=100;p.y=148;m.x=230;m.y=148;check(!Resonance.anchor(),'wall')
    p.vale=window.isWebgl;p.x=p.y=m.y=0;m.x=70
    check(Resonance.route(m).length===(k?4:3),'geometry')
    if(!k){p.y=80;check(Resonance.route(m).length===1,'strafe');p.y=0}
    time+=4.1;check(!Resonance.anchor(),'expired seal')
    riposte=2;swingOnce();check(Resonance.anchor()===m,'counter')
    hudText();draw();check(actions.children[2].classList.contains('resonant'),'skill')
   }""",k)
   if name=='index.html': assert a.evaluate('view3()'), 'WebGL renderer must be active during preview'
   if os.getenv('SCREENSHOTS'):a.screenshot(path=f'{name}-{k}-preview.jpg')
   a.locator('#actions button').nth(2).tap()
   a.evaluate("""k=>{
    if(!queued?.area||p.mp!==70)throw Error('cast')
    strike();time+=.18;draw()
    if(Resonance.anchor()||mobs[1].hp>=4000||mobs[3].hp>=4000||(mobs[2].hp<4000)!==!!k||mobs[4].hp!==4000)throw Error('wrong damage path')
   }""",k)
   if os.getenv('SCREENSHOTS'):a.screenshot(path=f'{name}-{k}-burst.jpg')
   a.evaluate("""()=>{
    let m=mobs[0];m.vael=true;m.phase=0;m.hp=3001;m.max=4000
    Resonance.mark(m,true);queued={area:true};strike()
    if(m.hp!==3000)throw Error('boss phase skipped')
    m.vael=false;m.abyss=3;m.resolved=2;m.hp=3;Resonance.mark(m,true);queued={area:true};strike();if(m.hp!==1)throw Error("Vault seal skipped")
    Resonance.mark(m,true);clearCombat();if(Resonance.anchor())throw Error('reset')
   }""")
   assert not errors,errors
   print('PASS',name,k,flush=True)
  a.close()
