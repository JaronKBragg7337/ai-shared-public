import assert from 'node:assert/strict'
import {host} from '../server.mjs'
import {WebSocket} from 'ws'
import {version,unpack} from '../public/wire.mjs'
import {fresh} from '../public/rules.mjs'
const h=host()
await new Promise(resolve=>h.srv.listen(0,'127.0.0.1',resolve))
const url='http://127.0.0.1:'+h.srv.address().port+'/games/tidemark-72/'
const req=async(name,method='GET')=>(await fetch(url+name,{method})).json()
const pool=[]
async function join(room,side='west',pass=''){
 const c=new WebSocket(url.replace('http','ws')+'match')
 pool.push(c)
 const g=fresh(),state={c,g,notice:'',n:-1}
 return new Promise((done,reject)=>{
  c.on('open',()=>c.send(JSON.stringify({type:'join',room,side,mode:0,pass,version})))
  c.on('error',reject)
  c.on('message',(data,binary)=>{
   if(!binary){
    const d=JSON.parse(data)
    if(d.type==='notice'){state.notice=d.why;done(state)}
    if(d.type==='joined'){state.pass=d.pass;state.n=d.n}
   }else{unpack(g,data);done(state)}
  })
 })
}
try{
 const pub=await req('rooms?mode=0','POST'),hid=await req('rooms?mode=0&private=1','POST')
 const board=await req('rooms')
 assert(board.rooms.some(a=>a.id===pub.id))
 assert(!board.rooms.some(a=>a.id===hid.id))
 for(const path of ['solo/','play/','play/conquest/PIERS/east/dish/','s/','s/BEACON/east/','play/close-quarters/'+pub.id+'/west/']){
  const res=await fetch(url+path)
  assert(res.ok&&(await res.text()).includes('<title>Tidemark 72'))
 }
 const seats=[]
 for(let i=0;i<6;i++)seats.push(await join(pub.id,i%2?'east':'west'))
 assert.deepEqual(seats.map(s=>s.n),[0,1,2,3,4,5])
 const overflow=await join(pub.id)
 assert(overflow.notice.includes('full'))
 let s=seats[0]
 const t=setInterval(()=>s.c.send(JSON.stringify({type:'control',c:{z:1,yaw:.18}})),65)
 await new Promise(resolve=>setTimeout(resolve,616))
 clearInterval(t)
 assert(s.g.players[0].z<16)
 for(const p of seats.slice(1))assert(p.g.players[0].z<16)
 const ticket=s.pass
 s.c.close()
 await new Promise(resolve=>setTimeout(resolve,155))
 assert(seats[1].g.players[0].bot)
 s=await join(pub.id,'east',ticket)
 assert(s.n===0&&!s.g.players[0].bot)
 const pk=await req('rooms?mode=0&room='+pub.id)
 assert.equal(pk.people,6)
 console.log('PASS deep paths, hidden and listed rooms, six clients, capacity, motion, bot takeover, same-seat rejoin')
}finally{for(let socket of pool)socket.close();h.close()}
