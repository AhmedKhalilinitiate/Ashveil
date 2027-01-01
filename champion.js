import * as T from 'three'
import {facePanels,chestPanels,shoulderPanels,mantleShape} from './hero-form.mjs'
const {PI,sin,cos,min,max,acos,atan2,hypot}=Math
export function champion(mage,armor,weapon,focusTier,style,relic=false){
 const vertices=[],indices=[],colors=[],bones=[],skin=[],weight=[],surface=[],geo=new T.BufferGeometry()
 function bone(parent,x=0,y=0,z=0){
  let b=new T.Bone();b.position.set(x,y,z);if(parent)parent.add(b)
  b.idx=bones.length;bones.push(b);return b
 }
 const pelvis=bone(null,0,47),chest=bone(pelvis,0,5),neck=bone(chest,0,24),cape=bone(chest,0,19,-8),tail=bone(cape,0,-23,-3),limbs=[]
 const divine=weapon===6,divineEdge=mage?0xd9faff:0xffdfa0;
 const gold=[mage?0x98c9cf:0xc9a065,0xb1c9d0,0x8befef,0xcf9ffa,0xfcb949,0xff593b,0xfff1b0][armor],
 gem=[mage?0x58f6ff:0xff7d1a,0xe8f4ff,0x71dfee,0xe597ff,0xffaf35,0xff5235,mage?0xb9efff:0xfff1b0][weapon],
 dark=0x14171e,iron=mage?0x24384c:0x333e4c,steel=mage?0x547a93:0x8193a5,silk=mage?0x14475c:0x781221,leather=0x342321
 function vertex(b,x,y,z,col,second=b,mix=0){
  const v=new T.Vector3(x,y,z);b.localToWorld(v);vertices.push(...v.toArray());const metal=col===gold||col===steel||col===iron||col===0xabb8c1,crystal=col===gem;const patina=.94+.045*cos(x*.9+y*.63+z*.37)+.015*sin(z*1.9);colors.push(...new T.Color(col).multiplyScalar(crystal?1:patina).toArray());surface.push(crystal?.24:metal?.48:.9,metal?.63:crystal?.12:.04)
  skin.push(b.idx,second.idx,0,0);weight.push(1-mix,mix,0,0)
 }
 const tones={gold,gem,dark,iron,steel,silk,leather,porcelain:0xd5e4df,iceShadow:0x739fae,brightSteel:0xabb8c1};
 function panelSet(b,panels){
  for(const {tone,v} of panels){let base=vertices.length/3;for(const [x,y,z] of v)vertex(b,x,y,z,tones[tone]);for(let i=1;i<v.length-1;i++)indices.push(base,base+i,base+i+1)}
 }
 function plate(b,color,rings,n=14){
  let base=vertices.length/3
  for(let j=0;j<rings.length;j++){
   let [y,w,d=w,x=0,z=0,slope=0]=rings[j]
   for(let i=0;i<n;i++){
    let a=i*PI*2/n
    vertex(b,x+w*sin(a),y+slope*cos(a),z+d*cos(a),color)
    if(j){let k=base+j*n+i,l=base+j*n+(i+1)%n;indices.push(k-n,l-n,k,k,l-n,l)}
   }
  }
  for(let j of [0,rings.length-1])for(let i=1;i<n-1;i++){let k=base+j*n;indices.push(k,k+i+(j?0:1),k+i+(j?1:0))}
 }
 function oval(b,col,x,y,z,w,h,d){
  plate(b,col,[-1,-.75,-.4,0,.4,.75,1].map(t=>[y+h*t,w*Math.sqrt(max(.001,1-t*t)),d*Math.sqrt(max(.001,1-t*t)),x,z]),12)
 }
 function rod(b,col,a,c,r,s=r){
  const start=new T.Vector3(...a),end=new T.Vector3(...c),axis=end.clone().sub(start).normalize(),t=new T.Vector3(0,1,0)
  if(Math.abs(axis.y)>.95)t.set(0,0,1)
  const u=t.cross(axis).normalize(),v=axis.clone().cross(u),k=vertices.length/3
  for(let h=0;h<2;h++)for(let i=0;i<8;i++){
   let angle=i*PI/4,f=h?s:r,q=(h?end:start).clone().addScaledVector(u,f*cos(angle)).addScaledVector(v,f*sin(angle))
   vertex(b,q.x,q.y,q.z,col)
   if(h){let j=k+i,l=k+(i+1)%8;indices.push(j,l,j+8,l,l+8,j+8)}
  }
 }
 plate(pelvis,leather,[[-7,10,7],[0,9,6],[9,9,6]])
 plate(chest,iron,[[-4,8,6],[6,9,6.5],[15,13,8],[20,13,7],[23,6,5]])
 if(mage){
  plate(chest,silk,[[-3,9.7,7],[5,10.2,7.5],[12,11.2,8.3],[16,12.5,8.6]])
  for(let h of [1,9])plate(chest,iron,[[h,10.3+h*.11,7.9],[h+1.2,10.4+h*.11,8]])
 }else for(let j=0;j<4;j++){
  let h=j*3
  plate(chest,j===3?steel:iron,[[h,10+j*.8,7+j*.5,0,0,-2],[h+3,9+j,7+j*.4]])
  plate(chest,gold,[[h,10.3+j*.8,7.1+j*.5,0,0,-2],[h+.52,10.4+j*.8,7.2+j*.5,0,0,-2]])
 }
 plate(chest,mage?silk:steel,[[11,12.7,9,0,0,-2],[16,14,9],[20,13,7],[23,6,5]])
 panelSet(chest,chestPanels(mage))
 plate(pelvis,leather,[[-1,10.5,7],[4,10,7]])
 for(let h of [-1,3])plate(pelvis,gold,[[h,10.6,7.2],[h+.62,10.6,7.2]])
 oval(pelvis,gold,0,1,7,2.5,2,1)
 plate(chest,silk,[[19,12,7],[22,11,8],[26,8,7]])
 plate(neck,dark,[[-2,5],[8,6]])
 plate(neck,mage?silk:iron,[[0,7,6,0,-1],[9,7.6,8],[13,5.9,6.5],[15,2,3,0,-1]])
 if(mage)plate(neck,silk,[[8,8.6,9,0,-1],[13,8,8,0,-2],[18,4,5,0,-5],[22,.5,1,0,-9]])
 else{
  plate(neck,steel,[[8,7.9,8.25],[11,7.3,8],[14,5,6],[15.5,1,3]])
  rod(neck,gold,[0,6,8.3],[0,14,5.4],.82,.54)
  rod(neck,silk,[0,15,1],[0,17,-9],2,1.8);rod(neck,silk,[0,17,-9],[0,9,-18],1.9,.3)
 }
 panelSet(neck,facePanels(mage))
 for(let s of [-1,1]){
  plate(neck,mage?silk:steel,[[-1,1.4,2,s*4,5],[5,2.4,3,s*5.1,4.7],[9,2,2.2,s*5.6,4.4]])
  const thigh=bone(pelvis,5.4*s),shin=bone(thigh,0,-23),foot=bone(shin,0,-23),
   upper=bone(chest,13*s,18),arm=bone(upper,0,-15),hand=bone(arm,0,-14)
  limbs.push({thigh,shin,foot,upper,arm,hand,s})
  plate(thigh,leather,[[-23,4],[-12,5.3],[-1,5.8],[3,4]])
  if(mage){
   plate(thigh,silk,[[-18,5.9,5.8,s*.6],[-10,6.1,6,s*.6],[-2,5.9,5.8,s*.5]]);
   plate(thigh,iron,[[-16,6.1,6.1,s*.6],[-14,6.1,6.1,s*.6]])
  }else for(let i=0;i<3;i++){
   let h=-6-3.5*i
   plate(thigh,iron,[[h,6,6,s*.75,0,.9],[h+4,5.6,5.6,s*.5]])
   plate(thigh,gold,[[h,6.1,6.1,s*.75,0,.9],[h+.68,6.1,6.1,s*.75,0,.9]])
  }
  oval(shin,steel,0,0,1,4.6,5.4,5)
  plate(shin,iron,[[-23,3.5],[-17,3.3],[-6,4.8],[-2,4.4]])
  rod(shin,steel,[0,-20,3.4],[0,-3,4.8],.55,1.4)
  for(let h of [-19,-6])plate(shin,gold,[[h,h===-6?4.9:3.8],[h+1,h===-6?4.9:3.8]])
  plate(foot,dark,[[-4.6,4,7.7,0,3],[-2,4.2,8,0,3],[2,3.8,5,0,1],[4,3.3,3.6]])
  oval(foot,steel,0,-1.5,6,3.9,2.2,5)
  plate(upper,leather,[[-16,3.6],[-7,4.4],[1,5]])
  if(mage){
   plate(upper,silk,[[-9,5,5.5,s*.3],[-2,6.5,6.7,s*.5],[4,6.2,6],[7,3.1,4]]);
   plate(upper,steel,[[1,6.6,6.8],[2.2,6.6,6.8]]);
  }else for(let j=0;j<3;j++){
   let y=-5+j*3
   plate(upper,j===2?steel:iron,[[y,6.7,7,s],[y+3,6.1,6.3],[y+6,3.1,4]])
   plate(upper,gold,[[y,6.8,7.2,s],[y+.85,6.8,7.2,s]])
  }
  panelSet(upper,shoulderPanels(mage,s));
  // Rarity changes the silhouette, not only the trim tint.
  if(armor>=2){
   plate(upper,steel,[[2,5.5,5.8,s*1.5],[6,8.2,7,s*2.4],[10,3.5,4,s*3]])
   plate(upper,gold,[[5,8.3,7.1,s*2.4],[6.2,8.3,7.1,s*2.4]])
  }
  if(armor>=3){
   rod(upper,gold,[s*4,6,1],[s*11,10,2],2.8,0)
   rod(upper,gem,[s*8,5,1],[s*11,10,2],.8,.15)
  }
  if(armor>=4){
   for(let j=0;j<3;j++)plate(thigh,j===1?gold:steel,[[-7-j*3,6.7,6.4,s*1.7],[-3-j*3,5.6,5.4,s*1.2]])
   oval(chest,gold,s*9,13,9,2.4,3,1.5)
  }
  if(armor>=5)rod(upper,gem,[s*6,7,-2],[s*11,13,-4],2.2,0)
  oval(arm,dark,0,0,0,4.25,4.4,4.3)
  plate(arm,steel,[[-14,3.35],[-6,4],[-2,4.8]])
  for(let y of [-13,-4])plate(arm,gold,[[y,y===-13?3.6:4.7],[y+1,y===-13?3.6:4.7]])
  oval(hand,leather,0,-1,0,3.4,4.4,3.7)
  for(let j=0;j<3;j++)oval(hand,iron,s*2.3,j*1.7-3,1,1.4,1,2.5)
 }

 const dual=style===1,guard=!mage&&style===2,pistol=!mage&&style===3,lance=mage&&style===2
 const grip=bone(limbs[1].hand),off=dual||guard?bone(limbs[0].hand):null
 if(guard){
  plate(off,gold,[[-21,1,1],[-12,12,3],[-2,17,4],[12,17,4],[18,4,2]])
  plate(off,iron,[[-18,1,1,0,2],[-10,11,2,0,3],[0,15,2,0,4],[11,15,2,0,4],[16,3,1,0,2]])
  for(let n of [-1,1]){
   rod(off,gold,[0,-15,5],[n*13,10,6],.65,1.1)
   rod(off,steel,[n*13,10,6],[0,3,7],1,.6)
   for(let j=0;j<3;j++)oval(off,gold,n*(10+j*1.5),-6+7*j,5,1.2,1.2,1.2)
  }
  oval(off,gold,0,2,6,5.5,6,2.5);oval(off,gem,0,2,8,3,4,1)
 }
 if(pistol){
  rod(grip,leather,[0,-9,-5],[0,5,6],3.3,3.8)
  oval(grip,gold,0,-8,-5,4,3.6,2)
  plate(grip,iron,[[-5,4,4,0,-6],[12,5,5,0,-6],[32,3.5,3.5,0,-6],[34,4,4,0,-6]])
  for(let y of [2,12,26,32])plate(grip,gold,[[y,5,5,0,-6],[y+2,5,5,0,-6]])
  plate(grip,dark,[[34,3,3,0,-6],[34.5,3,3,0,-6]])
  if(divine){for(let side of [-1,1]){rod(grip,divineEdge,[side*4,16,-8],[side*4,31,-8],.8,.4);rod(grip,gem,[side*4,30,-8],[side*6,34,-8],1.4,.1)}plate(grip,divineEdge,[[28,4.8,4.8,0,-6],[30,4.8,4.8,0,-6]],8)}
  for(let s of [-1,1]){
   oval(grip,steel,s*4,7,-6,3,5,5);oval(grip,gem,s*6.5,7,-6,1.3,2.8,2.8)
   rod(grip,gold,[s*3,11,-9],[s*2,32,-9],1,.5)
  }
 }else for(let h of dual?[grip,off]:[grip]){
  let bottom=mage&&!dual?-40:-11
  plate(h,leather,[[bottom,1.6],[10,1.5]])
  oval(h,gold,0,bottom,0,2.4,3,2.4)
  if(mage){
   let tip=dual?32:lance?66:54
   plate(h,gold,[[5,1.9],[tip-15,1.4],[tip-11,3.3]])
   for(let s of [-1,1]){rod(h,steel,[0,tip-13,0],[s*8,tip-2,0],2.8,1.5);rod(h,gold,[s*8,tip-2,0],[s*4,tip+11,0],1.5,.18)}
   plate(h,gem,[[tip-10,.2],[tip,4.2],[tip+(lance?24:9),.1]],6)
   if(lance)for(let s of [-1,1])rod(h,0xd1faff,[s*4,tip,0],[0,tip+24,0],1,.15)
   if(divine){for(let s of [-1,1]){rod(h,divineEdge,[s*3,tip-9,0],[s*10,tip+3,0],1.4,.4);rod(h,gem,[s*10,tip+3,0],[s*4,tip+11,0],1,.1)}plate(h,divineEdge,[[tip-15,3],[tip-13,3.4]],8)}
  }else{
   let tip=dual?46:guard?56:67
   plate(h,divine?divineEdge:0xdce6ef,[[9,divine?5.8:4.7,1.65],[16,divine?4.3:3.7,1.5],[tip-11,2.8,1.2],[tip,.12,.1,dual?5:0]],4)
   for(let s of [-1,1]){
    rod(h,gem,[0,10,s*1.65],[0,tip-11,s*1.25],.8,.2)
    rod(h,gold,[0,8,0],[s*11,12,0],2.6,.48)
   }
   oval(h,iron,0,9,0,3.6,4,2.2);oval(h,gem,0,9,2,1.5,2,.8)
   if(divine){for(let s of [-1,1]){rod(h,divineEdge,[s*8,11,0],[s*14,18,0],1.8,0);rod(h,gem,[s*3,18,0],[0,tip-9,0],.5,.1)}plate(h,divineEdge,[[6,3.4,2.3],[8,4,2.3]],8)}
  }
 }
 if(relic){
  const mark=mage?0x74fff0:0xffdd84
  for(let h of dual?[grip,off]:[grip]){
   oval(h,mark,0,6,4.2,3,3,2)
   for(let s of [-1,1])rod(h,gold,[s*2,3,4],[s*3,10,4],1.2,.4)
  }
  if(guard)oval(off,mark,0,3,10,4,4,1.7)
 }
 // Skin the mantle across the upper and lower joints.
 let base=vertices.length/3
 for(let j=0;j<=16;j++)for(let i=0;i<=20;i++){
  let u=i/10-1,t=j/16,shape=mantleShape(mage,u,t)
  vertex(cape,u*shape.width,shape.hem+t*t*2*cos(i*1.8),-10*t+1.5*cos(u*12)-1.2*u*u,
    shape.stripe?gold:silk,tail,min(1,max(0,(t-.24)*2.3)))
  if(i&&j){let k=base+j*21+i;indices.push(k-22,k-21,k,k-22,k,k-1)}
 }
 geo.setIndex(indices)
 for(let [name,a,n] of [['position',vertices,3],['color',colors,3],['skinWeight',weight,4],['surface',surface,2]])geo.setAttribute(name,new T.Float32BufferAttribute(a,n))
 geo.setAttribute('skinIndex',new T.Uint16BufferAttribute(skin,4));geo.computeVertexNormals()
 const material=new T.MeshStandardMaterial({vertexColors:true,metalness:1,roughness:1,side:T.DoubleSide})
 material.onBeforeCompile=s=>{
  s.vertexShader='attribute vec2 surface; varying vec2 vSurface;\n'+s.vertexShader.replace('#include <color_vertex>','#include <color_vertex>\nvSurface=surface;')
  s.fragmentShader='varying vec2 vSurface;\n'+s.fragmentShader.replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor *= vSurface.x;').replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\nmetalnessFactor *= vSurface.y;')
 }
 const body=new T.SkinnedMesh(geo,material)
 body.add(pelvis);body.bind(new T.Skeleton(bones));body.frustumCulled=false;body.castShadow=true
 const talisman=new T.Mesh(new T.OctahedronGeometry(4),new T.MeshBasicMaterial({color:gem}))
 talisman.visible=!!focusTier;body.add(talisman)
 const ease=x=>(x=min(1,max(0,x)),x*x*(3-2*x))
 let poseClock=0,poseStride=stride,blendRun=0,bank=0
 function pose(ground){
  const delta=max(0,min(.12,max(time-poseClock,Math.abs(stride-poseStride)/12.88)));poseClock=time;poseStride=stride;blendRun+=(speed-blendRun)*(1-Math.exp(-delta*18))
  // Lean into direction changes with damped shoulders and a delayed cape.
  const lateral=(sin(heading)*vx-cos(heading)*vy)/205
  bank+=(max(-1,min(1,lateral))-bank)*(1-Math.exp(-delta*12))
  const beat=weaponBeat(swing),a=beat.phase,motion=CombatArt.motion(beat,p.k,p.style,special>0),
    slash=motion.twist,force=motion.reach,sign=combo%2?1:-1,
    run=blendRun,t=stride,step=cos(t)*run,roll=dash>0&&!mage?1-dash/.235:0,tuck=sin(PI*roll),
    pitch=.055+.24*run+.25*motion.weight+.46*tuck-.19*motion.recoil,twist=-step*.22+sign*slash*(mage?.24:.56),
    support=sin(t+.24)*run, shift=motion.lead*.67-motion.recoil*4,
    h=48-run*(3.25+1.55*cos(2*t))-motion.weight*4-10*tuck
  pelvis.position.set(1.55*support,h,shift);pelvis.rotation.y=0
  chest.rotation.set(pitch,twist-.11*step,.055*support+.05*slash-.16*bank);chest.position.y=5+.43*sin(3*time)
  neck.rotation.set(-pitch*.65+.045*sin(2*time),-.72*twist,.04*step+.09*bank)
  cape.rotation.set(.12+.08*sin(time*4)+run*.24,-twist*.45+.22*bank,-.1*step)
  tail.rotation.set(.18+.19*sin(6*time)+.14*run,.14*cos(4*time),.09*sin(5*time))
  for(let {s,thigh,shin,foot,upper,arm,hand} of limbs){
   let u=(t/(2*PI)+(s<0?.5:0))%1,k=max(0,(u-.42)/.58),lift=sin(k*PI)**2*run,
    travel=(u<.42?21-100*u:-21+42*ease(k))*run/1.19,
    forward=run>.03?(cos(heading)*vx+sin(heading)*vy)/(hypot(vx,vy)||1):1,
    across=run>.03?(sin(heading)*vx-cos(heading)*vy)/(hypot(vx,vy)||1):0,
    // Project the stance displacement into model space. The torso can
    // move over the lead foot without dragging the ankle with it.
    z=travel*forward+6*s*(1-run)-shift-10*tuck,
    // Per-foot slope offset in rendering-space only. Never alter simulation position.
    localX=s*5.4+across*travel,localZ=z+shift+4,
    rise=ground&&dash<=0?(ground(p.x+1.19*(localX*sin(heading)+localZ*cos(heading)),p.y+1.19*(-localX*cos(heading)+localZ*sin(heading)))-ground(p.x,p.y))/1.39:0,
    slope=max(-5,min(10,rise)),
    len=h-4.8-14*lift-7*tuck-slope,bend=acos(min(.998,hypot(z,len)/46)),angle=atan2(-z,len)
   thigh.rotation.set(angle-bend,0,s*.05+(across*travel-1.55*support)/len);shin.rotation.x=2*bend;foot.rotation.set(-angle-bend+.62*lift,s*.09,-thigh.rotation.z)
   let reach=dual?(s===sign?force:.1*force):s>0?force:guard?.53+motion.brace*.35:mage?force*.87:0
   upper.rotation.set(.19+s*.58*step-.94*reach-.55*tuck,0,s*(.19+.23*force))
   arm.rotation.x=-.76-.21*run-.36*reach-.65*tuck
   if(pistol&&s===1){upper.rotation.x=-.3-1.06*force;arm.rotation.x=-.95+.72*force+.71*motion.recoil+.12*sin(PI*ease((a-.37)/.21))}
   if(lance&&s===1){upper.rotation.x-=.24*force;arm.rotation.x+=.28*force}
   // Lead with the shoulder and let the wrist settle after contact.
   const snap=sin(PI*ease((a-.36)/.38))*((dual?s===sign:s>0)?1:0)
   hand.rotation.x=.1+.19*snap
   upper.rotation.z+=s*(.14*reach-.09*snap)
   arm.rotation.x+=.20*snap-.12*motion.brace*reach
  }
  // Keep the blade axis independent of forearm flexion.
  body.rotation.set(roll*2*PI,PI/2-heading,0,'YXZ')
  body.position.set(p.x,0,p.y);body.scale.set(1.19,1.39,1.19)
  pelvis.position.y+=tuck*4
  for(let side of off?[1,-1]:[1]){
   const isShield=side<0&&guard,active=!dual||side===sign,f=active?force:0
   let pitchWeapon=mage?.16+.72*f:1.04+.38*f-.34*sign*slash
   let yawWeapon=mage?.48*side:dual?1.29*side*(1-f)+1.54*sign*slash*(active?1:.1):.79*side*(1-f)+1.85*sign*slash
   if(!mage&&!pistol&&active){
    const finish=sin(PI*ease((a-.36)/.42))
    yawWeapon-=sign*finish*(dual?.43:guard?.22:.55)
    pitchWeapon-=finish*.25
   }
   if(pistol){pitchWeapon=.62+.94*ease(a/.3)*(1-ease((a-.51)/.49))-.26*sin(PI*ease((a-.37)/.21));yawWeapon=.18-.22*force}
   if(lance){pitchWeapon=.48+1.05*f;yawWeapon=.4*(1-f)}
   const desired=new T.Quaternion().setFromEuler(isShield?new T.Euler(-.15,-.36,-.14):new T.Euler(pitchWeapon,yawWeapon,mage?-.12:.28*sign,'YXZ'))
   let local=new T.Quaternion(),l=limbs[side>0?1:0]
   for(let b of [pelvis,chest,l.upper,l.arm,l.hand])local.multiply(b.quaternion)
   ;(side>0?grip:off).quaternion.copy(local.invert().multiply(desired))
  }
  talisman.position.set(25*cos(time*2),61+4*sin(time*3),25*sin(time*2));talisman.rotation.y=time*3
 }
 return {body,pose,grip,off,dispose(){geo.dispose();body.material.dispose();body.skeleton.dispose();talisman.geometry.dispose();talisman.material.dispose()}}
}
