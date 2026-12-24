# The Defender, courthouse: put it together.  blender -b --python build.py -- [court,hall,front,jury]   -> out/house.blend, a/house/*.glb, js data
import sys,os,time,json,math; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True; T0=time.time()
import bpy,numpy as np; A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; WHAT=(A[0] if A else 'court,hall,front,jury').split(',')
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; ROOT=HERE+'/../'; OUT=ROOT+'out/stage/'
from kit import *; import kit; from parts import k,LAMP; import court,hall,front,jury
LM=dict(court=2048,hall=2048,front=2048,jury=1024)
for n,m in(('court',court),('hall',hall),('front',front),('jury',jury)):
    if n in WHAT: k.S=[M.Identity(4)]; m.build()
print('SHAPES',len(k.F),round(time.time()-T0,1),'s')
MT={}
def mat(n):
    if n not in MT: MT[n]=bpy.data.materials.new(n)
    return MT[n]
SLIM={'vc','glow','glass'}   # these carry no picture, so the phone's file does not need to say where on one they sit
def mesh(name,F,piv=(0,0,0),uvs=None,slim=False):
    """one object from a list of faces; corners shared inside a smooth group only"""
    key={}; v=[]; fs=[]; px,py,pz=piv; mats=[]; mi=[]; 
    for f in F:
        q=[]
        for p in f[3]:
            c=(f[2],round(p[0],4),round(p[1],4),round(p[2],4)); i=key.get(c)
            if i is None: i=key[c]=len(v); v.append((p[0]-px,p[1]-py,p[2]-pz))
            q.append(i)
        fs.append(q)
        if f[4] not in mats: mats.append(f[4])
        mi.append(mats.index(f[4]))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],fs); ok=len(me.polygons)==len(F); assert ok; [me.materials.append(mat(m)) for m in mats]; me.polygons.foreach_set('material_index',np.array(mi,np.int32)); me.polygons.foreach_set('use_smooth',np.array([bool(f[9]) for f in F])); nl=len(me.loops); lt=np.empty(len(F),np.int32); me.polygons.foreach_get('loop_total',lt); assert all(a==len(f[3]) for a,f in zip(lt,F))
    a=me.uv_layers.new(name='uv'); a.data.foreach_set('uv',np.array([0. if slim and f[4] in SLIM else c for f in F for q in f[6] for c in q],np.float32)); b=me.uv_layers.new(name='lm'); b.data.foreach_set('uv',np.array([c for u in uvs for q in u for c in q],np.float32)); ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); ca.data.foreach_set('color',np.repeat(np.array([f[5] for f in F],np.float32),lt,0).ravel()); me.color_attributes.active_color=ca; me.update(); me.set_sharp_from_angle(angle=math.radians(38)); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); o.location=piv; return o
tri=lambda F:sum(len(f[3])-2 for f in F); STAT={}; EXP={}
KEEP=[]; NO={id(f):i for i,f in enumerate(k.F)}
from mathutils.bvhtree import BVHTree
UN={'glow','glass','view','lay','dark'}; vs=[]; ps=[]
for f in k.F:
    if f[4] not in UN: ps.append(tuple(range(len(vs),len(vs)+len(f[3])))); vs.extend(f[3])
TREE=BVHTree.FromPolygons(vs,ps); nh=0
def outer(f):
    """order for painting the light: what is covered by something else goes first, what you can see goes last"""
    global nh
    n=V((0,0,0)); p=[V(q) for q in f[3]]
    for i in range(1,len(p)-1): n+=(p[i]-p[0]).cross(p[i+1]-p[0])
    a=max(range(3),key=lambda i:abs(n[i])); d=sum(q[a] for q in p)/len(p)*(1 if n[a]>0 else -1); d=-d if a==2 and n[2]<0 else d
    if f[4] in UN or n.length<1e-12: return (1,d)
    n.normalize(); c=sum(p,V((0,0,0)))/len(p); hit=0
    for q in [c]+[c.lerp(q,.7) for q in p[:4]]: hit+=TREE.ray_cast(q+n*.0012,n,.03)[0] is not None
    h=hit>=min(3,len(p)); nh+=h; return (0 if h else 1,d)
for g in WHAT:
    F=sorted((f for f in k.F if f[1]==g),key=outer); uv=pack(F,LM[g]); U=[uv(f) for f in F]; EXP[g]=[]; ns=[]
    for f in F:
        if f[0] not in ns: ns.append(f[0])
    for n in ns:
        ix=[i for i,f in enumerate(F) if f[0]==n]; pv=k.piv.get(n,(None,))[0] or (0,0,0); o=mesh(n,[F[i] for i in ix],pv,[U[i] for i in ix]); KEEP.append((o,g,n,pv,[(F[i],U[i]) for i in sorted(ix,key=lambda i:NO[id(F[i])])])); o['grp']=g; EXP[g].append(o); STAT[n]=(g,tri([F[i] for i in ix]),len(o.data.materials))
print('COVERED',nh,'of',len(k.F)); print('NODES',json.dumps(STAT)); print('TRIANGLES',{g:sum(v[1] for v in STAT.values() if v[0]==g) for g in WHAT},'total',sum(v[1] for v in STAT.values()),'drawings',{g:sum(v[2] for v in STAT.values() if v[0]==g) for g in WHAT},round(time.time()-T0,1),'s')
if len(WHAT)==4 or 'data' in A:
    json.dump(dict(floor=k.floor,solid=k.solid),open(ROOT+'out/walk.json','w'),separators=(',',':'))
json.dump(LAMP,open(ROOT+'out/lamps_%s.json'%'_'.join(WHAT),'w'))
for i,(x,y,z,w,r) in enumerate(LAMP): l=bpy.data.lights.new('lamp','POINT'); l.energy=w; l.shadow_soft_size=r; l.color=(1,1,1); o=bpy.data.objects.new('lamp%d'%i,l); o.location=(x,y,z); sc.collection.objects.link(o)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(ROOT+'out/house.blend' if len(WHAT)==4 else ROOT+'out/part.blend'),compress=True)
if 'noexport' not in A:
    # the file for the phone keeps the order things were made in: it packs much smaller
    EXP={g:[] for g in WHAT}
    for o,g,n,pv,L in KEEP: bpy.data.objects.remove(o); q=mesh(n+'_',[f for f,u in L],pv,[u for f,u in L],True); q.name=n; EXP[g].append(q)
    for g in WHAT:
        for o in EXP[g]:     # colors a little over 1 would be cut off by the file format: store four fifths, the page multiplies back
            d=o.data.color_attributes['c'].data; a=np.empty(len(d)*4,np.float32); d.foreach_get('color',a); a=a.reshape(-1,4); a[:,:3]*=.8; d.foreach_set('color',a.ravel())
        bpy.context.view_layer.update(); [o.select_set(False) for o in sc.objects]
        for o in EXP[g]: o.select_set(True)
        bpy.context.view_layer.objects.active=EXP[g][0]; f=OUT+g+'.glb'
        bpy.ops.export_scene.gltf(filepath=f,export_format='GLB',use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_cameras=False,export_lights=False,export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=7,export_draco_position_quantization=15,export_draco_normal_quantization=8,export_draco_texcoord_quantization=13,export_draco_color_quantization=8); print('WROTE',g,os.path.getsize(f)//1024,'KB')
print('BUILD done',round(time.time()-T0,1),'s')
