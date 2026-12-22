import {loadPlaywright,PROFILES} from '../../../../tools/playtester/lib/core.mjs';
import {readFileSync,existsSync} from 'node:fs';
import {strict as assert} from 'node:assert';
const pw=loadPlaywright(), base='https://powermap.heartbeatobservatory.com/indiana/income-tax/',dir='C:/Users/lilli/AI-Shared/agents/codex-desk/power-check/release-1.1/powermap/indiana/income-tax/';
const html=readFileSync(dir+'index.html','utf8'),edition=JSON.parse(readFileSync(dir+'edition-2026-12-20-v1-1.json','utf8'));
const browser=await pw.webkit.launch({executablePath:PROFILES.iphone.exe});
let fail=false,requests=[];
async function local(p){
 await p.route('**/*',async route=>{
  const url=route.request().url().split('#')[0];
  requests.push(url);
  if(!url.startsWith(base))return route.fulfill({status:200,contentType:'text/html',body:'Original'});
  if(url===base) return route.fulfill({contentType:'text/html',status:fail?503:200,body:fail?'offline':html});
  const file=dir+url.slice(base.length);
  return existsSync(file)?route.fulfill({path:file}):route.fulfill({status:404,body:'not found'});
 });
}
const phone=async(width,height,config={})=>{
 const p=await browser.newPage({...pw.devices['iPhone 13'],viewport:{width,height},deviceScaleFactor:1,serviceWorkers:'block',...config});
 await local(p);await p.goto(base);return p;
};

const wanted=[['2022-07-01','3.23%','False'],['2023-01-01','3.15%','True'],['2024-01-01','3.05%','False'],['2025-01-01','3.00%','False'],['2026-01-01','2.95%','False'],['2026-12-20','2.95%','False']];
const errors=[];
const limit=async p=>assert.deepEqual(await p.evaluate(()=>{
 const o=[...document.querySelectorAll('a,summary,button,input,select')].filter(x=>x.getClientRects().length && getComputedStyle(x).clipPath==='none').filter(x=>{let r=x.getBoundingClientRect();return r.width<43.99 || r.height<43.99});
 return [document.body.scrollWidth<=innerWidth && document.documentElement.scrollWidth<=innerWidth,o.map(x=>[x.className,x.textContent.trim().slice(0,14),Math.floor(x.getBoundingClientRect().height),Math.floor(x.getBoundingClientRect().width)]).slice(0,5)]
}),[true,[]]);
try{
 for (const [w,h] of [[320,568],[390,699],[568,320],[844,390]]) {
  const p=await phone(w,h);
  p.setDefaultTimeout(3500);
  p.on('pageerror',e=>errors.push(e.message.slice(0,60)));
  await limit(p);
  assert.equal(await p.locator('.record:visible').count(),1);
  await p.locator('#estimate summary').tap();
  const qty=p.locator('#annual'), result=p.locator('#pay-big'), checks=p.locator('#checks'), rows=p.locator('[data-tax]');
  const start=requests.length;
  assert.deepEqual(await rows.allInnerTexts(),['$1,292.00','$1,260.00','$1,220.00','$1,200.00','$1,180.00','$1,180.00']);
  for(const [preset,amt] of [['25000','$70.00'],['40000','$112.00'],['60000','$168.00']]){
    await p.locator('[data-income="'+preset+'"]').tap();
    assert((await result.innerText()).includes(amt));
  }
  await qty.fill('$40,000.00');
  for (let [count,expected] of [['12','$9.33'],['24','$4.67'],['26','$4.31'],['52','$2.15']]){
   await checks.selectOption(count);
   assert((await p.locator('#pay-small').innerText()).includes(expected));
  }
  for (const err of ['','1.2.3','-5','1,2','3e3','1.234','$','99999999999']) {
   await qty.fill(err);
   assert(await p.locator('#problem').isVisible());
   assert(!await p.locator('#numbers').isVisible());
  }
  for(const n of ['0','0.01','123.45','1,222.22','100.00','89999.73','9,999,999,999.99']){
   await qty.fill(n);
   const cents=BigInt(Math.round(Number(n.replaceAll(',',''))*100));
   const annual=[323n,315n,305n,300n,295n,295n].map(rate=>(cents*rate+5000n)/10000n);
   const expected=annual.map(x=>new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'}).format(Number(x)/100));
   assert.deepEqual(await rows.allInnerTexts(),expected);
  }
  assert.equal(start,requests.length);
  await p.locator('#ripple summary').tap();
  assert.equal(await p.locator('.fiscal tbody tr').count(),8);
  await limit(p);
  await p.locator('#pay-result').evaluate(e=>e.scrollIntoView());
  await p.screenshot({path:'income'+w+'.png'});
  await p.locator('#estimate summary').tap();
  await p.locator('#ripple summary').tap();
  for(const [key,rate,verdict] of wanted){
   const tab=p.locator('nav.dates a[href="#'+key+'"]');
   await tab.tap();
   assert.equal(await tab.getAttribute('aria-current'),'true');
   const r=p.locator('.record:visible');
   assert.equal(await r.getAttribute('id'),key);
   assert.equal(await r.locator('.number').innerText(),rate);
   assert.equal(await r.locator('.verdict').innerText(),verdict);
   assert.equal(await r.locator('.timeview>div').count(),2);
   const b=r.getByRole('button',{name:'Exact words'});
   await b.tap();
   assert(await r.locator('blockquote').isVisible());
   const model=edition.answers.find(t=>t.iso===key);
   assert((await r.locator('blockquote').innerText()).includes(model.excerpt));
   const anchors=await r.locator('.pair a,.answer .links a').evaluateAll(list=>list.map(x=>x.href));
   assert.deepEqual(anchors,[model.law,'small',model.form].map(k=>edition.sources[k].url));
   assert(existsSync(dir+(await r.locator('.primary').getAttribute('href'))));
   assert((await r.locator('a[href^="mailto:"]').getAttribute('href')).includes(key));
   await limit(p);
   await r.locator('[aria-expanded=true]').tap();
   assert(!await r.locator('blockquote').isVisible());
  }
  await p.locator('#mode').tap();
  await p.evaluate(()=>scrollTo(0,0));
  await p.screenshot({path:'dark'+w+'.png'});
  assert.equal(await p.locator('html').getAttribute('data-theme'),'dark');
  await p.locator('.dates a').nth(1).tap();
  await p.reload();
  assert.equal(await p.locator('.record:visible').getAttribute('id'),'2023-01-01');
  fail=true;
  await p.locator('#refresh').tap();
  await p.waitForFunction(()=>document.querySelector('#refreshState').innerText.includes('saved'));
  assert.equal(await p.locator('.record:visible .number').innerText(),'3.15%');
  fail=false;
  await p.locator('#refresh').tap();
  await p.waitForFunction(()=>document.querySelector('#refreshState').innerText.includes('latest published'));
  assert.equal(await p.locator('.ballot summary').count(),6);
  for (const d of await p.locator('.ballot details').all()){await d.locator('summary').tap();assert(await d.locator('.links a').first().isVisible())}
  assert.equal(await p.locator('.source').count(),51);
  assert((await p.locator('#test-original').innerText()).includes('3.05%'));
  assert((await p.locator('#test-corrected').innerText()).includes('3.00%'));
  assert((await p.locator('#corrections').innerText()).includes('12 minutes'));
  await p.locator('#estimate summary').tap();
  await p.locator('#ripple summary').tap();
  await p.addStyleTag({content:'html{font-size:150%!important}'});
  await limit(p);
  await p.evaluate(()=>scrollTo(0,0));
  await p.locator('.dates').scrollIntoViewIfNeeded();
  await p.screenshot({path:'large'+w+'.png'});
  assert(await p.locator('.dates b').evaluateAll(bs=>bs.every(b=>b.offsetHeight<parseFloat(getComputedStyle(b).lineHeight)*1.5)));
  await p.locator('#inputs').evaluate(e=>e.scrollIntoView());
  await p.screenshot({path:'inputs'+w+'.png'});
  await p.emulateMedia({media:'print'});
  assert.equal(await p.locator('.record:visible').count(),6);
  assert.equal(await p.locator('.record blockquote:visible').count(),6);
  console.log('PASS WebKit',w,h,'income, 4 schedules, 6 dates, links, 44px targets, light/dark, larger type, ballots, refresh, print');
  await p.close();
 }
 const deep=await phone(390,699);
 await deep.goto(base+'#estimate');
 await deep.waitForSelector('#inputs:visible',{timeout:3000});
 await deep.close();
 const no=await phone(320,568,{javaScriptEnabled:false});
 assert.equal(await no.locator('.record:visible').count(),6);
 assert.equal(await no.locator('.record blockquote:visible').count(),6);
 await no.close();
 const one=await phone(390,699);
 for (const [selector,k] of [['.record:visible .pair a','law25'],['.record:visible .links a:first-child','small'],['.record:visible .answer .links a:last-child','f2026']]) {
   await one.locator(selector).first().tap();
   await one.waitForURL(edition.sources[k].url,{timeout:4500});
   await one.goto(base);
 }
 assert.equal(errors.length,0);
 console.log('PASS static fallback and 3 one-tap destination tests using intercepted responses');
}finally{await browser.close()}
