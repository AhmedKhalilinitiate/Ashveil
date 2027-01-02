"""Verify actual live UI import/export/reload in disposable profiles only."""
import os,json,hashlib,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('live-playtest');out.mkdir(exist_ok=True)
root='https://ahmedkhalilinitiate.github.io/Ashveil/'
blobs={'index.html':os.environ['ASHVEIL_INDEX'],'knight.html':os.environ['ASHVEIL_CLASSIC']}
ids=[['longsword','twin-sabers','sword-shield','ember-pistol'],['frost-staff','twin-wands','glacial-lance']]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for mode,k in [('desktop',0),('classic-touch',0),('desktop',1),('classic-touch',1)]:
  name='knight.html' if mode=='classic-touch' and k==0 else 'index.html';hero=['knight','frostweaver'][k]
  url=root+name+'?hero='+hero+'&v='+os.environ['ASHVEIL_RELEASE']+('&classic=1' if mode=='classic-touch' else '')
  with urllib.request.urlopen(url,timeout=40) as r:raw=r.read()
  assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==blobs[name]
  size=(960,600) if mode=='desktop' else (390,844)
  a=b.new_page(viewport={'width':size[0],'height':size[1]},has_touch=mode=='classic-touch',is_mobile=mode=='classic-touch')
  errors=[];a.on('pageerror',lambda e:errors.append(str(e)));a.on('dialog',lambda d:d.accept())
  a.goto(url,wait_until='domcontentloaded');a.wait_for_function('!!p&&live&&time>0',timeout=30000)
  assert a.evaluate('[p.k,p.v,!!view3()]')==[k,2,mode=='desktop']
  def export():
   a.locator('#bag').click();a.get_by_role('button',name='Settings',exact=True).click();a.get_by_role('button',name='Save & heroes',exact=True).click()
   with a.expect_download() as dl:a.get_by_role('button',name='Export save',exact=True).click()
   return json.loads(dl.value.path().read_text())
  fresh=export();assert fresh['v']==2 and 'specializations' not in fresh
  # Import a disposable legacy-format mastery fixture; specializations must not exist until the player chooses.
  fixture=dict(fresh,v=2,l=12,skill=24,tree=48,x=0,y=0,hp=100,boss=1,kills=19,hunt=1,bell=dict(v=1,accepted=True,found=127,bound=True,tracking=False),abyss=dict(v=1,cleared=3,claimed=True),pack=[[0,5,24,k]],style=0)
  a.set_input_files('#file',dict(name='disposable-stage-b.json',mimeType='application/json',buffer=json.dumps(fixture).encode()))
  a.wait_for_function('p?.v===2&&p.bell?.bound&&live&&p.skill===24',timeout=30000)
  def choices():
   a.locator('#bag').click();a.get_by_role('button',name='Armory ·',exact=False).click()
   a.get_by_role('button',name='Specialize',exact=False).click()
  choices()
  focus=['Judgment thrust','Glacial focus'][k]
  area=['Reaping circle','Winter field'][k]
  a.get_by_role('button',name=focus,exact=False).click()
  a.wait_for_function('p.v===3&&specializationChoice(p.k,p.style)===1')
  a.screenshot(path=str(out/f'{mode}-{k}-focus.png'))
  a.get_by_role('button',name=area,exact=False).click()
  a.wait_for_function('specializationChoice(p.k,p.style)===2')
  a.screenshot(path=str(out/f'{mode}-{k}-area.png'))
  a.get_by_role('button',name='Resume',exact=True).click()
  assert a.evaluate('activeTechnique().name')==area
  saved=export()
  assert saved['v']==3 and saved['specializations']['choices'][ids[k][0]]==2 and saved['bell']['bound'] and saved['pack']==fixture['pack']
  a.reload();a.wait_for_function('p?.v===3&&p.bell?.bound&&live',timeout=30000)
  assert a.evaluate('activeTechnique().name')==area
  # Reposition via ordinary file import only. Real key/tap and strike release against a nearby actual foe.
  fight=dict(saved,x=-58,y=-97,hp=100,mp=100) # Wolf camps spawn only when their initial distance exceeds 117.
  a.set_input_files('#file',dict(name='disposable-combat.json',mimeType='application/json',buffer=json.dumps(fight).encode()))
  a.wait_for_function('p?.v===3&&live&&mobs.some(m=>m.id===0&&m.hp>0&&!(m.arrival>0))',timeout=30000)
  print('Spawn confirmed',mode,k,a.evaluate('({pos:[p.x,p.y],wolf:mobs.find(m=>m.id===0),reach:activeTechnique().reach})'),flush=True)
  if mode=='desktop':a.keyboard.down('a');a.wait_for_timeout(120);a.keyboard.up('a')
  else:
   xy=a.evaluate('place(p.x-20,p.y,0)');a.touchscreen.tap(*xy);a.wait_for_timeout(120)
  a.wait_for_function('p?.v===3&&live&&mobs.some(m=>m.hp>0&&!(m.arrival>0)&&dist(m)<activeTechnique().reach&&!obstruction(p,m))',timeout=30000)
  before=a.evaluate('p.mp')
  if mode=='desktop':a.keyboard.press('l')
  else:a.locator('#weaponTechnique').tap()
  a.wait_for_function('techniqueReady>time&&!queued',timeout=10000)
  assert a.evaluate('p.mp')<before
  a.screenshot(path=str(out/f'{mode}-{k}-cast.png'))
  a.set_input_files('#file',dict(name='disposable-sanctuary.json',mimeType='application/json',buffer=json.dumps(saved).encode()))
  a.wait_for_function('p?.v===3&&live&&here()',timeout=30000)
  choices();a.get_by_role('button',name='Neutral',exact=False).click();a.wait_for_function('p.v===3&&specializationChoice(p.k,p.style)===0')
  a.get_by_role('button',name='Resume',exact=True).click()
  saved2=export();assert saved2['v']==3 and all(v==0 for v in saved2['specializations']['choices'].values()) and saved2['pack']==fixture['pack'] and saved2['bell']==saved['bell'];assert not errors,errors
  print('LIVE STAGE B PASS',mode,k,'fresh and mastered v2, actual UI selection/respec, v3 export/reload, Bell/God-tier retained',flush=True)
  a.close()
 b.close()
