// Witchwood Moonwell: a surface exploration quest, no new combat or loot-domain rules.
const moonSpec=QuestRules.MOONWELL
const moonSurface=()=>!!p&&p.vale&&!crypt()&&!duel
let moonRetry=0;
function moonNearSite(){
 if(!moonSurface())return null;
 let sites=p.moonwell?[moonSpec.shrine,...moonSpec.stones]:[moonSpec.shrine];
 return sites.find(v=>dist(v)<100)||null
}
const moonNearby=()=>!!moonNearSite()
function moonCommit(change){
 if(!save())return false;
 const before=copyHeroData(p);
 if(!change())return false;
 if(save())return true;
 p=before;slots[p.k]=copyHeroData(before);say('Moonwell · save paused; progress retained');return false
}
function moonFind(){
 if(!moonSurface()||p.moonwell||dist(moonSpec.shrine)>145||time<moonRetry)return;
 moonRetry=time+3;
 if(moonCommit(()=>{p.moonwell=QuestRules.freshOrderedQuest();return true})){
  say('Moonwell discovered ◆ Read the stone oath');soundFx(420,690,.19,.18)
 }
}
function moonAttune(id){
 let q=p.moonwell,site=moonNearSite();
 if(!q||q.claimed||p.l<5||!site||site.id!==id||id==='shrine')return false;
 let next=QuestRules.advanceOrderedQuest(q,id,moonSpec.stones);
 if(!next){soundFx(190,110,.16,.12);moonMenu('The stone is silent. Read the next clue; no progress was lost.');return false}
 if(!moonCommit(()=>{p.moonwell=next;return true}))return false;
 soundFx(440+q.step*150,720+q.step*120,.23,.22);
 moonMenu(next.step===3?'The three signs answer. Return to the Moonwell.':'The sign answers. A new clue appears in your atlas.');return true
}
function moonClaim(){
 let q=p.moonwell,site=moonNearSite();
 if(!q||p.l<5||site?.id!=='shrine')return false;
 let next=QuestRules.claimOrderedQuest(q,moonSpec.stones.length);
 if(!next)return false;
 if(p.pack.length>=24){moonMenu('The Moonwell keeps its gift. Free one pack slot and return.');return false}
 const reward=moonSpec.reward;
 if(!moonCommit(()=>{p.moonwell=next;p.pack.unshift([...reward.item]);p.gold+=reward.gold;gain(reward.xp);return true}))return false;
 soundFx(520,1040,.35,.3);
 moonMenu('The oath is fulfilled ◆ '+itemName(reward.item)+' · '+reward.gold+' gold · '+reward.xp+' XP');return true
}
function moonMenu(message=''){
 let q=p.moonwell,site=moonNearSite(),body='';
 if(!q){body='<p>In southwest Witchwood, beyond the last grove, a buried well waits beneath a broken ring of stones. Search on foot. Recommended level 5.</p>'}
 else if(q.claimed){body='<p>You carried the forgotten oath home. The well is quiet; its gift is already earned.</p>'}
 else{
  const next=moonSpec.stones[q.step];
  body='<p>Three seals remember how life returns to the forest. Read their signs in order; a wrong sign does not erase progress.</p><p><b>'+q.step+'/3 stones attuned</b><br>'+ (next?next.clue:'The oath is whole. Return to the Moonwell shrine.')+'</p>';
  if(p.l<5)body+='<p>Reach level 5 before attuning the stones.</p>';
  else if(site?.id==='shrine'&&q.step===3)body+='<p>The gift is a legendary focus, '+moonSpec.reward.gold+' gold and '+moonSpec.reward.xp+' XP. A full pack holds the gift safely.</p><button onclick="moonClaim()">Receive Moonwell gift</button>';
  else if(site&&site.id!=='shrine')body+='<p>You stand beside the '+site.name.toLowerCase()+'.</p><button onclick="moonAttune(\''+site.id+'\')">Attune '+site.name.toLowerCase()+'</button>';
  else if(site?.id==='shrine')body+='<p>Follow the clue from here. The atlas marks your next destination; walk to the stone to read it.</p>';
  else body+='<p>Approach a stone to interact; the atlas provides directions.</p>';
 }
 show('<small>Witchwood · Hidden oath</small><h2>Moonwell quest</h2>'+(message?'<div class="item"><b>'+message+'</b></div>':'')+body+'<button onclick="atlasMenu()">Atlas</button><button onclick="resume()">Resume</button>')
}
function moonAtlasMarks(){
 let q=p.moonwell;if(!q)return '';
 let sites=[moonSpec.shrine,...moonSpec.stones.slice(0,Math.min(3,q.step+(q.claimed?0:1)))];
 return '<g data-moonwell-map="revealed">'+sites.map((v,i)=>{
  let x=v.x+1500,y=v.y+1060,active=i===q.step+1&&!q.claimed;
  return '<g transform="translate('+x+' '+y+')" data-moon-marker="'+v.id+'"><path d="M0 -52L52 0 0 52 -52 0Z" fill="'+(active?'#bcece4':'#456c63')+'" stroke="#e3f7dc" stroke-width="12"/><text y="20" text-anchor="middle" fill="'+(active?'#173f38':'#f4ffdf')+'" font-size="62">'+(i===0?'M':i)+'</text></g>'
 }).join('')+'</g>'
}
function moonAtlasPanel(pos){
 let q=p.moonwell;
 let text=!q?'A forgotten well lies in southwest Witchwood. Explore on foot to discover the oath.':q.claimed?'Moonwell oath fulfilled · Reward claimed.':q.step===3?'Three signs attuned · Return to the Moonwell ('+atlasRoute(pos,moonSpec.shrine.x,moonSpec.shrine.y)+').':q.step+'/3 signs attuned · '+moonSpec.stones[q.step].clue+' Next stone: '+atlasRoute(pos,moonSpec.stones[q.step].x,moonSpec.stones[q.step].y)+'.';
 return '<div class="item"><b>Witchwood Moonwell</b><p>'+text+'</p><button onclick="moonMenu()">Moonwell quest · guide</button></div>'
}
function moonArt(){
 if(!moonSurface())return;
 const q=p.moonwell,sites=q?[moonSpec.shrine,...moonSpec.stones]:[moonSpec.shrine];
 for(let v of sites){
  if(dist(v)>245)continue;
  let i=moonSpec.stones.indexOf(v),done=i>=0&&q&&i<q.step,here=dist(v)<100;
  // Project original low stonework into both renderers; no new collisions or WebGL meshes.
  const face=(pts,fill,stroke='#213b36')=>{g.beginPath();pts.forEach(([dx,dy,h],j)=>{let a=place(v.x+dx,v.y+dy,h);if(j)g.lineTo(...a);else g.moveTo(...a)});g.closePath();g.fillStyle=fill;g.fill();g.strokeStyle=stroke;g.lineWidth=1.2;g.stroke()};
  g.save()
  if(v.id==='shrine'){
   let water=[];for(let j=0;j<20;j++){let a=j*M.PI/10;water.push([cos(a)*26,sin(a)*26,2])}
   face(water,'#234e50','#75b4ab');
   for(let j=0;j<12;j++){let a=j*M.PI/6,b=a+.45,c=36,r=27;face([[cos(a)*r,sin(a)*r,5],[cos(a)*c,sin(a)*c,8],[cos(b)*c,sin(b)*c,8],[cos(b)*r,sin(b)*r,5]],j%2?'#737c64':'#9a9d7e')}
   for(let j=0;j<3;j++){let y=30+j*7;face([[-16,y,1],[16,y,1],[16,y+7,3],[-16,y+7,3]],'#747d69')}
   if(!reduced){let r=8+5*sin(time*.8);outline(v.x,v.y,r,'#81d6ca',null,0,M.PI*2,3)}
  }else{
   face([[-14,-11,0],[14,-11,0],[14,11,0],[-14,11,0]],'#566655');
   face([[-12,8,0],[12,8,0],[12,8,18],[-12,8,18]],'#71816b');
   face([[-12,-8,18],[12,-8,18],[12,8,18],[-12,8,18]],done?'#a1bd81':'#9b9d82')
  }
  g.restore();
  outline(v.x,v.y,v.id==='shrine'?40:26,done?'#89d9a4':'#8bd6c6','#163b3590');
  let [x,y]=place(v.x,v.y,v.id==='shrine'?9:21),z=max(.7,min(1.4,Z));
  g.save();g.translate(x,y);g.scale(z,z);g.strokeStyle=done?'#e1ffb8':'#d5fff1';g.lineWidth=2;g.beginPath();
  if(v.id==='shrine'){g.arc(0,0,12,0,M.PI*2);g.moveTo(-9,0);g.lineTo(9,0);g.moveTo(0,-9);g.lineTo(0,9)}
  else if(v.id==='root'){g.moveTo(0,-11);g.lineTo(0,8);g.moveTo(0,-1);g.lineTo(-8,8);g.moveTo(0,-1);g.lineTo(8,8)}
  else if(v.id==='water'){for(let j=-1;j<=1;j++){g.moveTo(-10,j*6);g.quadraticCurveTo(-4,j*6-4,0,j*6);g.quadraticCurveTo(4,j*6+4,10,j*6)}}
  else{g.arc(0,0,11,-1.2,1.2);g.quadraticCurveTo(-6,0,4,-10)}
  g.stroke();g.restore();
  if(q||here){g.save();g.textAlign='center';g.font='bold 14px Georgia';g.fillStyle='#d6fff1';g.fillText((done?'✓ ':here?'◆ ':'')+v.name,x,y-20);g.restore()}
 }
}
