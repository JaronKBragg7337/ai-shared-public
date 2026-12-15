from tour import *
from pathlib import Path
with sync_playwright() as p:
 for engine in ['chrome','webkit']:
  b=chrome(p) if engine=='chrome' else p.webkit.launch()
  ctx=b.new_context(has_touch=True,is_mobile=True,device_scale_factor=2,viewport={'width':844,'height':390},offline=True)
  a=ctx.new_page()
  net=[];fail=[]
  a.on('request',lambda r:net.append(r.resource_type) if r.url.startswith('http') else None)
  a.on('pageerror',lambda e:fail.append(e.message[:120]))
  a.on('console',lambda e:print(e.type,e.text[:100]) if e.type=='error' else None)
  start=time.perf_counter()
  a.goto(Path('Prism-Court.html').resolve().as_uri())
  wait(a,'#menu')
  assert a.locator('#pvp').is_hidden()
  print(engine,round(time.perf_counter()-start,2),'offline load',net,fail)
  a.locator('#inspect').tap();a.locator('#ignite').tap();shot(a,engine+'-offline')
  a.locator('#closebench').tap();a.locator('#play').tap();wait(a,'#game')
  a.keyboard.down('Space');a.wait_for_timeout(1020)
  assert a.locator('#fire').evaluate("(e)=>parseFloat(e.style.getPropertyValue('--q'))")>20
  a.keyboard.up('Space');a.locator('#stop').tap();button(a,'Restart');wait(a,'#game')
  a.locator('#sound').tap();assert a.locator('#sound').get_attribute('aria-label')=='Unmute'
  a.locator('#sound').tap()
  assert net==[] and fail==[]
  print(engine,'charge, restart, mute passed with network disabled')
  b.close()
