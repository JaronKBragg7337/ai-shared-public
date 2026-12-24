# Race team scans: Poly Haven barrier, tyre, tree and grass (CC0) made light, and the MakeHuman wardrobe (CC0) on plain shop mannequins, shoes, a hat and wigs on stands
from m_cards import *
from mathutils.bvhtree import BVHTree
shelf.PAINT[0]=8
RT='C:/Users/lilli/Projects/race-team/game/assets/src/'; PK=RT+'makehuman/pack/'
def mh(f,name,dy=0,pic=None,s=.1,cut=None):
    """one MakeHuman .obj (y up, tenths of a metre) as an object standing in metres, front to -Y; cut = keep faces where cut(x,y,z of the file) is true"""
    V=[];T=[];F=[];FT=[]
    for l in open(PK+f):
        if l[:2]=='v ': V.append(tuple(map(float,l.split()[1:4])))
        elif l[:3]=='vt ': T.append(tuple(map(float,l.split()[1:3])))
        elif l[:2]=='f ': q=[p.split('/') for p in l.split()[1:]]; F.append([int(p[0])-1 for p in q]); FT.append([int(p[1])-1 if len(p)>1 and p[1] else 0 for p in q])
    if cut: k=[i for i,q in enumerate(F) if cut(*[sum(V[j][a] for j in q)/len(q) for a in range(3)])]; F=[F[i] for i in k]; FT=[FT[i] for i in k]
    me=bpy.data.meshes.new(name); me.from_pydata([(x*s,-z*s,(y+dy)*s) for x,y,z in V],[],F); u=me.uv_layers.new(name='uv'); n=0
    for q in FT:
        for t in q: u.data[n].uv=T[t] if T else (0,0); n+=1
    me.validate(); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if pic:
        m=new_mat('pic_'+name); nd=N(m); t=nd.new('TexImage'); t.image=bpy.data.images.load(PK+pic,check_existing=True); nd.done(t.outputs[0],.82); me.materials.append(m); m['node']=t.name
    return o
def seethrough(o,cut=.5):
    m=o.data.materials[0]; n=m.node_tree; t=n.nodes[m['node']]; b=next(k for k in n.nodes if k.type=='BSDF_PRINCIPLED'); g=n.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=cut; n.links.new(t.outputs[1],g.inputs[0]); n.links.new(g.outputs[0],b.inputs['Alpha'])
def body(which,cover,tm=2600,smooth=10):
    """a plain mannequin: only what shows outside the clothes, soft and faceless"""
    b=mh('proxymeshes/%s/%s.obj'%(which,which),'body'); me=b.data; act(b); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0); bm.to_mesh(me); bm.free()
    m=b.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.0068; bpy.ops.object.modifier_apply(modifier='r'); me=b.data; z1=max(v.co.z for v in me.vertices); m=b.modifiers.new('s','SMOOTH'); m.factor=.6; m.iterations=smooth+6; g=b.vertex_groups.new(name='h')      # eyes and mouth close up: a shop mannequin, nobody's face
    for v in me.vertices: q=(v.co.z-(z1-.25))/.05; q>0 and g.add([v.index],min(1,q),'REPLACE')
    m.vertex_group='h'; bpy.ops.object.modifier_apply(modifier='s'); bpy.ops.object.shade_smooth(); me=b.data
    T=[]
    for c in cover: c.data.calc_loop_triangles(); T.append(BVHTree.FromPolygons([v.co for v in c.data.vertices],[tuple(p.vertices) for p in c.data.polygons]))
    bm=bmesh.new(); bm.from_mesh(me); bm.normal_update(); hid=[]
    for f in bm.faces:
        c=f.calc_center_median(); hid.append(any(t.ray_cast(c-f.normal*.012,f.normal,.075)[0] is not None for t in T))
    bm.faces.ensure_lookup_table(); kill=[f for f in bm.faces if hid[f.index] and all(hid[g_.index] for v in f.verts for g_ in v.link_faces)]; bmesh.ops.delete(bm,geom=kill,context='FACES'); bm.to_mesh(me); bm.free()
    if tris(b)>tm: d=b.modifiers.new('d','DECIMATE'); d.ratio=tm/tris(b); bpy.ops.object.modifier_apply(modifier='d')
    flat('mann',(.70,.655,.585),.5); b.data.materials.clear(); b.data.materials.append(bpy.data.materials['mann']); return b
def plate(z,r=.21):
    k=K('plate'); bare('steel',(.42,.42,.43),.3,.9,rust=0,grime=.1); k.mat='steel'; k.c=(1,1,1,1); k.lathe([(r,z-.012),(r,z-.003),(r-.004,z),(0,z)],0,-.02,seg=40); return k.build()
def outfit(cl,who='male_generic',shoe=None,dy=0,fit=None,extra=None,view=(-.55,-1.6,.2),tm=7600,sh=480):
    def f(id):
        c=mh('clothes/%s/%s.obj'%(cl,cl),'cloth',dy,'clothes/%s/%s_diffuse.png'%(cl,cl)); C=[c]
        if fit: c.data.transform(Matrix.Translation((0,fit[4],fit[3]))@Matrix.Diagonal((fit[0],fit[1],fit[2],1)))
        if shoe: C.append(mh('clothes/%s/%s.obj'%(shoe,shoe),'shoe',0,'clothes/%s/%s_diffuse.png'%(shoe,shoe)))
        b=body(who,C)
        if fit: bm=bmesh.new(); bm.from_mesh(b.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if (lambda q:abs(q.x)<.275 and -.70<q.z<.625)(f.calc_center_median())],context='FACES'); bm.to_mesh(b.data); bm.free()
        lo,hi=bounds(C+[b]); print('NOTE',id,lo,hi,[tris(o) for o in C+[b]]); [clean([o]) for o in C]; finish(id,[*C,b,plate(float(lo[2]))],size=2048,shelf=sh,tris_max=tm,view=view,ao=.6,ao_dist=.10,grow=lambda q:1.5 if q.z>float(hi[2])-.26 and 0 else 1)
    return f
def head_stand(which,obs,neck):
    """head and neck of the plain body on a turned wooden foot"""
    b=body(which,obs,1500,14); bm=bmesh.new(); bm.from_mesh(b.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,neck),plane_no=(0,0,1),clear_inner=True); bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=200); bm.to_mesh(b.data); bm.free(); return b
def foot(b,neck,drop):
    P=[v.co for v in b.data.vertices if v.co.z<neck+.012]; cx,cy=(min(p.x for p in P)+max(p.x for p in P))/2,(min(p.y for p in P)+max(p.y for p in P))/2; r=(max(p.x for p in P)-min(p.x for p in P))/2; k=K('foot'); k.tex('oak',(1.05,.92,.78)); z=neck; k.lathe([(0,z-drop),(.095,z-drop),(.100,z-drop+.008),(.098,z-drop+.020),(.060,z-drop+.034),(.026,z-drop+.050),(.022,z-.050),(.034,z-.030),(r*1.06,z-.014),(r*1.08,z+.002),(r*.9,z+.004)],cx,cy,seg=28); return k.build()
def wig(h,who='female_generic',dy=0,drop=.13,view=(-.75,-1.5,.2),tm=4600,**kw):
    def f(id): o=mh('hair/%s/%s.obj'%(h,h),'hair',dy,'hair/%s/%s_diffuse.png'%(h,'afro' if h=='afro01' else h)); seethrough(o); b=head_stand(who,[],.545 if who[0]=='f' else .69); fo=foot(b,.545 if who[0]=='f' else .69,drop); rk_materials(); print('NOTE',id,tris(o),bounds([o]),bounds([b])); finish(id,[o,b,fo],size=1024,shelf=352,tris_max=tm,view=view,alpha=True,ao=.55,ao_dist=.05)
    return f
def hat(id): o=mh('clothes/fedora01/fedora.obj','hat',-.62,'clothes/fedora01/fedora_diffuse.png'); b=head_stand('female_generic',[],.545); fo=foot(b,.545,.13); rk_materials(); print('NOTE',bounds([o]),bounds([b])); finish(id,[o,b,fo],size=1024,shelf=512,tris_max=4200,view=(-1.0,-1.4,.3),ao=.55,ao_dist=.05)
def shoe_pair(n,only=None):
    def f(id):
        o=mh('clothes/%s/%s.obj'%(n,n),'shoe',0,'clothes/%s/%s_diffuse.png'%(n,n)); bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); seen=set(); I=[]
        for f_ in bm.faces:
            if f_ in seen: continue
            q=[f_]; seen.add(f_); c=[]
            while q:
                a=q.pop(); c.append(a)
                for e in a.edges:
                    for g in e.link_faces:
                        if g not in seen: seen.add(g); q.append(g)
            z=[v.co.z for a in c for v in a.verts]; I.append((c,min(z),max(z)))
        print('NOTE',id,[(len(c),round(a,3),round(b,3)) for c,a,b in I]); zt=max(b for *_,b in I); kill=[a for c,z0,z1 in I if z1>zt-.02 for a in c]
        if len(kill)<len(bm.faces)*.8: bmesh.ops.delete(bm,geom=kill,context='FACES')
        for v in bm.verts: s_=1 if v.co.x>0 else -1; q=Matrix.Rotation(-s_*math.radians(14),4,'Z')@Vector((v.co.x-s_*.13,v.co.y,0)); v.co.x,v.co.y=q.x+s_*.068,q.y
        bm.to_mesh(o.data); bm.free(); act(o); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.003; m.offset=-1; k=K('b'); flat('tis',(.86,.84,.80),.9); lo,hi=bounds([o]); k.mat='tis'; finish(id,[o],size=1024,shelf=512,tris_max=5600,view=(-1.2,-1.3,.8),ao=.6,ao_dist=.04)
    return f
def scan(path,tm,sz,sh,view,post=None,**kw):
    def f(id): o=load(RT+'models/'+path); clean(o); bake_in(o); post and post(o); print('NOTE',id,bounds(o),tris(o[0])); finish(id,o,size=sz,shelf=sh,tris_max=tm,normal=True,view=view,**kw)
    return f
def mesh(name,V,F,U,pic,rough=.9):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],[tuple(int(i) for i in f) for f in F]); u=me.uv_layers.new(name='uv'); u.data.foreach_set('uv',np.asarray(U,np.float32)[np.asarray(F).ravel()].ravel()); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); m=new_mat('p_'+name); n=N(m); t=n.new('TexImage'); t.image=bpy.data.images.load(pic,check_existing=True); n.done(t.outputs[0],rough); me.materials.append(m); return o
ZU=lambda P:np.stack([P[:,0],-P[:,2],P[:,1]],1); UV=lambda U:np.stack([U[:,0],1-U[:,1]],1)
def dec(o,n): act(o); d=o.modifiers.new('d','DECIMATE'); d.ratio=min(1,n/tris(o)); bpy.ops.object.modifier_apply(modifier='d'); return o
def grass_load(names,at):
    A=load(RT+'models/grass_medium_01/grass_medium_01_1k.gltf'); A=clean(A); D={o.name.split('grass_medium_01_')[-1].split('_LOD')[0]:o for o in A}; out=[]
    for n,(x,y,r,s,cap) in zip(names,at): o=D[n].copy(); o.data=D[n].data.copy(); bpy.context.scene.collection.objects.link(o); o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4); lo,hi=bounds([o]); o.data.transform(Matrix.Translation((x,y,0))@Matrix.Rotation(r,4,'Z')@Matrix.Scale(s,4)@Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,0))); cap and dec(o,cap); out.append(o)
    [bpy.data.objects.remove(o) for o in A]; return out
AL=lambda n:os.environ['MALL_TMP']+'/%s_al.png'%n; GR=RT+'models/grass_medium_01/textures/grass_medium_01_diff_1k.jpg'
def small_tree(id):
    Z=np.load(os.environ['MALL_TMP']+'/tree.npz'); X=RT+'models/tree_small_02/textures/'; tr=dec(mesh('trunk',ZU(Z['trunk_p']),Z['trunk_i'],UV(Z['trunk_u']),X+'tree_small_02_diff_1k.jpg'),1500); br=dec(mesh('branch',ZU(Z['branches_p']),Z['branches_i'],UV(Z['branches_u']),X+'tree_small_02_branch_diff_1k.jpg'),2200)
    V=Z['leaf_v']; U=Z['leaf_u']; L=np.linalg.norm(V[:,0]-V[:,2],axis=1); ok=(L>.045)&(L<.15); V,U=V[ok][:2500],U[ok][:2500]; c=V.mean(1,keepdims=True); V=c+(V-c)*2.65; n=len(V); print('NOTE leaves',n)
    P=ZU(V.reshape(-1,3)); F=np.concatenate([np.arange(n)[:,None]*4+np.array([[0,1,2]]),np.arange(n)[:,None]*4+np.array([[0,2,3]])]); lv=mesh('leaves',P,F,UV(U.reshape(-1,2)),X+'tree_small_02_leaves_diff_1k.jpg'); lo,hi=bounds([lv]); puff(lv,((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]+.3),.75)
    k=K('pot'); m_=pictured('conc',None,1) if 0 else None; flat('soil',(.045,.030,.020),.95); painted('kerb',(.36,.345,.32),.85,wear=.15,rust=0,grime=.5,gh=.3,base=(.5,.48,.45),edge=.03,dust=.35); k.mat='kerb'; k.c=(1,1,1,1); k.lathe([(.80,-.30),(.84,-.30),(.86,-.28),(.86,.08),(.84,.10),(.72,.10),(.70,.08),(.70,-.02)],seg=40); k.mat='soil'; k.lathe([(.70,-.02),(.40,.03),(0,.05)],seg=40); pot=k.build()
    g=grass_load(['mid_b','small_a','mid_c','small_b'],[(.38,-.28,0,2.0,260),(-.36,-.34,1,2.0,260),(-.42,.20,2,1.9,260),(.22,.44,1.7,2.0,200)]); [setattr(o,'location',(0,0,.0)) for o in g]
    finish_cards(id,[tr,br,pot],{'leaves':[lv],'grass':g},{'leaves':(X+'tree_small_02_leaves_diff_1k.jpg',AL('leaf'),(0,.5,.5,1),(1.55,1.5,1.25)),'grass':(GR,AL('grass'),(.5,.5,1,1),(1.35,1.35,1.2))},alpha=False,shelf=448,ao_dist=.3,view=(-.9,-1.5,.25))
def grass_tray(id):
    k=K('tray'); painted('zinc',(.30,.32,.31),.45,.5,wear=.3,rust=.25,grime=.3,gh=.1,edge=.004,scale=4); flat('soil',(.045,.030,.020),.95); k.mat='zinc'; k.c=(1,1,1,1); W,D=.62,.26; [k.box(0,s*D/2,0,W,.006,.10,.002) for s in (-1,1)]; [k.box(s*W/2,0,0,.006,D,.10,.002) for s in (-1,1)]; k.box(0,0,0,W,D,.006); [k.cyl((-W/2,s*D/2,.10),(W/2,s*D/2,.10),.005,seg=6) for s in (-1,1)]; [k.cyl((s*W/2,-D/2,.10),(s*W/2,D/2,.10),.005,seg=6) for s in (-1,1)]; k.mat='soil'; k.box(0,0,.006,W-.008,D-.008,.076)
    R=random.Random(9); names=['tall_b','tall_a','tall_c','tall_a','tall_b','tall_c','tall_b','tall_a']; at=[(-.27+i*.077,R.uniform(-.06,.07),R.uniform(0,6),R.uniform(.9,1.1),0) for i in range(8)]
    for i in range(15): names.append(('mid_b','small_a','mid_c','small_b')[i%4]); at.append((-.27+(i%8)*.077+R.uniform(-.02,.02),(-.07 if i<8 else .065)+R.uniform(-.02,.02),R.uniform(0,6),R.uniform(1.0,1.35),290))
    g=grass_load(names,at); [o.data.transform(Matrix.Translation((0,0,.08))) for o in g]; finish_cards(id,[k.build()],{'grass':g},{'grass':(GR,AL('grass'),(.4,.4,1,1),(1.35,1.35,1.2))},solid_rect=(0,0,1,.4),alpha=True,ao_dist=.05,size=1024,shelf=320,view=(-.7,-1.5,.6))
if __name__=='__main__':
    run({'road-barrier':scan('concrete_road_barrier/concrete_road_barrier_1k.gltf',1600,1024,512,(-1.0,-1.4,.6)),'old-tyre':scan('old_tyre/old_tyre_1k.gltf',1800,1024,384,(-.8,-1.4,.8),lambda o:[q.data.transform(Matrix.Rotation(math.radians(0),4,'X')) for q in o]),'small-tree':small_tree,'grass-tray':grass_tray,
     'outfit-suit':outfit('male_elegantsuit01',shoe='shoes03'),'outfit-overalls':outfit('male_worksuit01',shoe='shoes01',fit=(1.09,1.10,1.034,-.794,0)),'outfit-green-jacket':outfit('male_casualsuit05',shoe='shoes01'),'outfit-denim-shirt':outfit('male_casualsuit01',shoe='shoes04'),'outfit-blouse-skirt':outfit('female_elegantsuit01','female_generic'),
     'fedora':hat,'leather-shoes':shoe_pair('shoes01'),
     'wig-dark-bob':wig('bob01'),'wig-silver-bob':wig('bob02'),'wig-afro':wig('afro01',dy=-.42),'wig-braid':wig('braid01',drop=.40),'wig-long':wig('long01',drop=.52),'wig-ponytail':wig('ponytail01',drop=.22)})
