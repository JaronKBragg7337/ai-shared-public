import {open,shot,wait,ui} from './lib.mjs';
const {b,p,errs,t0}=await open();
try{
await p.waitForFunction(()=>!document.body.innerText.includes('Turning the lights on'),{timeout:30000}).catch(()=>console.log('no ready'));
await wait(1500);
const btn=await p.getByText('Go in',{exact:true}).boundingBox();
await p.touchscreen.tap(btn.x+btn.width/2,btn.y+btn.height/2);
for(const t of [200,800,2000,4000,8000]){await wait(t==200?200:t/2);await shot(p,'b_in'+t);}
console.log(await ui(p));console.log((await p.evaluate(()=>document.body.innerText)).slice(0,1500));
const m=await p.locator('#more').boundingBox(); await p.touchscreen.tap(m.x+20,m.y+20);await wait(1200);await shot(p,'b_menu');console.log('--menu\n'+await ui(p));console.log((await p.evaluate(()=>document.body.innerText)).slice(0,2500));
console.log(errs.join('\n'));
}finally{await b.close()}
