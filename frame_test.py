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
    b.close()
