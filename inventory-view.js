// Presentation only: pack selection is transient and never stored in the hero codec.
let invPick=0,invHero=null,invTab='pack'
function inventoryIcon(i){
 const shape=i===0?(p.k?'<path d="M32 5 43 15 32 27 21 15z" fill="currentColor"/><path d="M32 27v31M25 31h14M28 54h8" stroke="#ead2a1" stroke-width="4" stroke-linecap="round"/><path d="M32 8v15M25 15h14" stroke="#fff0ce" stroke-width="1.5"/>':'<path d="M32 4 39 14 35 42h-6L25 14z" fill="currentColor"/><path d="M32 10v30" stroke="#fff0ce" stroke-width="2"/><path d="M20 40h24l-5 6H25z" fill="#d5a25c"/><path d="M29 45h6v12h-6z" fill="#8a5d39"/><path d="M25 57h14v4H25z" fill="#d5a25c"/>'):i===1?'<path d="M23 7 12 13 5 26 15 33 19 26 18 56h28l-1-30 4 7 10-7-7-13-11-6-9 7z" fill="currentColor" stroke="#201b18" stroke-width="2"/><path d="M23 9 32 14 41 9M20 29l12 6 12-6M20 41l12 6 12-6M32 14v42" fill="none" stroke="#f0d6ad" stroke-width="2"/>':'<path d="M32 4 48 18 54 37 32 60 10 37 16 18z" fill="currentColor" stroke="#241d19" stroke-width="2"/><path d="M32 4 24 24 10 37M32 4l8 20 14 13M24 24l8 36 8-36M16 18l8 6h16l8-6" fill="none" stroke="#fff0ce" stroke-width="2"/><path d="M32 13 39 25 32 36 25 25z" fill="#fff1cd" opacity=".65"/>'
 return '<svg class="inv-icon" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'+shape+'</svg>'
}
const inventoryStat=a=>a[2]*[3,9,1][a[0]]
const inventorySpecial=a=>a[1]===5?'God-tier ◆ Perfect evade restores 8% life & 10 mana':a[1]===4?'Unique ◆ '+gift(a[0]):''
function inventoryDetail(i){
 let a=p.pack[i]
 if(!a)return '<h3>Choose an item</h3><p>Your pack is empty. Hunt enemies and collect their glowing loot labels.</p>'
 let old=p.worn[a[0]],delta=inventoryStat(a)-(old?inventoryStat(old):0),change=delta===0?'Same base bonus':(delta>0?'+':'')+delta+' '+labels[a[0]]+' vs equipped'
 const special=inventorySpecial(a),oldSpecial=old?inventorySpecial(old):''
 return '<div class="inv-detail-head" style="--tone:'+dyes[a[1]]+'">'+inventoryIcon(a[0])+'<div><small>'+rarity[a[1]]+' · '+kind(a[0])+'</small><h3>'+itemName(a)+'</h3><b>+'+inventoryStat(a)+' '+labels[a[0]]+'</b></div></div><p class="inv-perk">'+perks[a[3]]+'</p>'+(special?'<p class="inv-special">'+special+'</p>':'')+'<div class="inv-compare"><small>Currently equipped</small><strong>'+(old?itemName(old):'Empty '+kind(a[0])+' slot')+'</strong>'+(old?'<span>+'+inventoryStat(old)+' '+labels[old[0]]+' · '+perks[old[3]]+'</span>':'')+(oldSpecial?'<span>'+oldSpecial+'</span>':'')+'<b class="inv-delta '+(delta>0?'up':delta<0?'down':'even')+'">'+change+'</b><small>Base bonus only; perks and relic effects differ.</small></div><div class="inv-detail-actions"><button class="inv-equip" onclick="equipAt('+i+')">Equip</button><button '+(a[1]===5?'disabled':'')+' onclick="sellAt('+i+')">'+(a[1]===5?'Soulbound':'Sell · '+worth(a))+'</button></div>'
}
function selectInventory(i,reveal=false){
 if(!p.pack[i]||!Number.isInteger(i))return
 invPick=i
 const detail=document.getElementById('inv-detail')
 if(detail)detail.innerHTML=inventoryDetail(i)
 panel.querySelectorAll('[data-pack-index]').forEach(b=>{const chosen=Number(b.dataset.packIndex)===i;b.setAttribute('aria-pressed',String(chosen));b.tabIndex=chosen?0:-1})
 if(reveal&&detail&&matchMedia('(max-width:570px)').matches){const a=detail.getBoundingClientRect(),b=panel.getBoundingClientRect();if(a.top<b.top||a.bottom>b.bottom)detail.scrollIntoView({block:'nearest',behavior:'auto'})}
}
function inventoryKey(e,i){
 const grid=document.getElementById('inv-grid')
 if(!grid||!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Home','End'].includes(e.key))return
 e.preventDefault();e.stopPropagation()
 const cols=Math.max(1,getComputedStyle(grid).gridTemplateColumns.split(/\s+/).filter(Boolean).length)
 let n=e.key==='Home'?0:e.key==='End'?p.pack.length-1:i+({ArrowLeft:-1,ArrowRight:1,ArrowUp:-cols,ArrowDown:cols}[e.key]||0)
 n=clamp(n,0,p.pack.length-1);selectInventory(n);grid.querySelector('[data-pack-index="'+n+'"]')?.focus()
}
function inventoryTab(name){
 if(name!=='pack'&&name!=='equipped')return
 invTab=name;const screen=panel.querySelector('.inventory-screen');if(!screen)return
 screen.dataset.inventoryTab=name;screen.querySelectorAll('[data-inv-tab]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.invTab===name)));panel.scrollTop=0
}
function inventory(){
 const saved=save()
 if(modal.hidden||!panel.querySelector('.inventory-screen'))invTab='pack'
 if(invHero!==p){invHero=p;invPick=0;invTab='pack'}
 invPick=p.pack.length?clamp(invPick,0,p.pack.length-1):0
 const slots=p.worn.map((a,i)=>{
  let special=a?inventorySpecial(a):'',tone=a?dyes[a[1]]:'#77756c'
  const cost=a?70*a[1]+10*a[2]:0
  return '<article class="inv-slot" style="--tone:'+tone+'"><div class="inv-slot-top">'+inventoryIcon(i)+'<div><small>'+kind(i)+'</small><strong>'+(a?rarity[a[1]]:'Empty')+'</strong></div></div>'+(a?'<b class="inv-slot-name">'+itemName(a)+'</b><span>+'+inventoryStat(a)+' '+labels[i]+'</span><small>'+perks[a[3]]+'</small>'+(special?'<details><summary>Special effect</summary><p>'+special+'</p></details>':'')+(a[1]<3?'<button class="inv-temper" onclick="temper('+i+')" '+(p.gold<cost?'disabled':'')+'>Temper · '+cost+' gold</button>':''):'<span class="inv-empty">No item equipped</span>')+'</article>'
 }).join('')
 const tiles=p.pack.map((a,i)=>'<button class="inv-tile" data-pack-index="'+i+'" aria-pressed="'+(i===invPick)+'" tabindex="'+(i===invPick?0:-1)+'" aria-label="Select '+itemName(a)+', +'+inventoryStat(a)+' '+labels[a[0]]+', item '+(i+1)+' of '+p.pack.length+'" title="'+itemName(a)+'" style="--tone:'+dyes[a[1]]+'" onclick="selectInventory('+i+',true)" onkeydown="inventoryKey(event,'+i+')">'+inventoryIcon(a[0])+'<small>'+rarity[a[1]]+'</small><span>+'+inventoryStat(a)+'</span></button>').join('')
 show('<section class="inventory-screen" data-inventory-tab="'+invTab+'"><header class="inv-header"><div><small>ASHVEIL · HERO</small><h2>Equipment</h2><p class="inv-save">'+(saved?'Saved in this browser':'Save paused · export your hero')+'</p></div><nav class="inv-nav" aria-label="Inventory navigation"><button onclick="menu()">Hero</button><button onclick="resume()">Resume</button></nav></header><div class="inv-stats"><div><small>Gold</small><b>'+p.gold+'</b></div><div><small>Damage</small><b>'+power()+'</b></div><div><small>Life</small><b>'+life()+'</b></div></div><nav class="inv-tabs" aria-label="Inventory sections"><button data-inv-tab="pack" aria-pressed="'+(invTab==='pack')+'" onclick="inventoryTab(\'pack\')">Pack · '+p.pack.length+'/24</button><button data-inv-tab="equipped" aria-pressed="'+(invTab==='equipped')+'" onclick="inventoryTab(\'equipped\')">Equipped</button></nav><div class="inv-equipped" aria-label="Equipped items">'+slots+'</div><div class="inv-utility">'+(craftReady()?'<button onclick="craftMenu()">Seal Forge · Salvage and bind</button>':'')+'<button onclick="lost()">Lost loot · '+p.floorLoot.length+'</button><details><summary aria-label="Inventory help">Help</summary><p>Temper adds two ranks and raises rarity. Tap loot labels to collect. Open Lost loot to collect timed items before they expire. Menu time is paused. Full packs hold chamber caches. Select a pack item to compare, equip or sell; arrow keys move between items.</p></details></div><div class="inv-body"><section class="inv-pack" aria-labelledby="inv-pack-title"><h3 id="inv-pack-title">Pack <span>'+p.pack.length+'/24</span></h3><div id="inv-grid" class="inv-grid" role="group" aria-label="Pack items. Arrow keys select; Tab moves to item actions">'+(tiles||'<p class="inv-empty">No items in pack.</p>')+'</div></section><section id="inv-detail" class="inv-detail" role="region" aria-label="Selected item comparison" aria-live="polite">'+inventoryDetail(invPick)+'</section></div></section>')
}
