// Node 24. Supply an optional local corner-cafe folder. No player saves or servers.
import {pathToFileURL,fileURLToPath} from 'node:url'
import {resolve} from 'node:path'
import assert from 'node:assert/strict'
const root=process.argv[2]||fileURLToPath(new URL('../../../Projects/heartbeat-observatory/games/corner-cafe/',import.meta.url))
const {Sim}=await import(pathToFileURL(resolve(root,'js/sim.js')).href)

function trial(seed,staffed){
 const home=new Sim(seed)
 const visit=new Sim(seed+94)
 const staff=['cashier','cook','barista','server','busser','dish']
 if(staffed)for(const role of staff)assert(!home.hire(home.makeCandidate(role)))
 // A guest can take counter orders in this test. The host has no cashier.
 for(const role of staff.slice(1))assert(!visit.hire(visit.makeCandidate(role)))
 const startingCash=home.moneyV
 const reports=[]
 let tickets=0
 const updates=()=>{
  const c=visit.queue[0]
  if(c?.atreg&&!c.order){
   const previous=visit.orders.length
   const balance=home.moneyV
   visit.takeOrder(c)
   if(visit.orders.length>previous)tickets++
   assert.equal(home.moneyV,balance)
  }
  visit.update(.1)
 }
 home.open()
 for(let i=0;i<10000&&home.phase==='open';i++){
  if(i===500)visit.open()
  home.update(.1)
  if(i>=500)updates()
  if(home.phase==='summary')reports.push(JSON.stringify(home.rep.days.at(-1)))
 }
 assert.equal(home.phase,'summary')
 assert.equal(visit.phase,'open')
 assert.equal(home.rep.days.length,1)
 assert.equal(home.rep.days[0].shifts.length,2)
 assert.equal(visit.rep.days.length,0)
 assert.equal(reports.length,1)
 const closedCash=home.moneyV
 for(let i=0;i<5000&&visit.phase==='open';i++){
  home.update(.1)
  updates()
 }
 assert.equal(home.rep.days.length,1)
 assert.equal(visit.rep.days.length,1)
 assert.equal(home.moneyV,closedCash)
 assert.equal(JSON.stringify(home.rep.days.at(-1)),reports[0])
 assert.equal(home.totals.days,1)
 assert.equal(home.day,1)
 assert(tickets>0)
 return {staffed,homeServed:home.stats.served,helperOrders:tickets,homeReports:home.rep.days.length,homeShifts:home.rep.days[0].shifts.length,homeCashChange:Math.round((closedCash-startingCash)*100)/100}
}
for(const staffed of [true,false]){
 const rows=Array.from({length:12},(_,i)=>trial(429+i,staffed))
 console.log('PASS',rows.length,'separate visits',rows[0], 'home served range',Math.min(...rows.map(r=>r.homeServed)),Math.max(...rows.map(r=>r.homeServed)))
}
