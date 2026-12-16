import {build} from 'esbuild'
import {Miniflare} from 'miniflare'
import {readFileSync} from 'node:fs'
export const origin='https://www.heartbeatobservatory.com'
export async function start(phones=false){
 const source=(await build({entryPoints:['src/index.js'],bundle:true,format:'esm',
   target:'es2022',external:['cloudflare:workers'],write:false})).outputFiles[0].text
 const date=readFileSync('wrangler.toml','utf8').match(/compatibility_date = "([0-9-]+)"/)[1]
 const name='heartbeat-rooms',type='durable-object'
 const env={RACES:{type,worker:name,exportName:'RaceHub'},ROOM:{type,worker:name,exportName:'Room'},DIRECTORY:{type,worker:name,exportName:'Directory'}}
 if(phones)env.LOCAL_TEST={type:'text',value:'1'}
 const config={name,compatibilityDate:date,env,
  exports:{RaceHub:{type,storage:'sqlite'},Room:{type,storage:'sqlite'},Directory:{type,storage:'sqlite'}},
  manifest:{mainModule:'index.js',modules:{'index.js':{type:'esm',contents:source}}}}
 const mf=new Miniflare({host:'127.0.0.1',port:0,unsafeInspectDurableObjects:true,workers:[{config}]})
 const url=(await mf.ready).origin
 async function request(path,method='GET',site=origin){
  return fetch(url+path,{method,headers:{Origin:site}})
 }
 const evict=(name,klass='Room')=>mf.unsafeEvictDurableObject('heartbeat-rooms',klass,{name,webSockets:'hibernate'})
 return {mf,url,request,evict}
}
