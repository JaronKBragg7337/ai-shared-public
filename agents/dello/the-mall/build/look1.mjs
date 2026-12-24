// Pictures of the fixes, at iPhone size. node look1.mjs [webkit|chromium]
import {createRequire} from 'module';const require=createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json');const pw=require('playwright-core');const E=process.argv[2]||'chromium',A=process.argv[3]||'http://127.0.0.1:8788';
const b=await pw[E].launch(E==='chromium'?{args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist']}:{}),c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}),p=await c.newPage();p.on('pageerror',e=>console.log('PAGE',e.message));p.on('console',m=>{if(/error|warning/.test(m.type()))console.log('SAYS',m.text().slice(0,400));});
await p.goto(A+'/mall/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.body.classList.contains('ready')&&window.__mall.all_,{timeout:90000});await p.click('[data-door]');await p.waitForTimeout(3500);
const snap=n=>p.screenshot({path:'build/shots_tmp/l1_'+n+'.png'}),ev=(f,a)=>p.evaluate(f,a);
await snap('enter');await ev(()=>__mall.put(0,19.5,0,-Math.PI/2));await p.waitForTimeout(1500);await snap('hall');
await ev(()=>{__mall.put(8,17,5.5,-2.2);});await p.waitForTimeout(1500);await snap('up');
await ev(()=>{__mall.put(0,24,0,-Math.PI/2);__mall.guide('cars');});await p.waitForTimeout(2200);await snap('line');console.log(await ev(()=>JSON.stringify({len:__mall.st.info&&1})));
await p.click('#mapbtn');await p.waitForTimeout(700);await snap('map');await p.click('#map .x');
const thru=await ev(()=>{const M=__mall,r=[];for(const e of M.all_){if(e.mine||e.s.on!=='floor')continue;const z=e.it.size,k=e.k||1;if(Math.max(z[0],z[1])*k<.7||z[2]*k<.45||e.it.kind==='ride'||e.it.kind==='person')continue;const[x,y]=M.place.free(e.x+.05,e.y,e.z);if(Math.hypot(x-e.x,y-e.y)<.3)r.push(e.id);}return r;});console.log('still walk through:',thru.join(' ')||'nothing');
await ev(()=>{const M=__mall;M.spawn('cars');});await p.waitForTimeout(3000);await snap('cars');await ev(()=>{const M=__mall;M.spawn('food');});await p.waitForTimeout(3000);await snap('food');await ev(()=>{const M=__mall;M.me.h+=Math.PI;});await p.waitForTimeout(1500);await snap('foodback');await ev(()=>{const M=__mall;M.spawn('triangle');});await p.waitForTimeout(3000);await snap('tri');
console.log('draws',await ev(()=>__mall.st.r.info.render.calls));await b.close();
