// Durable secret-dungeon contract; independent of rendering and save storage.
const ENTRY={x:-650,y:820}
const BOSSES=[
 {name:'Vhal, the Stonebound',hall:'Barrow of the First Seal',hp:1250,damage:25,level:5,wait:1.15,gold:65,xp:105,hint:'Leave the marked circle.'},
 {name:'Ilyr, the Hollow Warden',hall:'The Hollow Stair',hp:2650,damage:36,level:8,wait:.92,gold:95,xp:155,hint:'Stand inside the safe center when the ring forms.'},
 {name:'Aethrion, the Unmaking',hall:'Throne Beneath the Ash',hp:5200,damage:48,level:11,wait:.76,gold:145,xp:240,hint:'Read the circle, hollow ring and cross; below 40% the cross alternates cardinal and diagonal arms.'}
]
function freshAbyss(){return {v:1,cleared:0,claimed:false}}
function godItem(k){return [0,5,24,k?1:0]}
function isGod(a,k){return Array.isArray(a)&&a.length===4&&a.every((v,i)=>v===godItem(k)[i])}
function readAbyss(a,n){
 let q=a.abyss,inside=a.room>=9&&a.room<=11;
 if(q===undefined){if(inside)throw Error('Missing secret checkpoint');return}
 if(!q||q.v!==1||!n(q.cleared,3)||typeof q.claimed!=='boolean'||q.claimed&&q.cleared!==3)throw Error('Invalid secret checkpoint')
 if(inside&&(q.claimed||![a.room-9,a.room-8].includes(q.cleared)||a.fallen!==Number(q.cleared===a.room-8)))throw Error('Invalid secret chamber')
 const owned=[...a.pack,...a.worn.filter(Boolean)].filter(x=>x[1]===5)
 if(owned.length!==Number(q.claimed)||owned.some(x=>!isGod(x,a.k)))throw Error('Invalid God-tier ownership')
 a.abyss={v:1,cleared:q.cleared,claimed:q.claimed}
}
function attack(stage,seq,x,y,bx,by,night,enraged=false){
 const t=(night?.88:1)*[1.12,1.03,.93][stage],mode=stage===0?0:stage===1?seq%2:seq%3;
 if(mode===0)return {x,y,r:74+stage*8,t,duration:t,label:'Crushing seal · Leave circle',spots:[{x,y,r:74+stage*8}]}
 if(mode===1)return {x:bx,y:by,r:177+stage*8,inner:64,t,duration:t,label:'Hollow ring · Move inside or outside',spots:[{x:bx,y:by,r:177+stage*8,inner:64}]}
 let spots=[];for(let i=-2;i<=2;i++){spots.push({x:i*115,y:0,r:49});if(i)spots.push({x:0,y:i*115,r:49})}
 const diagonal=enraged&&Math.floor(seq/3)%2===1;
 if(diagonal)spots=spots.map(z=>({x:Math.round((z.x-z.y)*Math.SQRT1_2),y:Math.round((z.x+z.y)*Math.SQRT1_2),r:59}));
 return {x:0,y:0,r:diagonal?59:49,t,duration:t,label:diagonal?'Shattered cross · Cardinal gaps':'Broken cross · Move diagonally',spots}
}
