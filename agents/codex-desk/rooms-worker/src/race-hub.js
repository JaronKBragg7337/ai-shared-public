// Two independent fields, one admission counter, matching race-team/server.mjs.
// The same authoritative simulation, road sampling and wire encoder run on both hosts.
import {DurableObject} from 'cloudflare:workers'
import {race,tick,order,names} from './last-light/race.mjs'
import {createRoad} from './last-light/road.mjs'
import {encode} from './last-light/wire.mjs'
import {circuits,validTrack} from './last-light/events.mjs'
import cars from './last-light/cars.json'
import oval from './last-light/tracks/oval.json'
import eight from './last-light/tracks/eight.json'

const roads={oval:createRoad(oval),eight:createRoad(eight)}
const stepMs=1000/60, grace=30000
const encoder=new TextEncoder()
const close=(ws,code=1000)=>{try{ws.close(code)}catch{}}
const remove=(field,i)=>{
 field.seats.delete(i)
 delete field.inputs[i]
}
function fresh(track,now){
 const road=roads[track]
 return {track,road,world:race(road,cars[0],circuits[track].laps),
  seats:new Map(),inputs:{},then:now,acc:0,ticks:0}
}
const audience=field=>[...field.seats.values()].filter(s=>s.ws).map(s=>[s.i,s.name])
const snapshot=field=>encode(field.world,audience(field))

export class RaceHub extends DurableObject {
 constructor(ctx,env){
  super(ctx,env)
  this.fields=new Map()
  this.clients=new Map()
  this.clock=null
  // No stale sockets after an isolate replacement. The client continues offline.
  for(const ws of ctx.getWebSockets())close(ws,1012)
 }
 fetch(req){
  const ip=req.headers.get('CF-Connecting-IP')||'unknown'
  let count=0
  for(const p of this.clients.values())if(p.ip===ip)count++
  if(count>=4||this.clients.size>=32)return new Response('Busy',{status:429})
  const pair=new WebSocketPair(),ws=pair[1],now=Date.now()
  this.ctx.acceptWebSocket(ws)
  this.clients.set(ws,{ip,at:now,seen:now,frames:0,since:now,seat:null,field:null})
  if(this.clock===null)this.clock=setInterval(()=>this.advance(),16)
  return new Response(null,{status:101,webSocket:pair[0]})
 }
 tidy(now){
  for(const [id,f] of this.fields){
   for(const [i,s] of f.seats)if(!s.ws&&(now>=s.until||f.world.finish[i]))remove(f,i)
   if(!f.seats.size)this.fields.delete(id)
  }
  if(!this.clients.size&&!this.fields.size&&this.clock!==null){
   clearInterval(this.clock);this.clock=null
  }
 }
 detach(ws,release=false){
  const peer=this.clients.get(ws)
  if(!peer)return
  this.clients.delete(ws)
  const {field,seat}=peer
  if(seat?.ws===ws){
   // The driver AI takes over on the very next physics tick. Never hold the last input.
   delete field.inputs[seat.i]
   seat.ws=null
   if(release||field.world.finish[seat.i])remove(field,seat.i)
   else seat.until=Date.now()+grace
  }
  this.tidy(Date.now())
 }
 end(ws,code=1000,release=false){
  this.detach(ws,release)
  close(ws,code)
 }
 deliver(ws,body){
  try{ws.send(body);return true}catch{this.end(ws,1011);return false}
 }
 join(ws,p,m,now){
  if(m.type!=='join'||!validTrack(m.track)||
    (m.resume!==undefined&&(typeof m.resume!=='string'||!/^[0-9a-f-]{36}$/.test(m.resume)))){
   this.end(ws,1008,true);return
  }
  this.tidy(now)
  const f=this.fields.get(m.track)||fresh(m.track,now)
  this.fields.set(m.track,f)
  let seat=m.resume&&[...f.seats.values()].find(s=>s.id===m.resume&&!f.world.finish[s.i])
  if(!seat){
   const i=f.world.cars.findIndex(c=>!f.seats.has(c.i)&&!f.world.finish[c.i])
   if(i<0){this.deliver(ws,'{"full":true}');this.end(ws,1000,true);return}
   seat={i,name:names[i]+' '+(10+Math.floor(Math.random()*90)),lastReset:null}
   f.seats.set(i,seat)
  }
  // Reconnecting just before the old close event must not detach the new driver.
  const old=seat.ws
  seat.ws=ws;seat.id=crypto.randomUUID();seat.until=0
  p.field=f;p.seat=seat
  delete f.inputs[seat.i]
  if(old&&old!==ws)this.end(old,1000)
  if(this.deliver(ws,JSON.stringify({seat:seat.i,name:seat.name,track:m.track,resume:seat.id}))){
   this.deliver(ws,snapshot(f))
  }
 }
 webSocketMessage(ws,text){
  const p=this.clients.get(ws),now=Date.now()
  if(!p){close(ws,1008);return}
  if(now-p.since>=1000){p.frames=0;p.since=now}
  if(typeof text!=='string'||text.length>512||encoder.encode(text).length>512||++p.frames>100){
   this.end(ws,1008,true);return
  }
  let m
  try{m=JSON.parse(text)}catch{this.end(ws,1008,true);return}
  if(!m||typeof m!=='object'||Array.isArray(m)){this.end(ws,1008,true);return}
  if(now-p.seen>(p.seat?6500:5000)){this.end(ws,1008);return}
  p.seen=now
  if(!p.seat){this.join(ws,p,m,now);return}
  const {seat:s,field:f}=p
  if(s.ws!==ws){this.end(ws,1008);return}
  if(m.type==='ping')return
  if(m.type==='leave'){this.end(ws,1000,true);return}
  if(m.type==='input'&&[0,1].includes(m.gas)&&[0,1].includes(m.brake)&&
     [-1,0,1].includes(m.steer)&&typeof m.assist==='boolean'){
   f.inputs[s.i]={gas:m.gas,brake:m.brake,steer:m.steer,assist:m.assist}
   return
  }
  if(m.type==='pit'&&Number.isInteger(m.value)&&m.value>=-1&&m.value<=3){
   order(f.world,f.road,s.i,'pit',m.value);return
  }
  if(m.type==='reset'){
   if(s.lastReset===null||now-s.lastReset>=1500){
    s.lastReset=now
    order(f.world,f.road,s.i,'reset',m.value)
   }
   return
  }
  this.end(ws,1008,true)
 }
 advance(){
  const now=Date.now()
  for(const [ws,p] of this.clients)if(now-p.seen>(p.seat?6500:5000))this.end(ws,1001)
  this.tidy(now)
  for(const f of this.fields.values()){
   const present=audience(f)
   // Freeze an empty field briefly for the last tab's reload. No broadcasts to absent peers.
   if(!present.length){f.then=now;continue}
   f.acc+=Math.max(0,Math.min(250,now-f.then));f.then=now
   let due=false
   while(f.acc>=stepMs){
    tick(f.world,f.road,f.inputs)
    f.acc-=stepMs
    if(++f.ticks%4===0)due=true
   }
   if(!due)continue
   const state=encode(f.world,present)
   for(const s of f.seats.values()){
    if(s.ws&&!(s.ws.bufferedAmount>=32768))this.deliver(s.ws,state)
   }
  }
 }
 webSocketClose(ws){this.end(ws)}
 webSocketError(ws){this.end(ws,1011)}
}
