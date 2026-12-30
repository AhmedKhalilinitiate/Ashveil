"""Run from repo root with Python, playwright and its Chromium browser."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json, os

legacy = dict(v=1,k=0,x=3500,y=800,seed=555,hp=158,mp=45,l=4,xp=40,gold=124,
              kills=19,boss=1,hunt=1,flask=2,t=[1,1,1],gear=[3,2,1],rune=1,dead=[])
sunfall = dict(legacy,vale=True,intro=True,skill=30,rest=2,x=0,y=0,gold=400,l=6)
original=json.dumps(legacy)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'))
    page=browser.new_page(viewport={'width':390,'height':844},has_touch=True)
    errors=[]
    page.on('pageerror',lambda error: errors.append(str(error)))
    page.on('dialog',lambda dialog: dialog.accept())
    page.set_default_timeout(15000)
    # Keep save tests independent of software WebGL frame time.
    page.add_init_script("addEventListener('DOMContentLoaded',()=>{low=true})")
    page.goto(Path('index.html').resolve().as_uri())
    js=page.evaluate
    def upload(obj):
        data=obj if isinstance(obj,str) else json.dumps(obj)
        page.set_input_files('#file',dict(name='hero.json',mimeType='application/json',buffer=data.encode()))
        page.wait_for_function("!busy")
    def stored():
        return js("localStorage.getItem('ashveil.2.0')")
    js("raw=>localStorage.setItem('ashveil.1.0',raw)",original)
    page.reload()
    page.locator('#classes button').first.tap()
    assert js('[p.v,p.l,p.xp,p.gold,p.gear,p.vale,p.x]')==[2,4,40,124,[3,2,1],False,3500]
    assert js("localStorage.getItem('ashveil.1.0')")==original
    js('menu()')
    upload(sunfall)
    assert js('[p.l,p.gold,p.skill,p.rest]')==[6,400,30,2]
    js('menu()')
    before=stored()
    for bad in [dict(sunfall,style="staff"),dict(sunfall,style="invalid"),'{',dict(legacy,v=99),dict(legacy,t=[999,1,1]),dict(legacy,v=2),dict(sunfall,skill=-7)]:
        upload(bad)
        assert stored()==before
    js("void (Storage.prototype.setItem=function(){throw new DOMException('Full','QuotaExceededError')})")
    upload(legacy)
    assert stored()==before
    page.reload()
    js("""()=>{const set=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){
        if(k==='ashveil.2.0')throw new Error('interrupted');return set.call(this,k,v)}}""")
    upload(legacy)
    assert stored()==before
    page.reload()
    page.locator('#classes button').first.tap()
    page.locator('#orders').tap()
    if os.getenv('SCREENSHOTS'):page.screenshot(path='contracts.jpg')
    js('p.jobs[0]=3;contracts()')
    page.get_by_role('button',name='Forge',exact=True).tap()
    assert js('[p.claimed,p.charm,p.gold]')==[1,1,440]
    page.reload()
    page.locator('#classes button').first.tap()
    assert js('[p.charm,p.gold]')==[1,440]
    js('menu()')
    upload(dict(sunfall,k=1,gold=871))
    assert js('[p.k,p.gold]')==[1,871]
    js('menu()')
    upload(dict(sunfall,gold=901))
    js('vault()')
    assert js("records.some(r=>r.caption.startsWith('Imported')&&r.raw==="+json.dumps(json.dumps(sunfall))+")")
    if os.getenv('SCREENSHOTS'):page.screenshot(path='vault.jpg')
    page.locator('.record').filter(has_text='440 gold').filter(has_text='Before switch').first.get_by_text('Restore').tap()
    assert js('[p.charm,p.gold]')==[1,440]
    assert js("JSON.parse(localStorage.getItem('ashveil.2.1')).gold")==871
    assert js("Object.keys(localStorage).some(k=>k.includes('Before')&&JSON.parse(localStorage[k]).gold===901)")
    js("localStorage.setItem('ashveil.2.0',JSON.stringify({...p,gold:222}))")
    assert not js('save()')
    assert json.loads(stored())['gold']==222
    page.reload()
    js("localStorage.setItem('ashveil.2.0','damaged')")
    page.reload()
    page.locator('#classes button').first.tap()
    assert stored()=='damaged'
    assert page.get_by_text('Save vault',exact=True).last.is_visible()
    assert not errors,errors
    print('PASS migration, file validation, quota, interrupted write, relics, multi-slot restore, stale writers, damaged data')
