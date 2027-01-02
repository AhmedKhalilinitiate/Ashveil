from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
BASE=Path('/tmp/qc41-base')
CAND=Path('/tmp/qc41-candidate')
OUT=Path('/tmp/qc41');OUT.mkdir(exist_ok=True)
SET="""k=>{slots[k]=null;start(k);sound=false;frame(0);time=10;p.x=cx=0;p.y=cy=0;p.l=12;p.skill=24;p.tree=48;p.hp=life();p.mp=100;shield=0;heading=face=Math.PI;p.style=0;paintActions();mobs=[];shots=[];fx=[];queued=null;swing=dash=0;target=null;respawn=[];for(let i=0;i<camps.length;i++)respawn[i]=1000;p.boss=1;p.kills=19;p.hunt=1;p.bell={v:1,accepted:true,found:127,bound:true,tracking:false};p.abyss={v:1,cleared:3,claimed:true};p.pack=[[0,5,24,k]];if(!save())throw Error('fixture save');armory()}"""
COMBAT="""()=>{resume();p.x=cx=-110;p.y=cy=-97;time=10;p.mp=100;shield=0;fx=[];mobs=[];shots=[];queued=null;swing=dash=0;techniqueReady=0;target=null;riposte=2.5;const positions=[[-170,-97,1],[-182,-62,2],[-55,-97,3],[-170,-190,4]];if(p.k){const center={x:-170,y:-97};let found=null;for(let deg=0;deg<360&&!found;deg+=10){let a=deg*Math.PI/180,v={x:center.x+138*Math.cos(a),y:center.y+138*Math.sin(a)};if(!obstruction(p,v)&&!obstruction(center,v)&&positions.slice(0,3).every(([x,y])=>Math.hypot(v.x-x,v.y-y)>45))found=[v.x,v.y,4]}if(!found)throw Error('No unobstructed winter field outer target');positions[3]=found}for(const [x,y,id] of positions){spawn(x,y,5,id);const m=mobs.at(-1);m.hp=m.max=10000;m.wait=99;m.home={x,y};m.arrival=0}target=mobs[0];paintActions();hudText()}"""
def route(b,k,classic):
 ctx=b.new_context(viewport={'width':390,'height':844} if classic else {'width':960,'height':640},has_touch=classic,reduced_motion='reduce' if classic else 'no-preference')
 ctx.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.7')
 pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
 ver=['candidate'];name='knight.html' if classic and not k else 'index.html';url='http://qc41.invalid/'+name+'?classic='+('1' if classic else '0')
 ctx.route('http://qc41.invalid/**',lambda r:r.fulfill(status=200,content_type='text/html',body=((BASE if ver[0]=='base' else CAND)/name).read_bytes()) if r.request.resource_type=='document' else r.abort())
 pg.goto(url);j=pg.evaluate;j(SET,k)
 choice1='Glacial focus' if k else 'Judgment thrust';choice2='Winter field' if k else 'Reaping circle'
 raw0=j('localStorage.getItem(active(p.k))');assert j('p.v')==2
 pg.get_by_role('button',name='Specialize '+('Frost staff' if k else 'Longsword'),exact=False).click()
 assert pg.get_by_role('heading',name='Technique specialization').is_visible()
 assert j('document.querySelectorAll("button button").length')==0
 assert pg.get_by_role('button',name='Neutral',exact=False).is_disabled()
 assert j('localStorage.getItem(active(p.k))')==raw0
 j('p.x=500;chooseSpecialization(1);p.x=0')
 assert j('p.v')==2 and j('localStorage.getItem(active(p.k))')==raw0
 j('p.skill=12;chooseSpecialization(1);p.skill=24')
 assert j('p.v')==2
 # Failed active write; check memory and on-disk state, then genuine UI choice.
 j('()=>{window.qcSet=Storage.prototype.setItem;Storage.prototype.setItem=function(key,value){if(key===active(p.k))throw Error("synthetic quota");return window.qcSet.call(this,key,value)}}')
 pg.get_by_role('button',name=choice1,exact=False).click()
 assert j('p.v')==2 and j('localStorage.getItem(active(p.k))')==raw0 and j('slots[p.k].v')==2
 j('()=>{Storage.prototype.setItem=window.qcSet}')
 pg.get_by_role('button',name=choice1,exact=False).click()
 assert j('p.v')==3 and j('specializationChoice(p.k,0)')==1
 assert j('JSON.parse(localStorage.getItem(active(p.k))).specializations.choices[specializationId(p.k,0)]')==1
 assert j('document.querySelectorAll("button button").length')==0
 assert pg.get_by_role('button',name=choice2,exact=False).bounding_box()['height']>=44
 pg.screenshot(path=str(OUT/f'{classic}-{k}-menu.png'))
 rows=[]
 for choice in [1,2,0]:
  if choice!=1:
   j('p.x=cx=p.y=cy=0;queued=null;swing=dash=0;specializationMenu()')
   oldcd=j('techniqueReady')
   pg.get_by_role('button',name=choice2 if choice==2 else 'Neutral',exact=False).click()
   assert j('specializationChoice(p.k,0)')==choice and j('p.v')==3 and j('techniqueReady')==oldcd
  j(COMBAT)
  label=pg.locator('#weaponTechnique').get_attribute('aria-label')
  assert (choice1 if choice==1 else choice2 if choice==2 else ('Frost bloom' if k else 'Sundering arc')).lower() in label.lower(),label
  if classic:pg.locator('#weaponTechnique').tap()
  else:pg.keyboard.press('l')
  assert j('!!queued?.technique')
  cost=j('queued.technique.cost');cool=j('queued.technique.cool');assert j('techniqueReady')==10+cool
  assert cost==(32 if k and choice==2 else 28 if k else 26)
  assert cool==(8 if k else 7)
  j('for(let i=0;i<50&&queued;i++)step(.02);hudText();draw()')
  if k:assert j('fx.find(f=>f.techArt)?.radius')==({1:32,2:155,0:120}[choice])
  assert j('riposte')==0 and abs(j('techniqueReady')-(10+cool-2))<1e-6
  rows.append(j('({hp:mobs.map(m=>m.hp),targets:fx.find(f=>f.techArt)?.targets.length??0,ready:techniqueReady,mana:p.mp})'))
  pg.screenshot(path=str(OUT/f'{classic}-{k}-{choice}.png'))
 assert rows[0]['targets']==1 and rows[1]['targets']>rows[2]['targets']>=2 and rows[0]['hp'][0]<rows[2]['hp'][0]<rows[1]['hp'][0],rows
 assert [10000-r['hp'][0] for r in rows]==([100,65,80] if k else [134,77,111]),rows
 # Actual choose again then exact same-origin floor rollback.
 j('p.x=cx=p.y=cy=0;queued=null;swing=dash=0;specializationMenu()')
 pg.get_by_role('button',name=choice2,exact=False).click()
 saved=j('encode(snapshot())');assert j('save()') is True
 for vv in ['base','candidate']:
  ver[0]=vv;pg.goto(url);j(f'if(p?.k!=={k})start({k});if(!save())throw Error("roundtrip")')
  assert j('encode(snapshot())')==saved
 assert j('p.bell.bound && p.pack.some(a=>a[1]===5) && p.v===3 && specializationChoice(p.k,0)===2')
 # Actual style swaps other styles retain base neutral specs and shared cooldown.
 j('p.x=cx=p.y=cy=0;queued=null;swing=dash=0;armory()')
 for i in range(1,3 if k else 4):
  j(f'stylePick({i});armory()');assert j('specializationChoice(p.k,p.style)')==0
  assert not pg.get_by_role('button',name='Specialize ',exact=False).count()
 j('stylePick(0);armory()');assert j('specializationChoice(p.k,0)')==2
 assert not errs,errs
 ctx.close();return {'class':k,'classic':classic,'rows':rows,'labels':label}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 rows=[route(b,k,classic) for classic in (False,True) for k in (0,1)]
 b.close();print('QC41 PASS',len(rows),json.dumps(rows));(OUT/'results.json').write_text(json.dumps(rows,indent=2))
