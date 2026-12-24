// Long-lived phone session. Reads commands (JS snippets) from cmd/<n>.js, writes out/<n>.txt
import {createRequire} from 'module';
import fs from 'fs'; import path from 'path';
const {webkit}=createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const id=process.argv[2]||'a'; const start=process.argv[3]||'https://heartbeatobservatory.com/mall/';
const W=+(process.argv[4]||390),H=+(process.argv[5]||844);
const base=path.resolve('.'); const cdir=path.join(base,'run_'+id); fs.mkdirSync(cdir,{recursive:true});
for(const f of fs.readdirSync(cdir)) fs.unlinkSync(path.join(cdir,f));
const b=await webkit.launch({headless:true});
const ctx=await b.newContext({viewport:{width:W,height:H},deviceScaleFactor:2,hasTouch:true,isMobile:true,
 userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'});
let page=await ctx.newPage(); const log=[];
function hook(p){p.on('console',m=>{if(['error','warning'].includes(m.type()))log.push('['+m.type()+'] '+m.text().slice(0,300))});
 p.on('pageerror',e=>log.push('[pageerror] '+String(e).slice(0,400)));
 p.on('response',r=>{if(r.status()>=400)log.push('[http '+r.status()+'] '+r.url())});
 p.on('framenavigated',f=>{if(f===p.mainFrame())log.push('[nav] '+f.url())});
 p.on('dialog',d=>{log.push('[dialog] '+d.message());d.dismiss().catch(()=>{})});}
hook(page); ctx.on('page',p=>{log.push('[newpage] '+p.url());hook(p);});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const shot=async n=>{const f=path.join(base,'shots',n+'.jpg');await page.screenshot({path:f,type:'jpeg',quality:80,timeout:60000,scale:'css'});return f};
const shot2=async n=>{const f=path.join(base,'shots',n+'.jpg');await page.screenshot({path:f,type:'jpeg',quality:85,timeout:60000});return f};
const tap=(x,y)=>page.touchscreen.tap(x,y);
// thumb drag: dispatch pointer + touch events on element under the thumb
const drag=async(x0,y0,x1,y1,ms=600,hold=0)=>page.evaluate(async([x0,y0,x1,y1,ms,hold])=>{
 const el=document.elementFromPoint(x0,y0)||document.body; const pid=Math.floor(Math.random()*9000)+20;
 const mk=(t,x,y)=>{el.dispatchEvent(new PointerEvent(t,{pointerId:pid,pointerType:'touch',isPrimary:true,bubbles:true,cancelable:true,composed:true,clientX:x,clientY:y,button:t==='pointermove'?-1:0,buttons:t==='pointerup'?0:1,pressure:t==='pointerup'?0:.5}));
  try{const T=new Touch({identifier:pid,target:el,clientX:x,clientY:y,pageX:x,pageY:y,screenX:x,screenY:y});const tt={pointerdown:'touchstart',pointermove:'touchmove',pointerup:'touchend'}[t];
  el.dispatchEvent(new TouchEvent(tt,{bubbles:true,cancelable:true,composed:true,touches:t==='pointerup'?[]:[T],targetTouches:t==='pointerup'?[]:[T],changedTouches:[T]}));}catch(e){}};
 mk('pointerdown',x0,y0); const t0=performance.now();
 while(true){const k=Math.min(1,(performance.now()-t0)/ms);mk('pointermove',x0+(x1-x0)*k,y0+(y1-y0)*k);if(k>=1)break;await new Promise(r=>setTimeout(r,30));}
 const t1=performance.now(); while(performance.now()-t1<hold){mk('pointermove',x1+(Math.random()-.5),y1);await new Promise(r=>setTimeout(r,60));}
 mk('pointerup',x1,y1); return el.tagName+'#'+el.id+'.'+el.className;
},[x0,y0,x1,y1,ms,hold]);
const text=()=>page.evaluate(()=>{const o=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_ELEMENT);let n;while(n=w.nextNode()){const r=n.getBoundingClientRect();if(!r.width||!r.height||r.bottom<0||r.top>innerHeight||r.right<0||r.left>innerWidth)continue;const s=getComputedStyle(n);if(s.visibility==='hidden'||s.display==='none')continue;let op=1,p=n;while(p&&p!==document.body){op*=+getComputedStyle(p).opacity;p=p.parentElement}if(op<.05)continue;const t=[...n.childNodes].filter(c=>c.nodeType===3).map(c=>c.textContent.trim()).join(' ').trim();const al=n.getAttribute('aria-label');if(t||(al&&/BUTTON|A|INPUT/.test(n.tagName)))o.push(`${n.tagName}${n.id?'#'+n.id:''} [${Math.round(r.x+r.width/2)},${Math.round(r.y+r.height/2)} ${Math.round(r.width)}x${Math.round(r.height)}${op<.95?' op'+op.toFixed(2):''}] ${t}${al&&al!==t?' {'+al+'}':''}${n.tagName==='A'?' -> '+n.getAttribute('href'):''}`)}return o.join('\n')});
let done=false; const AF=Object.getPrototypeOf(async()=>{}).constructor;
page.goto(start,{waitUntil:'domcontentloaded',timeout:90000}).catch(e=>log.push('goto '+e));
fs.writeFileSync(path.join(cdir,'ready'),'1');
const t00=Date.now();
while(!done){const fsx=fs.readdirSync(cdir).filter(f=>f.endsWith('.js')).sort((a,b)=>parseFloat(a)-parseFloat(b));
 if(!fsx.length){await sleep(80);if(Date.now()-t00>5*3600e3)break;continue}
 const f=fsx[0],n=f.replace('.js','');const code=fs.readFileSync(path.join(cdir,f),'utf8');fs.unlinkSync(path.join(cdir,f));
 const out=[];const say=(...a)=>out.push(a.map(x=>typeof x==='string'?x:JSON.stringify(x)).join(' '));
 try{if(code.trim()==='QUIT')done=true;else{const fn=new AF('page','ctx','tap','drag','shot','shot2','text','sleep','say','setPage','log',code);
  const r=await Promise.race([fn(page,ctx,tap,drag,shot,shot2,text,sleep,say,p=>{page=p},log),sleep(150000).then(()=>'TIMEOUT 150s')]);if(r!==undefined)say(r);}}
 catch(e){say('ERR '+String(e.stack||e).slice(0,600))}
 if(log.length){say('--log--');say(log.splice(0).slice(0,25).join('\n'))}
 fs.writeFileSync(path.join(cdir,n+'.tmp'),out.join('\n'));fs.renameSync(path.join(cdir,n+'.tmp'),path.join(cdir,n+'.txt'));
}
await b.close();
