from friends import *
import statistics,math
def measure(sec=605):
 with runserver() as url,sync_playwright() as p:
  b=p.chromium.launch(channel='chrome',args=['--enable-gpu','--use-angle=d3d11'])
  context=b.new_context(viewport={'width':844,'height':390},device_scale_factor=3,is_mobile=True,has_touch=True)
  a=context.new_page()
  errors=[];fails=[];outside=[]
  a.on('pageerror',lambda e:errors.append(e.message[:125]))
  a.on('requestfailed',lambda r:fails.append(r.url.split('/')[-1][:30]))
  a.on('request',lambda r:outside.append(r.resource_type) if not r.url.startswith(url) and not r.url.startswith('data:') else None)
  a.add_init_script("""window.times=[];let last=performance.now();function monitor(n){window.times.push(Math.round(n-last));last=n;requestAnimationFrame(monitor)}requestAnimationFrame(monitor)""")
  for trial in ['cold','warm']:
   start=time.perf_counter()
   a.goto(url);wait(a,'#menu')
   a.locator('#play').tap();wait(a,'#game')
   print(trial,round(time.perf_counter()-start,3),'seconds to start')
   if trial=='cold':a.goto('about:blank')
  print(a.evaluate("()=>{let g=document.querySelector('canvas').getContext('webgl2');return g.getParameter(g.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)}"))
  a.evaluate("""()=>{window.rounds=0;window.times.length=0;window.pulses=0
  let running=false;
  setInterval(()=>{
    const panel=document.querySelector('#overlay')
    if(!panel.hidden){
      let b=[...panel.querySelectorAll('button')].find(e=>e.textContent==='Play again')
      if(b){window.rounds++;b.click();running=false}
      return
    }
    const k=(code,down)=>document.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code:code,bubbles:true}))
    let t=performance.now()/1000
    k('ArrowLeft',Math.sin(t*2.8)>.42);k('ArrowRight',Math.sin(t*2.8)<-.42)
    if(!running){k('Space',true);running=true}
    else if(!document.querySelector('#fire').classList.contains('off')&&parseFloat(document.querySelector('#fire').style.getPropertyValue('--q'))>55){k('Space',false);running=false;window.pulses++}
  },68)}""")
  began=time.monotonic();start=began;reports=[]
  while time.monotonic()-began<sec:
   a.wait_for_timeout(1000*min(30,max(1,sec-(time.monotonic()-began))))
   now=time.monotonic();d=a.evaluate("()=>[window.times.splice(0),window.rounds,window.pulses,document.querySelector('canvas').width,document.querySelector('canvas').height]")
   frames=d[0];fps=round(len(frames)/(now-start),1)
   record=dict(elapsed=round(now-began),fps=fps,p95=sorted(frames)[int(len(frames)*.95)] if frames else None,worst=max(frames or [0]),rounds=d[1],pulses=d[2],pixels=d[3:])
   print(record,flush=True);reports.append(record)
   if len(reports)==2:shot(a,'long-play')
   start=now
  print('errors, failed, remote',errors[:2],fails[:3],outside[:2])
  with open('qa/endurance-result.json','w') as f:json.dump({'chrome':b.version,'session':reports,'errors':errors[:3],'fails':fails,'outside':outside},f,indent=2)
  b.close()
if __name__=='__main__':measure(int(sys.argv[1]) if len(sys.argv)>1 else 605)
