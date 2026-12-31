"""Actual browser reward function contract and exact save encoding before/after."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 pair=[]
 for path in [sys.argv[1],'index.html']:
  a=b.new_page(viewport={'width':844,'height':390})
  a.add_init_script("window.requestAnimationFrame=()=>{};Math.random=()=>.5")
  a.goto(Path(path).resolve().as_uri())
  r=a.evaluate("""()=>{
   let cases=[],saves=[];
   for(let k of [0,1]){
    save=()=>true;slots[k]=fresh(k);start(k);sound=false;p.l=20;p.xp=123;p.gold=456;p.t=[6,6,7];p.gear=[3,2,2];p.worn=[[0,2,3,1],[1,1,2,0],null];p.hp=life();p.night=true;p.skill=25;
    saves.push(encode(p));
    for(let lv of [1,5,6,10,20,25])for(let mode of [false,true])for(let kind of ['surface','surface-elite','boss','dungeon','legacy','on-level']){
     slots[k]=fresh(k);start(k);sound=false;time=0;p.l=lv;p.xp=0;p.gold=0;p.kills=0;p.skill=0;p.rest=0;p.night=mode;p.vale=kind!=='legacy';p.room=kind==='dungeon'?1:0;p.hp=life();chain=streak=0;
     let boss=kind==='boss',m={x:200,y:0,id:12,type:boss?4:5,level:kind==='on-level'?lv:0,elite:kind==='surface-elite'};
     reward(m,boss);let earned=p.xp;for(let l=lv;l<p.l;l++)earned+=50+20*l;
     cases.push({k,lv,mode,kind,xp:earned,gold:p.gold,kills:p.kills,need:need(),end:p.l})
    }
   }return {cases,saves};
  }""")
  pair.append(r);a.close()
 old,new=pair
 assert old['saves']==new['saves'],'Existing encoded hero changed due to reward rule'
 assert len(old['cases'])==len(new['cases'])==144
 for a,z in zip(old['cases'],new['cases']):
  assert all(a[k]==z[k] for k in ['k','lv','mode','kind','kills']), (a,z)
  eligible=a['kind'] in ['surface','surface-elite'] and a['lv']>(9 if a['mode'] else 5)
  if not eligible:assert a==z,(a,z)
  else:
   gap=max(0,a['lv']-(9 if a['mode'] else 5));factor=max(.24,1/(1+.45*gap));goldfactor=max(.5,1/(1+.13*gap))
   # JavaScript nonnegative Math.round semantics.
   assert z['xp']==max(1,int(a['xp']*factor+.5)) and z['gold']==max(1,int(a['gold']*goldfactor+.5)),(a,z)
 print('REWARD_CONTRACT',len(new['cases']),'actual reward cases; early/elite/boss/dungeon/legacy/on-level unchanged where protected; exact prior encoded heroes preserved both classes',flush=True)
 b.close()
