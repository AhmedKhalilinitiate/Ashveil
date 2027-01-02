"""Matched simulated Vesper rotations: real step/damage/AI, not physical/human tests."""
import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=Path(os.environ['SPEC_BASE'])
CODE="""([k,i,night,seed,react,choice])=>{ sound=false;slots[k]=null;start(k);frame(0);window.rngState=seed;p.vale=true;p.boss=2;p.kills=4;p.l=8;p.skill=24;p.tree=48;p.style=i;if(choice){p.v=3;p.specializations={schema:1,choices:Object.fromEntries(specializationIds[k].map(id=>[id,id===specializationIds[k][i]?choice:0]))}}p.night=night;p.hp=life();p.mp=100;p.flask=3;p.x=cx=0;p.y=cy=1440;world();let v=mobs.find(m=>m.tidekeeper);if(!v)throw Error('Vesper missing');mobs=[v];v.x=0;v.y=1380;v.home={x:0,y:1380};v.hp=v.max=Math.round(v.max*4);v.arrival=0;v.wait=.2;shield=0;shots=[];fx=[];target=v;for(let ix=0;ix<camps.length+12;ix++)respawn[ix]=9999;
 let startHP=p.hp,damageTaken=0,lastHp=p.hp,opened=0,spentL=0,casts=0,lastReady=techniqueReady,elapsed=0,lastOpen=0,oldHp=v.hp;
 for(let n=0;n<3000&&v.hp>0&&mobs.includes(v);n++){elapsed=n*.02;
  if(react&&v.cast&&v.cast.t<=.18&&v.cast.t>0){let a=v.cast;if(a.breaker){p.x=a.x+62;p.y=a.y+62;}else if(a.inner){p.x=a.x;p.y=a.y;}else {p.x=a.x+70;p.y=a.y+70;}}
  else if(!v.cast&&react){p.x=v.x;p.y=v.y+72;}
  if(p.hp<life()*.4&&p.flask>0&&cd[0]<=0)act(0);
  if(v.openUntil>time&&v.openUntil!==lastOpen){opened++;lastOpen=v.openUntil;}
  let opening=v.openUntil>time,wasTechnique=!!queued?.technique;
  if(!queued&&dash<=0&&swing<.17){if(!react||opening||v.cast==null){castTechnique();if(queued?.technique)casts++;}if(!queued)act(3);}
  let hp=v.hp;step(.02);if(opening&&v.openUntil===0&&wasTechnique&&v.hp<hp)spentL++;
  if(p.hp<lastHp)damageTaken+=lastHp-p.hp;lastHp=p.hp;
 }
 return {cleared:v.hp<=0,elapsed,hp:p.hp,enemy:v.hp,damageTaken,opened,spentL,casts,mana:p.mp};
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
        page.goto((folder/name).resolve().as_uri()+('?classic=1' if mode=='classic' else ''));pair.append(page.evaluate(CODE,[k,i,night,seed,react,choice]));assert not errs,errs;page.close()
       rows.append(dict(mode=mode,k=k,style=i,night=night,seed=seed,react=react,base=pair[0],neutral=pair[1],focus=pair[2],area=pair[3]))
    print('PASS',mode,k,i,flush=True)
 b.close()
 Path('/tmp/spec-pressure-results.json').write_text(json.dumps(rows,indent=2))
 print('by class',{k:{key:sum(x[key]['cleared'] for x in rows if x['k']==k) for key in ['base','neutral','focus','area']} for k in [0,1]},flush=True)
 print('lost/gained',{key:[sum(x['base']['cleared'] and not x[key]['cleared'] for x in rows),sum(not x['base']['cleared'] and x[key]['cleared'] for x in rows)] for key in ['focus','area']},flush=True)
 print('matched quartets',len(rows),'clear counts',{key:sum(x[key]['cleared'] for x in rows) for key in ['base','neutral','focus','area']},flush=True)
 assert all(x['base']==x['neutral'] for x in rows), 'Neutral changed'
