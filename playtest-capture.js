// Opt-in local playtest capture. No storage, network, identifiers or raw input.
const DIAG_ACTIONS=['heal','evade','special','attack'];
function createPlaytestCapture(){
 const MAX_FRAMES=8192,MAX_LAT=1024,LIMIT=60000;
 let s=null;
 const cap=(v,max)=>Number.isFinite(v)?Math.max(0,Math.min(max,v)):0;
 const push=(a,v,max)=>{if(a.length<max)a.push(v)}
 const stats=a=>{if(!a.length)return {samples:0,p50:null,p95:null,p99:null,max:null};let b=[...a].sort((x,y)=>x-y),q=p=>+b[Math.max(0,Math.ceil(p*b.length)-1)].toFixed(2);return {samples:b.length,p50:q(.5),p95:q(.95),p99:q(.99),max:q(1)}};
 const active=()=>!!s&&s.status==='running';
 function start(){
  s={status:'running',duration:0,frames:0,samples:[],simulation:0,dropped:0,hitStop:0,unadvanced:0,fault:false,meta:null,rendererChanges:0,qualityChanges:0,counters:0,actions:DIAG_ACTIONS.map(name=>({name,requested:0,executed:0,matched:0,superseded:0,expired:0,releaseMatched:0,acceptLatency:[],releaseLatency:[],pending:null,release:null}))};
 }
 function stop(reason='manual'){if(active())s.status=reason}
 function discard(){s=null}
 function request(i,at){
  if(!active()||!s.actions[i]||!Number.isFinite(at))return;
  const a=s.actions[i];a.requested++;if(a.pending!==null)a.superseded++;a.pending=at
 }
 function accept(i,at){
  if(!active()||!s.actions[i]||!Number.isFinite(at))return;
  const a=s.actions[i];a.executed++;
  if(i===1){s.actions[2].release=null;s.actions[3].release=null}
  if(i>=2)a.release=null;
  if(a.pending===null)return;
  let delta=at-a.pending,origin=a.pending;a.pending=null;
  if(delta<0||delta>1000){a.expired++;return}
  a.matched++;push(a.acceptLatency,delta,MAX_LAT);if(i>=2)a.release=origin
 }
 function released(i,at){
  if(!active()||!s.actions[i]||!Number.isFinite(at))return;
  const a=s.actions[i];if(a.release===null)return;let delta=at-a.release;a.release=null;
  if(delta>=0&&delta<=2000){a.releaseMatched++;push(a.releaseLatency,delta,MAX_LAT)}
 }
 function perfectEvade(){if(active())s.counters++}
 function fault(){if(active()){s.fault=true;stop('runtime-fault')}}
 function frame(elapsed,simulation,dropped,hitStop,meta){
  if(!active()||!Number.isFinite(elapsed)||elapsed<=0)return false;
  elapsed=cap(elapsed,60000);simulation=cap(simulation,elapsed);dropped=cap(dropped,elapsed);hitStop=cap(hitStop,elapsed-dropped);
  s.duration+=elapsed;s.frames++;push(s.samples,elapsed,MAX_FRAMES);s.simulation+=simulation;s.dropped+=dropped;s.hitStop+=hitStop;s.unadvanced+=Math.max(0,elapsed-dropped-hitStop-simulation);
  if(meta){
   const renderer=meta.renderer==='WebGL'?'WebGL':'Classic',quality=['High','Balanced','Performance','Classic'].includes(meta.quality)?meta.quality:'Unknown';
   const next={renderer,quality,viewport:[Math.round(cap(meta.width,10000)),Math.round(cap(meta.height,10000))],pixelRatio:+cap(meta.pixelRatio,8).toFixed(2)};
   if(s.meta&&s.meta.renderer!==next.renderer)s.rendererChanges++;
   if(s.meta&&s.meta.quality!==next.quality)s.qualityChanges++;
   s.meta=next
  }
  if(s.duration>=LIMIT){stop('complete');return true}
  return false
 }
 function report(){
  if(!s)return null;
  const round=n=>+n.toFixed(2);
  return {schema:'ashveil.playtest.v1',status:s.status,activeSeconds:round(s.duration/1000),frameCount:s.frames,frameMs:stats(s.samples),simulationMs:round(s.simulation),droppedWallMs:round(s.dropped),deliberateHitStopMs:round(s.hitStop),otherUnadvancedMs:round(s.unadvanced),renderer:s.meta,rendererChanges:s.rendererChanges,qualityChanges:s.qualityChanges,runtimeFault:s.fault,perfectEvades:s.counters,actions:s.actions.map(a=>({name:a.name,requested:a.requested,executed:a.executed,matched:a.matched,superseded:a.superseded,expired:a.expired,pending:a.pending===null?0:1,releaseMatched:a.releaseMatched,inputToAcceptanceMs:stats(a.acceptLatency),inputToStrikeReleaseMs:stats(a.releaseLatency)}))};
 }
 return {start,stop,discard,active,request,accept,released,perfectEvade,fault,frame,report}
}
