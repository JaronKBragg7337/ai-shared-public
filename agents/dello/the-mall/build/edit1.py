import re
S='site/mall/js/'
def ed(f,pairs):
    t=open(S+f,encoding='utf8').read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(S+f,'w',encoding='utf8',newline='\n').write(t)
ed('place.js',[
("this.dyn=[];info.solid.forEach(q=>{const[x,y,hx,hy,a]=q,","this.dyn=[];info.solid.forEach(q=>this.box(q));"
 "\n  for(const e of info.esc){const dx=e.b[0]-e.a[0],dy=e.b[1]-e.a[1];e.L=Math.hypot(dx,dy);e.d=[dx/e.L,dy/e.L];}\n  this.zones=info.zones;this.byId=Object.fromEntries(info.zones.map(z=>[z.id,z]));this.graph();}\n // one solid thing: middle, half sizes, turn, bottom, top\n box(q){const[x,y,hx,hy,a]=q,"),
("k=i*1000+j;(this.cell.get(k)||this.cell.set(k,[]).get(k)).push(b);}});\n  for(const e of info.esc){const dx=e.b[0]-e.a[0],dy=e.b[1]-e.a[1];e.L=Math.hypot(dx,dy);e.d=[dx/e.L,dy/e.L];}\n  this.zones=info.zones;this.byId=Object.fromEntries(info.zones.map(z=>[z.id,z]));this.graph();}",
 "k=i*1000+j;(this.cell.get(k)||this.cell.set(k,[]).get(k)).push(b);}}"),
(" route(from,to){",""" // can you walk straight from here to there?
 open(a,b){const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,ox=-dy/l*.32,oy=dx/l*.32;for(let s=.3;s<l;s+=.45){const x=a[0]+dx*s/l,y=a[1]+dy*s/l;if(Math.abs(this.floor(x,y,a[2])-a[2])>.3)return false;for(const k of[-1,1])if(this.blocked(x+ox*k,y+oy*k,a[2]+.5))return false;}return true;}
 // the way for the gold line: it starts where you stand and only uses corners you can really see, so it never sends you backward first
 lead(from,to){const N=this.N,E=this.E,n=N.length,tie=p=>{const L=[];N.forEach((q,i)=>{const d=Math.hypot(q[0]-p[0],q[1]-p[1]);if(Math.abs(q[2]-p[2])<1&&d<13&&q[3]!=='e'&&this.open(p,q))L.push([i,d]);});return L.length?L:[[this.near(...p),1]];};const L=tie(from);let b=Array.isArray(to)?-1:this.node[to];N.push(from);E.push(L);const back=[];if(b<0){b=N.length;N.push(to);E.push([]);for(const[i,d]of tie(to)){E[i].push([b,d]);back.push(i);}if(Math.abs(to[2]-from[2])<1&&this.open(from,to))E[n].push([b,Math.hypot(to[0]-from[0],to[1]-from[1])]);}const p=this.path(n,b).map(i=>N[i].slice(0,3));for(const i of back)E[i].pop();N.length=E.length=n;return p;}
 route(from,to){"""),
])
ed('stock.js',[
(" let busy=0,lightWas=null;",""" // big things on the floor are solid: you walk around a truck, not through it
 const wall=M.solidThing=(e,q)=>{const z=e.it.size,k=e.k||1,h=z[2]*k;if(h+(e.z%UP)<.42||Math.max(z[0],z[1])*k<.35)return;const top=e.z+Math.min(h,2.3),c=Math.cos(e.h),s=Math.sin(e.h),x=e.x+q[0]*c-q[1]*s,y=e.y+q[0]*s+q[1]*c;if(M.place.blocked(x,y,e.z+Math.min(.4,h*.6)))return;if(e.spin){const r=Math.max(z[0],z[1])*k*.42;for(const a of[0,Math.PI/4])M.place.box([x,y,r,r,a,e.z,top]);}else M.place.box([x,y,z[0]*k*.45,z[1]*k*.46,e.h+(q[2]||0)*D2,e.z,top]);};
 for(const e of all)if(!e.mine&&e.s.on==='floor'&&e.it.kind!=='ride'&&e.it.kind!=='person')for(const q of e.copies||[[0,0,0]])wall(e,q);
 // ---- far away, every item is one small picture that turns to face you. All of them together are a single drawing
 const far0=await Promise.all([fetch(A+'far.json').then(r=>r.json()),new THREE.TextureLoader().loadAsync(A+'far.webp')]).catch(()=>null);let cards=null,cardsNew=false;
 if(far0){const[F,t]=far0,P=[],B=[],C=[];t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=2;let n=0;for(const e of all){const f=!e.mine&&e.big<1.75&&F.k[e.id+'|'+(e.pose||0)];if(!f)continue;e.fi=[];const c=Math.cos(e.h),s=Math.sin(e.h),k=e.k||1;for(const q of e.copies||[[0,0,0]]){P.push(e.x+q[0]*c-q[1]*s,e.z+f[2]*k,-(e.y+q[0]*s+q[1]*c));B.push(f[1]*k,f[0]%F.n,Math.floor(f[0]/F.n),Math.min(.35,f[4]*k));C.push(0,0,0);e.fi.push(n++);}}
  const g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([-.5,-.5,0,.5,-.5,0,.5,.5,0,-.5,.5,0],3));g.setIndex([0,1,2,0,2,3]);g.setAttribute('p',new THREE.InstancedBufferAttribute(new Float32Array(P),3));g.setAttribute('b',new THREE.InstancedBufferAttribute(new Float32Array(B),4));g.setAttribute('c',new THREE.InstancedBufferAttribute(new Float32Array(C),3));g.instanceCount=n;
  const m=new THREE.ShaderMaterial({uniforms:{t:{value:t},r:{value:new THREE.Vector2(F.n,F.r)}},vertexShader:'attribute vec3 p,c;attribute vec4 b;uniform vec2 r;varying vec2 u;varying vec3 k;void main(){k=c;vec2 d=cameraPosition.xz-p.xz;d/=max(length(d),.01);vec3 w=p+vec3(d.y,0.,-d.x)*position.x*b.x+vec3(0.,position.y*b.x,0.)+vec3(d.x,0.,d.y)*b.w;u=vec2((b.y+.5+position.x*.97)/r.x,1.-(b.z+.5-position.y*.97)/r.y);gl_Position=c.x+c.y+c.z<=0.?vec4(2.,2.,2.,1.):projectionMatrix*viewMatrix*vec4(w,1.);}',fragmentShader:'varying vec2 u;varying vec3 k;uniform sampler2D t;void main(){vec4 q=texture2D(t,u);if(q.a<.45)discard;gl_FragColor=vec4(q.rgb/max(q.a,.45)*q.a*k,1.);\\n#include <tonemapping_fragment>\\n#include <colorspace_fragment>\\n}'});cards=new THREE.Mesh(g,m);cards.frustumCulled=false;cards.layers.set(1);st.s.add(cards);}
 const six=cubeUniform().value,still=(e,re)=>{if(!e.fi||!cards)return;const on=!e.v&&!e.gone&&!e.away;if(on===e.fon&&!re)return;e.fon=on;const c=cards.geometry.attributes.c;let r=0,g=0,b=0;if(on){M.st.probes.slot(e.i,six);for(const v of six){r+=v.x;g+=v.y;b+=v.z;}r=r/5.7+.004;g/=5.7;b/=5.7;}for(const i of e.fi)c.setXYZ(i,r,g,b);cardsNew=true;};
 let busy=0,lightWas=null;"""),
("blobDirty=true;M.shown?.(e);}","blobDirty=true;still(e);M.shown?.(e);}"),
("for(const e of all){const dx=e.x-x,dy=e.y-y;let d=Math.hypot(dx,dy);e.d=d;","for(const e of all){still(e);const dx=e.x-x,dy=e.y-y;let d=Math.hypot(dx,dy);e.d=d;"),
("for(const e of all)relight(e);}if(blobDirty)drawBlobs();","for(const e of all){relight(e);still(e,1);}}if(cardsNew){cardsNew=false;cards.geometry.attributes.c.needsUpdate=true;}if(blobDirty)drawBlobs();"),
("M.place.free(X,Y,me.z,Math.min(r,.9));if(Math.hypot(x-X,y-Y)>1.4||me.z>3&&!M.place.upper(x,y)){M.hint('There is no room for it here.');return;}",
 "M.place.free(X,Y,me.z,Math.min(r*.9,2.3));if(Math.hypot(x-X,y-Y)>1.6||M.place.blocked(x,y,me.z+.3)||me.z>3&&!M.place.upper(x,y)){M.hint('There is no room for it here.');return;}if(all.some(e=>e.mine&&Math.abs(e.z-me.z)<1&&Math.hypot(e.x-x,e.y-y)<(r+Math.max(e.it.size[0],e.it.size[1])/2)*.72)){M.hint('Something of yours is already standing there. Try a step over.');return;}"),
("F.push(['Download','Not this one. Its license does not let us hand it out.']);","F.push(['Download','Not this one. Its license does not let us hand it out.']);if(it.share)F.push(['Download','A 3D file (.glb). It opens in Blender and most 3D apps and game tools.']);"),
("document.getElementById('bagnote').textContent=mine.length?","document.getElementById('bagnote').textContent=mine.length||hold?"),
("for(const m of[...inside,...out]){","if(hold){const id=hold.id,b=el('button'),i=el('img');i.src=A+'thumb/'+id+'.webp';i.alt='';b.append(i,el('b','',I[id].name),el('span','','In your hands'));b.onclick=()=>card(id);L.append(b);}for(const m of[...inside,...out]){"),
])
ed('doors.js',[
("if(dist<6&&!o.told&&M.started()){o.told=1;M.hint('Keep walking to step into '+o.d.name+'.');}","if(dist<(me.z>1?8:6)&&!o.told&&M.started()){o.told=1;M.hint(me.z>1?'The way into '+o.d.name+' is downstairs, right below you.':'Keep walking to step into '+o.d.name+'.');}"),
])
ed('tri.js',[
("set(out,f[0]+Math.cos(fh)*-.6,f[1]+Math.sin(fh)*-.6,f[2],fh);","set(out,f[0]+Math.cos(fh)*-.6-Math.sin(fh)*5.2,f[1]+Math.sin(fh)*-.6+Math.cos(fh)*5.2,f[2],fh);"),
])
ed('crew.js',[
(" let n=0;const warm=new Set();"," // people step around you instead of walking into your face\n const sideStep=new Map(),around=(k,o)=>{if(me.sit||Math.abs(o.z-me.z)>1){sideStep.delete(k);return;}const c=Math.cos(o.h),s=Math.sin(o.h),dx=me.x-o.x,dy=me.y-o.y,a=dx*c+dy*s,b=-dx*s+dy*c;if(Math.hypot(a,b)>3.4){sideStep.delete(k);return;}let q=sideStep.get(k);if(!q)sideStep.set(k,q=b>0?-1:1);const f=Math.exp(-(a*a)/2.6),need=Math.max(0,1.02+q*b)*f;o.x+=-s*q*need;o.y+=c*q*need;};\n let n=0;const warm=new Set();"),
("o.tint=TINT[o.i??0];o.skip=","if(o.c==='walk'&&!q.cast)around(q.k,o);o.tint=TINT[o.i??0];o.skip="),
("  let x=z.cx+u*c-v*s,y=z.cy+u*s+v*c;","  let x=z.cx+u*c-v*s,y=z.cy+u*s+v*c;") if False else ("let x=z.cx+u*c-v*s,y=z.cy+u*s+v*c;[x,y]=place.free(x,y,z.z,.4);","let x=z.cx+u*c-v*s,y=z.cy+u*s+v*c;[x,y]=place.free(x,y,z.z,.4);const D=place.N[place.node[id]];for(let j=1;j<7&&!place.open(D,[x,y]);j++){const U2=(hash(i+9+j*17,k)-.5)*(z.w-2.4),V2=1.6+hash(i+11+j*13,k)*4;[x,y]=place.free(z.cx+U2*c-V2*s,z.cy+U2*s+V2*c,z.z,.4);}"),
])
ed('main.js',[
("const s=place.i.spots[id],h=s[3]*D2;put(s[0]+Math.cos(h)*3.6,s[1]+Math.sin(h)*3.6,s[2],h);zoneNow=id;}","const s=place.i.spots[id],h=s[3]*D2,[x,y]=place.free(s[0]+Math.cos(h)*3.6,s[1]+Math.sin(h)*3.6,s[2],.45);put(x,y,s[2],h);zoneNow=id;}"),
("[me.x,me.y,me.z]);const L=$('maplist')","[me.x,me.y,me.z,me.h]);const L=$('maplist')"),
("if(best)best.tap();}","if(best){best.tap();return;}\n // nothing right there? Then you tapped a shop: say what it is and offer to walk you over\n let sh=null,sd=60;for(const z of place.zones){const[fx,fy]=[z.cx,z.cy],c=Math.cos(z.r),s=Math.sin(z.r),L=[[0,2.6,z.w*.42]];for(const[u,h,r]of L){const q={x:fx+u*c,y:fy+u*s,z:z.z+h};V.set(q.x,q.z,-q.y).sub(o);const k=V.dot(d);if(k<3||k>sd)continue;if(Math.sqrt(Math.max(0,V.lengthSq()-k*k))<r&&z.id!==zoneNow){sd=k;sh=z;}}}if(sh){const s=SHOPS.find(q=>q.id===sh.id);M.card({title:s.n,sub:sh.floor?'Upstairs':'Ground floor',text:s.d,acts:[['Walk me there',()=>guide(s.id)]]});}}"),
("mapPath={id,target,name:name||M.shopName(id),t:0};redraw();","mapPath={id,target,name:name||M.shopName(id),t:0};redraw();face();"),
("name:'your '+M.items[m.id].name.toLowerCase(),t:0};redraw();","name:'your '+M.items[m.id].name.toLowerCase(),t:0};redraw();face();"),
("function redraw(){if(!mapPath)return;const p=place.route([me.x,me.y,me.z],mapPath.target);","// turn to look down the line, unless you are already looking somewhere yourself\nlet turnTo=null;function face(){const p=mapPath?.p;if(!p||me.ride||me.sit)return;let i=1;while(i<p.length-1&&Math.hypot(p[i][0]-me.x,p[i][1]-me.y)<2)i++;turnTo=Math.atan2(p[i][1]-me.y,p[i][0]-me.x);}\nfunction redraw(){if(!mapPath)return;const p=mapPath.p=place.lead([me.x,me.y,me.z],mapPath.target);"),
("P.push(p[i][0]-dy/l*.11*k,p[i][2]+.035,-(p[i][1]+dx/l*.11*k));","P.push(p[i][0]-dy/l*.19*k,p[i][2]+.035,-(p[i][1]+dx/l*.19*k));"),
("float p=fract(s*.55-t*1.1);float a=smoothstep(1.,.6,abs(e))*(.35+.65*smoothstep(.0,.25,p)*smoothstep(1.,.5,p));gl_FragColor=vec4(vec3(1.25,.80,.30),a*.92);","float g=abs(e),p=fract(s*.9-t*.9+g*.42),v=smoothstep(.0,.05,p)*smoothstep(.42,.36,p),i=smoothstep(.80,.70,g),a=smoothstep(1.,.93,g);gl_FragColor=vec4(mix(vec3(.012,.05,.036),mix(vec3(.60,.33,.07),vec3(1.9,1.25,.48),v),i),a*.95);"),
(" for(const m of M.mods)m.before?.(dt);"," if(turnTo!==null){const d=wrap(turnTo-me.h);me.h+=d*Math.min(1,dt*4);me.pitch=lerp(me.pitch,-.14,Math.min(1,dt*3));if(Math.abs(d)<.02||pts.size||l>.2)turnTo=null;}\n for(const m of M.mods)m.before?.(dt);"),
])
ed('signs.js',[
("g.fillStyle='#c4301c';g.beginPath();g.arc(x,y,W*.024,0,7);g.fill();g.strokeStyle='#fff';g.lineWidth=W*.008;g.stroke();}};","g.save();g.translate(x,y);if(here[3]!==undefined)g.rotate(-here[3]);const r=W*.036;g.fillStyle='#c4301c';g.strokeStyle='#fff';g.lineWidth=W*.012;g.lineJoin='round';g.beginPath();g.moveTo(r*1.25,0);g.lineTo(-r*.8,r*.85);g.lineTo(-r*.35,0);g.lineTo(-r*.8,-r*.85);g.closePath();g.stroke();g.fill();g.restore();}};"),
("draw(H*.335,0);draw(H*.72,1);","draw(H*.335,0);draw(H*.72,1);{const f=W*.036,y=H*.965;let x=W*.05;g.textAlign='left';g.font=`600 ${f}px ${F}`;for(const[c,t]of[...(here?[['#c4301c','You']]:[]),['#8c3b24','World doors'],['#2b5a6b','Fountain']]){g.fillStyle=c;g.beginPath();g.arc(x+f*.4,y,f*.42,0,7);g.fill();g.fillStyle='#2b2118';g.fillText(t,x+f*1.1,y+f*.04);x+=f*1.1+g.measureText(t).width+f*1.1;}}"),
])
t=open('site/mall/mall.css',encoding='utf8').read()
for a,b in [
("header>*{pointer-events:auto;","header::before{content:'';position:fixed;left:0;right:0;top:0;height:calc(env(safe-area-inset-top,0px) + 92px);background:linear-gradient(rgba(8,20,14,.62),rgba(8,20,14,.30) 55%,transparent);z-index:-1}header>*{pointer-events:auto;"),
("#place{position:fixed;left:16px;right:16px;top:20%;","#place{position:fixed;left:16px;right:16px;bottom:calc(214px + var(--safe));"),
("overflow:hidden;text-overflow:ellipsis;white-space:nowrap}\n#act","overflow:hidden;text-wrap:balance}footer:has(#tribtn:not([hidden])) #where{font-size:19px;line-height:1}footer:has(#tribtn:not([hidden])) button:not(#where){padding:0 12px}\n#act"),
("background:rgba(248,240,223,.14);box-shadow:inset 0 0 0 2px rgba(248,240,223,.42);opacity:0;","background:rgba(12,30,23,.34);box-shadow:inset 0 0 0 3px rgba(248,240,223,.85),0 0 0 1.5px rgba(12,30,23,.45);opacity:0;"),
("background:rgba(248,240,223,.75)}","background:rgba(248,240,223,.95);box-shadow:0 1px 5px rgba(8,20,14,.5)}"),
]:
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
open('site/mall/mall.css','w',encoding='utf8',newline='\n').write(t)
