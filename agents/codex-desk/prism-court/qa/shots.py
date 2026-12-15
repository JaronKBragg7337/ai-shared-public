from playwright.sync_api import sync_playwright
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import sys, time,os
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):
  super().__init__(*a,directory="public",**kw)
 def log_message(self,*args):pass
def serve():
 server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
 Thread(target=server.serve_forever,daemon=True).start()
 return server,'http://127.0.0.1:'+str(server.server_port)+'/'
def launch(p,engine):
 return getattr(p,engine).launch()
def pagefor(b,url,w=844,h=390,d=2):
 page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=True,is_mobile=True)
 page.on('pageerror',lambda e:print("error",e.message[:260]))
 page.on('console',lambda e:print(e.type,e.text[:300]) if e.type in ['warning','error'] else None)
 page.on('requestfailed',lambda r:print('failed',r.url.split('/')[-1][:40]))
 t=time.perf_counter()
 page.goto(url)
 try:page.wait_for_selector('#load',state='hidden',timeout=18000)
 except: print(page.locator('#progress').inner_text());raise
 print('opened in',round(time.perf_counter()-t,2),flush=True)
 return page
def shot(page,name):
 page.screenshot(path='shots/'+name+'.png',timeout=20000)
 print('shot',name,flush=True)
if __name__=='__main__':
 prefix=sys.argv[1]
 server,url=serve()
 with sync_playwright() as p:
  b=launch(p,sys.argv[2] if len(sys.argv)>2 else 'chromium')
  page=pagefor(b,url,d=int(sys.argv[3]) if len(sys.argv)>3 else 2)
  shot(page,prefix+'-menu')
  page.locator('#play').tap()
  page.wait_for_timeout(500)
  shot(page,prefix+'-opening')
  page.mouse.move(646,273)
  page.mouse.down()
  page.wait_for_timeout(1000)
  shot(page,prefix+'-charge')
  page.mouse.up()
  page.set_viewport_size({'width':390,'height':844})
  page.wait_for_timeout(1600)
  shot(page,prefix+'-portrait')
  b.close()
 server.shutdown()
