// Original class-specific design language shared by the skinned and Classic renderers.
// Panels use x/lateral, y/height, z/forward in local bone space.
export function facePanels(mage){
 let p=[];
 const add=(tone,v)=>p.push({tone,v});
 for(const s of [-1,1]){
  const pt=(x,y,z)=>[s*x,y,z];
  if(mage){
   // Pale faceted frost mask nested in a pointed blue hood, not a second metal helmet.
   add('porcelain',[pt(0,13.5,8.9),pt(5,12,9.2),pt(6.1,6.5,8.7),pt(3.8,1.8,8.7),pt(0,0,9.5)]);
   add('iceShadow',[pt(0,13.5,9.05),pt(0,0,9.65),pt(2.2,6.4,10.7)]);
   add('dark',[pt(.7,8.7,10.8),pt(5.1,9.5,9.8),pt(4.6,6.5,9.8),pt(.7,7.3,10.8)]);
   add('gem',[pt(1,8,10.95),pt(4.6,8.6,10),pt(4.1,7.7,10),pt(1.1,7.3,10.95)]);
   add('gold',[pt(0,13.5,9.4),pt(7.4,10.7,7.2),pt(7,5.3,7.7),pt(5.8,10.9,9.3)]);
   add('silk',[pt(7,5.3,7.7),pt(9,13,4.1),pt(4,19,-1),pt(3,14,8.8)]);
  }else{
   // Beaked sallet-inspired visor, raised central ridge and low brow slit.
   add('steel',[pt(0,12,9.1),pt(6.6,11,6.9),pt(7.8,6.9,7),pt(0,6.5,11.2)]);
   add('iron',[pt(0,6.2,11.3),pt(7.5,6.2,7.2),pt(6.5,-.5,7.6),pt(0,-2,10)]);
   add('gold',[pt(0,12.5,9.2),pt(1.1,12,9.7),pt(1.3,6.7,11.5),pt(0,5.9,12)]);
   add('dark',[pt(0,8.1,11.3),pt(6.9,8.7,7.9),pt(6.7,6.8,8.1),pt(0,6.4,11.6)]);
   add('gem',[pt(.8,7.7,11.65),pt(5,8.1,9.4),pt(4.8,7.45,9.6),pt(.8,7.1,11.65)]);
   add('steel',[pt(0,-1.6,10.3),pt(6.7,-.9,7.9),pt(4,-4,7.5),pt(0,-4.2,9.2)]);
  }
 }
 return p;
}
export function chestPanels(mage){
 let p=[];const add=(tone,v)=>p.push({tone,v});
 for(let s of [-1,1]){
  const pt=(x,y,z)=>[s*x,y,z];
  if(mage){
   // Diagonal embroidered stole and sharp frost-silver frame.
   add('gold',[pt(9,21,7.7),pt(6,21,9),pt(1,9,9.4),pt(2,4,8.2),pt(4,10,9.5)]);
   add('steel',[pt(8,19,8.8),pt(6,18,9.1),pt(2.5,11,9.7),pt(4,11,9.5)]);
  }else{
   add('iron',[pt(0,21,9.6),pt(11.5,20,8.1),pt(12.1,16,9),pt(0,15,11.1)]);
   add('steel',[pt(0,15,11.25),pt(12.1,16,9.1),pt(6,10,10.2),pt(0,11,11.1)]);
   add('steel',[pt(0,21,9.9),pt(11.5,20,8.4),pt(12.1,17,9.3),pt(0,14,11.3)]);
   add('gold',[pt(0,14,11.6),pt(12.1,17,9.5),pt(11,15.8,9.7),pt(0,12.9,11.6)]);
  }
 }
 // Shared original 'split sun' insignia: a diamond with two rays rather than a borrowed franchise crest.
 add('gold',[[0,20,10.5],[3.8,14,11.9],[0,9,10.9],[-3.8,14,11.9]]);
 add('gem',[[0,18.6,11.7],[2,14,12.2],[0,10.8,11.3],[-2,14,12.2]]);
 for(let s of [-1,1])add('gold',[[s*4.2,14.7,11.1],[s*8.6,13.3,10.5],[s*4.3,12.7,10.9]]);
 return p;
}
export function shoulderPanels(mage,s){
 const pt=(x,y,z)=>[s*x,y,z],p=[];
 const add=(tone,v)=>p.push({tone,v});
 if(mage){
  // Frozen mantle brooch and angular shoulder prism, narrower than the Knight.
  add('steel',[pt(2,4,6.6),pt(6,6,7.4),pt(9,2,6.9),pt(5,-3,7.8)]);
  add('gem',[pt(5,4,7.8),pt(8,9,3.7),pt(10,1,7),pt(7,0,8.3)]);
  add('gold',[pt(2,1,7.2),pt(8,0,7.5),pt(7,-1.5,7.7),pt(2,-.5,7.3)]);
 }else{
  const width=s<0?10.5:9;
  // Three bevels follow the actual shoulder volume, rather than a detached box.
  const crown=pt(4.7,7.4,5.2),inner=pt(1,4.5,6.3),outer=pt(width,4.2,3.8),edge=pt(width-1.8,-1.6,6.7),base=pt(3,-3.2,7.7),mid=pt(5.7,2,8.1);
  add('steel',[crown,inner,mid]);add('brightSteel',[crown,mid,outer]);add('iron',[outer,mid,edge]);add('steel',[mid,base,edge]);add('gold',[base,edge,pt(width-1.6,-.5,7),pt(3,-2.2,7.9)]);
 }
 return p;
}
export function mantleShape(mage,u,t){
 const edge=Math.abs(u),split=mage?Math.pow(Math.max(0,1-edge*5),2)*12:Math.pow(Math.max(0,1-edge*3),2)*13;
 return {width:mage?10.5+10*t:12+13*t,hem:(mage?-66:-53)*t+t*t*(split+(mage?5*edge:3*edge)),stripe:edge>.88||Math.abs(edge-.58)<.042||t>.94&&edge>.25};
}
