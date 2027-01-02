"""Independent exact-page combat-status UI and save compatibility verification."""
import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
P=Path('/tmp/qc42')
FIX="""k=>{slots[k]=null;start(k);sound=false;frame(0);
p.vale=true;p.l=12;p.skill=24;p.night=true;p.kills=9;p.hunt=1;
p.bell={v:1,accepted:true,found:0,bound:false,tracking:true};p.v=3;
p.specializations={schema:1,choices:Object.fromEntries(specializationIds[k].map((id,i)=>[id,i===0?1:0]))};
p.x=cx=-110;p.y=cy=-97;time=10;shield=0;craftWardUntil=0;chill=0;wounds=0;bleedUntil=0;
mobs=[];for(let i=0;i<camps.length;i++)respawn[i]=1000;
p.hp=life();p.mp=100;injury(3,null);injury(3,null);chill=1.1;craftWardUntil=time+2.3;
say('');hudText();draw()}"""
def suite(browser,k,mode,w,h):
 ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=w<1000,reduced_motion='reduce')
 ctx.add_init_script("window.requestAnimationFrame=()=>0;Math.random=()=>.7")
 pg=ctx.new_page(); errs=[];pg.on('pageerror',lambda x:errs.append(str(x)))
 ver=['base']; doc='knight.html' if mode=='classic' and k==0 else 'index.html'
 url=f'http://qc42.invalid/{doc}?classic={1 if mode=="classic" else 0}'
 pg.route('http://qc42.invalid/**',lambda r:r.fulfill(status=200,content_type='text/html',body=(P/ver[0]/doc).read_bytes()) if r.request.resource_type=='document' else r.abort())
 traces=[]
 for version in ('base','candidate'):
  ver[0]=version;pg.goto(url);j=pg.evaluate;j(FIX,k)
  assert j("!!journeyBeat()?.bell")
  assert 'Wounds' not in pg.locator('#goal').inner_text()
  if version=='candidate':
   panel=pg.locator('#combatStatus')
   assert panel.is_visible() and panel.get_attribute('aria-label')=='Combat status'
   assert 'Wounds +50%' in panel.inner_text() and 'Chilled' in panel.inner_text() and 'Stoneveil ward' in panel.inner_text()
   boxes=j("""()=>{let s=document.querySelector('#combatStatus').getBoundingClientRect();return {bounds:[s.left,s.top,s.right,s.bottom],over:[...document.querySelectorAll('#goal,#info,#bag,#gateBtn,#trialBtn,#northHunt,#orders,#stick,#actions,#weaponTechnique')].filter(e=>!e.hidden&&getComputedStyle(e).display!=='none').map(e=>{let r=e.getBoundingClientRect();return[e.id,Math.min(s.right,r.right)-Math.max(s.left,r.left),Math.min(s.bottom,r.bottom)-Math.max(s.top,r.top)]}).filter(x=>x[1]>0&&x[2]>0)}}""")
   assert not boxes['over'] and boxes['bounds'][0]>=0 and boxes['bounds'][2]<=w,boxes
   pg.screenshot(path=str(P/'out'/f'{k}-{mode}-{w}.png'))
  if w<1000:pg.locator('#actions button').nth(1).tap()
  else:pg.keyboard.press('Space')
  assert j('cd[1]>0')
  j("for(let n=0;n<10;n++)step(.02);hudText()")
  traces.append(j("({hp:p.hp,mp:p.mp,wounds,chill,ward:craftWardUntil,time,ready:cd[1],x:p.x,y:p.y})"))
  # Actual step advances expiration; no direct modification of timers.
  j("for(let n=0;n<270;n++)step(.02);hudText()")
  if version=='candidate':
   assert 'Nightfall' in panel.inner_text() and all(x not in panel.inner_text() for x in ('Wounds','Chilled','Stoneveil')),panel.inner_text()
   j('p.bell.tracking=false;hudText()')
   assert panel.is_hidden() and 'Nightfall' in pg.locator('#goal').inner_text()
   j('p.bell.tracking=true;p.night=false;hudText()')
   assert panel.is_hidden()
   j('p.night=true;hudText()')
   assert panel.is_visible()
   assert j("save()")
   raw=j("localStorage.getItem(active(p.k))")
   assert json.loads(raw)['v']==3
   for vername in ('floor','candidate'):
    ver[0]=vername;pg.goto(url)
    # use storage decoder/encoder on exact older and current builds; actual write via commit
    assert pg.evaluate("([k,raw])=>{let a=decode(raw,k);commit(a);return localStorage.getItem(active(k))===raw}",[k,raw])
 assert traces[0]==traces[1],traces
 assert not errs,errs
 print('PASS',k,mode,w,h,flush=True)
 ctx.close()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for k in (0,1):
  for mode in ('classic','webgl'):
   for w,h in [(360,800),(844,390),(1366,768)]:suite(b,k,mode,w,h)
 b.close()
print('PASS 12 independent paired routes, actual expiry/input and v3 floor write')
