"""P2 deterministic real-input detour: non-Briar first kill, loot, return, manual Bell discovery.
Uses disposable browser, pinned production/candidate page. No character/mob-state manipulation.
Fixed simulation step excludes human pacing claims.
"""
import json,os,math,re
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=Path(os.environ['ASHVEIL_DISCOVERY_ROOT'])
OUT=Path('/tmp/ashveil-discovery-evidence');OUT.mkdir(exist_ok=True)
def play(b,name,mode,k,viewport,touch):
    a=b.new_page(viewport=viewport,has_touch=touch,device_scale_factor=1);a.set_default_timeout(5000)
    raw=(BASE/name).read_bytes();errors=[];trace=[]
    a.on('pageerror',lambda e:errors.append(str(e)))
    a.route('**/*',lambda r:r.fulfill(body=raw,content_type='text/html; charset=utf-8') if r.request.resource_type=='document' else r.abort())
    a.add_init_script("window.requestAnimationFrame=()=>0;Math.random=()=>.61")
    a.goto('https://discovery.invalid/'+name+('?classic=1' if mode!='desktop-webgl' else ''))
    if name=='index.html':
        a.locator('#classes button').nth(k).click()
    a.wait_for_function('!!p && live')
    j=a.evaluate
    j("""()=>{sound=false;frame(0);window.tick=n=>{for(let i=0;i<n&&live;i++)step(.02);draw();hudText()};tick(50)}""")
    def capture(label):
        s=j("""()=>({x:p.x,y:p.y,hp:p.hp,kills:p.kills,pack:p.pack.length,bell:p.bell||null,live,here:here(),first:journeyBeat()?.title||null,goal:goal.innerText,notice:notice.innerText,ground:p.floorLoot.length,sim:time,fault:runtimeFault})""")
        print(mode,label,s,flush=True);trace.append(dict(label=label,state=s));a.screenshot(path=str(OUT/(mode+'-'+label+'.jpg')),quality=80)
        assert s['live'] and not s['fault'],s
        return s
    def point(x,y):
        if touch:a.touchscreen.tap(x,y)
        else:a.mouse.click(x,y)
    def action(i):
        if touch:a.locator('#actions button').nth(i).tap()
        else:a.keyboard.press(['q','Space','k','j'][i])
    def move(dx,dy,n):
        if touch:
            r=a.locator('#stick').bounding_box();x=r['x']+r['width']/2;y=r['y']+r['height']/2
            c=a.context.new_cdp_session(a)
            c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y,'id':1}]})
            c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*44,'y':y+dy*44,'id':1}]})
            j(f'tick({n})')
            c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});c.detach()
        else:
            keys=(['a' if dx<0 else 'd'] if abs(dx)>.25 else [])+(['w' if dy<0 else 's'] if abs(dy)>.25 else [])
            for key in keys:a.keyboard.down(key)
            j(f'tick({n})')
            for key in keys:a.keyboard.up(key)
    def approach(tx,ty,min_distance=90):
        for _ in range(20):
            x,y=j('[p.x,p.y]');dx,dy=tx-x,ty-y;d=math.hypot(dx,dy)
            if d<=min_distance:return
            move(dx/d,dy/d, min(40,max(8,round((d-min_distance)/3))))
        assert math.hypot(j('p.x')-tx,j('p.y')-ty)<=min_distance+35, (tx,ty,j('[p.x,p.y]'))
    def hunt(i,killtarget):
        for _ in range(45):
            if j('p.kills')>=killtarget:break
            q=j(f"""()=>{{let m=mobs.find(m=>m.id==={i}&&m.hp>0);return m?{{pos:place(m.x,m.y,34),x:m.x,y:m.y,d:dist(m),hp:m.hp}}:null}}""")
            assert q,q
            if q['d']>145 and (not(12<q['pos'][0]<viewport['width']-12 and 100<q['pos'][1]<viewport['height']-145)):
                approach(q['x'],q['y'],115)
            elif 12<q['pos'][0]<viewport['width']-12 and 100<q['pos'][1]<viewport['height']-145:
                point(*q['pos'][:2])
            if j('p.hp<life()*.45'):action(0)
            if j('!!closingThreat()'):action(1)
            else:action(3)
            j('tick(20)')
        assert j(f'p.kills==={killtarget}') and j(f'!mobs.some(m=>m.id==={i}&&m.hp>0)'),j('[p.kills,p.hp,live,mobs.map(m=>[m.id,m.hp])]')
    capture('start')
    # East guard id=6 is deliberately not the named Briar Wolf id=0.
    approach(271,74,140);hunt(6,1)
    s=capture('non-briar-first-kill');assert s['kills']==1 and s['bell'] is None
    for _ in range(8):
        if j('p.pack.length')>0:break
        drops=j('tagsOnFloor.map(d=>[d.X,d.Y])')
        if drops:point(*drops[0]);j('tick(10)')
        else:
            q=j('p.floorLoot[0]&&[p.floorLoot[0].x,p.floorLoot[0].y]')
            if q:approach(*q,45)
            if not touch:a.keyboard.press('e')
            j('tick(10)')
    assert j('p.pack.length===1 && p.floorLoot.length===0')
    approach(0,0,65);j('tick(10)')
    s=capture('non-briar-return');assert s['here'] and s['bell'] is None and s['first'] is None
    # Recovery via existing manual journal: no forced quest credit.
    a.locator('#bag').click();a.get_by_role('button',name='Journey',exact=True).click()
    a.get_by_role('button',name='Bell • The lost keeper',exact=True).click()
    assert 'Follow the three brass inlays west of Sunfall' in a.locator('#panel').inner_text()
    assert a.get_by_role('button',name='Take the oath',exact=True).count()==0
    a.screenshot(path=str(OUT/(mode+'-manual-west-hint.jpg')),quality=80)
    a.get_by_role('button',name='Resume',exact=True).click()
    approach(-185,-97,130);hunt(0,2)
    s=capture('named-briar-recovered');assert s['kills']==2 and s['bell'] and not s['bell']['accepted']
    approach(0,0,65)
    a.locator('#bag').click();a.get_by_role('button',name='Journey',exact=True).click();a.get_by_role('button',name='Bell • The lost keeper',exact=True).click()
    a.get_by_role('button',name='Take the oath',exact=True).click()
    assert j('p.bell.accepted&&!p.bell.bound')
    a.screenshot(path=str(OUT/(mode+'-oath.jpg')),quality=80)
    assert not errors,errors;a.close()
    return dict(mode=mode,trace=trace,errors=errors)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
    results=[]
    for mode,name,k,viewport,touch in [('desktop-webgl','index.html',0,{'width':1200,'height':760},False),('classic-touch','knight.html',0,{'width':390,'height':844},True)]:
        results.append(play(b,name,mode,k,viewport,touch))
    (OUT/'detour.json').write_text(json.dumps(results,indent=2));b.close()
