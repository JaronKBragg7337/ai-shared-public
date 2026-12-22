// how smoothly do moving things move, with a phone's uneven frames?  node smooth.mjs [host]
import {createRequire} from 'module';const rq=createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json');const pw=rq('playwright-core');const H=process.argv[2]||'http://127.0.0.1:8787';
const b=await pw.chromium.launch({headless:true,args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--headless=new']});const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});p.on('pageerror',e=>console.log('PAGE',String(e).slice(0,300)));
await p.addInitScript(()=>{window.NOPERF=1;});await p.goto(H+'/road/harvest/');await p.waitForFunction(()=>document.body.classList.contains('ready'));await p.tap?.('#go').catch(()=>{});await p.click('#go').catch(()=>{});
const SP=[['skidder drag',46],['log truck, woods',112],['log truck, road',122],['wheel loader',130],['forklift to yard',236],['forklift to kiln',312],['flatbed to shop',360],['semi leaves',506],['semi, interstate',526],['semi, city',548],['hand truck, store',608],['pickup leaves',674]];
console.log('shiver = how far the thing you follow twitches on screen from one frame to the next, in phone pixels');
for(const[n,u]of SP){await p.evaluate(u=>{__road.seek(0,u);__road.dt=1/60;__road.step();},u);await p.waitForFunction(()=>__road.settled(),{timeout:15000}).catch(()=>{});
 const r=await p.evaluate(u0=>{const R=__road,cam=R.cam,V=R.rig.t.clone();const run=(sched)=>{R.seek(0,u0);const h0=u0;let t=h0,px=[],py=[],sp=0;R.dt=1/60;for(let i=0;i<150;i++){t+=1/60;R.held=t;R.step();}
   let last=null;for(let i=0;i<150;i++){const dt=sched(i);t+=dt;R.held=t;R.dt=dt;R.step();const f=R.S.focus(0,t);if(last)sp=Math.max(sp,Math.hypot(f.x-last.x,f.y-last.y)/dt);last=f;V.set(f.x,f.z,-f.y).project(cam);px.push((V.x+1)/2*390);py.push((1-V.y)/2*844);}
   // second difference of the on-screen path: 0 for anything that glides
   let s=0,m=0;for(let i=2;i<px.length;i++){const d=Math.hypot(px[i]-2*px[i-1]+px[i-2],py[i]-2*py[i-1]+py[i-2]);s+=d*d;m=Math.max(m,d);}return{rms:Math.sqrt(s/(px.length-2)),max:m,sp};};
  const seq=[1,1,2,1,1,1,3,1,2,1,1,2,1,1,1,1,2,3,1,1];const e=run(()=>1/60),x=run(i=>seq[i%20]/60);return{e,x};},u);
 console.log(n.padEnd(20),(r.x.sp.toFixed(1)+' m/s').padStart(9),' even frames',r.e.rms.toFixed(2).padStart(6),'worst',r.e.max.toFixed(1).padStart(5),' | uneven frames',r.x.rms.toFixed(2).padStart(6),'worst',r.x.max.toFixed(1).padStart(5));}
await b.close();
