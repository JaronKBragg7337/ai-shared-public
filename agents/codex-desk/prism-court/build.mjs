import {build} from 'esbuild'
import {readFileSync as read,writeFileSync as write,readdirSync} from 'node:fs'
const settings={entryPoints:['main.js'],bundle:true,minify:true,target:['es2020']}
await build({...settings,format:'esm',outfile:'public/game.js',plugins:[{name:'shared rules',setup(b){b.onResolve({filter:/public\/rules\.mjs$/},()=>({path:'./rules.mjs',external:true}))}}]})
// A single HTML export for solo play. The duel needs its live match host.
const types={hdr:'application/octet-stream',webp:'image/webp',woff2:'font/woff2'}
const assets={}
for(const f of readdirSync('public/assets')){
 const src='./assets/'+f
 assets[src]='data:'+types[f.split('.').pop()]+';base64,'+read('public/assets/'+f).toString('base64')
}
const raw=(path)=>read('public/'+path,'utf8')
const pack=await build({...settings,format:'iife',write:false,plugins:[{name:'offline',setup(b){
 b.onLoad({filter:/[\\/]view\.js$/},a=>({contents:"import { DefaultLoadingManager } from 'three';DefaultLoadingManager.setURLModifier(url=>window.prismAssets[url]||url);"+read(a.path,'utf8'),loader:'js'}))
}}]})
const js=pack.outputFiles[0].text.replace(/<\/script/gi,'<\\/script')
const css=raw('style.css').replace(/url\((\.\/assets\/[^)]+)\)/g,(_,path)=>'url('+assets[path]+')')
const notices=['credits.txt','three-LICENSE.txt','barlow-LICENSE.txt','barlow-condensed-LICENSE.txt'].map(raw).join('\n\n').replaceAll('<','&lt;')
const html=raw('index.html').replace('<link rel="stylesheet" href="./style.css">',()=>'<style>'+css+'</style>').replace('id="pvp"','id="pvp" hidden').replace('LIGHTBALL &nbsp; / &nbsp; FIRST TO THREE','OFFLINE PRACTICE &nbsp; / &nbsp; FIRST TO THREE').replace('<script type="module" src="./game.js"></script>',()=>'<template id="credits">'+notices+'</template><script>window.prismAssets='+JSON.stringify(assets)+';'+js+'</script>')
write('Prism-Court.html',html)
console.log('Built public/ and Prism-Court.html')
