import sys; sys.path.insert(0,'build/shots_tmp')
from ed import ed
from PIL import Image
for n in('town','world2','ashgrove'): 
    i=Image.open('site/mall/assets/doors/%s.webp'%n); print(n,i.size,i.mode); i.resize((1536,round(1536*i.size[1]/i.size[0])),Image.LANCZOS).save('site/mall/assets/doors/%s-m.webp'%n,quality=88,method=6)
for n in('town-night','world2-night'):
    i=Image.open('site/mall/assets/doors/%s.webp'%n); print(n,i.size,i.mode); i.resize((1152,round(1152*i.size[1]/i.size[0])),Image.LANCZOS).save('site/mall/assets/doors/%s-m.webp'%n,quality=86,method=6)
ed('stage.js',[
("gltf.setDRACOLoader(draco);\n","""gltf.setDRACOLoader(draco);
// A phone gives a page very little room. Once a picture is on the graphics chip its unpacked copy goes away; only the small packed one stays, in case the phone wipes the chip.
const LIVE=new Set(),unpack=async(b,w)=>{const o={premultiplyAlpha:'none',colorSpaceConversion:'none'};if(w)Object.assign(o,{resizeWidth:w,resizeHeight:w,resizeQuality:'high'});const i=await createImageBitmap(b,o);i.src_=b;i.w_=w;return i;};
export function slim(t){const s=t?.source;if(!s?.data?.src_||LIVE.has(t))return t;LIVE.add(t);s.n_=(s.n_||0)+1;t.onUpdate=()=>{s.d_=(s.d_||0)+1;const b=s.data;if(s.d_>=s.n_&&b?.close){s.data={width:b.width,height:b.height,src_:b.src_,w_:b.w_,complete:false};b.close();}};t.addEventListener('dispose',()=>{if(LIVE.delete(t))s.n_--;});return t;}
gltf.register(p=>{if(p.textureLoader.isImageBitmapLoader)p.textureLoader={isImageBitmapLoader:true,load(u,ok,_,bad){fetch(u).then(r=>r.blob()).then(b=>unpack(b)).then(ok,bad);}};return{name:'slim'};});
"""),
("export async function big(url){try{const b=await(await fetch(url)).blob(),i=await createImageBitmap(b,{premultiplyAlpha:'none',colorSpaceConversion:'none'});","export async function big(url,w){try{const i=await unpack(await(await fetch(url)).blob(),w);"),
("for(const x of t)x.dispose();m.dispose();","for(const x of t){x.dispose();x.image.close?.();}m.dispose();"),
("async relight(){const was=this.live;this.live=false;try{","async relight(){const was=this.live;this.live=false;try{await this.refill();"),
(" // is the painted light really there?",""" async refill(){const S=new Map();for(const t of LIVE)if(t.source.data?.complete===false)S.set(t.source,[...(S.get(t.source)||[]),t]);const L=[...S];for(let i=0;i<L.length;i+=6)await Promise.all(L.slice(i,i+6).map(async([s,T])=>{try{s.data=await unpack(s.data.src_,s.data.w_);s.d_=0;for(const t of T){t.needsUpdate=true;this.r.initTexture(t);}}catch{}}));}
 // is the painted light really there?"""),
])
ed('main.js',[("for(let i=0;i<4;i++){await st.relight();","M.trim?.(true);for(let i=0;i<4;i++){await st.relight();")])
ed('doors.js',[("big(A+'doors/'+name+'.webp').then(t=>{","big(A+'doors/'+name+(M.phone?'-m':'')+'.webp').then(slim).then(t=>{")])
ed('stock.js',[
("if(q.mat[k])T.add(q.mat[k]);return st.soon","if(q.mat[k])T.add(q.mat[k]);m.mb=0;for(const t of T){const i=t.image;m.mb+=(i?.width||0)*(i?.height||0)*4*1.34/1048576;slim(t);}m.T=T;return st.soon"),
("  if(lib.size>(M.phone?70:120)){const o=[...lib].filter(([,m])=>m.n&&m.users===0&&M.t-m.used>20).sort((a,b)=>a[1].used-b[1].used).slice(0,8);for(const[k,m]of o){for(const q of m.n){q.geo.dispose();for(const t of['map','normalMap','roughnessMap','metalnessMap'])q.mat[t]?.dispose();}lib.delete(k);}}}",
"""  trim();}
 const ROOM=M.phone?110:420,trim=M.trim=all=>{let sum=0;for(const m of lib.values())sum+=m.mb||0;M.stockMB=sum;if(!all&&sum<ROOM)return;const o=[...lib].filter(([,m])=>m.n&&m.users===0&&(all||M.t-m.used>4)).sort((a,b)=>a[1].used-b[1].used);let n=0;for(const[k,m]of o){if(!all&&(sum<ROOM*.85||++n>8))break;for(const q of m.n)q.geo.dispose();for(const t of m.T||[])t.dispose();sum-=m.mb||0;lib.delete(k);}};"""),
])
ed('people.js',[("new THREE.TextureLoader().loadAsync(DIR+n+'.webp')","(o.pic?o.pic(DIR+n+'.webp'):new THREE.TextureLoader().loadAsync(DIR+n+'.webp'))")])
ed('crew.js',[
("new People(st.s,{material:t=>skin(t,cubeUniform())});","""new People(st.s,{material:t=>skin(t,cubeUniform()),pic:u=>big(u,M.phone?512:0).then(slim)});
 // on a phone, people across the room wear a small picture; the full one is fetched when you are close enough to tell
 const FT=new Map(),full=(n,d,base)=>{if(!M.phone)return base;let f=FT.get(n);if(f)f.d=Math.min(f.d,d);else if(d<4.6){f={d,t:null};FT.set(n,f);big(A+'people/'+n+'.webp').then(t=>{t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return st.soon([slim(t)]).then(()=>{if(FT.get(n)===f)f.t=t;else t.dispose();});}).catch(()=>FT.delete(n));}return f?.t||base;};
 let tidy=0;const letGo=()=>{if(M.t-tidy<1.5&&M.t>tidy)return;tidy=M.t;for(const[n,f]of FT){if(f.d>7.5&&f.t){f.t.dispose();FT.delete(n);}else f.d=99;}};"""),
("b.mesh.material=b.L.mat;b.mm=null;l={ac,","b.mesh.material=b.L.mat;b.mm=null;l={ac,base:b.L.mat.map,"),
("if(Math.hypot(q.x-l.x,q.y-l.y)>.5||l.lt!==M.light)","{const w=full(body,key==='me'||key==='self'?0:Math.hypot(q.x-me.x,q.y-me.y)+Math.abs((q.z||0)-me.z),l.base);if(b.L.mat.map!==w)b.L.mat.map=w;if(b.mm&&b.mm.map!==w)b.mm.map=w;}if(Math.hypot(q.x-l.x,q.y-l.y)>.5||l.lt!==M.light)"),
])
