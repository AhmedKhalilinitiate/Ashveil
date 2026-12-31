"""Visual inventory before/after and actual keyboard/touch action contracts."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import os,sys,re,json,base64
root=Path('inventory-grid-proof');root.mkdir(exist_ok=True)
cases=[('desktop',1366,768,0,False,'index.html'),('portrait',390,844,1,True,'index.html'),('compact-classic',360,800,0,True,'knight.html'),('landscape',844,390,0,True,'index.html')]
fixture="""k=>{start(k);sound=false;p.l=10;p.gold=1000;p.worn=[[0,1,3,0],[1,2,4,3],[2,1,2,1]];p.pack=[[0,2,5,2],[1,1,2,0],[2,3,6,1],AbyssRules.godItem(k),...Array.from({length:20},(_,i)=>[i%3,1+i%3,2+i%5,i%4])];p.abyss={v:1,cleared:3,claimed:true};p.floorLoot=[{x:70,y:0,a:[0,1,2,0],zone:0}];p.hp=life();draw();inventory();return encode(p)}"""
before_index=sys.argv[1];before_classic=sys.argv[2]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--enable-unsafe-swiftshader'])
 for name,w,h,k,touch,page in cases:
  old=b.new_page(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch)
  old.add_init_script("Math.random=()=>.5" if page=='knight.html' else "window.requestAnimationFrame=()=>{};Math.random=()=>.5")
  old.goto(Path(before_classic if page=='knight.html' else before_index).resolve().as_uri())
  if page=='knight.html':old.locator('#starting').wait_for(state='hidden',timeout=30000)
  old.evaluate(fixture,k);old.wait_for_timeout(250);old.screenshot(path=str(root/f'{name}-before.png'));old.close()
  a=b.new_page(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch)
  errs=[];a.on('pageerror',lambda e:errs.append(str(e)))
  a.add_init_script("Math.random=()=>.5" if page=='knight.html' else "window.requestAnimationFrame=()=>{};Math.random=()=>.5")
  a.goto(Path(page).resolve().as_uri())
  if page=='knight.html':a.locator('#starting').wait_for(state='hidden',timeout=30000)
  encoded=a.evaluate(fixture,k)
  assert a.locator('#inv-grid button').count()==24 and a.get_by_role('button',name='Equip',exact=True).count()==1
  assert a.locator('[data-pack-index="0"]').get_attribute('aria-pressed')=='true'
  assert a.evaluate("""()=>{let p=document.getElementById('panel'),r=p.getBoundingClientRect();return p.scrollWidth<=p.clientWidth+2&&r.width<=innerWidth+1&&r.height<=innerHeight+1&&[...p.querySelectorAll('.inv-tile,.inv-nav button,.inv-detail-actions button')].every(b=>{let q=b.getBoundingClientRect();return q.width>=44&&q.height>=44})}"""),name
  assert a.evaluate("()=>{let q=document.querySelector('#inv-grid button').getBoundingClientRect();return q.top>=0&&q.bottom<=innerHeight}"),name+' first pack tile below initial viewport'
  a.wait_for_timeout(250);a.screenshot(path=str(root/f'{name}-after.png'))
  def choose(i):
   btn=a.locator(f'[data-pack-index="{i}"]')
   if touch:btn.tap()
   else:btn.click()
   assert btn.get_attribute('aria-pressed')=='true'
  choose(3)
  assert a.get_by_role('button',name='Soulbound',exact=True).is_disabled()
  assert a.evaluate('encode(p)')==encoded,'pack selection mutated save'
  a.screenshot(path=str(root/f'{name}-god-detail.png'))
  if not touch:
   a.locator('.inv-utility summary').focus();a.keyboard.press('Tab');assert a.evaluate("document.activeElement.dataset.packIndex") is not None
   a.locator('[data-pack-index="0"]').focus();a.keyboard.press('ArrowRight')
   assert a.locator('[data-pack-index="1"]').get_attribute('aria-pressed')=='true'
   assert a.evaluate("document.activeElement.dataset.packIndex")=='1'
   a.keyboard.press('End');assert a.locator('[data-pack-index="23"]').get_attribute('aria-pressed')=='true'
   a.keyboard.press('Home');assert a.locator('[data-pack-index="0"]').get_attribute('aria-pressed')=='true'
   a.keyboard.press('Tab');assert a.evaluate("document.activeElement.textContent")== 'Equip'
  choose(0);assert '+6 Damage' in a.locator('.inv-delta').inner_text()
  a.get_by_role('button',name='Equip',exact=True).click();assert a.evaluate('[p.worn[0],p.pack[0],p.pack.length]')==[[0,2,5,2],[0,1,3,0],24]
  choose(0);gold=a.evaluate('p.gold');a.get_by_role('button',name='Sell · 12',exact=True).click();assert a.evaluate('[p.gold,p.pack.length]')==[gold+12,23]
  i=a.evaluate('p.pack.findIndex(x=>x[1]===3)');choose(i);before=a.evaluate('encode(p)');a.once('dialog',lambda d:d.dismiss());a.get_by_role('button',name=re.compile('^Sell')).click();assert a.evaluate('encode(p)')==before
  i=a.evaluate('p.pack.findIndex(x=>x[1]===5)');choose(i);assert a.get_by_role('button',name='Soulbound',exact=True).is_disabled()
  compact=a.locator('.inv-tabs').is_visible()
  if compact:
   a.locator('[data-inv-tab="equipped"]').click();assert not a.locator('#inv-grid').is_visible() and a.locator('.inv-equipped').is_visible();a.screenshot(path=str(root/f'{name}-equipped.png'))
  gold=a.evaluate('p.gold');a.locator('.inv-slot').nth(1).get_by_role('button',name='Temper · 180 gold',exact=True).click();assert a.evaluate('[p.worn[1],p.gold]')==[[1,3,6,3],gold-180]
  if compact:a.locator('[data-inv-tab="pack"]').click();assert a.locator('#inv-grid').is_visible()
  a.get_by_role('button',name='Lost loot · 1',exact=True).click();a.get_by_role('button',name='Collect',exact=True).first.click();assert a.evaluate('[p.pack.length,p.floorLoot.length]')==[24,0]
  a.get_by_role('button',name=re.compile('^Pack')).first.click();assert a.locator('#inv-grid button').count()==24
  latency=a.evaluate("""()=>{let before=encode(p),times=[];for(let i=0;i<72;i++){let t=performance.now();selectInventory(i%p.pack.length);times.push(performance.now()-t)}times.sort((a,b)=>a-b);return {p95:times[Math.ceil(times.length*.95)-1],unchanged:before===encode(p)}}""")
  assert latency['unchanged'] and latency['p95']<50,latency
  before=a.evaluate('encode(p)');a.reload()
  if page=='knight.html':a.locator('#starting').wait_for(state='hidden',timeout=30000)
  a.evaluate('k=>{start(k);inventory()}',k);assert a.evaluate('encode(p)')==before,'reload altered encoded hero'
  assert a.locator('#inv-grid button').count()==24
  a.locator('#panel').get_by_role('button',name='Hero',exact=True).click();a.get_by_role('button',name='Resume',exact=True).click();assert a.evaluate('live')
  assert not errs,errs
  print('INVENTORY_CASE',name,'24 cells, focus/touch selection, comparison, equip swap, sell, cancel, soulbound, temper, lost loot, exact reload, no horizontal overflow, 44px targets',latency,flush=True)
  a.close()
 b.close()
canvas=Image.new('RGB',(1200,4*360),'#15181d');d=ImageDraw.Draw(canvas)
for i,(name,*_) in enumerate(cases):
 for j,label in enumerate(['before','after']):
  im=Image.open(root/f'{name}-{label}.png').convert('RGB');im.thumbnail((580,335));canvas.paste(im,(j*600+(600-im.width)//2,i*360+22));d.text((j*600+8,i*360+4),name+' '+label,fill='#fff0c8')
out=root/'Ashveil-Inventory-Before-After.jpg';canvas.save(out,quality=78)
data=base64.b64encode(out.read_bytes()).decode()
for i in range(0,len(data),7000):print('INVENTORY_B64:'+data[i:i+7000],flush=True)
