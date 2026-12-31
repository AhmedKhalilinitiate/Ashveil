import {champion} from './champion.js'
import * as T from 'three'
const {sin,cos,abs,max,min,hypot,PI}=Math
const V=T.Vector3
export function realm(canvas,rock,meadow){
const r=new T.WebGLRenderer({canvas,antialias:true,alpha:false,powerPreference:'high-performance'})
let cheap=false,slow=0,last=0,budgetRatio=.86
function economy(){cheap=true;r.shadowMap.enabled=false;lastW=0;floorMesh.material.needsUpdate=true;lambert.needsUpdate=true}
const scene=new T.Scene,cam=new T.PerspectiveCamera(38,1,5,5500),ray=new T.Raycaster
scene.background=new T.Color(0x26333e);scene.fog=new T.FogExp2(0x364756,.00032)
const hearthWarm=new T.Color(0xffbd76),hearthSky=new T.Color(0xa7c3cc),hearthGround=new T.Color(0x8b705c),hearthFog=new T.Color(0x536060)
const sun=new T.DirectionalLight(0xffe0af,3.15),sky=new T.HemisphereLight(0xc6defd,0x65595b,1.32)
scene.add(sun,sun.target,sky);sun.position.set(-600,920,-550)
r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap
sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);sun.shadow.normalBias=1.9;sun.shadow.bias=-.00045
Object.assign(sun.shadow.camera,{left:-700,right:700,bottom:-700,top:700,near:15,far:2600})
sun.shadow.camera.updateProjectionMatrix()
const torch=new T.PointLight(0xff8333,52000,350,1.8)
scene.add(torch)
const clamp=(v,a,b)=>max(a,min(v,b))
function elevation(x,z){if(crypt())return 0;
 const ridge=clamp((hypot(x,z)-125)/380,0,1)
 return ridge*(42*sin(x/187)*cos(z/163)-.063*z+18*sin(.013*x+.006*z)+16*cos(z/95))+clamp((-z-260)/450,0,1)*118+clamp((abs(x)-690)/480,0,1)*89
}
let seed=5273;function rand(){seed=seed*16807%2147483647;return seed/2147483647}
let tex=new T.Texture(rock);tex.wrapS=tex.wrapT=T.RepeatWrapping;tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4
let plane=new T.PlaneGeometry(5400,4400,148,122);plane.rotateX(-PI/2)
let pos=plane.attributes.position,colors=[],C=new T.Color
for(let i=0;i<pos.count;i++){
 let x=pos.getX(i),z=pos.getZ(i),h=elevation(x,z);pos.setY(i,h)
 const road=min(abs(z+sin(x/159)*57),abs(x+sin(z/122)*55),abs(hypot(x,z)-130))
 let region=x< -805?0xaac5aa:x>810?0xe19772:z< -460?0xbbddff:0x91ab92
 C.set(region).lerp(new T.Color(0xf6dfbb),clamp((92-road)/55,0,1)).multiplyScalar(.73+rand()*.21+.16*sin(x/128+z/80))
 colors.push(C.r,C.g,C.b);plane.attributes.uv.setXY(i,x/430,z/430)
}
plane.setAttribute('color',new T.Float32BufferAttribute(colors,3));plane.computeVertexNormals()
let moss=new T.Texture(meadow);moss.wrapS=moss.wrapT=T.RepeatWrapping;moss.colorSpace=T.SRGBColorSpace
let floorMesh=new T.Mesh(plane,new T.MeshStandardMaterial({map:tex,vertexColors:true,roughness:1}))
floorMesh.material.onBeforeCompile=shader=>{
 shader.uniforms.moss={value:moss}
 shader.fragmentShader='uniform sampler2D moss;\n'+shader.fragmentShader.replace('#include <map_fragment>',`
 #include <map_fragment>
 vec2 p=vMapUv*430.;
 float road=min(min(abs(p.y+sin(p.x/159.)*57.),abs(p.x+sin(p.y/122.)*55.)),abs(length(p)-130.));
 float edge=texture2D(moss,vMapUv*.67).g;
 float blend=smoothstep(52.,145.,road+edge*160.+sin(p.y*.06)*13.);
 vec3 forest=texture2D(moss,vMapUv*.78).rgb;
 float frost=smoothstep(410.,620.,-p.y),heat=smoothstep(660.,980.,p.x);
 float vegetation=blend*(1.-max(frost,heat));
 vec3 stone=diffuseColor.rgb;
 vec3 ice=mix(stone,stone*vec3(1.08,1.18,1.34)+vec3(.035,.055,.075),frost*.52);
 diffuseColor.rgb=mix(mix(ice,stone*vec3(1.19,.87,.67),heat*.43),forest*1.45,vegetation*.84);
 `)
}
// Keep the identical full-resolution plane for picking, but draw bounded tiles so
// the renderer can discard distant triangles at the same render resolution.
const terrainTiles=new T.Group;scene.add(terrainTiles)
const cols=148,rows=122,chunk=16;
for(let y0=0;y0<rows;y0+=chunk)for(let x0=0;x0<cols;x0+=chunk){
 const w=min(chunk,cols-x0),h=min(chunk,rows-y0),geo=new T.BufferGeometry
 for(let [name,attr] of Object.entries(plane.attributes)){
  const n=attr.itemSize,a=new Float32Array((w+1)*(h+1)*n)
  for(let j=0;j<=h;j++){
   const from=((y0+j)*(cols+1)+x0)*n
   a.set(attr.array.subarray(from,from+(w+1)*n),j*(w+1)*n)
  }
  geo.setAttribute(name,new T.BufferAttribute(a,n))
 }
 const idx=[]
 for(let j=0;j<h;j++)for(let i=0;i<w;i++){let a=j*(w+1)+i,b=a+w+1;idx.push(a,b,a+1,b,b+1,a+1)}
 geo.setIndex(idx);geo.computeBoundingSphere()
 const tile=new T.Mesh(geo,floorMesh.material);tile.receiveShadow=true;terrainTiles.add(tile)
}
floorMesh.receiveShadow=true
let batches={},dummy=new T.Object3D,lambert=new T.MeshLambertMaterial({flatShading:true}),fire=new T.MeshBasicMaterial()
const shapes={stone:new T.DodecahedronGeometry(1),block:new T.BoxGeometry(1,1,1),cone:new T.ConeGeometry(1,1,5),pillar:new T.CylinderGeometry(1,1,1,8),gem:new T.OctahedronGeometry(1),tile:new T.CylinderGeometry(1,1,1,36)}
function part(shape,x,y,z,w,h,d,col,rot=0,tilt=0,hot=false){
 let k=shape+(hot?'!':'')+'|'+Math.floor(x/340)+','+Math.floor(z/340)
 dummy.position.set(x,y,z);dummy.rotation.set(0,rot,tilt);dummy.scale.set(w,h,d);dummy.updateMatrix()
 ;(batches[k]??=[]).push([dummy.matrix.clone(),new T.Color(col)])
}
let lightSpots=[]
function pillar(x,z,h=110,flame=false){
 let y=elevation(x,z)
 for(let [level,size,height] of [[0,25,14],[14,21,9],[22,15,h-25],[h-8,19,9],[h,23,7]]){
 part('pillar',x,y+level+height/2,z,size,height,size,0x414450,.392)}
 for(let a=0;a<6.28;a+=PI/2)part('block',x+cos(a)*15,y+h*.55,z+sin(a)*15,6,h*.72,6,0x898279)
 for(let s of [-1,1]){part('block',x+s*9,y+h*.52,z+13,2,h*.6,3,0xceb077);part('gem',x+s*9,y+h*.76,z+14,4,9,3,0xe9ae49)}
 for(let j of [25,h-9])part('pillar',x,y+j,z,18,3,18,0xa87b44)
 if(flame){part('pillar',x,y+h+11,z,18,10,18,0x56311b);part('gem',x,y+h+30,z,11,21,11,0xffaa33,0,.12,true);lightSpots.push([x,h+28,z])}
 else part('cone',x,y+h+43,z,21,78,21,0x333745)
}
function gate(x,z){
 let y=elevation(x,z)
 for(let s of [-1,1]){
 pillar(x+s*88,z,152);pillar(x+s*145,z+18,76,true)
 for(let j=0;j<7;j++)part('block',x+s*(185+j*32),elevation(x+s*(185+j*32),z)+27,z,31,58+rand()*45,38,0x464752)
 for(let j=0;j<7;j++){let a=j*.225
 part('block',x+s*cos(a)*84,y+128+sin(a)*91,z,30,21,44,0x706d66,0,s*a)}
 }
 part('gem',x,y+220,z+24,13,24,9,0xffbd54,0,0,true)
}
gate(0,-389);gate(0,-1080)
for(let x of [-1,1])for(let z of [-1,1]){
 pillar(x*161,z*148,z<0?92:48,true)
 pillar(x*353,z*260,65+rand()*95)
}
part('tile',0,0,0,121,6,121,0x28282a)
for(let j=0;j<32;j++){
 let a=j*PI/16
 part('block',sin(a)*115,4,cos(a)*115,21,4,12,0x9a8762,a)
 part('block',sin(a)*76,3.6,cos(a)*76,3,2,j%2?29:61,0xbb9349,a)
}
for(let rad of [29,47,97,106]){
 let ring=new T.Mesh(new T.TorusGeometry(rad,1.5,5,60),new T.MeshBasicMaterial({color:0xb79358}));ring.userData.ring=true;ring.rotation.x=PI/2;ring.position.y=5;scene.add(ring)}
for(let n=0;n<2850;n++){
 let x=(rand()-.5)*4330,z=(rand()-.5)*3150,y=elevation(x,z)
 if(hypot(x,z)<180||min(abs(z+sin(x/159)*57),abs(x+sin(z/122)*55))<85)continue
 let k=rand(),side=abs(x)>1550||abs(z)>1130
 if(k<.14&&(side||abs(x)>296&&rand()<.41)){
 let h=side?140+rand()*180:40+rand()*63
 part('pillar',x,y+h*.21,z,5,h*.62,5,0x43332a)
 for(let j=0;j<4;j++)part('cone',x,y+h*(.38+.15*j),z,h*(.27-.042*j),h*.52,h*(.25-.04*j),[0x162928,0x20382f,0x273f35,0x385145][j],rand()*3,.05)
 }else if(k<.42){
 let w=side?65+rand()*90:5+rand()*24
 part('stone',x,y,z,w,w*(.48+rand()),w*.88,rand()<.5?0x414447:0x6b6b62,rand()*5,rand())
 }else{
 let col=rand()<.5?0x777039:0x455932
 for(let j=0;j<4;j++)part('cone',x+rand()*15,y+4,z+rand()*14,2,9+rand()*16,2,col,rand()*5,rand()-.5)
 }}
for(let i=0;i<85;i++){
 let x=rand()*2820-1410,z=rand()*1900-950
 if(hypot(x,z)<460||min(abs(x),abs(z))<80)continue
 if(i%3===0)pillar(x,z,rand()*90+40,i%2===0)
 else for(let j=0;j<6;j++)part('gem',x+rand()*40,elevation(x,z)+14,z+rand()*25,7,20+rand()*38,7,x< -800?0x83ff99:x>820?0xff7034:0x69bcff,rand()*5,rand()-.5,false)
}
// Low plants and weathered flagstones follow the roads without blocking movement.
for(let i=0;i<690;i++){
 let z=rand()*2220-1110,x=(rand()>.5?1:-1)*(63+rand()*132)-sin(z/122)*55
 if(i%2)[x,z]=[z*1.35,x]
 let d=hypot(x,z)
 if(d<129||d>1700)continue
 let y=elevation(x,z),cold=z< -580,ochre=x>680
 if(i%8===0){
  part('block',x,y-1,z,9+rand()*17,4,9+rand()*13,0x645f53,rand()*.8,.09)
  continue
 }
 let grass=cold?0x758b92:ochre?0x864335:rand()<.45?0x65753d:0x3a532b
 for(let j=-2;j<=2;j++){
  let a=rand()*6,t=8+rand()*18
  part('cone',x+j*2,y+t*.29,z+sin(a)*4,1.8,t,2.6,grass,a,j*.41)
 }
 if(i%4===0)for(let j=0;j<3;j++)
  part('gem',x+j*4-4,y+8+rand()*7,z+rand()*6,2,3,2,cold?0xb0deed:ochre?0xe28737:i%3?0xb88a40:0xb74b52,rand()*5,.5)
}
for(let j=0;j<44;j++){
 let a=j*PI/22,x=cos(a)*134,z=sin(a)*134
 if(min(abs(x),abs(z))<33)continue
 part('block',x,1,z,12,3,17,0x584b41,-a,.02)
 if(j%3===0)part('gem',x,3,z,3,4,3,0xffd280,0,0,true)
}
const tomb=new T.Group()
const slate=new T.MeshStandardMaterial({color:0x454455,roughness:.78}),gold=new T.MeshStandardMaterial({color:0xc59146,metalness:.4}),stone=new T.MeshStandardMaterial({color:0x232432}),ember=new T.MeshBasicMaterial({color:0xffad42})
const tombBatches=new Map
function piece(shape,x,y,z,w,h,d,material,rot=0,tilt=0){
 let key=shape+material.id
 if(!tombBatches.has(key))tombBatches.set(key,{shape,material,items:[]})
 dummy.position.set(x,y,z);dummy.scale.set(w,h,d);dummy.rotation.set(0,rot,tilt);dummy.updateMatrix();tombBatches.get(key).items.push(dummy.matrix.clone())
}
for(let j of [-1,1]){
 for(let i=-7;i<=7;i++){
 let x=50*i
 if(abs(i)>1)for(let k=0;k<(j<0?4:1);k++)piece('block',x,k*35+12,j*288,49,34,34,(i+k)%2?slate:stone)
 if(abs(i)<6)for(let k=0;k<3;k++)piece('block',j*380,k*32+12,x,36,31,49,(i+k)%2?slate:stone)
 }
 for(let x of [-76,76]){
 piece('pillar',x,84,-268,19,168,19,slate)
 for(let y of [20,121,150])piece('pillar',x,y,-268,24,6,24,gold)
 piece('cone',x,193,-268,24,64,24,stone)
 piece('block',x*.5,152,-269,99,17,27,gold,0,x>0?-.54:.54)
 }
 for(let z of [-100,110]){
 let x=j*188
 piece('pillar',x,42,z,19,84,19,slate)
 for(let y of [8,69,85])piece('pillar',x,y,z,26,7,26,gold)
 piece('gem',x,107,z,12,20,12,ember)
 for(let m of [-1,1])piece('cone',x+m*18,99,z,4,30,4,gold)
 }
}
for(let j=0;j<28;j++){
 let a=j*PI/14
 piece('block',sin(a)*118,1,cos(a)*118,25,3,10,gold,a)
 piece('block',sin(a)*86,1,cos(a)*86,3,3,j%2?16:48,slate,a)
}
for(let s of [-1,1]){
 for(let i=0;i<8;i++){
  let x=s*(117+i*32)
  for(let j=0;j<4;j++)piece('stone',x+rand()*17,1,-259+rand()*35,6+rand()*13,4+rand()*17,8+rand()*11,stone,rand()*4,.26)
  if(i%3===0)for(let j=0;j<4;j++){
   let h=9+rand()*22,X=x+j*5,z=-228+rand()*14
   piece('pillar',X,h/2,z,2,h,2,gold);piece('gem',X,h+3,z,1.6,4,1.6,ember)
  }
 }
 for(let z of [-160,0,163]){
  let x=s*349
  piece('block',x,17,z,30,34,66,stone,.12)
  piece('block',x,39,z,37,11,72,slate,.12)
  piece('block',x,46,z,19,3,4,gold)
  piece('block',x,46,z,4,3,34,gold)
 }
}
for(let {shape,material,items} of tombBatches.values()){
 const mesh=new T.InstancedMesh(shapes[shape],material,items.length)
 items.forEach((mat,i)=>mesh.setMatrixAt(i,mat));mesh.castShadow=true;mesh.receiveShadow=true;tomb.add(mesh)
}
const paving=new T.PlaneGeometry(780,590);paving.rotateX(-PI/2)
const uv=paving.attributes.uv
for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*2.6,uv.getY(i)*2)
let pavement=new T.Mesh(paving,new T.MeshStandardMaterial({map:tex,color:0x837b83}));pavement.receiveShadow=true;tomb.add(pavement)
let seal=new T.Mesh(new T.BoxGeometry(119,129,10),new T.MeshBasicMaterial({transparent:true,opacity:.5,color:0x6c98ff}));seal.position.set(0,63,-270);tomb.add(seal)
scene.add(tomb)

const court=new T.Group()
scene.add(court)
const ochre=new T.MeshStandardMaterial({color:0x926344,roughness:.97}), basalt=new T.MeshStandardMaterial({color:0x373142}),sunstone=new T.MeshBasicMaterial({color:0xffbc69})
const slabs=new Map()
function slab(shape,mat,x,y,z,w,h,d,a=0,t=0){
 let id=shape+mat.id
 if(!slabs.has(id))slabs.set(id,{shape,mat,all:[]})
 dummy.position.set(x,y,z);dummy.rotation.set(0,a,t);dummy.scale.set(w,h,d);dummy.updateMatrix();slabs.get(id).all.push(dummy.matrix.clone())
}
for(let j=0;j<32;j++){
 let a=j*PI/16,x=sin(a)*386,z=cos(a)*300
 for(let k=0;k<3;k++)slab('block',k===1?ochre:basalt,x,5+k*14,z,78,13,32,a)
 if(j%3===1){
 let h=z>100?52:137
 slab('block',ochre,x,h/2,z,28,h,28,a);slab('block',ochre,x,h,z,68,22,30,a)
 slab('block',gold,x,h-11,z,34,4,32,a)}
 for(let k of [78,122,218])slab('block',k===122?gold:ochre,sin(a)*k,1,cos(a)*k, k*.18,2,k===122?5:14,a)
 if(!(j%4))slab('gem',sunstone,sin(a)*97,3,cos(a)*97,4,2,15,a)
}
for(let x of [-154,154]){
 slab('block',ochre,x,50,-55,36,104,33)
 slab('block',basalt,x,8,-55,52,16,46)
 slab('block',ochre,x,110,-55,88,23,38)
 for(let s of [-1,1]){
 slab('block',gold,x+s*13,59,-37,2,76,2)
 slab('block',basalt,x+s*9,75,-36,4,22,4,0,s*.82)
 slab('block',sunstone,x+s*9,48,-36,2,22,4,0,-s*.82)}
 slab('gem',sunstone,x,109,-34,7,10,4)
}
for(let {shape,mat,all} of slabs.values()){
 let mesh=new T.InstancedMesh(shapes[shape],mat,all.length);all.forEach((m,i)=>mesh.setMatrixAt(i,m));mesh.castShadow=mesh.receiveShadow=true;court.add(mesh)
}
let tiles=pavement.clone();tiles.material=pavement.material.clone();tiles.material.color.setHex(0xc39c73);court.add(tiles)
// The Orrery. Static brass instruments share instance batches.
const skyHall=new T.Group(),lens=new T.Group()
scene.add(skyHall);skyHall.add(lens)
let disk=pavement.clone();disk.material=pavement.material.clone();disk.material.color.setHex(0x4d5072);skyHall.add(disk)
const azur=new T.MeshBasicMaterial({color:0x7adfe7}),nightStone=new T.MeshStandardMaterial({color:0x29243f,metalness:.36,roughness:.49})
slabs.clear()
for(let i=0;i<96;i++){
 let a=i*PI/48,s=sin(a),c=cos(a)
 for(let rad of [73,96,165,228,245]){
  slab('block',gold,s*rad,1,c*rad,rad*.067,1.5,rad===165?4:1.6,a)
 }
 slab('block',i%8?ochre:azur,s*207,1,c*207,i%8?2:5,2,i%8?10:31,a)
 if(i%8===0){
  slab('gem',sunstone,s*120,2,c*120,4,2,14,a)
  slab('block',gold,s*130,1,c*130,1,2,65,a)
 }
}
for(let side of [-1,1]){
 for(let j=-5;j<=5;j++){
  let x=j*70,z=side*285
  slab('block',nightStone,x,5,z,69,17,27)
  slab('block',gold,x,15,z,69,3,25)
  if(side<0&&j%2===0){
   let h=j?134:52
   slab('pillar',basalt,x,h*.5,z,16,h,16)
   for(let y of [23,h-12,h])slab('pillar',gold,x,y,z,19,4,19)
   slab('gem',j<0?sunstone:azur,x,h+21,z,11,23,11)
  }
 }
 for(let j=-4;j<=4;j++){
  slab('block',nightStone,side*365,5,61*j,25,15,60)
  slab('block',gold,side*365,14,61*j,24,2,59)
 }
 slab('tile',basalt,207*side,4,-42,46,8,46)
 slab('tile',gold,207*side,9,-42,39,2,39)
 slab('tile',nightStone,207*side,11,-42,34,3,34)
 slab('gem',side<0?sunstone:azur,207*side,22,-42,9,13,9)
}
for(let {shape,mat,all} of slabs.values()){
 let mesh=new T.InstancedMesh(shapes[shape],mat,all.length)
 all.forEach((m,i)=>mesh.setMatrixAt(i,m));mesh.receiveShadow=true;skyHall.add(mesh)
}
lens.position.set(0,126,-300)
for(let i=0;i<3;i++){
 let band=new T.Mesh(new T.TorusGeometry(69+i*18,2,6,56),gold)
 band.rotation.x=.5*i;band.rotation.y=.55*i;lens.add(band)
}
let starCore=new T.Mesh(new T.IcosahedronGeometry(25,1),azur.clone());lens.add(starCore)
let stars=[]
for(let i=0;i<1600;i++){
 let x=rand()*2600-1300,z=rand()*2200-1100
 if(abs(x)>390||abs(z)>310)stars.push(x,-100-rand()*190,z)
}
const skyPoints=new T.BufferGeometry()
skyPoints.setAttribute('position',new T.Float32BufferAttribute(stars,3))
skyHall.add(new T.Points(skyPoints,new T.PointsMaterial({size:3,color:0xffdfba})))
// Build the current landscape on demand. Reuse geometry and release instance buffers.
let outer=new T.Group(),lastLand=-1
scene.add(outer)
const landRock=new T.MeshStandardMaterial({color:0x403b46,flatShading:true})
const leaves=new T.MeshStandardMaterial({color:0x204b42,flatShading:true})
const mineral=new T.MeshBasicMaterial({color:0xff9852})
const soil=pavement.clone();soil.material=pavement.material.clone()
function landscape(id){
 if(id===lastLand)return
 lastLand=id
 for(let obj of outer.children)if(obj.isInstancedMesh)obj.dispose()
 outer.clear();slabs.clear()
 const flood=id===3
 landRock.color.setHex([0x51473e,0x503636,0x425676,0x375462][id])
 leaves.color.setHex([0x275640,0x772f23,0x85b7cc,0x498187][id])
 mineral.color.setHex([0xf4cc72,0xff6b2d,0x71dbff,0x61e3da][id])
 soil.material.color.setHex([0x718759,0xae6741,0x8aabc4,0x346175][id])
 soil.material.map=id===0?moss:tex;outer.add(soil)
 for(let j=0;j<110;j++){
  let a=j*.05712,c=cos(a),s=sin(a),d=max(abs(c)/365,abs(s)/275)
  let x=c/d,z=s/d,k=sin(j*37)**2
  if(flood){
   slab('block',landRock,x,6,z,30,16,28,a)
   slab('block',gold,x,15,z,30,2,28,a)
  }else{
   slab('stone',landRock,x,2,z,18+12*k,10+24*k,20,a)
   if(j%4===0&&z<200){
    let h=61+101*k
    if(id===0){
     slab('pillar',landRock,x,h*.36,z,8,h*.72,8)
     for(let i=0;i<3;i++)slab('cone',leaves,x,h*(.52+.22*i),z,36-6*i,h*.64,36-6*i,a)
    }else for(let i=-1;i<=1;i++){
     slab('gem',i?landRock:leaves,x+17*i,h*.25,z,12,h*(i?.46:.74),15,a,-i*.25)
     if(!i)slab('gem',mineral,x+1,h*.42,z+14,3,h*.32,3)
    }
   }
  }
 }
 if(flood){
  for(let side of [-1,1]){
   for(let y of [-100,110]){
    let x=side*188
    for(let [h,r] of [[5,25],[12,21],[98,18]])slab('pillar',gold,x,h,y,r,5,r)
    slab('pillar',landRock,x,53,y,16,85,16)
    slab('gem',mineral,x,107,y,8,19,8)
    for(let j=0;j<4;j++)slab('block',mineral,x,30+j*13,y+16,9,3,3)
   }
   for(let i=0;i<9;i++)slab('block',leaves,side*265,1,-221+i*55,155,2,50)
   slab('block',gold,side*180,2,0,4,2,515)
  }
  for(let j=-3;j<=3;j++){
   let x=j*94
   slab('pillar',landRock,x,58,-289,18,120,18)
   slab('block',gold,x,110,-289,42,7,42)
   if(j<3)for(let k=0;k<13;k++){
    let a=k*PI/12
    slab('block',k===6?mineral:landRock,x+47+cos(a)*47,105+sin(a)*47,-289,18,13,24,0,a)
   }
  }
 }else{
  for(let i=0;i<210;i++){
   let x=sin(i*71)*332,z=cos(i*43)*244
   if(abs(x-56*sin(z*.024))<58)continue
   slab('stone',i%3?landRock:leaves,x,0,z,2+i%7,1+i%5,3+i%6,i)
  }
  for(let i=-8;i<=8;i++){
   let z=i*29,x=56*sin(z*.024)
   for(let j=-1;j<=1;j++)slab('block',landRock,x+26*j,.4,z+j*5,22,1.2,23,i*.14+j*.21)
  }
  for(let s of [-1,1]){
   slab('block',landRock,79*s,56,-272,32,112,33)
   slab('block',gold,79*s,98,-272,38,6,36)
   slab('gem',mineral,79*s,127,-272,11,26,11)
   slab('block',mineral,79*s,65,-254,4,44,3)
  }
 }
 for(let {shape,mat,all} of slabs.values()){
  let obj=new T.InstancedMesh(shapes[shape],mat,all.length)
  all.forEach((matrix,i)=>obj.setMatrixAt(i,matrix))
  obj.receiveShadow=true;obj.castShadow=true;outer.add(obj)
 }
}
let scenery=new T.Group;scene.add(scenery)
for(let [key,items] of Object.entries(batches)){
 let id=key.split('|')[0]
 let mesh=new T.InstancedMesh(shapes[id.replace('!','')],id.endsWith('!')?fire:lambert,items.length)
 items.forEach(([m,c],i)=>{mesh.setMatrixAt(i,m);mesh.setColorAt(i,c)});mesh.castShadow=true;mesh.receiveShadow=true;scenery.add(mesh)
}
// One opaque inlaid compass/road motif, batched as a single static mesh.
// No change to collision, pathfinding, terrain or the pick surface.
const sunfallArt=new T.Group();scene.add(sunfallArt)
const motifPos=[],motifColor=[]
for(let {c,v} of sunfallFacets){
 let color=new T.Color(c)
 for(let i=1;i<v.length-1;i++)for(let j of [0,i,i+1]){
  let [x,z]=v[j];motifPos.push(x,hypot(x,z)<111?6:elevation(x,z)+3,z);motifColor.push(color.r,color.g,color.b)
 }
}
const motifGeo=new T.BufferGeometry()
motifGeo.setAttribute('position',new T.Float32BufferAttribute(motifPos,3));motifGeo.setAttribute('color',new T.Float32BufferAttribute(motifColor,3));motifGeo.computeVertexNormals()
const motifMesh=new T.Mesh(motifGeo,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}));sunfallArt.add(motifMesh)
// Godfall: chamber-sized rock-cut vault with a repeating stone arch and mineral strata.
const cavern=new T.Group;scene.add(cavern);cavern.visible=false;
const caveRock=new T.MeshStandardMaterial({color:0x5c5346,roughness:.96}),caveCrystal=new T.MeshBasicMaterial({color:0xf0b86b}),caveSlate=new T.MeshStandardMaterial({color:0x343238,roughness:.87});
const caveFloor=pavement.clone();caveFloor.material=pavement.material.clone();cavern.add(caveFloor);
const caveBatch=new Map;
function cavePart(shape,mat,x,y,z,w,h,d,a=0,t=0){
 let key=shape+mat.id;if(!caveBatch.has(key))caveBatch.set(key,{shape,mat,arr:[]});
 dummy.position.set(x,y,z);dummy.scale.set(w,h,d);dummy.rotation.set(0,a,t);dummy.updateMatrix();caveBatch.get(key).arr.push(dummy.matrix.clone())
}
for(let side of [-1,1]){
 for(let j=0;j<12;j++){let z=-260+j*46,h=55+(j%3)*17;
  cavePart('stone',caveRock,side*367,h*.45,z,33,h,32,j*.65);
  if(j%2===0)cavePart('cone',caveSlate,side*345,105,z,16,75,18,j*.3,side*.35);
  if(j%3===0)cavePart('gem',caveCrystal,side*335,27,z,8,36,7,j*.4,side*.15);
 }
 for(let i=0;i<5;i++){let a=i*.22;let x=side*cos(a)*88,y=130+sin(a)*94;
  cavePart('block',caveRock,x,y,-264,31,25,45,0,side*a)
 }
 cavePart('pillar',caveSlate,side*88,65,-264,25,130,25);
 cavePart('gem',caveCrystal,side*119,95,-249,8,28,8);
}
for(let j=0;j<12;j++)cavePart('stone',caveRock,-330+j*60,22,-282,35,54,36,j*.7);
for(let j=0;j<18;j++){let a=j*PI/9;cavePart('block',caveSlate,cos(a)*110,1,sin(a)*110,13,2,21,a)}
for(let {shape,mat,arr} of caveBatch.values()){let mesh=new T.InstancedMesh(shapes[shape],mat,arr.length);arr.forEach((x,i)=>mesh.setMatrixAt(i,x));mesh.receiveShadow=true;cavern.add(mesh)}
// Godfall chamber identity: original static architectural detail, one batched
// vertex-colored mesh per room. Decorations sit outside the fighting lanes.
const caveIdentity=[];
for(let stage=0;stage<3;stage++){
 // The final room's existing crystalline silhouette remains unchanged:
 // additional architectural mesh failed the measured landscape frame gate.
 if(stage===2){caveIdentity.push(new T.Group());continue}
 let pos=[],cols=[];
 const add=(shape,x,y,z,w,h,d,tint,rot=0,tilt=0)=>{
  let source=shapes[shape],geometry=source.index?source.toNonIndexed():source.clone(),a=geometry.attributes.position,normal=geometry.attributes.normal,color=new T.Color(tint),v=new T.Vector3,n=new T.Vector3,nm=new T.Matrix3;
  dummy.position.set(x,y,z);dummy.scale.set(w,h,d);dummy.rotation.set(0,rot,tilt);dummy.updateMatrix();nm.getNormalMatrix(dummy.matrix);
  for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i).applyMatrix4(dummy.matrix);n.fromBufferAttribute(normal,i).applyNormalMatrix(nm);let light=.55+.45*max(0,n.y*.83-n.x*.4-n.z*.39);pos.push(v.x,v.y,v.z);cols.push(color.r*light,color.g*light,color.b*light)}
  geometry.dispose()
 };
 if(stage===0){
  // Stone reliquaries, weathered carved lid and bronze seal plates.
  for(let side of [-1,1])for(let z of [-150,28,180]){
   let x=side*299;
   add('block',x,17,z,48,32,75,0x7d6b55);
   add('block',x,35,z,52,6,80,0x9d876b);
   add('block',x,39,z,33,4,62,0x5a4c3d);
   add('gem',x,42,z-15,8,4,9,0xb9975e);
   for(let j=-1;j<=1;j++)add('block',x,38,z+23+j*10,24,3,3,0xc8ad76);
  }
  for(let side of [-1,1]){
   add('block',side*212,72,-260,95,130,16,0x74634f);
   for(let j=0;j<3;j++)add('block',side*212,42+j*30,-249,67,4,3,0xc4a979);
   add('gem',side*212,109,-245,15,22,4,0xe1ba73);
  }
 }else if(stage===1){
  // Narrow wall-side runoff channels and bronze sluice relief.
  for(let side of [-1,1]){
   add('block',side*310,2,0,45,3,460,0x23373f);
   add('block',side*310,4,0,29,2,453,0x315e64);
   for(let x of [side*285,side*335])add('block',x,7,0,5,8,465,0x776f54);
   for(let z of [-170,-40,90,220]){
    add('block',side*310,15,z,52,27,14,0x53656a);
    add('block',side*310,30,z,39,3,12,0xa98d5b);
   }
   add('pillar',side*174,55,-261,22,110,22,0x52676c);
   add('pillar',side*174,111,-261,30,9,30,0xa59168);
   add('gem',side*174,125,-250,12,30,12,0x8bd5be);
  }
 }else{
  // Fractured celestial court: fallen obelisks, arc fragments and star relief.
  for(let side of [-1,1]){
   for(let z of [-164,68]){
    add('stone',side*306,18,z,34,22,34,0x544457);
    add('pillar',side*305,56,z,15,75,15,0x8e6b89,.2,side*.23);
    add('gem',side*287,105,z,16,42,14,0xb080b1,.3,side*.27);
   }
   for(let j=0;j<5;j++){
    let a=(j+1)*.21;
    add('block',side*(188+cos(a)*56),111+sin(a)*60,-265,28,12,18,0x9e7199,0,side*a);
   }
   add('gem',side*219,65,-249,18,34,5,0xe1b8cf);
  }
  for(let j=0;j<14;j++){let a=j*PI/7;if(Math.abs(cos(a))>.72)add('block',cos(a)*274,2,sin(a)*218,22,3,9,0x876483,a)}
 }
 const geo=new T.BufferGeometry;
 geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setAttribute('color',new T.Float32BufferAttribute(cols,3));geo.computeVertexNormals();
 const mesh=new T.Mesh(geo,new T.MeshBasicMaterial({vertexColors:true}));mesh.visible=false;cavern.add(mesh);caveIdentity.push(mesh)
}
let count=0,geo=new T.BufferGeometry,verts=new Float32Array(540000),tints=new Float32Array(540000)
geo.setAttribute('position',new T.BufferAttribute(verts,3).setUsage(T.DynamicDrawUsage));geo.setAttribute('color',new T.BufferAttribute(tints,3).setUsage(T.DynamicDrawUsage))
let people=new T.Mesh(geo,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}));people.frustumCulled=false;
let silhouette
const through=new T.MeshBasicMaterial({color:0xffe2ab,depthFunc:T.GreaterDepth,depthWrite:false,transparent:true,opacity:.24,side:T.FrontSide})
people.castShadow=true;people.renderOrder=2;scene.add(people)
const ring=new Float32Array(42),circles={}
for(let n of [5,7])circles[n]=Array.from({length:n},(_,i)=>[cos(2*PI*i/n),sin(2*PI*i/n)])
const faces=(who,ang,scale,roll)=>{let h=elevation(who.x,who.y)+3-(who.arrival>0?(who.type===4?182:102)*min(1,who.arrival/(who.type===4?.92:.48))**1.45:0),s=sin(ang),c=cos(ang),co=cos(roll),si=sin(roll)
 const emit=(pts,col,luma)=>{
 if(who===p){
 let [a,b,d]=pts,ax=b[0]-a[0],ay=b[1]-a[1],az=b[2]-a[2],bx=d[0]-a[0],by=d[1]-a[1],bz=d[2]-a[2],
 nx=ay*bz-az*by,ny=az*bx-ax*bz,nz=ax*by-ay*bx,n=hypot(nx,ny,nz)||1,
 X=(nx*s+ny*c)/n,Y=nz/n,Z=(ny*s-nx*c)/n,flip=Y+Z<0?-1:1,
 key=max(0,flip*(-X*.56+Y*.79-Z*.25)),rim=(1-min(1,Math.abs(Y+Z)*.707))**3
 luma=.66+.61*key+.48*rim+.37*max(0,flip*(Y*.91+Z*.41))**15+swing*.45
 }
 for(let j=1;j<pts.length-1;j++){
 for(let k of [0,j,j+1]){
 let [x,b,z]=pts[k],f=b*co+(z-39)*si,u=39+(z-39)*co-b*si-(who.died!==undefined?max(0,time-who.died-.2)*91:0)
 if(count>=verts.length-3)return;verts[count]=who.x+scale*(x*s+f*c);verts[count+1]=h+scale*u*1.17;verts[count+2]=who.y+scale*(f*s-x*c)
 let light=luma*luma/60516
 tints[count++]=col[0]*col[0]*light;tints[count++]=col[1]*col[1]*light;tints[count++]=col[2]*col[2]*light
 }}
 }
 // Reuse two rings and transform each endpoint once before expanding the triangles.
 const sink=who.died!==undefined?max(0,time-who.died-.2)*91:0
 emit.limb=(a,b,r,q,col,flat,jump,hit)=>{
  const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],len=hypot(dx,dy,dz)||1,span=hypot(dy,dz)
  const uy=span?dz/span:1,uz=span?-dy/span:0,vx=-span/len,vy=-dx*uz/len,vz=dx*uy/len
  const sides=cheap?5:7,table=circles[sides]
  for(let i=0;i<sides;i++){
   const u=table[i][0]*flat,v=table[i][1],x=v*vx,y=uy*u+vy*v,z=uz*u+vz*v
   for(let j=0;j<2;j++){
    let pt=j?b:a,radius=j?q:r,k=(j*sides+i)*3
    let X=pt[0]+x*radius,Y=pt[1]+y*radius
    ring[k]=who.x+scale*(X*s+Y*c);ring[k+1]=h+scale*(pt[2]+jump+z*radius-sink)*1.17;ring[k+2]=who.y+scale*(Y*s-X*c)
   }
  }
  const red=col[0]*col[0]/60516,green=col[1]*col[1]/60516,blue=col[2]*col[2]/60516
  function vertex(i,l){
   let k=i*3
   verts[count]=ring[k];tints[count++]=red*l
   verts[count]=ring[k+1];tints[count++]=green*l
   verts[count]=ring[k+2];tints[count++]=blue*l
  }
  if(count+36*sides>verts.length)return
  for(let i=0;i<sides;i++){
   let j=(i+1)%sides,l=(.79+.36*(table[i][1]*c+table[i][0]*s)+hit)**2
   vertex(i,l);vertex(j,l);vertex(j+sides,l)
   vertex(i,l);vertex(j+sides,l);vertex(i+sides,l)
   if(i&&j){
    if(r){let t=(.65+hit)**2;vertex(0,t);vertex(i,t);vertex(j,t)}
    if(q){let t=(1.22+hit)**2;vertex(sides,t);vertex(sides+i,t);vertex(sides+j,t)}
   }
  }
 }
 return emit
}
const projected=new V
function point(x,y,h=0){projected.set(x,elevation(x,y)+h,y).project(cam);return [(1+projected.x)*W/2,(1-projected.y)*H/2]}
function pick(x,y){
 ray.setFromCamera(new T.Vector2(x*2/W-1,1-y*2/H),cam)
 let found=ray.intersectObject(crypt()?pavement:floorMesh,false)[0];if(found)return {x:found.point.x,y:found.point.z}
 let a=ray.ray,t=(elevation(cx,cy)-a.origin.y)/a.direction.y,v=new V
 for(let i=0;i<7;i++){a.at(t,v);t=(elevation(v.x,v.z)-a.origin.y)/a.direction.y}
 return {x:v.x,y:v.z}
}
let lastW,lastH
const shadowCanvas=document.createElement("canvas")
shadowCanvas.width=shadowCanvas.height=64
let ctx=shadowCanvas.getContext("2d"),fade=ctx.createRadialGradient(32,32,1,32,32,32)
fade.addColorStop(0,"#09050ae6");fade.addColorStop(1,"#09050a00");ctx.fillStyle=fade;ctx.fillRect(0,0,64,64)
const contact=new T.Mesh(new T.PlaneGeometry(68,46),new T.MeshBasicMaterial({map:new T.CanvasTexture(shadowCanvas),transparent:true,depthWrite:false}))
contact.rotation.x=-PI/2;scene.add(contact)
let model,signature,trail=[],lastHero,oldZoom
const vertex=new V()
function begin(){
 if(oldZoom!==Z||lastHero!==p||!swing)trail=[];oldZoom=Z;lastHero=p;const sig=[p.k,...[1,0,2].map(i=>p.worn[i]?p.worn[i][1]+1:0),p.style,relicBound()]
 if(signature!==sig.join()){trail=[];
   if(model){scene.remove(model.body);model.dispose()}
   signature=sig.join();model=champion(...sig);scene.add(model.body)
   silhouette=new T.SkinnedMesh(model.body.geometry,through)
   silhouette.bind(model.body.skeleton,model.body.bindMatrix)
   silhouette.frustumCulled=false;silhouette.renderOrder=6
   model.body.add(silhouette)
 }
 model.pose()
 silhouette.visible=mobs.some(m=>m.hp>0&&m.arrival<=0&&m.y>=p.y-12&&m.y-p.y<135&&abs(m.x-p.x)<(m.type===4?68:44))
 model.body.position.y=elevation(p.x,p.y)+2
 if(!p.k&&dash>0){
   let angle=(1-dash/.235)*PI*2
   model.body.position.y+=46*(1-cos(angle))
   model.body.position.x-=cos(heading)*46*sin(angle);model.body.position.z-=sin(heading)*46*sin(angle)
 }

 contact.position.set(p.x,elevation(p.x,p.y)+2,p.y)

 outer.visible=onTrail()||archiveRoom()
 if(outer.visible)landscape(archiveRoom()?3:trailPlan().region)
 skyHall.visible=atAsh();court.visible=dawn();tomb.visible=crypt()&&!dawn()&&!atAsh()&&!outer.visible&&!inAbyss();cavern.visible=inAbyss();caveIdentity.forEach((obj,i)=>obj.visible=inAbyss()&&p.room===9+i);scenery.visible=terrainTiles.visible=!crypt();sunfallArt.visible=!crypt()&&!duel;for(let obj of scene.children)if(obj.userData.ring)obj.visible=!crypt()
 if(atAsh()){
 const tint=p.ash.won?(p.ash.oath===1?0xffb15e:0x55e6ed):0xe8ddff
 starCore.material.color.setHex(tint);sun.color.setHex(tint)
 lens.rotation.z=reduced?0:time*.23;lens.rotation.y=.32*sin(time*.6)
 scene.background.setHex(p.ash.won?(p.ash.oath===1?0x562947:0x0d3549):0x09081b)
 }else if(outer.visible){
  scene.background.setHex([0x14221f,0x270f16,0x1a2b44,0x03161d][lastLand])
  sun.color.setHex([0xffdea4,0xffb376,0xb9dbff,0x82e1ef][lastLand])
 }else if(inAbyss()){let i=p.room-9;scene.background.setHex([0x171411,0x101d22,0x1f1024][i]);sun.color.setHex([0xffcf8d,0x9ce5dc,0xe8aaf5][i]);caveRock.color.setHex([0x5c5346,0x38555b,0x5e4358][i]);caveCrystal.color.setHex([0xf0b86b,0x78e8d7,0xe2a6ff][i]);caveFloor.material.color.setHex([0x8c7863,0x657d83,0x806379][i])
 }else if(dawn()){scene.background.setHex(0x160f1c);sun.color.setHex(clearRoom()?0xffefca:0xffb477)}else if(crypt()){seal.material.color.setHex(clearRoom()?0x61ff9e:0xa33646);ember.color.setHex([0,0xffa03d,0x81ff65,0xff4321,0,0x8bd8cf,0x51c1ef][p.room]);scene.background.setHex(0x080811);sun.color.setHex([0,0xc4d5ff,0x94e8b9,0xff8667,0,0x87c6d5,0x78a3cf][p.room])}
 else{scene.background.setHex(0x26333e);sun.color.setHex(0xffe0af)}
 let now=performance.now()
 if(last&&now-last>52&&now-last<1900)slow++
 else slow=max(0,slow-1)
 if(!cheap&&slow>=7)economy()
 if(cheap&&slow>=24&&budgetRatio>.72){budgetRatio=.72;lastW=0}
 last=now
 if(!moss.version&&meadow.width)moss.needsUpdate=true;
 if(!tex.version&&rock.width)tex.needsUpdate=true
 if(lastW!==W||lastH!==H){r.setPixelRatio(cheap?budgetRatio:min(1.15,devicePixelRatio));r.setSize(W,H,false);cam.aspect=W/H;cam.updateProjectionMatrix();lastW=W;lastH=H}
 let y=elevation(cx,cy),dist=H/(.689*Z*1.06);let far=dist+min(1650,dist*1.25);if(cam.far!==far){cam.far=far;cam.updateProjectionMatrix()}
 cam.position.set(cx,y+dist*.705,cy+dist*.709);cam.lookAt(cx,y+28,cy);cam.updateMatrixWorld()
 sun.position.set(cx-600,920,cy-550);sun.target.position.set(cx,0,cy);torch.position.set(p.x+35,elevation(p.x,p.y)+135,p.y+48);torch.color.setHex(p.k?0x62cbff:0xff9038);torch.intensity=2600+400*sin(time*8)+swing*7100
 if(!crypt()){
 let frost=clamp((-cy-420)/340,0,1),heat=clamp((cx-680)/430,0,1)
 sun.color.setRGB(1-.46*frost,.77-.34*heat,.51+.49*frost-.29*heat)
 sky.color.setRGB(.53-.16*heat,.65-.28*heat,.89-.41*heat)
 const hearth=clamp(1-hypot(cx,cy)/360,0,1);
 sky.groundColor.setHex(0x65595b).lerp(hearthGround,hearth)
 scene.fog.color.setHex(0x364756).lerp(hearthFog,hearth)
 if(!p.night){sun.color.lerp(hearthWarm,hearth*.25);sky.color.lerp(hearthSky,hearth*.35)}
 if(p.night){sun.color.multiplyScalar(.69);sky.color.setRGB(.52,.46,.9)}
 }else {sky.color.setHex(0xc6defd);sky.groundColor.setHex(0x65595b);scene.fog.color.setHex(0x364756)}
 count=0
}
function render(){
 geo.setDrawRange(0,count/3)
 for(let a of Object.values(geo.attributes)){a.clearUpdateRanges();a.addUpdateRange(0,count);a.needsUpdate=true}
 r.render(scene,cam)
 if(swing>0&&dash<=0&&p.style!==3){
  const screen=h=>{vertex.set(0,h,0).applyMatrix4((p.style===1&&combo%2===0?model.off:model.grip).matrixWorld).project(cam);return [(1+vertex.x)*W/2,(1-vertex.y)*H/2]}
  trail.push({time,tip:screen(p.k?[54,32,86][p.style]:[67,46,56][p.style]),heel:screen(p.k?[47,22,62][p.style]:18)})
 }
 trail=trail.filter(t=>time-t.time<.115).slice(-10)

}
return {trail:()=>trail,rig:()=>model.body,point,pick,begin,render,faces,lightSpots,economy,quality:()=>cheap?(budgetRatio<.86?"Performance":"Balanced"):"High",metrics:()=>({calls:r.info.render.calls,triangles:r.info.render.triangles,pixelRatio:r.getPixelRatio(),terrainTiles:terrainTiles.children.length,sceneryTiles:scenery.children.length})}
}
