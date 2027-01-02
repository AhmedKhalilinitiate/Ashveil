"""Exact paired renderer/input checks for the Vesper single-hit opening."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
BASE=Path(os.environ['VESPER_BASE'])
OUT=Path('/tmp/ashveil-vesper-evidence');OUT.mkdir(exist_ok=True)
SETUP="""([k,i,night,marks])=>{slots[k]=null;start(k);sound=false;frame(0);time=10;p.vale=true;p.kills=4;p.boss=2;p.l=12;p.skill=marks;p.style=i;p.night=night;p.tree=48;p.hp=life();p.mp=100;p.x=cx=0;p.y=cy=1440;world();window.v=mobs.find(m=>m.tidekeeper);if(!v)throw Error('Vesper missing');mobs=[v];v.x=0;v.y=1380;v.home={x:0,y:1380};v.hp=2000;v.max=5000;v.wait=0;v.arrival=0;shield=0;shots=[];fx=[];target=v;heading=face=-Math.PI/2;for(let ix=0;ix<camps.length+12;ix++)respawn[ix]=1000;
 tideFight(v,.02);if(!v.cast?.breaker)throw Error('missing first wave');p.x=65;p.y=1505;tideFight(v,1.17);if(!v.cast?.second)throw Error('missing second wave');tideFight(v,.85);if(!(v.openUntil>time))throw Error('missing true opening');p.x=cx=0;p.y=cy=1440;v.wait=99;target=v;paintActions();hudText();draw();}"""
def key(page,mode,action):
    if mode=='classic':
        if action=='l':page.locator('#weaponTechnique').tap()
        else:page.locator('#actions button').nth({'j':3,'k':2}[action]).tap()
    else:page.keyboard.press(action)
def run(b,mode,k,i,night,marks,scenario):
    page=b.new_page(viewport={'width':390,'height':844} if mode=='classic' else {'width':960,'height':600},has_touch=True,is_mobile=mode=='classic',reduced_motion='reduce' if night else 'no-preference')
    errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
    page.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.7')
    version=['base'];name='knight.html' if mode=='classic' else 'index.html';url='http://vesper.invalid/'+name+('?classic=1' if mode=='classic' else '')
    page.route('http://vesper.invalid/**',lambda r:r.fulfill(status=200,content_type='text/html',body=((BASE if version[0]=='base' else Path.cwd())/name).read_bytes()) if r.request.resource_type=='document' else r.abort())
    data=[]
    for ver in ['base','candidate']:
        version[0]=ver;page.goto(url);j=page.evaluate;j(SETUP,[k,i,night,marks]);assert j('!!view3()')==(mode=='webgl')
        if scenario=='expired':j('v.openUntil=time')
        if scenario=='ordinary':j('v.tidekeeper=false;v.type=5')
        if scenario=='sealed':j('v.vael=true;v.phase=0;v.hp=3750')
        if scenario=='duel':j('duel={};hudText()')
        if scenario=='mana':j('p.mp=0;hudText()')
        if scenario=='open' and ver=='candidate' and marks==24 and not night:
            page.screenshot(path=str(OUT/f'{mode}-{k}-{i}.png'))
        hp=j('v.hp');action={'basic':'j','spell':'k'}.get(scenario,'l')
        if scenario=='duel':j('castTechnique()')
        else:key(page,mode,action)
        accepted=j('!!queued')
        if scenario=='late-miss':j('v.x=1200;v.home.x=1200;target=null')
        if scenario not in ('duel','mana'):
            j('for(let i=0;i<45&&(queued||shots.length);i++)step(.02);hudText();draw()')
        first=j('({hp:v.hp,open:v.openUntil,anchor:!!Resonance.anchor(),ward:techWardUntil,ready:techniqueReady,riposte,mp:p.mp})')
        first['damage']=hp-first['hp'];first['accepted']=accepted
        if scenario=='open':
            # One additional non-technique hit after a genuine L release, with no new opening.
            j('window.beforeSecond=v.hp;hit(v,20,false,undefined,true)')
            first['second']=j('beforeSecond-v.hp')
            first['afterSecond']=j('v.openUntil')
            j("p.bell={v:1,accepted:true,found:127,bound:true,tracking:false};if(!save())throw Error('save failure')")
            saved=j('encode(snapshot())')
            for version[0] in ['base','candidate']:
                page.goto(url);j(f"start({k});if(!save())throw Error('rollback failed')");assert j('encode(snapshot())')==saved
        data.append(first)
    a,c=data
    if scenario=='open':
        assert a['accepted'] and c['accepted'] and a['damage']>0,(mode,k,i,a,c)
        assert c['damage']==int(a['damage']*1.5+.5),(mode,k,i,a,c)
        assert a['open']>0 and c['open']==0 and a['second']==30 and c['second']==20 and a['afterSecond']==c['afterSecond']==0,(mode,k,i,a,c)
        for field in ['anchor','ward','ready','riposte','mp']:assert a[field]==c[field],(field,a,c)
    else:assert a==c,(scenario,mode,k,i,a,c)
    assert not errs,errs
    page.close();return {'mode':mode,'k':k,'style':i,'night':night,'marks':marks,'scenario':scenario,'base':a,'candidate':c}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
    rows=[]
    for mode in ['webgl','classic']:
        for k in [0,1]:
            for i in range(4-k):
                for night in [False,True]:
                    for marks in [12,24]:rows.append(run(b,mode,k,i,night,marks,'open'))
                for s in ['expired','ordinary','sealed','duel','mana','late-miss','basic','spell']:
                    rows.append(run(b,mode,k,i,False,24,s))
                print('PASS style',mode,k,i,flush=True)
    b.close();print('PASS',len(rows),'paired cases',flush=True);(OUT/'results.json').write_text(json.dumps(rows,indent=2))
