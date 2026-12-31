import {readFileSync} from 'node:fs';import assert from 'node:assert/strict';
const {surfaceRewardPace,applyRewardPace}=new Function(readFileSync('economy-rules.js','utf8')+'\nreturn {surfaceRewardPace,applyRewardPace}')();
for(let level=1;level<=5;level++)for(let enemy=0;enemy<30;enemy++)assert.deepEqual(surfaceRewardPace(level,enemy),{xp:1,gold:1});
for(let level=1;level<=9;level++)for(let enemy=0;enemy<30;enemy++)assert.deepEqual(surfaceRewardPace(level,enemy,true),{xp:1,gold:1});
for(let enemy=0;enemy<15;enemy++){
 let prev={xp:1,gold:1};
 for(let level=1;level<=100;level++){
  let f=surfaceRewardPace(level,enemy);assert(f.xp<=prev.xp&&f.gold<=prev.gold&&f.xp>=.24&&f.gold>=.5);prev=f;
  assert.deepEqual(applyRewardPace(100,60,level,enemy,false),{xp:100,gold:60});
 }
}
assert.deepEqual(applyRewardPace(25,8,1,0,true),{xp:25,gold:8});
assert.deepEqual(applyRewardPace(25,8,20,0,true),{xp:6,gold:4});
assert.deepEqual(applyRewardPace(35,11,20,0,true),{xp:8,gold:6});
assert.deepEqual(applyRewardPace(35,11,9,0,true,true),{xp:35,gold:11});
assert.deepEqual(applyRewardPace(25,8,25,25,true),{xp:25,gold:8});
assert.deepEqual(applyRewardPace(25,8,20,undefined,true),{xp:25,gold:8});
assert.deepEqual(applyRewardPace(25,8,NaN,0,true),{xp:25,gold:8});
console.log('Economy rules verified: early rewards unchanged, bounded monotonic taper, on-level and protected payouts unchanged');
