"""Use deterministic drops and simulation time. Exercise actual file import and save/reload."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'))
 for k in [0,1]:
  a=b.new_page(viewport=dict(width=390,height=844),has_touch=True)
  errs=[];a.on('pageerror',lambda e:errs.append(str(e)))
  a.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.6')
  a.goto(Path('index.html').resolve().as_uri()+'?classic=1')
  js=a.evaluate
  js(f'start({k})')
  js("""()=>{
   sound=false;world=()=>{};p.vale=true;p.kills=5;p.floorLoot=[]
   window.tick=n=>{for(let i=0;i<n;i++)step(.02)}
   window.drop=(x,elite=false,boss=false,minTier=0)=>scatter({x,y:0,elite},boss,.9,minTier)
   drop(10);drop(20,true);drop(30,false,true);drop(40,false,false,3);drop(50,false,false,4)
   p.floorLoot.push({x:60,y:0,zone:0,a:[0,1,3,0]})
   tick(500);drop(70,false,false,2);draw()
  }""")
  assert js('p.floorLoot.length===7&&p.floorLoot.filter(d=>d.seconds).length===2')
  assert js('Math.abs(p.floorLoot[0].seconds-20)<.001')
  js('lost();expireDrops(31)')
  assert js('p.floorLoot.length===7&&panel.textContent.includes("Protected")')
  raw=js('resume();encode(snapshot())')
  a.close()
  a=b.new_page()
  a.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.6')
  a.goto(Path('index.html').resolve().as_uri()+'?classic=1')
  a.on('pageerror',lambda e:errs.append(str(e)))
  a.set_input_files('#file',dict(name='progress.json',mimeType='application/json',buffer=raw.encode()))
  a.wait_for_function('!!p&&live',polling=50,timeout=4000)
  js=a.evaluate
  js('world=()=>{};window.tick=n=>{for(let i=0;i<n;i++)step(.02)};tick(999);draw()')
  assert js('p.floorLoot.length===7&&tagsOnFloor.some(t=>t.d.x===10)')
  assert js('tick(1);p.floorLoot.length===6&&!tagsOnFloor.some(t=>t.d.x===10)')
  assert js('p.floorLoot.some(d=>d.x===70)&&save()')
  a.reload()
  js(f'start({k});world=()=>{{}};for(let i=0;i<500;i++)step(.02)')
  assert js('p.floorLoot.map(d=>d.x).join()==="20,30,40,50,60"&&p.gold===0')
  assert js('scatter({x:58,y:6});take(p.floorLoot.at(-1));expireDrops(60);p.pack.length===1')
  assert js('p.floorLoot=Array.from({length:150},()=>({x:0,y:0,a:[0,2,1,1],zone:0}));scatter(p);p.floorLoot.length===150&&p.floorLoot.every(d=>d.x===0&&!d.seconds)')
  assert js("""()=>{for(let bad of [-1,0,31,'5',null]){
    let d=JSON.parse(encode(p));d.floorLoot[0].seconds=bad
    try{decode(JSON.stringify(d));return false}catch{}
   }return true}""")
  assert not errs,errs
  print('PASS drop clock, protected loot, pause, import and reload',k,flush=True)
  a.close()
 b.close()
