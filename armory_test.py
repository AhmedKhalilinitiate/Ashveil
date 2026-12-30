"""Exercise the Armory through touch, desktop controls and deterministic encounters."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 a=b.new_page(viewport={'width':390,'height':844},has_touch=True)
 errors=[]
 a.on('pageerror',lambda e:errors.append(e.stack))
 a.add_init_script("window.requestAnimationFrame=()=>{}")
 a.goto(Path('index.html').resolve().as_uri())
 js=a.evaluate
 js("start(0);sound=false;p.gear=[4,3,2];p.worn[0]=[0,4,8,0];menu()")
 a.get_by_text('Armory · Longsword ›',exact=True).tap()
 if os.getenv('SCREENSHOTS'):a.screenshot(path='armphone.jpg')
 a.get_by_text('Ember pistol',exact=True).tap()
 assert js("p.style===3&&p.worn[0][1]===4")
 a.reload()
 js("start(0);sound=false;draw()")
 assert js("gun()&&p.gear[0]===4&&p.worn[0][2]===8")
 assert js("""()=>{
 let legacy=fresh(0);if(decode(JSON.stringify(legacy)).style!==0)return false
 try{decode(JSON.stringify({...fresh(1),style:3}));return false}catch{return true}
 }""")
 a.keyboard.press('b')
 a.get_by_text('Sword and shield',exact=True).tap()
 assert js("""()=>{shield=0;heading=0;p.hp=100;injury(40,{x:99,y:0});injury(40,{x:-99,y:0});return p.hp===34}""")
 js('p.hp=life();draw()')
 a.mouse.move(355,425);a.mouse.down(button='right')
 assert js('move(.08);p.x>3')
 a.mouse.up(button='right')
 assert js('!steering')
 a.keyboard.down('ArrowUp')
 assert js('move(.08);p.y<0')
 a.keyboard.up('ArrowUp')
 print(js("""()=>{
 let stats=[];save=()=>true
 for(let k of [0,1])for(let i=0;i<arsenals[k].length;i++){
 start(k);stylePick(i);p.worn=[null,null,null];p.gear=[0,0,0];p.mp=0
 p.x=p.y=0;heading=face=0;cd=[0,0,0,0]
 for(let x of [73,155,235]){spawn(x,0,2,x);let m=mobs.at(-1);m.arrival=0;m.hp=m.max=1000}
 combo=2;act(3);move(.14);draw()
 if(!view3()||!engine.rig().isSkinnedMesh)throw Error('missing rig')
 for(let j=0;j<32;j++)projectiles(.02)
 let hits=mobs.filter(m=>m.hp<1000).length,expected=!k&&i===3?2:k&&i===2?3:1
 if(hits!==expected)throw Error(stance()[0]+' hit '+hits)
 if(buckler()&&!(mobs[0].stun>time))throw Error('bash')
 if(gun()&&cd[3]<1)throw Error('reload')
 if(k&&i===1&&p.mp!==8)throw Error('mana')
 if(!k&&i===1&&cd[3]>.35)throw Error('speed')
 low=true;draw();low=false
 stats.push([stance()[0],hits])
 }return stats
 }"""))
 assert not errors,errors
 print('PASS seven combat styles, weapon retention, touch, right mouse, keyboard, WebGL and Classic')
