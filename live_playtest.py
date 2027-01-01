"""Play the public live deployment with real browser inputs in isolated profiles.
No page-state mutation, no game-loop injection, no existing user saves.
"""
import os,re,time,json,hashlib,urllib.request,base64
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
root=Path('live-playtest');root.mkdir(exist_ok=True)
BASE='https://ahmedkhalilinitiate.github.io/Ashveil/'
routes=[('desktop','index.html',844,540,'Cinder Knight','16114e6c646ba85158ed33905de7953065784730'),('touch','index.html',390,844,'Frostweaver','16114e6c646ba85158ed33905de7953065784730'),('classic','knight.html',390,844,'Cinder Knight','3f0c47f27bce1bc7695d6dbe993ceef31d89b528')]
def fetch_hash(url):
 with urllib.request.urlopen(url,timeout=40) as r:raw=r.read()
 return hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
def state(a):
 return a.evaluate("""()=>{if(!p)return {active:false};return {active:live,renderer:view3()?'WebGL':'Classic',x:Math.round(p.x),y:Math.round(p.y),level:p.l,hp:Math.ceil(p.hp),maxhp:life(),kills:p.kills,pack:p.pack.length,ground:p.floorLoot.length,gold:p.gold,xp:p.xp,here:here(),riposte:riposte>0,dodgeCue:!!document.querySelector('.evade-now'),fault:runtimeFault,modal:modal.hidden?'':panel.innerText.slice(0,180),simulationTime:+time.toFixed(2),hazard:!!mobs.find(m=>m.cast),visibleLoot:tagsOnFloor.map(v=>({x:v.X,y:v.Y})),goal:goal.innerText,frameDropped:+frameDropped.toFixed(3)}}""")
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 results=[]
 for name,page,w,h,hero,expected in routes:
  url=BASE+page+'?v=4b5ea7647ec6a697bc81f570b68333ff8b0f028d';actual=fetch_hash(url)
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
   a.wait_for_timeout(500);note('fresh hero loaded');shot('spawn')
   move(-1,850);a.wait_for_timeout(300);note('west road');shot('road')
   if name=='desktop':a.keyboard.down('j')
   attack_start=time.monotonic();dodges=0;firstCue=False
   while time.monotonic()-attack_start<40:
    v=state(a)
    if v['fault'] or v['kills']>=1 or not v['active']:break
    if v['dodgeCue']:
     if not firstCue:shot('danger');firstCue=True
     if name=='desktop':a.keyboard.press('Space')
     else:tapaction(1)
     dodges+=1
    elif name!='desktop':tapaction(3)
    a.wait_for_timeout(100)
   if name=='desktop':a.keyboard.up('j')
   v=note('first encounter ended');shot('combat')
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
   results.append({'mode':name,'url':url,'liveBlob':actual,'dodgesRequested':dodges,'events':events,'pageErrors':errors,'completedFirstHunt':v['kills']>0 and v['pack']>0 and not v['fault'],'deviceCapture':diag})
   a.close()
  except Exception as exc:
   print('PLAYTEST_ROUTE_ERROR',name,str(exc)[:1200],flush=True)
   try:note('interruption');shot('interruption')
   except Exception:pass
   results.append({'mode':name,'url':url,'liveBlob':actual,'events':events,'pageErrors':errors,'completedFirstHunt':False,'routeError':str(exc)[:1200],'dodgesRequested':0});a.close()
 b.close()
(root/'report.json').write_text(json.dumps(results,indent=2))
canvas=Image.new('RGB',(1560,6*280),'#11171b');d=ImageDraw.Draw(canvas)
for j,label in enumerate(['spawn','road','combat','loot','pack','atlas']):
 for i,(name,*_) in enumerate(routes):
  path=root/f'{name}-{label}.png'
  if not path.exists():continue
  im=Image.open(path).convert('RGB');im.thumbnail((510,255));canvas.paste(im,(i*520+(520-im.width)//2,j*280+25));d.text((i*520+8,j*280+5),f'{name} {label}',fill='#e5d8ac')
out=root/'Ashveil-Live-Playtest.jpg';canvas.save(out,quality=72)
enc=base64.b64encode(out.read_bytes()).decode()
for i in range(0,len(enc),7000):print('LIVEPLAY_B64:'+enc[i:i+7000],flush=True)
for r in results:print('LIVEPLAY_RESULT',r['mode'],r['completedFirstHunt'],r['dodgesRequested'],r['pageErrors'],flush=True)

assert len(results)==3 and all(r['completedFirstHunt'] and not r['pageErrors'] and r.get('deviceCapture') and any(e['event']=='sanctuary return' and e['state']['here'] for e in r['events']) for r in results), 'Public route acceptance failed'
