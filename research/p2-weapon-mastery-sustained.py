"""P2 actual game-loop balance audit. Synthetic fixtures only; no human pacing claims."""
import os,json,sys,hashlib,statistics
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'p1-journey'))
from browser_test import attach
BASE='2a921a39abcae5295f60b4b7316ba34e0eeb72b4'
raw=(ROOT/'index.html').read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==BASE
edits=[["const activeTechnique=()=>techniques[p.k][p.style]","const skillMastery=[\n [{guardBreak:true},{reach:150},{wardHit:2.75},{limit:3}],\n [{radius:120},{dualRefund:18},{width:43}]\n]\nconst activeTechnique=()=>rank()>=2?{...techniques[p.k][p.style],...skillMastery[p.k][p.style]}:techniques[p.k][p.style]"],["dist(m,primary)<96","dist(m,primary)<(t.radius||96)"],["techWardUntil=time+2","techWardUntil=time+(targets.length?(t.wardHit||2):2)"],["for(const m of targets){\n  effect(m,28,color,.36)","for(const m of targets){\n  if(t.guardBreak&&m.type===2&&m.guard>time&&!m.trial&&!m.divine){m.guard=0;if(!reduced)effect(m,35,'#ffd592',.4,'Guard opened')}\n  effect(m,28,color,.36)"],["if(t.mode==='split'&&targets.length)p.mp=min(100,p.mp+12)","if(t.mode==='split'&&targets.length)p.mp=min(100,p.mp+(targets.length>=2?(t.dualRefund||12):12))"]]
changed=raw.decode()
for before,after in edits:
    assert changed.count(before)==1,(before,changed.count(before))
    changed=changed.replace(before,after)
mastered=changed.encode()
SCRIPT=r"""({k,style,seed,night,bound,react,rank,opening,use})=>{
    // Explicit synthetic matched character fixture, no fixture damage or artificial timeline after start.
    slots[k]=null;start(k);sound=false;time=0;clearCombat();Resonance.reset();
    window.testSeed=seed;
    p.x=cx=0;p.y=cy=-385;p.kills=10;p.hunt=8;p.boss=rank;p.l=rank?18:3;p.skill=rank?60:7;p.xp=0;
    p.gear=rank?[4,3,3]:[0,0,0];p.style=style;p.night=night;p.hp=life();p.mp=100;p.flask=3;
    p.bell=bound?{v:1,accepted:true,found:127,bound:true,tracking:false}:undefined;
    // Existing rank-one boss is used because Aftertone cannot be earned before first boss.
    mobs=[];shots=[];fx=[];respawn=[];for(let i=0;i<camps.length;i++)respawn[i]=1000;
    spawn(0,-266,4,'king');let m=mobs[0];m.hp*=4;m.max=m.hp;shield=0;keys={};target=null;
    let casts=[],last=null,reward=0,evades=0,damage=0,low=p.hp,spellUses=0,counter=0,aftertone=0,firstSpecial=null;
    let beforeHP=p.hp,oldCd=0,mark=false,techUses=0,releases=0,lastReady=0,lastArt=null,minMana=100;
    const tap=(key)=>{window.dispatchEvent(new KeyboardEvent('keydown',{key}));window.dispatchEvent(new KeyboardEvent('keyup',{key}))};
    const inside=(a)=>a&&(a.spots||[a]).some(z=>Math.hypot(p.x-z.x,p.y-z.y)<z.r&&Math.hypot(p.x-z.x,p.y-z.y)>=(z.inner||0));
    const castInfo=(a)=>({label:a.label,duration:a.duration,phase:m.hp<m.max*.5?'rage':'normal',r:a.r??null,inner:a.inner??0,zones:(a.spots||[a]).length});
    // Actual game step drives cast countdown, injury, attack, projectiles, all rewards.
    for(let i=0;i<4500&&live&&m.hp>0;i++){
      if(m.cast&&m.cast!==last){casts.push(castInfo(m.cast));last=m.cast}
      if(react&&inside(m.cast)&&m.cast.t<=.18&&cd[1]<=0){
        const a=m.cast,dx=p.x-m.x,dy=p.y-m.y;
        // Use a permitted real-direction dodge; inward for hollow ring, otherwise perpendicular/out.
        let angle=a.inner?Math.atan2(-dy,-dx):Math.atan2(dy,dx);
        if(a.spots)angle+=Math.PI/2;
        face=angle;let key=Math.abs(Math.cos(angle))>=Math.abs(Math.sin(angle))?(Math.cos(angle)>0?'d':'a'):(Math.sin(angle)>0?'s':'w');
        window.dispatchEvent(new KeyboardEvent('keydown',{key}));
        tap(' ');window.dispatchEvent(new KeyboardEvent('keyup',{key}));evades++;
      }
      if(!opening||spellUses>0){if(!dash&&m.arrival<=0&&!m.cast&&dist(m)>range()-15)target=m}else target=null;
      if(p.hp<life()*.48&&cd[0]<=0)tap('q');
      const anchored=!!Resonance.anchor();
      if(opening&&!counter&&i<350){const prior=p.hp;step(.02);if(p.hp<prior)damage+=prior-p.hp;low=Math.min(low,p.hp);if(riposte>0){counter++;mark=true}continue}
      if(m.arrival<=0&&dist(m)<(opening&&!spellUses?400:range()+35)&&(!m.cast||!react||m.cast.t>.35)){
        if(use&&techniqueReady<=time&&p.mp>=activeTechnique().cost&&dist(m)<activeTechnique().reach)tap('l');
        if(cd[2]<=0&&p.mp>=spellCost()&&(opening||anchored||!riposte))tap('k');
        if(cd[3]<=0&&(!opening||counter===0||spellUses>0||cd[2]>0))tap('j');
      }
      const prior=p.hp;step(.02);
      if(p.hp<prior)damage+=prior-p.hp;
      low=Math.min(low,p.hp);
      if(cd[2]>oldCd+.1){spellUses++;if(firstSpecial===null)firstSpecial={time,mhp:m.hp,max:m.max,priorCounter:counter,anchored}}
      oldCd=cd[2];if(techniqueReady>lastReady+.1){techUses++;lastReady=techniqueReady}let art=fx.findLast(f=>f.techArt);if(art&&art!==lastArt){releases++;lastArt=art}minMana=Math.min(minMana,p.mp);if(!Number.isFinite(p.mp)||p.mp<-.001||p.mp>100.001)throw new Error('mana bounds');
      if(riposte>0&&!mark){counter++;mark=true}else if(riposte<=0)mark=false;
      if(anchored&&!Resonance.anchor())aftertone++;
    }
    return {k,style,seed,night,bound,react,rank,use,techUses,releases,minMana,won:m.hp<=0&&p.boss===rank+1,live,seconds:Math.round(time*100)/100,
      hp:Math.round(p.hp),lowest:Math.round(low),damage:Math.round(damage),evades,counter,spellUses,aftertone,
      casts,firstSpecial,remaining:Math.max(0,Math.round(m.hp)),flask:p.flask,gold:p.gold,xp:p.xp,protected:p.floorLoot.filter(d=>d.seconds===undefined).length}
}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader','--no-sandbox'])
    out=[]
    for classic in [False,True]:
      for prototype in [False,True]:
       for k in [0,1]:
        a=b.new_page(viewport={'width':960,'height':600})
        errors=[];a.on('pageerror',lambda e:errors.append(str(e)))
        a.add_init_script("window.requestAnimationFrame=()=>0;window.testSeed=1;Math.random=()=>((window.testSeed=Math.imul(window.testSeed,1664525)+1013904223>>>0)/4294967296)")
        a.route('**/*',lambda route:route.fulfill(content_type='text/html',body=mastered if prototype else raw) if route.request.resource_type=='document' else route.abort())
        a.goto('https://p2balance.invalid/index.html'+('?classic=1' if classic else ''))
        a.evaluate(f'start({k});sound=false;frame(0)')
        assert a.evaluate('!!view3()')==(not classic)
        # fixed-step fixture is not a physical-frame benchmark
        for style in range(3 if k else 4):
          for night in [False,True]:
            for seed in [17,29,43]:
              for rank,bound in [(5,True)]:
                for react in [False,True]:
                  for use in [True]:
                    r=a.evaluate(SCRIPT,dict(k=k,style=style,seed=seed,night=night,bound=bound,react=react,rank=rank,opening=False,use=use))
                    r['classic']=classic;r['prototype']=prototype;out.append(r)
        assert not errors,errors
        a.close()
    b.close()
    assert len(out)==336,len(out)
    assert all(r['techUses']>=r['releases'] for r in out)
    assert any(r['releases']>0 for r in out if r['use'])
    print(json.dumps(out),flush=True)
    Path(os.environ.get('RESULT','/tmp/weapon-mastery-sustained.json')).write_text(json.dumps(out,indent=2))
    for classic in [False,True]:
      for night in [False,True]:
        for react in [False,True]:
          for bound in [False,True]:
            rows=[r for r in out if (r['classic'],r['night'],r['react'],r['bound'])==(classic,night,react,bound)]
            if not rows: continue
            wins=[r for r in rows if r['won']]
            print(classic,night,react,bound,'wins',len(wins),'/',len(rows),'median seconds',statistics.median([r['seconds'] for r in wins]) if wins else None,'damage',statistics.median(r['damage'] for r in rows),'counter',sum(r['counter'] for r in rows),'mark consumed',sum(r['aftertone'] for r in rows))
