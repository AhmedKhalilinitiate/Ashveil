"""Disposable same-origin version-floor tests against the exact pre-floor pages."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import copy,json,os
BASE=Path(os.environ['V3_BASE'])
OUT=Path('/tmp/ashveil-v3-evidence');OUT.mkdir(exist_ok=True)
IDS=[['longsword','twin-sabers','sword-shield','ember-pistol'],['frost-staff','twin-wands','glacial-lance']]
def raw(a):return json.dumps(a,separators=(',',':'))
def legacy(k):
    return dict(v=1,k=k,x=0,y=0,seed=555,hp=100,mp=80,l=12,xp=40,gold=124,kills=19,boss=1,hunt=1,flask=2,t=[1,1,1],gear=[3,2,1],rune=1,dead=[],vale=True,intro=True,skill=24,rest=0,tree=48,bell=dict(v=1,accepted=True,found=127,bound=True,tracking=False),abyss=dict(v=1,cleared=3,claimed=True),pack=[[0,5,24,k]],floorLoot=[dict(x=12,y=15,zone=0,a=[0,3,4,0])])
def case(browser,mode,k):
    ctx=browser.new_context(viewport={'width':390,'height':844} if mode=='classic' else {'width':960,'height':640},has_touch=mode=='classic')
    ctx.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.7')
    errors=[];alerts=[]
    name='knight.html' if mode=='classic' else 'index.html'
    url='http://v3.invalid/'+name+('?classic=1' if mode=='classic' else '')
    def page(ver):
        p=ctx.new_page();p.on('pageerror',lambda e:errors.append(str(e)))
        def dialog(d):
            alerts.append(d.message);d.accept()
        p.on('dialog',dialog)
        p.route('http://v3.invalid/**',lambda r:r.fulfill(status=200,content_type='text/html',body=((BASE if ver=='base' else Path.cwd())/name).read_bytes()) if r.request.resource_type=='document' else r.abort())
        p.goto(url);return p
    old=page('base');j=old.evaluate;key=f'ashveil.2.{k}';prev=key+'.previous'
    v2=j('(a)=>encode(a)',legacy(k));v2obj=json.loads(v2)
    assert v2obj['v']==2
    j('(x)=>localStorage.setItem(x[0],x[1])',[key,v2])
    old.reload();j(f'if(p?.k!=={k}){{p=null;start({k})}};if(!save())throw Error("base save failed")')
    v2=j('encode(snapshot())');v2obj=json.loads(v2)
    candidate=page('candidate');j=candidate.evaluate
    assert j('(a)=>encode(a)',legacy(k))==old.evaluate('(a)=>encode(a)',legacy(k))
    assert j('(s)=>encode(JSON.parse(s))',v2)==v2
    assert j('encode(fresh(0))').startswith('{"v":2,')
    ids=IDS[k]
    spec=dict(schema=1,choices={id:i%2+1 for i,id in enumerate(ids)})
    v3=dict(v2obj,v=3,specializations=spec)
    v3raw=j('(a)=>encode(a)',v3)
    def upload(a):
        candidate.set_input_files('#file',dict(name='hero.json',mimeType='application/json',buffer=(a if isinstance(a,str) else raw(a)).encode()))
        candidate.wait_for_function('!busy')
    def stored():return j('(key)=>localStorage.getItem(key)',key)
    upload(v3raw);assert stored()==v3raw
    assert j('[p.k,p.v,p.bell.bound,p.abyss.claimed,p.pack[0][1]]')==[k,3,True,True,5]
    j('draw();if(!save())throw Error("render save failed")');assert stored()==v3raw
    assert old.evaluate('p.gold++;save()') is False
    assert stored()==v3raw
    j('menu()')
    with candidate.expect_download() as d:j('downloadSave()')
    assert d.value.path().read_text()==v3raw
    old.reload()
    assert old.evaluate(f'blocked[{k}]') is True and old.evaluate(f'localStorage.getItem("{key}")')==v3raw
    old.evaluate('if(p)heroSelect();vault()')
    assert old.evaluate(f'records.some(r=>r.raw==={json.dumps(v3raw)}&&!r.a)')
    assert stored()==v3raw
    candidate.reload();j(f'if(p?.k!=={k}){{p=null;start({k})}};if(!save())throw Error("roundtrip save failed")')
    assert stored()==v3raw
    # Every style choice survives and old gameplay remains unchanged.
    assert j('p.specializations')==spec
    bad=[]
    for field in ['skill','specializations','rest','vale','jobs']:
        b=copy.deepcopy(v3);del b[field];bad.append(b)
    for val in [-1,3,1.5,True,'1',None]:
        b=copy.deepcopy(v3);b['specializations']['choices'][ids[0]]=val;bad.append(b)
    for field,value in [('future',1),('v',4),('v',2),('skill',23),('l',1),('k',1-k)]:
        b=copy.deepcopy(v3);b[field]=value;bad.append(b)
    for op in ['missing','foreign','schema','array','extra']:
        b=copy.deepcopy(v3)
        if op=='missing':del b['specializations']['choices'][ids[0]]
        if op=='foreign':b['specializations']['choices']['unknown']=1
        if op=='schema':b['specializations']['schema']=2
        if op=='array':b['specializations']['choices']=[1]*len(ids)
        if op=='extra':b['specializations']['future']=0
        bad.append(b)
    for b in bad:
        assert j('(a)=>{try{decode(JSON.stringify(a));return false}catch{return true}}',b),b
        upload(b);assert stored()==v3raw
    upload(v2);assert stored()==v3raw
    # Failed writes protect active save; previous autosave is a valid v3.
    j("window.realSet=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k==="+json.dumps(key)+")throw new DOMException('full','QuotaExceededError');return realSet.call(this,k,v)}")
    j('p.gold++');assert j('save()') is False;assert stored()==v3raw
    j('Storage.prototype.setItem=realSet;p.gold--')
    j('p.gold++;if(!save())throw Error("save fail")')
    newer=stored();assert json.loads(newer)['specializations']==spec and j('(key)=>localStorage.getItem(key)',prev)==v3raw
    j('vault()')
    assert j(f'records.some(r=>r.raw==={json.dumps(v3raw)}&&r.a?.v===3)')
    j(f'restore(records.find(r=>r.raw==={json.dumps(v3raw)}&&r.a?.v===3).raw)')
    assert stored()==v3raw
    zero=copy.deepcopy(v3);zero['specializations']['choices']={id:0 for id in ids}
    upload(zero);z=stored();assert json.loads(z)['v']==3 and json.loads(z)['specializations']['choices']==zero['specializations']['choices']
    j('p.tree=0;paths()');assert json.loads(stored())['v']==3
    j('vault()');candidate.screenshot(path=str(OUT/f'{mode}-{k}.png'))
    # Active other slot remains isolated from this hero's v3.
    other=j('(k)=>localStorage.getItem(active(k))',1-k)
    assert other is None or json.loads(other)['k']==1-k
    assert not errors,errors
    ctx.close()
    return {'renderer':mode,'hero':k,'invalid':len(bad),'legacy_exact':True,'v3_roundtrip':True,'stale_and_prefloor_protected':True,'quota':True,'vault':True,'reset':True}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
    rows=[case(b,mode,k) for mode in ['webgl','classic'] for k in [0,1]]
    b.close();(OUT/'results.json').write_text(json.dumps(rows,indent=2));print('PASS',len(rows),'renderer/class routes;',sum(r['invalid'] for r in rows),'malformed cases; v2 exact, v3 import/export, vault, stale, quota, pre-floor guard')
