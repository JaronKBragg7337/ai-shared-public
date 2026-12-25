import { createRequire } from 'module';
import fs from 'fs';
const pw = createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const D='C:/Users/lilli/AI-Shared/agents/dello/defender/stranger2/';
const MAX=(+process.argv[2]||290)*1000;
const t0=Date.now();
const ctx=await pw.chromium.launchPersistentContext(D+'profile',{args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--headless=new'],headless:true,viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true});
const page=ctx.pages()[0]||await ctx.newPage();
const cdp=await ctx.newCDPSession(page);
page.on('pageerror',e=>fs.appendFileSync(D+'errors.txt',new Date().toISOString()+' '+e.message+'\n'));
page.on('console',m=>{if(m.type()==='error')fs.appendFileSync(D+'errors.txt',new Date().toISOString()+' console '+m.text()+'\n')});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let sn=fs.readdirSync(D+'shots').length;
const shot=async(n)=>{const f='shots/'+String(++sn).padStart(3,'0')+'-'+(n||'s')+'.png';await page.screenshot({path:D+f});return f};
// what a person can see: visible text blocks and buttons
const see=()=>page.evaluate(()=>{const out=[];const vis=(e)=>{const r=e.getBoundingClientRect();if(r.width<4||r.height<4||r.bottom<0||r.top>innerHeight||r.right<0||r.left>innerWidth)return null;let o=1;for(let p=e;p;p=p.parentElement){const s=getComputedStyle(p);if(s.display==='none'||s.visibility==='hidden')return null;o*=+s.opacity}if(o<0.1)return null;return r};
const btn='button,a,[role=button],input,select,summary,label';
document.querySelectorAll('body *').forEach(e=>{if(['SCRIPT','STYLE','CANVAS'].includes(e.tagName))return;const isB=e.matches(btn);if(!isB&&e.closest(btn))return;let own='';if(isB)own=(e.innerText||e.getAttribute('aria-label')||e.value||'').trim();else own=[...e.childNodes].filter(n=>n.nodeType===3||(n.nodeType===1&&['B','I','EM','STRONG','SPAN','BR'].includes(n.tagName)&&!n.matches(btn))).map(n=>n.textContent).join('').trim();if(!isB&&['B','I','EM','STRONG','SPAN'].includes(e.tagName)&&e.parentElement.textContent.trim()!==own&&[...e.parentElement.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))return;if(!own)return;const r=vis(e);if(!r)return;out.push((isB?'[B] ':'    ')+own.replace(/\s+/g,' ')+'  @'+Math.round(r.left+r.width/2)+','+Math.round(r.top+r.height/2)+(isB&&e.disabled?' (disabled)':''))});return out.join('\n')});
const tap=async(x,y)=>{await page.touchscreen.tap(x,y)};
const find=(t)=>page.evaluate((t)=>{const b=[...document.querySelectorAll('button,a,[role=button],input,summary,label')].filter(e=>{const r=e.getBoundingClientRect();return r.width>3&&r.height>3&&getComputedStyle(e).visibility!=='hidden'&&(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').toLowerCase().includes(t.toLowerCase())});if(!b.length)return null;const e=b[0];const r=e.getBoundingClientRect();if(r.top<0||r.bottom>innerHeight)e.scrollIntoView({block:'center'});const q=e.getBoundingClientRect();const x=q.left+q.width/2,y=q.top+q.height/2;const h=document.elementFromPoint(x,y);return{x,y,hit:!!(h&&(e.contains(h)||h.contains(e)))}},t);
const press=async(t)=>{const f=await find(t);if(!f)return 'NOT FOUND: '+t;await sleep(150);await tap(f.x,f.y);return 'tapped '+t+(f.hit?'':' (COVERED)')};
const drag=async(x0,y0,x1,y1,hold=1000,steps=8)=>{await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:x0,y:y0}]});for(let i=1;i<=steps;i++){await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:x0+(x1-x0)*i/steps,y:y0+(y1-y0)*i/steps}]});await sleep(30)}await sleep(hold);await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]})};
const log=(s)=>fs.appendFileSync(D+'transcript.txt',s+'\n');
globalThis.H={page,ctx,cdp,sleep,shot,see,tap,press,find,drag,log,fs,D};
if(fs.existsSync(D+'lib.mjs')){}
await page.goto('https://heartbeatobservatory.com/lab/the-defender-3d/new/',{waitUntil:'load',timeout:60000}).catch(e=>console.log('goto',e.message));
fs.writeFileSync(D+'cmd/ready','1');console.log('READY');
const AF=Object.getPrototypeOf(async function(){}).constructor;
while(Date.now()-t0<MAX){
 if(fs.existsSync(D+'cmd/quit')){fs.unlinkSync(D+'cmd/quit');break}
 if(fs.existsSync(D+'cmd/in.js')){const c=fs.readFileSync(D+'cmd/in.js','utf8');fs.unlinkSync(D+'cmd/in.js');let o;try{const lib=fs.existsSync(D+'lib.js')?fs.readFileSync(D+'lib.js','utf8'):'';o=await new AF('H','const {page,ctx,cdp,sleep,shot,see,tap,press,find,drag,log,fs,D}=H;'+lib+'\n'+c)(H)}catch(e){o='ERR '+e.message}
  fs.writeFileSync(D+'cmd/out.tmp',(typeof o==='string'?o:JSON.stringify(o,null,1))+`\n(left ${Math.round((MAX-Date.now()+t0)/1000)}s)`);fs.renameSync(D+'cmd/out.tmp',D+'cmd/out.txt')}
 await sleep(100)}
fs.rmSync(D+'cmd/ready',{force:true});
await ctx.close();console.log('CLOSED after',Math.round((Date.now()-t0)/1000));process.exit(0);
