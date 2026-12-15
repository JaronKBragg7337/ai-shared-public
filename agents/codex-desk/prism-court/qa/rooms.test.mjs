import {host} from '../server.mjs'
import {WebSocket} from 'ws'
import assert from 'node:assert/strict'
import {once} from 'node:events'
import {setTimeout as sleep} from 'node:timers/promises'
const h=host()
try{
 h.srv.listen(0,'127.0.0.1');await once(h.srv,'listening')
 const url='ws://127.0.0.1:'+h.srv.address().port+'/games/prism-court/match'
 async function join(code='',resume=''){
  const w=new WebSocket(url),data={w}
  w.on('message',buf=>{const m=JSON.parse(buf);data[m.kind]=m})
  await once(w,'open')
  w.send(JSON.stringify({kind:'join',code,resume}))
  for(let n=0;n<30&&!data.welcome&&!data.end;n++)await sleep(10)
  return data
 }
 const one=await join(),two=await join(one.welcome.code),other=await join(one.welcome.code)
 assert.equal(one.welcome.side,0);assert.equal(two.welcome.side,1)
 assert(other.end.reason.includes('taken'))
 const bad=await join('00000');assert(bad.end.reason.includes('not found'))
 const r=h.rooms.get(one.welcome.code);assert.equal(r.s.score.join(), '0,0')
 two.w.send(JSON.stringify({kind:'input',x:1e7,z:'3',score:[0,3],win:1}));await sleep(115)
 assert(r.s.win===-1&&r.s.p[1].x<=0&&r.s.p[1].z===-10.9)
 const prev=two.welcome.resume;two.w.close();await once(two.w,'close');await sleep(75)
 const mark=r.s.t;await sleep(160);assert.equal(mark,r.s.t)
 const back=await join(one.welcome.code,prev);assert.equal(back.welcome.side,1)
 assert.equal(r.s.t,mark)
 one.w.send(JSON.stringify({kind:'leave'}));await sleep(90);assert.equal(h.rooms.size,0)
 assert(back.end)
 const late=await join(),after=await join(late.welcome.code)
 late.w.close();after.w.close();await sleep(120)
 const left=h.rooms.get(late.welcome.code);assert(left.deadline>Date.now())
 left.deadline=Date.now()-1;await sleep(70);assert.equal(h.rooms.size,0)
 console.log('PASS waiting, full and missing court, host scoring, dropped player pause, rejoin and last-player cleanup')
}finally{h.close()}
