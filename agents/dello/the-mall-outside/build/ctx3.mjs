import {createRequire} from 'module';const require=createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json');const{webkit}=require('playwright-core');
const A='http://127.0.0.1:8788';const b=await webkit.launch(),c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}),p=await c.newPage();
await p.goto(A+'/mall/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.body.classList.contains('ready')&&window.__mall.all,{timeout:60000});await p.evaluate(()=>{__mall.NOPERF=true;document.querySelector('[data-door]').click();const s=document.createElement('style');s.textContent='#gl{background:none!important}';document.head.append(s);window.__bg=[...document.querySelectorAll('body *')].filter(e=>/url/.test(getComputedStyle(e).backgroundImage)||e.tagName==='IMG').map(e=>e.tagName+'#'+e.id+'.'+e.className);});
console.log(await p.evaluate(()=>[document.getElementById('gl').outerHTML,JSON.stringify(__bg),getComputedStyle(document.getElementById('gl')).cssText.slice(0,0)]));
const shot=async n=>{await p.waitForTimeout(1800);await p.screenshot({path:'build/shots_tmp/cy_'+n+'.png'});};
// put something odd on screen so a live picture is easy to tell from the photo
await p.evaluate(()=>{__mall.me.h+=.6;});await shot('0live');
const R=r=>p.evaluate(r=>{const M=__mall;M.st.r.setPixelRatio(r);M.st.r.setSize(innerWidth,innerHeight,false);},r);
await R(1.4);await shot('1resized');
await p.evaluate(()=>{const c=__mall.st.r.domElement;c.style.display='none';void c.offsetHeight;c.style.display='';});await shot('2display');
await R(1.2);await p.evaluate(()=>{const c=__mall.st.r.domElement,q=c.parentNode,n=c.nextSibling;c.remove();q.insertBefore(c,n);});await shot('3reinsert');
await R(1.5);await p.evaluate(()=>{const c=__mall.st.r.domElement;c.style.transform=c.style.transform?'':'translateZ(0)';});await shot('4transform');
await R(1.8);await shot('5backtofull');
await b.close();
