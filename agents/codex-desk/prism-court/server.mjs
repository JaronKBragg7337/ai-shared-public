// Optional host. Serves only public/ and runs each duel on a fixed clock.
import {createServer} from 'node:http'
import {readFile} from 'node:fs/promises'
import {fileURLToPath} from 'node:url'
import {resolve,extname} from 'node:path'
import {randomInt,randomUUID} from 'node:crypto'
import {WebSocketServer} from 'ws'
import {tick,fresh,input,empty,DT} from './public/rules.mjs'
const types={'.html':'text/html; charset=utf-8','.mjs':'text/javascript','.js':'text/javascript','.css':'text/css','.hdr':'application/octet-stream','.webp':'image/webp','.woff2':'font/woff2','.txt':'text/plain; charset=utf-8'}
export function host({base='/games/prism-court/',allow=process.env.SITE_ORIGIN||''}={}){
 const rooms=new Map()
 const srv=createServer(async(req,res)=>{
  let path=new URL(req.url,'http://local').pathname
  if(path==='/'||path===base.slice(0,-1)){res.writeHead(302,{location:base});res.end();return}
  if(!path.startsWith(base)){res.writeHead(404);res.end();return}
  const file=path.slice(base.length)||'index.html'
  if(!/^([a-z0-9_-]+\/)?[a-z0-9_.-]+$/i.test(file)||!types[extname(file)]){res.writeHead(404);res.end();return}
  try{
   const data=await readFile(new URL('./public/'+file,import.meta.url))
   res.writeHead(200,{'Content-Type':types[extname(file)],'Cache-Control':file.startsWith('assets/')?'public, max-age=3600':'no-cache','X-Content-Type-Options':'nosniff'});res.end(data)
  }catch{res.writeHead(404);res.end()}
 })
 const wss=new WebSocketServer({noServer:true,maxPayload:2048,perMessageDeflate:false})
 srv.on('upgrade',(req,socket,head)=>{
  let origin=req.headers.origin
  if(req.url!==base+'match'||(origin&&origin!==allow&&origin!=='http://'+req.headers.host&&origin!=='https://'+req.headers.host)||wss.clients.size>=160){
   socket.destroy();return
  }
  wss.handleUpgrade(req,socket,head,ws=>wss.emit('connection',ws,req))
 })
 const send=(ws,data)=>{if(ws?.readyState===1&&ws.bufferedAmount<32000)ws.send(JSON.stringify(data))}
 function publish(r){
  const payload={kind:'state',s:r.s,online:r.seats.map(a=>!!a?.ws),rematch:r.seats.map(a=>!!a?.again),started:r.started}
  for(const a of r.seats)send(a?.ws,payload)
 }
 function end(r,reason){
  rooms.delete(r.code);r.ended=true
  for(let a of r.seats)if(a?.ws){send(a.ws,{kind:'end',reason});a.ws.close(1000)}
 }
 function code(){
  const alphabet='ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
  let out;do{out=Array.from({length:5},()=>alphabet[randomInt(alphabet.length)]).join('')}while(rooms.has(out));return out
 }
 wss.on('connection',ws=>{
  let room=null,mine=null,last=Date.now(),n=0
  ws.alive=true;ws.on('pong',()=>ws.alive=true)
  ws.on('error',()=>ws.terminate())
  const hello=setTimeout(()=>{if(!room)ws.close()},7500)
  function reject(reason){send(ws,{kind:'end',reason});ws.close(1000)}
  ws.on('message',buf=>{
   if(Date.now()-last>1000){last=Date.now();n=0}
   if(++n>130)return ws.close(1008)
   let m;try{m=JSON.parse(buf.toString())}catch{return ws.close(1007)}
   if(!m||typeof m!=='object')return
   if(!room){
    if(m.kind!=='join')return
    let c=String(m.code||'').toUpperCase(),r=rooms.get(c)
    if(!c){
     if(rooms.size>=80)return reject('All courts are busy. Try again in a moment.')
     c=code();r={code:c,s:fresh(2.75),seats:[null,null],started:false,created:Date.now(),deadline:0,ended:false}
     rooms.set(c,r)
    }
    if(!r)return reject('Court not found. Check the five characters or create another court.')
    let seat=r.seats.findIndex(a=>a&&a.resume===m.resume&&!a.ws)
    if(seat<0)seat=r.seats.indexOf(null)
    if(seat<0)return reject('Both spots are taken. Start a new court.')
    clearTimeout(hello)
    mine=r.seats[seat]??={resume:randomUUID(),again:false}
    Object.assign(mine,{ws,data:empty(),actions:[],last:Date.now()});room=r
    send(ws,{kind:'welcome',code:c,side:seat,resume:mine.resume})
    if(r.seats.every(a=>a?.ws)){
     if(r.started&&r.s.win<0)r.hold=Date.now()+1350
     r.started=true;r.deadline=0
    }
    publish(r);return
   }
   if(room.ended)return
   if(m.kind==='cancel'){
    mine.actions=[];mine.data=empty();let p=room.s.p[room.seats.indexOf(mine)]
    p.down=false;p.charge=0;return
   }
   if(m.kind==='leave')return end(room,'Your friend left the court.')
   if(m.kind==='again'&&room.s.win>=0){
    mine.again=true
    if(room.seats.every(a=>a?.again)){
     room.s=fresh(2.6)
     for(let a of room.seats){a.data=empty();a.again=false;a.actions=[]}
    }
    publish(room);return
   }
   if(m.kind==='input'&&room.started&&!room.deadline&&room.s.win<0){
    const next=input(m);mine.last=Date.now()
    const tail=mine.actions.at(-1)
    if(tail&&tail.down===next.down)Object.assign(tail,next)
    else if(mine.actions.length<6)mine.actions.push(next)
   }
  })
  ws.on('close',()=>{
   clearTimeout(hello);if(!room||room.ended)return
   mine.ws=null
   for(let a of room.seats)if(a){a.actions=[];a.data=empty()}
   for(let p of room.s.p){p.down=false;p.charge=0}
   room.deadline=Date.now()+30000
   publish(room)
  })
 })
 let prev=performance.now(),lag=0,frames=0
 const timer=setInterval(()=>{
  const t=performance.now(),ms=Date.now();lag=Math.min(.12,lag+(t-prev)/1000);prev=t
  while(lag>=DT){
   lag-=DT;frames++;
   for(let r of rooms.values()){
    if((r.deadline&&ms>r.deadline)||ms-r.created>(r.started?45*60000:5*60000)){end(r,'Court closed. Create another to play again.');continue}
    if(!r.started||r.deadline||r.s.win>=0)continue
    if((r.hold||0)>ms)continue
    const old=r.s.event
    tick(r.s,r.seats.map(a=>{
     if(a.actions.length)a.data=a.actions.shift()
     if(ms-a.last>1500){a.data=empty();const p=r.s.p[r.seats.indexOf(a)];p.down=false;p.charge=0}
     return a.data
    }))
    if(frames%3===0||old!==r.s.event)publish(r)
   }
  }
 },9)
 const ping=setInterval(()=>{for(const c of wss.clients){if(!c.alive)c.terminate();else if(c.readyState===1){c.alive=false;c.ping()}}},8000)
 return {srv,rooms,close(){
  clearInterval(timer);clearInterval(ping)
  for(const c of wss.clients)c.terminate()
  wss.close();srv.close();srv.closeAllConnections()
 }}
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const h=host(),add=process.env.HOST_BIND||'127.0.0.1'
 h.srv.listen(Number(process.env.PORT||8707),add,()=>console.log('Prism Court is ready on port '+h.srv.address().port))
}
