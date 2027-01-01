const assert=require('node:assert/strict')
const B=require('./bell.js'), ctx={surface:true,here:true,x:0,y:0}, a={boss:1,kills:12}
const wolf={id:0,type:5,hp:0}, west={...wolf,id:2,elite:true},
  east={...west,id:9,type:2}, king={...wolf,id:'king',type:4}
assert.equal(B.read(undefined,a),undefined)
for(const m of [west,east,king,{...wolf,hp:1},{...wolf,type:2}])
  assert.equal(B.defeat(undefined,m,true),undefined)
assert.equal(B.defeat(undefined,wolf,false),undefined)
const start=B.defeat(undefined,wolf,true)
assert.equal(B.action(start,'accept',{...ctx,here:false}),null)
assert.equal(B.defeat(start,king,true),start)
const accepted=B.action(start,'accept',ctx)
for(const bad of [null,{}, {...start,found:1},{...accepted,v:2},{...accepted,found:8},
  {...accepted,found:16},{...accepted,found:-1},{...accepted,found:0.1},
  {...accepted,bonus:true},{...accepted,bound:true},{...accepted,tracking:0}])
  assert.throws(()=>B.read(bad,a))
for(const m of [{...west,elite:false},{...king,id:1},{...east,type:3},wolf])
  assert.equal(B.defeat(accepted,m,true),accepted)
for(const order of [[west,east,king],[east,west,king],[king,east,west],[east,king,west],[king,west,east],[west,king,east]]){
  let q=accepted
  for(const m of order){
    assert.equal(B.defeat(q,m,false),q)
    q=B.defeat(q,m,true)
    assert.equal(B.defeat(q,m,true),q)
    assert.equal(B.action(q,'bind',ctx),null)
    assert.deepEqual(B.read(JSON.parse(JSON.stringify(q)),a),q)
  }
  assert.equal(B.action(q,'listen',{...ctx,y:-790}),null)
  assert.equal(B.action(q,'listen',{...ctx,y:-940}),null)
  for(const t of B.sites){
    const at={...ctx,x:t.x,y:t.y,here:false}
    const op='answer-'+t.bit+'-'+t.answer
    assert.equal(B.action(q,op,ctx),null)
    assert.equal(B.action(q,op,{...at,surface:false}),null)
    assert.equal(B.action(q,op,{...at,x:t.x+125}),null)
    assert.equal(B.action(q,'answer-'+t.bit+'-'+(t.answer+1)%3,at),null)
    q=B.action(q,op,at)
    assert.deepEqual(B.read(q,a),q)
    assert.equal(B.action(q,op,at),null)
  }
  q=B.action(q,'listen',{...ctx,y:-940,here:false})
  assert.equal(B.action(q,'listen',{...ctx,y:-940}),null)
  for(const c of [{...ctx,here:false},{...ctx,surface:false}])
    assert.equal(B.action(q,'bind',c),null)
  const end=B.action(q,'bind',ctx)
  assert.ok(B.read(end,a).bound)
  assert.throws(()=>B.read(end,{kills:3,boss:1}))
  assert.throws(()=>B.read(end,{kills:10,boss:0}))
  for(const op of ['track','listen','bind','accept']) assert.equal(B.action(end,op,ctx),null)
  assert.equal(B.defeat(end,wolf,true),end)
}
console.log('PASS six orders, boundaries, provenance, corruption, replay')
