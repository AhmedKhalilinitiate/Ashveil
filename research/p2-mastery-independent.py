import os,json,math,threading,hashlib
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
OUT=Path('/tmp/ashveil-tech-independent');OUT.mkdir(exist_ok=True)
srv=ThreadingHTTPServer(('127.0.0.1',0),SimpleHTTPRequestHandler)
threading.Thread(target=srv.serve_forever,daemon=True).start()
HOST='http://127.0.0.1:'+str(srv.server_port)
def stage(a,k,i):
 j=a.evaluate
 j("""([k,i])=>{start(k);sound=false;frame(0);p.x=cx=-110;p.y=cy=-97;p.l=8;p.xp=0;p.skill=23;p.mp=100;shield=0;heading=face=Math.PI;p.style=i;paintActions();mobs=[];shots=[];fx=[];queued=null;target=null;swing=dash=0;for(let q=0;q<camps.length;q++)respawn[q]=1000;hudText();draw()}""",[k,i])
 a.locator('#starting').wait_for(state='hidden')
 assert j('rank()===1&&!activeTechnique().mastered')
 lo=j('activeTechnique()')
 # Real game input releases the lethal weapon hit and awards the 24th mark.
 j("""()=>{spawn(-160,-97,5,77);let m=mobs[0];m.hp=1;m.arrival=0;m.wait=99;target=m}""")
 a.keyboard.press('j')
 j('for(let n=0;n<70&&p.skill<24;n++)step(.02);hudText();draw()')
 assert j("p.skill===24&&rank()===2&&activeTechnique().mastered&&!$('levelCelebration').hidden&&$('levelCelebration').textContent.includes('Weapon mastery II')"),j('JSON.stringify([p.skill,rank(),$("levelCelebration").textContent])')
 assert j("getComputedStyle($('levelCelebration')).pointerEvents==='none'&&(!reduced||!$('levelCelebration').classList.contains('flash'))")
 hi=j('activeTechnique()')
 assert all(lo[x]==hi[x] for x in ['cost','cool','scale'])
 b=a.locator('#weaponTechnique'); rect=b.bounding_box(); ar=a.locator('#actions').bounding_box()
 assert rect['height']>=44 and rect['width']>=44 and rect['x']>=0 and rect['x']+rect['width']<=a.viewport_size['width']+1 and rect['y']+rect['height']<=ar['y']+1,(rect,ar)
 assert j("$('weaponTechnique').getAttribute('aria-label').includes('II')&&$('weaponTechnique').title.includes('Mastery')")
 a.screenshot(path=str(OUT/f'mastery-{k}-{i}-{a.viewport_size["width"]}.png'))
 # Controlled paired input with same hero and enemy geometry, before and after mastery.
 def cast(marks):
  j("""([marks,k,i])=>{p.skill=marks;p.mp=100;techniqueReady=0;techWardUntil=0;target=null;queued=null;swing=dash=0;mobs=[];fx=[];p.x=cx=-110;p.y=cy=-97;heading=face=Math.PI;
  const points= !k&&i===1?[[-170,-97,1],[-210,-97,2],[-250,-97,3],[-110,-242,4]]: k&&i===0?[[-170,-97,1],[-250,-97,2],[-280,-97,3],[-110,-230,4]]: k&&i===2?[[-170,-97,1],[-230,-137,2],[-260,-97,3],[-110,-230,4]]:[[-170,-97,1],[-210,-97,2],[-250,-97,3],[-110,-230,4]];
  for(const [x,y,id] of points){spawn(x,y,id===1?2:5,id);let m=mobs.at(-1);m.hp=m.max=10000;m.wait=99;m.home={x,y};m.arrival=0;if(id===1)m.guard=time+99}
  spawn(-160,-97,5,9);mobs.at(-1).arrival=2;mobs.at(-1).hp=10000;target=mobs[0];hudText();draw()}""",[marks,k,i])
  j('p.mp=activeTechnique().cost-1');a.keyboard.press('l');assert j('!queued&&techniqueReady===0&&p.mp===activeTechnique().cost-1')
  j('p.mp=100')
  if a.viewport_size['width']<500:b.tap()
  else:a.keyboard.press('l')
  assert j('!!queued?.technique&&p.mp===100-activeTechnique().cost&&techniqueReady>time')
  j('for(let n=0;n<30&&queued;n++)step(.02);hudText();draw()')
  r=j("""()=>({hits:mobs.filter(m=>m.hp<10000).map(m=>m.id),guard:mobs[0].guard||0,mana:p.mp,ward:techWardUntil-time,t:activeTechnique(),art:fx.some(f=>f.techArt&&!!f.mastered===(rank()>=2))})""")
  assert 1 in r['hits'] and 9 not in r['hits'] and len(r['hits'])<=r['t']['limit'] and r['art']
  return r
 low,high=cast(23),cast(24)
 if k==0 and i==0:assert low['guard']>0 and high['guard']==0
 elif k==0 and i==1:assert 3 not in low['hits'] and 3 in high['hits']
 elif k==0 and i==2:assert high['ward']>low['ward']+.6
 elif k==0 and i==3:assert len(low['hits'])==2 and len(high['hits'])==3
 elif k==1 and i==0:assert 3 not in low['hits'] and 3 in high['hits']
 elif k==1 and i==1:assert high['mana']>low['mana']+5
 elif k==1 and i==2:assert 2 not in low['hits'] and 2 in high['hits']
 mana=j('p.mp');a.keyboard.press('l');assert j('p.mp')==mana
 assert j("""()=>{let old=techniqueReady;stylePick((p.style+1)%arsenals[p.k].length);return techniqueReady===old&&activeTechnique().mastered}""")
 assert j("""()=>{duel={};let m=p.mp;let old=techniqueReady;castTechnique();duel=null;return p.mp===m&&techniqueReady===old}""")
 j('save()');saved=j('JSON.stringify([p.skill,p.l,p.xp,p.mp,p.style,p.pack,p.gold,p.bell])')
 j('start(p.k);hudText();draw()')
 assert j('JSON.stringify([p.skill,p.l,p.xp,p.mp,p.style,p.pack,p.gold,p.bell])')==saved and j("$('levelCelebration').hidden&&activeTechnique().mastered")
 print('PASS MASTERY',k,i,low,high,'rect',rect,flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for mode in ('webgl','classic'):
  for k in range(2):
   for i in range(4-k):
    w,h=((960,600) if mode=='webgl' else ((844,390) if i==2 else ((360,800) if i%2 else (390,844))))
    a=b.new_page(viewport={'width':w,'height':h},has_touch=True,is_mobile=mode=='classic',reduced_motion='reduce' if i%2 else 'no-preference')
    errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
    a.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.7')
    a.goto(HOST+('/index.html' if mode=='webgl' else '/knight.html'))
    stage(a,k,i)
    assert a.evaluate('!!view3()')==(mode=='webgl')
    assert not errors,errors
    a.close()
  for k in range(2):
   a=b.new_page(viewport={'width':960,'height':600},accept_downloads=True)
   a.on('dialog',lambda d:d.accept())
   a.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.7')
   a.goto(HOST+('/index.html' if mode=='webgl' else '/knight.html'))
   a.evaluate(f'start({k});sound=false;frame(0)')
   a.locator('#starting').wait_for(state='hidden')
   raw=a.evaluate("""()=>{let a={...p,l:5,skill:24,hp:p.k?148:198,mp:100,x:0,y:0,kills:12,boss:1,hunt:0,gold:315,bell:{v:1,accepted:true,bound:false,found:127,tracking:true},pack:[[0,1,3,0],[0,5,24,p.k?1:0]],abyss:{v:1,cleared:3,claimed:true},moonwell:{v:1,step:3,claimed:true}};return encode(a)}""").encode()
   a.set_input_files('#file',dict(name='pre-bind.json',mimeType='application/json',buffer=raw))
   a.wait_for_function('p?.bell?.found===127')
   a.evaluate('menu("journey")')
   a.get_by_role('button',name='Bell • The lost keeper',exact=True).click()
   a.get_by_role('button',name='Bind Aftertone',exact=True).click()
   assert a.evaluate('p.bell.bound&&!BellJournal.change("bind")')
   def exported():
    with a.expect_download() as di:a.evaluate('downloadSave()')
    return di.value.path().read_bytes()
   original=exported()
   for prefix in ('/base',''):
    a.goto(HOST+prefix+('/index.html' if mode=='webgl' else '/knight.html'))
    a.evaluate(f'start({k});sound=false;frame(0)')
    a.locator('#starting').wait_for(state='hidden')
    assert a.evaluate('p.bell.bound&&!BellJournal.change("bind")')
    actual=exported()
    assert json.loads(actual)==json.loads(original),(mode,k,prefix,json.loads(actual),json.loads(original))
   print('PASS SAME-ORIGIN Bell bound rollback',mode,k,hashlib.sha256(original).hexdigest(),flush=True)
   a.close()
 b.close()
