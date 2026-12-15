import assert from 'node:assert/strict'
import {setTimeout as delay} from 'node:timers/promises'
import {WebSocket} from 'ws'
import {start,origin} from './worker.mjs'
import {slugs} from '../src/tidemark-72/doors.mjs'
import {unpack,version} from '../src/tidemark-72/wire.mjs'
import {fresh} from '../src/tidemark-72/rules.mjs'
const {mf,url,request,evict}=await start()
const pool=[]
const rooms='/tidemark-72/rooms', pc='/prism-court/rooms'
async function wait(fn,about,timeout=4500){
 const start=Date.now()
 do{if(await fn())return;await delay(20)}while(Date.now()-start<timeout)
 throw Error('Timed out waiting for '+about)
}
async function http(path,method='GET'){
 const res=await request(path,method)
 assert.equal(res.status,method==='POST'?201:200)
 assert.equal(res.headers.get('access-control-allow-origin'),origin)
 return res.json()
}
async function open(path,d,mode=-1){
 const ws=new WebSocket(url.replace('http','ws')+path,{origin})
 pool.push(ws)
 const a={ws,n:-1,frames:0,g:mode===-1?null:fresh(mode),send:x=>ws.send(JSON.stringify(x))}
 ws.on('open',()=>a.send(d))
 ws.on('error',err=>{a.problem=err.message})
 ws.on('message',(data,binary)=>{
  if(binary){unpack(a.g,data);a.frames++;return}
  const msg=JSON.parse(data)
  if(msg.kind==='state'){a.state=msg;a.frames++}
  if(msg.kind==='welcome'){a.n=msg.side;a.pass=msg.resume}
  if(msg.type==='joined'){a.n=msg.n;a.pass=msg.pass}
  if(msg.type==='notice'||msg.kind==='end')a.problem=msg.why||msg.reason
 })
 await wait(()=>a.frames||a.problem,'initial response')
 return a
}
const enter=(mode,id,side,pass='')=>open('/tidemark-72/'+slugs[mode]+'/'+id,{type:'join',mode,room:id,side,pass,version},mode)
const duel=(code,resume='')=>open('/prism-court/duel/'+code,{kind:'join',code,resume})
const listed=async(id,n)=>(await http(rooms)).rooms.some(a=>a.id===id&&a.people===n)
export {assert,delay,request,mf,pool,rooms,pc,wait,http,enter,duel,listed,evict}
