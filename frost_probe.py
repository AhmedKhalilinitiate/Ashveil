"""Replay the production controller with one variable changed per run, without persisting any heroes."""
from pathlib import Path
import json,os,re
from playwright.sync_api import sync_playwright
from statistics import median
src=Path('economy_pacing_audit.py').read_text()
init=src.split('a.add_init_script("')[1].split('")')[0]
route=src.split('r=a.evaluate("""')[1].split('"""')[0]
assert 'step(.02)' in route
route=route.replace('let orig=injury;', '''
let misses=0,casts=0,launches=0,contacts=0,denied=0,inside=0,frames=0,close=0,blocked=0,events=[],losses=[],released=0,arrivals=[],pending=0,stopped=0,critical=0
let origHit=hit,origAct=act,origLaunch=launch,origStrike=strike
hit=(m,...args)=>{if(args[3])contacts++;return origHit(m,...args)}
launch=(a,b,c)=>{if(!c)launches++;let r=origLaunch(a,b,c)
 if(mode==='velocity'){let s=shots[shots.length-1];s.dx*=1.5;s.dy*=1.5;s.t/=1.5}
 return r}
strike=()=>{if(queued&&!queued.area)released++;origStrike()}
act=i=>{
 let count=combo
 if(i===1&&queued&&!queued.area)pending++
 origAct(i)
 if(i===3&&combo>count){casts++
  if(mode==='recovery')cd[3]=.52
 }
}
let orig=injury;''').replace('({k,style,level,night,seed})','({k,style,level,night,seed,mode})')
route=route.replace('harm+=Math.max(0,hp-p.hp)','''harm+=Math.max(0,hp-p.hp);losses.push([+time.toFixed(2),Math.round(p.x),Math.round(p.y),hp-p.hp,source?.type||0,Math.round(cd[1]*100),Math.round(cd[3]*100),p.kills])''')
route=route.replace('if(p.hp<life()*.44', '''frames++;if(m&&dist(m)<130)close++
 if(m&&dist(m)<range()+45&&obstruction(p,m))blocked++
 if(threat||bz){inside++;if(cd[1]>0)denied++}
 if(p.hp<life()*.44''')
route=route.replace('}finally{injury=orig}', '}finally{injury=orig;hit=origHit;act=origAct;launch=origLaunch;strike=origStrike}')
route=route.replace('return {k,style,weapon:', 'return {mode,casts,launches,contacts,denied,inside,frames,close,blocked,losses,released,pending,k,style,weapon:')
cases={'base':'','range':'arsenals[1][2][2]=330','recovery':'','velocity':'','evade':'','routing':'','spacing':'','retreat':''}
out=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'))
 for mode in os.environ.get('PROBES',','.join(cases)).split(','):
  a=b.new_page(viewport=dict(width=844,height=390))
  a.add_init_script(init)
  a.goto(Path(os.getenv('PAGE','index.html')).resolve().as_uri())
  if cases[mode]:a.evaluate(cases[mode])
  r=route
  if mode=='evade':r=r.replace('m.cast.t<.17','m.cast.t<.205').replace('m.bolt.t<.17','m.bolt.t<.205')
  if mode=='routing':r=r.replace('!(m.arrival>0)).sort','!(m.arrival>0)&&!obstruction(p,m)).sort')
  if mode=='spacing':r=r.replace('dist(m)<230','dist(m)<196')
  if mode=='retreat':r=r.replace('vx=vy=0;face=atan2(p.y-z.y,p.x-z.x)','vx=vy=0;face=atan2(p.y-m.y,p.x-m.x)')
  for k,style in ([(0,s) for s in range(4)]+[(1,s) for s in range(3)] if mode=="base" and not os.getenv("LANCE") else [(1,2)]):
   rows=[]
   for seed in map(int,os.getenv('SEEDS','13,71,101,211,307').split(',')):
    row=a.evaluate(r,dict(k=k,style=style,level=int(os.getenv('LEVEL','1')),night=True,seed=seed,mode=mode))
    assert not row['fault']
    rows.append(row);out.append(row)
   print(mode,rows[0]['weapon'],[int(x['seconds']) for x in rows],*[round(median(x[key] for x in rows),1) for key in ['kills','casts','released','contacts','evades','harm','blocked']],flush=True)
  a.close()
Path(os.getenv('OUT','probe.json')).write_text(json.dumps(out,indent=1))
