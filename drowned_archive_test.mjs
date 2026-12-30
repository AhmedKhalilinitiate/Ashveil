import assert from 'node:assert/strict'
import {freshArchive,readArchive,advanceArchive,serpentRipples,keeperCast,dangerAt,nearestShelf,resolveArchiveCast} from './drowned_archive.mjs'
const start=freshArchive()
assert.deepEqual(readArchive(undefined),start)
assert.deepEqual(advanceArchive(start,'discover'),start)
let s=advanceArchive(start,'discover',{dawns:1})
assert.equal(s.stage,'sluice');assert.deepEqual(start,freshArchive())
assert.equal(advanceArchive(s,'serpent-defeated').stage,'sluice')
s=advanceArchive(s,'open-sluice');assert.equal(s.stage,'causeway')
assert.equal(advanceArchive(s,'keeper-defeated').clears,0)
s=advanceArchive(s,'serpent-defeated');assert.equal(s.stage,'keeper')
s=readArchive(JSON.parse(JSON.stringify(s)));assert.equal(s.stage,'keeper')
s=advanceArchive(s,'keeper-defeated');assert.equal(s.clears,1);assert.equal(s.shortcut,true)
assert.deepEqual(advanceArchive(s,'keeper-defeated'),s)
assert.equal(advanceArchive(s,'repeat').stage,'causeway')
for(const invalid of [null,{v:2,stage:'locked',clears:0,shortcut:false},{v:1,stage:'complete',clears:0,shortcut:false}])assert.throws(()=>readArchive(invalid))
let samples=0
for(let x=-340;x<=340;x+=20)for(let y=-240;y<=240;y+=20){
 const p={x,y},tide=keeperCast(0,p),shelf=nearestShelf(p)
 assert.equal(dangerAt(tide,shelf),false)
 assert(Math.abs(shelf.x-p.x)<=230||Math.abs(p.x)>180)
 assert.equal(resolveArchiveCast(tide,p,{evading:true}).hit,false)
 assert.equal(resolveArchiveCast(tide,p).hit,Math.abs(x)<180)
 samples++
}
const r=serpentRipples({x:330,y:250},{x:240,y:240})
assert.deepEqual(r.center,{x:347,y:257})
assert(dangerAt(r,r.center));assert(!dangerAt(r,{x:0,y:0}))
const c=keeperCast(2,{x:0,y:200})
assert(dangerAt(c,{x:320,y:155}));assert(!dangerAt(c,{x:0,y:250}))
console.log('PASS archive state/migration, checkpoint, repeat, no duplicate clears, bounded ripples, tide safety and dodge: '+samples+' points')
