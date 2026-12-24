import {createRequire} from 'module';
const require=createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json');
export const {webkit,chromium}=require('playwright-core');
export const OUT='C:/Users/lilli/AI-Shared/agents/dello/the-mall/playtest/round1/';
export async function open(url='https://heartbeatobservatory.com/mall/',ctxopts={}){
  const b=await webkit.launch();
  const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,acceptDownloads:true,...ctxopts});
  const p=await c.newPage();
  const errs=[];
  p.on('console',m=>{if(['error','warning'].includes(m.type()))errs.push(m.type()+': '+m.text().slice(0,200))});
  p.on('pageerror',e=>errs.push('PAGEERR '+String(e).slice(0,300)));
  p.on('requestfailed',r=>errs.push('REQFAIL '+r.url()));
  p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
  const t0=Date.now();
  await p.goto(url,{waitUntil:'domcontentloaded',timeout:60000});
  return {b,c,p,errs,t0};
}
export const shot=(p,n)=>p.screenshot({path:OUT+n+'.png',timeout:60000}).catch(e=>console.log('shot fail',n,String(e).slice(0,100)));
export const wait=ms=>new Promise(r=>setTimeout(r,ms));
export async function ui(p){return p.evaluate(()=>{const o=[];document.querySelectorAll('button,a,input,[role=button],[onclick]').forEach(e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);if(r.width>0&&r.height>0&&s.visibility!='hidden'&&s.display!='none')o.push([e.tagName,e.id,(e.innerText||e.getAttribute('aria-label')||e.placeholder||'').trim().slice(0,50),Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height),s.opacity].join('|'))});return o.join('\n')})}
