"""Test actual entry point under synthetic RAF timestamps, not real-device timing."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"), args=["--enable-unsafe-swiftshader"])
    page = b.new_page(viewport={"width":844,"height":390})
    page.add_init_script("window.requestAnimationFrame=()=>{}")
    page.goto(Path("index.html").resolve().as_uri())
    data=page.evaluate("""()=>{
      start(0);low=true;sound=false;save=()=>true
      const out=[]
      for(const hz of [30,60,90,120,144]){
        time=0;last=0;frameDropped=0;stutter=0
        for(let i=1;i<=hz;i++)frame(i*1000/hz)
        out.push([hz,time,frameDropped])
      }
      time=0;last=0;frameDropped=0;stutter=0
      frame(384.4);frame(768.8);frame(1000)
      out.push(['slow',time,frameDropped])
      time=0;last=0;frameDropped=0;stutter=0
      frame(1000);out.push(['stall',time,frameDropped])
      show('Paused');resume();stutter=0;time=0;frame(60000)
      out.push(['resume',time,frameDropped])
      return out
    }""")
    for label,elapsed,dropped in data[:6]:
        assert abs(elapsed-1)<1e-6, (label,elapsed,dropped)
        assert abs(dropped)<1e-6
    assert abs(data[6][1]-.5)<1e-6 and abs(data[6][2]-.5)<1e-6,data
    assert data[7][1]==0,data
    print("PASS actual game loop timing in Classic mode:",data)
    effects=page.evaluate("""()=>{
      start(0);low=true;sound=false;world=()=>{};mobs=[];reset()
      p.x=p.y=cx=cy=0;time=0;last=0;frameDropped=0;stutter=0;cd=[0,0,1,0]
      keys.d=1;frame(384.4)
      const moved={x:p.x,time,cd:cd[2]}
      reset();vx=vy=0;speed=0;face=0;last=0;time=0;cd=[0,0,0,0];stutter=0
      const origin=p.x;act(1);frame(384.4)
      const dodged={distance:p.x-origin,cd:cd[1],dash}
      time=0;last=0;stutter=.034;frame(384.4)
      const hitstop={time,stutter,dropped:frameDropped}
      return {moved,dodged,hitstop}
    }""")
    assert effects['moved']['x']>40 and abs(effects['moved']['time']-.3844)<1e-6,effects
    assert abs(effects['moved']['cd']-.6156)<1e-6,effects
    assert effects['dodged']['distance']>100 and effects['dodged']['dash']<=0,effects
    assert abs(effects['dodged']['cd']-(1.65-.3844))<1e-6,effects
    assert abs(effects['hitstop']['time']-.3504)<1e-6 and effects['hitstop']['stutter']==0,effects
    assert effects['hitstop']['dropped']==0,effects
    print("PASS held input, cooldown, evade and intentional hit-stop under 384.4 ms frame:",effects)
    b.close()
