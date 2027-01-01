"""Isolated visual cue prototype; actual input and advancing gameplay clock."""
import json,os,math,statistics
from pathlib import Path
from playwright.sync_api import sync_playwright
PAGE=Path('index.html').resolve().as_uri()
def run(b,prototype,rep):
 a=b.new_page(viewport={'width':390,'height':844},has_touch=True,device_scale_factor=1,reduced_motion='reduce')
 errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
 a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>0;Math.random=()=>.6")
 a.goto(PAGE+'?classic=1')
 j=a.evaluate
 j("""()=>{start(1);sound=false;time=4;frame(0);p.x=cx=-110;p.y=cy=-97;heading=face=Math.PI;shield=5;world=()=>{};mobs=[];for(const [x,y,t] of [[-185,-97,5],[-224,-20,2],[-225,-170,3]]){spawn(x,y,t,mobs.length);let m=mobs.at(-1);m.arrival=0;m.wait=9;m.hp=m.max=500;m.home={x,y};m.elite=false}draw();hudText()}""")
 assert j('!view3()')
 if prototype:
  j("""()=>{let old=hero;window.coldCue=0;hero=function(m){let f=g.filter;if(m&&m.slow>0&&f.includes('hue-rotate')){g.filter='none';old(m);g.save();g.strokeStyle='#a4efff';g.lineWidth=2.5;g.beginPath();g.ellipse(0,0,28,10,0,0,Math.PI*2);g.stroke();g.restore();window.coldCue++;g.filter=f}else old(m)}}""")
 a.locator('#actions button').nth(3).tap()
 j('step(.02);keys={};held={}')
 hit=j("""()=>{let t=0;while(mobs[0].hp===500&&t<1){step(.02);t+=.02}return {t,hp:mobs[0].hp,slow:mobs[0].slow,hit:mobs[0].hit}}""")
 assert hit['hp']<500 and hit['slow']>0,hit
 j('draw()')
 a.screenshot(path=f'cue-{rep}-{prototype}.jpg',type='jpeg',quality=85)
 perf=j("""async()=>{let intervals=[],cpu=[],slow=[],prev,initial=time,start=performance.now();last=null;do{let t=await new Promise(r=>realRAF(r));let s=performance.now();let isSlow=mobs[0].slow>0;frame(t);if(prev!==undefined){intervals.push(t-prev);cpu.push(performance.now()-s);slow.push(isSlow)}prev=t}while(performance.now()-start<3500);return {intervals,cpu,slow,wall:performance.now()-start,sim:time-initial,hp:mobs[0].hp,finalSlow:mobs[0].slow,cueCount:window.coldCue||0,fault:runtimeFault}}""")
 assert not errors and not perf['fault'],errors
 cold=[t for t,s in zip(perf['intervals'],perf['slow']) if s]
 assert cold and perf['finalSlow']<=0,perf
 a.close()
 return dict(prototype=prototype,rep=rep,hit=hit,perf=perf,coldN=len(cold),coldP50=statistics.median(cold),coldP95=sorted(cold)[math.ceil(.95*len(cold))-1],ratio=perf['sim']/(perf['wall']/1000))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for rep in [1,2]:
  for x in ([False,True] if rep==1 else [True,False]):
   print(json.dumps(run(b,x,rep)),flush=True)
 b.close()
