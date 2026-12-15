from shots import *
server,url=serve()
with sync_playwright() as p:
 b=p.webkit.launch()
 a=pagefor(b,url,390,844,3)
 def sample(tag):
  a.wait_for_timeout(810)
  print(a.evaluate("""()=>{const el=document.querySelector('canvas'),g=el.getContext('webgl2');return [el.width,el.height,innerWidth,innerHeight,g.isContextLost(),g.drawingBufferWidth,g.drawingBufferHeight,document.hidden]}"""))
  shot(a,tag)
 sample("rot-a")
 a.locator('#play').tap()
 for i,pair in enumerate([(844,390),(390,844),(800,372),(375,812)]):
  a.set_viewport_size(dict(zip(['width','height'],pair)));sample("rot-"+str(i))
 b.close()
server.shutdown()
