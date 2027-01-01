// Gameplay-facing adapters. No file writes or global replacements on load.
const BellJournal = (() => {
  const surface=()=>p?.vale && !duel && !crypt() && domain()===0
  function context(){
    return {surface:surface(),here:here(),x:p.x,y:p.y,kills:p.kills,hunt:p.hunt,
      camp:i=>({x:camps[i][0],y:camps[i][1]}),
      enemy:i=>mobs.find(m=>m.id===i&&m.hp>0),
      get prey(){
        let best=null
        for(const m of mobs) if(m.hp>0 && m.home && m.type!==4 && !m.tidekeeper &&
          (!best || dist(m)<dist(best))) best=m
        return best
      }}
  }
  function beat(base){
    const q=p.bell
    if(!q?.tracking || !surface() || moonNearby() || abyssNear()) return base
    if(!q.accepted && base) return base
    const b=SunfallBell.objective(q,context())
    // Keep live attackers out of the marker interface.
    if(b.point && dist(b.point)<38) b.point=null
    if(b.point) b.point={x:b.point.x,y:b.point.y}
    return {...b,bell:true}
  }
  function credit(m){
    const next=SunfallBell.defeat(p.bell,m,surface())
    if(next!==p.bell) p.bell=next
  }
  function perfect(m){
    if(!p.bell?.bound || !surface() || !mobs.includes(m) || !(m.hp>0) ||
       m.arrival>0 || dist(m)>=430 || obstruction(p,m)) return
    Resonance.mark(m,true)
    say('Aftertone ◆ '+Resonance.label()+' marked • or counter')
  }
  function change(op){
    const next=SunfallBell.action(p.bell,op,context())
    if(!next){
      const t=SunfallBell.riddle(p.bell,context())
      if(t && op.startsWith('answer-')) journal(t.clue)
      return false
    }
    const candidate={...p,bell:next}
    // Do not grant or present a new state until the existing guarded write succeeds.
    try {
      if(runtimeFault) throw Error()
      commit(candidate)
    } catch {
      journal('Save failed. Your last step is still available. Export before leaving.')
      return false
    }
    p.bell=next
    slots[p.k]=copyHeroData(p)
    journal()
    return true
  }
  function card(){
    const q=p.bell
    const detail=!q?'Find the wolf on the brass road west of Sunfall.':
      q.bound?'Aftertone • Perfect evades mark the attacker':
      surface()?SunfallBell.objective(q,context()).title:'Return to the Vale to continue'
    return '<div class="quiet" style="margin-bottom:8px"><button style="margin:0;min-height:44px" onclick="BellJournal.journal()">Bell • The lost keeper</button><p style="margin:4px 0">'+detail+'</p></div>'
  }
  function journal(error=''){
    const q=p.bell, ctx=context()
    const next=!q?'Follow the three brass inlays west of Sunfall. Hunt the Briar Wolf.':
      q.bound?'Ilyen answers. Every window in Sunfall lights up, one by one.':
      !ctx.surface?'Return to the Vale. The bell waits.':SunfallBell.objective(q,ctx).hint
    const unlocked=q?SunfallBell.pages.filter(([bit])=>!bit || (q.found&bit)):[]
    const choices=[['accept','Take the oath'],['listen','Listen'],['bind','Bind Aftertone'],['track',q?.tracking?'Hide guide':'Show guide']]
    const puzzle=SunfallBell.riddle(q,ctx)
    if(puzzle) choices.unshift(...puzzle.choices.map((name,i)=>['answer-'+puzzle.bit+'-'+i,name]))
    const spell=p.k?'Shatter':'Sunder'
    const lesson='In the Vale, perfectly evade a blow to mark its source. Use '+spell+
      ' within four seconds if ready, or take the normal counter. No pack slot needed.'
    const current=puzzle?puzzle.ask:q && !q.accepted && ctx.here?'Veyra holds out the rope. “Swear you’ll bring back a name, even if it’s the king’s.”':
      q && !q.bound && ctx.here && q.found===127?'A ninth stroke is missing. Tie the rope to the gold compass and give Ilyen the last word.':
      q && !q.bound && SunfallBell.action(q,'listen',ctx)?'The crypt door hums. Put your ear to the mark before going below.':next
    const clues=unlocked.map(([bit,name,s])=>'<details style="border-top:1px solid #554735;padding:10px 0" open><summary style="cursor:pointer;color:#e3c597">'+name+'</summary><div style="margin-top:5px;color:#ddd7ca">'+s+'</div></details>').join('')
    const buttons=choices.filter(([op])=>op.startsWith('answer-') || SunfallBell.action(q,op,ctx)).map(([op,title])=>
      '<button style="margin:0;'+(op==='track'?'':'grid-column:1/-1;background:linear-gradient(#75422d,#47271c);border-color:#d6a972')+'" onclick="BellJournal.change(\''+op+'\')">'+title+'</button>').join('')
    const ticks=SunfallBell.pages.map(([bit],i)=>'<path fill="'+(q&&(!bit||q.found&bit)?'#f5cb81':'#201e20')+'" stroke="#aa8757" d="M'+(36+i*24)+' 8l5 6 -5 6 -5 -6Z"/>').join('')
    show('<section style="text-align:left;font:14px/1.45 Arial;color:#ddd7ca"><center>'+
      '<small>Sunfall • '+unlocked.length+' / 8 traces</small><h2 style="font:22px Georgia;color:#ffdfaa">The bell that rang inward</h2>'+
      '<svg width="240" height="25" aria-hidden="true" viewBox="0 0 240 25"><path d="M0 14H240" stroke="#876c4b"/>'+ticks+'</svg></center>'+
      (error?'<p role="alert">'+error+'</p>':'')+
      '<div style="font:italic 16px/1.4 Georgia;color:#ffebc9;margin:6px 0 14px">'+current+'</div>'+
      '<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px">'+buttons+
      '<button style="margin:0" onclick="resume()">Resume</button></div>'+
      '<div style="border-left:2px solid #d4aa68;background:#0b101780;padding:10px 12px;margin:14px 0"><b style="color:#f3ca85">'+(q?.bound?'Aftertone • Bound':'Earn Aftertone')+'</b><br>'+lesson+'</div>'+
      clues+'<p>'+(q?.bound?'Try it on the road to Frost Abbey. Beyond the door, clear three chambers. Keep a slot for each cache.':'Elite and boss loot waits in Pack → Lost loot. Ordinary drops fade in 30 active seconds.')+'</p>'+
      '<button onclick="menu(\'journey\')">Journey</button></section>')
  }
  return {beat,credit,perfect,change,card,journal}
})()
