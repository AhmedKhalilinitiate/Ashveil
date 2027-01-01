"""Integrated production runtime: all seven styles, renderers, normal/Nightfall and wolf/king."""
from browser_test import *
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"),args=['--enable-unsafe-swiftshader','--no-sandbox'])
    count=0
    for classic in (False, True):
        for k in (0,1):
            a=browser.new_page(viewport=dict(width=840,height=650))
            errs=[]
            a.on('pageerror',lambda e:errs.append(str(e)))
            attach(a,'index.html',classic)
            a.evaluate(f'start({k});sound=false;frame(0)')
            assert a.evaluate('!!view3()')==(not classic)
            result=a.evaluate("""()=> {
                const r=[]
                for(let i=0;i<arsenals[p.k].length;i++)for(let night of [false,true])for(let boss of [false,true]){
                    function scenario(bound,spell){
                        live=true;runtimeFault=false;time=10;clearCombat();Resonance.reset()
                        p.x=cx=-110;p.y=cy=-97;p.vale=true;p.room=0;duel=null
                        p.style=i;p.night=night;p.mp=100;p.hp=life();p.kills=10;p.boss=1
                        p.bell=bound?{v:1,accepted:true,found:127,bound:true,tracking:false}:undefined
                        mobs=[];shots=[];fx=[];cd=[0,0,0,0];queued=null;swing=0;dash=0;combo=0;target=focus=null
                        spawn(-185,-97,boss?4:5,boss?'king':0)
                        const m=mobs[0];m.arrival=0;m.hp=m.max=10000;m.wait=9;m.guard=0;m.cast=null
                        const ring=[{x:p.x,y:p.y,r:40}]
                        evade={x:p.x,y:p.y,time};dodgeTest(m,ring)
                        if((Resonance.anchor()===m)!==bound||!riposte)throw Error('mark gate')
                        const mp=p.mp
                        act(spell?2:3);if(!queued)throw Error('action rejected')
                        strike()
                        const after={damage:10000-m.hp,mp:mp-p.mp,cd:cd[spell?2:3],counter:riposte>0,projectiles:shots.map(s=>[s.damage,s.n,s.crit,s.perfect])}
                        if(spell && Resonance.anchor())throw Error('not consumed')
                        return after
                    }
                    let a=scenario(false,true),b=scenario(true,true),c=scenario(false,false),d=scenario(true,false)
                    if(!(b.damage>a.damage && a.damage>0 && b.mp===a.mp && b.cd===a.cd && c.damage===d.damage && c.mp===d.mp && c.cd===d.cd && !c.counter && !d.counter && JSON.stringify(c.projectiles)===JSON.stringify(d.projectiles)))throw Error(JSON.stringify({i,night,boss,a,b,c,d}))
                    r.push({i,night,boss,spell:[a.damage,b.damage],counter:[c.damage,d.damage],ranged:c.projectiles.length})
                }
                return r
            }""")
            print('CLASS',k,'CLASSIC',classic,result,flush=True)
            count+=len(result)
            assert not errs,errs
            a.close()
    browser.close()
    assert count==56
    print('PASS',count,'matched weapon/renderer/difficulty/enemy combinations')
