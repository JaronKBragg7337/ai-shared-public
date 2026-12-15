import {assert,delay,request,mf,pool,rooms,pc,wait,http,enter,duel} from './clients.mjs'
let keep
try{
 const {id}=await http(rooms+'?mode=3','POST')
 const a=await enter(3,id,'quay')
 const b=await enter(3,id,'basin')
 const pcId=(await http(pc,'POST')).id
 const host=await duel(pcId)
 await duel(pcId)
 const held=(await http(rooms+'?mode=1&private=1','POST')).id
 const sole=await enter(1,held,'west')
 assert.equal(sole.n,0)
 sole.ws.close()
 keep=setInterval(()=>{
  if(a.ws.readyState===1)a.send({type:'control',c:{yaw:0}})
  if(host.ws.readyState===1)host.send({kind:'input',x:0,z:0,down:false})
 },175)
 const t=Date.now()
 await wait(()=>a.g.players[1].bot&&host.state.bots[1],'silent peers becoming bots',15700)
 console.log('PASS silent sockets handed to bots in '+(Date.now()-t)+' ms')
 await wait(()=>a.g.time>0,'ferry departure',17300)
 assert.match((await enter(3,id,'harbour')).problem,/ferry/)
 const ret=await enter(3,id,'basin',b.pass)
 assert.equal(ret.n,1)
 await wait(()=>!a.g.players[1].bot,'return after ferry departure')
 console.log('PASS 25 second ferry, denied late join and original seat recovered')
 await delay(Math.max(0,31500-(Date.now()-t)))
 await wait(async()=>(await request(rooms+'?mode=1&room='+held)).status===404,'vacant match removed by alarm',10300)
 assert(a.g.time>4)
 console.log('PASS empty room expired and live room advanced over 30 s in Miniflare')
}finally{
 clearInterval(keep)
 for(const ws of pool)if(ws.readyState===1)ws.close()
 await delay(130)
 await mf.dispose()
}
