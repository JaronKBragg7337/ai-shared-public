import {loadPlaywright,PROFILES} from '../../../../tools/playtester/lib/core.mjs';
import {strict as assert} from 'node:assert';
import {writeFileSync,mkdirSync} from 'node:fs';
const pw=loadPlaywright(), root='https://powermap.heartbeatobservatory.com',base=root+'/indiana/income-tax/';
const browser=await pw.webkit.launch({executablePath:PROFILES.iphone.exe});
const errors=[];
try{
 const ctx=await browser.newContext({...pw.devices['iPhone 13'],viewport:{width:390,height:699},deviceScaleFactor:1,serviceWorkers:'block'});
 const p=await ctx.newPage();
 p.on('pageerror',e=>errors.push(e.name));
 p.setDefaultTimeout(15000);
 await p.goto(root+'/map',{waitUntil:'domcontentloaded'});
 const link=p.locator('a[href="'+base+'"]');
 console.log('map links',await link.count());
 if(await link.count()) await link.first().tap();
 else await p.goto(base);
 await p.waitForSelector('.record:visible .number');
 assert.equal(await p.locator('.source').count(),51);
 await p.goto(base+'#estimate');
 await p.waitForSelector('#inputs:visible');
 assert.equal(await p.locator('#pay-big').innerText(),'$112.00 less per year');
 await p.locator('[data-income="60000"]').tap();
 await p.locator('#checks').selectOption('12');
 console.log('Example',await p.locator('#pay-result').innerText());
 assert((await p.locator('#pay-result').innerText()).includes('$14.00'));
 await p.goto(base+'#ripple');
 await p.waitForSelector('.fiscal:visible');
 console.log('annual rows',await p.locator('table.fiscal tbody tr').count());
 assert.equal(await p.locator('table.fiscal tbody tr').count(),8);
 const previous=await ctx.request.get(base+'brief-2026-12-20-v1.pdf');
 assert((await previous.body()).slice(0,4).toString()==='%PDF');
 const pdfs=await p.locator('.record .primary').evaluateAll(as=>as.map(a=>a.href));
 console.log('final path',new URL(p.url()).pathname,'PDF relative path',new URL(pdfs[0]).pathname,'page width',await p.evaluate(()=>document.documentElement.scrollWidth));
 mkdirSync('live-v1-1',{recursive:true});
 const pathTest=[...pdfs,await p.locator('.tablelink').evaluate(a=>a.href)];
 for (const [i,url] of pathTest.entries()){
   const resp=await ctx.request.get(url,{timeout:18000});
   const b=await resp.body();
   const ok=i<6?b.slice(0,4).toString()==='%PDF':(b.slice(0,1).toString()==='{' && JSON.parse(b.toString()).answers.length===6);
   console.log(i<6?'pdf':'json',resp.status(),ok,b.length);
   if(ok)writeFileSync('live-v1-1/'+new URL(url).pathname.split('/').at(-1),b);
   else errors.push('download:'+i);
 }
 for(const [i,expected] of ['3.23%','3.15%','3.05%','3.00%','2.95%','2.95%'].entries()){
  await p.locator('.dates a').nth(i).tap();
  assert.equal(await p.locator('.record:visible .number').innerText(),expected);
  await p.locator('.record:visible [aria-expanded=false]').tap();
  assert(await p.locator('.record:visible blockquote').isVisible());
 }
 console.log('all six selections and excerpts pass');
 await p.locator('#refresh').tap();
 await p.waitForFunction(()=>!document.querySelector('#refresh').disabled);
 console.log('refresh latest', (await p.locator('#refreshState').innerText()).includes('latest published'));
 await p.goto(base+'#corrections');
 await p.waitForTimeout(300);
 console.log('history target',Math.round((await p.locator('#corrections').boundingBox()).y));
 const res=await p.goto(base.slice(0,-1),{waitUntil:'domcontentloaded'});
 await p.waitForSelector('.record:visible');
 console.log('no-slash',res.status(),new URL(p.url()).pathname,'pdf resolves',await p.locator('.record .primary').first().evaluate(a=>a.href.includes('/income-tax/brief-')));
 console.log('Errors',errors);
 if(!errors.length && pathTest[0].includes('/income-tax/brief-')) {
  const page=await ctx.request.get(base);
  writeFileSync('live-v1-1/index.html',await page.body());
 }
}finally{await browser.close()}
