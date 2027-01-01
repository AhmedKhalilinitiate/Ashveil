"""Read-only Playwright contract fixture. No game pages are written."""
from pathlib import Path
import os, json, hashlib
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
BASE = Path(os.environ.get('ASHVEIL_ROOT',ROOT.parent))
BLOBS={'index.html':'8cce63383a606a44ef6a453639ffb5b687315f0e',
       'knight.html':'c5ad293541ff8ff1e875c086c782f1ca401f8d29'}

def attach(page, name, classic, candidate=True, scripted=True):
    raw=(BASE/name).read_bytes()
    digest=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    print('source',name,digest,flush=True)
    if os.getenv("REVIEW_NEW_BASE")!="1":
        assert digest==BLOBS[name], 'refresh fixture against reviewed base'
    html=raw.decode()
    start=html.index('\nloadSlots();')
    hooks='\n'.join((ROOT/file).read_text() for file in ('bell.js','journal.js','fixture.js'))
    # This disposable response exists only in the isolated Playwright context.
    def serve(route):
        if route.request.resource_type=='document':
            route.fulfill(content_type='text/html; charset=utf-8',body=html if not candidate else html[:start]+'\n'+hooks+html[start:])
        else:
            route.abort()
    page.route('**/*',serve)
    if scripted: page.add_init_script('window.requestAnimationFrame=()=>0;Math.random=()=>.61')
    page.goto('https://journey.invalid/'+name+('?classic=1' if classic else ''))

def run(b,name,k,classic):
    touch=name=='knight.html' or classic or k==1
    w,h=(390,844) if touch else (1200,760)
    a=b.new_page(viewport=dict(width=w,height=h),has_touch=touch,accept_downloads=True)
    a.set_default_timeout(4500)
    errs=[]
    a.on('pageerror',lambda e:errs.append(str(e)))
    a.on('dialog',lambda d:d.accept())
    j=a.evaluate
    def click(s):
        el=a.get_by_role('button',name=s,exact=True)
        (el.tap if touch else el.click)()
    def journal():
        j('menu("journey")')
        click('Bell • The lost keeper')
    def start():
        if name=='index.html': j(f'start({k})')
        assert j('!!p&&live')
        j('sound=false;frame(0);world();draw();hudText()')
        assert j('!!view3()')== (not classic)
    attach(a,name,classic)
    assert not errs,errs
    start()
    assert j('!p.bell && !decode(JSON.stringify(fresh(p.k))).bell')
    j("""()=>{
      window.killAt=id=>{
        world()
        const m=mobs.find(m=>m.id===id)
        if(!m) throw Error('missing '+id)
        m.arrival=0
        hit(m,10000)
        if(m.hp>0) throw Error('enemy alive')
      }
      window.warpTo=(x,y)=>{p.x=cx=x;p.y=cy=y;world();hudText();draw()}
      killAt(0);warpTo(0,0)
    }""")
    assert j('!p.bell.accepted && !BellJournal.change("bind")')
    journal()
    click('Take the oath')
    click('Resume')
    assert j('firstHunt().title.includes("West")')
    j('killAt(2);killAt(9)')
    for x,y,wrong,right in [(-991,55,'Out to sea','Inward'),(1185,-210,'The guards','The dead'),(30,660,'The iron collar','The bronze tongue')]:
        j(f'warpTo({x},{y})')
        journal()
        before=j('encode(p)')
        click(wrong)
        assert j('encode(p)')==before
        assert j('!!panel.querySelector("[role=alert]")')
        click(right)
        click('Resume')
    j('warpTo(0,-940)')
    assert j('p.bell.found===115 && firstHunt().hint.includes("Listen")')
    journal()
    click('Listen')
    click('Resume')
    assert j('p.bell.found===123 && firstHunt().title.includes("3/8")')
    j('warpTo(0,0);[1,3,4,5,6].forEach(killAt);world();hudText()')
    assert j('firstHunt().title.includes("Crownless")')
    j('killAt("king");warpTo(0,-266)')
    assert j('p.boss===1 && p.bell.found===127 && !BellJournal.change("bind")')
    assert j('p.floorLoot.filter(d=>d.seconds===undefined).length>=3')
    assert j('''()=>{
      warpTo(0,0)
      p.pack=Array.from({length:23},()=>[0,1,3,0])
      p.abyss={v:1,cleared:3,claimed:true}
      p.pack.push([0,5,24,p.k?1:0])
      p.moonwell={v:1,step:3,claimed:true}
      p.jobs=[20,10,8,6];p.claimed=15;p.charm=2
      return save()
    }''')
    before=j('encode(p)')
    a.reload()
    start()
    assert j('p.bell.found===127&&!p.bell.bound')
    journal()
    assert j('''()=>{
      const key=active(p.k), original=localStorage.getItem(key)
      localStorage.setItem(key,encode({...p,gold:p.gold+1}))
      const rejected=!BellJournal.change("bind") && !p.bell.bound && !slots[p.k].bell.bound &&
        JSON.parse(localStorage.getItem(key)).gold===p.gold+1
      localStorage.setItem(key,original)
      return rejected
    }''')
    j('window.normalWrite=Storage.prototype.setItem;Storage.prototype.setItem=()=>{throw Error("quota")};true')
    click('Bind Aftertone')
    assert j('!p.bell.bound&&!slots[p.k].bell.bound&&!!panel.querySelector("[role=alert]")')
    j('Storage.prototype.setItem=normalWrite;true')
    click('Bind Aftertone')
    assert j('p.bell.bound && p.pack.length===24 && !BellJournal.change("bind")')
    after=j('encode(p)')
    x,y=map(json.loads,[before,after])
    for obj in (x,y): del obj['bell']
    assert x==y, [key for key in y if x.get(key)!=y[key]]
    with a.expect_download() as dl:
        j('downloadSave()')
    raw=dl.value.path().read_bytes()
    assert json.loads(raw)==json.loads(after)
    a.reload()
    start()
    assert j('p.bell.bound&&!BellJournal.change("bind")')
    j('localStorage.clear()')
    a.reload()
    if name=='knight.html': assert j('!p.bell')
    a.set_input_files('#file',dict(name='keeper.json',mimeType='application/json',buffer=raw))
    a.wait_for_function('!!p?.bell?.bound',polling=40)
    assert j('!BellJournal.change("bind")&&p.pack.length===24&&p.pack[23][1]===5&&p.moonwell.claimed&&p.charm===2')
    assert j('''()=>{
      const raw=encode(p), corrupt=JSON.parse(raw)
      corrupt.bell.found=0
      restore(JSON.stringify(corrupt),true)
      return encode(p)===raw && localStorage.getItem(active(p.k))===raw
    }''')
    assert j("""()=>{
      sound=false;resume();p.x=cx=-160;p.y=cy=-90;world()
      const enemy=mobs.find(m=>m.hp>0)
      enemy.x=p.x-30;enemy.y=p.y;enemy.arrival=0
      const ring=[{x:p.x,y:p.y,r:40}]
      evade={x:p.x,y:p.y,time:time-.3};dodgeTest(enemy,ring)
      if(Resonance.anchor())return false
      evade={x:p.x,y:p.y,time};dodgeTest(enemy,ring)
      if(Resonance.anchor()!==enemy || !riposte)return false
      hudText();draw()
      act(2);strike()
      return !Resonance.anchor() && cd[2]>0
    }""")
    assert j("""()=>{
      p.floorLoot=[]
      const drop=(elite,boss,tier)=>scatter({x:p.x,y:p.y,elite},boss,.9,tier)
      drop(false,false,0);drop(true,false,0);drop(false,true,0)
      drop(false,false,3);drop(false,false,4)
      p.floorLoot.push({x:60,y:0,zone:0,a:[0,1,3,0]})
      BellJournal.journal();expireDrops(60)
      if(p.floorLoot[0].seconds!==30)return false
      resume();expireDrops(29.99)
      if(p.floorLoot.length!==6)return false
      expireDrops(.02)
      return p.floorLoot.length===5 && p.floorLoot.every(d=>d.seconds===undefined) && save()
    }""")
    assert not errs,errs
    print('PASS',name,k,'Classic' if classic else 'WebGL',flush=True)
    a.close()

if __name__=='__main__':
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
        for name,k in [('index.html',0),('index.html',1),('knight.html',0)]:
            for classic in ((True,) if name=='knight.html' else (False,True)):
                run(b,name,k,classic)
        b.close()
