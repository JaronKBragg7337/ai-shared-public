// Do trucks ever drive through each other? Do people and parts jump? node check.mjs
import * as S from '../site/road/js/story.js'; const {T}=S;
const f=x=>Math.round(x*10)/10; for(const[n,r]of Object.entries({LOG:S.LOG,FLAT:S.FLAT,SEMI:S.SEMI,B0:S.BUYER[0]}))console.log(n,'t',f(r.t0),'to',f(r.t1),'stops',r.P.filter(p=>p.stop).map(p=>[f(p.x),'arr',f(p.stop.at),'dep',p.stop.dep,p.stop.late?'LATE '+f(p.stop.late):'']).join(' | '));
console.log('store dock at',S.DK,'west trucks take',f(S.WEST_T.t1),'cars',f(S.EAST_C.t1));
// bodies as chains of discs
const body=(q,k)=>{const o=[];const add=(x,y)=>o.push([x,y]);if(k==='car'){for(let d=1.5;d>=-1.5;d-=1.5)add(q.x+Math.cos(q.h)*(d-1.7),q.y+Math.sin(q.h)*(d-1.7));return o;}const fi=k==='semi'?5.55:4.35,L=k==='semi'?16.1:k==='flat'?14.6:12.2;for(let d=.6;d>-fi;d-=1.6)add(q.x+Math.cos(q.h)*d,q.y+Math.sin(q.h)*d);const kx=q.x-Math.cos(q.h)*fi,ky=q.y-Math.sin(q.h)*fi;for(let d=0;d<=L;d+=1.6)add(kx-Math.cos(q.hR)*d,ky-Math.sin(q.hR)*d);return o;};
const V=[];const add=(r,k,ph,name,per=T)=>{for(let n=-30;n<30;n++)V.push({r,k,off:ph+n*per,name});};
add(S.LOG,'log',0,'LOG');add(S.FLAT,'flat',0,'FLAT');add(S.SEMI,'semi',0,'SEMI');add(S.BUYER[0],'car',0,'BUY0',96);add(S.BUYER[1],'car',48,'BUY1',96);for(const[r,k,p]of S.PASS)add(r,k.startsWith('car')?'car':k,p,(r===S.WEST_T?'W-':r===S.WEST_C?'WC-':'EC-')+k+p);
const need=(a,b)=>(a==='car'?1.05:1.32)+(b==='car'?1.05:1.32)-.1;const hits={};for(let t=0;t<96;t+=.4){const L=[];for(const v of V){const q=v.r.at(t-v.off);if(q)L.push({v,b:body(q,v.k),x:q.x,y:q.y});}
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){if(Math.abs(L[i].x-L[j].x)>45)continue;let m=9e9;for(const p of L[i].b)for(const q of L[j].b)m=Math.min(m,Math.hypot(p[0]-q[0],p[1]-q[1]));if(m<need(L[i].v.k,L[j].v.k)){const k=[L[i].v.name,L[j].v.name].sort().join(' x ');(hits[k]??=[]).push([f(t),f(L[i].x),f(L[i].y),f(m)]);}}}
for(const[k,h]of Object.entries(hits))console.log('TOUCH',k,h.length,'e.g.',JSON.stringify(h[0]),JSON.stringify(h[h.length>>1]));if(!Object.keys(hits).length)console.log('no trucks touch');
// jumps in the followed thing
let prev=null,j=0;for(let u=-10;u<S.DK+126;u+=.1){const p=S.focus(0,u);if(!p){if(u<S.DK+120)console.log('LOST at',f(u));continue;}if(prev){const d=Math.hypot(p.x-prev.x,p.y-prev.y);if(d>2.4&&j++<14)console.log('JUMP',f(u),f(d),[p.x,p.y].map(f),'from',[prev.x,prev.y].map(f),S.stage(u).name);}prev=p;}
for(const k of[0,1,2]){let q=null;for(let u=0;u<181;u+=.05){const l=S.log(0,k,u);if(!l){continue;}if(q){const d=Math.hypot(l.x-q.x,l.y-q.y,l.z-q.z);if(d>1.3&&Math.abs(d-3.2)>.4)console.log('LOG JUMP',k,f(u),f(d),l.where);else if(Math.abs(d-3.2)<=.4)console.log('LOG FLIP',k,f(u),f(d),l.where);}q=l;}}
