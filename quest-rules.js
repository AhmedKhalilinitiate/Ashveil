// Reusable ordered exploration-quest contract. Pure, bounded, no renderer or save I/O.
const MOONWELL=Object.freeze({
 shrine:Object.freeze({id:'shrine',name:'Moonwell',x:-1390,y:760}),
 stones:Object.freeze([
  Object.freeze({id:'root',name:'Root stone',x:-1280,y:-610,clue:'First, seek the thing that drinks without a mouth beneath the northern roots.'}),
  Object.freeze({id:'water',name:'Water stone',x:-1110,y:-25,clue:'Then seek the thing that reflects without an eye near the heart of Witchwood.'}),
  Object.freeze({id:'moon',name:'Moon stone',x:-960,y:700,clue:'Last, seek the light that borrows from the sun in the southern wood.'})
 ]),
 reward:Object.freeze({item:Object.freeze([2,3,7,1]),gold:85,xp:140})
});
function freshOrderedQuest(){return {v:1,step:0,claimed:false}}
function readOrderedQuest(q,count){
 if(q===undefined)return undefined;
 if(!q||q.v!==1||!Number.isInteger(q.step)||q.step<0||q.step>count||typeof q.claimed!=='boolean'||q.claimed&&q.step!==count)throw Error('Invalid ordered quest');
 return {v:1,step:q.step,claimed:q.claimed}
}
function advanceOrderedQuest(q,id,steps){
 const state=readOrderedQuest(q,steps.length);
 if(!state||state.claimed||state.step>=steps.length||steps[state.step].id!==id)return null;
 return {...state,step:state.step+1}
}
function claimOrderedQuest(q,count){
 const state=readOrderedQuest(q,count);
 return state&&!state.claimed&&state.step===count?{...state,claimed:true}:null
}
