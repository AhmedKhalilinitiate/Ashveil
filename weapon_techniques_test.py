"""Real public baseline plus controlled actual-input technique tests; not human playtesting."""
import os,json,math
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(os.getenv('TECH_EVIDENCE','/tmp/ashveil-tech-evidence'));ROOT.mkdir(exist_ok=True,parents=True)
def baseline(b):
 a=b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)
 errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
 a.goto('https://ahmedkhalilinitiate.github.io/Ashveil/?classic=1&hero=knight&v=f7a0a0bc',wait_until='domcontentloaded')
 a.wait_for_function('typeof p!=="undefined"&&live&&time>0',timeout=30000)
 assert a.locator('#actions button').count()==4
 assert a.locator('#weaponTechnique').count()==0
 a.keyboard.down('a');a.wait_for_timeout(1200);a.keyboard.up('a')
 a.keyboard.down('j');a.wait_for_timeout(2500);a.keyboard.up('j')
 print('Public baseline',a.evaluate('({position:[p.x,p.y],level:p.l,kills:p.kills,actions:[...actions.children].map(x=>x.textContent),notice:notice.textContent})'),flush=True)
 a.screenshot(path=str(ROOT/'public-baseline.png'));assert not errors,errors
 a.close()
def sample(a,k,i):
 j=a.evaluate
 j("""([k,i])=>{start(k);sound=false;frame(0);time=4;p.x=cx=-110;p.y=cy=-97;p.l=1;p.xp=need()-1;p.mp=100;shield=0;heading=face=Math.PI;p.style=i;paintActions();mobs=[];shots=[];fx=[];queued=null;swing=dash=0;target=null;hudText();document.querySelector('#starting')?.setAttribute('hidden','')}""",[k,i])
 a.keyboard.press('l')
 assert j('!queued&&p.mp===100&&techniqueReady===0')
 # Actual combat kill calls the production reward/gain path; high-health opponents are staged later.
 j("""()=>{spawn(-180,-97,5,88);let m=mobs.at(-1);m.arrival=0;m.hp=1;m.home={x:m.x,y:m.y};m.wait=99;target=m;hudText();draw()}""")
 a.keyboard.press('j')
 j('for(let i=0;i<45&&p.l<2;i++)step(.02);hudText();draw()')
 assert j("p.l===2&&!$('levelCelebration').hidden&&$('levelCelebration').textContent.includes('Weapon technique unlocked')")
 assert j("getComputedStyle($('levelCelebration')).pointerEvents==='none'&&modal.hidden")
 assert j("!reduced||(!fx.some(f=>f.label?.startsWith('LEVEL '))&&!$('levelCelebration').classList.contains('flash'))")
 a.screenshot(path=str(ROOT/f'level-{k}-{i}-{a.viewport_size["width"]}.png'))
 # Clear fixture and stage four targets: three in line/nearby + blocked or arrival control.
 j("""()=>{mobs=[];fx=[];p.mp=100;techniqueReady=0;target=null;queued=null;swing=dash=0;for(const [x,y,id] of [[-170,-97,1],[-210,-97,2],[-250,-97,3],[-110,-180,4]]){spawn(x,y,5,id);let m=mobs.at(-1);m.hp=m.max=1000;m.wait=99;m.home={x,y};m.arrival=0}spawn(-160,-97,5,9);mobs.at(-1).arrival=2;mobs.at(-1).hp=1000;target=mobs[0];hudText();draw()}""")
 t=j('activeTechnique()')
 b=a.locator('#weaponTechnique')
 rect=b.bounding_box();actions=a.locator('#actions').bounding_box();stick=a.locator('#stick').bounding_box()
 assert rect and rect['width']>=44 and rect['height']>=44
 assert rect['x']>=0 and rect['y']>=0 and rect['x']+rect['width']<=a.viewport_size['width']+1
 assert rect['y']+rect['height']<=actions['y']+1,(rect,actions)
 assert rect['x']>=stick['x']+stick['width'] or rect['y']+rect['height']<=stick['y']
 if a.viewport_size['width']<500:b.tap()
 else:a.keyboard.press('l')
 assert j('!!queued?.technique&&p.mp===100-activeTechnique().cost&&techniqueReady>time'),(k,i,t)
 before=j('mobs.map(m=>[m.id,m.hp])')
 j('strike();hudText();draw()')
 after=j('mobs.map(m=>[m.id,m.hp])')
 assert j('fx.some(f=>f.techArt&&f.mode===activeTechnique().mode)')
 a.screenshot(path=str(ROOT/f'cast-{k}-{i}-{a.viewport_size["width"]}.png'))
 ids=[x[0] for x,y in zip(before,after) if x[1]>y[1]]
 assert 1 in ids and 9 not in ids and len(ids)<=t['limit'],(t,ids)
 if t['mode']=='line': assert 4 not in ids
 if t['mode']=='ward': assert j('techWardUntil-time===2')
 if t['mode']=='split': assert j('p.mp===100-activeTechnique().cost+12')
 if t['mode']=='bloom':assert j('mobs[0].slow>=3')
 mana=j('p.mp');a.keyboard.press('l');assert j('p.mp')==mana and j('queued===null')
 # No cooldown reset on switching style, no false celebration on reload.
 j('let oldTechReady=techniqueReady;stylePick((p.style+1)%arsenals[p.k].length);if(techniqueReady!==oldTechReady)throw Error("cooldown reset");save()')
 saved=j('JSON.stringify([p.l,p.xp,p.mp,p.style,p.pack,p.gold,p.bell])')
 j('start(p.k);hudText()')
 assert j("JSON.stringify([p.l,p.xp,p.mp,p.style,p.pack,p.gold,p.bell])")==saved and j("$('levelCelebration').hidden")
 print('PASS',k,i,t['name'],ids,flush=True)
 a.screenshot(path=str(ROOT/f'technique-ready-{k}-{i}-{a.viewport_size["width"]}.png'))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 baseline(b)
 import itertools
 for mode,k,i in ((m,k,i) for m in ['webgl','classic'] for k in (0,1) for i in range(4-k)):
  width,height=(960,600) if mode=='webgl' else ((844,390) if i==2 else ((360,800) if i%2 else (390,844)))
  a=b.new_page(viewport={'width':width,'height':height},has_touch=True,is_mobile=mode=='classic',reduced_motion='reduce' if i%2 else 'no-preference')
  errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
  a.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.7')
  a.goto(Path('index.html' if mode=='webgl' else 'knight.html').resolve().as_uri())
  sample(a,k,i)
  assert a.evaluate('!!view3()')==(mode=='webgl')
  assert not errors,errors
  a.close()
 b.close()
