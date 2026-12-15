import {build} from 'esbuild'
import {readFileSync as read,writeFileSync as write,readdirSync,mkdirSync} from 'node:fs'
import {slugs,rooms,roomLink,stops,sides,flags} from './public/doors.mjs'
const entries=['solo','play','s','east','west']
for(let [i,slug] of slugs.entries()){
 entries.push('play/'+slug,roomLink(i,rooms[i]))
 for(let s of i===3?stops:sides){
  entries.push(roomLink(i,rooms[i],s))
  if(i===2)for(let f of flags)entries.push(roomLink(i,rooms[i],s,f))
 }
}
const index=read('public/index.html','utf8')
for(let page of entries){
 const path='public/'+page
 mkdirSync(path,{recursive:true})
 write(path+'/index.html',index)
}
const test=process.argv.includes('--qa')
const base={entryPoints:['main.js'],bundle:true,minify:true,format:'iife',target:['es2020'],legalComments:'eof'}
const main=read('main.js','utf8')
const hook=test?'\nwindow.testing={view:()=>v,match:()=>g,state:()=>[screen,dialog,me],start,home:goHome,hud,ctl,step:n=>{for(let i=0;i<n;i++)tick(g);v.show(g,me,.02);hud()},setMode:i=>mode=i,settings}':''
const plugin={name:'dev',setup(b){b.onLoad({filter:/[\\/]main\.js$/},a=>({contents:main+hook,loader:'js'}))}}
await build({...base,outfile:'public/game.js',plugins:[plugin]})
console.log('Tidemark 72 '+(test?'test build':'public build'))

if(!test){
 const raw=f=>read('public/'+f,'utf8')
 const lookup={}
 for(const f of readdirSync('public/assets')){
  const type={hdr:'application/octet-stream',woff2:'font/woff2',webp:'image/webp'}[ext(f)]
  lookup['./assets/'+f]='data:'+type+';base64,'+read('public/assets/'+f).toString('base64')
 }
 function ext(s){return s.split('.').at(-1)}
 const solo=await build({...base,write:false,plugins:[{name:'solo',setup(b){
  b.onLoad({filter:/[\\/]visual\.js$/},q=>({contents:"import {DefaultLoadingManager} from 'three';DefaultLoadingManager.setURLModifier(u=>window.tidemarkData[u]||u);"+read(q.path,'utf8'),loader:'js'}))
 }}]})
 const js=solo.outputFiles[0].text.replace(/<\/script/gi,'<\\/script')
 const css=raw('style.css').replace(/url\((\.\/assets\/[^)]+)\)/g,(_,path)=>'url('+lookup[path]+')')
 const credits=['credits.txt','three-LICENSE.txt','barlow-LICENSE.txt','barlow-condensed-LICENSE.txt'].map(raw).join('\n\n').replaceAll('<','&lt;')
 const offline=index.replace('<link rel="stylesheet" href="./style.css">',()=>'<style>'+css+'</style>').replace('<script type="module" src="./game.js"></script>',()=>'<template id="credits">'+credits+'</template><script>window.tidemarkData='+JSON.stringify(lookup)+';'+js+'</script>')
 write('Tidemark-72.html',offline)
 console.log('Built standalone practice with '+Object.keys(lookup).length+' assets.')
}
