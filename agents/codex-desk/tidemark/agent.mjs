// Local guest controller. One player, one room, the same clock and rules as a phone.
import WebSocket from 'ws'
import {createInterface} from 'node:readline'
import {parseRoute} from './public/doors.mjs'
import {fresh,input,blank,level,context,moveOption,clear} from './public/rules.mjs'
import {unpack,version} from './public/wire.mjs'
const path=process.argv[2]||'play/close-quarters/BEACON/east/'
const d=parseRoute(path.replace(/^\/?games\/tidemark-72\//,''))
if(d.view!=='door')throw Error('Supply the side or ferry path printed in the room menu.')
const port=Number(process.argv[3]||8724)
if(!Number.isInteger(port)||port<1||port>65535)throw Error('Invalid local port.')
const ws=new WebSocket('ws://127.0.0.1:'+port+'/games/tidemark-72/match')
const report=obj=>console.log(JSON.stringify(obj))
const g=fresh(d.mode)
let self=-1,c=blank(),seen=0,readied=false
const send=obj=>{if(ws.readyState===1)ws.send(JSON.stringify(obj))}
ws.on('open',()=>send({...d,type:'join',version,kit:{}}))
ws.on('error',()=>report({error:'Check the local room service.'}))
ws.on('message',(bytes,binary)=>{
 if(!binary){
  const a=JSON.parse(bytes)
  if(a.type==='notice')report({message:a.why})
  if(a.type==='joined'){self=a.n;report({seat:self,room:a.id})}
  if(a.type==='reset'){readied=false;seen=0}
  return
 }
 if(self<0)return
 unpack(g,bytes)
 const p=g.players[self]
 if(!readied){c.yaw=p.yaw;readied=true}
 if(g.end||performance.now()-seen>480){
  seen=performance.now()
  const here=q=>[q.name,q.x,q.z,q.hp]
  report({you:here(p),heading:p.yaw,time:g.time,score:g.score,end:g.end,boarding:g.boarding,
   near:context(g,p)?.kind,motion:moveOption(g,p),nextBell:72-g.time%72,
   players:g.players.filter(q=>q!==p&&q.hp>0&&Math.hypot(p.x-q.x,p.z-q.z)<32&&clear(g.map,p,q)).map(here)})
 }
})
const rl=createInterface({input:process.stdin})
rl.on('line',line=>{
 if(line==='quit'){send({type:'leave'});ws.close();return}
 if(line==='again'){send({type:'again'});return}
 if(line==='idle'){c={...blank(),yaw:c.yaw};return}
 try{const val=JSON.parse(line);if(val&&typeof val==='object')c=input({...blank(),yaw:c.yaw,...val})}
 catch{report({error:'Use a JSON controls object, idle, again or quit.'})}
})
rl.on('close',()=>{send({type:'leave'});if(ws.readyState===1)ws.close()})
const timer=setInterval(()=>{
 if(self<0||g.end)return
 send({type:'control',c})
 c.dash=c.skill=c.use=c.tone=0
},68)
ws.on('close',()=>{clearInterval(timer);rl.close();process.stdin.pause()})
