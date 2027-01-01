// Chapter III. Only story checkpoints persist. A failed fight always starts fresh.
const atAsh=()=>p?.room===7
const testimony=[
 {x:-207,y:-42,title:'Oruun',color:'#ffcb79',text:'I stole the dawn because the stars were falling. The Keeper drowned the valley to hide what she had done.'},
 {x:207,y:-42,title:'Neris',color:'#7bede7',text:'I am Neris, the Drowned Keeper. I raised the river to cool the falling stars. Oruun sealed the sky and left our people below it.'}
]
const oaths=['','Rekindle the sun','Release the river']
function readAsh(a){
 let q=a.ash
 if(q===undefined&&a.room!==7)return
 if(!q||!a.archive?.shortcut||!a.dawns||q.v!==1||![0,1,2,3].includes(q.heard)||![0,1,2].includes(q.oath)||typeof q.won!=='boolean'||q.oath&&q.heard!==3||q.won&&!q.oath||a.room===7&&a.fallen!==Number(q.won))throw Error('Invalid Observatory checkpoint')
 a.ash={v:1,heard:q.heard,oath:q.oath,won:q.won}
}
const byTablet=i=>dist(testimony[i])<79
const atLens=()=>hypot(p.x,p.y)<86
function ashObjective(){
 let q=p.ash
 if(q.won)return 'The sky is open'
 if(q.oath)return 'Defeat Vael'
 if(q.heard===3)return atLens()?'Choose your oath':'Reach the center'
 return !((q.heard||0)&1)?'West · Oruun':'East · Neris'
}
function ashMenu(){
 let q=p.ash,inside=atAsh(),body=''
 if(!craftReady())body='<p>Defeat Oruun and the Drowned Keeper. Return to Sunfall with their seals.</p>'
 else if(!inside)body=here()?'<p>Two gods claim they saved the valley. The last star holds their voices.</p><button onclick="enterAsh()">'+(q?.won?'Visit the open sky':q?'Continue Chapter III':'Ascend to the Observatory')+'</button>':'<p>Return to the sanctuary at the center of Sunfall Vale to ascend.</p>'
 else if(!q.oath){
  for(let [i,t] of testimony.entries()){
   let heard=q.heard&(1<<i)
   body+='<div class="item"><b style="color:'+t.color+'">'+(i?'East':'West')+' · '+t.title+'</b><br>'+(heard?'“'+t.text+'”':byTablet(i)?'<button onclick="hearAsh('+i+')">Listen to '+t.title+'</button>':'Approach this tablet to hear its testimony.')+'</div>'
  }
  if(q.heard===3)body+=atLens()?'<p>Vael, god of the last star, speaks through the lens. “I broke the heavens. They had time to save only one thing. Which will you restore?”</p><p>Your oath is permanent for this hero. It changes the final shelter and grants a blessing after victory.</p><button onclick="bindAsh(1)">Rekindle the sun · Heal 5% on perfect evade</button><button onclick="bindAsh(2)">Release the river · Gain 12 extra mana on perfect evade</button>':'<p>Stand at the central lens to judge their stories.</p>'
 }else if(!q.won)body='<p>Vael will repeat the eclipse and the flood. Enter the turquoise ring, then escape to either blue bank. At the conjunction only the marked circle protects you. A last-second evade also works.</p><p>Oath · '+oaths[q.oath]+'</p>'
 if(q?.won)body+='<div class="item"><b>'+oaths[q.oath]+'</b><p>'+(q.oath===1?'Sunlight returns to the terraces. At dusk, families still light candles along the dry riverbed. Perfect evades heal 5% of maximum life.':'The river carries the names of the lost to Sunfall. Under a sky of permanent twilight, perfect evades restore 12 extra mana.')+'</p>First Age complete · Your Unique drop remains available in Lost loot until collected.</div>'
 if(inside)body+='<button onclick="leaveAsh()">Return to Sunfall</button>'
 show('<small>First Age · Chapter III</small><h2>Observatory of Ash</h2>'+body+'<button onclick="resume()">Resume</button>')
}
function enterAsh(){
 if(!here()||!craftReady()||!save())return
 p.ash??={v:1,heard:0,oath:0,won:false}
 p.origin=[p.x,p.y,true];p.room=7;p.fallen=Number(p.ash.won);p.x=0;p.y=199
 relocate(ashObjective())
}
function leaveAsh(){
 if(!atAsh()||!save())return
 p.x=p.y=p.room=p.fallen=0;p.origin=null;relocate('Sunfall ◆ Observatory progress retained')
}
function hearAsh(i){
 if(!atAsh()||![0,1].includes(i)||!byTablet(i)||p.ash.oath)return
 p.ash.heard|=1<<i;save();ashMenu()
}
function bindAsh(oath){
 if(!atAsh()||!atLens()||p.ash.heard!==3||p.ash.oath||![1,2].includes(oath)||!save())return
 if(!confirm(oaths[oath]+'? This oath stays with this hero.'))return
 p.ash.oath=oath
 if(!save()){p.ash.oath=0;return}
 relocate('Vael ◆ The last star descends')
}
function ashWorld(){
 if(!p.ash.oath||p.ash.won||mobs.length)return
 spawn(0,-150,4,0)
 let m=mobs[0];m.divine='Vael · Last Star';m.vael=true;m.phase=0;m.level=7;m.wait=.55
 m.hp=m.max=p.night?1650:1160;m.force=p.night?1.28:1;focus=m
}
function ashCast(m){
 const phase=m.phase%4,side=p.x<0?-1:1
 if(phase===1)return {kind:'stars',spots:[-1,0,1].map(i=>({x:p.x+i*122,y:p.y,r:62})),duration:1.05,label:'Stars · Move vertically'}
 if(phase===2)return {kind:'tide',duration:1.85,label:'Tide · Reach either edge'}
 const final=phase===3,solar=p.ash.oath===1
 let x=final?(solar?0:side*221):clamp(p.x+(p.x>0?-104:104),-255,255)
 return {kind:final?'union':'sun',x,y:final?clamp(p.y,-145,145):clamp(p.y-54,-165,165),r:940,inner:final?72:86,duration:final?2.35:1.64,label:final?'Conjunction · Enter ring':'Eclipse · Enter ring'}
}
function ashUnsafe(z,a){
 if(z.kind==='tide')return M.abs(a.x)<176
 if(z.spots)return z.spots.some(s=>dist(s,a)<s.r)
 return dist(z,a)>=z.inner
}
function ashFight(m,dt){
 m.hit-=dt;m.slow-=dt;m.wait-=dt
 if(m.cast){
  let z=m.cast;z.t-=dt
  steer(m,0,0,0,dt)
  if(z.t<=1e-8){
   if(evade&&ashUnsafe(z,evade))dodgeTest(m,[{...evade,r:1}])
   if(ashUnsafe(z,p))damage((z.kind==='union'?56:z.kind==='stars'?29:41)*m.force,m)
   effect(m,88,'#ffd695',.32);m.phase++;m.cast=null;m.wait=(m.hp<m.max*.4?.74:1.15)/(p.night?1.16:1)
   if(m.phase===4)say('The star is vulnerable ◆ Strike')
  }
 }else if(m.wait<=0){
  let z=ashCast(m);m.cast={...z,t:z.duration};focus=m;soundFx(280,2200,.58,.22)
 }else steer(m,p.x-m.x,p.y-m.y,dist(m)>74?(m.slow>0?77:125):0,dt)
}
function ashVictory(m){
 if(!atAsh()||p.ash.won)return
 p.ash.won=true;p.fallen=1;p.kills++;p.skill+=6;p.gold+=185;gain(225,p.skill-6)
 scatter(m,true,0);p.hp=life();p.flask=3;save();say('Vael falls ◆ Read your ending')
}
function ashArt(){
 if(!atAsh()&&!(onTrail()&&p.trail.echo===3))return
 const q=p.ash
 g.save();g.textAlign='center';g.lineWidth=2
 function mark(x,y,r,col,name){
  outline(x,y,r,col,col+'24');outline(x,y,r-6,col,null,time*.6,time*.6+4)
  let [a,b]=place(x,y,28);g.font='bold 14px Georgia';g.fillStyle=col;g.strokeStyle='#080817';g.lineWidth=4;g.strokeText(name,a,b);g.fillText(name,a,b);g.lineWidth=2
 }
 if(!q.oath){
  for(let [i,t] of testimony.entries())mark(t.x,t.y,48,t.color,(q.heard&(1<<i)?'◆ ':'')+t.title)
  if(q.heard===3)mark(0,0,65,'#ffe2ab','The lens')
 }else if(q.won&&!onTrail())mark(0,0,89,q.oath===1?'#ffc16c':'#95f6ff','The open sky')
 let z=mobs[0]?.cast
 if(z){
  const left=z.t/z.duration
  function strip(x1,x2,col){
   g.beginPath();for(let [x,y] of [[x1,-257],[x2,-257],[x2,257],[x1,257]])g.lineTo(...place(x,y,3))
   g.closePath();g.fillStyle=col;g.fill();g.strokeStyle=col.slice(0,7);g.stroke()
  }
  if(z.kind==='tide'){
   strip(-176,176,'#fc563743')
   for(let s of [-1,1]){strip(s*176,s*347,'#43e3cd35');mark(s*224,p.y,28,'#a6fff0','Safe')}
  }else if(z.spots){
   for(let t of z.spots){outline(t.x,t.y,t.r,'#ff9363','#ff502337');outline(t.x,t.y,t.r*left,'#fff6ce')}
  }else{
   if(z.kind==='union')strip(-347,347,'#76255349')
   mark(z.x,z.y,z.inner,'#81fff0','Shelter')
   outline(z.x,z.y,z.inner+left*116,'#ffb064')
  }
  let w=min(W*.44,230),y=H<470?(W<750?158:55):W>750?55:190
  g.fillStyle='#190f28';g.fillRect((W-w)/2,y,w,5);g.fillStyle='#ffe7b7';g.fillRect((W-w)/2,y,w*left,4)
 }
 g.restore()
}
// A screen-edge compass remains usable with the closest portrait camera.
function ashCompass(){
 if(!atAsh()&&!(onTrail()&&p.trail.echo===3))return
 const q=p.ash,z=mobs[0]?.cast
 let dest
 if(!q.oath)dest=q.heard===3?{x:0,y:0}:testimony[q.heard&1?1:0]
 else if(z?.kind==='sun'||z?.kind==='union')dest=z
 else if(z?.kind==='tide'&&ashUnsafe(z,p))dest={x:p.x<0?-224:224,y:p.y}
 if(!dest)return
 let [x,y]=place(dest.x,dest.y,3)
 if(x>36&&x<W-36&&y>92&&y<H-100)return
 let [a,b]=place(p.x,p.y,3),ang=atan2(y-b,x-a)
 g.save();g.translate(a,b);g.rotate(ang);g.translate(min(W,H)*.24,0)
 g.beginPath();g.moveTo(13,0);g.lineTo(-7,9);g.lineTo(-2,0);g.lineTo(-7,-9);g.closePath()
 g.lineWidth=3;g.strokeStyle='#160e25';g.stroke();g.fillStyle=dest.color||'#8dffef';g.fill();g.restore()
}
