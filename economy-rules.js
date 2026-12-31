// Original bounded progression rule. Existing XP thresholds and save values are unchanged.
function surfaceRewardPace(playerLevel,enemyLevel,night=false){
 if(!Number.isFinite(playerLevel)||!Number.isFinite(enemyLevel)||playerLevel<1||enemyLevel<0)return {xp:1,gold:1};
 const gap=Math.max(0,playerLevel-Math.max(night?9:5,enemyLevel+2));
 return {xp:Math.max(.24,1/(1+.45*gap)),gold:Math.max(.50,1/(1+.13*gap))}
}
function applyRewardPace(xp,gold,playerLevel,enemyLevel,ordinarySurface,night=false){
 if(!ordinarySurface)return {xp,gold};
 const f=surfaceRewardPace(playerLevel,enemyLevel,night);
 return {xp:Math.max(1,Math.round(xp*f.xp)),gold:Math.max(1,Math.round(gold*f.gold))}
}
