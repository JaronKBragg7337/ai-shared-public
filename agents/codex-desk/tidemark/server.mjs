// A loopback test host for Tidemark 72. One authoritative game clock per room.
import {createServer} from 'node:http'
import {readFile} from 'node:fs/promises'
import {extname,resolve} from 'node:path'
import {fileURLToPath} from 'node:url'
import {randomUUID,randomInt} from 'node:crypto'
import {WebSocketServer} from 'ws'
import {makeMap,preloadPaths,tick,fresh,input,blank,human,loadout,spawn,DT,modes} from './public/rules.mjs'
import {pack,version} from './public/wire.mjs'
import {rooms as defaults,codeOK,slugs,sides,stops,flags,playable} from './public/doors.mjs'
const types={'.html':'text/html; charset=utf-8','.js':'text/javascript','.mjs':'text/javascript','.txt':'text/plain; charset=utf-8','.hdr':'application/octet-stream','.webp':'image/webp','.woff2':'font/woff2','.css':'text/css'}
const code=()=>Array.from({length:6},()=>'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'[randomInt(32)]).join('')
const send=(c,data)=>{if(c.readyState===1)c.send(JSON.stringify(data))}
function packet(r,c){const a=pack(r.g);if(c)c.send(a);else for(let seat of r.seats)if(seat?.ws?.readyState===1&&seat.ws.bufferedAmount<8192)seat.ws.send(a)}
const label=(mode,id)=>slugs[mode]+'/'+id
export function host({base='/games/tidemark-72/',allow=process.env.SITE_ORIGIN||'',capacity=36}={}){
 const rooms=new Map()
 for(let m=1;m<playable;m++)preloadPaths(makeMap(m))
 const permitted=(origin,host)=>!origin||(allow?allow.split(',').map(x=>x.trim()).includes(origin):origin==='http://'+host||origin==='https://'+host)
 function summary(r,mode=r.mode,id=r.id){
  const seats=(r?.seats||[]).filter(Boolean),live=seats.filter(a=>a.ws),state=r?.g
  const counts=[0,1].map(s=>seats.filter(a=>a.n%2===s).length)
  return {id,mode,people:live.length,capacity:modes[mode].n,taken:seats.length,counts,age:Math.floor(state?.time||0),end:!!state?.end,closed:mode===3&&!!r?.locked}
 }
 function list(mode){
  const all=[]
  for(let i=0;i<playable;i++){
   if(mode!==-1&&mode!==i)continue
   const id=defaults[i];all.push(summary(rooms.get(label(i,id)),i,id))
   for(const r of rooms.values())if(r.mode===i&&r.id!==id&&!r.private)all.push(summary(r))
  }
  return all
 }
 function makeRoom(mode,id,hidden=false){
  if(rooms.size>=capacity)return null
  const r={mode,id,private:hidden,started:Date.now(),g:fresh(mode,{},[]),seats:Array(modes[mode].n).fill(null),locked:false,until:Date.now()+75000,finished:0}
  rooms.set(label(mode,id),r);return r
 }
 function retire(r,why){
  for(const s of r.seats)if(s?.ws){
   send(s.ws,{type:'notice',why});s.ws.close(1000,'Room closed')
  }
  rooms.delete(label(r.mode,r.id))
 }
 const srv=createServer(async(req,res)=>{
  function out(status,data){res.writeHead(status,{'Content-Type':'application/json','Cache-Control':'no-store'});res.end(JSON.stringify(data))}
  let url
  try{url=new URL(req.url,'http://local')}catch{return out(400,{})}
  const path=url.pathname
  if(!permitted(req.headers.origin,req.headers.host))return out(403,{})
  if(req.headers.origin){res.setHeader('Access-Control-Allow-Origin',req.headers.origin);res.setHeader('Vary','Origin')}
  if(path==='/'||path===base.slice(0,-1)){res.writeHead(302,{location:base});res.end();return}
  if(path===base+'rooms'){
   const mode=Number(url.searchParams.get('mode')??-1)
   if(!Number.isInteger(mode)||mode<-1||mode>=playable)return out(400,{})
   if(req.method==='POST'){
    if(mode<0)return out(400,{})
    let id=code();while(rooms.has(label(mode,id)))id=code()
    const r=makeRoom(mode,id,url.searchParams.get('private')==='1')
    return r?out(201,summary(r)):out(503,{busy:true})
   }
   const id=url.searchParams.get('room')
   if(id&&codeOK(id)&&mode>=0)return out(200,summary(rooms.get(label(mode,id)),mode,id))
   return out(200,{rooms:list(mode),version})
  }
  if(!path.startsWith(base))return out(404,{})
  let file=path.slice(base.length)||'index.html'
  if(/^(?:play|solo|west|east|s)(?:\/[a-zA-Z0-9_-]+)*\/?$/.test(file))file='index.html'
  if(!/^(?:assets\/)?[a-zA-Z0-9_.-]+$/.test(file)||!types[extname(file)]||file.startsWith('preview.'))return out(404,{})
  try{
   const body=await readFile(new URL('./public/'+file,import.meta.url))
   res.writeHead(200,{'Content-Type':types[extname(file)],'Cache-Control':file.startsWith('assets/')?'public, max-age=86400':'no-cache'});res.end(body)
  }catch{out(404,{})}
 })
 const wss=new WebSocketServer({noServer:true,maxPayload:2048,perMessageDeflate:false})
 srv.on('upgrade',(req,socket,head)=>{
  if(req.url!==base+'match'||!permitted(req.headers.origin,req.headers.host)||wss.clients.size>=240){socket.destroy();return}
  wss.handleUpgrade(req,socket,head,c=>wss.emit('connection',c))
 })
 function release(r,seat){
  if(r.seats[seat.n]!==seat)return
  const p=r.g.players[seat.n]
  if(r.mode===3&&r.locked){p.out=true;p.hp=0}
  else p.bot=true
  seat.ws=null;r.seats[seat.n]=null
 }
 function enter(c,d){
  const {mode,room:id,side}=d
  if(!Number.isInteger(mode)||mode<0||mode>=playable||!codeOK(id)||!(mode===3?stops:sides).includes(side)||d.version!==version)return 'Choose a valid room and entrance.'
  const r=rooms.get(label(mode,id))||makeRoom(mode,id)
  if(!r)return 'All rooms are busy. Try again shortly.'
  let seat=d.pass&&r.seats.find(a=>a&&a.pass===d.pass)
  if(!seat){
   if(r.g.end)return 'This match is over. Choose another room.'
   if(r.locked&&mode===3)return 'The ferry has left. Choose another room.'
   const n=r.seats.findIndex((a,i)=>!a&&(mode===3||i%2===sides.indexOf(side)))
   if(n<0)return 'This side is full. Choose a different entrance.'
   const kit=loadout(d.kit)
   if(mode===3)kit.stop=stops.indexOf(side)
   if(mode===2&&flags.includes(d.flag))kit.base=flags.indexOf(d.flag)
   seat={n,pass:randomUUID(),ws:null,kit,ready:false,flag:flags.indexOf(d.flag)}
   r.seats[n]=seat
   const p=r.g.players[n];human(r.g,n,kit)
   if(mode===3||r.g.time<12||p.hp<=0){spawn(r.g,p)}
   else{p.hp=0;p.until=r.g.time+1.6;p.riding=null}
  }
  if(seat.ws&&seat.ws!==c){send(seat.ws,{type:'notice',why:'This seat reopened in another tab.'});seat.ws.close()}
  c.r=r;c.seat=seat;seat.ws=c;seat.last=Date.now();seat.missed=0;seat.pending=[];seat.controls={...blank(),yaw:r.g.players[seat.n].yaw}
  if(mode===3&&!r.locked){r.departAt=r.departAt||Date.now()+25000;r.g.boarding=Math.max(0,(r.departAt-Date.now())/1000)}
  r.g.players[seat.n].bot=false;delete r.g.players[seat.n].ai
  send(c,{type:'joined',n:seat.n,id,mode,pass:seat.pass,version})
  packet(r,c)
 }
 function rematch(r){
  const n=r.seats.filter(s=>s?.ws)
  if(!n.length||n.some(s=>!s.ready))return
  r.g=fresh(r.mode,Object.fromEntries(n.map(s=>[s.n,s.kit])),n.map(s=>s.n))
  r.started=Date.now();r.finished=0;r.locked=false
  if(r.mode===3){r.departAt=Date.now()+25000;r.g.boarding=25}
  for(const seat of n){
   seat.ready=false;seat.controls={...blank(),yaw:r.g.players[seat.n].yaw};seat.pending=[]
   send(seat.ws,{type:'reset'})
  }
  packet(r)
 }
 wss.on('connection',c=>{
  c.alive=true;c.on('pong',()=>{c.alive=true});c.on('error',()=>{})
  let count=0,ts=Date.now()
  c.on('message',(buf,binary)=>{
   if(binary)return
   let d
   try{d=JSON.parse(buf)}catch{return}
   if(!d||typeof d!=='object')return
   const now=Date.now()
   if(now-ts>1000){ts=now;count=0}
   if(++count>90)return
   if(!c.r){
    if(d.type!=='join')return
    const why=enter(c,d)
    if(why){send(c,{type:'notice',why});c.close()}
    return
   }
   const {r,seat:s}=c
   if(s.ws!==c)return
   if(d.type==='leave'){release(r,s);c.close();return}
   if(d.type==='again'&&r.g.end){s.ready=true;rematch(r);return}
   if(d.type==='control'&&d.c&&typeof d.c==='object'){
    const a=input(d.c);s.last=now
    if((a.dash||a.skill||a.use||a.tone)&&s.pending.length<4)s.pending.push(a)
    s.controls={...a,dash:0,skill:0,use:0,tone:0}
   }
  })
  c.on('close',()=>{
   const {r,seat:s}=c
   if(!r||s?.ws!==c)return
   s.ws=null;s.missed=Date.now();s.pending=[];s.ready=false
   if(r.mode!==3)r.g.players[s.n].bot=true
   if(!r.seats.some(a=>a?.ws))r.until=Date.now()+31000
  })
 })
 let prev=performance.now(),lag=0
 const timer=setInterval(()=>{
  const clock=performance.now(),now=Date.now()
  lag+=Math.min(.16,(clock-prev)*.001);prev=clock
  while(lag>=DT){
   lag-=DT
   for(const r of rooms.values()){
    for(const s of r.seats)if(s&&!s.ws&&now-s.missed>30000)release(r,s)
    const active=r.seats.filter(s=>s?.ws)
    if(!active.length&&now>r.until||now-r.started>35*60000||r.finished&&now-r.finished>150000){retire(r,'Room closed. Choose another.');continue}
    if(!active.length||r.g.end)continue
    if(r.mode===3&&!r.locked){
     r.g.boarding=Math.max(0,(r.departAt-now)/1000)
     if(r.g.boarding>0){if(now-(r.lastBoard||0)>=165){packet(r);r.lastBoard=now}continue}
     r.locked=true
    }
    const controls={}
    for(const s of active){
     const p=r.g.players[s.n]
     controls[s.n]=now-s.last>700?{...blank(),yaw:p.yaw,pitch:p.pitch}:s.pending.shift()||s.controls
    }
    tick(r.g,controls)
    if(r.g.end)r.finished=now
    packet(r)
   }
  }
 },8)
 const pulse=setInterval(()=>{
  for(const c of wss.clients){
   if(!c.alive||!c.r)c.terminate()
   else if(c.readyState===1){c.alive=false;c.ping()}
  }
 },12000)
 return {srv,rooms,close(){
  clearInterval(timer);clearInterval(pulse)
  for(let c of wss.clients)c.terminate()
  wss.close();srv.close();srv.closeAllConnections()
 }}
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const server=host()
 server.srv.listen(Number(process.env.PORT||8724),process.env.HOST_BIND||'127.0.0.1',()=>console.log('Tidemark local match service on port '+server.srv.address().port))
}
