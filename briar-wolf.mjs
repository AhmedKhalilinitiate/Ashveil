// Original Briar Wolf visual asset. Coordinates are lateral, forward and up.
// It consumes the existing simulation pose, never reads or modifies gameplay/save state.
export function drawBriarWolf({sunfall=false,limb,poly,pose,run,stride,rise,time,elite,reduced}){
 const {arc,coil,rest,hit,fall,swing}=pose,{sin,cos,PI,max,min}=Math;
 const grey=elite?[139,102,71]:[103,112,122],saddle=elite?[83,49,37]:[49,54,64],
 belly=[177,157,131],dark=[39,35,38],rust=elite?[218,151,67]:[148,75,57],fang=[236,217,179],eye=[255,132,63];
 const hip=32+rise-8*coil-7*rest-22*fall,shoulder=36+rise-16*coil-10*rest+5*hit-27*fall;
 const reach=30+10*swing+8*arc-7*hit-5*coil,headZ=shoulder+4+4*arc-4*fall;
 // Cross-section loft gives the animal a unified rib cage, tucked belly and tapered muzzle.
 const ring=([y,z,w,h])=>[[0,y,z+h],[w*.72,y,z+h*.62],[w,y,z],[w*.67,y,z-h*.72],[0,y,z-h],[-w*.67,y,z-h*.72],[-w,y,z],[-w*.72,y,z+h*.62]];
 function loft(sections,upper,side,lower){
  const rr=sections.map(ring);
  for(let j=0;j<rr.length-1;j++)for(let i=0;i<8;i++){
   const k=(i+1)%8,col=i===0||i===7?upper:i===3||i===4?lower:side;
   poly([rr[j][i],rr[j][k],rr[j+1][k],rr[j+1][i]],col,[1.13,1.05,.86,.81,.74,.85,.97,1.08][i]);
  }
  poly(rr[0],side,.83);poly(rr[rr.length-1],side,.94);
 }
 // Foreleg elbow folds back; the rear leg has a distinct forward knee and rear hock.
 for(const s of [-1,1])for(const front of [-1,1]){
  let gait=stride+(s*front<0?PI:0),swingLeg=max(0,sin(gait))*run,step=cos(gait)*run;
  let root=[s*(front>0?10:9),front*17,front>0?shoulder:hip];
  let pawY=front*21-13*step+front*(18*arc+7*coil+11*fall);
  let pawZ=3+14*swingLeg+8*arc,wide=s*(10+7*fall);
  let knee=[wide,front>0?root[1]-7:root[1]+11,max(pawZ+10,root[2]*.55+3*swingLeg)];
  let hock=[wide,pawY+(front>0?-3:-10),max(pawZ+3,knee[2]*.48)];
  limb(root,knee,front>0?6.7:8.5,4.5,grey,.86);
  limb(knee,hock,4.5,2.7,saddle,.78);
  limb(hock,[wide,pawY,pawZ+2],2.7,3.2,grey,.77);
  limb([wide,pawY-4,pawZ+2],[wide,pawY+5,pawZ],4.8,3.6,dark,.68);
  if(!reduced)for(const toe of [-1,1])poly([[wide+toe*2,pawY+3,pawZ+1],[wide+toe*2.7,pawY+7,pawZ],[wide+toe*.7,pawY+6,pawZ]],fang,.68);
 }
 loft([[-27,hip-1,7,9],[-12,hip,11,11],[3,(hip+shoulder)/2-1,10,10],[16,shoulder,15,15],[24,shoulder-1,12,12],[reach-1,headZ,8.5,8]],saddle,grey,belly);
 // Brow, cheek and broader tapered snout; silhouette remains readable in reduced mode.
 loft([[reach-7,headZ+2,8,8],[reach+1,headZ+3,10.5,9],[reach+8,headZ,7.1,5.7],[reach+18,headZ-3,4.9,3.3]],saddle,grey,belly);
 let jawOpen=3+coil*5+arc*9+swing*3;
 loft([[reach+2,headZ-5,5.8,3.5],[reach+12,headZ-7-jawOpen,4.6,2.4],[reach+17,headZ-6-jawOpen,3.5,1.9]],dark,belly,dark);
 limb([0,reach+17,headZ-2.5],[0,reach+21,headZ-3],4.6,3.3,dark,.67);
 for(let s of [-1,1]){
  const earA=[s*6,reach-3,headZ+7],earB=[s*11,reach-6,headZ+8],tip=[s*11,reach-9-10*coil,headZ+22-10*coil];
  poly([earA,earB,tip],saddle,1.13);poly([earA,tip,[s*8,reach-6,headZ+8]],rust,.94);
  // Lit eye sits in a shadowed recess; white tooth exposes the real jaw tell.
  poly([[s*9.7,reach+1,headZ+4],[s*9.2,reach+6,headZ+3],[s*8.7,reach+3,headZ+1]],dark);
  poly([[s*9.8,reach+2,headZ+3.3],[s*9.4,reach+5,headZ+3],[s*9.2,reach+3,headZ+2.1]],eye,1.12);
  poly([[s*4.9,reach+13,headZ-5],[s*5.3,reach+15,headZ-6],[s*4.8,reach+14,headZ-8-jawOpen*.55]],fang,1.08);
  // Briar spines at the shoulder, integrated into fur rather than floating accessories.
  for(let j=0;j<(reduced?2:4);j++){
   let y=21-j*8,z=shoulder+9+2*coil,x=s*(7+j*.7);
   poly([[x,y,z],[x+s*6,y-7,z-1],[x+s*(sunfall?6:3),y-10,z+(sunfall?15:9)-j*1.6]],j%2?rust:saddle,1.04);
   poly([[x,y,z],[x+s*(sunfall?6:3),y-10,z+(sunfall?15:9)-j*1.6],[x-s*4,y-7,z-2]],grey,.9);
  }
 }
 const wave=7*sin(time*3.4+stride*.35)*(1-fall);
 limb([0,-24,hip],[wave*.45,-39,hip-1-8*coil],4.7,6.6,saddle,.82);
 limb([wave*.45,-39,hip-1-8*coil],[wave,-55,hip-9+8*arc],6.6,5.2,grey,.88);
 limb([wave,-55,hip-9+8*arc],[wave*1.4,-68,hip-16+11*arc],5.2,.5,saddle,.82);
}
