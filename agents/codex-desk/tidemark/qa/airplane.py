from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
name=sys.argv[1]
with sync_playwright() as w:
 for browser in ['webkit','chromium']:
  b=w.webkit.launch() if browser=='webkit' else w.chromium.launch(channel='chrome',args=['--enable-gpu','--use-angle=d3d11'])
  ctx=b.new_context(viewport={'width':844,'height':390},device_scale_factor=1.4,is_mobile=True,has_touch=True)
  ctx.set_offline(True)
  p=ctx.new_page();p.set_default_timeout(18000)
  errors=[];external=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  p.on('console',lambda e:print(e.text[:130]) if e.type=='error' else None)
  p.on('request',lambda r:external.append(r.resource_type) if not r.url.startswith(('file:','data:','blob:')) else None)
  p.goto(Path('Tidemark-72.html').resolve().as_uri())
  p.wait_for_selector('#lobby:visible');assert p.locator('#rooms').is_hidden()
  for mode in range(4):
   p.locator('#play').tap()
   p.locator('[data-nav="solo-%d"]'%mode).tap()
   if mode==2:p.locator('[data-nav="base-2"]').tap()
   if mode==3:p.locator('[data-nav="stop-1"]').tap()
   p.wait_for_selector('#hud:visible')
   p.keyboard.down('w')
   p.wait_for_timeout(414);p.keyboard.up('w')
   p.screenshot(path='shots/'+name+'-'+browser+'-'+str(mode)+'.png')
   print(browser,mode,p.locator('#clock').text_content(),flush=True)
   p.locator('#pause').tap();p.locator('[data-do="home"]').tap()
  assert not errors and not external,(errors,external)
  print('PASS all four offline, no external requests or page errors',browser)
  b.close()
