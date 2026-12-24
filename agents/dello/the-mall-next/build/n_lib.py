# Extra tools for the nine new shelf things (n_items.py). Same road as everything else: shapes from r_lib.py, files from shelf.finish.
import inspect; import shelf as _sh; from r_lib import *
# ---- shelf.finish, with one addition: a label keeps its own flat layout, and any material can ask for sharper pictures
FLAT={}; DENS={}   # material -> (width,height) in metres of its picture;  material -> how much finer than the rest
def _names(me): return [m.name.split('.')[0] if m else '' for m in me.materials]
def _uv0(me):
    bm=bmesh.from_edit_mesh(me); a,u=bm.loops.layers.uv['atlas'],bm.loops.layers.uv['uv']; n=_names(me)
    for f in bm.faces:
        w=FLAT.get(n[f.material_index])
        if w:
            for l in f.loops: l[a].uv=(l[u].uv.x*w[0],l[u].uv.y*w[1])
    bmesh.update_edit_mesh(me)
def _uv1(me):
    bm=bmesh.from_edit_mesh(me); a=bm.loops.layers.uv['atlas']; n=_names(me)
    for f in bm.faces:
        k=DENS.get(n[f.material_index])
        if k:
            for l in f.loops: l[a].uv*=k
    bmesh.update_edit_mesh(me)
_s=inspect.getsource(_sh.finish); _o="bpy.ops.uv.average_islands_scale();"; assert _s.count(_o)==1,'shelf.finish changed: look at n_lib.py'
_p="at=me.uv_layers.new(name='atlas');"; assert _s.count(_p)==1,'shelf.finish changed: look at n_lib.py'
def _plain(ob):
    """Blender's unwrap stretches the whole layout to the shape of the picture last made active in a material (a 4:1 label squashes everything 4:1). An empty picture slot, made active, keeps it square."""
    for m in ob.data.materials:
        if m: m.use_nodes=True; n=m.node_tree.nodes.new('ShaderNodeTexImage'); [setattr(q,'select',False) for q in m.node_tree.nodes]; n.select=True; m.node_tree.nodes.active=n
exec(_s.replace(_o,"_uv0(me); bpy.ops.uv.average_islands_scale(); _uv1(me);").replace(_p,"_plain(J); "+_p),_sh.__dict__|{'_uv0':_uv0,'_uv1':_uv1,'_plain':_plain},_ns:={}); finish=_ns['finish']
import r_lib; r_lib.finish=finish    # r_lib.run() uses this one from here on
# ---- shapes
class N(S):
    """S plus: several sheets welded into one skin, and turned shapes that carry a wrap label"""
    def weld(s,g0):
        for i in range(len(s.G)):
            if s.G[i]>g0: s.G[i]=g0+1
    def wrap(s,prof,z0,z1,c=(0,0,0),seg=40):
        """turned about z with the picture wrapped round it: its middle faces the front (-Y). z0..z1 is the picture's height"""
        c=Vector(c); P=[[c+Vector((math.sin((j/seg-.5)*T)*r,-math.cos((j/seg-.5)*T)*r,z)) for j in range(seg+1)] for r,z in prof]; s.grid(P,uv=lambda i,j:(j/seg,(prof[i][1]-z0)/(z1-z0)))
    def ribs(s,prof,c=(0,0,0),axis=(0,0,1),n=24,depth=.001,seg=2):
        """a grip: turned, with n ribs. prof [(radius,along,how much rib 0-1)]"""
        ax=Vector(axis).normalized(); x=(ax.cross(Vector((0,0,1))) if abs(ax.z)<.9 else Vector((1,0,0))); x=(x-ax*x.dot(ax)).normalized(); y=ax.cross(x); c=Vector(c); m=n*seg
        s.grid([[c+ax*h+(x*math.cos(j/m*T)+y*math.sin(j/m*T))*max(0,r-(depth*k if j%seg else 0)) for j in range(m)] for r,h,k in prof],cv=True)
    def slab(s,outline,z0,z1,b=.002,seg=2,frame=None):
        """a flat plate: outline [(x,y)] going round, rounded over at both faces. frame: Matrix to place it"""
        MM=frame or Matrix.Identity(4); o=[Vector((p[0],p[1])) for p in outline]; n=len(o); nn=[]
        ar=sum(o[i].x*o[(i+1)%n].y-o[(i+1)%n].x*o[i].y for i in range(n)); sg=1 if ar>0 else -1
        for i in range(n): a=(o[i]-o[i-1]).normalized(); d=(o[(i+1)%n]-o[i]).normalized(); q=Vector((a.y+d.y,-a.x-d.x)); q=q.normalized()*min(1.5,1/max(.4,math.sqrt(max(.16,(1+a.dot(d))/2)))); nn.append(q*sg)
        R=[]
        for i in range(seg+1): t=i/seg*math.pi/2; R.append((b*(1-math.sin(t)),z0+b*(1-math.cos(t))))
        for i in range(seg+1): t=i/seg*math.pi/2; R.append((b*(1-math.cos(t)),z1-b*(1-math.sin(t))))
        s.grid([[MM@Vector((*(p-q*ins),z)) for p,q in zip(o,nn)] for ins,z in R],cv=True,cap=(True,True))
def rr(w,h,r,n=5,cx=0,cy=0):
    """a rounded rectangle, going round"""
    o=[]
    for qx,qy,a0 in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)): o+=[(cx+qx*(w/2-r)+r*math.cos(math.radians(a0+90*i/n)),cy+qy*(h/2-r)+r*math.sin(math.radians(a0+90*i/n))) for i in range(n+1)]
    return o
def smooth_pts(pts,sub,closed=True): return [(p.x,p.y) for p in curve([Vector((a,b,0)) for a,b in pts],sub,closed)[0]]
# ---- soft solids: describe the inside with a distance field, get a smooth skin back (for gloves, a blown jug, a carved handle)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def cone(P,a,b,ra,rb,flat=1,up=(0,0,1)):
    """a rounded, tapering finger from a to b; flat<1 squashes it along up"""
    a,b,u=(np.array(tuple(q),np.float32) for q in (a,b,up)); pa=P-a; ba=b-a; pa=pa+np.outer(pa@u,u).reshape(pa.shape)*(1/flat-1) if flat!=1 else pa; ba=ba+u*(ba@u)*(1/flat-1) if flat!=1 else ba
    h=np.clip((pa@ba)/(ba@ba),0,1); return np.linalg.norm(pa-h[...,None]*ba,axis=-1)-(ra+(rb-ra)*h)
def rbx(P,c,h,r):
    q=np.abs(P-np.array(c,np.float32))-(np.array(h,np.float32)-r); return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def skin(name,f,lo,hi,h,smooth=2):
    """surface nets: f(points)->distance, sampled every h metres between lo and hi"""
    ax=[np.arange(lo[i],hi[i]+h,h,dtype=np.float32) for i in range(3)]; D=np.stack([f(np.stack(np.meshgrid(x,ax[1],ax[2],indexing='ij'),-1)[0]) for x in ax[0][:,None]]).astype(np.float32); n=D.shape
    C={(i,j,k):D[i:n[0]-1+i,j:n[1]-1+j,k:n[2]-1+k] for i in (0,1) for j in (0,1) for k in (0,1)}; Sg=sum((v<0).astype(np.int8) for v in C.values()); mk=(Sg>0)&(Sg<8); acc=np.zeros((*mk.shape,3),np.float32); cnt=np.zeros(mk.shape,np.float32)
    for a in C:
        for d in range(3):
            if a[d]: continue
            b=tuple(1 if e==d else a[e] for e in range(3)); A,B=C[a],C[b]; x=(A<0)!=(B<0); t=np.where(x,A/np.where(x,A-B,1),0); p=np.broadcast_to(np.array(a,np.float32),(*mk.shape,3)).copy(); p[...,d]+=t; acc+=p*x[...,None]; cnt+=x
    ids=np.full(mk.shape,-1,np.int64); ids[mk]=np.arange(mk.sum()); V=(np.argwhere(mk)+acc[mk]/cnt[mk][:,None])*h+np.array(lo,np.float32); F=[]
    for d in range(3):
        e,g=[q for q in range(3) if q!=d]; s0=[slice(None)]*3; s1=[slice(None)]*3; s0[d]=slice(0,-1); s1[d]=slice(1,None); A,B=D[tuple(s0)]<0,D[tuple(s1)]<0; I=np.argwhere(A!=B); I=I[(I[:,e]>0)&(I[:,g]>0)&(I[:,e]<n[e]-1)&(I[:,g]<n[g]-1)]; fl=A[tuple(I.T)]
        def at(de,dg): J=I.copy(); J[:,e]-=de; J[:,g]-=dg; return ids[tuple(J.T)]
        q=np.stack([at(0,0),at(1,0),at(1,1),at(0,1)],1); w=fl if d!=1 else ~fl; q[~w]=q[~w][:,::-1]; F.append(q)
    F=np.concatenate(F); me=bpy.data.meshes.new(name); me.from_pydata(V.tolist(),[],F.tolist()); ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    if smooth: relax(ob,smooth)
    me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.update(); return ob
def vco(ob): a=np.empty(len(ob.data.vertices)*3,np.float32); ob.data.vertices.foreach_get('co',a); return a.reshape(-1,3)
def vno(ob): a=np.empty(len(ob.data.vertices)*3,np.float32); ob.data.vertices.foreach_get('normal',a); return a.reshape(-1,3)
def setco(ob,a): ob.data.vertices.foreach_set('co',a.astype(np.float32).ravel()); ob.data.update()
def relax(ob,n=2,k=.5,keep=True):
    """even the skin out; keep=True pushes back so it does not shrink"""
    E=np.empty(len(ob.data.edges)*2,np.int64); ob.data.edges.foreach_get('vertices',E); E=E.reshape(-1,2); V=vco(ob).astype(np.float64); m=len(V); c=np.bincount(E.ravel(),minlength=m)[:,None]
    for i in range(n):
        for s in ((k,-k*1.04) if keep else (k,)): L=np.stack([np.bincount(E[:,0],V[E[:,1],d],m)+np.bincount(E[:,1],V[E[:,0],d],m) for d in range(3)],1)/np.maximum(c,1)-V; V+=L*s
    setco(ob,V)
def noise3(P,scale,seed=0,oct=2):
    """soft repeating-free noise for many points at once, about -1..1"""
    r=np.random.default_rng(seed); o=0; n=32; G=r.random((n,n,n)).astype(np.float32)*2-1
    for k in range(oct):
        q=P*scale*2**k+seed*3.7; i=np.floor(q).astype(np.int64); f=q-i; f=f*f*(3-2*f); v=0
        for a in (0,1):
            for b in (0,1):
                for c in (0,1): v=v+G[(i[:,0]+a)%n,(i[:,1]+b)%n,(i[:,2]+c)%n]*(f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2])
        o=o+v/2**k
    return o
def vcol(ob,C):
    """one colour per point, linear"""
    me=ob.data; [me.color_attributes.remove(a) for a in list(me.color_attributes) if a.name=='c']; ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); L=np.empty(len(me.loops),np.int64); me.loops.foreach_get('vertex_index',L); A=np.ones((len(L),4),np.float32); A[:,:3]=C[L]; ca.data.foreach_set('color',A.ravel()); me.color_attributes.active_color=ca
def vmat(ob,mats,idx):
    """a material per face from a number per point (highest wins)"""
    me=ob.data; me.materials.clear(); [me.materials.append(bpy.data.materials.get(m) or bpy.data.materials.new(m)) for m in mats]; me.polygons.foreach_set('material_index',np.array([max(idx[v] for v in p.vertices) for p in me.polygons],np.int32)); me.update()
def fcol(ob,cols,extra=None,ec=None):
    """a colour per face, by its material; points marked in extra get ec"""
    me=ob.data; [me.color_attributes.remove(a) for a in list(me.color_attributes) if a.name=='c']; ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); n=len(me.loops); L=np.empty(n,np.int64); me.loops.foreach_get('vertex_index',L); m=np.empty(len(me.polygons),np.int64); me.polygons.foreach_get('material_index',m); t=np.empty(len(m),np.int64); me.polygons.foreach_get('loop_total',t); A=np.ones((n,4),np.float32); A[:,:3]=np.array(cols,np.float32)[np.repeat(m,t)]
    if extra is not None: A[extra[L],:3]=ec
    ca.data.foreach_set('color',A.ravel()); me.color_attributes.active_color=ca
def cloth_uv(ob,side,rounds=6):
    """cut a skin into a few big pieces like a tailor: side(centre,normal)->piece number, tidied so no scraps are left, seams where pieces meet"""
    bm=bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table(); c=[side(f.calc_center_median(),f.normal) for f in bm.faces]; nb=[[g.index for e in f.edges for g in e.link_faces if g is not f] for f in bm.faces]
    for _ in range(rounds): c=[max(set(q),key=lambda k:(q.count(k),k==c[i])) if (q:=[c[j] for j in nb[i]]) and q.count(c[i])<2 else c[i] for i in range(len(c))]
    seen=[-1]*len(c); parts=[]
    for i in range(len(c)):     # scraps join whatever is around them
        if seen[i]>=0: continue
        st=[i]; seen[i]=len(parts); P=[i]
        while st:
            for j in nb[st.pop()]:
                if seen[j]<0 and c[j]==c[i]: seen[j]=len(parts); P.append(j); st.append(j)
        parts.append(P)
    for P in sorted(parts,key=len):
        if len(P)<45:
            q=[c[j] for i in P for j in nb[i] if c[j]!=c[P[0]]]
            if q: k=max(set(q),key=q.count); [c.__setitem__(i,k) for i in P]
    for e in bm.edges: e.seam=len(e.link_faces)==2 and c[e.link_faces[0].index]!=c[e.link_faces[1].index]
    bm.to_mesh(ob.data); bm.free()
def cook(name,hi,lo,size=2048,out=.0035,uv=66,sides=None):
    """bake a fine skin's colour, finish and relief onto a light one. returns the light one, ready for finish(normal=True)"""
    sc=bpy.context.scene; gpu(); bpy.context.view_layer.update(); act(lo); lo.data.uv_layers.new(name='uv') if 'uv' not in lo.data.uv_layers else None; lo.data.materials.clear(); m=bpy.data.materials.new('ck_'+name); m['done']=1; m.use_nodes=True; lo.data.materials.append(m); nt=m.node_tree
    cloth_uv(lo,sides) if sides else None; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.unwrap(method='ANGLE_BASED',margin=.004) if sides else bpy.ops.uv.smart_project(angle_limit=math.radians(uv),island_margin=.004); bpy.ops.object.mode_set(mode='OBJECT'); im={}; FLAT.update({m.name:(1,1)}) if sides else None
    mats=[q for q in hi.data.materials if q]; b_=lambda q:next(n for n in q.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); o_=lambda q:next(n for n in q.node_tree.nodes if n.type=='OUTPUT_MATERIAL')
    for k in ('c','r','n'):
        i=bpy.data.images.new(name+k,size,size,float_buffer=k=='c',is_data=k!='c'); im[k]=i; t=nt.nodes.new('ShaderNodeTexImage'); t.name=k; t.image=i; [setattr(q,'select',False) for q in nt.nodes]; t.select=True; nt.nodes.active=t; undo=[]
        if k!='n':
            for q in mats:
                b,o=b_(q),o_(q); s=b.inputs['Base Color' if k=='c' else 'Roughness']; e=q.node_tree.nodes.new('ShaderNodeEmission'); q.node_tree.links.new(s.links[0].from_socket,e.inputs[0]) if s.links else setattr(e.inputs[0],'default_value',tuple(s.default_value) if k=='c' else (s.default_value,)*3+(1,)); q.node_tree.links.new(e.outputs[0],o.inputs[0]); undo.append((q,b,o,e))
        sc.cycles.samples=4 if k!='n' else 16; act(lo); hi.select_set(True); bpy.context.view_layer.objects.active=lo; bpy.ops.object.bake(type='NORMAL' if k=='n' else 'EMIT',use_selected_to_active=True,cage_extrusion=out,max_ray_distance=out*2.2,margin=10,use_clear=True)
        for q,b,o,e in undo: q.node_tree.links.new(b.outputs[0],o.inputs[0]); q.node_tree.nodes.remove(e)
    b=nt.nodes['Principled BSDF']; uvn=nt.nodes.new('ShaderNodeUVMap'); uvn.uv_map='uv'; [nt.links.new(uvn.outputs[0],nt.nodes[k].inputs[0]) for k in im]; nt.links.new(nt.nodes['c'].outputs[0],b.inputs['Base Color']); nt.links.new(nt.nodes['r'].outputs[0],b.inputs['Roughness']); nn=nt.nodes.new('ShaderNodeNormalMap'); nn.uv_map='uv'; nt.links.new(nt.nodes['n'].outputs[0],nn.inputs[1]); nt.links.new(nn.outputs[0],b.inputs['Normal'])
    bpy.data.objects.remove(hi); bpy.context.view_layer.update(); return lo
def light(hi,n,co=None):
    """a light copy with about n triangles. co=calmer point positions (leave small wrinkles to the relief picture)"""
    o=hi.copy(); o.data=hi.data.copy(); o.name=hi.name+'_lo'; bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); act(o); setco(o,co) if co is not None else None; d=o.modifiers.new('d','DECIMATE'); d.ratio=n/tris(o); d.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='d'); o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool)); return o
def relief(mat,img,strength=.5,dist=.001):
    """press a height picture (on the 'uv' map) into a material that is already made"""
    nt=bpy.data.materials[mat].node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img,check_existing=True); t.image.colorspace_settings.name='Non-Color'; u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='uv'; nt.links.new(u.outputs[0],t.inputs[0]); p=nt.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=strength; p.inputs['Distance'].default_value=dist; nt.links.new(t.outputs[0],p.inputs['Height'])
    if b.inputs['Normal'].links: nt.links.new(b.inputs['Normal'].links[0].from_socket,p.inputs['Normal'])
    nt.links.new(p.outputs[0],b.inputs['Normal'])
def grain(ob,mat,axis=2,tile=.16):
    """lay a wood picture over a part so the grain runs one way (axis 0 x, 1 y, 2 z)"""
    me=ob.data; k=[i for i,m in enumerate(me.materials) if m.name.split('.')[0]==mat]; uv=me.uv_layers['uv'].data
    for p in me.polygons:
        if p.material_index not in k: continue
        n=p.normal; d=max(range(3),key=lambda i:abs(n[i])); o=[i for i in range(3) if i!=d]; v=axis if axis in o else o[1]; u=next(i for i in o if i!=v)
        for li in p.loop_indices: c=me.vertices[me.loops[li].vertex_index].co; uv[li].uv=((c[u]+c[d]*.35+d*.31)/tile,c[v]/tile)
    return ob
