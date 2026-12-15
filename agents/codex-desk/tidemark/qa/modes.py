import sys,time
from serve import base
from playwright.sync_api import sync_playwright
tag=sys.argv[1]
with sync_playwright() as w:
 b=w.webkit.launch()
 pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=1.45,is_mobile=True,has_touch=True)
 errors=[]
 pg.on('pageerror',lambda e:errors.append(str(e)[:230]))
 pg.on('console',lambda e:print(e.text[:200]) if e.type=='error' else None)
 pg.set_default_timeout(14000);pg.goto(base);pg.wait_for_selector('#lobby:visible')
 def snap(label):
  pg.wait_for_timeout(150);pg.screenshot(path='shots/'+tag+'-'+str(m)+'-'+label+'.png')
 for arg in sys.argv[2:]:
  m=int(arg)
  pg.locator('#play').tap();pg.locator('[data-nav="solo-'+arg+'"]').tap()
  if m==2:pg.locator('[data-nav="base-0"]').tap()
  if m==3 and pg.locator('[data-stop]').count():pg.locator('[data-stop]').first.tap()
  pg.wait_for_selector('#hud:visible');snap('spawn')
  pg.keyboard.down('w')
  pg.wait_for_timeout(1150);snap('run')
  pg.keyboard.up('w')
  pg.keyboard.press('q')
  pg.wait_for_timeout(630)
  snap('drone')
  print(m,pg.evaluate('''()=>{let g=testing.match(),p=g.players[0],v=testing.view();return [g.mode,g.time,p.x,p.z,p.hp,p.shots,v.gl.info.render.calls,v.gl.info.render.triangles,v.gl.info.memory.geometries]}'''))
  pg.evaluate('testing.step(700)');snap('live')
  pg.locator('#pause').tap();pg.locator('[data-do="home"]').tap()
  pg.wait_for_selector('#lobby:visible')
 assert not errors,errors
 b.close()
