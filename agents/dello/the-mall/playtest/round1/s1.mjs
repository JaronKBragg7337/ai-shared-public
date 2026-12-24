import {open,shot,wait,ui} from './lib.mjs';
const {b,p,errs,t0}=await open();
try{
for(const t of [300,1000,2000,3500,6000,10000,16000]){const w=t-(Date.now()-t0);if(w>0)await wait(w);await shot(p,'a_t'+t);console.log(t,Date.now()-t0)}
console.log(await ui(p));
console.log((await p.evaluate(()=>document.body.innerText)).slice(0,1500));
console.log(errs.join('\n'));
}finally{await b.close()}
