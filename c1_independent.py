"""Independent same-run fixed-quality comparison on exact pages. Test copies only."""
import os,sys,json,statistics
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('c1-artifacts');out.mkdir(exist_ok=True)
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--enable-unsafe-swiftshader','--no-sandbox'])
 for mode,w,h in [('webgl',844,540)]:
  for rep,k in [(0,0),(0,1),(1,0),(1,1),(2,0),(2,1)]:
   for tag,path in ([('base',sys.argv[1]),('candidate','index.html')] if rep%2==0 else [('candidate','index.html'),('base',sys.argv[1])]):
    a=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=mode=='classic',reduced_motion='reduce')
    errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
    a.add_init_script("window.realRAF=requestAnimationFrame.bind(window);window.requestAnimationFrame=()=>0;window.rseed=712;Math.random=()=>((window.rseed=(Math.imul(window.rseed,1664525)+1013904223)>>>0)/4294967296)")
    a.goto(Path(path).resolve().as_uri())
    a.evaluate("""k=>{if(!p||p.k!==k)start(k);sound=false;time=5;frame(0);p.x=cx=-110;p.y=cy=-97;shield=5;heading=face=Math.PI;world=()=>{};mobs=[];spawn(-205,-97,5,0);let m=mobs[0];m.arrival=0;m.home={x:m.x,y:m.y};m.wait=m.leapWait=0;document.querySelector('#starting')?.setAttribute('hidden','');if(view3())engine.economy();foe(m,.02);draw();hudText()}""",k)
    tell=a.evaluate("""()=>({cast:JSON.stringify(mobs[0].cast),reduced,renderer:!!view3(),runtimeFault,quality:view3()?engine.quality():'Classic',metric:view3()?engine.metrics():null})""")
    assert tell['renderer']==(mode=='webgl') and tell['reduced'] and tell['cast'] not in (None,'null') and not tell['runtimeFault'],tell
    a.screenshot(path=str(out/f'{mode}-{k}-{rep}-{tag}-tell.png'))
    assert a.evaluate("!enemyRecoil(mobs[0])")
    a.evaluate("mobs[0].cast=null;mobs[0].wait=9;mobs[0].x=-185;mobs[0].hp=mobs[0].max=500;cd[3]=0;queued=null;swing=0;target=focus=mobs[0]")
    if mode=='webgl': a.keyboard.down('j')
    else: a.locator('#actions button').nth(3).tap()
    a.evaluate('step(.02);draw()')
    if mode=='webgl':a.keyboard.up('j')
    else:a.evaluate('keys={};held={}')
    for i in range(45):
     if a.evaluate('mobs[0].hp<500'):break
     a.evaluate('step(.02)')
    state=a.evaluate("()=>({hp:mobs[0].hp,x:p.x,y:p.y,mp:p.mp,kills:p.kills,xp:p.xp,mode:!!view3(),runtimeFault})")
    assert state['hp']<500 and not state['runtimeFault'] and not errors,state
    a.evaluate("draw();hudText()")
    a.screenshot(path=str(out/f'{mode}-{k}-{rep}-{tag}-attack.png'))
    profile=a.evaluate("""async()=>{let ts=[],cpu=[],metrics=[],old;for(let i=0;i<14;i++){const t=await new Promise(resolve=>realRAF(resolve));let c0=performance.now();draw();let cm=performance.now()-c0;if(i>=2){ts.push(t-old);cpu.push(cm);metrics.push(view3()?engine.metrics():{pixelRatio:c.width/W})}old=t}const stat=a=>{a.sort((x,y)=>x-y);return [a[Math.floor(a.length/2)],a[Math.ceil(a.length*.95)-1]].map(v=>+v.toFixed(2))};return {frame:stat(ts),submit:stat(cpu),metrics,quality:view3()?engine.quality():'Classic'}}""")
    assert not errors,errors
    result=dict(mode=mode,hero=k,repeat=rep,version=tag,tell=tell,state=state,profile=profile)
    results.append(result);print(json.dumps(result),flush=True);a.close()
 b.close()
for i in range(0,len(results),2):
 old,new=sorted(results[i:i+2],key=lambda x:x['version'])
 assert old['state']==new['state'],(old['state'],new['state'])
 assert old['tell']['cast']==new['tell']['cast']
 ratios=lambda x:sorted(set(q['pixelRatio'] for q in x['profile']['metrics']))
 assert len(ratios(old))==len(ratios(new))==1 and ratios(old)==ratios(new),(ratios(old),ratios(new))
 if new['mode']=='webgl':
  assert max(q['triangles'] for q in new['profile']['metrics'])<=max(q['triangles'] for q in old['profile']['metrics'])+150
 print('MATCHED',new['mode'],new['hero'],new['repeat'],ratios(new),old['profile']['frame'],new['profile']['frame'],flush=True)
(out/'results.json').write_text(json.dumps(results,indent=2))
