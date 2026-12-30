// Phase 3 rules-only prototype; no DOM, no global save mutation.
export const ARCHIVE={bounds:{x:347,y:257},shelfX:180,serpent:{x:0,y:-105},keeper:{x:0,y:-150}}
export const freshArchive=()=>({v:1,stage:'locked',clears:0,shortcut:false})
export function readArchive(raw){
 if(raw===undefined)return freshArchive()
 if(!raw||raw.v!==1||!['locked','sluice','causeway','keeper','complete'].includes(raw.stage)||!Number.isSafeInteger(raw.clears)||raw.clears<0||raw.clears>1e9||typeof raw.shortcut!=='boolean')throw Error('Invalid archive progress')
 if(raw.shortcut!==(raw.clears>0)||raw.stage==='complete'&&!raw.shortcut||['locked','sluice'].includes(raw.stage)&&raw.shortcut)throw Error('Invalid archive checkpoint')
 return {v:1,stage:raw.stage,clears:raw.clears,shortcut:raw.shortcut}
}
export function advanceArchive(raw,event,{dawns=0}={}){
 const s=readArchive(raw)
 switch(event){
  case 'discover': if(s.stage==='locked'&&dawns>0)s.stage='sluice';break
  case 'open-sluice': if(s.stage==='sluice')s.stage='causeway';break
  case 'serpent-defeated': if(s.stage==='causeway')s.stage='keeper';break
  case 'keeper-defeated':if(s.stage==='keeper'&&s.clears<1e9){s.stage='complete';s.clears++;s.shortcut=true}break
  case 'repeat':if(s.stage==='complete'&&s.clears<1e9)s.stage='causeway';break
  default:throw Error('Unknown archive event')
 }
 return readArchive(s)
}
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x))
const finite=(x)=>Number.isFinite(x)
function pos(point){
 if(!point||!finite(point.x)||!finite(point.y))throw Error('Invalid position')
 return {x:clamp(point.x,-ARCHIVE.bounds.x,ARCHIVE.bounds.x),y:clamp(point.y,-ARCHIVE.bounds.y,ARCHIVE.bounds.y)}
}
export function serpentRipples(player,velocity={x:0,y:0}){
 const p=pos(player)
 if(!finite(velocity.x)||!finite(velocity.y))throw Error('Invalid movement')
 const center=pos({x:p.x+clamp(velocity.x,-240,240)*.25,y:p.y+clamp(velocity.y,-240,240)*.25})
 return {kind:'ripple',duration:1.1,center,radius:65}
}
export function keeperCast(cycle,player){
 if(!Number.isInteger(cycle)||cycle<0)throw Error('Invalid cast cycle')
 const p=pos(player)
 if(cycle%3===0)return {kind:'tide',duration:2.05,safeShelfX:ARCHIVE.shelfX}
 if(cycle%3===1)return {kind:'ripple',duration:1.1,center:p,radius:79}
 return {kind:'current',duration:1.45,center:{x:0,y:clamp(p.y,-155,155)},halfWidth:48}
}
export function dangerAt(cast,player){
 const p=pos(player)
 if(cast.kind==='tide')return Math.abs(p.x)<cast.safeShelfX
 if(cast.kind==='ripple')return Math.hypot(p.x-cast.center.x,p.y-cast.center.y)<cast.radius
 if(cast.kind==='current')return Math.abs(p.y-cast.center.y)<cast.halfWidth
 throw Error('Unknown archive cast')
}
export function nearestShelf(player){
 const p=pos(player)
 return {x:(p.x<0?-1:1)*(ARCHIVE.shelfX+50),y:p.y}
}
// Only one event at resolution. Water is a telegraphed strike, not a collision wall.
export function resolveArchiveCast(cast,player,{evading=false}={}){
 return {hit:!evading&&dangerAt(cast,player),waterHigh:cast.kind==='tide'}
}
