"""Play the public live deployment with real browser inputs in isolated profiles.
No page-state mutation, no game-loop injection, no existing user saves.
"""
import os,re,time,json,hashlib,urllib.request,base64
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
root=Path('live-playtest');root.mkdir(exist_ok=True)
BASE='https://ahmedkhalilinitiate.github.io/Ashveil/'
routes=[('desktop','index.html',844,540,'Cinder Knight','68023f78dd4c5ae62918fc4eafb9e7c38668570c'),('touch','index.html',390,844,'Frostweaver','68023f78dd4c5ae62918fc4eafb9e7c38668570c'),('classic','knight.html',390,844,'Cinder Knight','d0d2b9eb1b39bb0a49647cbc7cbb0610658c909a'),('classic-frost','index.html',390,844,'Frostweaver','68023f78dd4c5ae62918fc4eafb9e7c38668570c')]
def fetch_hash(url):
 with urllib.request.urlopen(url,timeout=40) as r:raw=r.read()
 return hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
def state(a):
 return a.evaluate("""()=>{if(!p)return {active:false};return {active:live,renderer:view3()?'WebGL':'Classic',x:Math.round(p.x),y:Math.round(p.y),level:p.l,hp:Math.ceil(p.hp),maxhp:life(),kills:p.kills,pack:p.pack.length,bell:!!p.bell,wolfScreen:(()=>{const m=mobs.find(m=>m.id===0&&m.hp>0);return m?place(m.x,m.y,34):null})(),ground:p.floorLoot.length,gold:p.gold,xp:p.xp,here:here(),riposte:riposte>0,dodgeCue:!!document.querySelector('.evade-now'),fault:runtimeFault,modal:modal.hidden?'':panel.innerText.slice(0,180),simulationTime:+time.toFixed(2),hazard:!!mobs.find(m=>m.cast),visibleLoot:tagsOnFloor.map(v=>({x:v.X,y:v.Y})),goal:goal.innerText,frameDropped:+frameDropped.toFixed(3)}}""")
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 results=[]
 for name,page,w,h,hero,expected in routes:
  url=BASE+page+'?v='+os.getenv('ASHVEIL_RELEASE','techniques-release')+('&classic=1' if name=='classic-frost' else '');actual=fetch_hash(url)
  if actual!=expected:raise RuntimeError(f'Live page changed from planned base: {page} {actual}')
  a=b.new_page(viewport={'width':w,'height':h},has_touch=name!='desktop',is_mobile=name!='desktop')
  errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
  t0=time.monotonic();events=[]
  def note(event):
   v=state(a);events.append({'event':event,'wallSeconds':round(time.monotonic()-t0,2),'state':v});print('PLAYTEST_EVENT',name,event,v,flush=True)
   return v
  def shot(label):a.screenshot(path=str(root/f'{name}-{label}.png'))
  def tapaction(i):
   r=a.locator('#actions button').nth(i).bounding_box()
   if r:a.touchscreen.tap(r['x']+r['width']/2,r['y']+r['height']/2)
  def move(dx,ms,dy=0):
   if name=='desktop':
    keys=(['a' if dx<0 else 'd'] if abs(dx)>.25 else [])+(['w' if dy<0 else 's'] if abs(dy)>.25 else [])
    for key in keys:a.keyboard.down(key)
    a.wait_for_timeout(ms)
    for key in keys:a.keyboard.up(key)
   else:
    rect=a.locator('#stick').bounding_box();x=rect['x']+rect['width']/2;y=rect['y']+rect['height']/2
    c=a.context.new_cdp_session(a);c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y,'id':1}]})
    c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*47,'y':y+dy*47,'id':1}]})
    a.wait_for_timeout(ms);c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});c.detach()
  try:
   a.goto(url,wait_until='load',timeout=60000)
   if name!='classic':a.get_by_role('button',name=re.compile(hero)).first.click()
   else:a.wait_for_function('()=>!!p && live',timeout=30000)
   a.locator('#starting').wait_for(state='hidden',timeout=30000)
   a.wait_for_timeout(500);v=note('fresh hero loaded');assert v['renderer']==('Classic' if name.startswith('classic') else 'WebGL');shot('spawn')
   move(-1,850);a.wait_for_timeout(300);note('west road');shot('road')
   if name=='desktop':a.keyboard.down('j')
   attack_start=time.monotonic();dodges=0;firstCue=False
   while time.monotonic()-attack_start<40:
    v=state(a)
    if v['fault'] or v['bell'] or not v['active']:break
    if v.get('wolfScreen'):
     x,y=v['wolfScreen'][:2]
     if 12<x<w-12 and 100<y<h-135:
      if name=='desktop':a.mouse.click(x,y)
      else:a.touchscreen.tap(x,y)
    if v['dodgeCue']:
     if not firstCue:shot('danger');firstCue=True
     if name=='desktop':a.keyboard.press('Space')
     else:tapaction(1)
     dodges+=1
    elif name!='desktop':tapaction(3)
    a.wait_for_timeout(100)
   if name=='desktop':a.keyboard.up('j')
   v=note('first encounter ended');shot('combat')
   assert v['bell'], 'The route did not actually kill the named Briar Wolf'
   if v['ground'] and v['active']:
    for tries in range(6):
     v=state(a);visible=[q for q in v['visibleLoot'] if 0<q['x']<w and 0<q['y']<h]
     if visible:
      if name=='desktop':a.mouse.click(visible[0]['x'],visible[0]['y'])
      else:a.touchscreen.tap(visible[0]['x'],visible[0]['y'])
     elif name=='desktop':a.keyboard.press('e')
     if v['hp']<v['maxhp']*.55:
      if name=='desktop':a.keyboard.press('q')
      else:tapaction(0)
     a.wait_for_timeout(220)
     if state(a)['pack']>0:break
   v=note('loot pickup');shot('loot')
   if not v['active']:
    results.append({'mode':name,'url':url,'liveBlob':actual,'dodgesRequested':dodges,'events':events,'pageErrors':errors,'completedFirstHunt':False});a.close();continue
   if name=='desktop':a.keyboard.press('i')
   else:a.locator('#bag').tap(timeout=3000)
   a.get_by_role('button',name=re.compile('^Pack')).first.click(timeout=5000);shot('pack')
   note('pack menu')
   a.get_by_role('button',name='Hero',exact=True).first.click(timeout=4000)
   a.get_by_role('button',name='Journey',exact=True).click()
   a.get_by_role('button',name='Atlas & field guide',exact=True).click();shot('atlas')
   note('atlas menu')
   a.get_by_role('button',name='Resume',exact=True).click()
   for i in range(14):
    v=state(a)
    if v['here'] or not v['active']:break
    dist=(v['x']**2+v['y']**2)**.5 or 1
    move(-v['x']/dist,230,-v['y']/dist)
   a.wait_for_timeout(500);v=note('sanctuary return');shot('return')
   diag=None
   if v['active'] and v['here']:
    if name=='desktop':a.keyboard.press('i')
    else:a.locator('#bag').tap(timeout=3000)
    a.get_by_role('button',name='Journey',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Bell • The lost keeper',exact=True).click(timeout=5000)
    assert a.get_by_role('button',name='Take the oath',exact=True).is_visible()
    a.get_by_role('button',name='Take the oath',exact=True).click(timeout=5000)
    assert a.evaluate('p.bell.accepted && !p.bell.bound')
    shot('bell-oath')
    a.get_by_role('button',name='Journey',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Settings',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Save & heroes',exact=True).click(timeout=5000)
    a.on('dialog',lambda d:d.accept())
    with a.expect_download() as oath_download:
     a.get_by_role('button',name='Export save',exact=True).click(timeout=5000)
    oath=json.loads(oath_download.value.path().read_text())
    assert oath['bell']==dict(v=1,accepted=True,found=0,bound=False,tracking=True)
    a.reload()
    if name!='classic':a.get_by_role('button',name=re.compile(hero)).first.click()
    a.wait_for_function('!!p&&live&&p.bell?.accepted',timeout=30000)
    # Synthetic pre-bind save, created only from this disposable test hero; never the user's save.
    pre=dict(oath,x=0,y=0,kills=max(oath['kills'],4),boss=max(oath['boss'],1),bell=dict(v=1,accepted=True,found=127,bound=False,tracking=True))
    a.set_input_files('#file',dict(name='synthetic-pre-bind.json',mimeType='application/json',buffer=json.dumps(pre).encode()))
    a.wait_for_function('!!p&&live&&p.bell?.found===127&&!p.bell?.bound',timeout=30000)
    a.locator('#bag').click(timeout=5000)
    a.get_by_role('button',name='Journey',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Bell • The lost keeper',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Bind Aftertone',exact=True).click(timeout=5000)
    assert a.evaluate('p.bell.bound')
    assert a.get_by_role('button',name='Bind Aftertone',exact=True).count()==0
    shot('aftertone-bound')
    a.get_by_role('button',name='Journey',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Settings',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Save & heroes',exact=True).click(timeout=5000)
    with a.expect_download() as reward_download:
     a.get_by_role('button',name='Export save',exact=True).click(timeout=5000)
    reward=json.loads(reward_download.value.path().read_text())
    assert reward['bell']['bound'] and pre['pack']==reward['pack'] and pre['gold']==reward['gold']
    a.reload()
    if name!='classic':a.get_by_role('button',name=re.compile(hero)).first.click()
    a.wait_for_function('!!p&&live&&p.bell?.bound',timeout=30000)
    print('LIVE_BELL_OATH_AND_REWARD',name,'actual oath and bind inputs, isolated synthetic pre-bind import, exports and reloads verified',flush=True)
    a.locator('#bag').click(timeout=5000)
    a.get_by_role('button',name='Settings',exact=True).click(timeout=5000)
    a.get_by_role('button',name=re.compile('^Difficulty')).first.click(timeout=5000)
    assert 'After level 5 (level 9 in Nightfall)' in a.locator('#panel').inner_text()
    print('LIVE_ECONOMY_GUIDE',name,'visible reward grace explanation',flush=True)
    a.locator('#panel').get_by_role('button',name='Hero',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Display & controls',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Device diagnostics',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Start new capture',exact=True).click(timeout=5000)
    a.wait_for_timeout(700)
    if name=='desktop':a.keyboard.press('i')
    else:a.locator('#bag').tap(timeout=3000)
    a.get_by_role('button',name='Display & controls',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Device diagnostics',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Stop capture',exact=True).click(timeout=5000)
    with a.expect_download() as dl:a.get_by_role('button',name='Download JSON',exact=True).click(timeout=5000)
    diag=json.loads(dl.value.path().read_text());assert diag['schema']=='ashveil.playtest.v1' and diag['frameCount']>0
    shot('diagnostics');print('LIVE_DIAGNOSTICS',name,diag['frameCount'],diag['frameMs']['p95'],diag['status'],flush=True)
    # Move on an actual slope using a disposable bound-save import, then reload.
    # No test instrumentation or in-page state mutation: only standard game UI.
    slope=dict(reward,x=-410,y=-440,hp=state(a)['maxhp'],flask=3)
    a.set_input_files('#file',dict(name='bound-slope-fixture.json',mimeType='application/json',buffer=json.dumps(slope).encode()))
    a.wait_for_function('!!p&&live&&p.bell?.bound&&p.x<-250&&p.y<-300',timeout=30000)
    before=note('bound slope start')
    assert before['y']<-300 and before['x']<-250,before
    move(0,650,-1);move(1,600,-.5);after=note('bound slope climbed');shot('slope')
    if after['hp']<after['maxhp']*.55:
     if name=='desktop':a.keyboard.press('q')
     else:tapaction(0)
     a.wait_for_timeout(100)
    assert after['active'] and not after['fault'] and ((after['x']-before['x'])**2+(after['y']-before['y'])**2)**.5>25,(before,after)
    a.locator('#bag').click(timeout=5000)
    a.get_by_role('button',name='Settings',exact=True).click(timeout=5000)
    a.get_by_role('button',name='Save & heroes',exact=True).click(timeout=5000)
    with a.expect_download() as slope_download:
     a.get_by_role('button',name='Export save',exact=True).click(timeout=5000)
    slope_saved=json.loads(slope_download.value.path().read_text())
    assert slope_saved['bell']['bound'] and slope_saved['pack']==reward['pack'] and slope_saved['gold']==reward['gold']
    a.reload()
    if name!='classic':a.get_by_role('button',name=re.compile(hero)).first.click()
    a.wait_for_function('!!p&&live&&p.bell?.bound',timeout=30000)
    note('bound slope reload')
   results.append({'mode':name,'url':url,'liveBlob':actual,'dodgesRequested':dodges,'events':events,'pageErrors':errors,'completedFirstHunt':v['kills']>0 and v['pack']>0 and not v['fault'],'deviceCapture':diag})
   a.close()
  except Exception as exc:
   print('PLAYTEST_ROUTE_ERROR',name,str(exc)[:1200],flush=True)
   try:note('interruption');shot('interruption')
   except Exception:pass
   results.append({'mode':name,'url':url,'liveBlob':actual,'events':events,'pageErrors':errors,'completedFirstHunt':False,'routeError':str(exc)[:1200],'dodgesRequested':0});a.close()
 b.close()
(root/'report.json').write_text(json.dumps(results,indent=2))
canvas=Image.new('RGB',(len(routes)*520,6*280),'#11171b');d=ImageDraw.Draw(canvas)
for j,label in enumerate(['spawn','road','combat','loot','pack','atlas']):
 for i,(name,*_) in enumerate(routes):
  path=root/f'{name}-{label}.png'
  if not path.exists():continue
  im=Image.open(path).convert('RGB');im.thumbnail((510,255));canvas.paste(im,(i*520+(520-im.width)//2,j*280+25));d.text((i*520+8,j*280+5),f'{name} {label}',fill='#e5d8ac')
out=root/'Ashveil-Live-Playtest.jpg';canvas.save(out,quality=72)

for r in results:print('LIVEPLAY_RESULT',r['mode'],r['completedFirstHunt'],r['dodgesRequested'],r['pageErrors'],flush=True)

assert len(results)==4 and all(r['completedFirstHunt'] and not r['pageErrors'] and r.get('deviceCapture') and any(e['event']=='sanctuary return' and e['state']['here'] for e in r['events']) and any(e['event']=='bound slope reload' and e['state']['bell'] for e in r['events']) for r in results), 'Public route acceptance failed'
