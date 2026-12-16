import {DurableObject} from 'cloudflare:workers'
import {rooms,slugs} from './tidemark-72/doors.mjs'
import {version} from './tidemark-72/wire.mjs'
import {summary,expiry,create,isDefault,restore,playing,occupied,disconnect,freeExpired,
        join,welcome,acceptInput,frame,snapshot,restart} from './matches.js'

export {RaceHub} from './race-hub.js'

const court='prism-court',tide='tidemark-72'
const siteOrigins=new Set(['https://heartbeatobservatory.com','https://www.heartbeatobservatory.com'])
const code=n=>Array.from(crypto.getRandomValues(new Uint8Array(n)),b=>'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'[b&31]).join('')
const valid=(mode,id)=>mode===-1?/^[A-HJ-NP-Z2-9]{5}$/.test(id):rooms[mode]===id||/^[A-HJ-NP-Z2-9]{8}$/.test(id)
const room=(env,mode,id)=>env.ROOM.getByName([mode===-1?court:tide,mode,id].join('/'))
const directory=env=>env.DIRECTORY.getByName('public-v1')

export default {
 async fetch(req,env){
  const {pathname,searchParams:q}=new URL(req.url)
  const origin=req.headers.get('Origin')
  const allowed=siteOrigins.has(origin)||(env.LOCAL_TEST==='1'&&/^http:\/\/127\.0\.0\.1:\d+$/.test(origin))
  const headers={'cache-control':'no-store','vary':'Origin'}
  if(allowed){
   headers['access-control-allow-origin']=origin
   headers['access-control-allow-methods']='GET, POST, OPTIONS'
  }
  const out=(status,data)=>Response.json(data,{status,headers})
  if(pathname==='/health'&&req.method==='GET')return out(200,{service:'heartbeat-rooms',version})
  if(!allowed)return out(403,{error:'Use the game page.'})
  if(req.method==='OPTIONS')return new Response(null,{status:204,headers})
  if(pathname==='/last-light/race'){
   if(req.method!=='GET'||req.headers.get('Upgrade')?.toLowerCase()!=='websocket')return out(426,{})
   return env.RACES.getByName('last-light-v1').fetch(req)
  }
  const parts=pathname.replace(/\/$/,'').split('/')
  const [,game,name,id]=parts
  if(game!==tide&&game!==court)return out(404,{})
  if(parts.length===3&&name==='rooms'){
   const raw=q.get('mode')??'-1'
   if(game===tide&&!/^(-1|[0-3])$/.test(raw))return out(400,{})
   const mode=game===court?-1:Number(raw)
   if(req.method==='POST'){
    if(game===tide&&mode<0)return out(400,{})
    for(let attempt=0;attempt<3;attempt++){
     const id=code(game===court?5:8)
     const info=await room(env,mode,id).allocate(mode,id,game===court||q.get('private')==='1')
     if(info)return out(201,info)
    }
    return out(503,{busy:true})
   }
   if(req.method!=='GET'||game===court)return out(405,{})
   if(q.has('room')){
    const key=q.get('room')
    if(mode<0||!valid(mode,key))return out(400,{})
    const desc=await room(env,mode,key).describe(mode,key)
    return desc?out(200,desc):out(404,{})
   }
   return out(200,{rooms:await directory(env).listRooms(mode),version})
  }
  if(parts.length!==4||req.method!=='GET')return out(404,{})
  const mode=game===court?-1:slugs.indexOf(name)
  if((game===court?name!=='duel':mode<0)||!valid(mode,id))return out(404,{})
  if(req.headers.get('Upgrade')?.toLowerCase()!=='websocket')return out(426,{})
  return room(env,mode,id).fetch(req)
 }
}

// This index receives only public summaries. Reading a list never wakes a game.
export class Directory extends DurableObject {
 constructor(ctx,env){
  super(ctx,env)
  this.ctx.blockConcurrencyWhile(async()=>{this.entries=await ctx.storage.list()})
 }
 async update(info,until){
  const k=info.mode+'/'+info.id
  if(!until){
   this.entries.delete(k)
   await this.ctx.storage.delete(k)
  }else{
   const row={info,until}
   this.entries.set(k,row)
   await this.ctx.storage.put(k,row)
   if(!await this.ctx.storage.getAlarm())await this.ctx.storage.setAlarm(Date.now()+180000)
  }
 }
 listRooms(mode){
  const rows=new Map(),now=Date.now()
  rooms.forEach((id,m)=>{if(mode===-1||m===mode)rows.set(m+'/'+id,summary({mode:m,id}))})
  for(const [k,{until,info}] of this.entries)if(until>now&&(mode===-1||info.mode===mode))rows.set(k,info)
  return Array.from(rows.values()).sort((a,b)=>a.mode-b.mode||b.people-a.people)
 }
 async alarm(){
  const old=[]
  for(const [k,row] of this.entries)if(row.until<=Date.now()){old.push(k);this.entries.delete(k)}
  for(let i=0;i<old.length;i+=120)await this.ctx.storage.delete(old.slice(i,i+120))
  if(this.entries.size)await this.ctx.storage.setAlarm(Date.now()+180000)
 }
}
const send=(ws,data)=>{
 if(ws?.readyState!==1)return
 try{ws.send(typeof data==='string'||ArrayBuffer.isView(data)?data:JSON.stringify(data))}
 catch{close(ws)}
}
function close(ws,code=1000){
 try{ws.close(code)}catch{}
}
function reject(ws,mode,why){
 send(ws,mode===-1?{kind:'end',reason:why}:{type:'notice',why})
 close(ws)
}

// A room is the sole writer for one match. Timers exist only during play and
// brief handshakes. Durable alarms handle vacant seats, lobbies and final scores.
export class Room extends DurableObject {
 constructor(ctx,env){
  super(ctx,env)
  this.links=new Map()
  this.hello=new Map()
  this.traffic=new WeakMap()
  this.timer=null
  this.clock=0
  this.saveAt=0
  this.publishAt=0
  this.nextAlarm=0
  this.announcements=Promise.resolve()
  this.ctx.blockConcurrencyWhile(async()=>{
   this.r=await ctx.storage.get('match')
   const r=this.r
   restore(r)
   for(const ws of ctx.getWebSockets()){
    const w=ws.deserializeAttachment()
    if(w&&r?.seats[w.n]?.connection===w.connection&&r.seats[w.n].live)this.links.set(w.n,ws)
    else close(ws)
   }
   if(!r)return
   // A runtime restart can shed connections. A hibernation preserves them.
   const now=Date.now()
   for(const a of occupied(r))if(!this.links.has(a.n))disconnect(r,a,now)
   this.maintenance(now)
   if(this.r)this.sync(now)
  })
 }
 announce(now,erase=false){
  const r=this.r
  if(!r||r.hidden)return this.announcements
  this.publishAt=now+90000
  const info=summary(r),until=erase?0:Math.min(expiry(r),now+180000)
  this.announcements=this.announcements.then(()=>directory(this.env).update(info,until))
    .catch(()=>{this.publishAt=0;console.warn('Room list update deferred')})
  this.ctx.waitUntil(this.announcements)
  return this.announcements
 }
 sync(now,publish=true){
  const r=this.r
  if(!r)return
  this.saveAt=now+30000
  this.ctx.waitUntil(this.ctx.storage.put('match',r))
  let alarm=expiry(r)
  for(const a of r.seats)if(a&&!a.live)alarm=Math.min(alarm,a.until)
  if(alarm!==this.nextAlarm){
   this.nextAlarm=alarm
   this.ctx.waitUntil(this.ctx.storage.setAlarm(alarm))
  }
  if(playing(r)){
   if(!this.timer){this.clock=now;this.timer=setInterval(()=>this.step(),32)}
  }else this.stopClock()
  if(publish)this.announce(now)
 }
 stopClock(){clearInterval(this.timer);this.timer=null}
 retire(now){
  this.stopClock()
  for(const ws of this.links.values())reject(ws,this.r.mode,'Match closed. Choose another room.')
  this.links.clear()
  for(const [ws,t] of this.hello){clearTimeout(t);close(ws)}
  this.hello.clear()
  this.announce(now,true)
  this.r=null
  this.ctx.waitUntil(this.ctx.storage.delete('match'))
  // A firing alarm is already consumed. Cancel only a future one.
  if(this.nextAlarm>now)this.ctx.waitUntil(this.ctx.storage.deleteAlarm())
  this.nextAlarm=0
 }
 maintenance(now){
  const r=this.r
  if(!r)return
  if(now>=expiry(r)){this.retire(now);return}
  if(freeExpired(r,now)){
   if(!r.seats.some(Boolean)&&r.started){this.retire(now);return}
   this.sync(now)
  }
 }
 alarm(){
  this.nextAlarm=0
  const now=Date.now()
  this.maintenance(now)
  if(this.r)this.sync(now)
 }
 async allocate(mode,id,hidden){
  const now=Date.now()
  this.maintenance(now)
  if(this.r)return null
  this.r=create({mode,id,hidden},now)
  const data=hidden?{id,mode}:summary(this.r)
  this.sync(now)
  await this.announcements
  return data
 }
 describe(mode,id){
  this.maintenance(Date.now())
  return this.r?summary(this.r):isDefault({id,mode})?summary({id,mode}):null
 }
 fetch(req){
  const now=Date.now()
  this.maintenance(now)
  const [,game,name,id]=new URL(req.url).pathname.split('/')
  const mode=game===court?-1:slugs.indexOf(name)
  if(!this.r&&isDefault({mode,id})){
   this.r=create({mode,id,hidden:false},now)
   this.sync(now,false)
  }
  const [client,ws]=Object.values(new WebSocketPair())
  this.ctx.acceptWebSocket(ws)
  if(!this.r)reject(ws,mode,mode===-1?'Court not found. Check the code or create another.':'Room expired. Choose another room.')
  else if(this.hello.size>=8)reject(ws,mode,'Room busy. Try again in a moment.')
  else this.hello.set(ws,setTimeout(()=>{this.hello.delete(ws);close(ws,1008)},7500))
  return new Response(null,{status:101,webSocket:client})
 }
 broadcast(){
  if(!this.links.size)return
  const data=snapshot(this.r)
  for(const ws of this.links.values())send(ws,data)
 }
 step(){
  const now=Date.now(),r=this.r
  if(!r||!playing(r)){this.stopClock();return}
  this.maintenance(now)
  if(!this.r)return
  // An interrupted phone can disappear without a WebSocket close frame.
  for(const a of occupied(r))if(now-Math.max(a.last,r.started)>12000){
   const ws=this.links.get(a.n)
   if(ws){this.drop(ws);close(ws,1001)}
  }
  if(!this.r||!playing(r))return
  if(now>=this.saveAt)this.sync(now,now>=this.publishAt)
  const before=r.locked,step=1000/30
  // Cap catch-up so one long stall cannot trigger a flood of frames.
  this.clock=Math.max(this.clock,now-4*step)
  if(now-this.clock<step)return
  while(now-this.clock>=step&&!r.finished){frame(r,now);this.clock+=step}
  if(r.finished||before!==r.locked)this.sync(now)
  if(r.g?.boarding>0&&now-this.lastFerry<160)return
  this.lastFerry=now
  this.broadcast()
 }
 webSocketMessage(ws,text){
  if(typeof text!=='string'||text.length>2048){close(ws,1009);return}
  const now=Date.now()
  let rate=this.traffic.get(ws)
  if(!rate||now-rate.t>=1000){rate={t:now,n:0};this.traffic.set(ws,rate)}
  if(++rate.n>100){close(ws,1008);return}
  let d
  try{d=JSON.parse(text)}catch{close(ws,1007);return}
  if(!d||typeof d!=='object')return
  const r=this.r
  if(!r){close(ws);return}
  if(this.hello.has(ws)){
   clearTimeout(this.hello.get(ws));this.hello.delete(ws)
   this.maintenance(now)
   if(!this.r){close(ws);return}
   const a=join(r,d,now)
   if(typeof a==='string'){reject(ws,r.mode,a);return}
   const old=this.links.get(a.n)
   if(old)reject(old,r.mode,'This seat reopened in another tab.')
   a.connection=crypto.randomUUID()
   ws.serializeAttachment({n:a.n,connection:a.connection})
   this.links.set(a.n,ws)
   send(ws,welcome(r,a))
   this.broadcast()
   this.sync(now)
   return
  }
  const n=ws.deserializeAttachment()?.n
  if(this.links.get(n)!==ws)return
  const a=r.seats[n],kind=r.s?d.kind:d.type
  if(kind==='leave'){this.drop(ws,true);close(ws);return}
  if(kind==='again'&&r.finished){a.ready=true;this.rematch(now);return}
  if(!r.finished)acceptInput(r,a,d,now)
 }
 rematch(now){
  if(restart(this.r,now)&&this.r.g)for(const ws of this.links.values())send(ws,{type:'reset'})
  this.broadcast()
  this.sync(now)
 }
 drop(ws,leave=false){
  clearTimeout(this.hello.get(ws));this.hello.delete(ws)
  const r=this.r,n=ws.deserializeAttachment()?.n
  if(!r||this.links.get(n)!==ws)return
  this.links.delete(n)
  const now=Date.now()
  disconnect(r,r.seats[n],now,leave)
  if(!r.seats.some(Boolean)){this.retire(now);return}
  if(r.finished)this.rematch(now)
  else{this.broadcast();this.sync(now)}
 }
 webSocketClose(ws){this.drop(ws);close(ws)}
 webSocketError(ws){this.drop(ws);close(ws)}
}
