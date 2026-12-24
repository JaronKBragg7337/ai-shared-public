// Canyon Run. A small, separate driving game. The only thing from the mall is assets/summit-semi-tractor.glb, the file its Download button gives anybody.
// Hold the left or right side of the screen (or the arrow keys) to steer. Pick up the crates. Stay on the road.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
const TRUCK='assets/summit-semi-tractor.glb';
const cv=document.getElementById('c'),r=new THREE.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.toneMapping=THREE.NoToneMapping;
const s=new THREE.Scene(),cam=new THREE.PerspectiveCamera(62,1,.1,900);s.fog=new THREE.Fog(0xf9b36b,90,430);
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;},cl=(v,a,b)=>Math.min(b,Math.max(a,v)),PI=Math.PI;
// ---- the road: one long line through the canyon
const RW=7.2,cx=z=>Math.sin(z*.011)*34+Math.sin(z*.027+1)*11,cy=z=>Math.sin(z*.017)*3.2+Math.sin(z*.006+2)*5,dir=z=>Math.atan2(cx(z+1)-cx(z-1),2),slope=z=>Math.atan2(cy(z+1)-cy(z-1),2);
// ---- light and sky
s.add(new THREE.HemisphereLight(0xffe6c8,0xb0645c,2.7));const sun=new THREE.DirectionalLight(0xffe2ae,3.0);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-26,right:26,top:26,bottom:-26,far:120});sun.shadow.bias=-.0006;s.add(sun,sun.target);
const sky=new THREE.Mesh(new THREE.SphereGeometry(700,32,20),new THREE.ShaderMaterial({side:THREE.BackSide,fog:false,depthWrite:false,vertexShader:'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;void main(){float h=p.y;vec3 c=mix(vec3(1.,.72,.42),vec3(.96,.43,.40),smoothstep(0.,.22,h));c=mix(c,vec3(.36,.24,.50),smoothstep(.16,.75,h));vec3 S=normalize(vec3(.42,.17,1.));float d=dot(normalize(p),S);c=mix(c,vec3(1.,.95,.72),smoothstep(.9935,.9945,d));c+=vec3(1.,.55,.2)*pow(max(d,0.),18.)*.35;gl_FragColor=vec4(pow(c,vec3(1.)),1.);}'}));s.add(sky);
const M=(c,o)=>new THREE.MeshLambertMaterial({color:c,flatShading:true,...o});
// ---- the ground: sand that rises into banks, built in long pieces as you drive
const SEG=60,LEN=4,W=[-150,-90,-58,-40,-28,-19,-13,-9,-RW,RW,9,13,19,28,40,58,90,150],H=[34,26,17,8,3.2,1.2,.3,-.05,-.02,-.02,-.05,.3,1.2,3.2,8,17,26,34],pieces=new Map();
const sand=M(0xe58a4e,{vertexColors:true}),rock=[M(0xc9573f),M(0xb34a45),M(0xdd7447)],road=new THREE.MeshLambertMaterial({color:0x5b4252}),line=new THREE.MeshBasicMaterial({color:0xffe3a1}),green=M(0x4f8a5b),wood=M(0xffc34d),band=M(0xffffff);
const noise=(x,z)=>Math.sin(x*.21+z*.07)*Math.cos(z*.13-x*.05)+Math.sin(z*.31+x*.17)*.5;
const strip=(z0,a,b,y,mat)=>{const v=[],ix=[];for(let i=0;i<=SEG/LEN*2;i++){const z=z0+i*LEN/2,d=dir(z),c=Math.cos(d),q=Math.sin(d);for(const k of[a,b])v.push(cx(z)+k*c,cy(z)+y,z-k*q);if(i){const n=i*2;ix.push(n-2,n,n-1,n-1,n,n+1);}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));g.setIndex(ix);g.computeVertexNormals();const m=new THREE.Mesh(g,mat);mat.side=THREE.DoubleSide;m.receiveShadow=true;return m;};
const piece=n=>{seed=n*7919+13;for(let i=0;i<4;i++)rnd();const g=new THREE.Group(),z0=n*SEG,v=[],col=[],ix=[],K=W.length,c=new THREE.Color();
 for(let i=0;i<=SEG/LEN;i++){const z=z0+i*LEN,d=dir(z);for(let k=0;k<K;k++){const far=Math.abs(W[k])>12,x=W[k];const e=far?noise(x,z)*Math.min(5,Math.abs(x)*.07):0,h=cy(z)*(far?Math.max(.4,1-Math.abs(x)/160):1)+H[k]+e-.06;v.push(cx(z)+x*Math.cos(d),h,z-x*Math.sin(d));c.setHSL(.055-.012*Math.min(1,Math.abs(x)/90),.72,.58-.10*Math.min(1,Math.abs(x)/70)+(noise(x*3,z*2))*.02);col.push(c.r,c.g,c.b);}
  if(i)for(let k=0;k<K-1;k++){const a=(i-1)*K+k,b=i*K+k;ix.push(a,b,a+1,a+1,b,b+1);}}
 const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(v,3));q.setAttribute('color',new THREE.Float32BufferAttribute(col,3));q.setIndex(ix);q.computeVertexNormals();const land=new THREE.Mesh(q,sand);land.receiveShadow=true;g.add(land,strip(z0,-RW,RW,.03,road),strip(z0,-RW+.35,-RW+.6,.06,line),strip(z0,RW-.6,RW-.35,.06,line));
 for(let z=z0;z<z0+SEG;z+=10){const m=new THREE.Mesh(new THREE.BoxGeometry(.28,.02,4),line);m.position.set(cx(z),cy(z)+.07,z);m.rotation.set(-slope(z),dir(z),0,'YXZ');g.add(m);}
 const at=(x,z)=>{const d=dir(z);return[cx(z)+x*Math.cos(d),z-x*Math.sin(d)];};
 // mesas, rocks and cactus
 for(let i=0;i<5;i++){const x=(rnd()<.5?-1:1)*(46+rnd()*95),z=z0+rnd()*SEG,[px,pz]=at(x,z),b=9+rnd()*17,h=16+rnd()*34;let y=cy(z)*.5+6;const m=rock[i%3];for(let t=0;t<3;t++){const hh=h*[.46,.34,.2][t],w=b*[1,.82,.7][t],o=new THREE.Mesh(new THREE.CylinderGeometry(w*.9,w,hh,7+(i+t)%3,1),rock[(i+t)%3]);o.position.set(px,y+hh/2,pz);o.rotation.y=rnd()*3;o.castShadow=false;g.add(o);y+=hh;}}
 for(let i=0;i<9;i++){const x=(rnd()<.5?-1:1)*(10.5+rnd()*24),z=z0+rnd()*SEG,[px,pz]=at(x,z),o=new THREE.Mesh(new THREE.DodecahedronGeometry(.4+rnd()*1.3,0),rock[i%3]);o.position.set(px,cy(z)+(Math.abs(x)>19?1.6:.2),pz);o.rotation.set(rnd()*3,rnd()*3,0);o.castShadow=true;g.add(o);}
 for(let i=0;i<6;i++){const x=(rnd()<.5?-1:1)*(11+rnd()*13),z=z0+rnd()*SEG,[px,pz]=at(x,z),c=new THREE.Group(),h=2.2+rnd()*2.2,P=(a,b,y,X,rz=0)=>{const o=new THREE.Mesh(new THREE.CapsuleGeometry(a,b,3,8),green);o.position.set(X,y,0);o.rotation.z=rz;o.castShadow=true;c.add(o);};P(.32,h,h/2,0);P(.2,.7,h*.55,.62,PI/2);P(.2,h*.35,h*.55+h*.2,1.0);if(rnd()<.6){P(.2,.6,h*.42,-.55,PI/2);P(.2,h*.25,h*.42+h*.15,-.9);}c.position.set(px,cy(z)+.1,pz);c.rotation.y=rnd()*6;g.add(c);}
 // the crates to pick up
 g.userData.crates=[];if(n>0)for(let i=0;i<3;i++){const x=[-3.4,3.4,0][(n*2+i)%3],z=z0+10+i*20,[px,pz]=at(x,z),c=new THREE.Group();const a=new THREE.Mesh(new THREE.BoxGeometry(1.5,1.5,1.5),wood),b=new THREE.Mesh(new THREE.BoxGeometry(1.56,.26,1.56),band);a.castShadow=true;c.add(a,b);c.position.set(px,cy(z)+1.5,pz);c.userData={x,z,y:cy(z)+1.5};g.add(c);g.userData.crates.push(c);}
 s.add(g);return g;};
// ---- the truck, straight from the downloaded file. Its wheels are separate parts, so they can roll and steer.
const truck=new THREE.Group();s.add(truck);const G={z:20,x:-3.2,v:0,st:0,yaw:0,crates:0,ready:false,info:null,roll:0,shake:0};let W4={};
const file=await fetch(TRUCK),bytes=await file.arrayBuffer();G.info={file:TRUCK.split('/').pop(),bytes:bytes.byteLength};
await new Promise((ok,no)=>new GLTFLoader().parse(bytes,'',g=>{const o=g.scene;o.traverse(m=>{if(m.isMesh){m.castShadow=true;m.receiveShadow=true;}});for(const n of['wheel_3','wheel_r','wheel_fl','wheel_fr'])W4[n]=o.getObjectByName(n);for(const n of['wheel_fl','wheel_fr']){const w=W4[n];w.rotation.order='YXZ';}const box=new THREE.Box3().setFromObject(o);o.position.z=-(box.min.z+box.max.z)/2;truck.add(o);G.box=box;ok();},no));
// dust and sparks
const N=90,pg=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,0),new THREE.MeshLambertMaterial({color:0xffdcb0,transparent:true,opacity:.34}),N),sp=new THREE.InstancedMesh(new THREE.TetrahedronGeometry(1),new THREE.MeshBasicMaterial({color:0xfff0a8}),40),D=[...Array(N)].map(()=>({t:9})),Sx=[...Array(40)].map(()=>({t:9}));pg.frustumCulled=sp.frustumCulled=false;s.add(pg,sp);let di=0,O=new THREE.Object3D();
const key={l:0,r:0};addEventListener('keydown',e=>{if(/Left|a$/.test(e.key))key.l=1;if(/Right|d$/.test(e.key))key.r=1;});addEventListener('keyup',e=>{if(/Left|a$/.test(e.key))key.l=0;if(/Right|d$/.test(e.key))key.r=0;});
cv.addEventListener('pointerdown',e=>{key.l=+(e.clientX<innerWidth/2);key.r=1-key.l;});for(const q of['pointerup','pointercancel'])addEventListener(q,()=>{key.l=key.r=0;});
const size=()=>{if(G.held)return;r.setPixelRatio(Math.min(2,devicePixelRatio));r.setSize(innerWidth,innerHeight,false);cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();};addEventListener('resize',size);size();
const hN=document.getElementById('n'),hV=document.getElementById('v');let T=0,cA=null;
const step=dt=>{T+=dt;const off=Math.max(0,Math.abs(G.x)-RW+1.2),top=off>0?13:27;G.v+=cl(top-G.v,-14*dt,7*dt);G.st+=((key.r-key.l)*-1-G.st)*Math.min(1,dt*5);
 // x is measured across the road, + is to your left
 G.x+=G.st*dt*(3+G.v*.30);G.x=cl(G.x,-10.5,10.5);G.z+=G.v*dt;const z=G.z,d=dir(z),px=cx(z)+G.x*Math.cos(d),pz=z-G.x*Math.sin(d),bump=off>0?Math.sin(T*31)*.05:Math.sin(T*17)*.012;
 G.yaw+=(d+G.st*.20-G.yaw)*Math.min(1,dt*7);truck.position.set(px,cy(z)+.05+bump,pz);truck.rotation.set(-slope(z),G.yaw,G.st*.035*G.v/27+Math.sin(T*2.3)*.006,'YXZ');
 G.roll+=G.v*dt/.52;for(const n in W4){W4[n].rotation.x=G.roll;}for(const n of['wheel_fl','wheel_fr'])W4[n].rotation.y=G.st*.38+(dir(z+12)-d)*.9;
 for(const[n,g]of pieces)for(const c of g.userData.crates){const u=c.userData;c.rotation.y=T*1.4+u.z;c.position.y=u.y+Math.sin(T*3+u.z)*.15;if(c.visible&&Math.abs(u.z-(z+3))<3.2&&Math.abs(u.x-G.x)<2.2){c.visible=false;G.crates++;hN.textContent=G.crates;for(const q of Sx.filter(q=>q.t>.7).slice(0,14))Object.assign(q,{t:0,x:c.position.x,y:c.position.y,z:c.position.z,a:(rnd()-.5)*9,b:3+rnd()*7,c:G.v*.8+rnd()*8});}}
 for(let k=0;k<(off>0?3:1);k++){const q=D[di=(di+1)%N],sd=(k+di)%2?1:-1;Object.assign(q,{t:0,x:px-Math.sin(G.yaw)*3.6+Math.cos(G.yaw)*sd,y:cy(z)+.25,z:pz-Math.cos(G.yaw)*3.6-Math.sin(G.yaw)*sd,s:.08+rnd()*.12+(off>0?.2:0)});}
 D.forEach((q,i)=>{q.t+=dt;const k=q.t/1.1;O.position.set(q.x||0,(q.y||0)+k*.9,q.z||0);O.rotation.set(i,q.t,0);O.scale.setScalar(k<1?(q.s||0)*(1+k*3)*(1-k):0);O.updateMatrix();pg.setMatrixAt(i,O.matrix);});pg.instanceMatrix.needsUpdate=true;
 Sx.forEach((q,i)=>{q.t+=dt;const k=q.t/.7;if(k<1){q.x+=q.a*dt;q.y+=q.b*dt;q.z+=q.c*dt;q.b-=14*dt;}O.position.set(q.x||0,q.y||0,q.z||0);O.rotation.set(q.t*9,i,0);O.scale.setScalar(k<1?.28*(1-k):0);O.updateMatrix();sp.setMatrixAt(i,O.matrix);});sp.instanceMatrix.needsUpdate=true;
 const n=Math.floor(z/SEG);for(let i=n-1;i<=n+7;i++)if(!pieces.has(i))pieces.set(i,piece(i));for(const[i,g]of pieces)if(i<n-1){s.remove(g);g.traverse(o=>o.geometry?.dispose());pieces.delete(i);}
 hV.textContent=Math.round(G.v*2.237);
 // the camera rides behind, a little to one side
 const back=G.cam||{r:10.5,a:0,h:4.2},a=G.yaw*.55+d*.45+PI+back.a,want=new THREE.Vector3(px+Math.sin(a)*back.r,cy(z)+back.h,pz+Math.cos(a)*back.r);if(!cA)cA=want;cam.position.copy(want);const ah=G.cam?.ahead??5;cam.lookAt(px+Math.sin(d)*ah,cy(z+ah)+(G.cam?.up??1.7),pz+Math.cos(d)*ah);
 sun.position.set(px+26,cy(z)+22,pz+17);sun.target.position.set(px,cy(z),pz+4);sky.position.copy(cam.position);r.render(s,cam);};
G.step=step;G.key=key;G.r=r;G.camera=cam;G.truck=truck;G.wheels=W4;G.ready=true;window.game=G;G.next=()=>{let b=null;for(const g of pieces.values())for(const c of g.userData.crates)if(c.visible&&c.userData.z>G.z+5&&(!b||c.userData.z<b.z))b=c.userData;return b;};
let last=0;r.setAnimationLoop(t=>{if(G.held)return;const dt=Math.min(.05,(t-last)/1000||.016);last=t;step(dt);});
