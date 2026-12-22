import {loadPlaywright,PROFILES} from '../../../tools/playtester/lib/core.mjs';
import {readFileSync,existsSync} from 'node:fs';
import {strict as assert} from 'node:assert';
const pw=loadPlaywright(), base='https://powermap.heartbeatobservatory.com/indiana/income-tax/',dir='C:/Users/lilli/Projects/heartbeat-observatory/powermap/indiana/income-tax/';
const html=readFileSync(dir+'index.html','utf8'),edition=JSON.parse(readFileSync(dir+'edition-2026-12-20-v1.json','utf8'));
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

try{
 const ctx=await browser.newContext({...pw.devices['iPhone 13'],serviceWorkers:'block'});
 const p=await ctx.newPage();
 await p.route('**/*',route=>{
   const u=route.request().url().split('#')[0];
   if(u===base)return route.fulfill({contentType:'text/html',body:html});
   if(!['iga.in.gov','www.in.gov','forms.in.gov'].includes(new URL(u).hostname))return route.abort();
   return route.continue();
 });
 for(const [key,type] of [['2022-07-01','act'],['2024-01-01','act'],['2026-01-01','act'],['2026-12-20','term'],...edition.answers.slice(0,5).map(t=>[t.iso,'form'])]){
  await p.goto(base,{waitUntil:'domcontentloaded'});
  await p.locator('.dates a[href="#'+key+'"]').tap();
  const target=p.locator(type==='act'?'.record:visible .pair a':type==='term'?'.record:visible .answer .links a:first-child':'.record:visible .answer .links a:last-child');
  const goal=(await target.getAttribute('href')).split('#')[0];
  const response=p.waitForResponse(r=>r.url().split('#')[0]===goal,{timeout:25000});
  await target.tap({noWaitAfter:true,timeout:3000}).catch(()=>{});
  const res=await response;
  console.log(key,type,res.status(),res.headers()['content-type'],res.headers()['content-disposition']?.includes('attachment')?'download':'inline');
  await p.waitForTimeout(550);
 }
}finally{await browser.close()}
