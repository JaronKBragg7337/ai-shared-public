// Match state contains no sockets. The same rules run in the practice game.
import * as tide from './tidemark-72/rules.mjs'
import * as court from './prism-court/rules.mjs'
import {pack,version} from './tidemark-72/wire.mjs'
import {rooms,sides,stops,flags} from './tidemark-72/doors.mjs'

export const reserve=30000
export const occupied=r=>r.seats.filter(a=>a?.live)
export const playing=r=>r.started&&!r.finished&&r.seats.some(a=>a?.live)
export const isDefault=({id,mode})=>rooms[mode]===id
export function summary({id,mode,seats=[],g,locked}){
 const taken=seats.filter(Boolean)
 return {id,mode,people:taken.filter(a=>a.live).length,capacity:tide.modes[mode].n,
  taken:taken.length,counts:[0,1].map(i=>taken.filter(s=>s.n%2===i).length),
  age:Math.floor(g?.time||0),end:!!g?.end,closed:!!locked}
}
export function create({id,mode,hidden},now){
 // mode -1 is a two-person court. Build the larger maps only on the first join.
 return {id,mode,hidden,created:now,started:0,finished:0,locked:false,departAt:0,
  seats:Array(mode===-1?2:tide.modes[mode].n).fill(null),
  s:mode===-1?court.fresh(2.75):null,g:null,emptyUntil:now+75000}
}
export function restore(r){
 // The collision map is derived, deliberately non-enumerable and never stored.
 if(r?.g&&!r.g.map)Object.defineProperty(r.g,'map',{value:tide.makeMap(r.mode)})
}
export function expiry(r){
 let end=r.started?r.started+(r.mode===-1?45:35)*60000:r.created+300000
 if(r.finished)end=Math.min(end,r.finished+150000)
 if(!occupied(r).length)end=Math.min(end,r.emptyUntil)
 return end
}
export function release(r,a){
 if(r.g){
  const p=r.g.players[a.n]
  p.bot=true
  if(r.locked){p.out=true;p.hp=0}
 }
 r.seats[a.n]=null
}
export function disconnect(r,a,now,leave=false){
 a.live=false;a.until=now+reserve;a.ready=false;a.queue=[]
 if(r.g)r.g.players[a.n].bot=true
 if(r.s)Object.assign(r.s.p[a.n],{down:false,charge:0})
 if(leave)release(r,a)
 if(!occupied(r).length)r.emptyUntil=now+reserve+1000
}
export function freeExpired(r,now){
 let changed=false
 for(const a of r.seats)if(a&&!a.live&&now>=a.until){release(r,a);changed=true}
 return changed
}
function controls(r,a,now){
 a.last=now;a.queue=[];a.ready=false
 a.input=r.s?court.empty():{...tide.blank(),yaw:r.g.players[a.n].yaw,pitch:r.g.players[a.n].pitch}
}
export function join(r,d,now){
 const courtGame=r.mode===-1
 if(courtGame){
  if(d.kind!=='join'||d.code!==r.id)return 'Check the five characters on the court.'
 }else if(d.type!=='join'||d.mode!==r.mode||d.room!==r.id||d.version!==version||
     !(r.mode===3?stops:sides).includes(d.side))return 'Choose a valid entrance or reload the game.'
 const pass=courtGame?d.resume:d.pass
 let a=pass&&r.seats.find(s=>s&&s.pass===pass)
 if(!a){
  if(pass)return 'Your saved seat has expired. Join again to choose a new one.'
  if(r.finished)return 'This match is over. Choose another room.'
  if(r.locked||(r.mode===3&&r.departAt&&r.departAt<=now))return 'The ferry has left. Choose another room.'
  const n=r.seats.findIndex((s,i)=>!s&&(courtGame||r.mode===3||i%2===sides.indexOf(d.side)))
  if(n<0)return courtGame?'Both spots are taken. Start a new court.':'This side is full. Choose another entrance.'
  a={n,pass:crypto.randomUUID()}
  if(!courtGame){
   const g=r.g??=tide.fresh(r.mode,{},[])
   const kit=a.kit=tide.loadout(d.kit||{})
   if(r.mode===3)kit.stop=stops.indexOf(d.side)
   if(r.mode===2&&flags.includes(d.flag))kit.base=flags.indexOf(d.flag)
   const p=g.players[n]
   tide.human(g,n,kit)
   if(r.mode===3||g.time<12||p.hp<=0)tide.spawn(g,p)
   else{p.hp=0;p.until=g.time+1.6;p.riding=null}
  }
  r.seats[n]=a
 }
 a.live=true;a.until=0
 controls(r,a,now)
 if(courtGame){
  Object.assign(r.s.p[a.n],{down:false,charge:0})
  if(r.seats.every(s=>s?.live))r.started||=now
 }else{
  r.started||=now
  const p=r.g.players[a.n]
  p.bot=false;delete p.ai
  if(r.mode===3&&!r.locked){
   r.departAt||=now+25000;r.g.boarding=Math.max(0,(r.departAt-now)/1000)
  }
 }
 return a
}
export function welcome(r,a){
 return r.s?{kind:'welcome',code:r.id,side:a.n,resume:a.pass}:
  {type:'joined',mode:r.mode,id:r.id,n:a.n,pass:a.pass,version}
}
export function snapshot(r){
 if(!r.s)return pack(r.g)
 const online=r.seats.map(a=>!!a?.live)
 return JSON.stringify({kind:'state',s:r.s,online,rematch:r.seats.map(a=>!!a?.ready),
  started:!!r.started,bots:online.map(live=>!!r.started&&!live)})
}
export function acceptInput(r,a,d,now){
 if(r.s){
  if(d.kind==='cancel'){
   a.input=court.empty();a.queue=[]
   Object.assign(r.s.p[a.n],{down:false,charge:0})
  }else if(d.kind==='input'&&r.started){
   const input=court.input(d),tail=a.queue.at(-1)
   if(tail&&tail.down===input.down)Object.assign(tail,input)
   else if(a.queue.length<6)a.queue.push(input)
   a.last=now
  }
 }else if(d.type==='control'&&d.c&&typeof d.c==='object'){
  const c=tide.input(d.c)
  if((c.dash||c.skill||c.use||c.tone)&&a.queue.length<4)a.queue.push(c)
  a.input={...c,dash:0,skill:0,use:0,tone:0};a.last=now
 }
}
export function restart(r,now){
 const live=occupied(r)
 if(!r.finished||!live.length||live.some(a=>!a.ready))return false
 if(r.s)r.s=court.fresh(2.6)
 else{
  const chosen=r.seats.filter(Boolean)
  r.g=tide.fresh(r.mode,Object.fromEntries(chosen.map(a=>[a.n,a.kit])),live.map(a=>a.n))
  if(r.mode===3){r.departAt=now+25000;r.g.boarding=25}
 }
 r.started=now;r.finished=0;r.locked=false
 for(const a of live)controls(r,a,now)
 return true
}
// Broadcast up to 30 frames a second. The court still takes three 1/90 s steps.
export function frame(r,now){
 if(r.s){
  for(let i=0;i<3&&r.s.win===-1;i++){
   court.tick(r.s,r.seats.map((a,n)=>{
    if(!a?.live)return court.brain(r.s,n)
    if(now-a.last>1500){
     Object.assign(r.s.p[n],{down:false,charge:0})
     a.input=court.empty();a.queue=[]
    }
    if(a.queue.length)a.input=a.queue.shift()
    return a.input
   }))
  }
  if(r.s.win>=0)r.finished=now
  return
 }
 if(r.mode===3&&!r.locked){
  r.g.boarding=Math.max(0,(r.departAt-now)/1000)
  if(r.g.boarding>0)return
  r.locked=true
 }
 const input={}
 for(const a of occupied(r)){
  const p=r.g.players[a.n]
  input[a.n]=now-a.last>700?{...tide.blank(),yaw:p.yaw,pitch:p.pitch}:a.queue.shift()||a.input
 }
 tide.tick(r.g,input)
 if(r.g.end)r.finished=now
}
