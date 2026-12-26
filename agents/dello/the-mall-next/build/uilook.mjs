// the new cards and lists on a phone: node uilook.mjs [webkit|chromium] [address]
import {createRequire} from 'module';const PW=createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');const[E='webkit',H='http://127.0.0.1:8789']=process.argv.slice(2);
const b=await PW[E].launch(E==='chromium'?{args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--headless=new']}:{});const p=await(await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true})).newPage();p.on('pageerror',e=>console.log('PAGE',String(e).slice(0,200)));
const shot=async n=>{await p.waitForTimeout(700);await p.screenshot({path:`build/shots_tmp/ui_${n}.png`});};
await p.goto(H+'/mall/',{waitUntil:'commit'});await p.waitForFunction(()=>window.__mall?.all&&document.body.classList.contains('ready'),null,{timeout:60000});await p.evaluate(()=>{document.querySelector('[data-door]').click();__mall.spawn('cinema');});await p.waitForTimeout(1500);
await p.locator('#act button',{hasText:'What’s showing'}).click();await shot('films');await p.evaluate(()=>__mall.close());
await p.evaluate(()=>__mall.spawn('defender'));await p.waitForTimeout(2500);await shot('court');console.log('buttons in the courtroom',await p.evaluate(()=>[...document.querySelectorAll('#act button')].map(b=>b.textContent)));
await p.locator('button',{hasText:'Map'}).first().click();await shot('map');console.log('wide',await p.evaluate(()=>document.documentElement.scrollWidth));
await p.evaluate(()=>{__mall.close();__mall.spawn('next');});await p.waitForTimeout(2500);await shot('next');await b.close();console.log('done');
