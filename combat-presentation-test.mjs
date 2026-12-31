import assert from 'node:assert/strict'
import {profileKey,profile,motion} from './combat-presentation.mjs'
let keys=[];
for(let k of [0,1])for(let style=0;style<(k?3:4);style++){
 let key=profileKey(k,style);keys.push(key);let p=profile(key)
 assert(p.color&&p.core&&p.sound.length===2&&p.sound.reduce((n,l)=>n+l[3],0)<=.38)
 for(let l of [...p.sound,p.wind])if(Array.isArray(l))assert(l.every(Number.isFinite))
 const idle=motion({phase:1,force:0,slash:0},k,style)
 assert(Object.values(idle).every(v=>v===0))
 const contact=motion({phase:1-.23/.36,force:1,slash:-1},k,style)
 assert(Object.values(contact).every(Number.isFinite)&&contact.weight>0&&contact.reach>0)
}
assert.equal(new Set(keys).size,7);assert.equal(new Set(keys.map(k=>JSON.stringify(profile(k).sound))).size,7)
assert.equal(profileKey(0,0,true),'fire');assert.equal(profileKey(1,0,true),'ice')
console.log('Seven distinct bounded impact/pose profiles and area variants')
