// usage: node run.mjs <prefix> <url|-> step step ...   steps: in, w:ms (key w), k:Key:ms, joy:dx:dy:ms, look:dx:dy, tap:x:y, t:Text, s:name, wait:ms, ui, txt, url
import {open,shot,wait,ui,chromium,webkit} from './lib.mjs';
const [pre,url,...steps]=process.argv.slice(2);
const ENG=process.env.ENG||'webkit';
let b,p,errs,t0,c;
if(ENG=='chrome'){
  b=await chromium.launch({channel:process.env.CH||'chrome',args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist']});
  c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,acceptDownloads:true,timezoneId:process.env.TZID||undefined,userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1'});
  p=await c.newPage();if(process.env.CLOCK)await p.clock.setSystemTime(new Date(process.env.CLOCK));errs=[];p.on('console',m=>{if(m.type()=='error')errs.push(m.text().slice(0,200))});p.on('pageerror',e=>errs.push('PE '+String(e).slice(0,200)));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
  t0=Date.now();await p.goto(url=='-'?'https://heartbeatobservatory.com/mall/':url,{waitUntil:'domcontentloaded',timeout:60000});
} else ({b,c,p,errs,t0}=await open(url=='-'?undefined:url));
if(process.env.LOGALL)p.on('console',m=>console.log('CONSOLE',((Date.now()-t0)/1000).toFixed(1),m.type(),m.text().slice(0,160)));
p.on('download',async d=>{const f=d.suggestedFilename();console.log('DOWNLOAD',f);await d.saveAs('C:/Users/lilli/AI-Shared/agents/dello/the-mall/playtest/round1/dl/'+f).catch(e=>console.log(String(e)))});
c.on('page',q=>console.log('NEWPAGE',q.url()));
p.on('framenavigated',f=>{if(f==p.mainFrame())console.log('NAV',f.url())});
const kill=setTimeout(()=>{console.log('TIMEOUT');b.close()},Number(process.env.MAX||100)*1000);
let shotmid=null;
const cdp=ENG=='chrome'?await c.newCDPSession(p):null;
const T=(type,pts)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:pts});
const drag=async(x,y,dx,dy,hold)=>{if(cdp){await T('touchStart',[{x,y,id:1}]);const N=10;for(let i=1;i<=N;i++){await T('touchMove',[{x:x+dx*i/N,y:y+dy*i/N,id:1}]);await wait(16)}if(hold){const m=a=>shotmid&&a;if(shotmid){await wait(hold/2);await shot(p,pre+'_'+shotmid);shotmid=null;await wait(hold/2)}else await wait(hold)}await T('touchEnd',[]);return}await p.mouse.move(x,y);await p.mouse.down();const N=8;for(let i=1;i<=N;i++){await p.mouse.move(x+dx*i/N,y+dy*i/N);await wait(16)}if(hold)await wait(hold);await p.mouse.up()};
try{
 await p.waitForFunction(()=>document.body.innerText.length>20&&!document.body.innerText.includes('Turning the lights on'),{timeout:40000}).catch(()=>console.log('no ready'));
 await wait(800);
 for(const s of steps){const [op,...a]=s.split(':');
  if(op=='in'){const nm=a[0]||'Go in';const g=(nm=='go'?p.locator('#go'):p.getByText(nm,{exact:true}).first());const r=await g.boundingBox({timeout:8000});await p.touchscreen.tap(r.x+r.width/2,r.y+r.height/2);await wait(1500)}
  else if(op=='k'){await p.keyboard.down(a[0]);await wait(+a[1]);await p.keyboard.up(a[0]);await wait(150)}
  else if(op=='joy'){await drag(95,600,+a[0],+a[1],+a[2]);await wait(150)}
  else if(op=='mid'){shotmid=a[0]}
  else if(op=='look'){await drag(+(a[2]||280),+(a[3]||450),+a[0],+a[1],0);await wait(250)}
  else if(op=='tap'){await p.touchscreen.tap(+a[0],+a[1]);await wait(+(a[2]||900))}
  else if(op=='t'){const g=p.getByText(a.join(':'),{exact:false}).locator('visible=true').last();await g.tap({timeout:6000}).catch(e=>console.log('tapfail',a[0],String(e).slice(0,80)));await wait(900)}
  else if(op=='css'){await p.locator(a.join(':')).first().tap({timeout:6000}).catch(e=>console.log('tapfail',a[0],String(e).slice(0,80)));await wait(900)}
  else if(op=='s'){await shot(p,pre+'_'+a[0]);}
  else if(op=='wait')await wait(+a[0]);
  else if(op=='ui')console.log('--ui\n'+await ui(p));
  else if(op=='txt')console.log('--txt\n'+(await p.evaluate(()=>document.body.innerText)).replace(/\n\s*\n+/g,'\n').slice(0,+(a[0]||1500)));
  else if(op=='url')console.log('URL',p.url());
  else if(op=='back'){await p.goBack().catch(e=>console.log(e));await wait(2500)}
  else if(op=='go'){await p.goto(a.join(':'));await wait(3000)}
  if(op!='s'&&op!='wait')console.log(s,((Date.now()-t0)/1000).toFixed(1));
 }
 console.log('URL',p.url());console.log([...new Set(errs)].slice(0,12).join('\n'));
}catch(e){console.log('ERR',String(e).slice(0,300))}finally{clearTimeout(kill);await b.close().catch(()=>{})}
