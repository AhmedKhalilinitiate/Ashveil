// Pure authored presentation profiles. No damage, hitbox, timing or save logic.
const P={
 sword:{color:'#ffcb7d',core:'#fff0c5',length:.052,width:2.2,shape:'spark',weight:1.14,twist:1.16,reach:1.04,brace:.35,recoil:.10,lead:6,wind:[3200,260,.23,.18],sound:[[2050,180,.16,.24],[310,95,.12,.11]]},
 twins:{color:'#ffc28d',core:'#fff6df',length:.036,width:1.5,shape:'spark',weight:.64,twist:1.28,reach:.93,brace:.12,recoil:.06,lead:3,wind:[4200,610,.14,.16],sound:[[3900,760,.10,.20],[720,230,.08,.10]]},
 shield:{color:'#ffe1a1',core:'#ffffd2',length:.028,width:2.9,shape:'ring',weight:1.42,twist:.64,reach:.93,brace:1,recoil:.18,lead:8,wind:[1040,180,.17,.16],sound:[[750,95,.18,.27],[2350,520,.11,.10]]},
 pistol:{color:'#ffa14d',core:'#fff7c7',length:.067,width:1.8,shape:'spark',weight:.75,twist:.28,reach:1.06,brace:.43,recoil:1,lead:1,wind:[4500,1200,.10,.12],sound:[[4800,610,.095,.23],[430,78,.13,.12]]},
 staff:{color:'#91eaff',core:'#e6f8ff',length:.039,width:1.8,shape:'shard',weight:.78,twist:.72,reach:.98,brace:.17,recoil:.12,lead:3,wind:[760,4900,.23,.17],sound:[[5200,1050,.24,.23],[320,960,.16,.10]]},
 wands:{color:'#b6c5ff',core:'#eff6ff',length:.027,width:1.3,shape:'shard',weight:.48,twist:1.05,reach:.9,brace:.10,recoil:.09,lead:2,wind:[1400,6200,.13,.16],sound:[[6700,1900,.12,.20],[1400,680,.08,.10]]},
 lance:{color:'#69d8ed',core:'#edffff',length:.075,width:2.3,shape:'shard',weight:1.34,twist:.38,reach:1.25,brace:.8,recoil:.22,lead:10,wind:[2300,480,.26,.18],sound:[[3200,520,.20,.24],[280,95,.18,.11]]},
 fire:{color:'#ff9e52',core:'#ffecac',length:.045,width:2.3,shape:'ring',weight:1.1,twist:.45,reach:1.1,brace:.8,recoil:.1,lead:1,wind:[1500,200,.18,.15],sound:[[970,100,.23,.24],[4650,780,.19,.10]]},
 ice:{color:'#72e3ff',core:'#ecffff',length:.045,width:2.1,shape:'ring',weight:.86,twist:.45,reach:1.1,brace:.65,recoil:.12,lead:1,wind:[1300,5800,.18,.15],sound:[[4100,920,.23,.24],[680,220,.19,.10]]}
};
export function profileKey(k,style,area=false){return area?(k?'ice':'fire'):(k?['staff','wands','lance']:['sword','twins','shield','pistol'])[style]||'sword'}
export function profile(key){return P[key]||P.sword}
export function motion(beat,k,style,area=false){
 const p=profile(profileKey(k,style,area)),{phase,force,slash}=beat;
 // Visual response peaks at the existing contact threshold. Recovery fades to neutral.
 const recoil=p.recoil*Math.max(0,1-Math.abs(phase-.44)/.23)*force;
 return {weight:force*p.weight,twist:slash*p.twist,reach:force*p.reach,brace:force*p.brace,recoil,lead:force*p.lead};
}
