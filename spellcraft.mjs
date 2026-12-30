// Fictional Ashveil spellcraft. Pure rules, no DOM or storage side effects.
const base=(name,heal,damage)=>({name,heal,damage,radius:0,cost:0,ward:0,refund:0})
const branch=(name,heal,damage,radius,cost=0,ward=0,refund=0)=>({name,heal,damage,radius,cost,ward,refund})
export const SPELLCRAFT=[
 [base('Still Water',.12,1),branch('Wellspring',.18,.92,-12),branch('Stoneveil',.08,1,0,0,1.8)],
 [base('Searing Light',0,1.3),branch('Solar Needle',0,1.5,-45,8),branch('Cinder Halo',0,1.22,38,3)],
 [base('Equinox',.06,1.15),branch('Tide Balance',.09,1.10,12),branch('Ember Balance',.04,1.22,0,4,0,6)]
]
export const RELICS=[
 [['Sunsteel Edge','Longsword basic damage +8%'],['Twinned Seal','Twin saber attack cooldown −8%'],['Pillar Ward','Frontal blocking rises from 35% to 40%'],['Ember Coil','Pistol reload surcharge −0.15 s']],
 [['Frost Lens','Frost staff shot damage +8%'],['Twin Reservoir','Third main wand bolt restores 12 mana instead of 8'],['Glacial Prism','Glacial lance reach +36 world units']]
]
export const SHARD_CAP=99999, RELIC_SHARDS=6, RELIC_GOLD=100
const integer=(x,min,max)=>Number.isSafeInteger(x)&&x>=min&&x<=max
export function freshCraft(){return {v:1,branches:[0,0,0],shards:0,forged:0}}
export function readCraft(raw,k){
 if(!integer(k,0,1))throw Error('Invalid craft class')
 if(raw===undefined)return freshCraft()
 if(!raw||raw.v!==1||!Array.isArray(raw.branches)||raw.branches.length!==3||!raw.branches.every(x=>integer(x,0,2))||!integer(raw.shards,0,SHARD_CAP)||!integer(raw.forged,0,(1<<RELICS[k].length)-1)||Object.keys(raw).some(x=>!['v','branches','shards','forged'].includes(x)))throw Error('Invalid spellcraft record')
 return {v:1,branches:raw.branches.slice(),shards:raw.shards,forged:raw.forged}
}
export function selectBranch(raw,k,path,choice){
 if(!integer(path,0,2)||!integer(choice,0,2))throw Error('Invalid branch')
 let s=readCraft(raw,k);s.branches[path]=choice;return s
}
export function spellStats(raw,k,path){
 if(!integer(path,0,2))throw Error('Invalid spell path')
 return SPELLCRAFT[path][readCraft(raw,k).branches[path]]
}
export function salvageYield(item){
 if(!Array.isArray(item)||item.length!==4||!integer(item[0],0,2)||!integer(item[1],1,3)||!integer(item[2],1,1000000000)||!integer(item[3],0,3))return 0
 return item[1]
}
export function salvageSpare(raw,k,item){
 let s=readCraft(raw,k),amount=salvageYield(item)
 if(!amount||s.shards+amount>SHARD_CAP)return null
 s.shards+=amount;return s
}
export function hasRelic(raw,k,style){
 return integer(style,0,RELICS[k].length-1)&&!!(readCraft(raw,k).forged&(1<<style))
}
export function carveRelic(raw,k,style,gold){
 let s=readCraft(raw,k)
 if(!integer(style,0,RELICS[k].length-1)||!integer(gold,0,1000000000)||s.forged&(1<<style)||s.shards<RELIC_SHARDS||gold<RELIC_GOLD)return null
 s.shards-=RELIC_SHARDS;s.forged|=1<<style;return {craft:s,gold:gold-RELIC_GOLD}
}
