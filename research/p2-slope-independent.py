import re, asyncio, json, os, hashlib, math, statistics
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path('/tmp/classic-independent')
BASE=ROOT/'base'
NEW=ROOT/'new'
OUT=ROOT/'out'
OUT.mkdir(parents=True,exist_ok=True)
def digest(x): return hashlib.sha256(x).hexdigest()
def p95(xs): return sorted(xs)[math.ceil(.95*len(xs))-1]
def launch(b,path,k,classic=True,red=True,freeze=True):
    c=b.new_context(viewport={'width':390,'height':844} if classic else {'width':1200,'height':760},has_touch=classic,device_scale_factor=1,accept_downloads=True,reduced_motion='reduce' if red else 'no-preference')
    state={'path':path}
    c.route('**/*',lambda route:route.fulfill(body=state['path'].read_bytes(),content_type='text/html; charset=utf-8') if route.request.resource_type=='document' else route.abort())
    c.add_init_script("""window.nativeRAF=requestAnimationFrame.bind(window);window.holdRAF=true;window.requestAnimationFrame=fn=>window.holdRAF?0:window.nativeRAF(fn);Math.random=()=>.6;""")
    p=c.new_page();p.set_default_timeout(12000);errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)));p.on('dialog',lambda d:d.accept())
    url='https://qa-ashveil.invalid/'+path.name+('?classic=1' if classic else '')
    def enter():
        p.goto(url)
        p.evaluate('if(live)frame(0)')
        if path.name=='knight.html':
            p.wait_for_function('p&&live')
            p.locator('#starting').wait_for(state='hidden')
            if k!=0:
                p.locator('#bag').click()
                p.get_by_role('button',name='Settings',exact=True).click()
                p.get_by_role('button',name='Save & heroes',exact=True).click()
                p.get_by_role('button',name='Heroes',exact=True).click()
                p.locator('#classes button').nth(k).click()
        else:
            p.locator('#classes button').nth(k).click()
        p.wait_for_function(f'p&&live&&p.k==={k}')
        p.evaluate('frame(0)')
        p.wait_for_function(f'!!view3()==={str(not classic).lower()}')
        p.evaluate(f'sound=false; reduced={str(red).lower()}; window.holdRAF={str(freeze).lower()}')
    enter()
    return c,p,state,errors,enter
def scene(p,t,red):
    p.evaluate(f"""()=>{{time=4; p.x=cx=-110;p.y=cy=-97;heading=face=Math.PI;shield=8;cd=[0,0,0,0];shots=[];fx=[];queued=focus=null;keys={{}};held={{}};swing=0;p.mp=100;world=()=>{{}};mobs=[]; spawn(-185,-97,{t},0);let m=mobs[0];m.arrival=0;m.wait=9;m.leapWait=9;m.blockWait=9;m.hp=m.max=500;m.home={{x:m.x,y:m.y}};draw();hudText()}}""")
def act(p,classic):
    if classic: p.locator('#actions button').nth(3).tap()
    else: p.keyboard.down('j')
    p.evaluate('step(.02);keys={};held={}')
    if not classic: p.keyboard.up('j')
    hit=p.evaluate("""()=>{let t=0;while(mobs[0].hp===500&&t<1){step(.02);t+=.02}let m=mobs[0];return {t,hp:m.hp,slow:m.slow,mp:p.mp,cd:[...cd]}}""")
    assert hit['hp']<500, hit
    return hit
def visual(p,path,t,red,tag):
    # Draw full frame and capture the actual pixels, no callbacks hooked.
    # Keep active warning while chilled; count bright cyan pixels near foot ellipse
    # and warm pixels of the independent attack-warning outline.
    j=p.evaluate
    out=j("""()=>{let m=mobs[0];m.cast={x:p.x,y:p.y,r:57,t:.18,duration:.72,label:'Pounce · Sidestep',leap:m.type===5,bash:m.type===2};
        if(m.type===3){m.cast.spots=[{x:p.x,y:p.y,r:57},{x:p.x+80,y:p.y,r:43}]}
        let sample=()=>{draw();let [x,y]=place(m.x,m.y),a=g.getImageData(Math.floor(x-30),Math.floor(y-18),60,36).data;
        let cyan=0;for(let i=0;i<a.length;i+=4)if(a[i+2]>190&&a[i+1]>170&&a[i+2]>a[i]+35&&a[i+1]>a[i]+25)cyan++;
        let px=place(p.x,p.y),z=g.getImageData(Math.floor(px[0]-46),Math.floor(px[1]-46),92,92).data,warm=0;
        for(let i=0;i<z.length;i+=4)if(z[i]>170&&z[i+1]>45&&z[i]>z[i+2]+30)warm++;
        return {cyan,warm,filter:g.filter,alpha:g.globalAlpha,cast:m.cast.label}};
        let slow=m.slow;m.slow=0;let normal=sample();m.slow=1;let chilled=sample();m.slow=slow;return {normal,chilled}}""")
    p.screenshot(path=str(OUT/f'{path.parent.name}-{path.name}-{t}-{red}-{tag}.jpg'),quality=90)
    assert out['normal']['filter']==out['chilled']['filter']=='none';assert out['normal']['alpha']==out['chilled']['alpha']==1
    assert out['chilled']['warm']>10,out
    return out
def combat(b,path,k,t,classic,red,perf,tag):
    c,p,state,err,enter=launch(b,path,k,classic,red)
    scene(p,t,red)
    hit=act(p,classic)
    if k: assert hit['slow']>0, hit
    data=None
    if perf:
        # No fill/stroke/canvas or performance hooks are installed.
        data=p.evaluate("""async()=>{let a=[],s=[],lastTime,started=performance.now(),sim=time;last=null;
        while(performance.now()-started<2900){let now=await new Promise(r=>nativeRAF(r)),sl=mobs[0].slow>0;
          frame(now);if(lastTime!==undefined){a.push(now-lastTime);s.push(sl)}lastTime=now}
        return {a,s,final:mobs[0].slow,sim:time-sim,hp:mobs[0].hp,fault:runtimeFault}}""")
        cold=[x for x,s in zip(data['a'],data['s']) if s];data.update(p95=p95(cold),n=len(cold),p50=statistics.median(cold))
        assert data['final']<=0 and not data['fault'],data
    v=visual(p,path,t,red,tag) if classic else None
    assert not err,err
    c.close()
    return {'hit':hit,'trace':data,'visual':v}
def export(p):
    p.locator('#bag').click()
    p.get_by_role('button',name='Settings',exact=True).click()
    p.get_by_role('button',name='Save & heroes',exact=True).click()
    with p.expect_download() as d: p.get_by_role('button',name='Export save',exact=True).click()
    return d.value.path().read_bytes()
def rollback(b,name,k,classic):
    c,p,state,err,enter=launch(b,NEW/name,k,classic,True)
    raw=p.evaluate("""()=>encode({...p,x:0,y:0,kills:12,boss:1,hunt:0,gold:315,bell:{v:1,accepted:true,bound:false,found:127,tracking:true},pack:[[0,1,3,0],[0,5,24,p.k?1:0]],abyss:{v:1,cleared:3,claimed:true},moonwell:{v:1,step:3,claimed:true}})""").encode()
    p.set_input_files('#file',dict(name='synthetic-before-bind.json',mimeType='application/json',buffer=raw))
    p.wait_for_function('p.bell?.found===127')
    p.locator('#bag').click();p.get_by_role('button',name='Journey',exact=True).click()
    p.get_by_role('button',name='Bell • The lost keeper',exact=True).click()
    p.get_by_role('button',name='Bind Aftertone',exact=True).click()
    p.wait_for_function('p.bell.bound')
    assert p.get_by_role('button',name='Bind Aftertone',exact=True).count()==0
    p.get_by_role('button',name='Resume',exact=True).click()
    original=export(p)
    assert json.loads(original)['bell']['bound']
    # Same origin and same actual localStorage, no repeated synthetic import.
    # Each revision writes/exports, then the next revision continues the result.
    for d in [BASE,NEW]:
        state['path']=d/name
        enter()
        assert p.evaluate('p.bell.bound')
        assert p.evaluate('save()')
        active=p.evaluate('localStorage.getItem("ashveil.2."+p.k)').encode()
        assert json.loads(active)==json.loads(original),(d,active,original)
        row=export(p)
        assert json.loads(row)==json.loads(original),(d,row,original)
        assert row==original,(d,row,original)
    assert not err,err
    c.close()
    print('PASS SAME ORIGIN actual bind→rollback-save→candidate continuation',name,k,classic,digest(original),flush=True)

worst_name=None;worst_clearance=float('inf')
def instrument(text):
    # Original P1 foot probe captures minified skinned model's actual boot bone.
    text,n=re.subn(r'(for\(let\{s:(\w+),thigh:.*?,foot:([\w$]+),upper:.*?\}of \w+\)\{)',r'\1(window.motionFeet??={})[\2]=\3;',text)
    assert n in (0,1),n
    classic=r'limb\(root,\s*knee,\s*5\.6,\s*4\.4,\s*leather\);\s*limb\(knee,\s*ankle,\s*5\.1,\s*3\.3,\s*metal\)'
    text,m=re.subn(classic,lambda m:';(window.classicFeet??={})[s]={ankle:ankle.slice(),toe:toe.slice()};'+m.group(0),text)
    assert m==1,m
    return text,n

def terrain(x,z):
    ridge=max(0,min(1,(math.hypot(x,z)-125)/380))
    base=ridge*(42*math.sin(x/187)*math.cos(z/163)-.063*z+18*math.sin(.013*x+.006*z)+16*math.cos(z/95))+max(0,min(1,(-z-260)/450))*118+max(0,min(1,(abs(x)-690)/480))*89
    if z<1010:return base
    basin=max(0,min(1,(330-math.hypot(x,z-1340))/112))
    return base+(-66-base)*basin*basin*(3-2*basin)

def terrain_mesh(x,z):
    # PlaneGeometry(5400,4400,148,122).rotateX(-PI/2) has grid diagonals
    # from lower-left to upper-right; terrainTiles copy original triangles.
    dx,dz=5400/148,4400/122
    ix,iz=math.floor((x+2700)/dx),math.floor((z+2200)/dz)
    x0,z0=-2700+ix*dx,-2200+iz*dz
    u,v=(x-x0)/dx,(z-z0)/dz
    a,b,c,d=terrain(x0,z0),terrain(x0,z0+dz),terrain(x0+dx,z0+dz),terrain(x0+dx,z0)
    return a*(1-u-v)+b*v+d*u if u+v<=1 else b*(1-u)+d*(1-v)+c*(u+v-1)

def record(pg):
    global worst_clearance
    v=pg.evaluate("""()=>{draw();let feet=!!view3()?Object.entries(window.motionFeet||{}).map(([s,b])=>{let v=b.getWorldPosition(b.position.clone());return [+s,v.x,v.z,v.y]}):Object.entries(window.classicFeet||{}).map(([s,{ankle:[x,y,z]}])=>[+s,p.x+x*sin(heading)+y*cos(heading),p.y+y*sin(heading)-x*cos(heading),z]);let soles=!!view3()?Object.entries(window.motionFeet||{}).map(([s,b])=>{let mesh=b;while(mesh&&!mesh.isSkinnedMesh)mesh=mesh.parent;let indices=mesh.geometry.attributes.skinIndex,weights=mesh.geometry.attributes.skinWeight;let ids=mesh._p2Motion??={};ids[b.idx]??=Array.from({length:indices.count},(_,i)=>i).filter(i=>indices.getX(i)===b.idx&&weights.getX(i)>.99);let v=b.position.clone();return [+s,ids[b.idx].map(i=>{mesh.getVertexPosition(i,v);mesh.localToWorld(v);return [v.x,v.z,v.y]})] }):[];return {soles,x:p.x,y:p.y,time,stride,speed,heading,swing,cd:cd.slice(),hits:mobs.map(m=>[m.hp,m.max]),feet,webgl:!!view3(),fault:runtimeFault||null}}""")
    assert len(v['feet'])==2,v
    assert not v['fault'],v
    for f in v['feet']:
        assert all(math.isfinite(x) for x in f),f
        f.append(f[3]-terrain(f[1],f[2]) if v['webgl'] else f[3])
    for s,verts in v.pop('soles'):
        assert len(verts)>40
        # Actual weighted boot vertices against interpolated source mesh.
        # Local decorative props remain separate caveat.
        gap=min(y-terrain_mesh(x,z) for x,z,y in verts)
        f=next(f for f in v['feet'] if f[0]==s);f.append(gap)
    if worst_name and v['webgl']:
        clearance=min(f[5] for f in v['feet'])
        if clearance<worst_clearance:
            worst_clearance=clearance
            pg.screenshot(path=str(ROOT/(worst_name+'.jpg')),quality=90)
    return v

def drive(pg,steps,keys,trace):
    for k in keys: pg.keyboard.down(k)
    for i in range(steps):
        pg.evaluate('step(.02)')
        if i%4==3 or i==steps-1:trace.append(record(pg))
    for k in keys:pg.keyboard.up(k)

def run_motion(b,tag,k,red,x,y,keys):
    path=Path('/tmp/classic-independent')/tag/'index.html'
    raw,n=instrument(path.read_text());assert n==1
    dst=OUT/f'{tag}-instrumented.html';dst.write_text(raw)
    c,p,st,errs,enter=launch(b,dst,k,False,red)
    p.evaluate("""([x,y])=>{time=4;p.x=cx=x;p.y=cy=y;heading=face=0;speed=vx=vy=0;stride=0;shield=999;mobs=[];world=()=>{};draw()}""",[x,y])
    trace=[]
    for ks in keys:
        drive(p,16,ks,trace)
    met=p.evaluate('view3().metrics()')
    p.screenshot(path=str(OUT/f'{tag}-{k}-{red}-{x}-{y}.jpg'),quality=90)
    assert not errs,errs
    c.close()
    lows=[min(f[5] for f in v['feet']) for v in trace]
    return {'trace':trace,'min':min(lows),'median':statistics.median(lows),'max':max(lows),'met':met}
def main():
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader','--no-sandbox'])
        results=[]
        for k in [0,1]:
            for red in [False,True]:
                for x,y,ks in [(-550,-460,[['w','a'],['s','d'],[],['a']]),(870,-90,[['a','w'],['d','s'],[],['w']]),(0,1260,[['w','d'],['s','a'],[],['s']]),(0,0,[['w'],['a'],[],['d']])]:
                    a=run_motion(b,'base',k,red,x,y,ks);z=run_motion(b,'new',k,red,x,y,ks)
                    assert [{i:v for i,v in row.items() if i!='feet'} for row in a['trace']]==[{i:v for i,v in row.items() if i!='feet'} for row in z['trace']]
                    print('MOTION',k,red,x,y,'min',a['min'],z['min'],'median',a['median'],z['median'],'max',a['max'],z['max'],'metrics',a['met'],z['met'],flush=True)
                    results.append([a,z])
        for t,classic,red,k in [(5,True,False,0),(3,True,True,1),(5,False,True,0),(2,False,False,1)]:
            x=combat(b,BASE/'index.html',k,t,classic,red,False,3);y=combat(b,NEW/'index.html',k,t,classic,red,False,3)
            assert x['hit']==y['hit'],(x,y)
            print('PASS input parity',t,classic,red,k,flush=True)
        for name,k,classic in [('index.html',0,False),('index.html',1,False),('knight.html',0,True),('knight.html',1,True)]:
            rollback(b,name,k,classic)
        (OUT/'results.json').write_text(json.dumps(results,indent=2))
        b.close()
if __name__=='__main__':main()
