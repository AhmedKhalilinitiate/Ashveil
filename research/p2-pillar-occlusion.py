"""Research-only deterministic screenshots; no production code or saves changed."""
import json,os,hashlib,io,base64,sys
from pathlib import Path
from PIL import Image,ImageChops
from playwright.sync_api import sync_playwright
ROOT=Path.cwd()
OUT=Path('/tmp/ashveil-pillar');OUT.mkdir(exist_ok=True)
def count(a):
    im=Image.open(io.BytesIO(a)).convert("RGB")
    return sum(r>220 and b>220 and g<45 for r,g,b in im.getdata())
def blob(p):
    d=p.read_bytes();return hashlib.sha1(b'blob '+str(len(d)).encode()+b'\0'+d).hexdigest()
def probe(b,name,dim,positions):
    a=b.new_page(viewport=dict(width=dim[0],height=dim[1]),has_touch=dim[0]<500,device_scale_factor=1,reduced_motion='reduce')
    errs=[];a.on('pageerror',lambda e:errs.append(str(e)))
    a.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.6')
    a.goto((ROOT/'index.html').as_uri())
    j=a.evaluate
    j("start(0);sound=false;time=4;frame(0);reduced=true;engine.economy();draw()")
    assert j('!!view3()')
    stats=[]
    for i,(px,py,x,y) in enumerate(positions):
        actual=j("""([px,py,x,y])=>{p.x=cx=px;p.y=cy=py;shield=0;heading=face=Math.PI;world=()=>{};mobs=[];spawn(x,y,5,0);let m=mobs[0];m.arrival=0;m.home={x,y};m.wait=m.leapWait=0;focus=m;foe(m,.02);if(m.cast)m.cast.t=m.cast.duration*.4;draw();hudText();return {cast:m.cast,blocked:obstruction(p,m),p:[p.x,p.y],m:[m.x,m.y],cam:[cx,cy],zoom:Z,ratio:engine.metrics().pixelRatio}}""",[px,py,x,y])
        if not actual['cast']: # Demonstrate body only; do not invent an actual cast when LOS fails.
            print('NO CAST',name,i,actual,flush=True)
        if name=='base':
            a.screenshot(path=str(OUT/f'{name}-{dim}-{i}.png'))
            stats.append(actual);continue
        before=j("()=>c.toDataURL()")
        normalMetrics=j('engine.metrics()')
        # Prototype: draw only a nearby casting normal wolf's occluded geometry, not environment.
        j('window.probeOutline=true;draw()')
        a.screenshot(path=str(OUT/f'outline-{dim}-{i}.png'))
        outline=j('()=>({metrics:engine.metrics(),range:window.probeRange,cast:JSON.stringify(mobs[0].cast),warning:c.toDataURL()})')
        assert outline['warning']==before and (json.loads(outline['cast']) if outline['cast'] else None)==actual['cast']
        j('window.probeOutline=false;draw()')
        a.screenshot(path=str(OUT/f'normal-{dim}-{i}.png'))
        # Occluder-only counterfactual: no scenery, no gameplay changes; canvas warnings unchanged.
        j('window.probeScenery=false;draw()')
        after=j('()=>c.toDataURL()')
        a.screenshot(path=str(OUT/f'clear-{dim}-{i}.png'))
        # Pixel mask: render wolf in unique flat color, hide HUD and canvas overlay.
        j("window.probeMask=true;document.getElementById('hud').style.visibility='hidden';c.style.visibility='hidden';draw()")
        clean=count(a.locator('#depth').screenshot())
        j('window.probeScenery=true;draw()')
        visible=count(a.locator('#depth').screenshot())
        j("window.probeMask=false;document.getElementById('hud').style.visibility='';c.style.visibility='';draw()")
        normal=Image.open(OUT/f'normal-{dim}-{i}.png').convert('RGB'); ghost=Image.open(OUT/f'outline-{dim}-{i}.png').convert('RGB')
        diff=ImageChops.difference(normal,ghost)
        changed=sum(max(v)>12 for v in diff.getdata())
        assert outline['range'] is not None or changed==0 or (outline['metrics']['pixelRatio']!=actual['ratio']), (name,dim,i,changed,outline)
        stats.append(dict(**actual,changed=changed,clean=clean,visible=visible,fraction=round(visible/max(clean,1),4),warningCanvasIdentical=before==after,outlineRange=outline['range'],normalMetrics=normalMetrics,outlineMetrics=outline['metrics']))
        print(name,dim,i,stats[-1],flush=True)
    assert not errs, errs
    a.close()
    return stats
positions=[[-110,-97,-205,-97],[-105,-180,-161,-215],[-110,-205,-161,-235],[-110,-170,-170,-205],[-110,-200,-205,-210],[-180,-220,-161,-245]]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
    if sys.argv[1]=='base':
        assert blob(ROOT/'index.html')=='a5ede63357b286e1e07302ab61359cca0e89e818'
    data={str(d):probe(b,sys.argv[1],d,positions) for d in [(960,600),(390,844)]}
    (OUT/(sys.argv[1]+'.json')).write_text(json.dumps(data,indent=2))
    b.close()
