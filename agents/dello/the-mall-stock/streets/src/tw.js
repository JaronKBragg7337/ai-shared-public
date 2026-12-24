// Ashgrove draws with its own small engine. This turns pieces of it into three.js objects so s_grab.mjs can save them.
const TH=await import('/__local/C:/Users/lilli/AI-Shared/agents/codex-desk/tidemark/node_modules/three/build/three.module.js');export {TH};
const MM=new Map();
export function mat(m){if(MM.has(m))return MM.get(m);let map=null;const s=m.tex&&m.tex.__src||m.c;if(s){const c=document.createElement('canvas');c.width=s.width;c.height=s.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(s,0,0);const d=g.getImageData(0,0,c.width,c.height);
  // the alpha channel holds roughness there; read the colours back unspoiled and make it solid
  if(!m.cutout){let src=d;try{const g2=s.getContext&&s.getContext('2d');if(g2)src=g2.getImageData(0,0,c.width,c.height);}catch{}for(let i=0;i<src.data.length;i+=4){d.data[i]=src.data[i];d.data[i+1]=src.data[i+1];d.data[i+2]=src.data[i+2];d.data[i+3]=255;}}g.putImageData(d,0,0);map=new TH.CanvasTexture(c);map.wrapS=map.wrapT=1000;}
 const q=new TH.MeshStandardMaterial({map,vertexColors:true,roughness:.8,metalness:m.metal||0,side:m.twoSided?2:0,alphaTest:m.cutout?.4:0});q.name='t_'+m.name;MM.set(m,q);return q;}
export function conv(builders,box,skip=/shadowBlob|wallShade/){const g=new TH.Group();for(const B of [].concat(builders))for(const[k,b]of B.buckets){const m=b.mat||b.material||k;if(!m||skip.test(m.name||'')||m.decal)continue;const P=[],N=[],U=[],C=[];for(let i=0;i<b.idx.length;i+=3){const q=[b.idx[i],b.idx[i+1],b.idx[i+2]];if(box){const c=[0,1,2].map(a=>(b.pos[q[0]*3+a]+b.pos[q[1]*3+a]+b.pos[q[2]*3+a])/3);if(c[0]<box[0]||c[1]<box[1]||c[2]<box[2]||c[0]>box[3]||c[1]>box[4]||c[2]>box[5])continue;}for(const j of q){P.push(b.pos[j*3],b.pos[j*3+1],b.pos[j*3+2]);N.push(b.nor[j*3],b.nor[j*3+1],b.nor[j*3+2]);U.push(b.uv[j*2],b.uv[j*2+1]);C.push(b.col[j*4]**2,b.col[j*4+1]**2,b.col[j*4+2]**2);}}
  if(!P.length)continue;const G=new TH.BufferGeometry();for(const[n,a,s]of[['position',P,3],['normal',N,3],['uv',U,2],['color',C,3]])G.setAttribute(n,new TH.Float32BufferAttribute(a,s));const e=new TH.Mesh(G,mat(m));e.name=m.name||'m';g.add(e);}
 // stand it at the origin
 const bb=new TH.Box3().setFromObject(g),c=bb.getCenter(new TH.Vector3());g.children.forEach(q=>q.geometry.translate(-c.x,-bb.min.y,-c.z));return g;}
export function furn(kind,p){const b=new TOWN.Builder();TOWN.FURN[kind].build(b,p||{});return conv(b);}
export function prop(name,...a){const b=new TOWN.Builder(),d=new TOWN.Builder(),W=TOWN.World,s={};for(const k of ['colliders','assets','lamps'])s[k]=W[k].length;const f=TOWN.Props[name];f.length&&/^\(?function\s*\(b, dt|^function \(b, dt/.test(f.toString())?f(b,d,...a):f(b,...a);for(const k in s)W[k].length=s[k];return conv([b,d]);}
export const near=(id)=>TOWN.World.assets.filter(a=>a.id===id)[0];
export function chunk(box){return conv(window.__B,box);}
