"""Weapon mastery progression: actual step-based controlled fixtures on both generated pages."""
import os,json,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
raw=(root/'index.html').read_bytes()
classicraw=(root/'knight.html').read_bytes()
SCRIPT=r"""({k,i,rank})=>{
slots[k]=null;start(k);sound=false;frame(0);time=4;p.x=cx=-110;p.y=cy=-97;p.l=8;p.skill=rank===2?23:12;p.style=i;p.mp=100;shield=0;heading=face=Math.PI;paintActions();mobs=[];shots=[];fx=[];queued=null;swing=dash=0;target=null;respawn=[];for(let ii=0;ii<camps.length;ii++)respawn[ii]=1000;
const layout=!k&&i===1?[[-170,-97,1],[-210,-97,2],[-250,-97,3],[-110,-242,4],[-420,-97,5],[-420,-207,6]]:k&&i===0?[[-170,-97,1],[-250,-97,2],[-280,-97,3],[-420,-230,4],[-420,-137,5],[-420,-207,6]]:k&&i===2?[[-170,-97,1],[-230,-137,2],[-260,-97,3],[-110,-230,4],[-420,-160,5],[-420,-207,6]]:[[-170,-97,1],[-210,-97,2],[-250,-97,3],[-110,-230,4],[-170,-137,5],[-170,-207,6]];
if(rank===2){
 p.bell={v:1,accepted:true,found:127,bound:true,tracking:false};spawn(-170,-97,5,777);let foe=mobs[0];foe.arrival=0;foe.hp=1;foe.wait=99;target=foe;
 window.dispatchEvent(new KeyboardEvent('keydown',{key:'j'}));window.dispatchEvent(new KeyboardEvent('keyup',{key:'j'}));for(let j=0;j<70&&p.skill<24;j++)step(.02);
 if(p.skill<24||$('levelCelebration').hidden||!$('levelCelebration').textContent.includes('Weapon mastery II'))throw Error('mastery unlock failed '+p.skill);
 if(getComputedStyle($('levelCelebration')).pointerEvents!=='none')throw Error('banner blocks inputs');
 p.x=cx=-110;p.y=cy=-97;p.mp=100;shield=0;mobs=[];shots=[];fx=[];queued=null;swing=dash=0;target=null;techniqueReady=0;paintActions();hudText();draw();
 if(!$('weaponTechnique').getAttribute('aria-label').includes(' II'))throw Error('mastery control label');
}
for(const [x,y,id] of layout){spawn(x,y,id===1?2:5,id);let m=mobs.at(-1);m.hp=m.max=1000;m.wait=99;m.home={x,y};m.arrival=0;if(id===1)m.guard=time+99}
spawn(-160,-97,5,9);mobs.at(-1).arrival=2;mobs.at(-1).hp=1000;target=mobs[0];
const t=activeTechnique(),before=mobs.map(m=>({id:m.id,hp:m.hp,guard:m.guard||0}));
window.dispatchEvent(new KeyboardEvent('keydown',{key:'l'}));window.dispatchEvent(new KeyboardEvent('keyup',{key:'l'}));
if(!queued?.technique)throw Error('not queued');
for(let i=0;i<30&&queued;i++)step(.02);
const after=mobs.map(m=>({id:m.id,hp:m.hp,guard:m.guard||0,slow:m.slow}));
const hit=after.filter(m=>before.find(b=>b.id===m.id).hp>m.hp).map(m=>m.id);
const result={k,i,rank,t,hit,mana:p.mp,guard:after.find(m=>m.id===1).guard,ward:techWardUntil-time,active:techniqueReady-time,art:fx.some(f=>f.techArt)};
if(hit.includes(9)||hit.length>t.limit||p.mp>100||p.mp<0||!result.art)throw Error('bad outcome '+JSON.stringify(result));
const old=techniqueReady;stylePick((i+1)%arsenals[k].length);if(old!==techniqueReady)throw Error('cooldown reset');save();const saved=JSON.stringify([p.skill,p.bell,p.style,p.pack,p.gold]);start(k);if(JSON.stringify([p.skill,p.bell,p.style,p.pack,p.gold])!==saved||!$('levelCelebration').hidden)throw Error('save or banner replay');return result
}"""
GRANTS=r"""({name})=>{
 slots[0]=null;start(0);sound=false;frame(0);time=5;p.l=8;p.xp=0;p.skill=23;p.vale=true;p.room=0;p.fallen=0;p.x=cx=0;p.y=cy=0;p.hp=life();p.origin=[0,0,true];mobs=[];shots=[];fx=[];
 const m={id:0,type:4,x:0,y:0,level:1,archive:'serpent',resolved:1,abyss:1};
 if(name==='archive'){p.room=5;p.dawns=1;p.light=2;p.archive={v:1,stage:'causeway',clears:0,shortcut:false};archiveVictory(m)}
 else if(name==='light'){p.room=4;m.type=5;lightVictory(m)}
 else if(name==='ash'){p.room=7;p.dawns=1;p.light=2;p.archive={v:1,stage:'complete',clears:1,shortcut:true};p.ash={v:1,heard:3,oath:1,won:false};ashVictory(m)}
 else if(name==='trail'){p.room=8;p.dawns=1;p.light=2;p.archive={v:1,stage:'complete',clears:1,shortcut:true};p.ash={v:1,heard:3,oath:1,won:true};p.trail={...freshTrail(),second:true,resolved:3,clean:3};p.fallen=31;m.id=5;trailKill(m)}
 else if(name==='abyss'){p.room=9;p.abyss=AbyssRules.freshAbyss();abyssVictory(m)}
 if(p.skill<24||$('levelCelebration').hidden||!$('levelCelebration').textContent.includes('Weapon mastery II'))throw Error(name+' did not announce '+p.skill);
 const banner=$('levelCelebration').textContent,deadline=levelUntil;
 gain(0);if($('levelCelebration').textContent!==banner||levelUntil!==deadline)throw Error('duplicate '+name);
 return {name,skill:p.skill,banner,level:p.l}
}"""
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader','--no-sandbox'])
 out=[];grants=[];evidence=Path('/tmp/weapon-mastery-evidence');evidence.mkdir(exist_ok=True)
 for classic in [False,True]:
  a=b.new_page(viewport={'width':390,'height':844} if classic else {'width':960,'height':600},has_touch=True,reduced_motion='reduce' if classic else 'no-preference')
  errs=[];a.on('pageerror',lambda e:errs.append(str(e)))
  a.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.7')
  a.route('**/*',lambda route:route.fulfill(content_type='text/html',body=classicraw if classic else raw) if route.request.resource_type=='document' else route.abort())
  a.goto('https://mastery.invalid/'+('knight.html' if classic else 'index.html'));assert a.locator('#weaponTechnique').count()==1
  for k in [0,1]:
   for i in range(4-k):
    for rank in [1,2]:
     r=a.evaluate(SCRIPT,dict(k=k,i=i,rank=rank));r['classic']=classic;out.append(r)
  for name in ['archive','light','ash','trail','abyss']:
   g=a.evaluate(GRANTS,dict(name=name));g['classic']=classic;grants.append(g)
   a.screenshot(path=str(evidence/f'{name}-{classic}.png'))
  assert not errs,errs
  box=a.locator('#weaponTechnique').bounding_box();assert box and box['width']>=44 and box['height']>=44
  a.close()
 b.close()
 assert len(grants)==10 and len(out)==28
 for classic in [False,True]:
  for k in [0,1]:
   for i in range(4-k):
    lo,hi=[r for r in out if (r['classic'],r['k'],r['i'])==(classic,k,i)]
    assert lo['t']['cost']==hi['t']['cost'] and lo['t']['cool']==hi['t']['cool'] and lo['t']['scale']==hi['t']['scale']
    if k==0 and i==0: assert lo['guard']>0 and hi['guard']==0
    elif k==0 and i==1: assert hi['t']['reach']>lo['t']['reach'] and 3 in hi['hit'] and 3 not in lo['hit']
    elif k==0 and i==2: assert hi['ward']>lo['ward']+.6
    elif k==0 and i==3: assert len(hi['hit'])==3 and len(lo['hit'])==2
    elif k==1 and i==0: assert hi['t']['radius']==120 and 3 in hi['hit'] and 3 not in lo['hit']
    elif k==1 and i==1: assert hi['mana']>lo['mana']+5
    elif k==1 and i==2: assert hi['t']['width']==43 and 2 in hi['hit'] and 2 not in lo['hit']
 print(json.dumps(out),flush=True)
 (evidence/'results.json').write_text(json.dumps({'roles':out,'grants':grants},indent=2))
