// finds leaving times and traffic gaps so that nothing on the road ever touches
import * as S from '../site/road/js/story.js'; const T=48,DT=.8,N=96/DT;
const body=(q,k)=>{const o=[];const add=(x,y)=>o.push(x,y);if(k==='car'){for(let d=1.5;d>=-1.5;d-=1.5)add(q.x+Math.cos(q.h)*(d-1.7),q.y+Math.sin(q.h)*(d-1.7));return o;}const fi=k==='semi'?5.55:4.35,L=k==='semi'?16.1:k==='flat'?14.6:12.2;for(let d=.6;d>-fi;d-=1.6)add(q.x+Math.cos(q.h)*d,q.y+Math.sin(q.h)*d);const kx=q.x-Math.cos(q.h)*fi,ky=q.y-Math.sin(q.h)*fi;for(let d=0;d<=L;d+=1.6)add(kx-Math.cos(q.hR)*d,ky-Math.sin(q.hR)*d);return o;};
// frames[i] = list of {x,b} for a repeating route at clock i*DT
const film=(r,k,per,ph=0)=>{const F=[];for(let i=0;i<N;i++){const L=[];for(let n=-16;n<=16;n++){const q=r.at(i*DT-ph-n*per);if(q)L.push({x:q.x,b:body(q,k)});}F.push(L);}return{F,k};};
const need=(a,b)=>(a==='car'?1.05:1.32)+(b==='car'?1.05:1.32)+.05;
const hit=(A,B,sh=0,stop=1e9,twin=false)=>{let c=0;const m2=need(A.k,B.k)**2,s=Math.round(sh/DT);for(let i=0;i<N;i++){const b=B.F[((i-s)%N+N)%N];for(const p of A.F[i])for(const q of b){if((p===q&&A!==B)||(p===q&&s===0&&!twin)||Math.abs(p.x-q.x)>42)continue;let h=false;for(let a=0;a<p.b.length&&!h;a+=2)for(let e=0;e<q.b.length;e+=2)if((p.b[a]-q.b[e])**2+(p.b[a+1]-q.b[e+1])**2<m2){h=true;break;}if(h&&++c>stop)return c;}}return c;};
let best=null;const t0=Date.now();const memo={};const get=(k,f)=>memo[k]??=f();
const wt=get('wt',()=>['log','flat','semi'].map(k=>film(S.WEST_T,k,T))),wc=film(S.WEST_C,'car',T),ec=film(S.EAST_C,'car',T);
const rg=(a,b,d)=>{const o=[];for(let x=a;x<=b+1e-6;x+=d)o.push(Math.round(x*10)/10);return o;};
// 1. truck mixes that clear each other
const mains=[];for(const a of[483,486])for(const d of rg(501.5,509,1.5)){const r=S.mkSEMI(a,d),Se=film(r,'semi',T);if(hit(Se,Se,0,0))continue;for(const l of rg(131,166,2.5)){const L=get('l'+l,()=>film(S.mkLOG(l),'log',T));if(hit(L,Se,0,0))continue;for(const f of rg(287,320,2.5)){const F=get('f'+f,()=>film(S.mkFLAT(f),'flat',T));if(hit(F,Se,0,0)||hit(L,F,0,0))continue;mains.push({l,f,a,d,L,F,Se,DK:S.dockAt(r)});}}}
console.log('clear truck mixes',mains.length,((Date.now()-t0)/1000).toFixed(0)+'s');
// 2. fit the buyers' cars, then the through traffic
for(const m of mains.sort((x,y)=>x.l+x.f+x.d*2-y.l-y.f-y.d*2)){if(Date.now()-t0>54000||best?.cost===0)break;let bb=null;
 for(const ea of[42,40,38,36,44])for(const ed of[101,103.5,106,108.5,111]){const k=m.DK+'/'+ea+'/'+ed,b0=get('b0'+k,()=>film(S.mkBUY(931.45,m.DK,ea,ed),'car',96)),b1=get('b1'+k,()=>film(S.mkBUY(937.25,m.DK,ea,ed),'car',96,48));let c=hit(b0,b1);for(const M of[m.L,m.F,m.Se]){if(bb&&c>=bb.c)break;c+=hit(M,b0)+hit(M,b1);}if(!bb||c<bb.c)bb={c,ea,ed,b0,b1};if(!c)break;}
 if(bb.c>3||(best&&bb.c>=best.cost))continue;const M=[m.L,m.F,m.Se,bb.b0,bb.b1],vs=[wc,wc,wc,ec,ec],free=(V)=>{const o=[];for(let p=0;p<T;p+=.8){let c=0;for(const q of M){c+=hit(q,V,p,3);if(c>3)break;}if(c<=3)o.push([p,c]);}return o.sort((x,y)=>x[1]-y[1]);};
 const pick=[];let cost=bb.c;const fr={};for(let i=0;i<5;i++){const V=vs[i],id=[0,0,0,1,1][i],l=fr[id]??=free(V);let bst=[null,99];for(const[p,c]of l){let q=c;for(let j=0;j<i&&q<bst[1];j++)if(pick[j]!==null){const sh=((p-pick[j])%T+T)%T;q+=hit(vs[j],V,sh,3,true);}for(let j=0;j<i;j++)if(vs[j]===V&&pick[j]!==null){const g=Math.abs(p-pick[j]),w=Math.min(g,T-g);q+=w<9?(9-w)*.3:0;}if(q<bst[1])bst=[p,q];if(!q)break;}if(bst[1]>=1.6){pick.push(null);cost+=1;}else pick.push(Math.round(bst[0]*10)/10);}
 if(!best||cost<best.cost){best={cost,trucks:bb.c,log:m.l,flat:m.f,arr:m.a,dep:m.d,ea:bb.ea,ed:bb.ed,pass:pick};console.log(JSON.stringify(best),((Date.now()-t0)/1000).toFixed(0)+'s');}}
