// the whole show as the plain 16:9 file the nightly pipeline expects (same as the Unreal one: no words on it, 24 a second, 1920x1080)
// node build/episode.mjs out.mp4 [from s] [to s] [day folder on the server] [audio file]     server: 8791.  Uses the graphics card for drawing AND for the first encode.
import{createRequire}from'module';import{spawn}from'child_process';import path from'path';const PW=createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const[,,out,a='0',z='0',day='/lab/newsroom-test/full/day/2026-12-22/',audio='']=process.argv,B='http://127.0.0.1:8791',F=24,W=+process.env.W||1920,H=+process.env.H||1080,SS=+process.env.SS||1;
const b=await PW.chromium.launch({args:[...(process.env.BIG?['--force_high_performance_gpu']:[]),'--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--headless=new','--disable-background-timer-throttling','--disable-renderer-backgrounding']}),p=await b.newPage({viewport:{width:600,height:400}});p.on('pageerror',e=>console.log('!!',e.message.slice(0,300)));
await p.goto(B+'/lab/newsroom-test/full/draw.html?blank=1');console.log(await p.evaluate(()=>{const g=document.createElement('canvas').getContext('webgl2');return g.getParameter(g.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL).slice(0,60);}));
const len=await p.evaluate(async([day,W,H,SS])=>{const{drawnPlayer}=await import('./player.js');const v=drawnPlayer(day,{still:1,size:[W*SS,H*SS],who:'alien'});document.body.append(v);v.style.width='480px';v.style.height='270px';window.v=v;return(await v.dayReady).length;},[day,W,H,SS]);
const n0=Math.round(+a*F),n1=Math.min(Math.round(len*F),+z?Math.round(+z*F):1e9),t0=Date.now();
const f=spawn('ffmpeg',['-v','error','-y','-f','h264','-framerate',String(F),'-i','-','-ss',String(n0/F),'-t',String((n1-n0)/F),'-i',audio||B+day+'voices.m4a','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','20','-threads','12','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
let n=0;await p.exposeFunction('put',async s=>{n++;if(!f.stdin.write(Buffer.from(s,'base64')))await new Promise(r=>f.stdin.once('drain',r));});
const r=await p.evaluate(async([n0,n1,F,W,H,SS])=>{
  for(let i=36;i>0;i--)await v.shoot(Math.max(0,(n0-i)/F));      // heads and eyes settle first
  let last=Promise.resolve(),bad=null;const b64=u=>{let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s);};
  const cfg={codec:'avc1.640028',width:W,height:H,bitrate:24e6,framerate:F,hardwareAcceleration:'prefer-hardware',avc:{format:'annexb'},latencyMode:'quality'},ok=await VideoEncoder.isConfigSupported(cfg);if(!ok.supported)return'no encoder';
  const e=new VideoEncoder({output:c=>{const u=new Uint8Array(c.byteLength);c.copyTo(u);const s=b64(u);last=last.then(()=>put(s));},error:x=>bad=x});e.configure(cfg);
  const small=SS===1?null:new OffscreenCanvas(W,H),x=small&&small.getContext('2d',{alpha:false});if(x)x.imageSmoothingQuality='high';const t0=performance.now();let shoot=0;
  for(let i=n0;i<n1;i++){if(bad)throw bad;const t=performance.now(),c=await v.shoot(i/F);let s=c;if(x){x.drawImage(c,0,0,W,H);s=small;}const q=new VideoFrame(s,{timestamp:Math.round((i-n0)*1e6/F),alpha:'discard'});e.encode(q,{keyFrame:(i-n0)%48===0});q.close();shoot+=performance.now()-t;while(e.encodeQueueSize>6)await new Promise(r=>setTimeout(r,1));if(i%240===0)await last;}
  await e.flush();await last;return`${n1-n0} pictures, ${((n1-n0)*1000/(performance.now()-t0)).toFixed(1)} a second, drawing ${(shoot/(n1-n0)).toFixed(1)} ms each`;
},[n0,n1,F,W,H,SS]);
f.stdin.end();await new Promise(r=>f.on('close',r));console.log(path.resolve(out),'|',r,'| sent',n,'| all in',((Date.now()-t0)/1000).toFixed(0),'s');await b.close();
