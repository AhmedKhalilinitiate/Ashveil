// Combat-local state. Only the main projectile or direct weapon contact can mark.
const Resonance=(()=>{
 let marks=new WeakMap(),burst=null,taught=false
 const label=()=>p.k?'Shatter':'Sunder'
 const color=()=>p.k?'#7deaff':'#ff923e'
 const alive=m=>m&&m.hp>0&&!(m.arrival>0)
 function reset(){marks=new WeakMap();burst=null}
 function mark(m,counter){
  if(!alive(m))return
  const old=marks.get(m)
  if(old?.ready&&old.until>time)return
  const ready=counter||old?.until>time
  marks.set(m,{ready,until:time+(ready?4:2.8)})
  if(ready&&!taught&&cd[2]<=0){
   taught=true
   say((matchMedia('(pointer: coarse)').matches?'Tap ':'K · ')+label()+(p.k?' to chain frost':' to strike in a line'))
  }
 }
 function anchor(){
  let best=null,d=430
  for(const m of mobs){
   const a=marks.get(m)
   if(!a?.ready||a.until<=time||!alive(m))continue
   const r=dist(m)
   if(r>=430||obstruction(p,m))continue
   if(m===target)return m
   if(!best||m===focus||best!==focus&&r<d){best=m;d=r}
  }
  return best
 }
 function route(root){
  let group=[root]
  if(p.k){
   while(group.length<4){
    let prev=group[group.length-1],next=null,r=176
    for(const m of mobs){
     if(!alive(m)||group.includes(m)||dist(m,prev)>=r||obstruction(prev,m))continue
     r=dist(m,prev);next=m
    }
    if(!next)break
    group.push(next)
   }
  }else{
   let a=atan2(root.y-p.y,root.x-p.x),x=cos(a),y=sin(a)
   for(let m of mobs){
    if(!alive(m)||m===root)continue
    let dx=m.x-p.x,dy=m.y-p.y,t=dx*x+dy*y
    if(t>0&&t<=460&&M.abs(dx*y-dy*x)<=44&&!obstruction(p,m))group.push(m)
   }
   group=[root,...group.slice(1).sort((a,b)=>dist(a)-dist(b)).slice(0,4)]
  }
  return group
 }
 const snapshot=m=>({x:m.x,y:m.y})
 function points(group){
  if(p.k)return [snapshot(p),...group.map(snapshot)]
  let a=atan2(group[0].y-p.y,group[0].x-p.x)
  let end={x:p.x+460*cos(a),y:p.y+460*sin(a)}
  let wall=obstruction(p,end)
  if(wall){
   let reach=max(0,dist(wall)-24)
   end={x:p.x+reach*cos(a),y:p.y+reach*sin(a)}
  }
  return [snapshot(p),end]
 }
 function release(){
  let m=anchor()
  if(!m)return []
  let group=route(m)
  marks.delete(m)
  burst={path:points(group),at:time,targets:group.map(snapshot)}
  effect(p,0,color(),.62,label()+(group.length>1?' ×'+group.length:''))
  soundFx(p.k?3200:720,p.k?640:46,.38,.42)
  return group
 }
 // Project world geometry each frame so the effect stays attached while strafing.
 function paint(){
  let root=anchor(),ready=cd[2]<=0&&p.mp>=spellCost(),tint=color()
  g.save()
  g.lineJoin='round';g.lineCap='round'
  function line(pts,width,c){
   g.beginPath();g.moveTo(...pts[0])
   for(let i=1;i<pts.length;i++)g.lineTo(...pts[i])
   g.lineWidth=width;g.strokeStyle=c;g.stroke()
  }
  if(root&&ready){
   g.globalAlpha=.91;g.setLineDash([7,5])
   line(points(route(root)).map(v=>place(v.x,v.y,5)),1.9,tint)
   g.setLineDash([]);g.globalAlpha=1
  }
  for(const m of mobs){
   let a=marks.get(m)
   if(!alive(m)||!a||a.until<=time)continue
   const [x,y]=place(m.x,m.y,7),r=m===root?14:10
   g.save();g.translate(x,y+13)
   g.globalAlpha=a.ready?1:.67
   const glyph=[[0,-r],[r*.68,0],[0,r],[-r*.68,0],[0,-r]]
   line(glyph,4,'#1c1014');g.fillStyle='#100f19';g.fill()
   line(glyph,1.6,tint)
   if(a.ready){
    line([[0,-6],[4,0],[0,6],[-4,0],[0,-6]],1,'#fff7d1');g.fillStyle=m===root?'#fff9dd':tint;g.fill()
    g.beginPath();g.arc(0,0,r+3,-1.57,-1.57+6.28*(a.until-time)/4);g.strokeStyle=tint;g.stroke()
   }
   g.restore()
  }
  if(burst&&time-burst.at<.47){
   let q=(time-burst.at)/.47
   g.globalAlpha=1-q*q
   g.globalCompositeOperation='lighter'
   let path=burst.path.map(v=>place(v.x,v.y,p.k?29:8))
   for(let i=1;i<path.length;i++){
    let [x,y]=path[i-1],[u,v]=path[i],dx=u-x,dy=v-y,len=max(1,hypot(dx,dy)),spine=[[x,y]]
    for(let j=1;j<12;j++){
     let offset=sin(j*j*2.31+i*3.3)*(p.k?11:3)*(reduced?.35:1)
     spine.push([x+dx*j/12-dy/len*offset,y+dy*j/12+dx/len*offset])
    }
    spine.push([u,v])
    if(!reduced){
     for(let j=1;j<12;j++){
      let [a,b]=spine[j],side=j%2?-1:1
      if(p.k&&j%3===1){
       let w=side*(9+j)*sin(q*3.14)
       line([[a,b],[a-dy/len*w,b+dx/len*w],[a-dy/len*w*1.5+dx/len*9,b+dx/len*w*1.5+dy/len*9]],1.3,tint+'c0')
      }else if(!p.k){
       let h=(15+17*sin(j*13.4)**2)*sin(q*3.14)
       g.fillStyle='#ff6d2366';g.beginPath();g.moveTo(a-9,b+2)
       g.quadraticCurveTo(a+side*12,b-h*.37,a+side*9,b-h)
       g.lineTo(a+8,b+2);g.fill()
       line([[a,b-q*44],[a+side*4,b-q*44-6]],1.6,'#ffb53f')
      }
     }
    }
    if(!reduced){line(spine,32*(1-q)+2,tint+'30');line(spine,14*(1-q)+2,tint+'88')}
    line(spine,4*(1-q)+1,tint);line(spine,1.6,'#fff6cb')
   }
   for(let v of burst.targets){
    let [x,y]=place(v.x,v.y,6)
    for(let j=-1;j<=1;j++){
     let h=(j===0?59:42-9*M.abs(j))*sin(M.PI*(.12+q*.86))
     g.beginPath();g.moveTo(x+j*6-4,y);g.lineTo(x+j*15,y-h);g.lineTo(x+j*6+5,y-3)
     g.fillStyle=tint+'80';g.fill();g.strokeStyle='#fff5ce';g.lineWidth=1;g.stroke()
    }
   }
  }
  g.restore()
 }
 return {mark,reset,anchor,release,paint,label,route}
})()
function spellCost(){return (p.rune===2?15:30)+(p.dawns?currentSpell().cost:0)}
