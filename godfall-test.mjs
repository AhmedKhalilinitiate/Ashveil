import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
const R=new Function(readFileSync('godfall-rules.js','utf8')+';return {BOSSES,ENTRY,freshAbyss,godItem,isGod,readAbyss,attack}')()
let n=(x,m=1e9)=>Number.isSafeInteger(x)&&x>=0&&x<=m
for(let k of [0,1]){
 let a={k,room:0,fallen:0,pack:[],worn:[null,null,null]};R.readAbyss(a,n);assert(!a.abyss)
 a.abyss=R.freshAbyss();
 for(let i=0;i<3;i++){a.room=9+i;a.fallen=0;a.abyss.cleared=i;R.readAbyss(a,n);a.fallen=1;a.abyss.cleared=i+1;R.readAbyss(a,n)}
 a.room=0;a.fallen=0;a.abyss.claimed=true;a.pack=[R.godItem(k)];R.readAbyss(a,n)
 a.pack.push(R.godItem(k));assert.throws(()=>R.readAbyss(a,n));a.pack.pop()
 a.pack[0][2]++;assert.throws(()=>R.readAbyss(a,n))
}
assert(R.BOSSES.every((b,i)=>!i||b.hp>R.BOSSES[i-1].hp&&b.damage>R.BOSSES[i-1].damage&&b.wait<R.BOSSES[i-1].wait))
for(let i=0;i<3;i++)for(let seq=0;seq<6;seq++){
 let a=R.attack(i,seq,100,120,0,-80,false);assert(a.spots.length>0&&a.t>0&&a.spots.every(x=>Number.isFinite(x.x)&&Number.isFinite(x.y)&&x.r>0))
}
assert(R.attack(1,1,100,120,0,-80,false).spots[0].inner>0)
assert.equal(R.attack(2,2,100,120,0,-80,false).spots.length,9)
const cross=R.attack(2,5,100,120,0,-80,false,true);assert.equal(cross.spots.length,9);assert(cross.spots.filter(z=>z.x||z.y).every(z=>Math.abs(z.x)===Math.abs(z.y)));assert(cross.label.includes('Cardinal'));assert.equal(R.attack(2,2,100,120,0,-80,false).spots.filter(z=>z.x&&z.y).length,0)
console.log('Godfall checkpoints, unique canonical reward, escalating boss pressure and telegraphs verified')
