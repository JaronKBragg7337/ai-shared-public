# things made to hang get a little brass stand when they are on a table. python build/hangers.py
import os
for R in('the-mall','the-mall-next'):
    p='C:/Users/lilli/AI-Shared/agents/dello/%s/site/mall/js/stock.js'%R; s=open(p,encoding='utf8').read()
    a=" function show(e){if(e.v||e.gone)return;const v=make(e.id,e.copies,e.pose);if(!v)return;e.v=v;v.g.position.set(e.x,e.z,-e.y);"
    b=""" // made to hang: on a table these get a small brass stand with a hook
 const HANG=/^(paper-star-lantern|winter-wreath)$/,brass=new THREE.MeshStandardMaterial({color:0xb98d46,metalness:1,roughness:.32}),stands=new Map();
 const hanger=(it,v)=>{let g=stands.get(it.id);if(!g){const[,d,h]=it.size,b=d/2+.03,y=h+.03,c=new THREE.CatmullRomCurve3([[0,.01,-b],[0,y*.5,-b],[0,y*.96,-b],[0,y+.045,-b*.72],[0,y+.055,-b*.3],[0,y+.02,.004],[0,y-.012,.016]].map(p=>new THREE.Vector3(...p)),false,'centripetal'),base=new THREE.CylinderGeometry(.085,.09,.012,40);base.translate(0,.006,-b);stands.set(it.id,g=[new THREE.TubeGeometry(c,48,.0055,10),base]);}const m=itemStand(v.ac);for(const q of g){const o=new THREE.Mesh(q,m);o.name='stand';o.layers.set(1);o.position.y=-.03;v.g.add(o);}const f=v.free;v.free=()=>{m.dispose();f();};};const itemStand=ac=>mats(brass,ac);
 function show(e){if(e.v||e.gone)return;const v=make(e.id,e.copies,e.pose);if(!v)return;e.v=v;const hk=HANG.test(e.id)&&e.s.on!=='hang'&&e.s.on!=='wall';if(hk)hanger(e.it,v);v.g.position.set(e.x,e.z+(hk?.03:0),-e.y);"""
    if b in s: print(R,'has it'); continue
    assert s.count(a)==1,(R,s.count(a)); open(p,'w',encoding='utf8',newline='\n').write(s.replace(a,b)); print(R,'ok')
