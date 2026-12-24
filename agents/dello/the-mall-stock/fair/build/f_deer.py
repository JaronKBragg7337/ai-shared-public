from f_mats import *
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
def islands(bm):
    seen=set(); out=[]
    for v in bm.verts:
        if v in seen: continue
        st=[v]; seen.add(v); g=[]
        while st:
            a=st.pop(); g.append(a)
            for e in a.link_edges:
                b=e.other_vert(a)
                if b not in seen: seen.add(b); st.append(b)
        out.append(g)
    return out
def ring(bvh,c,a,b,n=36,off=.008):
    """points all the way round the body, just above the coat"""
    P=[]; c,a,b=Vector(c),Vector(a).normalized(),Vector(b).normalized()
    for i in range(n):
        t=i/n*math.tau; d=a*math.cos(t)+b*math.sin(t); h=bvh.ray_cast(c+d*1.2,-d); P.append((h[0]+d*off) if h[0] else c+d*.2)
    return P
def band(mat,P,axis,w,th=.006):
    n=len(P); A=Vector(axis).normalized(); c=sum(P,Vector())/n; V_=[];F=[]
    for p in P:
        d=(p-c); d=(d-A*d.dot(A)).normalized(); V_+=[p-A*w/2,p+A*w/2,p+A*(w/2-.004)+d*th,p-A*(w/2-.004)+d*th]
    for i in range(n):
        for k in range(4): j=(i+1)%n; F.append((i*4+k,j*4+k,j*4+(k+1)%4,i*4+(k+1)%4))
    me=bpy.data.meshes.new('band'); me.from_pydata([tuple(v) for v in V_],[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials[mat]); o=bpy.data.objects.new('band',me); bpy.context.scene.collection.objects.link(o); act(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); shadeauto(o,50); return o
def deer(id):
    """the game's reindeer: same animal and colours, with one continuous coat, real eyes, and a harness"""
    o=only(TREE+'santa/sleigh.glb',['reindeer'])[0]; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); L=bm.loops.layers.color.active or bm.loops.layers.float_color.active
    ant=[];drop=[];kd=[]
    for g in islands(bm):
        P=np.array([tuple(v.co) for v in g]); lo,hi=P.min(0),P.max(0); c=g[0].link_loops[0][L]
        if hi[2]>2.3: ant+=g
        elif len(g)==42: drop+=g
        else: kd+=[(v.co.copy(),tuple(sum((l[L][i] for l in v.link_loops),0)/len(v.link_loops) for i in range(3))) for v in g]
    A=bm.copy(); B=bm.copy(); ia={v.index for v in ant}; idr={v.index for v in drop}; bm.verts.index_update()
    for q,keep in ((A,lambda i:i in ia),(B,lambda i:i not in ia and i not in idr)): q.verts.ensure_lookup_table(); bmesh.ops.delete(q,geom=[v for v in q.verts if not keep(v.index)],context='VERTS')
    oa=o; ob=o.copy(); ob.data=o.data.copy(); bpy.context.scene.collection.objects.link(ob); A.to_mesh(oa.data); B.to_mesh(ob.data); extra=[]; plain('tmp',(1,1,1))
    # muscle where the legs meet the body, so they grow out of it
    for s in (1,-1): extra+=[ball('tmp',(s*.125,-.37,.93),(.095,.155,.26),16,12,(10,0,0)),ball('tmp',(s*.120,.58,.98),(.115,.21,.27),16,12,(-14,0,0)),ball('tmp',(s*.150,.63,.72),(.062,.09,.16),14,10,(18,0,0))]
    extra+=[ball('tmp',(0,-.50,1.02),(.15,.17,.24),16,12)]
    for q in extra: q.data.uv_layers.remove(q.data.uv_layers[0])
    bpy.context.view_layer.update(); body=join([ob,*extra],'body'); m=body.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.017; m.use_smooth_shade=True; act(body); bpy.ops.object.modifier_apply(modifier='r'); m=body.modifiers.new('s','CORRECTIVE_SMOOTH'); m.iterations=6; m.use_only_smooth=True; bpy.ops.object.modifier_apply(modifier='s')
    d=body.modifiers.new('d','DECIMATE'); d.ratio=5600/tris(body); bpy.ops.object.modifier_apply(modifier='d')
    T=KDTree(len(kd)); [T.insert(p,i) for i,(p,c) in enumerate(kd)]; T.balance(); me=body.data
    for a in list(me.color_attributes): me.color_attributes.remove(a)
    ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); col=[]
    for v in me.vertices:
        N=T.find_n(v.co,7); w=[1/(n[2]+.03)**2 for n in N]; c=[sum(kd[n[1]][1][i]*k for n,k in zip(N,w))/sum(w) for i in range(3)]; z=v.co.z; y=v.co.y
        c=[c[0]*1.18+.050,c[1]*1.02+.030,c[2]*.86+.018]                                   # the game lights it brighter than a shop does
        if z<.10: c=(.018,.014,.012)
        if y<-1.335: c=(.02,.014,.012)
        elif -1.335<=y<-1.18 and z>1.4: t=(y+1.335)/.155; c=[(.10,.075,.055)[i]*(1-t)+c[i]*t for i in range(3)]
        if .72<z<1.0 and abs(v.co.x)<.1 and -.3<y<.6: c=[q*.5+k*.5 for q,k in zip(c,(.30,.23,.16))]
        col.append(c)
    for l in me.loops: ca.data[l.index].color=(*col[l.vertex_index],1)
    F=M_('coat'); a=F.noise(300,5,F.pos((1,.22,.5)),.7); b=F.noise(38,4,F.pos((1,.35,.6))); F.put(F.mix(1,F.mix(1,F.n('VertexColor',layer_name='c').outputs[0],F.ramp(a,.3,.7,.5,1.55),'MULTIPLY'),F.ramp(b,.3,.7,.75,1.2),'MULTIPLY'),.92,0,bump=F.math('ADD',a,b),h=.008)
    me.materials.clear(); me.materials.append(bpy.data.materials['coat']); [setattr(p,'material_index',0) for p in me.polygons]
    AN=M_('antler'); g=AN.noise(60,5,AN.pos((1,1,.2)),.7); hi=AN.ramp(AN.n('SeparateXYZ',{0:AN.n('TexCoord').outputs['Object']}).outputs[2],1.75,2.75); AN.put(AN.mix(1,AN.mix(hi,(.16,.095,.05),(.62,.50,.34)),AN.ramp(g,.3,.7,.6,1.25),'MULTIPLY'),.6,0,bump=g,h=.004)
    oa.data.materials.clear(); oa.data.materials.append(bpy.data.materials['antler']); [setattr(p,'material_index',0) for p in oa.data.polygons]; act(oa); q=oa.modifiers.new('d','DECIMATE'); q.ratio=min(1,1400/tris(oa)); bpy.ops.object.modifier_apply(modifier='d')
    EYE=plain('eye',(.010,.006,.004),.05); plain('inear',(.55,.40,.31),.9); LID=plain('lid',(.035,.022,.016),.6); LEA=M_('leather'); LEA=LEA.put(LEA.mix(1,LEA.pic(KT+'brown_leather.webp',5),(.62,.05,.05),'MULTIPLY'),.45,0); RED=velvet('redstrap',(.42,.012,.018),.6); GO=metal('gold',(.86,.62,.24),.22); NO=plain('nostril',(.006,.004,.004),.4); obs=[body,oa]
    bvh=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
    for s in (1,-1):
        h=bvh.ray_cast(Vector((s*.5,-1.035,1.735)),Vector((-s,0,0)))[0]; e=h-Vector((s*.012,0,0)); obs+=[ball(LID,e,(.016,.040,.031),16,10,(14,0,0)),ball(EYE,e+Vector((s*.009,-.001,0)),(.0165,.0285,.0235),16,10)]
        q=ball('coat',(0,0,0),(.047,.017,.115),14,10); a2=q.data.color_attributes.new('c','FLOAT_COLOR','CORNER'); a2.data.foreach_set('color',[x for _ in q.data.loops for x in(.26,.19,.13,1)]); w=ball('inear',(0,-.0125,-.004),(.031,.009,.088),12,8); move([q,w],T_(s*.135,-.845,1.845)@Ry(s*62)@Rz(s*-18)); obs+=[q,w]
        h=bvh.ray_cast(Vector((s*.028,-1.7,1.565)),Vector((0,1,0)))[0]
        if h: obs.append(ball(NO,h+Vector((0,.004,0)),(.0085,.008,.011),10,8))
    # collar with bells, girth, back strap, traces
    ax=Vector((0,-.58,.81)); c=Vector((0,-.60,1.25)); up=ax.cross(Vector((1,0,0))); R=ring(bvh,c,(1,0,0),up,40,.004); obs.append(band(RED,R,ax,.070,.016)); 
    for t in (-.030,.030): obs.append(band(GO,[p+ax.normalized()*t for p in ring(bvh,c,(1,0,0),up,40,.010)],ax,.010,.015))
    for i in range(0,40,4):
        p=R[i]; d=(p-c).normalized(); obs.append(ball(GO,p+d*.030,(.021,.021,.021),12,8))
    for y in (-.13,): obs.append(band(LEA,ring(bvh,(0,y,1.10),(1,0,0),(0,0,1),40,.004),(0,1,0),.050,.009))
    top=bvh.ray_cast(Vector((0,-.13,2)),Vector((0,0,-1)))[0]
    for s in (1,-1):
        P=[]
        for y in np.linspace(-.42,-.13,4):
            h=bvh.ray_cast(Vector((s*.8,y,1.13-.03*(y+.4))),Vector((-s,0,0)))[0]; P.append(h+Vector((s*.012,0,0)))
        h=bvh.ray_cast(Vector((s*.8,-.13,1.12)),Vector((-s,0,0)))[0]; obs.append(O(GO,lambda k:k.lathe([(.018,-.004),(.034,-.004),(.034,.006),(.018,.006),(.018,-.004)],h.x+s*.016,h.y,h.z,16,'x')))
    obs.append(O(LEA,lambda k:k.box(0,-.13,top.z-.004,.17,.15,.022),.010,2)); obs.append(O(GO,lambda k:k.lathe([(.020,0),(.020,.012),(.012,.03),(.022,.05),(0,.062)],0,-.13,top.z+.016,14)))
    finish(id,obs,size=2048,shelf=512,ns=512,normal=True,tris_max=9500,view=(-1.45,-1.05,.28),ao_dist=.16,ao=.5)
KEEP={'s_gold':.62,'s_iron':.6,'s_seat':.6,'s_sack':1}
def sleigh(id):
    o=only(TREE+'santa/sleigh.glb',['sleigh','sleigh_lantern'])
    R=M_('s_red'); g=R.n('RGBToBW',{0:R.pic(RT+'oak.webp',.9,(90,0,0))}).outputs[0]; n=R.noise(9,5); e=R.math('MULTIPLY',R.edge(.005,.12,.4),R.ramp(R.noise(45,5,rough=.7),.50,.62)); c=R.mix(1,R.mix(1,(.44,.012,.016),R.ramp(g,.1,.4,.82,1.12),'MULTIPLY'),R.ramp(n,.3,.7,.85,1.1),'MULTIPLY'); R.put(R.mix(e,c,(.20,.075,.03)),R.ramp(n,.3,.7,.20,.34),0,bump=g,h=.0015)
    D=wood('s_dark',(.75,.62,.5),1.0,.45,tex='dark_wood',gain=1.2,rot=(0,0,90)); G=metal('s_gold',(.88,.63,.25),.24,.35,14,dark=.22); I=metal('s_iron',(.07,.07,.075),.42,.3,25); S=velvet('s_seat',(.012,.11,.055)); K_=cloth('s_sack',(.36,.225,.125),'hessian_230',3.2,h=3)
    M=dict(sled_red='s_red',sled_dark=D,sled_gold=G,sled_iron=I,sled_seat=S,sled_sack=K_,gift_gold=paint('g_gold',(.66,.42,.10),.3,tone=.2),gift_ribbon=paint('g_rib',(.80,.72,.55),.35),gift_cream=paint('g_cream',(.74,.67,.52),.5),gift_blue=paint('g_blue',(.03,.09,.34),.4),gift_green=paint('g_green',(.02,.20,.085),.4),lantern_glass=glow('s_lamp',(1,.72,.34),1))
    for q in o:
        for i,m in enumerate(q.data.materials): q.data.materials[i]=bpy.data.materials[M[m.name.split('.')[0]]]
    import collections; q=o[0]; c=collections.Counter()
    for p in q.data.polygons: c[q.data.materials[p.material_index].name]+=len(p.vertices)-2
    print('NOTE',dict(c)); act(q); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT'); o=[x for x in bpy.data.objects if x.type=='MESH']
    for x in o:
        weld(x,2e-4); n=x.data.materials[0].name
        if n in KEEP: act(x); m=x.modifiers.new('d','DECIMATE'); m.ratio=KEEP[n]; bpy.ops.object.modifier_apply(modifier='d')
        shadeauto(x,42)
    finish(id,o,size=2048,shelf=768,view=(-1.5,-1.05,.62),ao_dist=.3,ao=.6,cs=8,q=60)
run({'tree-reindeer':deer,'tree-santa-sleigh':sleigh})
