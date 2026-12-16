import assert from 'node:assert/strict'
import {setTimeout as delay} from 'node:timers/promises'
import {start,origin} from './worker.mjs'
const {mf,url,request}=await start()
const path='/last-light/race',pool=[]
async function until(ok,label,ms=4500){
 const t=Date.now()
 while(!ok()){
  if(Date.now()-t>ms)throw Error('Timed out '+label)
  await delay(15)
 }
}
async function enter(track='oval',resume=undefined,group=1,rejected=false){
 const res=await mf.dispatchFetch(url+path,{headers:{
  Origin:origin,Upgrade:'websocket','CF-Connecting-IP':'192.0.2.'+group}})
 if(rejected){assert.equal(res.status,429);return}
 assert.equal(res.status,101,'expected accepted socket for group '+group)
 const ws=res.webSocket,p={ws,frames:0,send:m=>ws.send(JSON.stringify(m))}
 pool.push(p)
 ws.accept()
 ws.addEventListener('message',ev=>{
  const m=JSON.parse(ev.data)
  if(m.full){p.full=true;return}
  if(m.seat!==undefined){p.welcome=m;return}
  p.state=m;p.frames++
  if(m.resume||m.seats.some(s=>s.length!==2))p.privateLeak=true
 })
 ws.addEventListener('close',()=>{p.closed=true;clearInterval(p.timer)})
 ws.addEventListener('error',()=>{p.error=true})
 p.send({type:'join',track,resume})
 await until(()=>p.state||p.full||p.closed,'join')
 if(p.state)p.timer=setInterval(()=>{try{p.send({type:'ping'})}catch{}},1100)
 return p
}
const leave=async p=>{
 if(!p.closed){p.send({type:'leave'});await until(()=>p.closed,'release')}
}
try{
 assert.equal((await request(path)).status,426)
 assert.equal((await request(path,'GET','https://invalid.example')).status,403)
 assert.equal((await request(path+'/extra')).status,404)
 const wrong=await enter('missing')
 assert(wrong.closed&&!wrong.welcome)
 const a=await enter()
 assert.equal(a.welcome.seat,0)
 assert.equal(a.state.cars.length,8)
 assert.equal(a.state.laps,3)
 a.send({type:'input',gas:1,brake:0,steer:0,assist:true})
 await until(()=>a.state.cars[0][4]>5,'accelerating')
 const t=a.state.time
 const b=await enter()
 assert.equal(b.welcome.seat,1)
 assert(b.state.time>=t)
 b.send({type:'pit',value:2})
 await until(()=>a.state.cars[1][25]===2&&a.state.seats.length===2,'shared pit plan')
 const eight=await enter('eight')
 assert.equal(eight.welcome.seat,0);assert.equal(eight.state.laps,2)
 assert.equal(eight.state.seats.length,1)
 assert.notEqual(eight.state.cars[1][25],2)
 console.log('PASS two separate tracks, mid-race join, shared pit plan and eight cars')
 const replace=await enter('oval',b.welcome.resume)
 assert(replace.welcome.seat===1&&replace.welcome.name===b.welcome.name)
 await until(()=>b.closed,'old connection closes')
 const other=await enter()
 assert.equal(other.welcome.seat,2)
 await enter('oval',undefined,1,true)
 console.log('PASS existing socket replaced without losing control, per-IP cap across circuits')
 await leave(other)
 const first=replace.state.cars[1][0]
 replace.send({type:'input',gas:0,brake:1,steer:0,assist:true})
 await delay(120)
 replace.ws.close(1000,'reload')
 await until(()=>a.state.seats.length===1,'driver disconnect')
 await until(()=>a.state.cars[1][0]>first+2,'bot driving')
 const tmp=await enter()
 assert.equal(tmp.welcome.seat,2)
 const back=await enter('oval',replace.welcome.resume)
 assert(back.welcome.seat===1&&back.welcome.name===replace.welcome.name)
 assert(back.state.cars[1][0]>first)
 assert.equal(back.state.cars[1][25],2)
 console.log('PASS NPC progress, reserved seat skipped, original driver recovered the same car')
 await leave(eight)
 await leave(back)
 const fresh=await enter()
 assert.equal(fresh.welcome.seat,1)
 const others=[]
 for(let i=0;i<5;i++)others.push(await enter('oval',undefined,2+Math.floor(i/3)))
 await until(()=>a.state.seats.length===8,'full room')
 const full=await enter('oval',undefined,4)
 assert(full.full&&!full.welcome)
 await leave(others[1])
 const late=await enter('oval',undefined,4)
 assert.equal(late.welcome.seat,others[1].welcome.seat)
 assert(late.state.time>t)
 console.log('PASS eight live drivers, ninth refused, explicit leave freed the expected seat')
 const f=a.frames,at=Date.now()
 await delay(2000)
 console.log('Observed snapshots per second',((a.frames-f)*1000/(Date.now()-at)).toFixed(1))
 assert(a.frames-f>=18)
 assert(pool.every(p=>!p.privateLeak))
 for(const p of pool)await leave(p)
 const solo=await enter()
 assert.equal(solo.welcome.seat,0)
 assert(solo.state.time<.5)
 await until(()=>solo.state.time>.5,'new race')
 const saved=solo.state.time
 solo.ws.close(1000,'reload')
 await delay(180)
 const again=await enter('oval',solo.welcome.resume)
 assert(again.welcome.name===solo.welcome.name&&again.state.time>=saved)
 again.send({type:'input',gas:2,brake:0,steer:0,assist:true})
 await until(()=>again.closed,'invalid input rejected')
 console.log('PASS last-tab return, clean field reset and invalid control refusal')
}finally{
 for(const p of pool){clearInterval(p.timer);try{p.ws.close()}catch{}}
 await mf.dispose()
}
