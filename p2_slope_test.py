
"""Controlled actual keyboard input locomotion audit, pinned Bell-capable base.
No production changes. A fixture stages the route then input events drive move/step.
Software renderer measurements, not physical device or human acceptance."""
import os, re, json, math, statistics, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(os.getenv('MOTION_OUT','/tmp/p2-locomotion')); ROOT.mkdir(parents=True,exist_ok=True)
BASE='12cb3262ed2014b36b1d54b8f09592fa715adf48'
cases=[]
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
def stats(trace):
    motions=[]
    for a,b in zip(trace,trace[1:]):
        dst=math.hypot(b['x']-a['x'],b['y']-a['y'])
        for f,g in zip(a['feet'],b['feet']):
            if f[0]!=g[0]:continue
            u0=(a['stride']/(2*math.pi)+(.5 if f[0]<0 else 0))%1
            u1=(b['stride']/(2*math.pi)+(.5 if g[0]<0 else 0))%1
            if 0.04<u0<u1<.4 and a['speed']>.8 and b['speed']>.8:
                motions.append(math.hypot(g[1]-f[1],g[2]-f[2]))
    return {'sole_clearance_range': [min(f[5] for v in trace for f in v['feet']),max(f[5] for v in trace for f in v['feet'])] if trace[0]['webgl'] else None,'stance_segments':len(motions),'stance_step_median':statistics.median(motions) if motions else None,'stance_step_max':max(motions) if motions else None,'foot_bone_ground_offset_range':[min(f[4] for v in trace for f in v['feet']),max(f[4] for v in trace for f in v['feet'])]}

with sync_playwright() as pw,tempfile.TemporaryDirectory() as tmp:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader','--no-sandbox'])
 for renderer,path in [('webgl','index.html'),('classic','knight.html')]:
    src,n=instrument(Path(path).read_text()); assert n==1 or renderer=='classic'
    dst=Path(tmp)/path;dst.write_text(src)
    for klass,count in [(0,4),(1,3)]:
     for style in range(count):
        pg=b.new_page(viewport={'width':960,'height':600})
        pg.add_init_script('window.requestAnimationFrame=()=>0; Math.random=()=>.6')
        pg.goto(dst.as_uri())
        pg.evaluate("""([k,s])=>{start(k);sound=false;p.style=s;time=4;frame(0);p.x=cx=-110;p.y=cy=-97;heading=face=Math.PI;shield=999;mobs=[];notice.textContent='';document.querySelector('#starting')?.setAttribute('hidden','');draw()}""",[klass,style])
        worst_name=f'worst-{renderer}-{klass}-flat' if renderer=='webgl' and style==0 else None;worst_clearance=float('inf')
        trace=[];drive(pg,20,['a'],trace);drive(pg,16,['a','w'],trace);drive(pg,16,['w'],trace);drive(pg,16,['d'],trace);drive(pg,16,[],trace)
        # Explicit in-range inert practice foe; actual attack key must produce
        # cooldown and swing, melee contact/projectile impact measured separately.
        pg.evaluate("()=>{mobs=[];spawn(p.x+65,p.y,5,0);let m=mobs[0];m.arrival=0;m.wait=m.leapWait=999;m.stun=time+20;m.home={x:m.x,y:m.y};m.hp=m.max=9999;focus=m;target=null;face=heading=0;cd[3]=0;shield=999}")
        attack=[];drive(pg,16,['d','j'],attack);drive(pg,28,[],attack)
        assert any(v['swing']>0 and v['cd'][3]>0 for v in attack),attack
        assert min((m[0] for v in attack for m in v['hits'] if m[1]==9999),default=9999)<9999,attack
        trace.extend(attack)
        assert all(v['webgl']==(renderer=='webgl') for v in trace)
        assert math.hypot(trace[0]['x']-trace[-1]['x'],trace[0]['y']-trace[-1]['y'])>5
        cases.append({'renderer':renderer,'class':klass,'style':style,'route':'flat-turn-start-stop-attack','metrics':stats(trace),'attack_contact':min(m[0] for v in attack for m in v['hits'] if m[1]==9999)<9999,'attack_max_swing':max(v['swing'] for v in attack),'trace':trace})
        if style==0:
            pg.screenshot(path=str(ROOT/f'{renderer}-{klass}-flat.jpg'),quality=88)
            pg.evaluate("""()=>{p.x=cx=-410;p.y=cy=-440;heading=face=-Math.PI/2;vx=vy=speed=0;stride=0;swing=0;mobs=[];target=focus=null}""")
            worst_name=f'worst-{renderer}-{klass}-north-up' if renderer=='webgl' else None;worst_clearance=float('inf')
            slope=[];drive(pg,24,['w'],slope);drive(pg,16,['w','d'],slope);drive(pg,16,['d'],slope);drive(pg,16,[],slope)
            cases.append({'renderer':renderer,'class':klass,'style':style,'route':'slope-or-flat-classic','metrics':stats(slope),'trace':slope})
            pg.screenshot(path=str(ROOT/f'{renderer}-{klass}-slope.jpg'),quality=88)
            if renderer=='webgl':
                for label,x,y,direction in [('north-down',-410,-620,'s'),('west-cross',-920,-230,'d'),('east-cross',930,-230,'a'),('south-basin',240,1170,'s')]:
                    pg.evaluate("([x,y])=>{p.x=cx=x;p.y=cy=y;heading=face=0;vx=vy=speed=0;stride=0;swing=0;mobs=[];target=focus=null;shield=999}",[x,y])
                    worst_name=f'worst-{renderer}-{klass}-{label}';worst_clearance=float('inf')
                    route=[];drive(pg,24,[direction],route);drive(pg,16,[],route)
                    cases.append({'renderer':renderer,'class':klass,'style':style,'route':label,'metrics':stats(route),'trace':route})
                    pg.screenshot(path=str(ROOT/f'{renderer}-{klass}-{label}.jpg'),quality=88)

        pg.close()
 b.close()
(ROOT/'locomotion.json').write_text(json.dumps(cases,indent=2))
for c in cases: print({k:v for k,v in c.items() if k!='trace'},flush=True)
assert len(cases)==26
