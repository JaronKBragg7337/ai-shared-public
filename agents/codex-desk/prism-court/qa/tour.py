from friends import *
def chrome(p):return p.chromium.launch(channel="chrome",args=['--enable-gpu','--use-angle=d3d11'])
def audit(a):
 return a.evaluate("""()=>Array.from(document.querySelectorAll('button:not(.tag)')).filter(x=>x.offsetHeight>0).map(x=>{let r=x.getBoundingClientRect();return [x.id||x.textContent.slice(0,12),Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height),x.closest('#panel')!=null]}).filter(v=>v[3]<44||v[4]<44||v[1]<0||v[1]+v[3]>innerWidth||(!v[5]&&(v[2]<-1||v[2]+v[4]>innerHeight+1)))""")
if __name__=='__main__':
 with runserver() as url,sync_playwright() as p:
  engine=sys.argv[1] if len(sys.argv)>1 else 'chrome'
  prefix=sys.argv[2] if len(sys.argv)>2 else 'art'
  b=chrome(p) if engine=='chrome' else p.webkit.launch()
  a=pagefor(b,url,844,390,3)
  def snap(name):
   a.wait_for_timeout(240)
   result=audit(a)
   if result:print('CHECK',name,result)
   shot(a,prefix+'-'+name)
  snap('menu')
  a.locator('#inspect').tap();snap('prism')
  a.locator('#ignite').tap()
  a.mouse.move(460,180);a.mouse.down();a.mouse.move(531,162,steps=6);a.mouse.up()
  snap('lit')
  a.locator('#closebench').tap();a.locator('#learn').tap();snap('how');button(a,'Got it')
  a.locator('#settings').tap();snap('settings')
  button(a,'Inspect  ·  Off');button(a,'Done');snap('grid')
  a.locator('#settings').tap();button(a,'Inspect  ·  Grid & IDs');button(a,'Done');snap('clay')
  a.locator('#settings').tap();button(a,'Inspect  ·  Clay');button(a,'Done');snap('flat')
  a.locator('#settings').tap();button(a,'Inspect  ·  Flat light');button(a,'Detail  ·  auto');button(a,'Done')
  a.locator('#play').tap();a.keyboard.down('Space')
  a.wait_for_function("()=>document.querySelector('#notice').textContent===''",timeout=16000)
  snap('lowest')
  a.keyboard.up('Space')
  a.locator('#stop').tap();snap('pause');button(a,'Resume')
  a.locator('#settings').tap();button(a,'Detail  ·  low');button(a,'Done')
  a.locator('#stop').tap();button(a,'Restart')
  a.keyboard.down('ArrowLeft');a.keyboard.down('Space');a.wait_for_timeout(470);a.keyboard.up('ArrowLeft')
  a.wait_for_function("()=>document.querySelector('#notice').textContent===''",timeout=15000)
  snap('bank');a.keyboard.up('Space');snap('busy')
  a.locator('#stop').tap();button(a,'Main menu')
  for w,h in [(390,844),(320,568),(667,375),(568,320),(1280,720)]:
   a.set_viewport_size({'width':w,'height':h});a.wait_for_timeout(490)
   print('size check',w,h,audit(a))
   if w in (390,568,1280):snap(str(w))
   if w==390:
    a.locator('#inspect').tap();snap('tallprism');a.locator('#closebench').tap()
  b.close()
