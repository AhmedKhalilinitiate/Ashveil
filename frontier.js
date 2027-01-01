// Phase 6. Durable run record plus transient warning clock. Each trail has two camps.
const onTrail=()=>p?.room===8
const routes=['Thornwood','Cinder Pass','Glacier Run']
const packs=[[5,3,5],[2,5,3],[7,5,2],[8,2,5],[6,3,5],[2,7,8]]
const echoes=['','Oruun','Neris','Vael']
const perils=['Falling cinders','Frost crossing','Briar bloom']
const instructions=['Leave the circle','Step out of the strip','Leave the cross']
const freshTrail=()=>({v:1,clears:0,nightWins:0,bosses:0,second:false,echo:0,clean:0,resolved:0})
let warningZone=null,trailClock=0,perilIndex=0
function resetTrail(){warningZone=null;trailClock=.94;perilIndex=0}
function readTrail(a,n){
 let r=a.trail
 if(r===undefined&&a.room!==8)return
 if(!r||r.v!==1||!a.ash?.won||!n(r.clears)||!n(r.nightWins,r.clears)||!n(r.bosses,r.clears)||typeof r.second!=='boolean'||!n(r.echo,3)||!n(r.clean,3)||!n(r.resolved,3)||(r.clean&~r.resolved))throw Error('Invalid trail')
 let f=a.fallen
 if(a.room!==8?(r.second||r.echo||r.clean||r.resolved):
  (!r.second&&(f>7||r.resolved>1)||r.second&&(f&7)!==7||
  (f&7)===7&&!(r.resolved&1)||f>=63&&(r.resolved!==3||!r.clears)||
  r.echo&&f<63||f>63&&(f!==127||!r.echo||!r.bosses)))throw Error('Invalid trail checkpoint')
 a.trail={...freshTrail(),clears:r.clears,nightWins:r.nightWins,bosses:r.bosses,second:r.second,echo:r.echo,clean:r.clean,resolved:r.resolved}
}
function trailPlan(){
 const r=p.trail||freshTrail(),run=r.clears-(onTrail()&&p.fallen>=63?1:0),leg=Number(r.second)
 const region=(p.seed%3+run+leg)%3,pack=(region*2+floor(hash(run,leg,73)*2))%packs.length
 return {region,pack,team:packs[pack],rank:1+min(7,floor(run/2)),hazard:(region+floor(run/3))%3}
}
// Extra rank pressure begins after rank four, capped at rank eight. No save-format change.
const trailPressure=rank=>rank<=4?0:min(4,2.5+(rank-5)*.5)
// Fixed per-echo rewards, based on the verified full-loop cost; never use elapsed time as a payout input.
function echoRewards(rank,night,echo){let factor=[1,1,1.3,1.25][echo]||1;return {gold:M.round((55+rank*4+(night?32:0))*factor),xp:M.round((105+rank*6+(night?60:0))*factor)}}
function trailMenu(){
 let r=p.trail||freshTrail(),inRun=onTrail(),t=trailPlan()
 let body='<p>'+r.clears+' trails cleared · '+r.nightWins+' Nightfall · '+r.bosses+' echoes</p>'
 if(!p.ash?.won)body='<p>Finish Chapter III at the Observatory of Ash. Return to Sunfall to open the trail.</p>'
 else if(!inRun&&!here())body+='<p>Return to the Sunfall sanctuary to start a trail.</p>'
 else if(inRun&&p.fallen>=63){
  if(p.fallen===127)body+='<p>'+echoes[r.echo]+' defeated. Collect the drop or retrieve it from Lost loot.</p>'
  else if(r.echo)body+='<p>Echo of '+echoes[r.echo]+' · Defeat it for another drop.</p>'
  else body+='<p>Trail rewards secured. Challenge one echo for an extra drop or return home. Story choices stay intact.</p>'+echoes.slice(1).map((name,i)=>{let r=echoRewards(t.rank,p.night,i+1);return '<button onclick="callEcho('+(i+1)+')">Fight '+name+'<i>'+r.gold+' gold · '+r.xp+' XP</i></button>'}).join('')
 }else if(inRun&&p.fallen===7&&!r.second)body+='<p>Camp cleared. Continue to '+routes[(t.region+1)%3]+'.</p><button onclick="nextCamp()">Cross the ridge</button>'
 else{
  body+='<div class="item">'+routes[t.region]+' · Rank '+t.rank+' · '+(p.night?'Nightfall':'Hunt')+'<p>'+t.team.map(i=>titles[i]).join(' · ')+'</p>'+perils[t.hazard]+' · '+instructions[t.hazard]+'</div><p>Clear two camps. Each last enemy is protected until the first hazard lands. Dodge the hazards in both camps without dying for bonus gold and XP. A precise evade counts.</p>'
  if(!inRun)body+='<button onclick="startTrail()">Begin expedition</button>'
 }
 if(inRun)body+='<button onclick="exitTrail()">'+(p.fallen<63?'Abandon trail':'Return to Sunfall')+'</button>'
 show('<small>After the First Age</small><h2>The Shifting Wilds</h2>'+body+'<button onclick="resume()">Resume</button>')
}
function startTrail(){
 if(!here()||!p.ash?.won||!save())return
 p.trail??=freshTrail()
 p.origin=[p.x,p.y,true];p.room=8;p.fallen=0;p.x=0;p.y=215
 relocate(routes[trailPlan().region]+' ◆ First camp')
}
function nextCamp(){
 if(!onTrail()||p.fallen!==7||p.trail.second||!save())return
 p.trail.second=true;p.x=0;p.y=215;relocate(routes[trailPlan().region]+' ◆ Final camp')
}
function callEcho(i){
 if(!onTrail()||p.fallen!==63||p.trail.echo||![1,2,3].includes(i)||!save())return
 p.trail.echo=i;p.x=0;p.y=205;p.hp=life();p.flask=3;relocate('Echo of '+echoes[i])
}
function exitTrail(){
 if(!onTrail()||!save())return
 if((p.fallen<63||p.fallen===63&&p.trail.echo)&&!confirm('Leave this encounter? The unfinished fight will be lost. Earned rewards stay with you.'))return
 Object.assign(p.trail,{second:false,echo:0,clean:0,resolved:0})
 p.room=p.fallen=p.x=p.y=0;p.origin=null;relocate('Sunfall ◆ Trail closed')
}
function trailWorld(){
 mobs=mobs.filter(m=>m.hp>0)
 const r=p.trail,t=trailPlan(),start=r.second?3:0
 if(p.fallen>=63){
  if(p.fallen!==63||!r.echo||mobs.length)return
  spawn(0,-143,4,6)
  let m=mobs[0];m.echo=r.echo;m.divine=echoes[r.echo]+' · Echo';m.wait=.6;m.phase=0;m.level=6+t.rank
  if(r.echo===3)m.vael=true
  if(r.echo===2)m.archive='keeper'
  m.hp=m.max=M.round((830+105*t.rank)*(p.night?1.38:1));m.force=(1+.055*t.rank)*(p.night?1.22:1)
  focus=m;return
 }
 for(let j=0;j<3;j++){
  let id=start+j
  if(p.fallen&1<<id||mobs.some(m=>m.id===id))continue
  let x=(j-1)*153,y=j===1?-144:-49,type=t.team[j]
  spawn(x,y,type,id)
  let m=mobs.at(-1);m.home={x,y};m.aggro=Infinity;m.level=3+t.rank
  m.hp=m.max=M.round([0,0,233,168,0,162,261,184,202][type]*(1+.105*t.rank)*(1+.075*trailPressure(t.rank))*(j===1&&r.second?1.38:1)*(p.night?1.39:1))
  m.force=(1.04+.04*t.rank)*(1+.035*trailPressure(t.rank))*(p.night?1.22:1);m.tempo=p.night?1.16:1
  m.arrival+=j*.16;m.leapWait=.16;m.blockWait=.18;m.wait=.45+j*.24
 }
}
function trailTick(dt){
 if(!onTrail()||p.fallen>=63||p.fallen===7&&!p.trail.second)return
 if(!warningZone){
  if((trailClock-=dt)>0)return
  let k=(trailPlan().hazard+perilIndex++)%3
  let spots=k===0?[{x:p.x,y:p.y,r:84}]:Array.from({length:k===1?15:9},(_,j)=>({x:p.x+(j-(k===1?7:4))*48,y:p.y,r:43}))
  if(k===2)for(let j of [-4,-3,-2,-1,1,2,3,4])spots.push({x:p.x,y:p.y+j*48,r:43})
  warningZone={k,spots,t:1.48};soundFx(180,1330,.48,.23)
  return
 }
 const z=warningZone
 if((z.t-=dt)>0)return
 let precise=evade&&time-evade.time<=.21&&z.spots.some(s=>dist(s,evade)<s.r)
 let unsafe=z.spots.some(s=>dist(s)<s.r)
 const r=p.trail,bit=r.second?2:1
 if(!(r.resolved&bit)){
  r.resolved|=bit
  if(!unsafe||precise)r.clean|=bit
 }
 if(unsafe&&!precise)r.clean&=~bit
 if(precise)dodgeTest(mobs[0]||p,z.spots)
 if(unsafe)damage((p.night?53:38)+trailPressure(trailPlan().rank)*(p.night?12:8))
 for(let [i,s] of z.spots.entries())if(!(i%3))effect(s,s.r,'#ffc979',.28)
 warningZone=null;trailClock=p.night?2.35:3.05
}
function trailKill(m){
 let r=p.trail,rank=trailPlan().rank
 p.fallen|=1<<m.id;p.kills++
 if(p.fallen===7||p.fallen===63||p.fallen===127){
  fields=[];warningZone=null;chill=0;shots=[]
  if(p.fallen===7)say('Camp secured ◆ Cross the ridge')
  else{
   let boss=p.fallen===127,clean=!boss&&r.clean===3
   if(boss)r.bosses++
   else{r.clears++;if(p.night)r.nightWins++}
   let reward=boss?echoRewards(rank,p.night,r.echo):{gold:78+rank*4+(p.night?32:0)+(clean?25:0),xp:175+rank*6+(p.night?60:0)+(clean?45:0)}
   let {gold,xp}=reward
   p.gold+=gold;p.skill+=boss?3:5;gain(xp,p.skill-(boss?3:5))
   scatter(m,true,random(),p.night||clean?3:2)
   say((boss?'Echo defeated':clean?'Hazard bonus':'Trail cleared')+' ◆ +'+xp+' XP · +'+gold+' gold')
  }
 }
 save()
}
function trailHud(){
 let r=p.trail
 gateBtn.textContent=p.fallen===127?'Return':p.fallen===63&&!r.echo?'Rematch':p.fallen===7&&!r.second?'Cross ridge':'Trail'
 goal.innerHTML=routes[trailPlan().region]+' · '+(r.second?2:1)+'/2<br>'+(warningZone?instructions[warningZone.k]+' · '+warningZone.t.toFixed(1)+'s':p.fallen===127?'Echo defeated':p.fallen>=63?r.echo?'Echo of '+echoes[r.echo]:'Trail secured':p.fallen===7&&!r.second?'Go north':'Rank '+trailPlan().rank+' · '+(p.night?'Nightfall':'Hunt'))
}
function trailArt(){
 if(!onTrail()||!warningZone)return
 let {spots,t,k}=warningZone
 g.save();g.lineWidth=1.5
 if(!k){
  let s=spots[0]
  outline(s.x,s.y,s.r,'#ffb261','#ff671a38')
  outline(s.x,s.y,s.r*t/1.48,'#fff6bc')
 }else{
  // Fill the union once. Draw only the arcs outside adjacent danger circles.
  g.beginPath()
  for(let s of spots){
   for(let i=0;i<24;i++){
    let a=i*M.PI/12,v=place(s.x+s.r*cos(a),s.y+s.r*sin(a),3)
    if(!i)g.moveTo(...v);else g.lineTo(...v)
   }
   g.closePath()
  }
  g.fillStyle=k===1?'#cb551753':'#c93e3553';g.fill()
  g.beginPath()
  for(let s of spots){
   let prev=null
   for(let i=0;i<=32;i++){
    let a=i*M.PI/16,x=s.x+s.r*cos(a),y=s.y+s.r*sin(a)
    if(spots.some(u=>u!==s&&(u.x-x)**2+(u.y-y)**2<(s.r-1)**2)){prev=null;continue}
    let v=place(x,y,4)
    if(prev)g.lineTo(...v);else g.moveTo(...v)
    prev=v
   }
  }
  g.strokeStyle=t<.38?'#fffcda':'#ffb165';g.lineWidth=t<.38?3:1.7;g.stroke()
  for(let s of spots){
   let [x,y]=place(s.x,s.y,6),r=2+4*(1-t/1.48)
   g.beginPath();g.moveTo(x,y-r);g.lineTo(x+r,y);g.lineTo(x,y+r);g.lineTo(x-r,y);g.closePath()
   g.fillStyle='#ffe195';g.fill()
  }
 }
 g.restore()
}
function ridgeOpen(){return onTrail()&&p.fallen===7&&!p.trail.second}
function ridgeArt(){
 if(!ridgeOpen())return
 let [x,y]=place(0,-219,10)
 g.save();g.lineWidth=2;g.textAlign='center'
 outline(0,-219,51,'#ffd48b','#ee922436')
 outline(0,-219,44,'#fffed0',null,time,time+4)
 let X=clamp(x,90,W-90),Y=clamp(y,68,H-104)
 g.fillStyle='#170d08df';g.fillRect(X-83,Y-20,166,27)
 g.font='bold 14px Georgia';g.fillStyle='#ffe8a6';g.fillText('↑  Cross the ridge',X,Y-2)
 g.restore()
}
