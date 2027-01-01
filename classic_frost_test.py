"""Matched renderer-only regression and Bell-capable rollback. Disposable browser contexts."""
import hashlib,json,math,os,statistics
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=Path(os.environ['ASHVEIL_BASELINE'])
HIST=Path(os.environ['ASHVEIL_HISTORICAL_FROST_BASELINE'])
ROOT=Path(__file__).resolve().parent
OUT=Path(os.environ.get('ASHVEIL_FROST_EVIDENCE','/tmp/ashveil-frost-evidence'))
OUT.mkdir(parents=True,exist_ok=True)
def boot(b,dir,name,k,classic,landscape=False):
    size=dict(width=844,height=390) if landscape else (dict(width=390,height=844) if classic else dict(width=1200,height=760))
    a=b.new_page(viewport=size,has_touch=classic,device_scale_factor=1,accept_downloads=True,reduced_motion='reduce')
    a.set_default_timeout(7000);errors=[]
    a.on('pageerror',lambda e:errors.append(str(e)))
    a.on('dialog',lambda d:d.accept())
    raw=(dir/name).read_bytes()
    a.route('**/*',lambda r:r.fulfill(body=raw,content_type='text/html; charset=utf-8') if r.request.resource_type=='document' else r.abort())
    a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>0;Math.random=()=>.6")
    a.goto('https://frost.invalid/'+name+('?classic=1' if classic else ''))
    j=a.evaluate
    j(f'start({k});sound=false;frame(0);reduced=true;draw();hudText()')
    assert bool(j('view3()')) != classic
    return a,errors

def setup(j,t,red):
    j(f"""()=>{{reduced={str(red).lower()};time=4;p.x=cx=-110;p.y=cy=-97;heading=face=Math.PI;shield=5;world=()=>{{}};mobs=[];for(const [x,y,t,elite] of [[-185,-97,{t},false],[-224,-20,2,true],[-225,-170,3,false]]){{spawn(x,y,t,mobs.length);let m=mobs.at(-1);m.arrival=0;m.wait=9;m.hp=m.max=500;m.home={{x,y}};m.elite=elite}}draw();hudText()}}""")
    # Observe the actual drawing context, without replacing render operations.
    j("""()=>{window.visual=[];let orig=g.stroke,fill=g.fill;window.visualStop=()=>{g.stroke=orig;g.fill=fill};g.stroke=function(...a){if(this.strokeStyle==='#a4efff'||this.filter.includes('hue-rotate'))visual.push([this.strokeStyle,this.filter]);return orig.apply(this,a)};g.fill=function(...a){if(this.filter.includes('hue-rotate'))visual.push(['fill',this.filter]);return fill.apply(this,a)}}""")
def p95(vals):return sorted(vals)[math.ceil(.95*len(vals))-1]
def combat(b,dir,name,t,classic,red,landscape,rep,k=1,perf=True):
    a,err=boot(b,dir,name,k,classic,landscape);j=a.evaluate
    setup(j,t,red)
    if classic:a.locator('#actions button').nth(3).tap()
    else:a.keyboard.down('j')
    j('step(.02);keys={};held={}')
    if not classic:a.keyboard.up('j')
    hit=j("""()=>{let t=0;while(mobs[0].hp===500&&t<1){step(.02);t+=.02}return {t,hp:mobs[0].hp,slow:mobs[0].slow,hit:mobs[0].hit,mp:p.mp,cd:[...cd]}}""")
    assert hit['hp']<500,hit
    if k:assert hit['slow']>0,hit
    j('visual=[];draw()')
    state=j("""()=>({cue:visual.filter(v=>v[0]==='#a4efff').length,hue:visual.filter(v=>v[1].includes('hue-rotate')).length,filter:g.filter,alpha:g.globalAlpha,cast:mobs.map(m=>m.cast||null),hp:mobs.map(m=>m.hp)})""")
    assert state['filter']=='none' and state['alpha']==1,state
    a.screenshot(path=str(OUT/f'{dir.name}-{name}-{t}-{red}-{landscape}-{rep}-{k}.jpg'),quality=86)
    if perf:
        j('visualStop()') # Remove observation overhead from the measured path.
        trace=j("""async()=>{let intervals=[],slow=[],prev,initial=time,start=performance.now();last=null;do{let t=await new Promise(r=>realRAF(r));let isSlow=mobs[0].slow>0;frame(t);if(prev!==undefined){intervals.push(t-prev);slow.push(isSlow)}prev=t}while(performance.now()-start<2600);return {intervals,slow,wall:performance.now()-start,sim:time-initial,hp:mobs[0].hp,finalSlow:mobs[0].slow,fault:runtimeFault}}""")
        cold=[v for v,s in zip(trace['intervals'],trace['slow']) if s]
        assert not trace['fault'] and trace['finalSlow']<=0,trace
        assert j("""()=>{let seen=0,stroke=g.stroke;g.stroke=function(...a){if(this.strokeStyle==='#a4efff')seen++;return stroke.apply(this,a)};try{draw();return seen===0}finally{g.stroke=stroke}}""")
        result=dict(n=len(cold),p95=p95(cold) if cold else None,p50=statistics.median(cold) if cold else None,hp=trace['hp'],wall=trace['wall'],sim=trace['sim'],intervals=trace['intervals'],slow=trace['slow'])
    else:result={}
    assert not err,err;a.close()
    return dict(hit=hit,state=state,perf=result)

def cue_matrix(b,dir,name,landscape,red):
    a,err=boot(b,dir,name,0,True,landscape);j=a.evaluate
    setup(j,5,red)
    # Same enemy sprites, real render pipeline; status permutations are isolated fixtures.
    observations=j("""()=>{let out=[];for(let t of [2,3,5,4,6,7,8,1]){for(let elite of [false,true])for(let [slow,hit,arrival] of [[0,0,0],[1,0,0],[1,.1,0],[0,.1,0],[1,0,1]]){let m=mobs[0];m.type=t;m.elite=elite;m.slow=slow;m.hit=hit;m.arrival=arrival;visual=[];sprite(m);out.push({t,elite,slow,hit,arrival,filter:g.filter,alpha:g.globalAlpha,cue:visual.filter(v=>v[0]==='#a4efff').length,hue:visual.filter(v=>v[1].includes('hue-rotate')).length})}}return out}""")
    assert not err,err;a.close()
    return observations

def export(a):
    a.evaluate('menu("settings")')
    a.get_by_role('button',name='Save & heroes',exact=True).click()
    with a.expect_download() as dl:
        a.get_by_role('button',name='Export save',exact=True).click()
    return dl.value.path().read_bytes()

def rollback(b,name,k):
    candidate,err=boot(b,ROOT,name,k,True);j=candidate.evaluate
    raw=j("""()=>{let a={...p,x:0,y:0,kills:12,boss:1,hunt:0,gold:315,bell:{v:1,accepted:true,bound:false,found:127,tracking:true},pack:[[0,1,3,0],[0,5,24,p.k?1:0]],abyss:{v:1,cleared:3,claimed:true},moonwell:{v:1,step:3,claimed:true}};return encode(a)}""").encode()
    candidate.set_input_files('#file',dict(name='pre-bind-test.json',mimeType='application/json',buffer=raw))
    candidate.wait_for_function('p?.bell?.found===127')
    j('menu("journey")')
    candidate.get_by_role('button',name='Bell • The lost keeper',exact=True).click()
    candidate.get_by_role('button',name='Bind Aftertone',exact=True).click()
    assert j('p.bell.bound&&!BellJournal.change("bind")')
    original=export(candidate);assert json.loads(original)['bell']['bound'];assert not err,err
    candidate.close()
    # Candidate -> exact Bell-capable base (renderer-only rollback) -> current candidate.
    for directory in [BASE,ROOT]:
        a,errs=boot(b,directory,name,k,True)
        a.set_input_files('#file',dict(name='bound-aftertone.json',mimeType='application/json',buffer=original))
        a.wait_for_function('p?.bell?.bound')
        assert a.evaluate('save()')
        a.reload()
        a.evaluate(f'start({k});sound=false;frame(0)')
        a.locator('#starting').wait_for(state='hidden')
        assert a.evaluate('p.bell.bound&&!BellJournal.change("bind")')
        actual=export(a)
        assert json.loads(actual)==json.loads(original),(directory,json.loads(actual),json.loads(original))
        assert not errs,errs;a.close()
    print("PASS real bind/import/save/reload/export via Bell-capable rollback",name,k,hashlib.sha256(original).hexdigest(),flush=True)

def main():
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
        for red,landscape,name in [(True,False,'index.html'),(False,True,'knight.html')]:
            old,current,new=cue_matrix(b,HIST,name,landscape,red),cue_matrix(b,BASE,name,landscape,red),cue_matrix(b,ROOT,name,landscape,red)
            assert current==new,'Current merge-base Classic status scope changed'
            for x,y in zip(old,new):
                hunt=x['t'] in [2,3,5];slowed=x['slow']>0 and not x['arrival']
                assert y['filter']=='none' and y['alpha']==1
                assert y['cue']==int(hunt and slowed),y
                assert y['hue']==(0 if hunt else x['hue']), (x,y)
            print("PASS cue/hue/scope/restore",len(new),name,red,landscape,flush=True)
        # Two alternated advancing-frame comparisons with actual touch on a chilled wolf.
        perf_results=[]
        for rep in [1,2]:
            r={}
            for d in ([HIST,BASE,ROOT] if rep==1 else [ROOT,BASE,HIST]):
                r[d.name]=combat(b,d,'index.html',5,True,True,False,rep)
            old,current,new=r[HIST.name],r[BASE.name],r[ROOT.name]
            assert old['hit']==current['hit']==new['hit'],(old['hit'],current['hit'],new['hit'])
            assert old['state']['hue']>0 and new['state']['hue']==0 and new['state']['cue']==1
            assert current['state']==new['state'],(current['state'],new['state'])
            assert old['perf']['hp']==current['perf']['hp']==new['perf']['hp']
            assert new['perf']['n']>=15 and new['perf']['p95']<=max(35,old['perf']['p95']*.6),(old['perf'],new['perf'])
            assert current['perf']['n']>=15 and current['perf']['p95']<=35,(current['perf'],new['perf'])
            assert new['perf']['p95']<=max(35,current['perf']['p95']*1.25),(current['perf'],new['perf'])
            perf_results.append(r)
            print("PASS actual advancing wolf",rep,old['perf']['p95'],new['perf']['p95'],"current",current['perf']['p95'],"samples",old['perf']['n'],current['perf']['n'],new['perf']['n'],flush=True)
        for name,t,classic,red,landscape,k in [('knight.html',2,True,False,True,1),('index.html',3,True,False,False,1),('index.html',5,True,True,False,0),('index.html',5,False,True,False,1)]:
            x=combat(b,BASE,name,t,classic,red,landscape,3,k,False)
            y=combat(b,ROOT,name,t,classic,red,landscape,3,k,False)
            assert x['hit']==y['hit'] and x['state']['hp']==y['state']['hp'] and x['state']['cast']==y['state']['cast']
            assert y['state']['cue']==int(classic and k==1),y
            print("PASS actual input parity",name,t,classic,red,landscape,k,flush=True)
        for name,k in [('index.html',0),('index.html',1),('knight.html',0)]:
            rollback(b,name,k)
        (OUT/'profile.json').write_text(json.dumps(perf_results,indent=2))
        b.close()
if __name__=='__main__':main()
