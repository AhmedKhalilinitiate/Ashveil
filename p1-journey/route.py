"""Follow a fresh Vale route through the normal step loop with a scripted controller."""
from browser_test import *

SCRIPT = """()=>{
 sound=false
 frame(0)
 let trace=[]
 const home={x:0,y:0}
 function run(point,done,seconds=25){
   for(let i=0;live&&!done()&&i<seconds*50;i++){
     const e=mobs.filter(m=>m.hp>0&&m.arrival<=0&&!obstruction(p,m)).sort((a,b)=>dist(a)-dist(b))[0]
     const goal=typeof point==='number'||point==='king'?mobs.find(m=>m.id===point&&m.hp>0):point
     target=e && dist(e)<155 && !here()?e:goal
     if(e && dist(e)<156 && !here())act(2)
     if(p.hp<life()*.52)act(0)
     step(.02)
   }
   trace.push([Math.round(time*10)/10,point?.x??point,Math.round(p.x),Math.round(p.y),p.kills,p.hunt,p.boss,p.bell?.found,Math.round(p.hp)])
   if(!done()||!live)throw Error(JSON.stringify(trace))
   hudText();draw()
 }
 function hunt(id,done){if(!done())run(id,done)}
 function actAt(op){
   if(!BellJournal.change(op))throw Error(op+JSON.stringify(trace))
   resume()
 }
 for(let i=0;i<55;i++)step(.02)
 hunt(0,()=>!!p.bell)
 if(p.floorLoot.length)take(p.floorLoot[0])
 run(home,()=>here())
 actAt('accept')
 function survey(x,y,op){
   run({x,y},()=>Math.hypot(p.x-x,p.y-y)<120)
   actAt(op)
 }
 hunt(2,()=>!!(p.bell.found&1))
 survey(-991,55,'answer-16-1')
 run(home,()=>here())
 hunt(9,()=>!!(p.bell.found&2))
 survey(1185,-210,'answer-32-0')
 survey(30,660,'answer-64-2')
 run(home,()=>here())
 run({x:0,y:-940},()=>Math.hypot(p.x,p.y+940)<145)
 actAt('listen')
 for(const i of [29,30,32,12,13,14,15,1,3,4,5,6]){
   if(p.hunt>=8||p.bell.found&4)break
   const e=mobs.find(m=>m.id===i&&m.hp>0)
   if(e)hunt(i,()=>e.hp<=0)
 }
 hunt('king',()=>!!(p.bell.found&4))
 run(home,()=>here())
 actAt('bind')
 for(let i=0;i<500;i++)step(.02)
 if(!here()||!p.bell.bound||!live||p.hp<life())throw Error('return failed')
 return trace
}"""
if __name__=='__main__':
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
        for k in (0,1):
            a=b.new_page()
            attach(a,'index.html',True)
            a.evaluate(f'start({k})')
            print('class',k,a.evaluate(SCRIPT),flush=True)
            a.close()
        b.close()
