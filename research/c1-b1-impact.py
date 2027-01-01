from pathlib import Path
import sys,os,hashlib,json
sys.path.insert(0,str(Path.cwd()/"p1-journey"))
from browser_test import attach, sync_playwright
# Independent fixtures: compare actual shot collision and damage, not launch metadata.
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=['--enable-unsafe-swiftshader','--no-sandbox'])
 results=[]
 for name,k,classic in [('index.html',0,False),('index.html',1,False),('index.html',0,True),('index.html',1,True),('knight.html',0,True)]:
  a=b.new_page(viewport={'width':840,'height':650},has_touch=classic)
  errs=[];a.on('pageerror',lambda e:errs.append(str(e)))
  attach(a,name,classic)
  if name=='index.html': a.evaluate(f'start({k})')
  a.evaluate('sound=false;frame(0)')
  assert a.evaluate('!!view3()')== (not classic)
  measured=a.evaluate("""()=>{
   function setup(bound,style,night,boss){
    live=true;runtimeFault=false;time=10;clearCombat();p.x=cx=-100;p.y=cy=-80;p.vale=true;p.room=0;duel=null;
    p.style=style;p.night=night;p.hp=life();p.mp=60;p.kills=10;p.boss=1;
    p.bell=bound?{v:1,accepted:true,found:127,bound:true,tracking:false}:undefined;
    mobs=[];shots=[];fx=[];cd=[0,0,0,0];queued=null;swing=0;dash=0;combo=0;target=focus=null;
    spawn(-185,-80,boss?4:5,boss?'king':0);
    let m=mobs[0];m.arrival=0;m.hp=m.max=10000;m.wait=9;m.guard=0;m.cast=null;
    return m
   }
   function dodge(m){evade={x:p.x,y:p.y,time};dodgeTest(m,[{x:p.x,y:p.y,r:40}]);if(!riposte)throw Error('no riposte')}
   let out=[];
   for(let style=0;style<arsenals[p.k].length;style++)for(let night of [false,true])for(let boss of [false,true]){
    function test(bound,attack){
      let m=setup(bound,style,night,boss);dodge(m);
      if((Resonance.anchor()===m)!==bound)throw Error('mark gate');
      let mana=p.mp;act(attack);if(!queued)throw Error('rejected');strike();
      let count=shots.length;
      // advance actual projectiles through collision, projectiles() calls real hit()
      for(let tick=0;tick<80&&shots.length;tick++){time+=.02;projectiles(.02)}
      let d=10000-m.hp;
      if(!(d>0))throw Error('no actual collision '+JSON.stringify({style,night,boss,bound,attack,count}));
      return {d,mp:mana-p.mp,cd:cd[attack],count}
    }
    let counter=test(false,3),afterCounter=test(true,3),spell=test(false,2),afterSpell=test(true,2)
    if(JSON.stringify(counter)!==JSON.stringify(afterCounter)||afterSpell.d<=spell.d||afterSpell.mp!==spell.mp||afterSpell.cd!==spell.cd)throw Error(JSON.stringify({style,night,boss,counter,afterCounter,spell,afterSpell}))
    out.push({style,night,boss,counter:counter.d,projectiles:counter.count,unboundSpell:spell.d,boundSpell:afterSpell.d})
   }
   let m=setup(true,0,false,false);dodge(m);if(Resonance.anchor()!==m)throw Error('no mark');
   time=13.9;BellJournal.perfect(m);if(Resonance.anchor()!==m)throw Error('early expiry');
   time=14.001;if(Resonance.anchor())throw Error('refresh or late expiry');
   let negatives=[];
   for(let context of ['unbound','dead','arriving','foreign','far','blocked','duel','wild','crypt']){
    m=setup(true,0,false,false);
    if(context==='unbound')p.bell=undefined;
    if(context==='dead')m.hp=0;
    if(context==='arriving')m.arrival=2;
    if(context==='foreign')mobs=[];
    if(context==='far')m.x=-700;
    if(context==='blocked'){p.x=-100;p.y=-148;m.x=-230;m.y=-148;if(!obstruction(p,m))throw Error('bad fixture')}
    if(context==='duel')duel={n:1};
    if(context==='wild')p.vale=false;
    if(context==='crypt')p.room=1;
    BellJournal.perfect(m);
    // reset domain/visibility to prove no hidden mark was set, retaining original mob.
    p.vale=true;p.room=0;duel=null;m.hp=10000;m.arrival=0;p.x=-100;p.y=-80;m.x=-185;m.y=-80;mobs=[m];
    if(Resonance.anchor())throw Error('negative marked '+context)
    negatives.push(context)
   }
   return {out,negatives}
  }""")
  assert not errs,errs
  results.append({'page':name,'k':k,'classic':classic,**measured})
  print(json.dumps(results[-1]),flush=True)
  a.close()
 b.close()
 assert sum(len(r['out']) for r in results)==72
 print('PASS 72 matched real-hit cases incl',sum(x['projectiles']>0 for r in results for x in r['out']),'ranged projectile cases; 45 negative gates and 5 expiry cases')
