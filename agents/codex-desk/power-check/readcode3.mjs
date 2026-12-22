import {loadPlaywright,PROFILES} from '../../../tools/playtester/lib/core.mjs';
const pw=loadPlaywright(),browser=await pw.webkit.launch({executablePath:PROFILES.iphone.exe});
try{
 const p=await browser.newPage({viewport:{width:1340,height:840},serviceWorkers:'block'});
 const url='https://iga.in.gov/legislative/laws/2022/ic/titles/006#6-3-1-16';
 await p.goto(url,{waitUntil:'domcontentloaded',timeout:20000});
 await p.waitForFunction(()=>document.body.innerText.includes('taxable year'),null,{timeout:11000}).catch(()=>{});
 const t=await p.locator('body').innerText();
 const i=t.toLowerCase().indexOf('6-3-1-16');
 console.log('law',p.url().split('?')[0],t.length,i,i>=0?t.slice(i,i+510):'not visible');
 console.log((await p.locator('body').textContent()).match(/6-3-1-16.{0,400}/)?.[0]?.slice(0,370));
 console.log(await p.locator('a[href]').evaluateAll(as=>as.filter(a=>/title 6|download|006|pdf/i.test(a.innerText+' '+a.href)).slice(0,7).map(a=>[a.innerText.slice(0,50),a.href.split('?')[0].slice(0,110)])));
}finally{await browser.close()}
