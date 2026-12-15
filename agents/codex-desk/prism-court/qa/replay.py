from tour import *
import math
from pathlib import Path
with runserver() as url,sync_playwright() as p:
 b=chrome(p)
 ctx=b.new_context(viewport={'width':1080,'height':500},device_scale_factor=1.4,has_touch=True,is_mobile=True,record_video_dir='qa/cache',record_video_size={'width':1080,'height':500})
 page=ctx.new_page();t0=time.monotonic();page.goto(url);wait(page,'#menu');start=max(.0,time.monotonic()-t0+.05)
 page.wait_for_timeout(1560)
 page.locator('#inspect').tap()
 page.mouse.move(465,240);page.mouse.down()
 for i in range(30):page.mouse.move(465+i*2.3,240-25*math.sin(i*.08));page.wait_for_timeout(24)
 page.mouse.up();page.locator('#ignite').tap();page.wait_for_timeout(880)
 page.locator('#closebench').tap();page.locator('#play').tap();page.wait_for_timeout(470)
 for i in range(13):
  key=['ArrowLeft','ArrowRight','ArrowRight','ArrowLeft'][i%4]
  page.keyboard.down('Space');page.keyboard.down(key);page.wait_for_timeout(280 if i else 395);page.keyboard.up(key)
  page.wait_for_timeout(325)
  try:page.wait_for_function("()=>!document.querySelector('#fire').classList.contains('off') || !document.querySelector('#overlay').hidden",timeout=4500)
  except:pass
  page.wait_for_timeout(138);page.keyboard.up('Space');page.wait_for_timeout(245)
  if not page.locator('#overlay').is_hidden() or time.monotonic()-t0-start>21:break
 page.wait_for_timeout(670)
 v=page.video;ctx.close();path=v.path();b.close()
 print('captured',path.stat().st_size)
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',str(start),'-i',str(path),'-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','veryfast','-movflags','+faststart','Prism-Court.mp4'],check=True)
