import { createRequire } from 'module'; import fs from 'fs';
const pw = createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const D='C:/Users/lilli/AI-Shared/agents/dello/defender/stranger/'; const LIFE=+(process.argv[2]||225)*1000;
const t0=Date.now(); const log=s=>fs.appendFileSync(D+'out.txt',s+'\n');
const ctx=await pw.chromium.launchPersistentContext(D+'profile',{args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--headless=new'],viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'});
const p=ctx.pages()[0]||await ctx.newPage(); p.on('pageerror',e=>log('PAGEERROR '+e.message.slice(0,200)));
await p.goto('https://heartbeatobservatory.com/lab/the-defender-3d/new/',{waitUntil:'domcontentloaded'}).catch(e=>log('goto '+e.message));
const cdp=await ctx.newCDPSession(p); const wait=ms=>new Promise(r=>setTimeout(r,ms));
const see=()=>p.evaluate(()=>{const vis=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(r.width<2||r.height<2||s.visibility=='hidden'||s.display=='none'||+s.opacity<.05)return null;if(r.bottom<0||r.top>innerHeight||r.right<0||r.left>innerWidth)return null;for(let q=e;q;q=q.parentElement){const c=getComputedStyle(q);if(+c.opacity<.05||c.visibility=='hidden')return null}return r};
 const b=[];document.querySelectorAll('button,a,[role=button],input,summary,select').forEach(e=>{const r=vis(e);if(r)b.push(`[${(e.innerText||e.getAttribute('aria-label')||e.value||e.id||'?').trim().replace(/\s+/g,' ').slice(0,110)} @${Math.round(r.x+r.width/2)},${Math.round(r.y+r.height/2)}${e.disabled?' off':''}]`)});
 const t=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const s=n.textContent.trim();if(!s||/^(SCRIPT|STYLE|NOSCRIPT)$/.test(n.parentElement.tagName))continue;if(vis(n.parentElement)&&!n.parentElement.closest('button,a'))t.push(s.replace(/\s+/g,' '))}
 return 'TEXT: '+t.join(' | ').slice(0,1800)+'\nBTN: '+b.join(' ')});
async function run(l){const [c,...a]=l.split(' ');const r=a.join(' ');
 if(c=='tap'){await p.touchscreen.tap(+a[0],+a[1])}
 else if(c=='t'){const pt=await p.evaluate(q=>{q=q.toLowerCase();let best=null;document.querySelectorAll('button,a,[role=button],summary,label,li,p,span,div').forEach(e=>{const x=(e.innerText||e.getAttribute('aria-label')||'').trim().toLowerCase();if(!x.includes(q))return;const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(r.width<2||r.height<2||s.visibility=='hidden'||s.display=='none')return;if(r.y+r.height/2<0||r.y+r.height/2>innerHeight)return;const sc=x.length+(/BUTTON|A/.test(e.tagName)?0:500);if(!best||sc<best.sc)best={sc,x:r.x+r.width/2,y:r.y+r.height/2,tag:e.tagName}});if(best){const o=document.elementFromPoint(best.x,best.y);best.top=o?o.tagName+'.'+o.className+' '+(o.innerText||'').slice(0,30):''}return best},r);if(!pt)log('  NOT FOUND '+r);else{log(`  tapped ${r} @${Math.round(pt.x)},${Math.round(pt.y)} top=${pt.top}`);await p.touchscreen.tap(pt.x,pt.y)}}
 else if(c=='w')await wait(+a[0]);
 else if(c=='s'){await p.screenshot({path:D+a[0]+'.jpg',type:'jpeg',quality:70}).catch(e=>log('shot '+e.message))}
 else if(c=='see')log(await see());
 else if(c=='hold'){const [x,y,dx,dy,ms]=a.map(Number);await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x,y}]});const n=Math.max(6,Math.round(ms/60));for(let i=1;i<=n;i++){const k=Math.min(1,i/6);await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:x+dx*k,y:y+dy*k}]});await wait(ms/n)}await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]})}
 else if(c=='drag'){const [x,y,dx,dy,ms]=a.map(Number);await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x,y}]});const n=Math.max(8,Math.round(ms/30));for(let i=1;i<=n;i++){await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:x+dx*i/n,y:y+dy*i/n}]});await wait(ms/n)}await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]})}
 else if(c=='go'){ // tap words n times, logging what is said
  for(let i=0;i<+a[0];i++){await p.touchscreen.tap(+(a[1]||195),+(a[2]||700));await wait(+(a[3]||900));log(' '+i+': '+(await see()).slice(0,900))}}
 else if(c=='adv'){ // tap the words until there is something to choose. adv maxTaps [shotprefix]
  let last='',same=0,n=0;for(let i=0;i<+a[0];i++){const v=await see();const b=(v.split('BTN: ')[1]||'').replace(/\[(Menu|From above|Case file|Your eyes) @[^\]]*\] ?/g,'').trim();const t=v.split('\nBTN')[0].slice(6,700);if(t!==last){log('  * '+t+(b?'  || '+b:''));if(a[1])await run('s '+a[1]+(n++));last=t;same=0}else same++;
   const g=b.replace(/\[(Objection|Overruled|Sustained|opening statement|closing|hearsay|exhibit|cross-examination|direct examination|redirect|reasonable doubt|leading|the record|record|verdict|burden of proof)[^@\]]* @[^\]]*\] ?/gi,"").trim();if(g&&!/^\[(Object|Objection!?|Next|Go on) @[^\]]*\]$/.test(g)){log('  CHOICE '+b);break}if(same>4){log('  (nothing new after 5 taps)');break}
   await p.touchscreen.tap(195,715);await wait(+(a[2]||650))}}
 else if(c=='goto'){ // follow the yellow arrow the way a person would
  const obj=async()=>p.evaluate(()=>{let m=null;const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const q=n.textContent.trim().match(/^(\d+) ft$/);if(q){const r=n.parentElement.getBoundingClientRect();if(r.width&&getComputedStyle(n.parentElement).visibility!='hidden'&&getComputedStyle(n.parentElement).display!='none')m={ft:+q[1],x:r.x+r.width/2,y:r.y}}}return m});
  const btns=async()=>((await see()).split('BTN: ')[1]||'').replace(/@[^\]]*/g,'');const b0=await btns();const tx0=(await see()).split('\nBTN')[0].replace(/\d+ ft/,'');const te=Date.now()+(+a[0]||20)*1000;
  while(Date.now()<te){const m=await obj();const b=await btns(),tx=(await see()).split('\nBTN')[0].replace(/\d+ ft/,'');if(b!==b0||tx!==tx0){log('  CHANGED at '+(m&&m.ft)+' ft');break}if(!m){log('  no arrow');break}
   if(m.x<60)await run('drag 330 450 -45 0 200');else if(m.x>330)await run('drag 230 450 45 0 200');else{const d=Math.round((m.x-195)*0.13);if(Math.abs(d)>3)await run(`drag 280 450 ${d} 0 150`);await run(`hold 90 650 0 -60 ${m.ft>20?900:m.ft>8?450:250}`)}await wait(120);log(`  ${m.ft}ft x${Math.round(m.x)}`)}}
 else if(c=='play'){ // tap on; ask up to M questions of each witness; object when a question sounds wrong; stop at any other choice. play secs prefix maxQ
  const te=Date.now()+(+a[0])*1000,mq=+(a[2]||3);let last='',n=0,same=0,qs={},obj={};
  while(Date.now()<te&&Date.now()-t0<LIFE-6000){const v=await see();const b=(v.split('BTN: ')[1]||'').replace(/\[(Menu|From above|Case file|Your eyes) @[^\]]*\] ?/g,'').trim();const t=v.split('\nBTN')[0].slice(6,900);
   if(t!==last){log('  * '+t+(b&&b!='[Object @283,807]'?'  || '+b:''));if(n++%2==0||b.length>30)await run('s '+a[1]+n);last=t;same=0}else same++;
   const B=[...b.matchAll(/\[(.*?) @(-?\d+),(-?\d+)( off)?\]/g)].map(m=>({t:m[1],x:+m[2],y:+m[3]}));const canObj=B.some(q=>q.t=='Object');
   const big=B.filter(q=>q.t!='Object'&&!(q.t.length<26&&!/^(Ask|No more|Look|Show)/.test(q.t)&&/^(objection|overruled|sustained|opening|closing|hearsay|exhibit|cross|direct|redirect|reasonable|leading|the record|verdict|burden)/i.test(q.t)&&v.includes(' | ')&&B.filter(z=>z.t!='Object').length<=2));
   const why=B.filter(q=>/^(Hearsay|Leading|Guessing|Not relevant|That's for the jury) /.test(q.t));
   if(why.length){const k=obj.k||'Hearsay';const h=why.find(q=>q.t.startsWith(k))||why[0];log('  >> because '+h.t);await p.touchscreen.tap(h.x,Math.min(h.y,820));await wait(900);continue}
   if(big.length){const w=t.match(/Ask (Mrs?\.? [A-Z]\w+|[A-Z][\w.]+ [A-Z]\w+|[A-Z]\w+)/);const no=big.find(q=>/^No more questions/.test(q.t));
     if(w&&big.length>1){qs[w[1]]=(qs[w[1]]||0)+1;const c1=big.filter(q=>!/^(Ask Ines|No more)/.test(q.t));let g=(qs[w[1]]>mq||!c1.length)?no:c1[0];if(!g)g=c1[0];log('  >> chose '+g.t);await p.touchscreen.tap(g.x,Math.min(g.y,830));await wait(900);continue}
     log('  CHOICE '+b);break}
   if(canObj&&/Conrad Pell \| [^|]*\?\s*$/.test(t)&&!obj[t]){const q=t.split('Conrad Pell | ').pop();let k=null;if(/tell you|told you|say to you|did (he|she|they) say/i.test(q))k='Hearsay';else if(/(didn't|wasn't|isn't|don't|weren't|right|correct|doesn't) (you|it|he|she|they|that)?\?$/i.test(q)||/^(so|and so) /i.test(q))k='Leading';else if(/do you think|why would|what was he thinking|suppose|could he have|must have/i.test(q))k='Guessing';else if(/guilty|believe him|is he the/i.test(q))k="That's for the jury";if(k){obj[t]=1;obj.k=k;log('  >> OBJECT: '+k);await p.touchscreen.tap(283,807);await wait(800);continue}}
   if(same>22){log('  (stuck: nothing new)');break}
   await p.touchscreen.tap(330,745);await wait(520)}}
 else if(c=='reload'){await p.reload({waitUntil:'domcontentloaded'})}
}
log('READY '+new Date().toTimeString().slice(0,8));let k=0;try{k=+fs.readFileSync(D+'k.txt','utf8')}catch{}
main:while(Date.now()-t0<LIFE){const f=D+`c${k}.txt`;if(!fs.existsSync(f)){await wait(150);continue}await wait(60);const L=fs.readFileSync(f,'utf8').split('\n').map(s=>s.trim()).filter(Boolean);log(`## c${k} t=${Math.round((Date.now()-t0)/1000)}`);
 for(const l of L){if(l=='quit'){k++;break main}log('> '+l);try{await run(l)}catch(e){log('ERR '+e.message.slice(0,200))}}log(`#done${k}`);k++;fs.writeFileSync(D+'k.txt',''+k)}
fs.writeFileSync(D+'k.txt',''+k);await ctx.close();log('CLOSED'+process.pid);
