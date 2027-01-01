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
 j("""([k,i])=>{start(k);sound=false;frame(0);p.x=cx=-110;p.y=cy=-97;p.l=1;p.xp=need()-1;p.mp=100;shield=0;heading=face=Math.PI;p.style=i;paintActions();mobs=[];shots=[];fx=[];queued=null;target=null;swing=dash=0;hudText();draw()}""",[k,i])
 a.locator('#starting').wait_for(state='hidden')
 a.keyboard.press('l')
 assert j('!queued&&p.mp===100')
 # Controlled real gain path, including talent increment and one-time banner.
 j('gain(1);hudText();draw()')
 assert j("p.l===2&&!$('levelCelebration').hidden&&points()===1&&$('levelCelebration').textContent.includes('Weapon technique unlocked')")
 assert j("getComputedStyle($('levelCelebration')).pointerEvents==='none'&&modal.hidden")
 assert j("!reduced||(!fx.some(f=>f.label?.startsWith('LEVEL '))&&!$('levelCelebration').classList.contains('flash'))")
 a.screenshot(path=str(OUT/f'lv-{k}-{i}-{a.viewport_size["width"]}.png'))
 j("""()=>{mobs=[];fx=[];p.mp=100;techniqueReady=0;target=null;queued=null;swing=dash=0;for(const [x,y,id] of [[-170,-97,1],[-210,-97,2],[-250,-97,3],[-110,-180,4]]){spawn(x,y,5,id);let m=mobs.at(-1);m.hp=m.max=10000;m.wait=99;m.home={x,y};m.arrival=0}spawn(-160,-97,5,9);mobs.at(-1).arrival=2;mobs.at(-1).hp=10000;target=mobs[0];hudText();draw()}""")
 t=j('activeTechnique()')
 b=a.locator('#weaponTechnique'); r=b.bounding_box(); ar=a.locator('#actions').bounding_box()
 assert r and r['height']>=44 and r['width']>=44 and 0<=r['x'] and r['x']+r['width']<=a.viewport_size['width']+1 and r['y']+r['height']<=ar['y']+1,(r,ar)
 j('p.mp=activeTechnique().cost-1')
 a.keyboard.press('l');assert j('!queued&&techniqueReady===0&&p.mp===activeTechnique().cost-1')
 j('p.mp=100')
 if a.viewport_size['width']<500:b.tap()
 else:a.keyboard.press('l')
 assert j('!!queued?.technique&&p.mp===100-activeTechnique().cost&&techniqueReady>time')
 before=dict(j('mobs.map(m=>[m.id,m.hp])'))
 # Actual normal game step releases on animation/contact, no direct strike.
 j('for(let n=0;n<30&&queued;n++)step(.02);hudText();draw()')
 after=dict(j('mobs.map(m=>[m.id,m.hp])'))
 ids=[n for n,hp in before.items() if after.get(n,hp)<hp]
 assert not j('queued') and 1 in ids and 9 not in ids and len(ids)<=t['limit'],(t,ids,before,after)
 if t['mode']=='line':assert 4 not in ids
 if t['mode']=='ward':assert j('techWardUntil>time+1.8')
 if t['mode']=='split':assert j('p.mp>=100-activeTechnique().cost+12')
 if t['mode']=='bloom':assert j('mobs.find(x=>x.id===1).slow>2.8')
 assert j("!reduced||!fx.some(f=>f.label===activeTechnique().name||f.label==='Aegis · 2s')")
 assert j('fx.some(f=>f.techArt&&f.mode===activeTechnique().mode&&f.targets.length>0)')
 # Same simulation state and freshly painted canvas; isolate cue by removing only its visual object.
 delta=j("""()=>{let prior=fx;draw();let a=c.toDataURL();fx=fx.filter(f=>!f.techArt);draw();let b=c.toDataURL();fx=prior;draw();return a!==b}""")
 assert delta,'cue produced no visible canvas change'
 a.screenshot(path=str(OUT/f'hit-{k}-{i}-{a.viewport_size["width"]}.png'))
 mana=j('p.mp');a.keyboard.press('l');assert j('p.mp')==mana
 j('let oldReady=techniqueReady;stylePick((p.style+1)%arsenals[p.k].length);if(techniqueReady!==oldReady)throw Error("swap reset");save();')
 saved=j('JSON.stringify([p.l,p.xp,p.mp,p.style,p.pack,p.gold,p.bell])')
 j('start(p.k);hudText();draw()')
 assert j('JSON.stringify([p.l,p.xp,p.mp,p.style,p.pack,p.gold,p.bell])')==saved and j("$('levelCelebration').hidden")
 print('PASS',k,i,t['name'],ids,'hold',t['cool'],'rect',r,flush=True)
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
   raw=a.evaluate("""()=>{let a={...p,l:5,hp:p.k?148:198,mp:100,x:0,y:0,kills:12,boss:1,hunt:0,gold:315,bell:{v:1,accepted:true,bound:false,found:127,tracking:true},pack:[[0,1,3,0],[0,5,24,p.k?1:0]],abyss:{v:1,cleared:3,claimed:true},moonwell:{v:1,step:3,claimed:true}};return encode(a)}""").encode()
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
