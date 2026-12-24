J='C:/Users/lilli/AI-Shared/agents/dello/the-mall-outside/'
def ed(f,L):
    s=open(J+f,encoding='utf8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(J+f,'w',encoding='utf8',newline='').write(s.replace('\n',nl))
ed('site/mall/js/outside.js',[
("const TAIL='\\n#include <tonemapping_fragment>","// needles and leaves are cut out softly. The page keeps its first picture behind the canvas, so a half-covered dot must still count as solid, or that picture shines through as gold dots and pale rims\nexport const CUT={alphaToCoverage:true,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.ZeroFactor,blendSrcAlpha:THREE.OneFactor,blendDstAlpha:THREE.OneFactor};\n// what the sky gives to leaves: after dark a little of the town's light is in it, or green turns navy\nconst LEAF='vec3 leafSky(){float l=dot(uSky,vec3(.25,.60,.15));return mix(uSky,vec3(1.02,1.,.86)*l*1.9,.78*uNight);}';\nconst TAIL='\\n#include <tonemapping_fragment>"),
("vertexColors:true,side:2,alphaToCoverage:true,","vertexColors:true,side:2,...CUT,"),
("varying vec2 vO;uniform sampler2D t;'+LIGHT+`","varying vec2 vO;uniform sampler2D t;'+LIGHT+LEAF+`"),
("  vec3 li=uSky*(1.+.6*uNight)*ao*mix(.42,1.,up)+","  vec3 li=(bark?uSky*(1.+.6*uNight):leafSky())*ao*mix(.42,1.,up)+"),
("const s=q[4]||1;M4.compose(new THREE.Vector3(q[0],q[2],-q[1]),Q.setFromAxisAngle(Y,q[3]||0),new THREE.Vector3(s,s,s));","const s=q[4]||1,k=Array.isArray(s)?s:[s,s,s];M4.compose(new THREE.Vector3(q[0],q[2],-q[1]),Q.setFromAxisAngle(Y,q[3]||0),new THREE.Vector3(...k));"),
("export async function shapes(){","""// ---- clipped hedges: one long body with two thin layers of leaves over it, and snow lying on top. The leaves and the lumps follow the place in the world, so pieces join without a seam and nothing repeats in step
const HP=[[-.90,0,-1,-.05],[-1,.28,-1,.02],[-.97,.66,-1,.10],[-.86,.92,-.72,.70],[-.52,1.03,-.18,1],[0,1.05,0,1],[.52,1.03,.18,1],[.86,.92,.72,.70],[.97,.66,1,.10],[1,.28,1,.02],[.90,0,1,-.05]];
function hedgeShape(seg,prof,shells){const P=[],N=[],C=[],I=[],rings=[[-1,2],[-1,1]];for(let i=0;i<=seg;i++)rings.push([i/seg*2-1,0]);rings.push([1,1],[1,2]);const n=prof.length;let arc=[0];for(let j=1;j<n;j++)arc.push(arc[j-1]+Math.hypot((prof[j][0]-prof[j-1][0])*.45,(prof[j][1]-prof[j-1][1])*.9));
 for(let k=0;k<shells;k++){const b=P.length/3;for(const[x,cap]of rings)prof.forEach((q,j)=>{P.push(x*.5,q[1],-q[0]);N.push(0,q[3],-q[2]);C.push(k,cap,arc[j]);});for(let i=0;i<rings.length-1;i++)for(let j=0;j<n-1;j++){const o=b+i*n+j;I.push(o,o+n,o+1,o+1,o+n,o+n+1);}}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('hk',new THREE.Float32BufferAttribute(C,3));g.setIndex(I);return g;}
export const hedges=()=>[hedgeShape(5,HP,3),hedgeShape(2,[0,2,3,5,7,8,10].map(i=>HP[i]),1)];
/** iC = metres along the hedge where this piece starts, and whether its left and right ends are open ends */
export function hedgeMat(){return new THREE.ShaderMaterial({uniforms:uni({t:{value:tex('hedge',{aniso:4})}}),side:0,...CUT,
 vertexShader:'attribute vec4 iA;attribute vec3 iC,iL,hk;varying vec3 vW,vN,vL,vK;varying vec4 vA;varying vec2 vU;'+LIGHT+`
 void main(){vA=iA;vL=iL;vec3 S=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz)),q=position*S,n=normal;float e=sign(position.x),end=e<0.?iC.y:iC.z,cap=hk.y*end;
  if(cap>0.){float f=cap>1.5?0.:.80;q.x+=e*(cap>1.5?.13:.10);q.yz=vec2(S.y*.46,0.)+(q.yz-vec2(S.y*.46,0.))*f;n=normalize(mix(n,vec3(e,.12,0.),cap>1.5?1.:.62));}
  n=normalize(n);mat3 R=mat3(instanceMatrix[0].xyz/S.x,instanceMatrix[1].xyz/S.y,instanceMatrix[2].xyz/S.z);vN=R*n;vU=vec2(iC.x+q.x+S.x*.5,cap>0.?hk.z+(1.-(cap>1.5?0.:.8))*.4:hk.z);
  vec4 w=modelMatrix*instanceMatrix*vec4(q/S,1.);float hi=q.y/S.y,l=(vn(w.xz*1.1+3.)-.5)*.13+(vn(vec2(vU.x*2.9,hk.z*3.1+iL.x))-.5)*.085;w.xyz+=vN*(l*smoothstep(.0,.25,hi)+hk.x*.021);w.y+=smoothstep(.5,1.,hi)*(vn(w.xz*2.3)-.5)*.07;vW=w.xyz;vK=vec3(hk.x,q.y,cap);gl_Position=projectionMatrix*viewMatrix*w;}`,
 fragmentShader:'varying vec3 vW,vN,vL,vK;varying vec4 vA;varying vec2 vU;uniform sampler2D t;'+LIGHT+LEAF+`
 void main(){vec3 N=normalize(vN);vec2 q=vK.z>.5?vec2(dot(vW.xz,normalize(vec2(-N.z,N.x)+1e-4)),vK.y):vU;q/=.62;vec4 a=texture2D(t,q),b=texture2D(t,q.yx*.87+vec2(.37,.61));float m=clamp((vn(vU*1.55+vA.w*0.)-.5)*3.2+.5+(b.a-a.a)*.8,0.,1.);vec4 c=mix(a,b,smoothstep(.35,.65,m));float h=c.a;
  float sn=N.y*.92+(vn(vW.xz*4.3)-.5)*.55+(vn(vW.xz*15.)-.5)*.26+(h-.6)*.34;sn=smoothstep(.40,.56,sn)*vA.x;float lo=vK.y;
  float al=1.;if(vK.x>.5){float th=vK.x>1.5?.80:.60;al=max(clamp((h-th)/max(fwidth(h),.02)+.5,0.,1.),sn*(.35+.65*step(.5,sn)));if(al<.08)discard;}
  float ao=mix(.42,1.,h)*mix(.40,1.,smoothstep(-.02,.42,lo))*(vK.x<.5?.80:1.);ao=mix(ao,1.,sn*.85);
  vec3 col=c.rgb*mix(vec3(.92,1.,.90),vec3(1.10,1.02,.86),vn(vW.xz*.8+vW.y));float sp=vn(vW.xz*42.);vec3 snow=vec3(.62,.66,.74)*(.90+.14*vn(vW.xz*7.)+.06*sp);col=mix(col,snow,sn);
  float up=N.y*.5+.5,nl=dot(N,SD);vec3 sky=mix(leafSky(),uSky*(1.+.35*uNight),sn),Ld=normalize(vL-vW);
  vec3 li=sky*ao*mix(.42,1.,up)+uSun*vA.y*max(nl*.80+.12,0.)*mix(.5,1.,ao)+(uSky*.16+uSun*.14)*(1.-up)*ao+uLamp*uNight*vA.z*(.30+.80*max(dot(N,Ld),0.))*ao;
  gl_FragColor=vec4(haze(col*li,distance(cameraPosition,vW)),al);`+TAIL+'}'});}
export async function shapes(){"""),
])
ed('site/mall/js/yard.js',[
("two(J.plants.filter(q=>q[0]==='bush'),'bush',pm,9);","{const[a,b]=O.hedges(),hm=O.hedgeMat();S.hedge=a;S.hedge_far=b;two((J.hedge||[]).map(q=>['hedge',...q]),'hedge',hm,8);}"),
("const FM={side:2,alphaToCoverage:true,","const FM={side:2,...O.CUT,"),
])
ed('build/outside/o_layout.py',[
("def bushes():\n    L=[]; R=random.Random(8)\n","""def hedges():
    \"\"\"clipped hedges, cut into pieces of about a metre and a half: [x,y,z,heading,[length,height,half width],[metres along,left end,right end]]\"\"\"
    L=[]
    for k,(F,a,b,z,w,h) in enumerate(((LOT,(-21.2,86.9),(24.6,86.9),.0,.95,1.02),(LOT,(28.6,48.0),(28.6,84.6),.0,.95,1.0),(YARD,(-20.6,60.8),(20.2,60.8),.10,.84,.82),(YARD,(22.2,47.4),(22.2,58.6),.10,.80,.80),(MAIN,(8.35,37.3),(8.35,43.2),.06,.86,.78),(MAIN,(-8.35,43.2),(-8.35,37.3),.06,.86,.78))):
        T=math.hypot(b[0]-a[0],b[1]-a[1]); n=round(T/1.5); d=((b[0]-a[0])/T,(b[1]-a[1])/T); hd=heading(F,*d)
        for i in range(n): X,Y=world(F,a[0]+d[0]*T*(i+.5)/n,a[1]+d[1]*T*(i+.5)/n); L.append([X,Y,z,hd,[T/n,h,w/2],[k*31.7+T*i/n,1 if i==0 else 0,1 if i==n-1 else 0]])
    return L
def bushes():
    L=[]; R=random.Random(8); return L      # clipped hedges stand here now
"""),
])
ed('build/mall_outside.py',[
("    if bushes:\n        for i in range(4): X,Y_,_=P3(s*(x+1.15),F+1.6+i*1.95); PLANTS.append(['bush',X,Y_,.10,i*1.9+s,1.05+.12*(i%2)])\n",""),
("    print('STAND-INS',n)","""    bm=bmesh.new()
    for x,y,z,h,(l,t,w),_ in OL.hedges(): bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((x,y,z+t*.49))@Matrix.Rotation(h,4,'Z')@Matrix.Diagonal((l,w*1.9,t*.98,1)))
    me=bpy.data.meshes.new('hedge'); bm.to_mesh(me); bm.free(); me.materials.append(bpy.data.materials.get('hedge') or bpy.data.materials.new('hedge')); sc.collection.objects.link(bpy.data.objects.new('cast',me)); print('STAND-INS',n)"""),
("    if n=='cars': b.inputs","    if n=='hedge': b.inputs['Base Color'].default_value=(.06,.08,.05,1); return True\n    if n=='cars': b.inputs"),
("    J['fill']=[[f(q) for q in t] for t in OL.fill()];","    J['hedge']=[]\n    for x,y,z,h,s,c in OL.hedges(): l,p=lampy(x,y,1); J['hedge'].append([f(x),f(y),f(z,3),f(h,3),[f(q,3) for q in s],[f(q) for q in c],[1,f(sun(x,y,z)),l,0],p])\n    J['fill']=[[f(q) for q in t] for t in OL.fill()];"),
])
