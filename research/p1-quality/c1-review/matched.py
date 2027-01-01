"""Repeatable fixed quality C1 comparison; both classes, genuine key/tap input."""
import json,os,sys,math
from pathlib import Path
from playwright.sync_api import sync_playwright
base,candidate=map(Path,sys.argv[1:3])
out=Path(__file__).resolve().parent
def run(b,root,mode,k):
    touch=mode!='desktop'
    w,h=(390,844) if touch else (960,600)
    a=b.new_page(viewport={'width':w,'height':h},has_touch=touch,device_scale_factor=1,reduced_motion='reduce')
    errs=[];a.on('pageerror',lambda e:errs.append(str(e)))
    a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>0;Math.random=()=>.6")
    a.goto((root/'index.html').resolve().as_uri()+('?classic=1' if mode=='classic' and not os.getenv('P1_SWITCH_CLASSIC') else ''))
    j=a.evaluate
    j("""({k,mode})=>{start(k);sound=false;time=4;frame(0);p.x=cx=-110;p.y=cy=-97;heading=face=Math.PI;shield=5;world=()=>{};mobs=[];for(const [x,y,t] of [[-185,-97,5],[-224,-20,2],[-225,-170,3]]){spawn(x,y,t,mobs.length);let m=mobs.at(-1);m.arrival=0;m.wait=9;m.hp=m.max=500;m.home={x,y};m.elite=false}if(mode==='classic')low=true;draw();if(view3())engine.economy();draw();hudText()}""",dict(k=k,mode=mode))
    assert j('!!view3()')==(mode!='classic')
    if touch:a.locator('#actions button').nth(3).tap()
    else:a.keyboard.down('j')
    j('step(.02)')
    if not touch:a.keyboard.up('j')
    else:j('keys={};held={}')
    latency=j("""()=>{let t=0;while(mobs[0].hp===500&&t<1){step(.02);t+=.02}return {t,hp:mobs[0].hp}}""")
    assert latency['hp']<500,latency
    j("""()=>{let m=mobs[0];m.cast={x:p.x,y:p.y,r:57,t:.55,duration:.88,leap:true,label:'Pounce · Sidestep'};focus=m;hudText();draw()}""")
    cast=j("""()=>({q:JSON.stringify(mobs[0].cast),reduced,goal:goal.innerText,flinch:!!enemyRecoil(mobs[0])})""")
    assert cast['reduced'] and not cast['flinch'] and 'Read the attack' in cast['goal']
    perf=j("""async()=>{let times=[],cpu=[],prev;let q=JSON.stringify(mobs[0].cast);for(let i=0;i<13;i++){let t=await new Promise(r=>realRAF(r));let start=performance.now();draw();cpu.push(performance.now()-start);if(prev!==undefined)times.push(t-prev);prev=t}return {sameCast:q===JSON.stringify(mobs[0].cast),times,cpu:cpu.slice(1),quality:view3()?engine.quality():'Classic',metrics:view3()?engine.metrics():null}}""")
    assert perf['sameCast'] and not errs,errs
    assert perf['quality']==('Classic' if mode=='classic' else 'Balanced'),perf
    assert not perf['metrics'] or perf['metrics']['pixelRatio']==.86
    a.screenshot(path=str(out/f'{root.name}-{mode}-{k}.jpg'),type='jpeg',quality=85)
    a.close()
    return dict(mode=mode,k=k,latency=latency,cast=cast,perf=perf,p95=sorted(perf['times'])[math.ceil(.95*len(perf['times']))-1])
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
    for mode in (sys.argv[3:] or ['desktop','touch','classic']):
        for k in [0,1]:
            old,new=[run(b,x,mode,k) for x in [base,candidate]]
            assert old['latency']==new['latency'] and old['cast']==new['cast']
            assert old['perf']['metrics']==new['perf']['metrics']
            print(json.dumps({'base':old,'candidate':new}),flush=True)
    b.close()
