import {createRequire} from 'module';const PW=createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');const H='https://www.heartbeatobservatory.com';const b=await PW.webkit.launch();const go=async(i,u,f)=>{const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));await p.goto(H+u,{waitUntil:'load'});await f(p);await p.screenshot({path:'shots_tmp/L'+i+'.png'});console.log(u,er.length?er:'no errors');await c.close();};
const rd=p=>p.waitForFunction(()=>document.body&&/ready/.test(document.body.className),{timeout:40000});
await go(0,'/mall/',async p=>{await rd(p);await p.waitForTimeout(1500);});
await go(1,'/mall/',async p=>{await rd(p);await p.locator('[data-door]').first().tap();await p.waitForFunction(()=>__mall.all);await p.waitForTimeout(1200);await p.evaluate(()=>__mall.put(-4,-14,0,2.0));await p.waitForTimeout(2500);});
await go(2,'/mall/skate/',async p=>{await rd(p);await p.waitForTimeout(1200);const d=p.locator('[data-door]').first();if(await d.isVisible().catch(()=>0))await d.tap();await p.waitForTimeout(3000);});
await go(3,'/mall/look/white-oak-chair/',async p=>{await rd(p);await p.waitForTimeout(1500);});
await go(4,'/artifacts/',async p=>{await p.waitForTimeout(2500);const t=p.getByText('The Mall: every shop').first();console.log('artifacts entry seen:',await t.count());await t.scrollIntoViewIfNeeded().catch(()=>{});await p.waitForTimeout(800);});
await b.close();
