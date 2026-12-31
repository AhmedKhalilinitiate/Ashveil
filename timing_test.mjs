import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
const game=readFileSync('game','utf8'), html=readFileSync('index.html','utf8')
const source=game.slice(game.indexOf('const FRAME_MAX='),game.indexOf('loadSlots();heroSelect()',game.indexOf('const FRAME_MAX=')))
assert(source.includes('function frame(t)'))
assert(html.includes(source), 'generated HTML must contain identical frame function')
const run=(times,initialLast=0)=>new Function('times','last',`
 let live=true,stutter=0,sim=0,steps=0,largest=0,draws=0
 const min=Math.min,max=Math.max
 function step(d){sim+=d;steps++;largest=max(largest,d)}
 function draw(){draws++}
 function requestAnimationFrame(){}
 const document={hidden:false}
 // The legacy frame-only fixture deliberately has no UI. Opt-in diagnostics are disabled.
 const Diagnostics={active:()=>false,fault:()=>{}}
 ${source}
 for(const t of times)frame(t)
 return {sim,steps,largest,draws,frameDropped}
 `)(times,initialLast)
for(const hz of [30,60,90,120,144]){
 const r=run(Array.from({length:hz},(_,i)=>(i+1)*1000/hz))
 assert(Math.abs(r.sim-1)<1e-7);assert(r.largest<=.020000001);assert.equal(r.draws,hz)
 console.log(hz,r)
}
const slow=run([384.4,768.8,1000])
assert(Math.abs(slow.sim-1)<1e-7);assert.equal(slow.frameDropped,0)
const long=run([1000]);assert(Math.abs(long.sim-.5)<1e-7);assert(Math.abs(long.frameDropped-.5)<1e-7)
assert.equal(run([60000],null).sim,0)
console.log('PASS: real frame function clock recovery, bounded stall, resume seed',slow,long)
