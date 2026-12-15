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
 for name,yaw,ran in [('front',3.142,0),('back',0,0),('sprint',.72,6),('face',0,0)]:
  page.evaluate('([a,b,c])=>{for(let i=0;i<(b?6:1);i++)draw(a,b,c)}',[yaw,ran,name=='face'])
  page.wait_for_timeout(70);page.screenshot(path='shots/'+sys.argv[1]+name+'.png')
 b.close()
