import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
const Q=new Function(readFileSync('quest-rules.js','utf8')+';return {MOONWELL,freshOrderedQuest,readOrderedQuest,advanceOrderedQuest,claimOrderedQuest}')()
const s=Q.MOONWELL.stones
assert.equal(Q.readOrderedQuest(undefined,s.length),undefined)
for(let bad of [{v:2,step:0,claimed:false},{v:1,step:-1,claimed:false},{v:1,step:4,claimed:false},{v:1,step:1,claimed:true},{v:1,step:0,claimed:1}])assert.throws(()=>Q.readOrderedQuest(bad,s.length))
let q=Q.freshOrderedQuest()
for(let i=0;i<s.length;i++){
 assert.equal(Q.claimOrderedQuest(q,s.length),null)
 for(let wrong of s.filter(v=>v.id!==s[i].id))assert.equal(Q.advanceOrderedQuest(q,wrong.id,s),null)
 let next=Q.advanceOrderedQuest(q,s[i].id,s);assert.equal(next.step,i+1);assert.equal(q.step,i);q=next
}
let claimed=Q.claimOrderedQuest(q,s.length)
assert(claimed.claimed&&q.claimed===false)
assert.equal(Q.claimOrderedQuest(claimed,s.length),null)
assert.equal(Q.advanceOrderedQuest(claimed,s[0].id,s),null)
assert.deepEqual(Q.MOONWELL.reward.item,[2,3,7,1])
assert.equal(Q.MOONWELL.reward.gold,85);assert.equal(Q.MOONWELL.reward.xp,140)
console.log('PASS reusable ordered quest, wrong order, immutable transitions, bounded save record and one-time reward')
