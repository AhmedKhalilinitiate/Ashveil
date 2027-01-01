"""P2 live-RAF endurance, bound save/loot and injected-fault recovery.
No gameplay logic or clock is replaced during the endurance window.
Fixture import is explicitly separate from actual-play inputs and fault injection."""
import hashlib,json,math,os,statistics,sys,time
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.getenv('EVIDENCE','/tmp/p2-endurance'));OUT.mkdir(parents=True,exist_ok=True)
K=int(os.getenv('HERO','0')); CLASSIC=os.getenv('CLASSIC')=='1'; MOBILE=os.getenv('MOBILE')=='1'
RATE=int(os.getenv('RATE','1')); DURATION=int(os.getenv('DURATION','600'))
NAME='knight.html' if CLASSIC and K==0 else 'index.html'
def report(d):
    (OUT/'result.json').write_text(json.dumps(d,indent=2))
def hashbytes(b):return hashlib.sha256(b).hexdigest()
def dump(p,btn):
    with p.expect_download() as dl:p.get_by_role('button',name=btn,exact=True).click()
    return dl.value.path().read_bytes()
def menu(p):
    p.locator('#bag').click()
def export(p):
    menu(p);p.get_by_role('button',name='Settings',exact=True).click();p.get_by_role('button',name='Save & heroes',exact=True).click()
    return dump(p,'Export save')
def recover_resume(p):
    if p.evaluate('runtimeFault'):raise AssertionError('Unexpected spontaneous recovery dialog')
    if not p.evaluate('live'):
        for label in ['Rise at the sanctuary','Retry chamber','Resume']:
            q=p.get_by_role('button',name=label,exact=True)
            if q.count() and q.is_visible():q.click();break
    return p.evaluate('live')
def state(p):
    return p.evaluate("""()=>({time,x:p.x,y:p.y,k:p.k,hp:p.hp,kills:p.kills,l:p.l,pack:p.pack.length,gold:p.gold,live,runtimeFault,bell:p.bell?.bound,renderer:view3()?'WebGL':'Classic',quality:view3()?engine.quality():'Classic',pixelRatio:view3()?engine.metrics().pixelRatio:c.width/W,dropped:frameDropped,loot:p.floorLoot.map(d=>({a:d.a,zone:d.zone,seconds:d.seconds??null})),w:W,h:H})""")
def action(p,i):
    if not p.evaluate('live'):return
    if MOBILE:
        # Flask/cooldown buttons can be disabled legitimately. Raw touchscreen tap at
        # actual visible control, but do not wait for changing animation stability.
        q=p.locator('#actions button').nth(i)
        if not q.is_visible() or not q.is_enabled():return
        r=q.bounding_box();p.touchscreen.tap(r['x']+r['width']/2,r['y']+r['height']/2)
    else:p.keyboard.press(['q','Space','k','j'][i])
def point(p, x,y):
    if MOBILE:p.touchscreen.tap(x,y)
    else:p.mouse.click(x,y)
def target(p):
    return p.evaluate("""()=>{let m=mobs.filter(m=>m.hp>0&&!m.arrival&&dist(m)<300).sort((a,b)=>dist(a)-dist(b))[0];if(!m)return null;let [x,y]=place(m.x,m.y,m.type===4?69:34);return x>45&&x<W-85&&y>125&&y<H-115?[x,y]:null}""")
def boot(p):
    p.goto('http://127.0.0.1:8791/'+NAME+('?classic=1' if CLASSIC else '')+('&hero=knight' if NAME=='knight.html' else ''))
    if NAME=='index.html':
        p.locator('#classes button').nth(K).click()
    p.wait_for_function(f'p&&live&&p.k==={K}')
    p.wait_for_function(f'!!view3()==={str(not CLASSIC).lower()}')
def bind(p):
    # Import valid controlled pre-bind fixture, remote protected and timed drops.
    raw=p.evaluate("""()=>encode({...p,x:0,y:0,kills:12,boss:1,hunt:0,gold:315,bell:{v:1,accepted:true,bound:false,found:127,tracking:true},pack:[[0,1,3,0],[0,5,24,p.k?1:0]],abyss:{v:1,cleared:3,claimed:true},moonwell:{v:1,step:3,claimed:true},floorLoot:[{x:80000,y:80000,zone:4,a:[1,1,131,0],seconds:30},{x:80001,y:80000,zone:4,a:[1,3,132,0]},{x:80002,y:80000,zone:4,a:[1,4,133,0]}]})""").encode()
    p.set_input_files('#file',dict(name='synthetic-bound-fixture.json',mimeType='application/json',buffer=raw))
    p.wait_for_function('p.bell?.found===127')
    menu(p);p.get_by_role('button',name='Journey',exact=True).click();p.get_by_role('button',name='Bell • The lost keeper',exact=True).click();p.get_by_role('button',name='Bind Aftertone',exact=True).click()
    p.wait_for_function('p.bell.bound')
    p.get_by_role('button',name='Resume',exact=True).click()
    assert p.evaluate('p.bell.bound')
def main():
    data={'config':dict(hero=K,classic=CLASSIC,mobile=MOBILE,cpu_throttle=RATE,wall_target_s=DURATION),'phase':'boot','errors':[],'series':[],'orientations':[],'inputs':0,'deaths':0}
    report(data)
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.environ.get('CHROME_PATH'),args=['--enable-unsafe-swiftshader','--no-sandbox'])
        dims={'width':390,'height':844} if MOBILE else {'width':1200,'height':760}
        c=b.new_context(viewport=dims,has_touch=MOBILE,device_scale_factor=1,accept_downloads=True,reduced_motion='reduce')
        p=c.new_page();p.set_default_timeout(20000)
        p.on('pageerror',lambda err:data['errors'].append(str(err)))
        p.on('dialog',lambda d:d.accept())
        session=c.new_cdp_session(p)
        if RATE>1:session.send('Emulation.setCPUThrottlingRate',{'rate':RATE})
        boot(p);bind(p)
        data['fixture']=state(p);assert data['fixture']['bell']
        # RAF callback only records timestamps; no hook into game's draw/step.
        p.evaluate("""()=>{window.qa={frames:[],prev:undefined,active:true};function run(t){if(qa.active&&live&&!runtimeFault&&qa.prev!==undefined)qa.frames.push(t-qa.prev);qa.prev=qa.active&&live&&!runtimeFault?t:undefined;requestAnimationFrame(run)}requestAnimationFrame(run)}""")
        data['phase']='endurance';report(data)
        active=0.;last= time.monotonic();mark=0;rotated=set();seq=0
        while active<DURATION:
            now=time.monotonic()
            if not p.evaluate('live'):
                data['deaths']+=int(p.get_by_role('button',name='Rise at the sanctuary',exact=True).count()>0)
                if not recover_resume(p):raise AssertionError('Unexpected paused modal')
                last=time.monotonic()
            if MOBILE and int(active//120)>0 and int(active//120) not in rotated:
                n=int(active//120);rotated.add(n)
                d={'width':844,'height':390} if n%2 else dims
                p.set_viewport_size(d);p.wait_for_function(f'W==={d["width"]}&&H==={d["height"]}')
                data['orientations'].append(state(p))
            t=target(p)
            if t:
                point(p,*t);action(p,3);action(p,2 if seq%3==0 else 1)
            else:
                if MOBILE:
                    # Actual touch taps on accessible world positions, not direct state writes.
                    v=p.viewport_size;point(p, v['width']*.5+(-1 if seq%2 else 1)*v['width']*.30,v['height']*.42)
                else:
                    key=['a','w','d','s'][seq%4];p.keyboard.down(key);p.wait_for_timeout(450);p.keyboard.up(key)
                action(p,3)
            if seq%4==0:action(p,0)
            data['inputs']+=1;seq+=1;p.wait_for_timeout(450)
            end=time.monotonic();active+=end-last;last=end
            if active-mark>=30:
                mark=active;s=state(p);s['wall_active_estimate']=active;data['series'].append(s);report(data);print('sample',s,flush=True)
                assert s['bell'] and not s['runtimeFault'],s
        data['end']=state(p);data['wall_active_estimate']=active
        fr=p.evaluate('qa.active=false;qa.frames')
        assert len(fr)>100, len(fr)
        data['frames']={'n':len(fr),'p50_ms':statistics.median(fr),'p95_ms':sorted(fr)[math.ceil(.95*len(fr))-1],'gt50':sum(x>50 for x in fr),'gt100':sum(x>100 for x in fr),'gt500':sum(x>500 for x in fr)}
        (OUT/'frames.json').write_text(json.dumps(fr))
        assert data['end']['time']-data['fixture']['time']>30, data['end']
        loot=data['end']['loot']
        assert not any(d['a'][2]==131 for d in loot),loot
        assert all(any(d['a'][2]==v and d['seconds'] is None for d in loot) for v in [132,133]),loot
        assert data['end']['bell'] and data['inputs']>min(100,DURATION//3)
        data['phase']='recovery';report(data)
        assert recover_resume(p)
        orig=export(p);initial=json.loads(orig);assert initial['bell']['bound']
        p.get_by_role('button',name='Resume',exact=True).click()
        # Freeze only the exact injected frame after an actual saved export.
        raw=p.evaluate("""()=>localStorage.getItem('ashveil.2.'+p.k)""").encode()
        p.evaluate("""()=>{draw=()=>{throw Error('P2 controlled synthetic frame fault')}}""")
        p.locator('#recovery').wait_for(state='visible')
        assert p.evaluate('runtimeFault&&!live&&!save()')
        saved=dump(p,'Download last saved hero');assert saved==raw
        p.get_by_role('button',name='Retry in Classic mode',exact=True).click()
        p.wait_for_function("typeof p!=='undefined' && typeof runtimeFault!=='undefined' && p&&live&&!runtimeFault&&p.bell.bound")
        assert p.evaluate('!view3()')
        after=export(p);restored=json.loads(after)
        # Start/reload may settle character coordinates and heal rest; compare entitlement and durable progress.
        for key in ['bell','pack','worn','gold','kills','l','xp','abyss','moonwell']:
            assert initial.get(key)==restored.get(key),(key,initial.get(key),restored.get(key))
        assert all(any(d['a'][2]==v for d in restored['floorLoot']) for v in [132,133])
        data['recovery']={'saved_backup_sha256':hashbytes(saved),'bound_before':initial['bell'],'bound_after':restored['bell'],'fallback_renderer':'Classic','progress_fields_preserved':True}
        data['phase']='complete';report(data);print('PASS',json.dumps({k:v for k,v in data.items() if k!='series'}),flush=True)
        assert not data['errors'],data['errors']
        c.close();b.close()
if __name__=='__main__':
    try:main()
    except BaseException:
        import traceback
        traceback.print_exc()
        raise
