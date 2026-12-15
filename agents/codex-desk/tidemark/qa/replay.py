from playwright.sync_api import sync_playwright
from pathlib import Path
from serve import base
import time,subprocess
with sync_playwright() as w:
 b=w.chromium.launch(channel='chrome',args=['--enable-gpu','--use-angle=d3d11'])
 c=b.new_context(viewport=dict(width=1080,height=500),device_scale_factor=1.38,is_mobile=True,has_touch=True,record_video_dir='qa/capture',record_video_size={'width':1080,'height':500})
 p=c.new_page()
 p.set_default_timeout(15000)
 t=time.monotonic()
 p.goto(base);p.wait_for_selector('#lobby:visible');start=time.monotonic()-t+.11
 pause=p.wait_for_timeout
 pause(1510)
 p.locator('#selectMode').tap()
 pause(1130)
 p.locator('[data-do="close"]').tap()
 def go(i):
  p.locator('#play').tap();pause(530)
  p.locator('[data-nav="solo-%s"]'%i).tap()
  if i==2:pause(420);p.locator('[data-nav="base-2"]').tap()
  if i==3:pause(390);p.locator('[data-nav="stop-1"]').tap()
  p.wait_for_selector('#hud:visible')
  pause(151)
 def leave():
  if p.locator('#pause').is_visible():p.locator('#pause').tap()
  p.locator('[data-do="home"]').tap()
  pause(216)
 def down(k):p.keyboard.down(k)
 def up(k):p.keyboard.up(k)
 go(0);down('w');down('d');pause(929);up('d')
 p.keyboard.press('q');pause(362)
 p.keyboard.press('ShiftLeft');pause(750);up('w')
 down('Space');pause(1203)
 down('w');pause(543);up('w');pause(1042);up('Space')
 leave()
 go(1)
 down('w');pause(1600);p.keyboard.press('q')
 pause(1726);up('w');leave()
 go(2)
 down('w');pause(1910);down('Space');pause(1906);up('Space');up('w');leave()
 go(3)
 down('w');pause(872);up('w');pause(1350);down('w');pause(2382);up('w')
 pause(340)
 vid=p.video;c.close();path=vid.path();b.close()
 print('Captured',path.stat().st_size)
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',str(start),'-i',str(path),'-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','veryfast','-movflags','+faststart','Tidemark-72.mp4'],check=True)
