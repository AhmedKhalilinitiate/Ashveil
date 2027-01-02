"""S01: tracked Bell status retains real combat cues without changing combat or save data."""
import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=Path(os.environ["STATUS_BASE"])
OUT=Path('/tmp/combat-status-evidence');OUT.mkdir(exist_ok=True)
SETUP="""([k,boss])=>{slots[k]=null;start(k);sound=false;frame(0);p.vale=true;p.l=12;p.skill=24;p.night=true;p.kills=1;p.hunt=1;p.bell={v:1,accepted:true,found:0,bound:false,tracking:true};time=10;p.hp=life();p.mp=100;shield=0;craftWardUntil=0;chill=0;wounds=0;bleedUntil=0;queued=null;swing=dash=0;target=null;mobs=[];for(let i=0;i<camps.length;i++)respawn[i]=1000;
if(boss){p.x=cx=0;p.y=cy=1440;respawn=[];world();let v=mobs.find(m=>m.tidekeeper);if(!v)throw Error('Vesper fixture');mobs=[v];v.x=0;v.y=1340;v.hp=v.max*.49;v.wait=v.arrival=0;window.statusFoe=v}
else{p.x=cx=-110;p.y=cy=-97;spawn(-170,-97,5,0);window.statusFoe=mobs.at(-1);statusFoe.wait=99;statusFoe.arrival=0}
target=statusFoe;injury(10,statusFoe);chill=1.4;craftWardUntil=time+2.4;paintActions();hudText();draw()}"""
def run(b,mode,k,w,h,boss):
 ctx=b.new_context(viewport={'width':w,'height':h},has_touch=w<1000,reduced_motion='reduce')
 ctx.add_init_script("window.requestAnimationFrame=()=>0;Math.random=()=>.7")
 page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 name='knight.html' if mode=='classic' else 'index.html'
 version=['base'];url='http://status.invalid/'+name+'?classic='+('1' if mode=='classic' else '0')
 page.route('http://status.invalid/**',lambda r:r.fulfill(status=200,content_type='text/html',body=((BASE if version[0]=='base' else Path.cwd())/name).read_bytes()) if r.request.resource_type=='document' else r.abort())
 traces=[]
 for ver in ['base','candidate']:
  version[0]=ver;page.goto(url);j=page.evaluate;j(SETUP,[k,boss])
  assert j("!!journeyBeat()?.bell")
  assert 'Wounds' not in page.locator('#goal').inner_text()
  assert 'Chilled' not in page.locator('#goal').inner_text()
  assert 'Stoneveil' not in page.locator('#goal').inner_text()
  if ver=='candidate':
   panel=page.locator('#combatStatus');assert panel.is_visible()
   s=panel.inner_text();assert 'Wounds +25% · 5s' in s and 'Chilled' in s and 'Stoneveil ward · 2.4s' in s,s
   rects=j("""()=>{let s=document.querySelector('#combatStatus').getBoundingClientRect();return [...document.querySelectorAll('#goal,#info,#bag,#gateBtn,#trialBtn,#northHunt,#orders,#stick,#actions,#weaponTechnique')].filter(e=>!e.hidden&&getComputedStyle(e).display!=='none').map(e=>{let r=e.getBoundingClientRect();return [e.id,Math.min(s.right,r.right)-Math.max(s.left,r.left),Math.min(s.bottom,r.bottom)-Math.max(s.top,r.top)]})}""")
   assert not [r for r in rects if r[1]>0 and r[2]>0],rects
  page.screenshot(path=str(OUT/f'{ver}-{mode}-{k}-{w}x{h}-{"vesper" if boss else "wolf"}.jpg'),type='jpeg',quality=80)
  if w<1000:page.locator('#actions button').nth(1).tap()
  else:page.keyboard.press('Space')
  assert j('cd[1]>0')
  j("for(let i=0;i<8;i++)step(.02);hudText()")
  traces.append(j("({hp:p.hp,mp:p.mp,wounds,chill,ward:craftWardUntil,ready:cd[1],quest:JSON.stringify(p.bell)})"))
  j('time+=6;chill=0;wounds=0;hudText()')
  if ver=='candidate':
   assert 'Stoneveil' not in panel.inner_text() and 'Chilled' not in panel.inner_text() and 'Wounds' not in panel.inner_text()
   assert 'Nightfall' in panel.inner_text()
   j('p.bell.tracking=false;hudText()')
   assert panel.is_hidden() and 'Nightfall' in page.locator('#goal').inner_text()
 assert traces[0]==traces[1],traces
 assert not errors,errors
 ctx.close();return dict(mode=mode,k=k,size=[w,h],boss=boss,trace=traces[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 rows=[run(b,m,k,w,h,boss) for m in ['classic','webgl'] for k in [0,1] for w,h,boss in [(360,800,False),(390,844,True),(844,390,True),(1366,768,False)]]
 b.close();print('PASS',len(rows),'matched HUD/input cases');(OUT/'results.json').write_text(json.dumps(rows,indent=2))
