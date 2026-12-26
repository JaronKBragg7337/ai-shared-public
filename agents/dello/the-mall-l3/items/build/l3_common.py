# The Mall, third floor: shared bits for l3 items. Uses my copy of shelf.py and (read only) the shape kits of the games the pieces come from.
import sys,os,math,json,time; sys.dont_write_bytecode=True; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import shelf as SH; from shelf import *; from mathutils.bvhtree import BVHTree
LOOK=os.path.dirname(HERE)+'/looks/'; TAU=math.tau
HOUSE='C:/Users/lilli/AI-Shared/agents/dello/defender/house/build'; HPIC='C:/Users/lilli/AI-Shared/agents/dello/defender/site/lab/the-defender-3d/a/house/'
# ---------------------------------------------------------------- who can see a face
DIR=[]
for i in range(26): z=1-2*(i+.5)/26; a=i*2.39996; q=math.sqrt(1-z*z); DIR.append(Vector((q*math.cos(a),q*math.sin(a),z)))
OCC=[]        # extra objects that throw shade and hide faces, but are not part of the baked piece
BACK=1.; UNDER=.45; BOOST={'sign':1.7}; DROP=True; FLOORHIDES=True
def pre(J):
    """throw away faces nobody can ever see, and note how open the others are"""
    me=J.data; off=Vector(J['off']); P=[v.co.copy() for v in me.vertices]; F=[tuple(p.vertices) for p in me.polygons]; n0=len(F)
    for o in OCC: b=len(P); P+=[(<email>)+off for v in o.data.vertices]; F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    T=BVHTree.FromPolygons(P,F); w=np.zeros(n0,np.float32); dead=[]; turn=[]
    A=Matrix.Translation(off); MC={i:[A@<email>() for m in ms] for i,ms in COPY.items()}; pt=me.attributes.get('part'); part=[d.value for d in pt.data] if pt else [0]*n0
    def open_(S,n):
        """how much of the sky these spots can see, 0 to 1"""
        see=tot=0
        for d in DIR:
            k=d.dot(n)
            if k<=.12: continue
            tot+=k*len(S)
            if FLOORHIDES and d.z<-.45: continue       # nobody looks up from under the floor
            for s in S:
                if T.ray_cast(s+n*.0006,d)[0] is None: see+=k
        return see/max(tot,1e-6)
    def best(S,n,pc):
        """the same for a piece that stands in several places: it counts as seen when any one of them can be"""
        v=open_(S,n)
        if v==0:
            for m in MC.get(pc,()):
                v=open_([m@s for s in S],(m.to_3x3()@n).normalized())
                if v: break
        return v
    for p in me.polygons:
        n=p.normal.copy(); c=p.center.copy(); v=[P[i] for i in p.vertices]; S=[c]+[c.lerp(q,.8) for q in v[:4]]+([c.lerp(q,.97) for q in v[:4]] if p.area>.05 else []); k=best(S,n,part[p.index])
        if k==0 and DROP:
            # the other side may be the one that shows: only drop it when that is shut in too
            k=best(S,-n,part[p.index]); (turn if k else dead).append(p.index)      # inside out: turn it round, and give it its fair share of the picture
        w[p.index]=k
    a=me.attributes.new('see','FLOAT','FACE'); a.data.foreach_set('value',w)
    if turn: bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.reverse_faces(bm,faces=[bm.faces[i] for i in turn]); bm.to_mesh(me); bm.free(); print('TURNED',J.name,len(turn),flush=True)
    if dead:
        D=set(dead); bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in dead],context='FACES'); bm.to_mesh(me); bm.free()
    print('SEEN',J.name,'faces',n0,'hidden and dropped',len(dead),flush=True)
def weight(J):
    """picture space goes to what people look at: open faces full size, undersides and inner corners smaller"""
    bpy.ops.object.mode_set(mode='OBJECT'); me=J.data; nl=len(me.loops); uv=np.empty(nl*2,np.float32); L=me.uv_layers['atlas'].data; L.foreach_get('uv',uv); uv=uv.reshape(-1,2); n=len(me.polygons); par=list(range(n))
    if PLANE_:   # cloth laid out as one front and one back instead of many small pieces, so no seams show on it
        nn=_names(J); A2=sum(p.area for p in me.polygons); U2=0
        for p in me.polygons: l=list(p.loop_indices); U2+=abs(sum(uv[l[i],0]*uv[l[(i+1)%len(l)],1]-uv[l[(i+1)%len(l)],0]*uv[l[i],1] for i in range(len(l))))/2
        k_=math.sqrt(U2/A2); c_=0
        for p in me.polygons:
            if any(str(nn[p.material_index]).startswith(q) for q in PLANE_) and abs(p.normal.y)>.14:
                for l,v in zip(p.loop_indices,p.vertices): co=me.vertices[v].co; uv[l]=(co.x*k_+(0 if p.normal.y<0 else 50),co.z*k_)
                c_+=1
        print('PLANE',c_,'faces laid flat',flush=True)
    def f(i):
        while par[i]!=i: par[i]=par[par[i]]; i=par[i]
        return i
    E={}
    for p in me.polygons:
        li=list(p.loop_indices); vi=list(p.vertices)
        for a in range(len(li)):
            b=(a+1)%len(li); A,B=(a,b) if vi[a]<vi[b] else (b,a); E.setdefault((vi[A],vi[B]),[]).append((p.index,uv[li[A]],uv[li[B]]))
    for q in E.values():
        for i in range(1,len(q)):
            for j in range(i):
                if abs(q[i][1]-q[j][1]).max()<1e-5 and abs(q[i][2]-q[j][2]).max()<1e-5: par[f(q[i][0])]=f(q[j][0])
    see=np.empty(n,np.float32); me.attributes['see'].data.foreach_get('value',see); mi=np.empty(n,np.int32); me.polygons.foreach_get('material_index',mi); names=_names(J); G={}; I_=[]
    for p in me.polygons: G.setdefault(f(p.index),[]).append(p.index)
    for g in G.values():
        A=sum(me.polygons[i].area for i in g)+1e-12; s=sum(me.polygons[i].area*see[i] for i in g)/A; z=sum(me.polygons[i].area*me.polygons[i].normal.z for i in g)/A; y=sum(me.polygons[i].area*me.polygons[i].normal.y for i in g)/A
        w=min(1,.30+s*1.25); w*=UNDER if z<-.75 else 1; w*=BACK if y>.75 else 1; w*=max(BOOST.get(names[mi[i]],1) if names[mi[i]] else 1 for i in g)
        ls=[l for i in g for l in me.polygons[i].loop_indices]; c=uv[ls].mean(0); uv[ls]=(uv[ls]-c)*w+c; I_.append(ls)
    # a strip thinner than a dot of the picture would get its neighbour's colour: widen those, and only across their thin side
    x,y=uv[:,0],uv[:,1]; tot=0
    for p in me.polygons: l=list(p.loop_indices); tot+=abs(sum(x[l[i]]*y[l[(i+1)%len(l)]]-x[l[(i+1)%len(l)]]*y[l[i]] for i in range(len(l))))/2
    dens=math.sqrt(.70/max(tot,1e-9))*SIZE_[0]; nw=0
    for ls in I_:
        q=uv[ls]; c=q.mean(0); q=q-c; e,ax=np.linalg.eigh(q.T@q+np.eye(2)*1e-12); t=q@ax; ex=(t.max(0)-t.min(0))*dens; k=[1.,1.]
        for a in(0,1):
            m=5.0 if ex[1]>14 else 3.2
            if ex[a]<m: k[a]=min(m/max(ex[a],1e-3),60)
        if k!=[1.,1.]: uv[ls]=(t*k)@ax.T+c; nw+=1
    print('WIDENED',J.name,nw,'px per unit',round(dens),flush=True)
    L.foreach_set('uv',uv.ravel()); me.attributes.remove(me.attributes['see']); print('ISLANDS',J.name,len(G),flush=True); act(J); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT')
NAMES=[]; PLANE_=[]
def _names(J): return NAMES or ['']*99
def _pre(J): NAMES[:]=[(m.name.split('.')[0] if m else '') for m in J.data.materials]; pre(J)
SIZE_=[1024]
COPY={}       # part number -> matrices: the same thing again in another place, sharing its picture
GLASS_=[]      # see-through pieces: (object, colour, how solid, roughness). They keep their own plain material and are never baked
def post(J,idx):
    copies_(J,idx)
    if not GLASS_: return
    off=Matrix.Translation(Vector(J['off'])); bm=bmesh.new(); bm.from_mesh(J.data); L=bm.loops.layers.uv.active
    for n,(o,col,al,ro) in enumerate(GLASS_):
        m=bpy.data.materials.new(J.name.split('.')[0]+'_glass%d'%n); m.use_nodes=True; b=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Alpha'].default_value=al; b.inputs['Roughness'].default_value=ro; b.inputs['Metallic'].default_value=0
        if hasattr(m,'surface_render_method'): m.surface_render_method='BLENDED'
        J.data.materials.append(m); k=len(J.data.materials)-1; g=bmesh.new(); g.from_mesh(o.data); vs=[bm.verts.new(off@(<email>)) for v in g.verts]; g.verts.index_update()
        for f in g.faces:
            nf=bm.faces.new([vs[v.index] for v in f.verts]); nf.material_index=k; nf.smooth=f.smooth
            for l in nf.loops: l[L].uv=(.002,.002)
        g.free(); o.hide_render=True
    bm.to_mesh(J.data); bm.free(); print('GLASS',len(GLASS_),flush=True); GLASS_.clear()
def copies_(J,idx):
    if not COPY: return
    off=Matrix.Translation(Vector(J['off'])); bm=bmesh.new(); bm.from_mesh(J.data); bm.faces.ensure_lookup_table(); src={i:[f for f in bm.faces if idx[f.index]==i] for i in COPY}
    for i,ms in COPY.items():
        for m in ms: d=bmesh.ops.duplicate(bm,geom=src[i]); bmesh.ops.transform(bm,matrix=off@<email>(),verts=[v for v in d['geom'] if isinstance(v,bmesh.types.BMVert)])
    bm.to_mesh(J.data); bm.free()
SH.PRE=_pre; SH.WEIGHT=weight; SH.POST=post; SH.HALF=('orm','e')
def done(id,obs,copies=None,size=1024,shelf=512,q=82,back=1.,under=.45,boost=None,drop=True,**kw):
    """copies: {number of the object in obs: [matrices]}"""
    global BACK,UNDER,DROP; BACK,UNDER,DROP=back,under,drop; SIZE_[0]=size; SH.Q=q; BOOST.clear(); BOOST.update({'sign':1.7}); BOOST.update(boost or {}); COPY.clear(); COPY.update(copies or {}); OCC.clear(); kept=[]
    bpy.context.view_layer.update()
    for i,ms in COPY.items():
        for m in ms: o=obs[i].copy(); bpy.context.scene.collection.objects.link(o); o.matrix_world=m@obs[i].matrix_world; OCC.append(o)
    bpy.context.view_layer.update()
    if OCC:   # shade from the repeated parts counts too
        _b=bpy.ops.object.bake
    md=finish(id,obs,size=size,shelf=shelf,**kw); return md
def peek(id,name,aim=(0,0,.5),zoom=2.4,view=(-.6,-1.5,.5),res=900,fine=False):
    """a closer look at the real file the mall shows. aim in shares of the piece's own size, from its middle front (x -.5..5, y -.5..5, z 0..1)"""
    for o in list(bpy.context.scene.objects): o.hide_render=True
    ob=load(SITE+('get/' if fine else 'assets/shelf/')+id+'.glb'); d=json.load(open(META+id+'.json'))['size']; SH.picture(LOOK+id+'_'+name+'.jpg',ob,view,res,48,zoom,(aim[0]*d[0],aim[1]*d[1],aim[2]*d[2])); [bpy.data.objects.remove(o) for o in ob]
# ---------------------------------------------------------------- pieces from The Defender's courthouse
def house():
    """the courthouse kit, read only. Returns its modules"""
    if HOUSE not in sys.path: sys.path.append(HOUSE)
    import kit,parts,fine,court,hall; k=parts.k
    if not getattr(k,'_mine',0):
        k._mine=1; L0,T0,G0,C0=k.lathe,k.tube,k.globe,k.cushion; k.hi=1.; k.shade=lambda *a,**b:1.      # no painted-in light: the piece will be turned round and lit from any side
        def lathe(prof,x=0,y=0,z=0,seg=16,axis='z',*a,**b): return L0(prof,x,y,z,max(5,int(round(seg*k.hi))),axis,*a,**b)
        def tube(path,r,seg=6,caps=True):
            p=[Vector(q) for q in path]; n=len(p); rr=list(r) if isinstance(r,(list,tuple)) else [r]*n
            if k.hi>1.2 and n>2:
                m=2 if k.hi<2.2 else 3; P=[];R=[]
                for i in range(n-1):
                    a,b,c,d=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,n-1)]
                    for j in range(m): t=j/m; P.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t**3)); R.append(rr[i]+(rr[i+1]-rr[i])*t)
                p=P+[p[-1]]; rr=R+[rr[-1]]
            return T0(p,rr,max(3,int(round(seg*(1+(k.hi-1)*.8)))),caps)
        def globe(x,y,z,r,seg=12,rings=7,sq=1): return G0(x,y,z,r,seg,int(round(rings*min(k.hi,1.7))),sq)
        def cushion(w,d,h,r=.05,bulge=.02,n=3,tuft=None): return C0(w,d,h,r,bulge,int(round(n*min(k.hi,2))),tuft)
        k.lathe,k.tube,k.globe,k.cushion=lathe,tube,globe,cushion
        no=lambda *a,**b:None
        for m in(parts,fine,court,hall): m.lamp=no
        k.stop=k.walk=no
    return k,parts,fine,court,hall
def clean(k,hi=1.):
    k.F.clear(); k.S=[Matrix.Identity(4)]; k.hi=hi; k.dn=1; k.ch=None; k.bl=None; k.rnd.seed(7); k.solid.clear(); k.floor.clear()
STAIN=[.74,.62,.52]     # the courtroom's lamps are warm and low; this stain gives the oak the same depth under a shop's bright light
def hmat(n):
    m=bpy.data.materials.get(n)
    if m: return m
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; K=nt.links.new; v=N('ShaderNodeVertexColor'); v.layer_name='c'
    def math_(op,a,b_): x=N('ShaderNodeMath'); x.operation=op; [(K(s,x.inputs[i]) if hasattr(s,'links') else setattr(x.inputs[i],'default_value',s)) for i,s in enumerate((a,b_)) if s is not None]; return x.outputs[0]
    f=HPIC+('signs' if n=='sign' else n)+'.webp'
    if n in('oak','leat','carp','sign','terr'):
        t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(f,check_existing=True); u=N('ShaderNodeUVMap'); u.uv_map='uv'; K(u.outputs[0],t.inputs[0]); x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.clamp_result=False; x.inputs[0].default_value=1; K(t.outputs[0],x.inputs[6]); K(v.outputs[0],x.inputs[7]); o=x.outputs[2]
        if n=='oak': y=N('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.clamp_result=False; y.inputs[0].default_value=1; K(o,y.inputs[6]); y.inputs[7].default_value=(*STAIN,1); o=y.outputs[2]
        K(o,b.inputs['Base Color'])
        if os.path.exists(f[:-5]+'_n.webp'): i2=N('ShaderNodeTexImage'); i2.image=bpy.data.images.load(f[:-5]+'_n.webp',check_existing=True); i2.image.colorspace_settings.name='Non-Color'; K(u.outputs[0],i2.inputs[0]); q=N('ShaderNodeNormalMap'); q.uv_map='uv'; q.inputs[0].default_value=.7 if n=='oak' else .8; K(i2.outputs[0],q.inputs[1]); K(q.outputs[0],b.inputs['Normal'])
    else: K(v.outputs[0],b.inputs['Base Color'])
    if n=='glow': K(v.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.9; b.inputs['Roughness'].default_value=.3
    else: met=math_('LESS_THAN',v.outputs[1],.4975); K(met,b.inputs['Metallic']); K(math_('FRACT',math_('MULTIPLY',v.outputs[1],2.),None),b.inputs['Roughness'])
    return m
def tomesh(k,name,rot=0,F=None,at=(0,0,0),merge=True,angle=38,skip=('glass',),smoothall=False):
    """what the kit has drawn, as one object. rot turns it (degrees, seen from above)"""
    F=[f for f in (F if F is not None else k.F) if f[4] not in skip]; key={}; v=[]; fs=[]; mats=[]; mi=[]; R=Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Translation(-Vector(at))
    for f in F:
        q=[]
        for p in f[3]:
            c=(0 if merge else f[2],round(p[0]*2e4),round(p[1]*2e4),round(p[2]*2e4)); i=key.get(c)
            if i is None: i=key[c]=len(v); v.append(tuple(R@Vector(p)))
            q.append(i)
        fs.append(q); f[4] in mats or mats.append(f[4]); mi.append(mats.index(f[4]))
    ok=[i for i,q in enumerate(fs) if len(set(q))==len(q)]; F=[F[i] for i in ok]; fs=[fs[i] for i in ok]; mi=[mi[i] for i in ok]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],fs); assert len(me.polygons)==len(F); [me.materials.append(hmat(m)) for m in mats]; me.polygons.foreach_set('material_index',np.array(mi,np.int32)); me.polygons.foreach_set('use_smooth',np.array([bool(f[9]) or smoothall for f in F]))
    u=me.uv_layers.new(name='uv'); u.data.foreach_set('uv',np.array([c for f in F for q in f[6] for c in q],np.float32)); ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); ca.data.foreach_set('color',np.array([c for f in F for _ in f[3] for c in f[5]],np.float32)); me.update()
    me.set_sharp_from_angle(angle=math.radians(angle)); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.dissolve_degenerate(bm,dist=1e-5,edges=bm.edges); bm.to_mesh(me); bm.free(); return o
def cut(F,fn):
    """keep only faces whose middle passes fn(x,y,z)"""
    r=[]
    for f in F:
        n=len(f[3]); c=[sum(p[i] for p in f[3])/n for i in range(3)]
        if fn(*c): r.append(f)
    return r
def sheet(ids,out,col=5,px=400,src=None):
    SH._py("""
import sys; from PIL import Image,ImageDraw
out,c,px,*ids=sys.argv[1:]; c=int(c); px=int(px); n=len(ids); c=min(c,n); r=(n+c-1)//c; S=Image.new('RGB',(c*px,r*(px+20)),(40,36,32)); D=ImageDraw.Draw(S)
for i,k in enumerate(ids):
    try: S.paste(Image.open(k).convert('RGB').resize((px,px)),(i%c*px,i//c*(px+20)))
    except Exception as e: print(k,e)
    D.text((i%c*px+8,i//c*(px+20)+px+4),k.replace('\\\\','/').split('/')[-1],fill=(255,240,220))
S.save(out,quality=86)
""",out,col,px,*ids)
def run(items,tag):
    want=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; made=[]
    for id,fn in items.items():
        if want and id not in want: continue
        t=time.time()
        try: reset(); fn(id); made.append(id)
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAILED',id,e)
        print('TOOK',id,round(time.time()-t,1),flush=True)
    pics=[]
    for i in made: pics.append(SITE+'assets/thumb/'+i+'.webp'); pics+=sorted(LOOK+f for f in os.listdir(LOOK) if f.startswith(i+'_') and f.endswith('.jpg'))
    if pics: sheet(pics,LOOK+'run_'+tag+'.jpg',4,480)
def thumb(id,rz=0,view=(-.3,-.75,1.6),zoom=1.25,aim=None):
    """the small picture again, for long flat things: turned on the table so they fill it"""
    for o in list(bpy.context.scene.objects): o.hide_render=True
    ob=load(SITE+'get/'+id+'.glb'); R=Matrix.Rotation(math.radians(rz),4,'Z')
    for o in ob:
        if o.parent is None or o.parent not in ob: o.matrix_world=<email>_world
    bpy.context.view_layer.update(); SH.picture(SITE+'assets/thumb/'+id+'.webp',ob,view,640,64,zoom,aim); [bpy.data.objects.remove(o) for o in ob]
