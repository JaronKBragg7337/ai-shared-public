from serve import base
from playwright.sync_api import sync_playwright
import os,sys,time,json,math
with sync_playwright() as w:
 b=w.chromium.launch(channel='chrome',args=['--enable-gpu','--use-angle=d3d11'])
 pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=3,is_mobile=True,has_touch=True)
 pg.set_default_timeout(20000)
 errors=[];fails=[];others=[];results=[]
 pg.on('pageerror',lambda e: errors.append(str(e)[:120]))
 pg.on('requestfailed',lambda r:fails.append(r.url.split('/')[-1][:40]))
 pg.on('request',lambda r:others.append(r.resource_type) if not r.url.startswith(base) and not r.url.startswith('data:') else None)
 pg.add_init_script("""window.framesCollected=[];let last=performance.now()
 function frame(t){framesCollected.push(t-last);last=t;requestAnimationFrame(frame)}
 requestAnimationFrame(frame)""")
 for trial in ['cold','warm']:
  start=time.perf_counter()
  pg.goto(base);pg.locator('#play').tap()
  pg.locator('[data-nav="solo-0"]').tap()
  pg.wait_for_selector('#hud:visible')
  print(trial,round(time.perf_counter()-start,3),'to game')
  if trial=='cold':pg.goto('about:blank')
 print(pg.evaluate("()=>{let gl=document.querySelector('canvas').getContext('webgl2');return gl.getParameter(gl.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)}"))
 pg.evaluate("""()=>{window.plays=1;window.edges=0;window.fires=0;window.framesCollected.length=0
 const press=(code,flag)=>window.dispatchEvent(new KeyboardEvent(flag?'keydown':'keyup',{code,bubbles:true}))
 const trigger=code=>{press(code,true);press(code,false)}
 window.motor=setInterval(()=>{
 let b=document.querySelector("#panel [data-do='again']")
 if(!document.querySelector('#overlay').hidden&&b){b.click();plays++;return}
 if(document.querySelector('#hud').hidden)return
 const t=performance.now()/1000,clock=parseInt(document.querySelector('#clock').textContent.split(':')[1]||0)
 press('KeyW',Math.cos(t*.28)>-.5)
 press('KeyA',Math.sin(t*.65)>.54);press('KeyD',Math.sin(t*.65)<-.56)
 press('ArrowRight',Math.cos(t*.77)>.85);press('ArrowLeft',Math.cos(t*.77)<-.84)
 press('Space',Math.sin(t*1.51)>-.55)
 if(clock%9===0)trigger('ShiftLeft')
 if(clock%11===0)trigger('KeyQ')
 if(clock%7===0)trigger('KeyE')
 if(clock%5===0)fires++
 },110)}""")
 began=t0=time.monotonic()
 length=float(sys.argv[1]) if len(sys.argv)>1 else 606
 while time.monotonic()-began<length:
  pg.wait_for_timeout(min(30000,max(1000,(length-(time.monotonic()-began))*1000)))
  t=time.monotonic()
  frames,plays,score,dim=pg.evaluate("()=>[framesCollected.splice(0),plays,document.querySelector('#scoreline').textContent,[document.querySelector('canvas').width,document.querySelector('canvas').height]]")
  frames.sort()
  row=[round(t-began),round(len(frames)/(t-t0),1),round(frames[int(.95*len(frames))],1) if frames else 0,round(max(frames or [0]),1),plays,score.strip(),dim]
  print(row,flush=True);results.append(row)
  if len(results)==4:pg.screenshot(path='shots/endurance.png')
  t0=t
 print('errors/failed/remote',errors[:3],fails[:3],others[:3])
 with open('qa/endurance.json','w') as f:json.dump(dict(version=b.version,windows=results,errors=errors[:5],failed=fails[:5],remote=others[:5]),f,indent=2)
 b.close()
