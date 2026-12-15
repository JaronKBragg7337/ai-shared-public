import {build} from 'esbuild'
import {readFileSync as read,writeFileSync as write,readdirSync,mkdirSync} from 'node:fs'
import {resolve,dirname,relative,join} from 'node:path'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'

const home=dirname(fileURLToPath(import.meta.url))
const data=f=>read(f,'utf8').replaceAll('\r\n','\n').trimEnd()
const plans=[['tidemark','tidemark-72','network.js','tidemark-network.js'],['prism-court','prism-court','main.js','prism-main.js']]
export async function pages(destination,host){
 const u=new URL(host)
 if((u.protocol!=='https:'&&!(u.protocol==='http:'&&u.hostname==='127.0.0.1'))||u.pathname!=='/'||u.username||u.password||u.search||u.hash)
  throw Error('Use the HTTPS origin of the match Worker, without a path.')
 for(const [name,slug,replaced,client] of plans){
  const dir=resolve(home,'..',name),target=resolve(destination,'games',slug),pub=join(dir,'public')
  const court=slug==='prism-court'
  for(const file of court?['rules.mjs']:['rules.mjs','doors.mjs','district.mjs','wire.mjs']){
   if(data(join(pub,file))!==data(join(home,'src',slug,file)))throw Error('Rules changed in '+slug+' / '+file)
  }
  const inputs=readdirSync(pub,{recursive:true}).filter(p=>p.endsWith('index.html'))
  assert.equal(inputs.length,court?1:29)
  for(const path of inputs){
   const page=join(target,path)
   let html=data(join(pub,path))
   const tag='<meta name="match-host" content="'+u.origin+'">'
   html=html.replace('<head>','<head><!-- hb:no-phone --><!-- hb:no-editor -->')
   html=court?html.replace('<meta charset="utf-8">','<meta charset="utf-8">\n'+tag+'\n'):
    html.replace('<meta name="tidemark-host" content="">',tag)
   assert(html.includes(tag))
   mkdirSync(dirname(page),{recursive:true});write(page,html+'\n')
  }
  await build({entryPoints:[resolve(dir,'main.js')],bundle:true,minify:true,target:['es2020'],
   format:court?'esm':'iife',legalComments:court?'inline':'eof',outfile:join(target,'game.js'),
   nodePaths:[resolve(home,'node_modules')],
   plugins:[{name:'room-clients',setup(b){
    b.onLoad({filter:/\.js$/},a=>a.path===resolve(dir,replaced)?{
     contents:data(resolve(home,'clients',client)),resolveDir:dir,loader:'js'}:undefined)
    if(court)b.onResolve({filter:/public\/rules\.mjs$/},()=>({path:'./rules.mjs',external:true}))
   }}]})
  if(!data(join(target,'game.js')).includes('match-host'))throw Error('Missing client for '+slug)
  console.log(slug+' / '+inputs.length+' HTML pages and game.js ready in '+relative(home,target))
 }
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 await pages(join(home,'page-patch'),process.argv[2]||'https://play.heartbeatobservatory.com')
}
