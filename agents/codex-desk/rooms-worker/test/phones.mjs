import {createServer} from 'node:http'
import {readFile} from 'node:fs/promises'
import {extname,join,resolve} from 'node:path'
import {spawn} from 'node:child_process'
import {start} from './worker.mjs'
import {pages} from '../build-pages.mjs'

const {mf,url}=await start(true)
const output=resolve('test/output')
const types={'.js':'text/javascript','.mjs':'text/javascript','.css':'text/css','.html':'text/html','.webp':'image/webp','.woff2':'font/woff2','.hdr':'application/octet-stream'}
const srv=createServer(async(req,res)=>{
 try{
  const [,label,slug,...rest]=new URL(req.url,'http://local').pathname.split('/')
  if(label!=='games'||!['tidemark-72','prism-court'].includes(slug))throw Error()
  if(rest.at(-1)==='')rest[rest.length-1]='index.html'
  if(rest.some(s=>!/^[-a-zA-Z0-9_.]+$/.test(s)||s.startsWith('.')))throw Error()
  const file=rest.join('/'),ext=extname(file)
  if(!types[ext])throw Error()
  const source=(file==='game.js'||ext==='.html')?join(output,'games',slug):resolve('..',slug==='tidemark-72'?'tidemark':slug,'public')
  const body=await readFile(join(source,file))
  res.writeHead(200,{'Content-Type':types[ext],'Cache-Control':'no-store'})
  res.end(body)
 }catch{res.writeHead(404);res.end()}
})
try{
 await pages(output,url)
 await new Promise(ok=>srv.listen(0,'127.0.0.1',ok))
 const child=spawn('python',['-B','-u','test/phones.py','http://127.0.0.1:'+srv.address().port],{stdio:'inherit',windowsHide:true})
 process.exitCode=await new Promise(ok=>{child.on('exit',n=>ok(n??1));child.on('error',()=>ok(1))})
}finally{srv.closeAllConnections();srv.close();await mf.dispose()}
