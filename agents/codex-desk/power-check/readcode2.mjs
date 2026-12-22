import {loadPlaywright,PROFILES} from '../../../tools/playtester/lib/core.mjs';
const pw=loadPlaywright(),browser=await pw.webkit.launch({executablePath:PROFILES.iphone.exe});
try{
 const p=await browser.newPage({...pw.devices['iPhone 13'],serviceWorkers:'block'});
 const url='https://iga.in.gov/legislative/laws/2022/ic/titles/006#6-3-1-16';
 await p.goto(url,{waitUntil:'domcontentloaded',timeout:20000});
 p.on('response',r=>{if(r.headers()['content-type']?.includes('pdf'))console.log('pdf',r.url().split('?')[0].slice(0,170))});await p.waitForFunction(()=>document.body.innerText.includes('taxable year'),null,{timeout:9000}).catch(()=>{});
 const t=await p.locator('body').innerText();
 const i=t.toLowerCase().indexOf('6-3-1-16');
 console.log('law',p.url().split('?')[0],t.length,i);
 console.log((await p.locator("iframe,object,embed,canvas,[title*='PDF'],[aria-label*='PDF']").evaluateAll(es=>es.slice(0,7).map(e=>[e.tagName,(e.src||e.getAttribute('data')||'').split('?')[0].slice(0,150),e.title]))));
 console.log(await p.locator("button").evaluateAll(bs=>bs.slice(0,20).map(b=>[b.innerText.slice(0,20),b.title,b.getAttribute('aria-label')])));
 console.log(p.frames().map(f=>f.url().split('?')[0].slice(0,100)));
 console.log(await p.locator('a[href]').evaluateAll(as=>as.filter(a=>/title 6|download|006|pdf/i.test(a.innerText+' '+a.href)).slice(0,7).map(a=>[a.innerText.slice(0,50),a.href.split('?')[0].slice(0,110)])));
}finally{await browser.close()}
