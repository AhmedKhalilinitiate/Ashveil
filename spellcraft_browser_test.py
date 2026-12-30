"""Phase 4 actual-browser test; synthetic saves only."""
import os,json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=["--enable-unsafe-swiftshader"])
 old=b.new_page()
 old.add_init_script("window.requestAnimationFrame=()=>{};Math.random=()=>.99")
 old.goto(Path(sys.argv[1]).resolve().as_uri())
 fixtures=[]
 for k in [0,1]:
  fixtures.append(old.evaluate("""k=>{start(k);p.l=7;p.dawns=1;p.light=2;p.archive={v:1,stage:'complete',clears:1,shortcut:true};p.room=p.fallen=0;p.origin=null;p.x=p.y=0;p.vale=true;p.gear=[3,2,1];p.pack=[[0,3,10,0],[0,3,10,0],[1,4,9,1]];p.gold=250;p.hp=life();p.floorLoot=[{x:0,y:0,zone:7,a:[1,2,6,0]}];save();return encode(snapshot())}""",k))
 old.close()
 a=b.new_page(viewport={"width":844,"height":390},has_touch=True)
 a.add_init_script("window.requestAnimationFrame=()=>{};Math.random=()=>.99")
 a.on("dialog",lambda d:d.accept())
 errors=[];a.on("pageerror",lambda e:errors.append(e.stack))
 a.goto(Path("index.html").resolve().as_uri())
 js=a.evaluate
 for k,raw in enumerate(fixtures):
  a.set_input_files("#file",dict(name="archive-before.json",mimeType="application/json",buffer=raw.encode()))
  a.wait_for_function("!busy")
  assert js("JSON.parse(encode(snapshot()))")==json.loads(raw)
  js("craftMenu()")
  a.get_by_text("Salvage spare equipment",exact=True).wait_for()
  assert js("craftAtSanctuary()&&!p.craft")
  before=js("p.pack.map(a=>worth(a))")
  a.get_by_role("button",name="Legendary "+("Staff" if k else "Blade")+" of Precision +3 shards").first.tap()
  a.get_by_role("button",name="Legendary "+("Staff" if k else "Blade")+" of Precision +3 shards").first.tap()
  assert js("p.craft.shards===6&&p.pack.length===1&&p.pack[0][1]===4&&p.gold===250")
  relic="Frost Lens" if k else "Sunsteel Edge"
  a.get_by_role("button",name=relic,exact=False).first.tap()
  assert js("p.craft.shards===0&&p.gold===150&&relicBound()&&p.pack.length===1")
  js("carveStyleRelic(0);salvageAt(0)")
  assert js("p.craft.shards===0&&p.gold===150&&p.pack.length===1")
  js("armory()");a.get_by_text("Bound relic · "+relic,exact=False).first.wait_for();js("inventory()")
  a.get_by_role("button",name="Seal Forge · Salvage and bind").tap()
  a.get_by_role("button",name="Still Water",exact=False).first.tap()
  a.get_by_role("button",name="Wellspring",exact=False).first.tap()
  assert js("p.light===0&&p.craft.branches[0]===1")
  js("p.x=350;craftBranch(2)");assert js("p.craft.branches[0]===1")
  js("p.x=0;craftMenu()")
  # Both the UI and the actual combat function, all paths/branches.
  results=js("""()=>{const out=[]
     p.rune=2;p.night=false;p.charm=0;p.worn=[null,null,null];p.tree=0;p.skill=0;p.style=0
     for(let i=0;i<3;i++)for(let j=0;j<3;j++){
      p.light=i;p.craft=CraftRules.selectBranch(p.craft,p.k,i,j);let stats=currentSpell()
      resume();p.hp=life()*.4;p.mp=100;craftWardUntil=0;cd=[0,0,0,0];dash=swing=0;queued=null;mobs=[]
      spawn(55,0,2,1);let m=mobs[0];m.arrival=0;m.hp=m.max=10000
      p.x=p.y=0;let hp=p.hp,power0=power()
      act(2);strike();let expected=M.round(power0*2.3*stats.damage)
      if(Math.abs(p.hp-hp-life()*stats.heal)>1e-6||10000-m.hp!==expected||Math.abs(p.mp-(100-15-stats.cost+stats.refund))>1e-6)throw Error('spell '+i+j+' '+[p.hp,hp,10000-m.hp,expected,p.mp])
      out.push([i,j,10000-m.hp,p.hp-hp,p.mp])
      if(stats.ward){let h=p.hp;injury(100);if(h-p.hp!==80)throw Error('ward');craftWardUntil=0}
      // Empty area never refunds or heals.
      p.hp=life()*.4;p.mp=100;cd=[0,0,0,0];dash=swing=0;queued=null;mobs=[];act(2);strike()
      if(Math.abs(p.hp-life()*.4)>1e-6||p.mp!==100-15-stats.cost)throw Error('empty cast reward')
     }
     return out}""")
  assert len(results)==9
  # Verify relic mechanics in actual attack / projectile / damage hooks.
  js("""()=>{p.craft.forged=(1<<CraftRules.RELICS[p.k].length)-1;p.t=[0,0,0];p.worn=[null,null,null];p.skill=p.trials=0;p.charm=0;p.rune=2;p.tree=0;p.night=false
    function clear(){resume();p.x=p.y=0;heading=face=0;p.hp=life();p.mp=100;cd=[0,0,0,0];dash=swing=0;queued=null;shots=[];mobs=[];combo=0;craftWardUntil=0}
    if(!p.k){p.style=0;clear();spawn(40,0,2,1);let m=mobs[0];m.arrival=0;m.hp=10000;act(3);strike();if(10000-m.hp!==M.round(power()*1.08))throw Error('longsword relic')
      p.style=1;clear();act(3);if(Math.abs(cd[3]-.34*.92)>1e-9)throw Error('twin relic')
      p.style=2;clear();let h=p.hp;injury(100,{x:60,y:0});if(h-p.hp!==60)throw Error('guard relic')
      p.style=3;clear();combo=2;act(3);if(Math.abs(cd[3]-(.36+.55))>1e-9)throw Error('pistol relic')
    }else{p.style=0;clear();launch(0,false);if(Math.abs(shots[0].scale-1.08)>1e-9)throw Error('staff relic')
      p.style=1;clear();combo=3;launch(0,false);if(shots[0].mana!==12)throw Error('wand relic')
      p.style=2;clear();if(range()!==420)throw Error('lance relic')
    }}""")
  # Rare and Unique armor changes are real mesh geometry, not only recoloring.
  geo=js("""()=>{mobs=[];p.style=0;low=false;p.craft.forged=0;const v=[]
    for(let tier of [0,2,4]){p.worn[1]=tier?[1,tier,8,0]:null;draw();v.push(engine.rig().geometry.attributes.position.count)}
    p.craft.forged=1;draw();let bound=engine.rig().geometry.attributes.position.count
    low=true;draw();low=false;draw();return [...v,bound]}""")
  assert geo[0]<geo[1]<geo[2]<geo[3],geo
  # Transaction failure: no equipped item consumption and no resource change.
  js("""()=>{resume();p.x=p.y=0;p.pack=[[0,3,8,0]];p.craft.shards=0;save()
    let real=save,calls=0;save=()=>++calls===1;let kept=p.pack.length
    craftCommit(()=>{p.pack.splice(0,1);p.craft.shards=3;return true})
    save=real;if(p.pack.length!==kept||p.craft.shards!==0)throw Error('rollback') }""")
  js("p.craft.forged=1;p.craft.branches=[1,2,1];p.craft.shards=4;p.light=0;save()")
  exported=js("encode(snapshot())")
  c=b.new_context(viewport={"width":390,"height":844},has_touch=True);f=c.new_page()
  f.add_init_script("window.requestAnimationFrame=()=>{}");f.on("dialog",lambda d:d.accept());f.on("pageerror",lambda e:errors.append(e.stack))
  f.goto(Path("index.html").resolve().as_uri())
  f.set_input_files("#file",dict(name="craft.json",mimeType="application/json",buffer=exported.encode()));f.wait_for_function("!busy")
  assert f.evaluate("JSON.parse(encode(snapshot()))")==json.loads(exported)
  f.reload();assert f.evaluate("k=>slots[k]",k)==json.loads(exported);c.close()
  assert js("""()=>{let q=JSON.parse(encode(snapshot()));q.archive.shortcut=false;try{decode(JSON.stringify(q));return false}catch{return true}}""")
  print('PASS class',k,'nine spells; relics; salvage; transaction failure; old/new save import; armor geometry',geo,'spell damage/heal/mana',results,flush=True)
 assert not errors,errors
 b.close()
