"""Matched browser workload. Report CPU submission and screenshot-synchronized wall times separately."""
import json,os,time,statistics,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('evidence/froststep');out.mkdir(exist_ok=True,parents=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 data={}
 for mode,w,h,src in [('classic',390,844,'index.html'),('webgl',844,540,'index.html')]:
  for version,path in [('before',sys.argv[1]),('after',src)]:
   if os.getenv('ONLY') and version!=os.environ['ONLY']:continue
   a=b.new_page(viewport=dict(width=w,height=h),has_touch=True,device_scale_factor=1)
   a.add_init_script('window.requestAnimationFrame=()=>0;let seedLane=410; Math.random=()=>((seedLane=seedLane*16807%2147483647)/2147483647)')
   a.goto(Path(path).resolve().as_uri()+'?hero=frostweaver'+('&classic=1' if mode=='classic' else ''))
   a.wait_for_function('Array.from([ground,sprites]).every(x=>x.complete)',polling=50)
   a.evaluate("""()=>{sound=false;p.style=2;paintActions();document.querySelector('#starting')?.setAttribute('hidden','');world();time=5;shield=0;notice.textContent='';p.x=cx=-118;p.y=cy=-30;heading=face=-2.35;
   for(let e of mobs)e.arrival=0;
   let wolf=focus=mobs.find(e=>e.id===0);wolf.leapWait=0;foe(wolf,.02);
   if(!wolf.cast?.leap)throw Error('no cast');
   wolf.cast.t=.42;huntLaunch(wolf,wolf.cast);hudText();draw();hudText()}""")
   assert a.evaluate('!!view3()')==(mode=='webgl')
   if version=='after':assert a.evaluate('!!FrostStep.landing()&&firstHunt().hint.includes("diamond")')
   a.screenshot(path=str(out/f'{mode}-{version}.jpg'),quality=92)
   cpu=[];wall=[]
   for i in range(4):
    start=time.perf_counter()
    batch=a.evaluate("""()=>{let ts=[];for(let j=0;j<5;j++){let s=performance.now();time+=.016;draw();ts.push(performance.now()-s)}return ts}""")
    a.screenshot(clip=dict(x=w//2,y=h//2,width=2,height=2))
    if i:cpu+=batch;wall.append(1000*(time.perf_counter()-start)/5)
   data[mode+'-'+version]={'width':w,'height':h,'canvas':a.evaluate('[c.width,c.height,depth.width,depth.height]'),'browser':b.version,'draw_ms_median':round(statistics.median(cpu),2),'draw_ms_max':round(max(cpu),2),'ms_per_frame_in_5_frame_batches_including_readback':[round(n,2) for n in wall]}
   print(mode,version,data[mode+'-'+version],flush=True)
   a.close()
 (out/('profile'+os.getenv('ONLY','')+'.json')).write_text(json.dumps(data,indent=2)+'\n')
