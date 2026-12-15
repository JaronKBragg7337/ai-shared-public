from playwright.sync_api import sync_playwright
import sys
from pathlib import Path
with sync_playwright() as p:
 b=p.webkit.launch()
 page=b.new_page(viewport={'width':844,'height':390},device_scale_factor=1.7,is_mobile=True)
 page.on('pageerror',lambda e:print(str(e)[:400]))
 page.on('console',lambda e:print(e.text[:350]) if e.type in ['error','warning'] else None)
 from serve import base
 page.goto(base+'preview.html')
 page.wait_for_function('!!window.draw',timeout=18000)
 print(page.evaluate('stats()'))
 for name,yaw,ran in [('open',0,0),('reverse',1,0),('face',2,0),('approach',0,29),('busy',0,93)]:
  page.evaluate('([a,b,c])=>{draw(a,b,c)}',[yaw,ran,name=='face'])
  page.wait_for_timeout(70);page.screenshot(path='shots/'+sys.argv[1]+name+'.png')
 b.close()
