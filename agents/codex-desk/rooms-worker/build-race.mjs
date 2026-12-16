// Read the approved source, never write into the race-team checkout.
import {fileURLToPath} from 'node:url'
import {dirname,resolve,join} from 'node:path'
import {readFileSync,writeFileSync,mkdirSync,copyFileSync,existsSync} from 'node:fs'
import assert from 'node:assert/strict'
const here=dirname(fileURLToPath(import.meta.url))
const source=resolve(process.env.RACE_TEAM_ROOT||'C:/Users/lilli/Projects/race-team')
const raw=f=>readFileSync(f,'utf8').replace(/^\uFEFF/,'').replaceAll('\r\n','\n')
const list=raw(join(source,'RELEASE-FILES.txt')).trim().split('\n').map(s=>s.trim())
const game=f=>join(source,'game',f)
const files=['events.mjs','physics.mjs','road.mjs','race.mjs','service.mjs','wire.mjs',
             'cars.json','tracks/oval.json','tracks/eight.json']
export const fixture=join(here,'test/output/last-light')
export const patch=join(here,'race-patch/games/last-light')
function copy(from,to){
 mkdirSync(dirname(to),{recursive:true})
 copyFileSync(from,to)
}
export function models(){
 for(const file of files){
  assert(list.includes(file))
  copy(game(file),join(here,'src/last-light',file))
 }
}
function replaceOnce(text,from,to){
 assert.equal(text.split(from).length,2,'Review changed race source near '+from)
 return text.replace(from,()=>to)
}
export function racePages(target,origin=''){
 const url=origin?new URL(origin):null
 if(url){
  assert.equal(url.origin,origin)
  assert(url.protocol==='https:'||url.protocol==='http:'&&url.hostname==='127.0.0.1')
 }
 const read=f=>raw(game(f))
 const html=replaceOnce(read('index.html'),'<meta charset="utf-8">',
     '<meta charset="utf-8">\n<meta name="match-host" content="'+origin+'">')
 assert(html.includes('hb:no-editor')&&html.includes('hb:no-phone'))
 let drive=replaceOnce(read('drive.mjs'),"import {connect} from './net.mjs';",
                     "import {connect,canRejoin} from './net.mjs';")
 drive=replaceOnce(drive,'  function pause(){','  function pause(hold=false){')
 drive=replaceOnce(drive,"    net?.stop();net=null;\n    $('strategy')",
                        "    net?.stop(hold===true);net=null;\n    $('strategy')")
 drive=replaceOnce(drive,"if(phase==='run'||net)pause();","if(phase==='run'||net)pause(true);")
 drive=replaceOnce(drive,"if(params.has('online'))join();",
                        "if(params.has('online')||canRejoin(venue.id))join();")
 mkdirSync(target,{recursive:true})
 for(const [f,s] of [['index.html',html],['drive.mjs',drive],
                     ['net.mjs',raw(join(here,'clients/last-light-net.mjs'))]]){
  assert(list.includes(f))
  writeFileSync(join(target,f),s)
 }
}
export function testing(origin=''){
 for(const f of list){
  assert(/^[A-Za-z0-9./_-]+$/.test(f)&&!f.includes('..')&&!f.startsWith('/')&&
   !f.startsWith('assets/src/')&&!/secret|\.env|(?:^|\/)key/i.test(f))
  copy(game(f),join(fixture,'game',f))
 }
 copy(join(source,'server.mjs'),join(fixture,'server.mjs'))
 copy(join(source,'RELEASE-FILES.txt'),join(fixture,'RELEASE-FILES.txt'))
 mkdirSync(join(fixture,'shots'),{recursive:true})
 for(const test of [
  't2_check.mjs','t4_check.mjs','t6_net.mjs','t6_race.mjs','t8_check.mjs','t8_season.mjs',
  't8_server.mjs','t9_balance.mjs','t9_field.mjs','t10_handoff.mjs','t6_live.py','t8_live.py',
  't8_resize.py','t9_phone.py','t10_live.py','t11_play.py','t11_phone.py','t11_season.py',
  't12_look.py','t12_verify.py','t11_camera.js']){
  copy(join(source,'experiments',test),join(fixture,'experiments',test))
 }
 racePages(join(fixture,'game'),origin)
 return fixture
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const host=process.argv[2]
 assert(host,'Pass the HTTPS match-host origin')
 models()
 racePages(patch,host)
 testing()
 console.log('Last Light | '+files.length+' shared simulation files, 3 page changes and '+list.length+' approved test files')
}
