// Local diagnosis only. Compare scripted register input at home vs next door.
// Uses a new Sim for every run. No saves, time cost to travel or networking.
// Rows are changes in home, other and combined service or in-game cents.
import {pathToFileURL,fileURLToPath} from 'node:url'
import {resolve} from 'node:path'
import assert from 'node:assert/strict'
const root=process.argv[2]||fileURLToPath(new URL('../../../Projects/heartbeat-observatory/games/corner-cafe/',import.meta.url))
const {Sim}=await import(pathToFileURL(resolve(root,'js/sim.js')).href)
const roles=['cashier','cook','barista','server','busser','dish']
function day(seed,cashier,help){
 let s=new Sim(seed);for(let role of roles.slice(cashier?0:1))assert(!s.hire(s.makeCandidate(role)))
 let start=s.moneyV; s.open()
 for(let i=0;i<10000&&s.phase==='open';i++){
    const p=s.queue[0]
    if(help && p?.atreg && !p.order)s.takeOrder(p)
    s.update(.1)
 }
 assert.equal(s.phase,'summary');assert.equal(s.rep.days.length,1)
 return {served:s.stats.served,cashChangeCents:Math.round((s.moneyV-start)*100)}
}
const N=8;
for(const [home,other] of [[true,false],[true,true],[false,false]]){
 let rows=[]
 for(let i=0;i<N;i++){
 const a=501+i,b=595+i
 const hh=day(a,home,true), hu=day(a,home,false), vh=day(b,other,true), vu=day(b,other,false)
 const dims = k=>[hu[k]-hh[k],vh[k]-vu[k],hu[k]-hh[k]+vh[k]-vu[k]]
 rows.push({served:dims('served'),cashChangeCents:dims('cashChangeCents')})
 if(i===0)assert.deepEqual(hh,day(a,home,true))
 }
 for(const k of ['served','cashChangeCents']){
  let v=rows.map(t=>t[k][2]);console.log({home,other,k,win:v.filter(x=>x>0).length,ties:v.filter(x=>!x).length,byShop:[0,1,2].map(j=>rows.reduce((sum,t)=>sum+t[k][j],0)/N),range:[Math.min(...v),Math.max(...v)]})
 }
}
