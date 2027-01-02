"""Pilot specialization paired mechanics, actual choice UI and save rollback."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
BASE=Path(os.environ['SPEC_BASE'])
OUT=Path('/tmp/spec-pilot');OUT.mkdir(exist_ok=True)
SETUP="""([k,night])=>{slots[k]=null;start(k);sound=false;frame(0);time=10;p.x=cx=0;p.y=cy=0;p.l=12;p.skill=24;p.tree=48;p.night=night;p.hp=life();p.mp=100;shield=0;heading=face=Math.PI;p.style=0;paintActions();mobs=[];shots=[];fx=[];queued=null;swing=dash=0;target=null;respawn=[];for(let i=0;i<camps.length;i++)respawn[i]=1000;p.boss=1;p.kills=19;p.hunt=1;p.bell={v:1,accepted:true,found:127,bound:true,tracking:false};p.abyss={v:1,cleared:3,claimed:true};p.pack=[[0,5,24,k]];if(!save())throw Error('fixture save');armory()}"""
def case(b,mode,k,night):
 ctx=b.new_context(viewport={'width':390,'height':844} if mode=='classic' else {'width':960,'height':640},has_touch=mode=='classic',reduced_motion='reduce' if night else 'no-preference')
 ctx.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.7')
 page=ctx.new_page();errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
 name='knight.html' if mode=='classic' else 'index.html';url='http://spec.invalid/'+name+'?classic='+('1' if mode=='classic' else '0')
 ver=['base']
 page.route('http://spec.invalid/**',lambda r:r.fulfill(status=200,content_type='text/html',body=((BASE if ver[0]=='base' else Path.cwd())/name).read_bytes()) if r.request.resource_type=='document' else r.abort())
 rows=[]
 for version,choice in [('base',0),('candidate',0),('candidate',1),('candidate',2)]:
  ver[0]=version;page.goto(url);j=page.evaluate;j(SETUP,[k,night])
  # Each case uses a new disposable v2 fixture (previous selected v3 removed only in this test).
  if version=='candidate':
   page.get_by_role('button',name='Specialize '+('Frost staff' if k else 'Longsword'),exact=False).click()
   assert page.get_by_role('heading',name='Technique specialization').is_visible()
   if choice:
    if choice==1:
     old=j('encode(snapshot())')
     j("()=>{window.oldSet=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k===active(p.k))throw Error('quota fixture');return oldSet.call(this,k,v)}}")
     page.get_by_role('button',name='Glacial focus' if k else 'Judgment thrust',exact=False).click()
     assert j('p.v')==2 and j('encode(snapshot())')==old and j('localStorage.getItem(active(p.k))')==old
     j('()=>{Storage.prototype.setItem=oldSet}')
     j('p.x=200;chooseSpecialization(1);p.x=0')
     assert j('p.v')==2
    page.get_by_role('button',name=['','Glacial focus' if k else 'Judgment thrust','Winter field' if k else 'Reaping circle'][choice],exact=False).click()
    assert j('p.v')==3 and j('specializationChoice(p.k,p.style)')==choice
    assert j('JSON.parse(localStorage.getItem(active(p.k))).specializations.choices[specializationId(p.k,p.style)]')==choice
   else: assert j('p.v')==2
   page.screenshot(path=str(OUT/f'{mode}-{k}-{night}-{choice}.png'))
  j('resume();p.x=cx=-110;p.y=cy=-97;time=10;p.mp=100;shield=0;fx=[];mobs=[];shots=[];queued=null;swing=dash=0;techniqueReady=0;target=null;for(const [x,y,id] of [[-170,-97,1],[-182,-62,2],[-55,-97,3],[-170,-190,4]]){spawn(x,y,5,id);const m=mobs.at(-1);m.hp=m.max=10000;m.wait=99;m.home={x,y};m.arrival=0}target=mobs[0];if(p.k){let m=mobs[3],a=mobs[0],point;for(let n=0;n<72&&!point;n++){let r=138,ang=n*Math.PI/36,q={x:a.x+r*Math.cos(ang),y:a.y+r*Math.sin(ang)};if(dist(q)<325&&!obstruction(p,q)&&!obstruction(a,q)&&barriers().every(([x,y])=>Math.hypot(q.x-x,q.y-y)>45)&&mobs.slice(0,3).every(e=>dist(q,e)>45))point=q}if(!point)throw Error(\'fixture blocked\');m.x=point.x;m.y=point.y;m.home=point};paintActions();hudText()')
  if k and choice==2:assert j('techniqueTargets(activeTechnique(),Math.atan2(target.y-p.y,target.x-p.x)).length')==4
  if mode=='classic':page.locator('#weaponTechnique').tap()
  else:page.keyboard.press('l')
  assert j('!!queued?.technique')
  j('for(let i=0;i<40&&queued;i++)step(.02);hudText();draw()')
  rows.append(j('({hp:mobs.map(m=>m.hp),mana:p.mp,ready:techniqueReady,targets:fx.find(f=>f.techArt)?.targets.length??0})'))
  if choice==2:
   # actual reset retains v3 and neutral mechanics; no changes to current cooldown.
   j('p.x=cx=p.y=cy=0;queued=null;swing=dash=0;specializationMenu()')
   saved_ready=j('techniqueReady')
   page.get_by_role('button',name='Neutral',exact=False).click()
   assert j('p.v')==3 and j('specializationChoice(p.k,p.style)')==0 and j('techniqueReady')==saved_ready
  if choice:
   j('p.x=cx=p.y=cy=0;queued=null;swing=dash=0;specializationMenu()')
   # selected choice persisted through actual export and exact Stage A save roundtrip
   if choice==2:page.get_by_role('button',name='Winter field' if k else 'Reaping circle',exact=False).click()
   saved=j('encode(snapshot())')
   assert j('save()') is True
   for version in ['base','candidate']:
    ver[0]=version;page.goto(url);j(f'if(p?.k!=={k})start({k});if(!save())throw Error("rollback save failed")')
    assert j('encode(snapshot())')==saved
  # isolate later fixtures; no real user storage.
  j('localStorage.removeItem(active(p.k));localStorage.removeItem(previous(p.k))')
 assert rows[0]==rows[1],rows
 assert rows[2]['targets']==1 and rows[2]['hp'][0]<rows[0]['hp'][0],rows
 assert rows[3]['targets']>rows[0]['targets'] and rows[3]['hp'][0]>rows[0]['hp'][0],rows
 assert not errs,errs
 ctx.close();return dict(mode=mode,k=k,night=night,rows=rows)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 rows=[case(b,m,k,n) for m in ['classic','webgl'] for k in [0,1] for n in [False,True]]
 b.close();print('PASS',len(rows),'matched four-way cases');(OUT/'results.json').write_text(json.dumps(rows,indent=2))
