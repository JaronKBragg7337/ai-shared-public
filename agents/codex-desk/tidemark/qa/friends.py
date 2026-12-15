import subprocess,time,sys
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['node','qa/run-host.mjs'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def cmd(s):
 srv.stdin.write(s+'\n');srv.stdin.flush()
tag=sys.argv[1]
slug=sys.argv[2] if len(sys.argv)>2 else 'close-quarters'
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
  a=new();a.goto(root);a.locator('#rooms').tap()
  snap(a,'modes')
  a.locator('[data-go="play/'+slug+'/"]').tap()
  a.locator('#servers a').first.wait_for()
  snap(a,'rooms')
  a.locator('#servers a').first.tap();a.locator('a.west').first.wait_for()
  snap(a,'sides')
  a.go_back();a.locator('#servers a').first.wait_for()
  a.go_forward();a.locator('a.east').first.wait_for()
  east=a.locator('a.east').first.get_attribute('href')+('dish/' if slug=='conquest' else '')
  a.locator('a.west').nth(1 if slug=='conquest' else 0).tap();a.wait_for_selector('#hud:visible')
  c=new();c.goto(root.split('/games/')[0]+east);c.wait_for_selector('#hud:visible')
  a.wait_for_function("!testing.match().players[1].bot")
  print('joined',info(a),info(c),flush=True)
  assert info(a)[2]==0 and info(c)[2]==1
  snap(a,'west');snap(c,'east')
  if slug=='conquest':assert a.evaluate('testing.match().players[0].x < -70') and c.evaluate('testing.match().players[1].x>70')
  cmd('cross')
  a.wait_for_url('**/east/')
  c.wait_for_function('testing.match().players[0].z<0')
  print('seam',info(a),flush=True)
  a.reload();a.wait_for_selector('#hud:visible')
  assert info(a)[2]==0
  cmd('turn')
  for pg in [a,c]:pg.wait_for_function('testing.match().cycle===1')
  print('swap',info(a),info(c),flush=True)
  snap(a,'swap')
  cmd('bank')
  for pg in [a,c]:pg.wait_for_selector('[data-do="again"]')
  assert info(a)[4]==info(c)[4] and info(a)[4][0]>=goal and info(a)[4][1]<goal
  snap(a,'won');snap(c,'lost')
  for pg in [a,c]:pg.locator('[data-do="again"]').tap()
  for pg in [a,c]:pg.wait_for_selector('#hud:visible')
  assert info(a)[4]==info(c)[4]==[0,0]
  c.close()
  a.wait_for_function("testing.match().players[1].bot")
  a.go_back()
  a.locator('a.west').first.wait_for()
  print('rematch, disconnect takeover, back all passed',flush=True)
  assert errors==[],errors
  b.close()
finally:
 cmd('stop');srv.stdin.close();srv.wait(timeout=8)
