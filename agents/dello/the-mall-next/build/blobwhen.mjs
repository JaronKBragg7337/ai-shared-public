// when do "cannot load blob" lines come: while standing in the mall, or only while leaving a page?  node blobwhen.mjs <address>
import {createRequire} from 'module';const PW=createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');const H=process.argv[2];
const b=await PW.webkit.launch();const p=await(await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true})).newPage();let ph='opening';const n={};p.on('pageerror',e=>{const k=ph+' | '+String(e).replace(/blob:\S+/,'blob').slice(0,70);n[k]=(n[k]||0)+1;});
const up=()=>p.waitForFunction(()=>window.__mall?.all&&document.body.classList.contains('ready'),null,{timeout:60000});
await p.goto(H+'/mall/',{waitUntil:'commit'});await up();await p.evaluate(()=>{localStorage.setItem('mall.friend','0');document.querySelector('[data-door]').click();__mall.close();});ph='walking around';
for(const[x,y]of[[0,-15],[-70,12],[-60,5],[0,10]]){await p.evaluate(([x,y])=>__mall.put(x,y,0,0),[x,y]);await p.waitForTimeout(6000);}
const bare=await p.evaluate(()=>{let no=0,all=0;__mall.st.scene?.traverse(o=>{for(const m of[].concat(o.material||[]))if(m.map){all++;if(!m.map.image)no++;}});return[all,no];});
ph='leaving mid-load';await p.evaluate(()=>__mall.put(-60,15,0,0));await p.waitForTimeout(500);await p.goto(H+'/mall/coins/',{waitUntil:'commit'});await up();ph='second page, settled';await p.waitForTimeout(6000);console.log(JSON.stringify(n),'pictures',bare[0],'without a picture',bare[1]);await b.close();
