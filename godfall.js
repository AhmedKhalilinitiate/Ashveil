const inAbyss=()=>!!p&&p.room>=9&&p.room<=11&&!duel
const abyssExitNear=()=>inAbyss()&&dist({x:0,y:-214})<106
const abyssNear=()=>!!p&&p.vale&&!crypt()&&!duel&&dist(AbyssRules.ENTRY)<92
function abyssFind(){
 if(!p.abyss&&p.vale&&!crypt()&&!duel&&dist(AbyssRules.ENTRY)<145){p.abyss=AbyssRules.freshAbyss();if(save())say('A concealed stair ◆ The Godfall Vault')}
}

function atlasPosition(){
 if(p.vale&&!crypt()&&!duel)return {x:p.x,y:p.y,mode:'Current position'};
 if(crypt()&&p.origin?.[2])return {x:p.origin[0],y:p.origin[1],mode:'Return point'};
 return null
}
function atlasRoute(pos,x,y){
 if(!pos)return 'Return to Sunfall Vale first';
 let dx=x-pos.x,dy=y-pos.y,d=Math.hypot(dx,dy);
 if(d<92)return 'Nearby';
 let names=['east','southeast','south','southwest','west','northwest','north','northeast'];
 return names[(Math.round(Math.atan2(dy,dx)/(Math.PI/4))+8)%8]+' · '+Math.round(d/10)*10+' map units'
}
function atlasLore(q){
 let chapters=['Before the Crownless, the three keepers closed a stair under the southern burial stones. The seal was meant to protect the living, not the treasure.',
 'Vhal swore to bear the mountain’s grief. His stone oath remains even when his body fails.',
 'Ilyr kept the names of the dead beneath the hollow stair. His ward asks intruders to read the rhythm of the flood.',
 'Aethrion was the last to abandon the throne. Only after the final seal breaks can a living hand carry the First Sky.',
 'The First Sky is carried, not inherited. Return to Sunfall with the relic; the vault will not pay its reward twice.'];
 return '<details style="margin:8px 0"><summary style="padding:9px;cursor:pointer">Read the Chronicle of the First Sky</summary>'+chapters.slice(0,q?(q.claimed?5:q.cleared+1):1).map((c,i)=>'<p><b>'+['The buried oath','The stonebound','The hollow warden','The unmaking','The bearer'][i]+'</b><br>'+c+'</p>').join('')+'</details>'
}
function atlasMenu(){
 let pos=atlasPosition(),q=p.abyss;
 let contours='';
 // Survey contours are decorative, not an invented passable route.
 for(let i=0;i<7;i++){
  const z=36+i*29;
  contours+='<path d="M'+(40+z)+' 70 Q'+(480+z)+' 160 '+(340+z)+' 400T'+(450+z)+' 790T'+(270+z)+' 1260T'+(440+z)+' 2040" />';
  contours+='<path d="M'+(2960-z)+' 40 Q'+(2450-z)+' 210 '+(2600-z)+' 600T'+(2540-z)+' 1240T'+(2730-z)+' 2070" />';
 }
 let tree=(x,y)=>'<path d="M'+x+' '+y+'l-32 62h64z" fill="#304b40" stroke="#8b9c78" stroke-width="8"/>';
 let forest='';for(let i=0;i<18;i++)forest+=tree(145+(i%4)*122+((i*27)%51),360+Math.floor(i/4)*270+((i*51)%100));
 let ridge='';for(let i=0;i<8;i++){let x=2400+(i%3)*160,y=250+Math.floor(i/3)*570+(i%2)*83;ridge+='<path d="M'+x+' '+(y+180)+'l100 -210 100 210-70 -32-44 10z" fill="#674d44" stroke="#a08267" stroke-width="8"/>'}
 let location=pos?'<g data-atlas-marker="'+(pos.mode==='Current position'?'current':'return')+'" transform="translate('+(pos.x+1500)+' '+(pos.y+1060)+')"><circle r="65" fill="#101720" stroke="#fff4d1" stroke-width="16"/><path d="M0 -34L28 23 0 8 -28 23Z" fill="#fff4d1"/></g>':'';
 let secret=q?'<g data-atlas-secret="revealed"><path d="M1500 1060L850 1880" stroke="#e5c17e" stroke-width="16" stroke-dasharray="40 30" fill="none"/><g transform="translate(850 1880)"><path d="M0 -60L60 0 0 60 -60 0Z" fill="#f5df9a" stroke="#30251d" stroke-width="15"/><path d="M-28 15H28M-18 0H18M-8 -15H8" stroke="#574027" stroke-width="10"/></g><text x="850" y="2010" text-anchor="middle" fill="#fff2c5" font-size="100" paint-order="stroke" stroke="#131a20" stroke-width="16">Godfall Vault</text></g>':'';
 const map='<svg role="img" aria-label="Sunfall Vale survey map: north at top; text directions below" viewBox="0 0 3000 2660" width="100%" style="display:block;background:#19262a;border:1px solid #a28a60;border-radius:4px"><defs><linearGradient id="atlas-center" x2="0" y2="100%"><stop stop-color="#426064"/><stop offset=".54" stop-color="#34483c"/><stop offset="1" stop-color="#604f37"/></linearGradient><pattern id="atlas-grid" width="180" height="180" patternUnits="userSpaceOnUse"><path d="M180 0H0V180" fill="none" stroke="#e1d4af" stroke-width="4" opacity=".13"/></pattern></defs><rect width="3000" height="2120" fill="url(#atlas-center)"/><path d="M0 0H695V2120H0Z" fill="#263e35"/><path d="M2310 0H3000V2120H2310Z" fill="#513c36"/><path d="M695 600L900 560 1140 610 1500 565 1890 615 2310 600V0H695Z" fill="#465968"/><path d="M695 1545L1000 1510 1300 1570 1760 1500 2150 1590 2310 1545V2120H695Z" fill="#62503a"/><g fill="none" stroke="#bdc5a5" stroke-width="9" opacity=".24">'+contours+'</g><rect width="3000" height="2120" fill="url(#atlas-grid)"/>'+forest+ridge+'<g stroke="#ccbd93" stroke-width="18" fill="none" opacity=".7"><path d="M1500 120V1670M1500 1060Q1300 1040 950 1060T190 1060M1500 1060Q1720 1080 2070 1060T2830 1060"/></g><path d="M1100 1540Q1330 1640 1580 1600T2060 1740" stroke="#8ca1a0" fill="none" stroke-width="15" opacity=".5"/><g fill="#fff0d0" font-size="106" text-anchor="middle" paint-order="stroke" stroke="#142025" stroke-width="17"><text x="1500" y="390">Frost Abbey</text><text x="350" y="1020">Witchwood</text><text x="2650" y="1020">Cinder Ridge</text><text x="1500" y="940">Sunfall</text><text x="1500" y="1730">The Barrows</text></g><g transform="translate(1500 1060)"><circle r="66" fill="#ffe3a0" stroke="#382a22" stroke-width="14"/><path d="M-35 0H35M0 -35V35" stroke="#634b26" stroke-width="14"/></g><g transform="translate(1500 120)"><rect x="-54" y="-54" width="108" height="108" rx="8" fill="#b6d9e7" stroke="#1e2b38" stroke-width="14"/><path d="M-30 18V-15L0 -42 30 -15V18Z" stroke="#334555" stroke-width="10" fill="none"/></g><g data-salt="meridian"><path fill="#153f4d" d="M0 2090H3000V2660H0Z"/><path stroke="#87cfc1" stroke-width="13" fill="none" d="M0 2400Q750 2290 1500 2400T3000 2400"/><circle cx="1500" cy="2400" r="117" stroke="#edc47e" stroke-width="17" fill="#124150"/><text x="1500" y="2260" text-anchor="middle" font-size="98" fill="#c0fff0">Salt Meridian</text></g>'+secret+moonAtlasMarks()+location+'<g transform="translate(2800 170)"><path d="M0 -65L-35 30 0 8 35 30Z" fill="#fff0d0" stroke="#17232a" stroke-width="7"/><text y="120" text-anchor="middle" font-size="90" fill="#fff0d0">N</text></g></svg>';
 let route='<div class="item"><b>'+(pos?pos.mode+': '+(crypt()?halls[p.room]:biome()):'Outside the surveyed vale')+'</b><p>Sunfall sanctuary · '+atlasRoute(pos,0,0)+'<br>Hollow Crypt · '+atlasRoute(pos,0,-940)+'<br>Salt Meridian · '+atlasRoute(pos,0,1340)+(q?'<br>Godfall stair · '+atlasRoute(pos,AbyssRules.ENTRY.x,AbyssRules.ENTRY.y):'')+'</p></div>';
 show('<small>Field atlas · Sunfall Vale</small><h2>Atlas & field guide</h2>'+map+'<p>Cross: sanctuary · square: crypt · diamond: discovered vault · arrow: position or return point. '+(p.moonwell?'M: Moonwell · numbered stones: quest route. ':'')+'Distances are straight-line estimates; travel on foot.</p>'+route+(p.moonwell?moonAtlasPanel(pos):'')+'<div class="item"><b>Whisper beneath the Barrows</b><p>'+(q?'Secret discovered · '+q.cleared+'/3 guardians defeated'+(q.claimed?' · God-tier relic secured':''):'A buried stair lies where the southwest Barrows stones break their pattern. Explore the area to reveal it.')+'</p><button onclick="abyssMenu()">Godfall Vault · guide</button></div>'+atlasLore(q)+(p.moonwell?'':moonAtlasPanel(pos))+'<button onclick="localMenu()">Local activities</button><button onclick="menu(\'journey\')">Back</button><button onclick="resume()">Resume</button>')
}
function abyssMenu(){
 let q=p.abyss,inside=inAbyss(),stage=inside?p.room-9:q?min(2,q.cleared):0,b=AbyssRules.BOSSES[stage],body='';
 if(!q)body='<p>The field guide hints at a buried stair in the southwest Barrows. Explore on foot.</p>';
 else if(q.claimed)body='<p>The Godfall Vault is sealed. Your God-tier relic is permanently owned.</p>';
 else{
  body='<p>Three guardians hold the last spark of the first gods. Each defeated guardian remains cleared even if you retreat.</p>'+AbyssRules.BOSSES.map((v,i)=>'<div class="item"><b>'+(q.cleared>i?'✓ ':i===stage?'◆ ':'◇ ')+v.name+'</b><p>'+v.hall+' · Recommended level '+v.level+' · '+v.hint+'</p></div>').join('');
  if(inside){
   body+=clearRoom()?(!abyssExitNear()?'<p>The seal is broken. Walk north to the illuminated '+(stage===2?'divine cache':'lower stair')+'; open the guide again when nearby.</p>':stage===2?'<p>The final seal is broken. Claim your God-tier weapon. A full pack holds the cache safely.</p><button onclick="claimAbyss()">Claim relic and return</button>':'<p>The lower stair is open.</p><button onclick="deeperAbyss()">Descend to the next guardian</button>'):'<p>Watch the marked attacks. Each guardian’s ward breaks after its signature attacks resolve. A failed guardian resets; earlier victories are retained.</p>';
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
 if(!inAbyss()||p.room>=11||!clearRoom()||!abyssExitNear()||!save())return;
 p.room++;p.fallen=0;p.x=0;p.y=209;p.hp=life();p.flask=3;cd[0]=0;relocate(AbyssRules.BOSSES[p.room-9].hall)
}
function exitAbyss(){
 if(!inAbyss()||!save())return;
 if(!clearRoom()&&!confirm('Retreat? This guardian resets; previous victories and loot remain.'))return;
 ;[p.x,p.y,p.vale]=p.origin;p.room=p.fallen=0;p.origin=null;relocate('Godfall entrance ◆ Progress retained')
}
function claimAbyss(){
 if(!inAbyss()||p.room!==11||!clearRoom()||!abyssExitNear()||p.abyss.claimed||p.abyss.cleared!==3||!save())return false;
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
 let i=p.room-9,b=AbyssRules.BOSSES[i];p.fallen=1;p.abyss.cleared=i+1;p.kills++;p.skill+=4;p.gold+=b.gold;gain(b.xp,p.skill-4);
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
  if(clearRoom()){
   outline(0,-214,78,'#e5bf7b',null);
   const face=(pts,fill,stroke='#34231a')=>{g.beginPath();pts.forEach(([x,y,h],i)=>{let v=place(x,y,h);if(i)g.lineTo(...v);else g.moveTo(...v)});g.closePath();g.fillStyle=fill;g.fill();g.strokeStyle=stroke;g.lineWidth=2;g.stroke()};
   g.save();
   if(p.room===11){
    // Projected brass-bound relic coffer; visual marker is part of the real interaction.
    face([[-27,-228,0],[27,-228,0],[27,-228,24],[-27,-228,24]],'#645136');
    face([[-27,-200,0],[27,-200,0],[27,-200,24],[-27,-200,24]],'#80623d');
    face([[27,-228,0],[27,-200,0],[27,-200,24],[27,-228,24]],'#42352a');
    face([[-27,-228,24],[27,-228,24],[27,-200,24],[-27,-200,24]],'#d1aa57');
    for(let x of [-18,18])face([[x-3,-228,25],[x+3,-228,25],[x+3,-200,25],[x-3,-200,25]],'#f3d58c');
    let [a,b]=place(0,-200,14);g.fillStyle='#fff4a9';g.beginPath();g.arc(a,b,4,0,M.PI*2);g.fill();
   }else{
    for(let j=0;j<4;j++){let y=-202-j*8;face([[-28,y,2],[28,y,2],[28,y-8,5],[-28,y-8,5]],j%2?'#867357':'#b39a69')}
   }
   g.restore()
  }
  g.save();g.textAlign='center';g.fillStyle='#f5d9a4';g.font='bold 14px Georgia';g.fillText(clearRoom()?(p.room===11?'◆ Divine cache':'◆ Lower stair'):'Sealed passage',u,v-8);g.restore()
 }
}
