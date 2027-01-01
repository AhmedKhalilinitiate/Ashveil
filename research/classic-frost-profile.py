"""Isolated rendering profile, no production changes. Fixed scene from C1."""
import json, os, math, statistics
from pathlib import Path
from playwright.sync_api import sync_playwright
PAGE=Path('index.html').resolve().as_uri()
def run(b,mode,k,variant,repeat):
    a=b.new_page(viewport={'width':390,'height':844},has_touch=True,device_scale_factor=1,reduced_motion='reduce')
    errs=[];a.on('pageerror',lambda e:errs.append(str(e)))
    a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>0;Math.random=()=>.6")
    a.goto(PAGE+('?classic=1' if mode=='classic' else ''))
    j=a.evaluate
    j("""({k,mode})=>{start(k);sound=false;time=4;frame(0);p.x=cx=-110;p.y=cy=-97;heading=face=Math.PI;shield=5;world=()=>{};mobs=[];for(const [x,y,t] of [[-185,-97,5],[-224,-20,2],[-225,-170,3]]){spawn(x,y,t,mobs.length);let m=mobs.at(-1);m.arrival=0;m.wait=9;m.hp=m.max=500;m.home={x,y};m.elite=false}draw();if(view3())engine.economy();draw();hudText()}""",dict(k=k,mode=mode))
    assert j('!!view3()')==(mode!='classic')
    if variant!='idle':
        a.locator('#actions button').nth(3).tap()
        j('step(.02);keys={};held={}')
        hit=j("""()=>{let t=0;while(mobs[0].hp===500&&t<1){step(.02);t+=.02}return {sim:t,hp:mobs[0].hp,slow:mobs[0].slow,hit:mobs[0].hit}}""")
        assert hit['hp']<500,hit
    else: hit=None
    j("""()=>{let m=mobs[0];m.cast={x:p.x,y:p.y,r:57,t:.55,duration:.88,leap:true,label:'Pounce · Sidestep'};focus=m;hudText();draw()}""")
    state=j("""()=>({slow:mobs.map(m=>m.slow),hit:mobs.map(m=>m.hit),k:p.k,hp:mobs[0].hp,reduced,quality:view3()?engine.quality():'Classic'})""")
    assert state['reduced']
    if variant=='no-slow':j('mobs.forEach(m=>m.slow=0)')
    if variant=='forced-slow':j('mobs[0].slow=1')
    if variant=='no-filter':
        j("""()=>{const old=hero;hero=function(m){let f=g.filter;if(m&&f.includes('hue-rotate'))g.filter='none';old(m);g.filter=f}}""")
    # Cross-check filter state and scoped count; draw state intentionally frozen, no simulation.
    j("""()=>{const old=hero;window.filtered=[];hero=function(m){if(m&&g.filter!=='none')filtered.push([m.type,g.filter]);old(m)}}""")
    perf=j("""async()=>{let times=[],cpu=[],wall=[],prev,start=performance.now();for(let i=0;i<26;i++){let t=await new Promise(r=>realRAF(r));let s=performance.now();draw();let f=performance.now();if(i>=5){times.push(t-prev);cpu.push(f-s);wall.push(f-start)}prev=t}return {times,cpu,wall,filters:filtered.slice(0,3),filterCount:filtered.length,quality:view3()?engine.quality():'Classic',metrics:view3()?engine.metrics():null,canvas:[c.width,c.height,W,H]}}""")
    assert not errs,errs
    a.screenshot(path=f'profile-{repeat}-{mode}-{k}-{variant}.jpg',type='jpeg',quality=80)
    a.close()
    return dict(mode=mode,k=k,variant=variant,repeat=repeat,state=state,hit=hit,perf=perf,p50=statistics.median(perf['times']),p95=sorted(perf['times'])[math.ceil(.95*len(perf['times']))-1],submit50=statistics.median(perf['cpu']))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
    print('Chromium',b.version,flush=True)
    seq=[('classic',0,'idle'),('classic',1,'idle'),('classic',0,'hit'),('classic',1,'hit'),('classic',1,'no-slow'),('classic',0,'forced-slow'),('classic',1,'no-filter'),('webgl',1,'hit')]
    for rep in [1,2]:
        for mode,k,v in (seq if rep==1 else reversed(seq)):
            row=run(b,mode,k,v,rep)
            print(json.dumps(row),flush=True)
    b.close()
