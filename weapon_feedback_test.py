"""Controlled real input and paired combat/status checks; not a physical device benchmark."""
import os, json, hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
OUT=Path('/tmp/ashveil-weapon-feedback');OUT.mkdir(exist_ok=True)
BASE=Path(os.environ['FEEDBACK_BASE'])
def run(browser, mode, k, style, size, reduction):
    page=browser.new_page(viewport=dict(zip(('width','height'),size)),has_touch=True,is_mobile=mode=='classic',reduced_motion=reduction)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('dialog',lambda d:d.accept())
    page.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.7')
    name='index.html' if mode=='webgl' else 'knight.html'
    version=['base']
    page.route('http://ashveil-feedback.test/**',lambda r:r.fulfill(status=200,content_type='text/html',body=((BASE if version[0]=='base' else Path.cwd())/name).read_bytes()) if r.request.resource_type=='document' else r.abort())
    url='http://ashveil-feedback.test/'+name+('?classic=1' if mode=='classic' else '')
    results=[]
    for ver in ['base','candidate']:
        version[0]=ver;page.goto(url)
        j=page.evaluate
        j("""([k,i])=>{slots[k]=null;start(k);sound=false;frame(0);time=10;p.x=cx=-110;p.y=cy=-97;p.l=8;p.skill=24;p.hp=life();p.mp=100;shield=0;heading=face=Math.PI;p.style=i;paintActions();mobs=[];shots=[];fx=[];queued=null;swing=dash=0;target=null;p.night=false;for(const [x,y,id] of [[-170,-97,1],[-210,-97,2],[-250,-97,3]]){spawn(x,y,5,id);let m=mobs.at(-1);m.hp=m.max=1000;m.wait=99;m.home={x,y};m.arrival=0}target=mobs[0];hudText();draw();document.querySelector('#starting')?.setAttribute('hidden','')}""",[k,style])
        assert j('!!view3()')==(mode=='webgl')
        btn=page.locator('#weaponTechnique'); status=btn.locator('small')
        j('p.mp=0;hudText()')
        if ver=='candidate':
            assert status.text_content().startswith('Need ') and j("document.querySelector('#weaponTechnique').classList.contains('mana-short')"), (status.text_content(),btn.get_attribute('class'))
        if mode=='classic':btn.tap()
        else:page.keyboard.press('l')
        assert j('queued===null&&p.mp===0')
        j('p.mp=100;hudText()')
        if mode=='classic':btn.tap()
        else:page.keyboard.press('l')
        assert j('!!queued?.technique')
        j('strike();hudText();draw()')
        data=j('({hp:mobs.map(m=>m.hp),mana:p.mp,cool:techniqueReady-time,ward:techWardUntil-time,slow:mobs.map(m=>m.slow)})')
        if k==0 and style==2:
            assert data['ward']==2.75
            # The original .4s technique FX has expired; inspect the persistent marker in isolation.
            j('time+=.8;fx=[];hudText();draw()')
            if ver=='candidate':
                assert 'Ward 2.0s' in status.text_content(),status.text_content()
                assert '25%' in btn.get_attribute('aria-label')
            art=j("""()=>{g.clearRect(0,0,W,H);techniqueArt();return g.getImageData(0,0,W,H).data.some(a=>a)}""")
            assert art==(ver=='candidate'),(mode,ver,art)
            j('draw()')
            page.screenshot(path=str(OUT/f'{mode}-{size[0]}-{reduction}-{ver}-ward.png'))
            # Active protection remains through a weapon swap; no cooldown reset.
            j('stylePick(0);hudText()')
            if ver=='candidate':assert status.text_content().startswith('Ward ')
            j('p.hp=life();injury(100,null)')
            data['wardInjury']=j('life()-p.hp')
            assert data['wardInjury']==75
            j('time=techWardUntil;hudText();g.clearRect(0,0,W,H);techniqueArt()')
            assert j('!g.getImageData(0,0,W,H).data.some(a=>a)')
            if ver=='candidate':assert 'Ward' not in status.text_content()
            j('p.hp=life();injury(100,null)')
            data['expiredInjury']=j('life()-p.hp')
            assert data['expiredInjury']==100
        if ver=='candidate':
            box=btn.bounding_box(); actions=page.locator('#actions').bounding_box()
            assert box['height']>=44 and box['width']>=44 and box['x']>=0 and box['y']>=0 and box['x']+box['width']<=size[0]+1 and box['y']+box['height']<=actions['y']+1
        results.append(data)
    assert results[0]==results[1],(mode,k,style,results)
    # Same origin save across exact prior version, preserving complete bound Bell record.
    j("p.boss=1;p.kills=4;p.bell={v:1,accepted:true,found:127,bound:true,tracking:false};p.skill=24;if(!save())throw Error('fixture save failed')")
    saved=j('encode(snapshot())')
    for version[0] in ['base','candidate']:
        page.goto(url);j(f"start({k});if(!save())throw Error('rollback save failed')");assert j('encode(snapshot())')==saved,(mode,version[0])
    assert not errors,errors
    print('PASS',mode,k,style,size,reduction,json.dumps(results[1]),flush=True)
    page.close()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
    for mode in ['webgl','classic']:
        for k in [0,1]:
            for s in range(4-k):
                size=(960,600) if mode=='webgl' else [(360,800),(390,844),(844,390)][s%3]
                run(b,mode,k,s,size,'reduce' if s%2 else 'no-preference')
    for mode in ['webgl','classic']:
        for size in [(360,800),(390,844),(844,390),(960,600)]:
            run(b,mode,0,2,size,'reduce')
    b.close()
