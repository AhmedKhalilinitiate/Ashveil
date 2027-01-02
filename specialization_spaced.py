"""Matched simulated Vesper rotations: real step/damage/AI, not physical/human tests."""
import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=Path(os.environ['SPEC_BASE'])
PACK="""([k,i,night,seed,react,choice])=>{
 sound=false;slots[k]=null;start(k);frame(0);window.rngState=seed;
 p.vale=true;p.boss=2;p.kills=4;p.l=8;p.skill=24;p.tree=48;p.style=0;p.night=night;p.hp=life();p.mp=100;p.flask=3;p.x=cx=700;p.y=cy=700;
 if(choice){p.v=3;p.specializations={schema:1,choices:Object.fromEntries(specializationIds[k].map(id=>[id,id===specializationIds[k][0]?choice:0]))}}
 mobs=[];shots=[];fx=[];shield=0;for(let ix=0;ix<camps.length+12;ix++)respawn[ix]=9999;
 for(let i=0;i<4;i++){let a=i*Math.PI/2,x=k?[770,840,840,905][i]:700+87*Math.cos(a),y=k?[700,790,610,700][i]:700+87*Math.sin(a);spawn(x,y,k?3:5,100+i);let m=mobs.at(-1);m.hp=m.max=240;m.arrival=0;m.wait=.4+i*.19;m.home={x,y}}
 const pack=mobs.slice();let casts=0,damageTaken=0,lastHp=p.hp,elapsed=0;
 for(let n=0;n<3000&&pack.some(m=>m.hp>0&&mobs.includes(m))&&live;n++){elapsed=n*.02;let v=pack.filter(m=>m.hp>0&&mobs.includes(m)).sort((a,b)=>dist(a)-dist(b))[0];if(!v)break;target=v;
 if(react&&v.cast&&v.cast.t<=.18&&v.cast.t>0){let a=v.cast;if(Number.isFinite(a.x)&&Number.isFinite(a.y)){p.x=a.x+74;p.y=a.y+74}}
 if(p.hp<life()*.4&&p.flask>0&&cd[0]<=0)act(0);
 if(!queued&&dash<=0&&swing<.17){castTechnique();if(queued?.technique)casts++;if(!queued)act(3)}
 step(.02);if(p.hp<lastHp)damageTaken+=lastHp-p.hp;lastHp=p.hp}
 return {cleared:pack.every(m=>m.hp<=0),elapsed,hp:p.hp,enemy:pack.reduce((a,m)=>a+Math.max(0,m.hp),0),damageTaken,casts,mana:p.mp};
}"""
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for mode in ['webgl','classic']:
  name='index.html' if mode=='webgl' else 'knight.html'
  for k in range(2):
   for i in [0]:
    for night in [False,True]:
     for seed in [71,131,257]:
      for react in [False,True]:
       pair=[]
       for folder,choice in [(BASE,0),(Path.cwd(),0),(Path.cwd(),1),(Path.cwd(),2)]:
        page=b.new_page(viewport={'width':960,'height':600} if mode=='webgl' else {'width':390,'height':844},has_touch=True)
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.add_init_script(f'window.requestAnimationFrame=()=>0;window.rngState={seed};Math.random=()=>((window.rngState=(Math.imul(1664525,window.rngState)+1013904223)>>>0)/4294967296)')
        page.goto((folder/name).resolve().as_uri()+('?classic=1' if mode=='classic' else ''));pair.append(page.evaluate(PACK,[k,i,night,seed,react,choice]));assert not errs,errs;page.close()
       rows.append(dict(mode=mode,k=k,style=i,night=night,seed=seed,react=react,base=pair[0],neutral=pair[1],focus=pair[2],area=pair[3]))
    print('PASS',mode,k,i,flush=True)
 b.close()
 Path('/tmp/spec-spaced-results.json').write_text(json.dumps(rows,indent=2))
 print('by class',{k:{key:sum(x[key]['cleared'] for x in rows if x['k']==k) for key in ['base','neutral','focus','area']} for k in [0,1]},flush=True)
 print('lost/gained',{key:[sum(x['base']['cleared'] and not x[key]['cleared'] for x in rows),sum(not x['base']['cleared'] and x[key]['cleared'] for x in rows)] for key in ['focus','area']},flush=True)
 print('mana/time means',{key:[round(sum(x[key]['mana'] for x in rows)/len(rows),2),round(sum(x[key]['elapsed'] for x in rows)/len(rows),2)] for key in ['base','neutral','focus','area']},flush=True)
 print('matched quartets',len(rows),'clear counts',{key:sum(x[key]['cleared'] for x in rows) for key in ['base','neutral','focus','area']},flush=True)
 assert all(x['base']==x['neutral'] for x in rows), 'Neutral changed'
