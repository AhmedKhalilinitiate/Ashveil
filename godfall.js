const inAbyss=()=>!!p&&p.room>=9&&p.room<=11&&!duel
const abyssNear=()=>!!p&&p.vale&&!crypt()&&!duel&&dist(AbyssRules.ENTRY)<92
function abyssFind(){
 if(!p.abyss&&p.vale&&!crypt()&&!duel&&dist(AbyssRules.ENTRY)<145){p.abyss=AbyssRules.freshAbyss();if(save())say('A concealed stair ◆ The Godfall Vault')}
}
function atlasMenu(){
 const m=p.vale&&!crypt()?'<circle cx="'+(p.x+1500)+'" cy="'+(p.y+1060)+'" r="50" fill="#fff4d1" stroke="#eb9a48" stroke-width="18"/>':'';
 const secret=p.abyss?'<path d="M850 1880l45 55-45 55-45-55z" fill="#f5e0a3"/><text x="850" y="2040" text-anchor="middle" fill="#f5e0a3">Godfall Vault</text>':'';
 show('<small>Field atlas · Sunfall Vale</small><h2>Atlas & field guide</h2><svg role="img" aria-label="World atlas, north at top, current position marked" viewBox="0 0 3000 2120" width="100%" style="background:#141c25;border:1px solid #7e6950"><g opacity=".8"><path d="M0 0H3000V480H0Z" fill="#354855"/><path d="M0 480H690V2120H0Z" fill="#243d31"/><path d="M2310 480H3000V2120H2310Z" fill="#603d30"/><path d="M690 1545H2310V2120H690Z" fill="#5a4c37"/><path d="M690 480H2310V1545H690Z" fill="#384b42"/></g><g stroke="#bba37b" stroke-width="17" fill="none" opacity=".65"><path d="M1500 120V2000M90 1060H2910"/><path d="M1500 1060L850 1880" stroke-dasharray="35 35" opacity="'+(p.abyss?.8:.14)+'"/></g><g font-size="95" text-anchor="middle" fill="#fff0d0"><text x="1500" y="225">Frost Abbey</text><text x="420" y="1020">Witchwood</text><text x="2580" y="1020">Cinder Ridge</text><text x="1500" y="980">Sunfall</text><text x="1500" y="1710">The Barrows</text>'+secret+'</g><circle cx="1500" cy="1060" r="45" fill="#efbd68"/><rect x="1460" y="80" width="80" height="80" fill="#a6d5e8"/>'+m+'</svg><p>Gold circle · sanctuary. Pale square · Hollow Crypt. White marker · your current position. Walk to travel; no teleporting.</p><div class="item"><b>Whisper beneath the Barrows</b><p>'+ (p.abyss?'Secret discovered · '+p.abyss.cleared+'/3 guardians defeated'+(p.abyss.claimed?' · God-tier relic secured':''):'A buried stair lies where the southwest Barrows stones break their pattern. Explore the area to reveal it.')+'</p><button onclick="abyssMenu()">Godfall Vault · guide</button></div><button onclick="localMenu()">Local activities</button><button onclick="menu(\'journey\')">Back</button><button onclick="resume()">Resume</button>')
}
function abyssMenu(){
 let q=p.abyss,inside=inAbyss(),stage=inside?p.room-9:q?min(2,q.cleared):0,b=AbyssRules.BOSSES[stage],body='';
 if(!q)body='<p>The field guide hints at a buried stair in the southwest Barrows. Explore on foot.</p>';
 else if(q.claimed)body='<p>The Godfall Vault is sealed. Your God-tier relic is permanently owned.</p>';
 else{
  body='<p>Three guardians hold the last spark of the first gods. Each defeated guardian remains cleared even if you retreat.</p>'+AbyssRules.BOSSES.map((v,i)=>'<div class="item"><b>'+(q.cleared>i?'✓ ':i===stage?'◆ ':'◇ ')+v.name+'</b><p>'+v.hall+' · Recommended level '+v.level+' · '+v.hint+'</p></div>').join('');
  if(inside){
   body+=clearRoom()?(stage===2?'<p>The final seal is broken. Claim your God-tier weapon. A full pack holds the cache safely.</p><button onclick="claimAbyss()">Claim relic and return</button>':'<p>The lower stair is open.</p><button onclick="deeperAbyss()">Descend to the next guardian</button>'):'<p>Watch the marked attacks. Each guardian’s ward breaks after its signature attacks resolve. A failed guardian resets; earlier victories are retained.</p>';
   body+='<button onclick="exitAbyss()">Return to entrance</button>';
  }else if(abyssNear())body+='<button '+(p.l<5?'disabled':'')+' onclick="enterAbyss()">'+(p.l<5?'Requires level 5':q.cleared?'Resume descent':'Enter hidden vault')+'</button>';
  else body+='<p>Return to the hidden entrance marked on the atlas.</p>';
 }
 show('<small>Secret dungeon · Godfall Vault</small><h2>'+(inside?b.hall:'The Godfall Vault')+'</h2>'+body+'<button onclick="atlasMenu()">Atlas</button><button onclick="resume()">Resume</button>')
}
function enterAbyss(){
 if(!abyssNear()||!p.abyss||p.abyss.claimed||p.l<5||!save())return;
 p.origin=[p.x,p.y,true];p.room=9+min(2,p.abyss.cleared);p.fallen=Number(p.abyss.cleared===3);p.x=0;p.y=209;
 relocate(AbyssRules.BOSSES[p.room-9].hall)
}
function deeperAbyss(){
 if(!inAbyss()||p.room>=11||!clearRoom()||!save())return;
 p.room++;p.fallen=0;p.x=0;p.y=209;p.hp=life();p.flask=3;cd[0]=0;relocate(AbyssRules.BOSSES[p.room-9].hall)
}
function exitAbyss(){
 if(!inAbyss()||!save())return;
 if(!clearRoom()&&!confirm('Retreat? This guardian resets; previous victories and loot remain.'))return;
 ;[p.x,p.y,p.vale]=p.origin;p.room=p.fallen=0;p.origin=null;relocate('Godfall entrance ◆ Progress retained')
}
function claimAbyss(){
 if(!inAbyss()||p.room!==11||!clearRoom()||p.abyss.claimed||p.abyss.cleared!==3||!save())return false;
 if(p.pack.length>=24){show('<h2>Divine cache held</h2><p>Free one pack slot. Your reward remains secure.</p><button onclick="inventory()">Pack</button><button onclick="abyssMenu()">Back</button>');return false}
 let before=copyHeroData(p);p.pack.unshift(AbyssRules.godItem(p.k));p.abyss.claimed=true;[p.x,p.y,p.vale]=p.origin;p.room=p.fallen=0;p.origin=null;
 if(!save()){p=before;slots[p.k]=copyHeroData(before);say('Claim paused · save failed');return false}
 relocate('God-tier ◆ '+godName(p.k));return true
}
const godName=k=>k?'Aetherheart of the First Sky':'Dawnrender of the First Sky'
const godEquipped=()=>p.worn[0]?.[1]===5
function abyssWorld(){
 mobs=mobs.filter(m=>m.hp>0);if(clearRoom()||mobs.length)return;
 let i=p.room-9,b=AbyssRules.BOSSES[i];spawn(0,-115,4,0);let m=mobs[mobs.length-1];m.abyss=i+1;m.name=b.name;m.level=b.level;m.hp=m.max=b.hp*(p.night?1.32:1);m.wait=1.1;m.seq=0;m.resolved=0;m.home={x:0,y:-115};m.aggro=Infinity
}
function abyssFight(m,dt){
 let i=m.abyss-1,b=AbyssRules.BOSSES[i];m.hit-=dt;m.slow-=dt;m.wait-=dt;
 if(m.cast){
  let a=m.cast;a.t-=dt;steer(m,0,0,0,dt);
  if(a.t<=0){dodgeTest(m,a.spots);if(!obstruction(m,p)&&a.spots.some(z=>dist(z)<z.r&&dist(z)>=(z.inner||0)))damage(b.damage*(p.night?1.26:1),m);
   for(let z of a.spots)effect(z,z.r,'#e7a656',.25);
   m.resolved++;m.cast=null;m.wait=b.wait*(m.hp<m.max*.4?.78:1);soundFx(490,95,.24,.32)}
  return
 }
 let d=dist(m);if(m.wait<=0&&d<375){let enraged=i===2&&m.hp<m.max*.4;if(enraged&&!m.enraged){m.enraged=true;say('Aethrion ◆ The cross changes direction')};m.cast=AbyssRules.attack(i,m.seq++,p.x,p.y,m.x,m.y,p.night,enraged);soundFx(180,1100,.30,.20);return}
 let speed=d>105?(72+i*18)*(m.slow>0?.55:1):0;steer(m,p.x-m.x,p.y-m.y,speed,dt)
}
function abyssVictory(m){
 if(!inAbyss()||clearRoom()||p.abyss.cleared!==p.room-9||m.resolved<m.abyss)return;
 let i=p.room-9,b=AbyssRules.BOSSES[i];p.fallen=1;p.abyss.cleared=i+1;p.kills++;p.skill+=4;p.gold+=b.gold;gain(b.xp);
 if(i<2)scatter(m,true,1,3);effect(m,87,'#fff1ab',.8,'Seal broken');
 say(i===2?'The last seal is broken ◆ Claim the divine cache':'Guardian defeated ◆ Lower stair open');save()
}
function abyssArt(){
 if(!p.vale||duel)return;
 if(!crypt()&&dist(AbyssRules.ENTRY)<330){
  let {x,y}=AbyssRules.ENTRY,[u,v]=place(x,y,4);outline(x,y,41,'#a68e68','#14141aae');outline(x,y,29,'#e6b56f');
  if(p.abyss||dist(AbyssRules.ENTRY)<130){g.save();g.textAlign='center';g.fillStyle='#ffe3ab';g.font='bold 14px Georgia';g.fillText('◆ Hidden stair',u,v-22);g.restore()}
 }
 if(inAbyss()){
  let [u,v]=place(0,-237,12);outline(0,-214,45,clearRoom()?'#8bffd1':'#b17d52',null);
  g.save();g.textAlign='center';g.fillStyle='#f5d9a4';g.font='bold 14px Georgia';g.fillText(clearRoom()?(p.room===11?'◆ Divine cache':'◆ Lower stair'):'Sealed passage',u,v-8);g.restore()
 }
}
