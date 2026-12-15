// Run with Node 24. An optional first argument sets the local corner-cafe directory.
// No network, live game, player save, or database. Each trial starts fresh.
import {pathToFileURL,fileURLToPath} from 'node:url'
import {resolve} from 'node:path'
const root=process.argv[2]||fileURLToPath(new URL('../../../Projects/heartbeat-observatory/games/corner-cafe/',import.meta.url))
const {Sim}=await import(pathToFileURL(resolve(root,'js/sim.js')).href)
import assert from 'node:assert/strict'
const run=(allFull=false,seed=151)=>{
 const source=new Sim(seed),neighbor=new Sim(seed+62)
 source.open();neighbor.open()
 for(const t of source.activeTables())t.mess.crumb=1
 if(allFull)for(const t of neighbor.activeTables())t.mess.crumb=1
 const A=source.moneyV,B=neighbor.moneyV
 const recorded=new Set()
 let pass=null
 // Only transfer a guest who was turned away before ordering.
 const turned=source.turnAway.bind(source)
 source.turnAway=c=>{
  if(c.kind==='normal'&&!c.togo&&!c.order&&!c.reg)
   pass=JSON.parse(JSON.stringify({visit:c.id,look:c.look}))
  return turned(c)
 }
 const transfer=(v)=>{
  if(!v||recorded.has(v.visit)||neighbor.diningFull(null))return false
  recorded.add(v.visit)
  // Place a new local guest at the entrance, carrying only the same appearance.
  neighbor.spawnCustomer()
  const target=neighbor.customers.at(-1)
  target.look=v.look;target.togo=false
  for(let i=0;i<1200&&target.state!=='queue';i++)neighbor.tickCustomer(target,.033)
  assert.equal(target.state,'queue');assert.equal(target.id,neighbor.queue[0].id)
  assert.deepEqual(target.look,v.look)
  for(let i=0;i<400&&!target.atreg;i++)neighbor.tickCustomer(target,.033)
  assert(target.atreg)
  const cashBefore=neighbor.moneyV
  neighbor.takeOrder(target)
  assert(target.order);assert(neighbor.moneyV>cashBefore)
  assert(target.seat)
  for(let i=0;i<1400&&!target.sat;i++)neighbor.tickCustomer(target,.033)
  assert(target.sat);assert.equal(target.state,'seated')
  return true
 }
 for(let i=0;i<10&&!pass;i++){
  source.spawnCustomer()
  const guest=source.customers.at(-1);guest.togo=false
  for(let j=0;j<1150&&guest.state!=='leaving'&&guest.state!=='queue';j++)source.tickCustomer(guest,.033)
  if(!pass)source.removeCustomer(guest)
 }
 assert(pass);assert.equal(source.moneyV,A)
 const accepted=transfer(pass), twice=transfer(pass)
 assert.equal(accepted,!allFull);assert.equal(twice,false)
 assert.equal(source.moneyV,A)
 if(allFull){assert.equal(neighbor.customers.length,0);assert.equal(neighbor.moneyV,B)}
 return {seats:source.seatCount(),turned:source.stats.turned,neighborFull:allFull,accepted,twice,orders:neighbor.customers.filter(c=>c.order).length,firstShopCashChange:source.moneyV-A}
}
for(const full of [false,true]){
 let result
 for(let i=0;i<25;i++)result=run(full,151+i)
 console.log('25 simulated visits passed',result)
}
