// Node 20+, no packages. Only these public files are served.
'use strict';
const http=require('node:http'),fs=require('node:fs'),crypto=require('node:crypto'),{Grid:G}=require('./sim');
const files=['index.html','style.css','game.js','sim.js','cars.js','track.js','render.js','three.min.js','THREE-LICENSE.txt'];
const rooms=new Map();
const server=http.createServer((req,res)=>{
 let file=req.url.split('?')[0].slice(1)||'index.html';
 if(!files.includes(file)){res.writeHead(404);return res.end()}
 res.writeHead(200,{'Content-Type':file.endsWith('.js')?'text/javascript':file.endsWith('.css')?'text/css':file.endsWith('.html')?'text/html':'text/plain','Cache-Control':'no-cache'});
 fs.createReadStream(__dirname+'/'+file).pipe(res)
});
function frame(data,op=1){
 let buf=Buffer.isBuffer(data)?data:Buffer.from(JSON.stringify(data,(_,v)=>typeof v==='number'?Math.round(v*1000)/1000:v));
 let n=buf.length;
 if(n>65535)throw Error('Frame too big');
 return Buffer.concat([n<126?Buffer.from([128|op,n]):Buffer.from([128|op,126,n>>8,n&255]),buf])
}
const valid=(n,max)=>Number.isInteger(n)&&n>=0&&n<=max;
function join(peer,msg){
 if(!valid(msg.id,3)||!valid(msg.model,5)||!valid(msg.color,7))return peer.socket.destroy();
 let room=rooms.get(msg.id),idx;
 if(room){
  let free=room.w.cars.filter(c=>!room.peers.has(c.i)&&!c.done);
  if(!free.length)return peer.socket.end(frame({full:true}));
  free.sort((a,b)=>a.s-b.s);idx=free[Math.floor(free.length*.4)].i
 }else{
  let up=Array.isArray(msg.up)&&msg.up.length===3&&msg.up.every(x=>valid(x,3))?msg.up:[0,0,0];
  let w=G.setup(msg.id,3,msg.model,msg.color,up);idx=w.me;
  room={w,peers:new Map(),inputs:{},last:performance.now(),acc:0,ticks:0};rooms.set(msg.id,room)
 }
 peer.room=room;peer.i=idx;room.peers.set(idx,peer);room.inputs[idx]={gas:0,brake:0,steer:0};
 room.w.cars[idx].name=G.driver();
 peer.socket.write(frame({seat:idx,w:room.w}))
}
function message(p,msg){
 if(!msg||typeof msg!=='object')return;
 if(!p.room){if(msg.type==='join')join(p,msg);return}
 if(msg.type==='input'){
  p.room.inputs[p.i]={gas:msg.gas?1:0,brake:msg.brake?1:0,steer:valid(msg.steer+1,2)?msg.steer:0,assist:!!msg.assist}
 }else if((msg.type==='pit'||msg.type==='tow')&&valid(msg.plan,3))G.command(p.room.w,p.i,msg.type,msg.plan)
}
function readFrames(p,chunk){
 let b=Buffer.concat([p.buf,chunk]);
 if(b.length>16384)return p.socket.destroy();
 while(b.length>=2){
  let op=b[0]&15,n=b[1]&127,start=2;
  if((b[0]&240)!==128||!(b[1]&128)||n===127)return p.socket.destroy();
  if(n===126){if(b.length<4)break;n=b.readUInt16BE(2);start=4}
  if(n>1024)return p.socket.destroy();
  if(b.length<start+4+n)break;
  let data=b.subarray(start+4,start+4+n);
  for(let i=0;i<n;i++)data[i]^=b[start+i%4];
  b=b.subarray(start+4+n);
  if(op===8)return p.socket.end(frame(Buffer.alloc(0),8));
  if(op===9){p.socket.write(frame(data,10));continue}
  if(op!==1)return p.socket.destroy();
  if(++p.rate>100)return p.socket.destroy();
  try{message(p,JSON.parse(data.toString()))}catch{return p.socket.destroy()}
 }
 p.buf=b
}
const peers=new Set();
server.on('upgrade',(req,socket,head)=>{
 let key=req.headers['sec-websocket-key'];
 if(req.url!=='/gridshift'||!key||peers.size>=48||req.headers.upgrade?.toLowerCase()!=='websocket')return socket.destroy();
 let hash=crypto.createHash('sha1').update(key+'258EAFA5-E914-47DA-95CA-C5AB0DC85B11').digest('base64');
 socket.write('HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: '+hash+'\r\n\r\n');
 socket.setNoDelay(true);socket.setTimeout(8000,()=>socket.destroy());
 let p={socket,buf:Buffer.alloc(0),rate:0};peers.add(p);
 socket.on('error',()=>socket.destroy());
 socket.on('close',()=>{
  peers.delete(p);if(!p.room)return;
  let {w,inputs,peers:players}=p.room;players.delete(p.i);delete inputs[p.i];
  w.cars[p.i].name='Pilot '+(p.i+1);
  if(!players.size)rooms.delete(w.id)
 });
 socket.on('data',b=>readFrames(p,b));if(head.length)readFrames(p,head)
});
setInterval(()=>{for(let p of peers){if(!p.rate)p.idle=(p.idle||0)+1;else p.idle=0;if(p.idle>5)p.socket.destroy();p.rate=0}},1000);
setInterval(()=>{
 let now=performance.now();
 for(let room of rooms.values()){
  room.acc+=Math.min(250,now-room.last);room.last=now;
  let broadcast=false;
  while(room.acc>=1000/60){
   G.step(room.w,room.inputs);room.acc-=1000/60;
   if(++room.ticks%4===0)broadcast=true
  }
  if(broadcast){
   let packet=frame({packed:G.pack(room.w),online:[...room.peers.keys()]});
   for(let p of room.peers.values())if(p.socket.writable&&p.socket.writableLength<32768)p.socket.write(packet)
  }
 }
},12);
server.listen(Number(process.env.PORT)||8080,process.env.HOST||'0.0.0.0',()=>console.log('Gridshift listening on port '+server.address().port));

