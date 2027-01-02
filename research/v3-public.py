"""Verify actual live UI import/export/reload in disposable profiles only."""
import os,json,hashlib,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('live-playtest');out.mkdir(exist_ok=True)
root='https://ahmedkhalilinitiate.github.io/Ashveil/'
blobs={'index.html':'8aa184b962454d0e67114b146d228ec351296aa5','knight.html':'0e89875df18526f01b422498a1155c27eee0a81f'}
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
  spec={'schema':1,'choices':{id:i%2+1 for i,id in enumerate(ids[k])}}
  fixture=dict(fresh,v=3,l=12,skill=24,tree=48,x=0,y=0,hp=100,boss=1,kills=4,bell=dict(v=1,accepted=True,found=127,bound=True,tracking=False),specializations=spec,abyss=dict(v=1,cleared=3,claimed=True),pack=[[0,5,24,k]])
  a.set_input_files('#file',dict(name='disposable-stage-a.json',mimeType='application/json',buffer=json.dumps(fixture).encode()))
  a.wait_for_function('p?.v===3&&p.bell?.bound&&live',timeout=30000)
  assert a.evaluate('p.specializations')==spec
  saved=export();assert saved['v']==3 and saved['specializations']==spec and saved['bell']['bound'] and saved['pack']==fixture['pack']
  a.get_by_role('button',name='Save vault',exact=True).click();a.screenshot(path=str(out/f'{mode}-{k}-vault.png'))
  assert a.get_by_text('Save v3',exact=False).count()>=1
  a.reload();a.wait_for_function('p?.v===3&&p.bell?.bound&&live',timeout=30000)
  saved2=export();assert saved2['specializations']==spec and saved2['pack']==fixture['pack'] and saved2['v']==3 and saved2['bell']==saved['bell'];assert not errors,errors
  print('LIVE STAGE A PASS',mode,k,'fresh v2, v3 actual import/export and reload, Bell/God-tier retained',flush=True)
  a.close()
 b.close()
