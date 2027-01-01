"""P2 actual game-loop balance audit. Synthetic fixtures only; no human pacing claims."""
import os,json,sys,hashlib,statistics
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'p1-journey'))
from browser_test import attach
BASE='2a921a39abcae5295f60b4b7316ba34e0eeb72b4'
raw=(ROOT/'index.html').read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==BASE
edits=[["const activeTechnique=()=>techniques[p.k][p.style]","const skillMastery=[\n [{guardBreak:true},{reach:150},{wardHit:2.75},{limit:3}],\n [{radius:120},{dualRefund:18},{width:43}]\n]\nconst activeTechnique=()=>rank()>=2?{...techniques[p.k][p.style],...skillMastery[p.k][p.style]}:techniques[p.k][p.style]"],["dist(m,primary)<96","dist(m,primary)<(t.radius||96)"],["techWardUntil=time+2","techWardUntil=time+(targets.length?(t.wardHit||2):2)"],["for(const m of targets){\n  effect(m,28,color,.36)","for(const m of targets){\n  if(t.guardBreak&&m.type===2&&m.guard>time&&!m.trial&&!m.divine){m.guard=0;if(!reduced)effect(m,35,'#ffd592',.4,'Guard opened')}\n  effect(m,28,color,.36)"],["if(t.mode==='split'&&targets.length)p.mp=min(100,p.mp+12)","if(t.mode==='split'&&targets.length)p.mp=min(100,p.mp+(targets.length>=2?(t.dualRefund||12):12))"]]
changed=raw.decode()
for before,after in edits:
    assert changed.count(before)==1,(before,changed.count(before))
    changed=changed.replace(before,after)
mastered=changed.encode()
SCRIPT=r"""({k,i,rank})=>{
slots[k]=null;start(k);sound=false;frame(0);time=4;p.x=cx=-110;p.y=cy=-97;p.l=8;p.skill=rank*12;p.style=i;p.mp=100;shield=0;heading=face=Math.PI;paintActions();mobs=[];shots=[];fx=[];queued=null;swing=dash=0;target=null;respawn=[];for(let ii=0;ii<camps.length;ii++)respawn[ii]=1000;
const layout=!k&&i===1?[[-170,-97,1],[-210,-97,2],[-250,-97,3],[-110,-242,4],[-420,-97,5],[-420,-207,6]]:k&&i===0?[[-170,-97,1],[-250,-97,2],[-280,-97,3],[-420,-230,4],[-420,-137,5],[-420,-207,6]]:k&&i===2?[[-170,-97,1],[-230,-137,2],[-260,-97,3],[-110,-230,4],[-420,-160,5],[-420,-207,6]]:[[-170,-97,1],[-210,-97,2],[-250,-97,3],[-110,-230,4],[-170,-137,5],[-170,-207,6]];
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
const old=techniqueReady;stylePick((i+1)%arsenals[k].length);if(old!==techniqueReady)throw Error('cooldown reset');return result
}"""
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader','--no-sandbox'])
 out=[]
 for classic in [False,True]:
  a=b.new_page(viewport={'width':960,'height':600})
  errs=[];a.on('pageerror',lambda e:errs.append(str(e)))
  a.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.7')
  a.route('**/*',lambda route:route.fulfill(content_type='text/html',body=mastered) if route.request.resource_type=='document' else route.abort())
  a.goto('https://mastery.invalid/index.html'+('?classic=1' if classic else ''))
  for k in [0,1]:
   for i in range(4-k):
    for rank in [1,2]:
     r=a.evaluate(SCRIPT,dict(k=k,i=i,rank=rank));r['classic']=classic;out.append(r)
  assert not errs,errs
  a.close()
 b.close()
 assert len(out)==28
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
 Path('/tmp/weapon-mastery-fixtures.json').write_text(json.dumps(out))
