import assert from 'node:assert/strict'
import {SPELLCRAFT,RELICS,freshCraft,readCraft,selectBranch,spellStats,salvageYield,salvageSpare,hasRelic,carveRelic,SHARD_CAP} from './spellcraft.mjs'
for(const k of [0,1]){
 const base=freshCraft();assert.deepEqual(readCraft(undefined,k),base)
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){
  let s=selectBranch(base,k,i,j);assert.equal(spellStats(s,k,i),SPELLCRAFT[i][j]);assert.deepEqual(base,freshCraft())
  assert.deepEqual(readCraft(JSON.parse(JSON.stringify(s)),k),s)
 }
 for(let quality=1;quality<=3;quality++)assert.equal(salvageYield([0,quality,10,0]),quality)
 assert.equal(salvageYield([0,4,10,0]),0)
 let s=base
 for(let i=0;i<RELICS[k].length;i++){
  s=salvageSpare(s,k,[0,3,10,0]);s=salvageSpare(s,k,[1,3,10,1])
  assert.equal(carveRelic(s,k,i,99),null);let r=carveRelic(s,k,i,100);assert.equal(r.gold,0)
  s=r.craft;assert(hasRelic(s,k,i));assert.equal(carveRelic(s,k,i,100),null)
 }
 assert.equal(s.shards,0)
 assert.equal(salvageSpare({...base,shards:SHARD_CAP},k,[0,1,10,0]),null)
 assert.throws(()=>readCraft({...base,forged:1<<RELICS[k].length},k))
 assert.throws(()=>readCraft({...base,branches:[0,0,3]},k))
 assert.throws(()=>readCraft({...base,shards:-1},k))
 assert.throws(()=>readCraft({...base,bonus:9},k))
}
for(const row of SPELLCRAFT)for(const s of row)assert(s.refund<15+s.cost)
console.log('PASS all nine spell selections, both classes, seven one-time relics, resource bounds and malformed-state rejection')
