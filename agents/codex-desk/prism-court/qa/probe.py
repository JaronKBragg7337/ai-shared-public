from friends import *
with runserver() as url,sync_playwright() as p:
 for t in ['webkit','chrome']:
  b=launch(p,t) if t=='webkit' else p.chromium.launch(channel='chrome',args=['--enable-gpu','--use-angle=d3d11'])
  a=pagefor(b,url,844,390,1)
  def report(w):
   print("ws",w.url.split('/')[-1])
   w.on('socketerror',lambda e:print(str(e)[:120]))
   w.on('framereceived',lambda payload:print('rx',json.loads(payload).get('kind')))
   w.on('framesent',lambda payload:print('tx',json.loads(payload).get('kind')))
   w.on('close',lambda *_:print('closed'))
  a.on("websocket",report)
  a.locator('#pvp').click();button(a,'Create court');a.wait_for_timeout(2000)
  print(t,a.locator('#panel .overline').text_content(),a.locator('#panel p').text_content())
  b.close()
