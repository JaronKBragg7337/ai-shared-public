import {cpSync} from 'node:fs'
import {resolve} from 'node:path'
import {spawn} from 'node:child_process'
import {createInterface} from 'node:readline'
import {start} from './worker.mjs'
import {fixture,racePages} from '../build-race.mjs'

const {mf,url}=await start(true)
const output=resolve('test/output/last-light-phones/games/last-light')
let closing
const stop=()=>closing??=mf.dispose()
try{
 cpSync(resolve(fixture,'game'),output,{recursive:true})
 racePages(output,url)
 const child=spawn('python',['-B','-u','test/race-phones.py',...process.argv.slice(2)],
  {stdio:['ignore','pipe','inherit'],windowsHide:true})
 const lines=createInterface({input:child.stdout})
 lines.on('line',line=>{
  if(line==='STOP_ROOM_FIXTURE')stop()
  else console.log(line)
 })
 process.exitCode=await new Promise((ok,bad)=>{
  child.on('exit',code=>ok(code??1));child.on('error',bad)
 })
}finally{await stop()}
