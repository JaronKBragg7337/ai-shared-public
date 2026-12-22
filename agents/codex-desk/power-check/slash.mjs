import {loadPlaywright,PROFILES} from '../../../tools/playtester/lib/core.mjs';
import {readFileSync} from 'node:fs';
import {strict as assert} from 'node:assert';
const pw=loadPlaywright(), root='https://powermap.heartbeatobservatory.com',base=root+'/indiana/income-tax/';
const browser=await pw.webkit.launch({executablePath:PROFILES.iphone.exe});
try{
 const p=await browser.newPage({...pw.devices['iPhone 13'],serviceWorkers:'block'});
 let refresh;
 await p.route('**/*',route=>{
   const url=route.request().url().split('#')[0];
   if(route.request().resourceType()==='fetch') refresh=url;
   if(url===base || url===base.slice(0,-1))return route.fulfill({contentType:'text/html',body:readFileSync('slash-preview.html')});
   return route.abort();
 });
 for(const u of [base,base.slice(0,-1)]){
   await p.goto(u);
   for(const a of await p.locator('a.primary,a.tablelink').all()){
     assert((await a.getAttribute('href')).startsWith('/indiana/income-tax/'));
     const filename=new URL(await a.evaluate(x=>x.href)).pathname.split('/').at(-1);
     const data=readFileSync('live-v1/'+filename);
     assert(filename.endsWith('.pdf')?data.slice(0,4).toString()==='%PDF':JSON.parse(data.toString()).answers.length===6)
   }
   await p.locator('.dates a').nth(1).tap();
   await p.locator('#refresh').tap();await p.waitForFunction(()=>!document.querySelector('#refresh').disabled);
   assert.equal(refresh,u);
   assert((await p.locator('#refreshState').innerText()).includes('latest published'));
   assert.equal(await p.locator('.record:visible .number').innerText(),'3.15%');
   console.log(new URL(u).pathname,'six PDF links, JSON, refresh and retained date OK');
 }
}finally{await browser.close()}
