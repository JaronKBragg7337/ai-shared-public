import subprocess,time,sys
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['node','qa/run-host.mjs'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def cmd(s):
 srv.stdin.write(s+'\n');srv.stdin.flush()
tag=sys.argv[1]
slug='close-quarters'
goal={'close-quarters':3,'deathmatch':35,'conquest':180}[slug]
try:
 root='http://127.0.0.1:'+srv.stdout.readline().strip()+'/games/tidemark-72/'
 with sync_playwright() as w:
  b=w.webkit.launch()
  errors=[]
  def new():
   pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=1,is_mobile=True,has_touch=True)
   pg.on('pageerror',lambda e:errors.append(str(e)[:130]))
   pg.set_default_timeout(9000)
   return pg
  def snap(pg,n):pg.screenshot(path='shots/'+tag+'-'+n+'.png')
  def info(pg):
   return pg.evaluate("()=>{let [s,d,n]=testing.state(),g=testing.match();return [s,d,n,g.time,g.score,g.players.slice(0,2).map(p=>[p.id,p.bot,p.hp,p.z]) ]}")
  a=new();a.goto(root+'play/royale/TIDE/')
  a.locator('a.pick').first.wait_for()
  snap(a,'boarding')
  a.locator('a.pick').first.tap();a.wait_for_selector('#hud:visible')
  c=new();c.goto(root+'play/royale/TIDE/harbour/')
  c.wait_for_selector('#hud:visible')
  a.wait_for_function('!testing.match().players[1].bot')
  print('Ferries',info(a),info(c))
  assert a.evaluate('testing.match().players[0].x<-180 && testing.match().players[1].x>160 && testing.match().boarding>0')
  snap(c,'harbour')
  cmd('sail')
  c.wait_for_function('testing.match().k>2')
  c.reload();c.wait_for_selector('#hud:visible')
  assert info(c)[2]==1
  late=new();late.goto(root+'play/royale/TIDE/basin/')
  late.locator('#roomError').wait_for()
  assert 'left' in late.locator('#roomError').text_content()
  snap(late,'late');late.close()
  print('same seat, new entry refused')
  cmd('turn')
  a.wait_for_function('testing.match().cycle===1')
  snap(a,'coast')
  cmd('finish')
  for pg in [a,c]:pg.wait_for_selector('[data-do="again"]')
  assert a.evaluate('testing.match().end.team===0') and c.evaluate('testing.match().end.team===0')
  snap(a,'last')
  for pg in [a,c]:pg.locator('[data-do="again"]').tap()
  for pg in [a,c]:pg.wait_for_selector('#hud:visible')
  assert a.evaluate('testing.match().boarding>0 && testing.match().players.every(p=>p.hp===100)')
  print('fresh room, no errors',errors);assert not errors
  b.close()
finally:
 cmd('stop');srv.stdin.close();srv.wait(timeout=8)
