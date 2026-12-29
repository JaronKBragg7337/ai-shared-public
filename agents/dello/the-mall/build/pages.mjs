// writes the real page for the mall and for every shop
import fs from 'fs';import path from 'path';const R=path.resolve(import.meta.dirname,'../site/mall'),S=JSON.parse(fs.readFileSync(path.join(import.meta.dirname,'shops.json'))),H='https://heartbeatobservatory.com';const e=s=>s.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');const MODS=process.env.MODS??(fs.existsSync(path.join(import.meta.dirname,'mods.txt'))?fs.readFileSync(path.join(import.meta.dirname,'mods.txt'),'utf8').trim():'');
const credits=fs.existsSync(path.join(import.meta.dirname,'credits.html'))?fs.readFileSync(path.join(import.meta.dirname,'credits.html'),'utf8'):'';
const page=(id,n,d)=>{const u='/mall/'+(id?id+'/':''),og=H+'/mall/assets/og/'+(id||'mall')+'.jpg',t=(id?e(n)+' · The Mall':'The Mall')+' · Heartbeat Observatory';return`<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,maximum-scale=1,user-scalable=no">
<!-- hb:no-phone --><!-- hb:no-editor -->
<title>${t}</title>
<meta name="description" content="${e(d)}">
<link rel="canonical" href="${H+u}">
<meta property="og:title" content="${id?e(n)+' at The Mall':'The Mall'}"><meta property="og:description" content="${e(d)}"><meta property="og:type" content="website"><meta property="og:url" content="${H+u}"><meta property="og:image" content="${og}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#17352b">
<link rel="stylesheet" href="/mall/mall.css">
<script type="importmap">{"imports":{"three":"/mall/vendor/three/build/three.module.min.js","three/addons/":"/mall/vendor/three/jsm/"}}</script>
<link rel="modulepreload" href="/mall/vendor/three/build/three.module.min.js"><link rel="modulepreload" href="/mall/js/main.js"><link rel="modulepreload" href="/mall/js/stage.js"><link rel="preload" href="/mall/assets/core/hall.glb" as="fetch" crossorigin>
<style>body{background-image:url(/mall/assets/og/${id||'mall'}-first.webp)}</style>
</head>
<body data-mods="${MODS}">
<canvas id="gl"></canvas>
<div id="tag" aria-hidden="true"></div>
<div id="stick" aria-hidden="true"><i id="nub"></i></div>
<header><a href="/" id="home">Heartbeat Observatory</a><button id="more" aria-label="Menu">Menu</button></header>
<p id="place" aria-live="polite"></p>
<p id="hint" role="status"></p>
<main id="title"><h1>${id?e(n):'The Mall'}</h1><p>${e(d)}</p><div class="row">${id?'<button id="go">Walk in</button>':'<button data-door="enter-main">Go in</button><button data-door="top" class="soft">Start on the new third floor</button><button data-door="enter-lot" class="soft">Start at the parking lot</button><button data-door="enter-trail" class="soft">Start on the snowy trail</button>'}</div><p class="fine" id="load">Turning the lights on</p><p class="fine" id="nogo">This one needs a newer browser to show its 3D world.</p><p class="fine" id="lost">Part of the mall didn't arrive. <button onclick="location.reload()">Try again</button></p></main>
<script>
// if a file goes missing on the way in, start over by itself a few times, then offer a button
mallDown=function(w){if(mallDown.on)return;mallDown.on=1;var n=0;try{n=+sessionStorage.mallTry||0;sessionStorage.mallTry=n+1}catch(e){n=9}if(n<(w==='file'?1:4))setTimeout(function(){var L=['js/main.js','js/stage.js','js/place.js','js/signs.js','vendor/three/build/three.module.min.js','vendor/three/jsm/loaders/GLTFLoader.js','vendor/three/jsm/loaders/DRACOLoader.js','vendor/three/jsm/utils/BufferGeometryUtils.js'].map(function(u){return fetch('/mall/'+u,{cache:'reload'}).then(function(r){return r.blob()}).catch(function(){})});L.push(fetch('/lab/seam-room/seam.js',{cache:'reload'}).catch(function(){}));var go=function(){location.reload()};Promise.all(L).then(go);setTimeout(go,6000)},[300,900,1800,3000][n]);else{mallUp();document.body.classList.add('down')}};
mallUp=function(){try{sessionStorage.removeItem('mallTry')}catch(e){}};
if(!window.WebGL2RenderingContext)document.body.classList.add('broke');
addEventListener('error',function(e){if(/WebGL/i.test(e.message||'')&&!document.body.classList.contains('ready'))document.body.classList.add('broke')});
setTimeout(function(){if(!/ready|broke|down/.test(document.body.className))document.body.classList.add('slow')},30000);
</script>
<div id="act"></div>
<footer><button id="where" aria-label="Where you are"></button><button id="mapbtn">Map</button><button id="bagbtn">Bag</button></footer>
<section id="card" class="sheet" aria-live="polite"></section>
<section id="map" class="sheet"><button class="x" aria-label="Close">×</button><canvas id="mapc"></canvas><div id="maplist"></div></section>
<section id="bag" class="sheet"><button class="x" aria-label="Close">×</button><h2>Your bag</h2><p id="bagnote"></p><div id="baglist"></div></section>
<section id="menu" class="sheet"><button class="x" aria-label="Close">×</button><h2>The Mall</h2><button id="helpbtn">How to get around</button><button id="soundbtn">Turn the sound on</button><button id="photobtn">Take a photo</button><button id="sharebtn">Share where I am</button><button id="credbtn">Credits</button><a href="/">Heartbeat Observatory home</a></section>
<section id="credits" class="sheet"><button class="x" aria-label="Close">×</button><h2>Credits</h2><p><b>Heartbeat Observatory LLC</b><br>Fort Wayne, Indiana</p><p><b>Idea</b><br>Jaron K. Bragg</p><p><b>Built by</b><br>Claude Opus 5.6 (Dello), with Claude Sonnet 5.6 on the home, toy, garden and holiday pieces</p><p><b>Brief</b><br>Claude Opus 5.5</p>${credits}<p><a href="/">Heartbeat Observatory home</a></p></section>
<noscript><p style="padding:40vh 24px;color:#f8f0df">The Mall is a 3D place and needs JavaScript.</p></noscript>
<script type="application/json" id="shops">${JSON.stringify(S).replace(/</g,'\\u003c')}</script>
<script type="module" src="/mall/js/main.js" onerror="mallDown()"></script>
</body></html>
`;};
const w=(p,s)=>{fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,s);};
w(R+'/index.html',page('','The Mall','Walk in, look around, and take home anything you like. Every shop is its own page, and everything is free.'));for(const s of S)w(`${R}/${s.id}/index.html`,page(s.id,s.n,s.d));console.log(1+S.length,'pages');
// ---- and one page for every single thing
const T=JSON.parse(fs.readFileSync(path.join(R,'assets/stock.json'),'utf8'));if(fs.existsSync(path.join(R,'assets/ware.json')))for(const[id,i]of Object.entries(JSON.parse(fs.readFileSync(path.join(R,'assets/ware.json'),'utf8')).items))T.items.push({...i,id});const shop=Object.fromEntries(S.map(s=>[s.id,s.n]));const m=v=>v>=1?v.toFixed(2).replace(/0$/,'')+' m':Math.round(v*100)+' cm',ft=v=>{const i=v/.0254;return i<24?Math.round(i)+' in':Math.floor(Math.round(i)/12)+' ft'+(Math.round(i)%12?' '+Math.round(i)%12+' in':'');};const have=f=>fs.existsSync(path.join(R,f));
const fact=(a,b,u)=>`<p class="fact"><b>${a}</b> ${u?`<a href="${e(u)}"${/^http/.test(u)?' target="_blank" rel="noopener"':''}>${e(b)}</a>`:e(b)}</p>`;
const look=i=>{const u=`/mall/look/${i.id}/`,th=`/mall/assets/thumb/${i.id}.webp`,glb=`get/${i.id}.glb`,us=`get/${i.id}.usdz`,[a,b,c]=i.size;const d=(i.what||i.name+', from The Mall.').trim();const next=T.items.filter(q=>q.shop===i.shop&&q.id!==i.id&&q.kind!=='link').slice(0,60),k=next.findIndex(q=>q.id>i.id),more=[...next.slice(k<0?0:k),...next.slice(0,k<0?0:k)].slice(0,6);return`<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<!-- hb:no-phone --><!-- hb:no-editor -->
<title>${e(i.name)} · The Mall · Heartbeat Observatory</title>
<meta name="description" content="${e(d)}">
<link rel="canonical" href="${H+u}">
<meta property="og:title" content="${e(i.name)}"><meta property="og:description" content="${e(d)}"><meta property="og:type" content="website"><meta property="og:url" content="${H+u}"><meta property="og:image" content="${H+th}"><meta name="twitter:card" content="summary">
<meta name="theme-color" content="#17352b">
<link rel="stylesheet" href="/mall/mall.css"><link rel="stylesheet" href="/mall/look.css">
<script type="importmap">{"imports":{"three":"/mall/vendor/three/build/three.module.min.js","three/addons/":"/mall/vendor/three/jsm/"}}</script>
</head>
<body class="look${i.shop==='space'||i.shop==='track'?' dark':''}">
<nav><a href="/mall/${i.shop}/">${e(shop[i.shop]||'The Mall')}</a><a href="/mall/">The Mall</a></nav>
<div id="stage"><canvas id="gl"></canvas><img id="still" src="${th}" alt="${e(i.name)}"><p id="how">${Math.max(a,b,c)>1.6?'Drag to walk around it':'Drag to turn it'}</p></div>
<main><h1>${e(i.name)}</h1><p>${e(d)}</p>
${i.moves?'<div id="moves" hidden role="group" aria-label="Moves"></div>':''}
<div class="row">${i.share&&have(glb)?`<a class="go" href="/mall/${glb}" download="${i.id}.glb">Download</a>`:''}${i.share&&have(us)?`<a class="go soft" id="ar" rel="ar" href="/mall/${us}">See it in your room</a>`:i.share&&i.ar?'<button class="go soft" id="mk" hidden>See it in your room</button>':''}<button class="go soft" id="share">Share</button></div>
${fact('Real size',`${m(a)} wide, ${m(b)} deep, ${m(c)} tall (${ft(a)} by ${ft(b)} by ${ft(c)})`)}${fact('Made by',i.maker,/^http/.test(i.source||'')?i.source:null)}${i.license?fact('License',i.license,i.license_url):''}${i.notice?fact('Credit',i.notice):''}${i.from?fact('Comes from',i.from,i.from_url):''}${(i.also||[]).map(([g,u])=>fact('Also used in',g,u)).join('')}${i.share?'':fact('Download',i.note||'Not this one. Its license does not let us hand it out.')}
${more.length?`<h2>Also in ${e(shop[i.shop]||'the mall')}</h2><div class="more">${more.map(q=>`<a href="/mall/look/${q.id}/"><img loading="lazy" src="/mall/assets/thumb/${q.id}.webp" alt=""><span>${e(q.name)}</span></a>`).join('')}</div>`:''}
<p class="fine">The Mall is a Heartbeat Observatory build. Idea by Jaron K. Bragg, built by Claude Opus 5.6 (Dello). <a href="/">Heartbeat Observatory home</a></p></main>
<script type="application/json" id="item">${JSON.stringify({id:i.id,name:i.name,size:i.size,kind:i.kind,share:!!i.share,body:i.body,moves:i.moves,dark:i.shop==='space'||i.shop==='track'}).replace(/</g,'\\u003c')}</script>
<script type="module" src="/mall/js/look.js"></script>
</body></html>
`;};
fs.rmSync(path.join(R,'look'),{recursive:true,force:true});let n=0;for(const i of T.items)if(i.kind!=='link'){w(`${R}/look/${i.id}/index.html`,look(i));n++;}
w(R+'/assets/list.json',JSON.stringify(T.items.filter(i=>i.kind!=='link').map(i=>[i.id,i.name,i.shop])));console.log(n,'pages for things');
