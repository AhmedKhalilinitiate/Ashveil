"""Paired actual keyboard/tap release in controlled combat, not human/physical proof."""
import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
OUT=Path('/tmp/ashveil-counter-technique');OUT.mkdir(exist_ok=True)
BASE=Path(os.environ['COUNTER_BASE'])
SETUP="""([k,i,tree,mark,night])=>{slots[k]=null;start(k);sound=false;frame(0);time=10;p.x=cx=-110;p.y=cy=-97;p.l=12;p.skill=mark;p.tree=tree;p.hp=life();p.mp=60;shield=0;heading=face=Math.PI;p.style=i;p.night=night;paintActions();mobs=[];shots=[];fx=[];queued=null;swing=dash=0;target=null;respawn=[];for(let ix=0;ix<camps.length;ix++)respawn[ix]=1000;for(const [x,y,id] of [[-170,-97,1],[-210,-97,2],[-250,-97,3]]){spawn(x,y,5,id);let m=mobs.at(-1);m.hp=m.max=1000;m.wait=99;m.home={x,y};m.arrival=0}target=mobs[0];hudText();draw()}"""
EVADE="""()=>{if(!evade)throw Error('evade input missing');dodgeTest(mobs[0],[{x:evade.x,y:evade.y,r:1}]);if(riposte<=0)throw Error('perfect evade failed');dash=0;swing=0;hudText()}"""
def key(page,mode,action):
    if mode=='classic':
        if action=='l':page.locator('#weaponTechnique').tap()
        else:page.locator('#actions button').nth({' ':1,'j':3}[action]).tap()
    else:page.keyboard.press('Space' if action==' ' else action)
def run(b, mode,k,i,tree,mark,night,scenario):
    page=b.new_page(viewport={'width':390,'height':844} if mode=='classic' else {'width':960,'height':600},has_touch=True,is_mobile=mode=='classic',reduced_motion='reduce' if night else 'no-preference')
    errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.7')
    version=['base'];name='knight.html' if mode=='classic' else 'index.html';url='http://counter.invalid/'+name+('?classic=1' if mode=='classic' else '')
    page.route('http://counter.invalid/**',lambda r:r.fulfill(status=200,content_type='text/html',body=((BASE if version[0]=='base' else Path.cwd())/name).read_bytes()) if r.request.resource_type=='document' else r.abort())
    result=[]
    for ver in ['base','candidate']:
        version[0]=ver;page.goto(url);j=page.evaluate;j(SETUP,[k,i,tree,mark,night]);assert j('!!view3()')==(mode=='webgl')
        key(page,mode,' ');j(EVADE)
        before=j('({mana:p.mp,riposte})')
        if scenario=='expiry':j('riposte=.01')
        if scenario=='no-contact':j('mobs=[];target=null;hudText()')
        if scenario=='mana':j('p.mp=0;hudText()')
        if scenario=='duel':j('duel={};hudText()')
        if scenario=='boss-ward':j('mobs=[mobs[0]];target=mobs[0];target.vael=true;target.phase=0;target.hp=750')
        if scenario=='basic':
            key(page,mode,'j')
            j('for(let i=0;i<70&&riposte>0;i++)step(.02)')
            result.append(j('({riposte,hp:mobs.map(m=>m.hp),mana:p.mp})'));continue
        if scenario=='duel':
            assert j("$('weaponTechnique').hidden")
            j('castTechnique()')
        else:key(page,mode,'l')
        start=j('({queued:!!queued?.technique,ready:techniqueReady})')
        if scenario=='cancel':j('stylePick((p.style+1)%arsenals[p.k].length)')
        if scenario=='late-miss':j('mobs=[];target=null')
        if scenario in ['normal','expiry','no-contact','late-miss','boss-ward','cancel']:
            j('for(let i=0;i<40&&queued;i++)step(.02);hudText();draw()')
        data=j('({ready:techniqueReady,hp:mobs.map(m=>m.hp),mana:p.mp,riposte,ward:techWardUntil,queued:!!queued})');data['start']=start
        result.append(data)
        if scenario=='normal' and tree==48 and ver=='candidate' and mark==24 and not night:
            page.screenshot(path=str(OUT/f'{mode}-{k}-{i}.png'))
    a,c=result;eligible=tree==48 and scenario=='normal'
    if eligible:
        assert a['start']==c['start'] and a['start']['queued'],(a,c)
        assert abs(a['ready']-c['ready']-2)<.001 and c['riposte']==0 and a['riposte']>0,(a,c)
        for field in ['hp','mana','ward']:assert a[field]==c[field],(field,a,c)
        savedReady=j('techniqueReady');j('stylePick((p.style+1)%arsenals[p.k].length)');assert j('techniqueReady')==savedReady
    else: assert a==c,(mode,k,i,tree,scenario,a,c)
    if eligible:
        j("p.boss=1;p.kills=4;p.bell={v:1,accepted:true,found:127,bound:true,tracking:false};if(!save())throw Error('save failed')")
        saved=j('encode(snapshot())')
        for version[0] in ['base','candidate']:
            page.goto(url);j(f"start({k});if(!save())throw Error('rollback save failed')");assert j('encode(snapshot())')==saved
    assert not errs,errs
    page.close();return dict(mode=mode,k=k,style=i,tree=tree,mark=mark,night=night,scenario=scenario,base=a,candidate=c)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
    out=[]
    for mode in ['webgl','classic']:
        for k in [0,1]:
            for i in range(4-k):
                for tree in [16,48]:
                    for mark in [12,24]:
                        for night in [False,True]:
                            out.append(run(b,mode,k,i,tree,mark,night,'normal'))
                for scenario in ['expiry','no-contact','late-miss','mana','cancel','basic','duel','boss-ward']:
                    out.append(run(b,mode,k,i,48,24,False,scenario))
    b.close()
    print('PASS',len(out),'paired cases',flush=True);(OUT/'results.json').write_text(json.dumps(out,indent=2))
