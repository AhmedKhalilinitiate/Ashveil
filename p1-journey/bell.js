// The Bell That Rang Inward. Pure rules shared by the journal and simulation.
const SunfallBell = (() => {
  const id = 'sunfall.bell'
  const reward = 'sunfall.aftertone'
  const WEST = 1, EAST = 2, KING = 4, ABBEY = 8
  const home = {x:0,y:0}, abbey = {x:0,y:-940}
  // Existing Vale camps 16, 23 and 35. Traces cost no items and cannot be consumed.
  const sites=[
    {bit:16,need:WEST,x:-991,y:55,name:'Witchwood',hint:'Follow the collar west to the old roots.',
     ask:'Inside the knot you find a tiny tongue of bronze. Which way did the child want the bell to ring?',
     choices:['Toward the gate','Inward','Out to sea'],answer:1,clue:'Read the words inside the iron collar.'},
    {bit:32,need:EAST,x:1185,y:-210,name:'Cinder Ridge',hint:'The guard’s orders lead northeast to the slag.',
     ask:'You find the captain’s seal baked into the slag. Whose tally did the captain order the guards to omit?',
     choices:['The dead','The living','The guards'],answer:0,clue:'Find the guard’s order in the sailcloth below.'},
    {bit:64,need:48,x:30,y:660,name:'The Barrows',hint:'Two prints point south to the burial ground.',
     ask:'You find the ninth grave. One object can give the nameless dead a voice. What fits the hollow in the bell?',
     choices:['The iron collar','The captain’s seal','The bronze tongue'],answer:2,clue:'A tongue was hidden in the roots of Witchwood.'}
  ]
  const available=(q,t)=>q?.accepted && !(q.found&t.bit) && (q.found&t.need)===t.need
  const near=(c,t)=>Math.hypot(c.x-t.x,c.y-t.y)<125
  const riddle=(q,c)=>c.surface && sites.find(t=>available(q,t)&&near(c,t))
  const pages = [
    [0, 'Three brass teeth', 'A scrap of bell rope hangs from the wolf’s jaw. Three brass inlays point back to Sunfall. Someone filed the same name off each one.'],
    [WEST, 'West • The collar', 'Inside the iron collar, a child scratched a bell with no tongue. Two words survive beneath it. “Ring inward.”'],
    [16, 'Witchwood • Bronze', 'Roots have grown through the hole in a bronze tongue. A child pushed it deep into the tree to keep it from the king.'],
    [EAST, 'East • The orders', 'A strip of sailcloth under the guard’s mail reads “Bar the gate. If the bell sounds, count only the living.” A smaller hand has added one more tally.'],
    [32, 'Cinder Ridge • Wax', 'The wax seal carries the same thumbprint twice. Once in the wax, once in blood. A small print beside it points south.'],
    [64, 'Barrows • A voice', 'The bell shivers against your palm. From an empty grave you hear a door slam, then three slow knocks from the abbey in the north.'],
    [ABBEY, 'Frost Abbey • The lintel', 'The stone is worn smooth at a child’s height. You press your ear to the groove. From below the abbey a voice counts the spaces between the blows.'],
    [KING, 'North Gate • The name', 'The crown splits along an old weld. Its inner rim bears the missing name. Ilyen, keeper of the bell, aged nine. The king wore the silence he ordered.']
  ]
  function read(q, hero) {
    if(q === undefined) return
    if(!q || Object.keys(q).sort().join() !== 'accepted,bound,found,tracking,v' ||
       q.v !== 1 || !Number.isInteger(q.found) || q.found < 0 || q.found > 127 ||
       typeof q.accepted !== 'boolean' || (!q.accepted && q.found!==0) || typeof q.bound !== 'boolean' || typeof q.tracking !== 'boolean' ||
       (q.bound && (q.found !== 127 || q.tracking)) ||
       sites.some(t=>(q.found&t.bit) && (q.found&t.need)!==t.need) ||
       ((q.found & ABBEY) && !(q.found&64)) ||
       ((q.found & KING) && !hero.boss) ||
       hero.kills < 1 + [WEST,EAST,KING].filter(bit=>q.found & bit).length)
      throw Error('Invalid Sunfall bell record')
    return {...q}
  }
  // Called after existing kill credit, before the same kill's normal save.
  function defeat(q,m,surface) {
    if(!surface || !(m.hp <= 0) || q?.bound) return q
    if(!q) return m.id===0 && m.type===5
      ? {v:1,accepted:false,found:0,bound:false,tracking:true} : undefined
    if(!q.accepted) return q
    const bit = m.id===2 && m.type===5 && m.elite ? WEST :
      m.id===9 && m.type===2 && m.elite ? EAST :
      m.id==='king' && m.type===4 ? KING : 0
    return !bit || q.found & bit ? q : {...q,found:q.found|bit}
  }
  function action(q,op,ctx) {
    if(!q || q.bound || !ctx.surface) return null
    if(op==='track') return {...q,tracking:!q.tracking}
    if(op==='accept' && !q.accepted && ctx.here) return {...q,accepted:true,tracking:true}
    const t=riddle(q,ctx)
    if(t && op==='answer-'+t.bit+'-'+t.answer) return {...q,found:q.found|t.bit}
    if(op==='listen' && (q.found&64) && !(q.found&ABBEY) &&
        Math.hypot(ctx.x,ctx.y+940)<150) return {...q,found:q.found|ABBEY}
    if(op==='bind' && q.found===127 && ctx.here) return {...q,bound:true,tracking:false}
    return null
  }
  function objective(q,c) {
    const beat=(title,hint,point)=>({title,hint,point})
    const f=q.found
    if(!q.accepted)
      return beat(c.here?'A name filed away':'Carry the rope home',c.here?'Hero → Journey → Bell → Take the oath.':'Gold diamond • Rest at Sunfall.',home)
    const field=t=>beat(t.name+' • Trace',near(c,t)?'Hero → Journey → Bell → Read the clue.':t.hint,t)
    if(available(q,sites[0])) return field(sites[0])
    for(const [bit,i,title,hint] of [
      [WEST,2,'West • The iron collar','Hunt the elite wolf. Read its collar in Journey.'],
      [EAST,9,'East • The last tally','Defeat the elite guard southeast of Sunfall.']
    ]) if(!(f&bit)) return beat(title,hint,c.enemy(i)||c.camp(i))
    const pending=sites.find(t=>available(q,t))
    if(pending) return field(pending)
    if(!(f&ABBEY) && !(f&KING) && c.hunt>=8 && c.enemy('king') && Math.hypot(c.x-c.enemy('king').x,c.y-c.enemy('king').y)<290)
      return beat('The Crownless blocks the road','Step clear of the ring. Strike on recovery.',c.enemy('king'))
    if(!(f&ABBEY)) return beat('Frost Abbey • Listen',
      Math.hypot(c.x,c.y+940)<150?'Hero → Journey → Bell → Listen.':'Find the crypt door in the far north.',abbey)
    if(!(f&KING)) {
      if(c.hunt<8) return beat('Wake the Crownless • '+c.hunt+'/8','Hunt in the Vale. Follow the nearest trail.',c.prey||home)
      return beat('North Gate • The Crownless','Leave the warning ring. Strike after the blow.',c.enemy('king')||{x:0,y:-266})
    }
    return beat(c.here?'Bind the keeper’s gift':'Sunfall • Ring inward', c.here?'Hero → Journey → Bell → Bind Aftertone.':'Return to the gold compass. Rest inside.',home)
  }
  return {id,reward,read,defeat,action,objective,pages,riddle,sites}
})()
if(typeof module!=='undefined') module.exports=SunfallBell
