import assert from 'node:assert/strict'
import {drawBriarWolf} from './briar-wolf.mjs'
const poses=[{arc:0,coil:0,rest:0,hit:0,fall:0,swing:0},{arc:0,coil:1,rest:0,hit:0,fall:0,swing:0},{arc:1,coil:0,rest:0,hit:0,fall:0,swing:1},{arc:0,coil:0,rest:1,hit:1,fall:0,swing:0},{arc:0,coil:0,rest:0,hit:0,fall:1,swing:0}]
for(let reduced of [false,true])for(let elite of [false,true]){
 const states=poses.map(pose=>{
  const commands=[];
  const check=v=>assert(v.length===3&&v.every(Number.isFinite))
  drawBriarWolf({limb(a,b,r,s,c,f=1){check(a);check(b);check(c);assert(r>=0&&s>=0&&f>0);commands.push([a,b,r,s,c,f])},poly(v,c,s=1){v.forEach(check);check(c);assert(s>0);commands.push([v,c,s])},pose:Object.freeze(pose),run:.55,stride:1.2,rise:0,time:5,elite,reduced})
  assert(commands.length<190);return JSON.stringify(commands)
 })
 assert.equal(new Set(states).size,states.length)
}
console.log('Briar asset: finite geometry, five distinct poses, Full/Reduced and elite palettes')
