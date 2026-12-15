import {host} from '../server.mjs'
import {spawn} from 'node:child_process'
import {createInterface} from 'node:readline'
import assert from 'node:assert/strict'
const h=host()
await new Promise(resolve=>h.srv.listen(0,'127.0.0.1',resolve))
const a=spawn(process.execPath,['agent.mjs','play/close-quarters/DOVER/west/',String(h.srv.address().port)],{windowsHide:true,stdio:['pipe','pipe','inherit']})
const out=createInterface({input:a.stdout})
let entered=false,initial=null
const timer=setTimeout(()=>{a.stdin.end('quit\n');h.close();process.exitCode=1},6500)
try{
 for await (const s of out){
  let state=JSON.parse(s)
  if(state.seat===0){entered=true;a.stdin.write('{"z":1}\n')}
  if(!state.you)continue
  if(initial===null)initial=state.you[2]
  if(state.you[2]<initial-1.2){console.log('Agent joined west, moved and left the shared field.');a.stdin.end('quit\n');break}
 }
 assert(entered&&initial!==null)
}finally{clearTimeout(timer);h.close();a.stdin.end()}
