"""Paired input trace from a new slot. A saved baseline hero also crosses into the candidate."""
from browser_test import *

def trace(b,candidate):
    a=b.new_page(viewport=dict(width=390,height=844),has_touch=True)
    a.set_default_timeout(5000)
    errors=[]
    a.on('pageerror',lambda e:errors.append(str(e)))
    attach(a,'knight.html',True,candidate)
    j=a.evaluate
    j('''()=>{
        sound=false;frame(0)
        window.tick=n=>{for(let i=0;i<n&&live;i++) step(.02);draw();hudText()}
        tick(51)
    }''')
    # Real pointer inputs, fixed timestep. No hero/enemy state edits.
    pos=j('place(mobs.find(m=>m.id===0).x,mobs.find(m=>m.id===0).y,34)')
    print('wolf',pos,flush=True)
    a.touchscreen.tap(*pos[:2])
    j('tick(175)')
    print(j('[p.x,p.y,p.kills,goal.innerText]'),flush=True)
    assert j('p.kills===1&&live')
    if j('tagsOnFloor.length'):
        xy=j('[tagsOnFloor[0].X,tagsOnFloor[0].Y]')
        a.touchscreen.tap(*xy)
    j('tick(2)')
    xy=j('place(0,0,0)')
    a.touchscreen.tap(*xy[:2])
    j('tick(115)')
    assert j('here()&&p.pack.length===1')
    state=json.loads(j('encode(p)'))
    state.pop('bell',None)
    label='after' if candidate else 'before'
    a.screenshot(path=str(ROOT/(label+'.jpg')),quality=88)
    if candidate:
        a.locator('#bag').tap()
        a.get_by_role('button',name='Journey',exact=True).tap()
        a.get_by_role('button',name='Bell • The lost keeper').tap()
        a.screenshot(path=str(ROOT/'oath.jpg'),quality=88)
        a.get_by_role('button',name='Take the oath').tap()
        a.get_by_role('button',name='Resume').tap()
        j('tick(1)')
        assert j('p.bell.accepted && journeyBeat().title.includes("West")')
    assert not errors,errors
    a.close()
    return state

if __name__=='__main__':
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
        old=trace(b,False)
        new=trace(b,True)
        assert old==new
        a=b.new_page()
        attach(a,'index.html',True)
        a.set_input_files('#file',dict(name='old.json',mimeType='application/json',buffer=json.dumps(old).encode()))
        a.wait_for_function('!!p&&live',polling=40,timeout=4000)
        assert json.loads(a.evaluate('encode(p)'))==old
        print('PASS matched tap trace, old save import',old['kills'],old['hp'],old['gold'],old['xp'],old['pack'])
        b.close()
