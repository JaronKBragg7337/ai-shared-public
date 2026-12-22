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
try{for(const [w,h] of [[390,699],[320,568]]){let p=await phone(w,h);await p.screenshot({path:'look'+w+'.png'});await p.locator('#estimate summary').tap();await p.locator('#estimate').evaluate(el=>el.scrollIntoView());await p.screenshot({path:'pay'+w+'.png'});await p.locator('#pay-result').evaluate(el=>el.scrollIntoView());await p.screenshot({path:'calc'+w+'.png'});await p.locator('#ripple summary').tap();await p.locator('.fiscal').evaluate(el=>el.scrollIntoView());await p.screenshot({path:'fiscal'+w+'.png'});console.log(w,await p.evaluate(()=>[document.documentElement.scrollWidth,document.querySelectorAll('.record[hidden]').length]));await p.close()}}finally{await browser.close()}
