# The garage and road things that used to look like toys, made properly: fuel churn, floor jack, tyre stack, wheel gun, hard hat, chainsaw.
#   export MALL_TMP=<temp folder>; python r_garage_art.py          the pictures, first
#   blender -b --python r_garage.py -- look track-jack             quick pictures
#   blender -b --python r_garage.py -- make track-jack             the shelf file, download, iPhone file, thumbnail and meta   (no ids = all six)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from r_court import *; from n_lib import *; from r_court import fil,V
import r_lib; ITEMS.clear()
VW=[(.75,-1.5,.55),(-1.4,-.8,.40),(.7,1.4,.65)]; BLACK,DARK='#46464c','#38383d'
def mm(p): return [(a*.001,b*.001,*c) for a,b,*c in p]
def mats():
    """dark things are kept a little lighter than life, so their shape reads in a dim shop; metal is only part metal, so it is never black"""
    M('poly',.58,var=.03,vs=90); M('rub',.74,var=.04,vs=70); M('steel',.27,.52,var=.03,vs=60,rvar=.03); M('cast',.46,.45,var=.04,vs=80,rvar=.03,bump=.25,bs=900,bd=.0004); M('alu',.30,.50,var=.03,vs=70,rvar=.03); M('bolt',.32,.50); M('coat',.34,var=.03,vs=24,rvar=.03); M('brass',.28,.58,var=.03,vs=90); M('chrome',.16,.58); M('hole',.9); knurl()
def knurl(n='knurl',pitch=.0042,depth=.0009):
    """diamond knurling as relief: two sets of waves winding opposite ways. it follows the 'uv' map (metres round, metres along)"""
    M(n,.36,.62); nt=bpy.data.materials[n].node_tree; b=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'); N_=lambda t:nt.nodes.new('ShaderNode'+t); L=nt.links.new; u=N_('UVMap'); u.uv_map='uv'; hs=[]
    for s in (1,-1): w=N_('VectorMath'); w.operation='DOT_PRODUCT'; L(u.outputs[0],w.inputs[0]); w.inputs[1].default_value=(math.tau/pitch,s*math.tau/pitch,0); c=N_('Math'); c.operation='SINE'; L(w.outputs['Value'],c.inputs[0]); hs.append(c.outputs[0])
    m=N_('Math'); m.operation='MAXIMUM'; L(hs[0],m.inputs[0]); L(hs[1],m.inputs[1]); p=N_('Bump'); p.inputs['Strength'].default_value=1; p.inputs['Distance'].default_value=depth; p.invert=True; L(m.outputs[0],p.inputs['Height']); L(p.outputs[0],b.inputs['Normal'])
    r_=N_('MapRange'); L(m.outputs[0],r_.inputs[0]); [setattr(r_.inputs[i+1],'default_value',q) for i,q in enumerate((.2,1,1.12,.45))]; v=next(q for q in nt.nodes if q.type=='VERTEX_COLOR'); x=N_('VectorMath'); x.operation='SCALE'; L(v.outputs[0],x.inputs[0]); L(r_.outputs[0],x.inputs['Scale']); L(x.outputs[0],b.inputs['Base Color'])
def pict(n,f,w,h,rough=.36,metal=0,dens=1.4,**k): M(n,rough,metal,img=ART+f+'.png',**k); FLAT[n]=(w,h); DENS[n]=dens; return n
# ---- distance fields (numpy) for moulded parts, on top of n_lib's
F32=lambda q:np.array(q,np.float32)
def poly2(p,pts):
    pts=F32(pts); d=np.full(p.shape[:-1],1e9,np.float32); s=np.ones(p.shape[:-1],np.float32)
    for i in range(len(pts)):
        a,b=pts[i],pts[i-1]; e=b-a; w=p-a; t=np.clip((w@e)/(e@e),0,1); q=w-t[...,None]*e; d=np.minimum(d,(q*q).sum(-1)); c1=p[...,1]>=a[1]; c2=p[...,1]<b[1]; c3=e[0]*w[...,1]>e[1]*w[...,0]; s=np.where((c1&c2&c3)|(~c1&~c2&~c3),-s,s)
    return s*np.sqrt(d)
def ext(P,ax,pts,lo,hi,r):
    """a flat outline pushed along axis ax from lo to hi, with round edges. pts are in the other two axes, in order"""
    o=[i for i in range(3) if i!=ax]; a=poly2(P[...,o],pts)+r; h=np.abs(P[...,ax]-(lo+hi)/2)-(hi-lo)/2+r; return np.minimum(np.maximum(a,h),0)+np.hypot(np.maximum(a,0),np.maximum(h,0))-r
def cyd(P,a,b,r,rd=.002):
    a,b=F32(a),F32(b); u=b-a; L=float(np.linalg.norm(u)); u=u/L; w=P-a; h=w@u; q=np.linalg.norm(w-h[...,None]*u,axis=-1)-r+rd; v=np.abs(h-L/2)-L/2+rd; return np.minimum(np.maximum(q,v),0)+np.hypot(np.maximum(q,0),np.maximum(v,0))-rd
def chain(P,pts,r,flat=1,up=(1,0,0)):
    R=r if hasattr(r,'__len__') else [r]*len(pts); return np.minimum.reduce([cone(P,a,b,ra,rb,flat,up) for a,b,ra,rb in zip(pts,pts[1:],R,R[1:])])
def path(pts,n): return [tuple(p) for p in curve([Vector(q) for q in pts],n)[0]]
def bump1(x,c,w): return np.exp(-((x-c)/w)**2)
def cut(a,b,r): return smax(a,-b,r)
def moulded(name,f,lo,hi,h,mat,col,tris_,out=.0035,smooth=2,parts=None,dens=None,size=2048,fine=None):
    """skin a field, colour it by place (col(V,N)->rgb), and hand back a light copy that carries the fine shape as a picture. fine(V,N)->metres in or out: small relief that only the picture carries. parts(V,N)->material number per point when mat is a list"""
    h_=skin(name,f,lo,hi,h,smooth); v,n=vco(h_),vno(h_); ml=mat if isinstance(mat,list) else [mat]
    vmat(h_,ml,parts(v,n) if parts else np.zeros(len(v),int)); vcol(h_,F32(col(v,n))); setco(h_,v+n*fine(v,n)[:,None]) if fine else None; l_=light(h_,tris_,v if fine else None); o=cook(name,h_,l_,size=size,out=out)
    if dens: DENS['ck_'+name]=dens
    return o
def paintc(n,base): return np.tile(F32(hx(base)),(n,1))
# ---- small hard parts
class G(N):
    def tick(s,name):
        n=sum(len(f[0])-2 for f in s.f); print('DBG',s.name,name,n-getattr(s,'_n',0),n); s._n=n
    def bolt(s,c,ax,r=.006,h=.004,washer=1,mat=('bolt','#b4b7ba'),n=6):
        s.m(*mat); 
        if washer: s.turn([(r*1.75,-.0005),(r*1.65,h*.35),(r*1.0,h*.35)],c,ax,9)
        s.turn([(r*1.12,h*.2),(r*1.10,h*.95),(r*.90,h*1.08)],c,ax,n); s.disc(c,ax,r*.90,h*1.08,n)
    def disc(s,c,ax,r,h,n):
        ax=Vector(ax).normalized(); x=(ax.cross(Vector((0,0,1))) if abs(ax.z)<.9 else Vector((1,0,0))); x=(x-ax*x.dot(ax)).normalized(); y=ax.cross(x); c=Vector(c); s.g+=1; s.keep.add(s.g); s.face([c+ax*h+(x*math.cos(j/n*T)+y*math.sin(j/n*T))*r for j in range(n)])
    def socket(s,c,ax,r=.005,h=.005,mat=('bolt','#8d9094')):
        s.m(*mat); s.turn([(r,-.001),(r,h*.85),(r*.86,h),(r*.55,h)],c,ax,10); s.m('hole','#141416'); s.turn([(r*.55,h),(r*.50,h*.45),(0,h*.45)],c,ax,6)
    def plate(s,out,holes,t0,t1,b=.0012,frame=None,back=1):
        """a flat plate with real holes; outline and holes are [(x,y)], t0..t1 its thickness"""
        MM=frame or Matrix.Identity(4); loops=[]
        for L_,sg in [(out,1)]+[(h,-1) for h in holes]:
            o=[Vector(p[:2]) for p in L_]; n=len(o); ar=sum(o[i].x*o[(i+1)%n].y-o[(i+1)%n].x*o[i].y for i in range(n)); o=o if ar>0 else o[::-1]; nn=[]
            for i in range(n): a=(o[i]-o[i-1]).normalized(); d=(o[(i+1)%n]-o[i]).normalized(); q=Vector((a.y+d.y,-a.x-d.x)); nn.append(q.normalized() if q.length>1e-6 else Vector((a.y,-a.x)))
            ins=[p-q*b*sg for p,q in zip(o,nn)]; q=b if t1>t0 else -b; R=([(ins,t0),(o,t0+q)] if back else [(o,t0)])+[(o,t1-q),(ins,t1)] if b else [(o,t0),(o,t1)]; ins=ins if b else o
            m0,c0=s.mat,s.c; s.grid([[MM@Vector((p.x,p.y,z)) for p in r] for r,z in R],cv=True); loops.append((ins if back else o,ins)); s.mat,s.c=m0,c0
        for z,w in ((t0,-1),(t1,1)):
            w0=w; w=w if t1>t0 else -w; bm=bmesh.new(); E=[]
            for L_ in [q[w0>0] for q in loops]: vs=[bm.verts.new((p.x,p.y,z)) for p in L_]; E+=[bm.edges.new((vs[i],vs[(i+1)%len(vs)])) for i in range(len(vs))]
            bmesh.ops.triangle_fill(bm,edges=E,use_beauty=True); s.g+=1; s.keep.add(s.g)
            for f in bm.faces: p=[<email> for v in f.verts]; f.normal_update(); s.face(p if f.normal.z*w>0 else p[::-1])
            bm.free()
    def knurled(s,c,ax,r,a,b,seg,col):
        s.m('knurl',col); ax=Vector(ax).normalized(); x=(ax.cross(Vector((0,0,1))) if abs(ax.z)<.9 else Vector((1,0,0))); x=(x-ax*x.dot(ax)).normalized(); y=ax.cross(x); c=Vector(c); s.grid([[c+ax*h+(x*math.cos(j/seg*T)+y*math.sin(j/seg*T))*r for j in range(seg+1)] for h in (a,b)],uv=lambda i,j:(j/seg*T*r,(a,b)[i]))
    def decal(s,mat,w,h,M_,flip=False):
        """a printed picture lying in a frame's x-y plane, facing its +z"""
        s.m(mat); s.g+=1; s.keep.add(s.g); P=[M_@Vector((x*w/2,y*h/2,0)) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))]; s.face(P,[(0,0),(1,0),(1,1),(0,1)])
def frame(o,x,y): x=Vector(x).normalized(); y=Vector(y).normalized(); z=x.cross(y); return Matrix.Translation(Vector(o))@Matrix((x,y,z)).transposed().to_4x4()
FACE={'-y':((1,0,0),(0,0,1)),'+y':((-1,0,0),(0,0,1)),'+x':((0,1,0),(0,0,1)),'-x':((0,-1,0),(0,0,1)),'+z':((1,0,0),(0,1,0))}
# ---- a thing whose pictures are already made (the tyres): skip the unwrap and the bake, write the same four files
def ship(id,ob,c,orm,nm,shelf=1024,big=2048):
    import shelf as sh; me=ob.data; act(ob); P=vco(ob); lo,hi=P.min(0),P.max(0); me.transform(Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))); dims=[round(float(v),3) for v in hi-lo]; pic={}
    for k,f in (('c',c),('orm',orm),('n',nm)): o=TMP+'/%s_%s'%(id,k); sh._py("import sys; from PIL import Image; im=Image.open(sys.argv[1]).convert('RGB'); B,s=int(sys.argv[3]),int(sys.argv[4]); im.resize((B,B),Image.LANCZOS).save(sys.argv[2]+'.jpg',quality=87); im.resize((s,s),Image.LANCZOS).save(sys.argv[2]+'_s.webp',quality=int(sys.argv[5]),method=6)",f,o,big,shelf if k!='orm' else shelf//2,80 if k!='n' else 72); pic[k]=o
    def mat(sm):
        m=bpy.data.materials.new(id+('_s' if sm else '')); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new
        def T_(k,cs): t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(pic[k]+('_s.webp' if sm else '.jpg')); t.image.colorspace_settings.name=cs; return t.outputs[0]
        L(T_('c','sRGB'),b.inputs['Base Color']); s=nt.nodes.new('ShaderNodeSeparateColor'); L(T_('orm','Non-Color'),s.inputs[0]); L(s.outputs[1],b.inputs['Roughness']); L(s.outputs[2],b.inputs['Metallic']); n=nt.nodes.new('ShaderNodeNormalMap'); L(T_('n','Non-Color'),n.inputs[1]); L(n.outputs[0],b.inputs['Normal']); return m
    big_,sm_=mat(0),mat(1); [me.color_attributes.remove(a) for a in list(me.color_attributes)]; me.materials.clear(); me.materials.append(big_); [setattr(p,'material_index',0) for p in me.polygons]; me.uv_layers[0].name='atlas'
    def put(path,m,draco,fmt):
        me.materials[0]=m; kw=dict(filepath=path,export_format='GLB',use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_image_format=fmt,export_animations=False,export_cameras=False,export_lights=False,export_vertex_color='NONE',export_extras=False,export_copyright='')
        if draco: kw.update(export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=13,export_draco_normal_quantization=8,export_draco_texcoord_quantization=12)
        act(ob); bpy.ops.export_scene.gltf(**kw)
    ob.name=id; put(SITE+'get/%s.glb'%id,big_,False,'AUTO'); put(SITE+'assets/shelf/%s.glb'%id,sm_,True,'WEBP'); me.materials[0]=big_; act(ob)
    bpy.ops.wm.usd_export(filepath=SITE+'get/%s.usdz'%id,selected_objects_only=True,export_materials=True,generate_preview_surface=True,generate_materialx_network=False,export_textures_mode='NEW',overwrite_textures=True,export_animation=False,convert_orientation=True,export_global_up_selection='Y',export_global_forward_selection='NEGATIVE_Z',root_prim_path='/root',export_lights=False,export_cameras=False)
    kb=lambda p:round(os.path.getsize(p)/1024); md=dict(id=id,size=dims,tris=tris(ob),shelf_kb=kb(SITE+'assets/shelf/%s.glb'%id),get_kb=kb(SITE+'get/%s.glb'%id),usdz_kb=kb(SITE+'get/%s.usdz'%id),parts=None); json.dump(md,open(META+id+'.json','w')); print('SHELF',json.dumps(md)); ob.name='x_'+id; return md
# shelf.finish once more, with lighter pictures: the finish picture carries no shading of its own (nothing reads it), shading is sampled finer so it is not grainy, and only the colour picture is full size on the shelf
import n_lib as _nl
_q=_nl._s.replace(_nl._o,"_uv0(me); bpy.ops.uv.average_islands_scale(); _uv1(me);").replace(_nl._p,"_plain(J); "+_nl._p)
_q=_q.replace("margin=6,","margin=18,"); assert _q.count("margin=18,")==3
for _a,_b in (("pack_islands(margin=3.0/size","pack_islands(margin=6.5/size"),("orm=np.concatenate([A,","orm=np.concatenate([np.ones_like(A),"),("scn.cycles.samples=48","scn.cycles.samples=400"),("quality=90)","quality=int(sys.argv[5]))"),("quality=82,method=6","quality=int(sys.argv[4]),method=6"),("f+'.npy',f,shelf)","f+'.npy',f,*dict(c=(shelf,80,87),orm=(shelf//2,62,74),n=(shelf*3//4,68,80)).get(k,(shelf,80,87)))")): assert _q.count(_a)==1,_a; _q=_q.replace(_a,_b)
exec(_q,_nl._sh.__dict__|{'_uv0':_nl._uv0,'_uv1':_nl._uv1,'_plain':_nl._plain},_n2:={}); _fin=_n2['finish']
def rightway(obs):
    """every face looks outward. A face that looks inward bakes dark, because its shading rays start inside the thing. Each run of faces that agree with each other is judged by which side sees more open air"""
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); V=[]; F=[]
    for o in obs: b=len(V); V+=[<email> for v in o.data.vertices]; F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    tree=BVHTree.FromPolygons(V,F); D=[Vector((math.sqrt(1-((i+.5)/24)**2)*math.cos(i*2.39996),math.sqrt(1-((i+.5)/24)**2)*math.sin(i*2.39996),(i+.5)/24)) for i in range(24)]; tot=0
    for o in obs:
        bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); R=o.matrix_world.to_3x3(); seen=set(); flip=[]
        for f0 in bm.faces:
            if f0.index in seen: continue
            seen.add(f0.index); isl=[f0]; todo=[f0]
            while todo:
                f=todo.pop()
                for e in f.edges:
                    if len(e.link_loops)!=2: continue
                    a,b=e.link_loops
                    if a.vert==b.vert: continue   # the two faces disagree: judge them apart
                    g=b.face if a.face==f else a.face
                    if g.index not in seen: seen.add(g.index); isl.append(g); todo.append(g)
            sc=0
            for f in (isl if len(isl)<160 else isl[::len(isl)//120]):
                n=(<email>).normalized(); t=n.orthogonal().normalized(); u=n.cross(t); p=<email>_center_median(); A=f.calc_area()
                for sg in (1,-1): sc+=sg*A*sum(tree.ray_cast(p+n*sg*1e-4,(t*q.x+u*q.y+n*sg*q.z))[0] is None for q in D)
            if sc<0: flip+=isl
        bmesh.ops.reverse_faces(bm,faces=flip) if flip else None; bm.to_mesh(o.data); bm.free(); tot+=len(flip)
    print('DBG turned outward',tot); return obs
def finish(id,obs,**k): return ship(id,obs[0],*READY[id]) if id in READY else _fin(id,rightway(obs),**k)
r_lib.finish=finish; READY={'track-tyre-stack':(ART+'g_tyre_c.png',ART+'g_tyre_orm.png',ART+'g_tyre_n.png')}
# ------------------------------------------------------------------ four tyres
@item('track-tyre-stack',views=[(.75,-1.5,.75),(-1.4,-.8,.25),(.1,-1.0,1.6)],thumb=th((.75,-1.5,.80),1.12))
def a():
    ROWS=dict(tread=(0,.42),top=(.43,.70),low=(.71,.90),inn=(.91,1.0)); nT=48; HF=nT//2; NM='tyre'
    m=bpy.data.materials.new(NM); m['done']=1; m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; T_=lambda f,cs:(lambda t:(setattr(t,'image',bpy.data.images.load(f)),setattr(t.image.colorspace_settings,'name',cs),t.outputs[0])[-1])(nt.nodes.new('ShaderNodeTexImage'))
    nt.links.new(T_(ART+'g_tyre_c.png','sRGB'),b.inputs['Base Color']); q=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(T_(ART+'g_tyre_orm.png','Non-Color'),q.inputs[0]); nt.links.new(q.outputs[1],b.inputs['Roughness']); q=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(T_(ART+'g_tyre_n.png','Non-Color'),q.inputs[1]); nt.links.new(q.outputs[0],b.inputs['Normal'])
    tread=[(.3300,.1425,.004),(.3470,.1345,.070),(.3590,.1200,.130),(.3655,.0900,.225)]; tread=tread+[(r,-z,1-v) for r,z,v in tread[::-1]]
    full=[(.3300,.1425,.01),(.3050,.1460,.194),(.2720,.1425,.448),(.2450,.1300,.680),(.2320,.1235,.790),(.2285,.1170,.850),(.2270,.0980,.985)]; less=[full[0],full[1],full[-1]]
    V_,F_,U_=[],[],[]
    def strip(row,prof,sg,MM,flip):
        """prof [(r,z,v)] ; sg: which way the picture runs"""
        lo,hi=ROWS[row]; i0=len(V_)
        for r,z,v in prof: V_.extend(MM@Vector((r*math.cos(j/nT*T),r*math.sin(j/nT*T),z)) for j in range(nT))
        for i in range(len(prof)-1):
            for j in range(nT):
                a_,b_=i0+i*nT,i0+(i+1)*nT; k=(j+1)%nT; w=lambda t:1-(lo+(hi-lo)*t); u0,u1=(j%HF)/HF,(j%HF+1)/HF; u0,u1=(u0,u1) if sg>0 else (1-u0,1-u1); f=[a_+j,a_+k,b_+k,b_+j]; u=[(u0,w(prof[i][2])),(u1,w(prof[i][2])),(u1,w(prof[i+1][2])),(u0,w(prof[i+1][2]))]
                F_.append(f[::-1] if flip else f); U_.append(u[::-1] if flip else u)
    z=.146
    for k,(dx,dy,rz,tl) in enumerate(((0,0,8,0),(.011,-.007,71,.25),(-.012,.008,-38,-.3),(.009,.010,-62,.35))):
        MM=Matrix.Translation((dx,dy,z))@Matrix.Rotation(math.radians(tl),4,'Y')@Matrix.Rotation(math.radians(rz),4,'Z'); z+=.2935; top=k==3
        strip('tread',tread,-1,MM,True); strip('top' if top else 'low',full if top else less,-1,MM,False); strip('low',[(r,-z_,v) for r,z_,v in less],1,MM,True)
        strip('inn',[(.2270,.0980,.05),(.3350,.0,.95)] if not top else [(.2270,.0980,.02),(.3150,.0700,.45),(.3350,0,.95)],-1,MM,False); strip('inn',[(.2270,-.0980,.05),(.3350,.0,.95)],1,MM,True)
    # weld neighbours so light flows round the shoulder, keep the picture's own seams
    me=bpy.data.meshes.new('stack'); me.from_pydata(V_,[],F_); uv=me.uv_layers.new(name='uv'); [setattr(uv.data[li],'uv',U_[p.index][q]) for p in me.polygons for q,li in enumerate(p.loop_indices)]
    ob=bpy.data.objects.new('stack',me); bpy.context.scene.collection.objects.link(ob); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.update()
    n=sum((p.normal.dot(p.center-Vector((0,0,p.center.z))) for p in list(me.polygons)[:nT])); print('OUTWARD',n>0); return [ob]
# ------------------------------------------------------------------ the fuel churn: a moulded body, a dry-break nozzle, an air hose
@item('track-fuel-can',views=VW,thumb=th((.75,-1.5,.50),1.12),size=2048,shelf=768,normal=True,ao_dist=.045,ao=.55)
def a():
    mats(); M('hdpe',.34,var=.025,vs=24,rvar=.03); pict('lab','g_fuel',.180,.200,.34,dens=1.5); pict('labb','g_fuel_back',.150,.075,.40,dens=1.3); hx_,hy=.130,.140; ny=-.018
    LP=path([(0,.050,.452),(0,.108,.494),(0,.172,.494),(0,.212,.450),(0,.222,.372),(0,.212,.292),(0,.172,.246),(0,.110,.244)],4)
    def body(P):
        x,y,z=P[...,0],P[...,1],P[...,2]; t=np.clip(z/.46,0,1); w=1+.030*(1-t); Q=P.copy(); Q[...,0]=x*w; Q[...,1]=y*w; b=rbx(Q,(0,0,.236),(hx_,hy,.236),.040)
        b=smin(b,cone(P,(0,ny,.430),(0,ny,.500),.092,.058),.050); b=np.maximum(b,z-.523)
        for zc in (.052,.075,.392,.415): b=b+.0042*bump1(z,zc,.0052)*np.clip((np.maximum(np.abs(x)/hx_,np.abs(y)/hy)-.55)/.2,0,1)
        b=smin(b,chain(P,LP,.0195,.88,(1,0,0)),.020)
        for s,h in ((-1,.110),(1,.048)): b=cut(b,rbx(P,(0,s*.1405,.2335 if s<0 else .165),(.0985 if s<0 else .083,.0075,h if s<0 else .0455),.0060),.0022)
        b=cut(b,rbx(P,(0,.142,.046),(.058,.046,.026),.016),.007)          # a place for the other hand, low at the back
        b=cut(b,rbx(P,(0,0,-.003),(.092,.100,.0075),.006),.003); return b
    def col(v,n):
        c=paintc(len(v),'#c4201a'); x,y,z=v.T; st=(x>.1)&(np.abs(y+.074)<.0085)&(z>.100)&(z<.368); c[st]=hx('#e8a08c'); 
        for i in range(12): L=.0165 if i%4==0 else .0095; m=(x>.1)&(y>-.062)&(y<-.062+L)&(np.abs(z-(.112+i*.0225))<.0011); c[m]=hx('#f3ead6')
        g=(z>.03)&(z<.44); d=np.zeros(len(v)); 
        for zc in (.052,.075,.392,.415): d+=bump1(z,zc,.0040)
        c*=(1-.30*np.clip(d,0,1)*(np.abs(n[:,2])<.8)*(y<.146))[:,None]; return c
    b=moulded('fuel',body,(-.140,-.150,-.004),(.140,.246,.530),.0022,'hdpe',col,2300,out=.005,smooth=3)
    k=G('bits'); C=Vector((0,ny,0)); U=(0,0,1)
    k.decal('lab',.180,.200,frame((0,-.1334,.2335),*FACE['-y'])); k.decal('labb',.150,.075,frame((0,.1334,.165),*FACE['+y']))
    k.m('rub',BLACK); k.turn(mm([(56,515),(72,515.5),(74,517.5),(74,521),(72,523)]),C,U,32); k.m('alu','#c9ccce'); k.turn(mm([(70,522),(75.5,522.6),(76.5,524),(76.5,531),(75.2,532.6),(50,533.4)]),C,U,32)
    for i in range(8): a_=(i+.5)/8*T; k.socket(C+Vector((math.cos(a_)*.0625,math.sin(a_)*.0625,.5328)),U,.0062,.0062)
    k.m('alu','#c4c7ca'); k.turn(mm([(50,532),(47,535.5),(41.5,539),(40,543),(40,575),(43,577),(44.5,579)]),C,U,28); k.m('coat','#d2601c'); k.ribs(mm([(44.5,578.5,0),(50,579.5,0),(51.5,582,1),(51.5,601,1),(50,603.5,0),(44,604.5,0)]),C,n=18,depth=.0022,seg=2); k.m('alu','#d3d5d7'); k.turn(mm([(44,604),(43,607),(37.5,609),(37.5,634),(41,636),(41.8,638),(41.8,646),(40.6,648),(37.2,649.5),(36.6,671),(35,673.6),(31.5,674),(30.4,671),(30.4,652)]),C,U,28); k.m('rub',DARK); k.turn(mm([(30.4,653),(24,652),(20,656),(17,664),(12,666.5),(0,667)]),C,U,20)
    for s in (-1,1): k.m('steel','#a9adb1'); k.turn(mm([(5,-2),(5,7.5),(4.2,8.6),(0,8.6)]),C+Vector((s*.0365,0,.622)),(s,0,0),10)
    # the air hose: from the collar over to a fitting on the shoulder
    a0=Vector((.030,.058,.4715)); ax=Vector((.24,.46,1)).normalized()
    def nut(p,ax,c='#2d5f9a'): k.m('coat',c); k.turn(mm([(8,-1),(10,0),(10,7),(8.4,8)]),p,ax,6); k.m('alu','#c9ccce'); k.turn(mm([(7.6,7.6),(8.2,9),(8.2,15),(7,16.4)]),p,ax,12)
    nut(a0,ax); b0=C+Vector((.0215,.0345,.556)); bx=Vector((.45,.85,.30)).normalized(); nut(b0,bx); k.m('rub',BLACK); k.pipe([a0+ax*.012,a0+ax*.034,(a0+b0)/2+Vector((.020,.044,.012)),b0+bx*.034,b0+bx*.012],.0070,8,sub=4,caps=False)
    return [b,k.build(sharp=40)]
# ------------------------------------------------------------------ the floor jack: the saddle end faces you, the handle leans back
@item('track-jack',views=[(1.1,-1.35,.62),(-1.4,-.55,.40),(.9,1.3,.9)],thumb=th((1.15,-1.3,.60),1.12),size=2048,shelf=560,normal=True,ao_dist=.06,ao=.55)
def a():
    mats(); M('arm',.48,var=.03,vs=60); pict('side','g_jack',.220,.040,.36,dens=1.7); pict('top','g_jacktop',.150,.107,.38,dens=1.5); M('tubepaint',.30,var=.03,vs=60); YE='#e2a81a'; GR='#4b4d53'; k=G('jack'); Xa,Ya,Za=Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1)); PX=.1235
    # two side plates, cut out to save weight
    out=fil([(-.036,.026),(-.036,.060),(-.004,.080),(.150,.094),(.330,.152),(.470,.172),(.668,.172),(.690,.150),(.690,.088),(.600,.052),(.360,.034),(.060,.022)],[.012,.014,.05,.10,.10,.06,.018,.018,.03,.10,.10,.05],2)
    slot=lambda p,rr_:fil(p,rr_,2); holes=[slot([(.062,.040),(.074,.068),(.150,.075),(.176,.044)],.011),slot([(.206,.046),(.192,.080),(.300,.112),(.322,.054)],.014)]
    for s in (-1,1):
        MM=Matrix.Translation((s*PX,0,0))@Matrix(((0,0,1),(1,0,0),(0,1,0))).to_4x4(); k.m('coat',YE); k.plate(out,holes,-.0045*s,.0045*s,.0014,MM,0)
        k.decal('side',.220,.040,frame((s*(PX+.0050),.520,.128),(0,s,0),(0,0,1)))
        for y,z in ((.400,.150),(.660,.150),(.400,.062)): k.bolt((s*(PX+.0045),y,z),(s,0,0),.0072,.0050,0)
        # pivot shaft ends and a clip each side
        for y,z,r_ in ((.360,.110,.0150),(.620,.106,.0130)): k.m('steel','#c0c3c6'); k.turn([(r_*1.42,-.0005),(r_*1.42,.0030),(r_,.0032),(r_*.94,.0105)],(s*(PX+.0045),y,z),(s,0,0),12); k.disc((s*(PX+.0045),y,z),(s,0,0),r_*.94,.0105,12)
    # front axle and its two wide wheels
    k.m('steel','#a9adb0'); k.cyl((-.140,0,.045),(.140,0,.045),.0085,seg=10,caps=False); 
    def wheel(c,r_,w,ax=(1,0,0),seg=16,hub='#c5c8cb'):
        h=w/2; o_=1 if c.x>0 else -1; ax=Vector(ax)*o_; k.m('rub',BLACK); k.turn([(r_*.93,-h),(r_,-h*.72),(r_,h*.72),(r_*.93,h),(r_*.70,h*.92)],c,ax,seg); k.m('alu',hub); k.turn([(r_*.71,h*.90),(r_*.62,h*.90),(r_*.55,h*.50),(r_*.34,h*.50),(r_*.30,h*.98)],c,ax,seg); k.disc(c,ax,r_*.30,h*.98,seg); k.disc(c,-ax,r_*.93,h,seg)
    for s in (-1,1): wheel(Vector((s*.1605,0,.045)),.045,.050); k.m('steel','#c0c3c6'); k.bolt((s*.1850,0,.045),(s,0,0),.0085,.0054,0,('steel','#c0c3c6'))
    k.tick('plates, front wheels')
    # swivel casters at the back
    for s in (-1,1):
        c=Vector((s*.158,.640,0)); k.m('coat',YE); k.box(s*.150,.622,.103,.058,.074,.010,0); k.m('steel','#b5b8bb'); k.turn(mm([(20,88),(21,99),(17,103)]),c+Vector((0,-.012,0)),(0,0,1),12); wheel(c+Vector((0,.014,.034)),.034,.022,seg=12)
        for q in (-1,1): k.m('steel','#a5a9ad'); MM=Matrix.Translation(c+Vector((q*.0155,0,0)))@Matrix(((0,0,1),(1,0,0),(0,1,0))).to_4x4(); k.plate(fil([(-.031,.090),(.010,.090),(.026,.040),(.022,.024),(.006,.024),(-.016,.052)],.006,1),[],-.0014,.0014,0,MM)
        k.bolt(c+Vector((s*.0165,.014,.034)),(s,0,0),.0052,.004,0)
    k.tick('casters')
    # the lift arm, a little way up
    A=Vector((0,.360,.110)); th_=math.radians(15.5); d=Vector((0,-math.cos(th_),math.sin(th_))); n=Vector((0,math.sin(th_),math.cos(th_))); L=.352; F=Matrix.Translation(A)@Matrix((Xa,d,n)).transposed().to_4x4(); k.m('arm',GR)
    web=fil([(-.034,-.030),(-.036,.022),(-.010,.034),(.180,.030),(L+.006,.017),(L+.012,-.012),(.240,-.021),(.060,-.036)],[.02,.02,.02,.08,.012,.012,.10,.05],1)
    for s in (-1,1): SK=Matrix(((0,0,1),(1,0,0),(0,1,0))).to_4x4(); k.plate(web,[slot([(.050,-.014),(.052,.014),(.150,.013),(.165,-.012)],.009),slot([(.190,-.009),(.186,.011),(.280,.008),(.276,-.006)],.006)],-.0035,.0035,0,<email>((s*.066,0,0))@Matrix.Rotation(s*math.radians(-3.3)*-1,4,'Z')@SK)
    k.plate(fil([(-.066,-.010),(.066,-.010),(.0585,.180),(.0480,L-.030),(-.0480,L-.030),(-.0585,.180)],[.006,.006,.05,.010,.010,.05],2),[slot([(-.036,.040),(.036,.040),(.030,.150),(-.030,.150)],.014),slot([(-.026,.186),(.026,.186),(.022,.270),(-.022,.270)],.011)],.0245,.0310,.0012,F,0)
    k.m('steel','#b9bcbf'); k.cyl((-PX,A.y,A.z),(PX,A.y,A.z),.0135,seg=12,caps=False); E=A+d*L; k.cyl((-.060,E.y,E.z),(.060,E.y,E.z),.0095,seg=10); [k.bolt((s*.0600,E.y,E.z),(s,0,0),.0115,.0050,0,('steel','#c0c3c6')) for s in (-1,1)]
    k.tick('arm')
    # saddle: a post, a dish with teeth, a rubber pad cut in a cross
    k.m('coat',GR); k.rbox(E+Vector((0,0,.004)),(.074,.050,.034),.006,1); P0=E+Vector((0,0,.020)); k.m('steel','#a9adb0'); k.turn(mm([(22,-2),(24,8),(50,14),(54,17),(54,23.5),(48,24.6),(46.5,21)]),P0,(0,0,1),18); k.m('rub',BLACK); k.turn(mm([(46.8,21),(46.8,27),(45,28.6)]),P0,(0,0,1),18); k.disc(P0,(0,0,1),.045,.0286,18)
    for i in range(4): a_=(i+.5)/4*T; k.m('steel','#a9adb0'); k.rbox(P0+Vector((math.cos(a_)*.0505,math.sin(a_)*.0505,.0265)),(.0085,.024,.010),.0022,1,Matrix.Rotation(a_,4,'Z'))
    k.m('hole','#1d1d20')
    for rz in (45,-45,): k.rbox(P0+Vector((0,0,.0283)),(.086,.0058,.0010),.0003,1,Matrix.Rotation(math.radians(rz+45),4,'Z'))
    k.tick('saddle')
    # the levelling rods under the arm
    k.m('steel','#b9bcbf'); [k.cyl((s*.030,.372,.070),(s*.030,E.y+.012,E.z-.018),.0055,seg=8) for s in (-1,1)]
    # hydraulics between the plates: iron block, cylinder, bright ram, two pump plungers with springs
    k.m('cast','#5b5e64'); k.rbox((0,.545,.098),(.150,.120,.092),.010,1); k.cyl((0,.500,.098),(0,.440,.100),.040,.040,seg=16,caps=False); k.turn(mm([(43,0),(43,11),(24,14)]),(0,.440,.100),(0,-1,0),16); k.m('chrome','#dfe1e3'); k.cyl((0,.432,.100),(0,.372,.106),.0165,seg=14)
    for s in (-1,1):
        c=Vector((s*.034,.604,.110)); ax=Vector((0,1,.12)).normalized(); k.m('steel','#c0c3c6'); k.cyl(c,c+ax*.050,.0085,seg=10); k.m('coat','#c3561f'); sp=[]; X_=Xa; Y_=ax.cross(X_)
        for i in range(22): a_=i/21*T*3; sp.append(c+ax*(.002+.034*i/21)+X_*math.cos(a_)*.0135+Y_*math.sin(a_)*.0135)
        k.pipe(sp,.0023,3); k.m('steel','#a9adb0'); k.turn(mm([(16,0),(16,3.5),(8.5,5)]),c+ax*.036,ax,12)
    for s in (-1,1): [k.bolt((s*.052,y,.1440),(0,0,1),.0070,.0060,0,('bolt','#9a9da1')) for y in (.505,.586)]
    k.m('brass','#c9a050'); k.turn(mm([(9,0),(9,5),(7,6.6),(7,11),(0,11)]),(0,.5450,.1435),(0,0,1),6)
    k.tick('hydraulics')
    # a tie bar across the nose, and a cover with the plate on it
    k.m('coat',YE); k.cyl((-PX,.176,.036),(PX,.176,.036),.0100,seg=10,caps=False); k.plate([(-PX+.003,.412),(PX-.003,.412),(PX-.003,.496),(-PX+.003,.496)],[],.1655,.1705,.0012); k.decal('top',.106,.0757,frame((0,.454,.1711),*FACE['+z'])); k.m('coat',YE); k.cyl((-PX,.672,.108),(-.046,.672,.108),.009,seg=8,caps=False); k.cyl((.046,.672,.108),(PX,.672,.108),.009,seg=8,caps=False)
    k.tick('cover')
    # handle: a forged fork, a two-piece tube with a collar, a soft sleeve to save the bodywork, a knurled grip
    H=Vector((0,.620,.106)); u=Vector((0,.640,.768)).normalized(); w=Xa.cross(u); HF_=Matrix.Translation(H)@Matrix((Xa,u,w)).transposed().to_4x4(); k.m('coat',GR)
    for s in (-1,1): k.plate(fil([(-.022,-.022),(-.022,.022),(.052,.022),(.094,.012),(.094,-.012),(.052,-.022)],[.020,.020,.03,.006,.006,.03],2),[],-.0045,.0045,.0014,<email>((s*.0935,0,0))@Matrix(((0,0,1),(1,0,0),(0,1,0))).to_4x4())
    k.grid([[HF_@Vector((x,y+dy,z)) for dy,z in ((-.012,-.012),(-.012,.012),(.012,.012),(.012,-.012))] for x,y in ((-.0975,.082),(-.045,.086),(-.026,.092),(.026,.092),(.045,.086),(.0975,.082))],cv=True,cap=(True,True))
    k.turn(mm([(27,76),(29,80),(29,196),(27,200),(20,201)]),H,u,12); [k.bolt(H+u*q-w*.028,-w,.0058,.0050) for q in (.125,.168)]
    Q=lambda a,b,r_,m_,c_,sg=12,e=.0012:(k.m(m_,c_),k.turn([(r_,a),(r_,b)],H,u,sg)); Q(.190,1.000,.0190,'chrome','#cfd2d5',12); k.m('rub',BLACK); k.turn(mm([(19,238),(27,241),(29.5,246),(29.5,560),(27,565),(19,568)]),H,u,12)
    k.m('steel','#a9adb0'); k.turn(mm([(19,618),(25.5,620),(25.5,655),(19,657)]),H,u,12); k.bolt(H+u*.637-w*.0245,-w,.0060,.0050,0)
    k.m('alu','#c4c7ca'); k.turn(mm([(19,860),(23.5,862),(23.5,870)]),H,u,16); k.knurled(H,u,.0222,.870,1.053,16,'#b4b7ba'); k.m('alu','#c4c7ca'); k.turn(mm([(21,1053),(23.5,1055),(23.5,1064)]),H,u,16); k.m('rub','#b3431c'); k.turn(mm([(20,1063),(23,1065),(24,1070),(24,1086),(20,1092),(0,1094.5)]),H,u,12)
    k.tick('handle'); return [k.build(sharp=36)]
# ------------------------------------------------------------------ the wheel gun, standing on its own foot
@item('track-wheel-gun',views=[(1.25,-1.3,.50),(-1.5,-.35,.35),(.9,1.3,.55)],thumb=th((1.3,-1.25,.45),1.12),size=2048,shelf=704,normal=True,ao_dist=.045,ao=.55)
def a():
    mats(); zc=.232; C=Vector((0,0,zc)); B=(0,1,0); FR=(0,-1,0); pict('sleeve','g_gun',.390,.107,.34,dens=1.35); pict('dial','g_gundial',.078,.078,.40,dens=1.6)
    # grip, trigger guard and foot: one moulded piece
    GP=[(.012,.075),(.058,.075),(.070,.150),(.076,.200),(.004,.200),(.010,.150),(.004,.120)]; gp=fil(GP,[.004,.004,.05,.004,.004,.04,.03],2)
    def body(P):
        x,y,z=P[...,0],P[...,1],P[...,2]; g=ext(P,0,[(a*1.0+.006,b) for a,b in gp],-.0205,.0205,.0135); g=g+.0026*bump1(y,.013,.02)*np.cos(np.clip((z-.112)/.0205,-2.2,2.2)*T/2)*np.clip((.2-z)/.05,0,1)*0
        foot=rbx(P,(0,.006,.0145),(.0330,.0980,.0145),.0125); neck=cone(P,(0,.043,.030),(0,.043,.085),.030,.021); d=smin(g,neck,.018); d=smin(d,foot,.020)
        gd=chain(P,path([(0,-.066,.022),(0,-.078,.060),(0,-.076,.115),(0,-.058,.165),(0,-.050,.200)],4),[.0135,.0130,.0125]+[.0120]*20,1); gd=chain(P,path([(0,-.066,.022),(0,-.078,.060),(0,-.076,.115),(0,-.058,.165),(0,-.050,.200)],4),.0125); d=smin(d,gd,.012)
        d=smin(d,rbx(P,(0,.020,.190),(.034,.070,.020),.012),.010)
        # finger grooves in front, a checkered panel each side, slots in the foot
        d=d+.0022*np.clip(np.cos((z-.098)/.0225*T),0,1)*np.clip((.016-y)/.008,0,1)*np.clip((y+.012)/.008,0,1)*(z>.076)*(z<.165)
        for yy in (-.058,-.040,.066,.084): d=cut(d,rbx(P,(0,yy,.0145),(.060,.0032,.0052),.0025)+np.where(np.abs(x)<.0262,.02,0),.001)
        return d
    PN=fil([(.028,.086),(.054,.086),(.070,.158),(.066,.164),(.026,.164),(.027,.130)],.004,2)
    def checker(v,n): y,z=v[:,1],v[:,2]; pan=np.clip((-poly2(v[:,1:3],PN)-.0004)/.0010,0,1)*(np.abs(n[:,0])>.55); q=np.minimum(np.abs(np.sin((y*.8+z)/.0075*math.pi)),np.abs(np.sin((y*.8-z)/.0075*math.pi))); return -pan*(.0002+.0013*np.clip(1-q*2.0,0,1))
    def col(v,n): c=paintc(len(v),BLACK); pn=-checker(v,n)/.0015; c*=(1-.35*np.clip(pn-.2,0,1))[:,None]; f=v[:,2]<.0095; c[f]=hx('#cb5c1e'); return c
    b=moulded('grip',body,(-.040,-.100,-.003),(.040,.112,.216),.00125,'poly',col,1600,out=.003,smooth=2,fine=checker)
    k=G('gun')
    # hammer case: cast metal, ribs, a flange with bolts, a nose
    k.m('cast','#a4a8ad'); k.turn(mm([(62,10),(66.5,8),(67.5,5),(67.5,-3),(66,-6),(60.5,-8),(60.5,-13),(62.8,-15.5),(62.8,-20),(60,-22.5),(60,-27),(62.2,-29.5),(62.2,-34),(59.4,-36.5),(59.2,-46),(55.5,-65),(46.5,-83),(38,-96)]),C,B,30)
    for i in range(6): a_=(i+.5)/6*T; k.bolt(C+Vector((math.cos(a_)*.0605,.0085,math.sin(a_)*.0605)),B,.0048,.0060,0,('bolt','#8d9196'))
    k.m('steel','#c4c7ca'); k.turn(mm([(39,-94),(39.5,-97),(39.5,-104),(37,-106),(20,-107),(20,-116)]),C,B,28)
    # motor sleeve with the name right round it; its seam is underneath
    m=36; Pj=lambda j,R_,y_:C+Vector((math.sin(j/m*T)*R_,y_,-math.cos(j/m*T)*R_)); pr=mm([(60.5,8),(61.5,10),(61.5,96),(61.5,113)]); k.m('sleeve'); k.grid([[Pj(j,R_,y_) for j in range(m+1)] for R_,y_ in pr],uv=lambda i,j:(j/m,1-(pr[i][1]-.008)/.105))
    # rear cap, exhaust slots, the on and off knob
    k.m('poly',BLACK); k.turn(mm([(61.5,112),(64,114),(64,124),(60,134),(52,140),(41,142)]),C,B,30); k.m('dial'); k.grid([[C+Vector((-math.cos(j/28*T)*R_,.1421,math.sin(j/28*T)*R_)) for j in range(29)] for R_ in (.0410,.0200)],uv=lambda i,j:(.5+math.cos(j/28*T)*(.041,.020)[i]/.084,.5+math.sin(j/28*T)*(.041,.020)[i]/.084)); k.m('coat','#c0301f'); k.ribs(mm([(20.5,141,0),(22.5,143,1),(22.5,153,1),(20.5,156,0),(0,156.5,0)]),C,B,n=10,depth=.0022,seg=2); k.m('coat','#f0e6cf'); k.rbox(C+Vector((.006,.1568,.0065)),(.0042,.0016,.017),.0005,1,Matrix.Rotation(math.radians(42),4,'Y'))
    for i in range(12):
        a_=(i+.5)/12*T; k.m('hole','#1a1a1d'); w=Vector((math.cos(a_),0,math.sin(a_))); t_=Vector((-w.z,0,w.x)); k.g+=1; k.keep.add(k.g); q=[C+w*.0644+t_*x_*.0066+Vector((0,.1190+y_*.0040,0)) for x_,y_ in ((-1,-.6),(-.8,-1),(.8,-1),(1,-.6),(1,.6),(.8,1),(-.8,1),(-1,.6))]; k.face(q if (q[1]-q[0]).cross(q[2]-q[1]).dot(w)>0 else q[::-1])
    # socket: turned steel, a grip ring, twelve flats inside
    k.m('steel','#b1b5b9'); k.turn(mm([(20,-110),(37,-111),(41,-113),(42.5,-116),(42.5,-128)]),C,B,30); k.m('coat','#d2601c'); k.turn(mm([(42.5,-128),(44.5,-129),(44.5,-138),(42.5,-139)]),C,B,30); k.m('steel','#b9bdc1'); k.turn(mm([(42.5,-139),(43.5,-140.5),(43.5,-182),(41.5,-185)]),C,B,30)
    m=24; ring=lambda R_,y_,hx_=0:[C+Vector((math.cos(j/m*T)*q,y_,math.sin(j/m*T)*q)) for j in range(m) for q in [R_*(math.cos(math.pi/6)/math.cos((j/m*T)%(math.pi/3)-math.pi/6) if hx_ else 1)]]
    k.m('steel','#b9bdc1'); k.grid([ring(.0415,-.185),ring(.0352,-.185,1),ring(.0340,-.1825,1)],cv=True); k.m('cast','#6b6f75'); k.grid([ring(.0340,-.1825,1),ring(.0340,-.146,1)],cv=True); k.m('hole','#2a2b2f'); k.g+=1; k.face(ring(.0340,-.146,1)); k.keep.add(k.g)
    # trigger, and a bail on top to hang it by
    k.m('coat','#d2601c'); k.plate(fil([(.0085,.178),(-.014,.178),(-.0185,.160),(-.0150,.143),(-.0175,.128),(-.0135,.126),(-.0030,.146),(.0085,.152)],[.002,.003,.02,.02,.002,.002,.02,.003],2),[],-.0060,.0060,.0018,Matrix(((0,0,1),(1,0,0),(0,1,0))).to_4x4())
    k.m('steel','#c4c7ca'); k.pipe([(0,-.018,zc+.058),(0,-.018,zc+.076),(0,-.004,zc+.092),(0,.030,zc+.094),(0,.074,zc+.094),(0,.104,zc+.090),(0,.118,zc+.074),(0,.118,zc+.056)],.0058,10,sub=2,caps=False); k.m('rub',BLACK); k.turn(mm([(6,0),(10.8,1.5),(11.8,4),(11.8,62),(10.8,64.5),(6,66)]),(0,.010,zc+.0942),B,14)
    # air: a swivel out of the back of the foot, a quick coupler, a short whip of hose
    A0=Vector((0,.100,.0160)); k.m('brass','#c9a050'); k.turn(mm([(9.5,0),(11.5,1),(11.5,9),(9.5,10.5),(8,11),(8,16)]),A0,B,6); HP=[A0+Vector(q) for q in ((0,.014,0),(0,.040,0),(.004,.075,-.002),(.012,.115,-.0035),(.016,.150,-.0035))]; k.m('rub',BLACK); k.pipe(HP,.0110,10,sub=2,caps=False)
    k.m('steel','#b9bdc1'); k.turn(mm([(11,0),(13.2,1),(13.2,15),(11,16.5)]),A0+Vector((0,.013,0)),B,14); e=HP[-1]; ax=(HP[-1]-HP[-2]).normalized(); k.turn(mm([(11,-16),(13.2,-15),(13.2,-1),(11,0),(9.5,1)]),e,ax,14); k.m('brass','#c9a050'); k.turn(mm([(9.5,0),(12,1),(12,9),(9.6,10)]),e,ax,6); k.m('steel','#c4c7ca'); k.turn(mm([(7,9),(7,15),(5.6,17),(5.6,20),(7,21.5),(7,25),(5.6,27),(5,32),(3,32),(3,24)]),e,ax,12)
    k.tick('hard'); return [b,k.build(sharp=36)]
# ------------------------------------------------------------------ the hard hat, resting on its peak and its ratchet the way they do
@item('road-hard-hat',views=[(.75,-1.45,.45),(1.35,.75,.25),(-.6,1.4,.35)],thumb=th((.75,-1.45,.48),1.12),size=2048,shelf=640,normal=True,ao_dist=.07,ao=.6)
def a():
    mats(); M('shell',.22,var=.02,vs=14,rvar=.015); M('web',.85,var=.05,vs=300); M('foam',.95,var=.05,vs=300); pict('badge','g_hat',.062,.0393,.34,dens=1.7)
    YEL='#efae12'; nE=2.45; H=.134; Fy,By,Sx=.140,.144,.1155; qE=2.12
    rad=lambda a:(lambda f,co,si:1/((abs(si)/Sx)**qE+(abs(co)/f)**qE)**(1/qE))(Fy if math.cos(a)>0 else By,math.cos(a),math.sin(a)); kz=lambda z:max(0,1-(max(z,0)/H)**nE)**(1/nE); brim=lambda a:.0075+.044*ss(.30,.98,math.cos(a))
    up_=lambda p:math.sin(p)**(2/nE); hz=lambda p:max(0,math.cos(p))**(2/nE); dome=lambda a,p,o=0:Vector((math.sin(a)*(rad(a)*up_(p)-o*math.sin(p)),-math.cos(a)*(rad(a)*up_(p)-o*math.sin(p)),(H-o)*hz(p)))
    pof=lambda rho:math.asin(min(1,max(0,rho))**(nE/2)); def_=lambda a,b,t:max(0,min(1,(t-a)/(b-a))); fy=lambda y,a,b,e=.026:ss(a,a+e,y)*ss(-b,-b+e,-y)
    def rib(x,y): x=abs(x); d=abs(x-.040); e=abs(x-.066); return max(.0052*(1-def_(.0115,.0165,x))*fy(y,-.121,.130),.0036*(1-def_(.0045,.0085,d))*fy(y,-.097,.108),.0032*(1-def_(.0045,.0080,e))*fy(y,-.066,.080))
    def arc(a,p,o=0,m=24):
        L=0; q=dome(a,0,o)
        for i in range(1,m+1): w=dome(a,p*i/m,o); L+=(w-q).length; q=w
        return L
    XS=[0,.0115,.0165,.0240,.0315,.0355,.0445,.0485,.0533,.0580,.0615,.0705,.0740,.0815,.0900]; XS=[-x for x in XS[:0:-1]]+XS; nx=len(XS); ny=19; pts=[]; uv=[]; col=[]; faces=[]; fuv=[]; fm=[]; inn_=[]
    yc=hx(YEL); shade=lambda x,y:(lambda d0:1-.30*max([0]+[math.exp(-((abs(abs(x)-c_)-w_)/.0022)**2)*fy(y,a_,b_) for c_,w_,a_,b_ in ((0,.0172,-.121,.130),(.040,.0090,-.097,.108),(.066,.0085,-.066,.080))])+.05*min(1,d0/.003))(rib(x,y))
    def addv(p,u,c): pts.append(p); uv.append(u); col.append(tuple(q*c for q in yc)); return len(pts)-1
    grid_=[]; edge=.90
    for x in XS:
        c_=[]; g_=max(0,1-(abs(x)/(edge*Sx))**qE)**(1/qE)
        for j in range(ny):
            t=j/(ny-1)*2-1; y=t*edge*(By if t>0 else Fy)*g_; a=math.atan2(x,-y); R0=math.hypot(x,y); p=pof(R0/rad(a)) if R0>1e-9 else 0; P_=dome(a,p); e=1e-3; n_=(dome(a,min(p+e,1.55))-dome(a,max(p-e,0))) if p>.02 else Vector((1,0,0)); tn=Vector((-math.cos(a)*-1,math.sin(a),0)); n_=n_.cross(tn) if p>.02 else Vector((0,0,1)); n_=n_.normalized(); n_=n_ if n_.dot(P_)>0 else -n_; L=arc(a,p); c_.append(addv(P_+n_*rib(x,y),(math.sin(a)*L,-math.cos(a)*L),shade(x,y)))
        grid_.append(c_)
    for i in range(nx-1):
        for j in range(ny-1): faces.append((grid_[i][j],grid_[i+1][j],grid_[i+1][j+1],grid_[i][j+1])); inn_.append(0)
    ringA=[grid_[i][0] for i in range(nx)]+[grid_[nx-1][j] for j in range(1,ny)]+[grid_[i][ny-1] for i in range(nx-2,-1,-1)]+[grid_[0][j] for j in range(ny-2,0,-1)]
    ang=lambda i:math.atan2(pts[i].x,-pts[i].y)%T; k0=min(range(len(ringA)),key=lambda q:ang(ringA[q])); ringA=ringA[k0:]+ringA[:k0]; nA=64
    def edgep(a):   # how far down the crown patch reaches in this direction
        d=lambda R0:max(abs(math.sin(a)*R0)/.0900,((abs(math.sin(a)*R0)/(edge*Sx))**qE+(abs(math.cos(a)*R0)/(edge*(Fy if math.cos(a)>0 else By)))**qE)**(1/qE)); return pof(1/d(1)/rad(a))
    rings=[]; pB=math.pi/2*.988; AA=[j/nA*T for j in range(nA)]; Lc=[0]*nA; last=[None]*nA
    def ring(fn,side,shd=1):
        o=[]
        for q,a in enumerate(AA):
            p_=fn(a); L=Lc[q]+((p_-last[q]).length if last[q] is not None else 0); Lc[q]=L; last[q]=p_; o.append(addv(p_,(math.sin(a)*L,-math.cos(a)*L),shd))
        rings.append((o,side)); return o
    for q,a in enumerate(AA): p=edgep(a); Lc[q]=arc(a,p); last[q]=dome(a,p)
    for t in (.22,.50,.75,.92,1): ring(lambda a:dome(a,edgep(a)+(pB-edgep(a))*t),0)
    W=lambda a:brim(a)-.0035; dr=lambda a:.10*(brim(a)-.0075); at_=lambda a,o,z:Vector((math.sin(a)*(rad(a)+o),-math.cos(a)*(rad(a)+o),z))
    ring(lambda a:at_(a,.0011,.0030),0,.90); ring(lambda a:at_(a,.0036,.0009),0,.92)
    for t in (.35,.72,1): ring(lambda a:at_(a,.0036+W(a)*t,.0006-dr(a)*t*t),0,1+.03*t)
    ring(lambda a:at_(a,brim(a)+.0021,-.0024-dr(a)),0,1.05); ring(lambda a:at_(a,brim(a)+.0011,-.0062-dr(a)),0); ring(lambda a:at_(a,brim(a)-.0013,-.0044-dr(a)),0,.9)
    rO=[q for q,_ in rings]; first=len(pts); rings=[]; PI=math.pi/2*.97; tl=[arc(a,PI,.0029) for a in AA]; inring=[]
    for t in (0,.22,.42,.62,.80,.93,1): inring.append([addv(dome(a,PI*t,.0029),(math.sin(a)*tl[q]*t,-math.cos(a)*tl[q]*t),1) for q,a in enumerate(AA)] if t else [addv(dome(0,0,.0029),(0,0),1)])
    Lc=tl[:]; last=[pts[i].copy() for i in inring[-1]]; ring(lambda a:at_(a,-.0012,-.0022),1); ring(lambda a:at_(a,.0036+W(a)*.5,-.0026-dr(a)*.25),1); ring(lambda a:at_(a,brim(a)-.0013,-.0044-dr(a)),1,.9)
    # crown patch to the first ring, sewn by angle
    i=j=0; ro=rO[0]; nR=len(ringA); un=lambda i:ang(ringA[i%nR])+T*(i//nR)
    while i<nR or j<nA:
        if j>=nA or (i<nR and un(i+1)<=(j+1)/nA*T+1e-9): faces.append((ringA[i%nR],ro[j%nA],ringA[(i+1)%nR])); i+=1
        else: faces.append((ringA[i%nR],ro[j%nA],ro[(j+1)%nA])); j+=1
        inn_.append(0)
    for A_,B_ in zip(rO,rO[1:]):
        for q in range(nA): faces.append((A_[q],B_[q],B_[(q+1)%nA],A_[(q+1)%nA])); inn_.append(0)
    II=inring[1:]+[q for q,_ in rings]
    for q in range(nA): faces.append((inring[0][0],II[0][(q+1)%nA],II[0][q])); inn_.append(1)
    for A_,B_ in zip(II,II[1:]):
        for q in range(nA): faces.append((A_[q],A_[(q+1)%nA],B_[(q+1)%nA],B_[q])); inn_.append(1)
    M('shell',.22); M('shellin',.30); FLAT['shell']=FLAT['shellin']=(1,1); DENS['shell']=.80; DENS['shellin']=.45
    me=bpy.data.meshes.new('shell'); me.from_pydata(pts,[],faces); [me.materials.append(bpy.data.materials[q]) for q in ('shell','shellin')]; ul=me.uv_layers.new(name='uv'); ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER')
    for p_,q in zip(me.polygons,inn_):
        p_.material_index=q; p_.use_smooth=True
        for li in p_.loop_indices: v_=me.loops[li].vertex_index; ul.data[li].uv=uv[v_]; ca.data[li].color=(*[min(1,c) for c in col[v_]],1)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-6); bm.to_mesh(me); bm.free(); b=bpy.data.objects.new('shell',me); bpy.context.scene.collection.objects.link(b); me.color_attributes.active_color=me.color_attributes['c']; print('DBG shell',tris(b))
    k=G('inside'); M('coat2',.24)
    # a moulded slot over each ear, for ear cups or a visor
    for s_ in (-1,1): xs=s_*(rad(math.pi/2)*kz(.022)+.0002); k.m('coat2',YEL); k.rbox((xs,.004,.0215),(.0085,.044,.027),.0030,2); k.m('hole','#3a2a08'); k.rbox((xs+s_*.0040,.004,.0150),(.0012,.031,.0042),.0005,1)
    # the badge follows the front of the shell
    def on(x_,z_,o=.0011):
        a=0
        for _ in range(12): a=math.asin(max(-1,min(1,x_/(rad(a)*kz(z_)))))
        R_=rad(a)*kz(z_); return Vector((math.sin(a)*(R_+o),-math.cos(a)*(R_+o),z_))
    W_,H_=.062,.0393; k.m('badge'); k.grid([[on((i/8-.5)*W_,.0350+j/5*H_*.985) for j in range(6)] for i in range(9)],uv=lambda i,j:(i/8,j/5)); k.keep.add(k.g)
    # three webbing straps over the crown, their clips on the rim
    for q in range(3):
        a0=math.radians(35+q*55+(0 if q<2 else 0)); a0=[math.radians(38),math.radians(90),math.radians(142)][q]; pts=[]; 
        for i in range(17): p=(i/16*2-1)*math.pi/2*.93; sg=1 if p>0 else -1; a=a0 if p>0 else a0+math.pi; R_=(rad(a)-.0125)*abs(math.sin(p))**(2/2.3); pts.append(Vector((math.sin(a)*R_,-math.cos(a)*R_,(.1030-.0016*q)*math.cos(p)**(2/2.3)+.002)))
        side=Vector((math.cos(a0),math.sin(a0),0)); G_=[]
        for i,p in enumerate(pts): t=(pts[min(i+1,16)]-pts[max(i-1,0)]).normalized(); nn=t.cross(side).normalized(); w=.0095; G_.append([p-side*w-nn*.0007,p+side*w-nn*.0007,p+side*w+nn*.0007,p-side*w+nn*.0007])
        k.m('web','#a9abad'); k.grid(G_,cv=True)
        for e,o in ((pts[0],pts[1]),(pts[-1],pts[-2])): o_=Vector((e.x,e.y,0)).normalized(); fr=Matrix((Vector((0,0,1)).cross(o_),Vector((0,0,1)),-o_)).transposed().to_4x4(); k.m('poly',DARK); k.rbox(e+o_*.0022+Vector((0,0,.004)),(.026,.024,.0075),.002,1,fr)
    # headband: a plastic strap, foam where it meets the brow, lower at the back
    Hx,Hy=.0850,.1040; nB=40; zb=lambda a:-.0040-.0150*ss(.2,-1,math.cos(a)); hw=lambda a:.0165-.0035*ss(.3,-1,math.cos(a)); P=lambda a,o,dz:Vector((math.sin(a)*(Hx+o),-math.cos(a)*(Hy+o)+.002,zb(a)+dz))
    k.m('poly',BLACK); k.grid([[P(j/nB*T,o,s_*hw(j/nB*T)) for o,s_ in ((.0010,-1),(.0010,1),(-.0010,1),(-.0010,-1))] for j in range(nB)],cu=True,cv=True)
    aa=[math.radians(-78+i*156/14) for i in range(15)]; k.m('foam','#6d7076'); k.grid([[P(a,.0010+.0014*q,-hw(a)*.15),P(a,.0010+.0014*q,-hw(a)-.0010*q),P(a,-.0002-.0008*q,-hw(a)-.0030*q),P(a,-.0010-.0052*q,-hw(a)+.0010*q),P(a,-.0010-.0058*q,0),P(a,-.0010-.0046*q,hw(a)-.001*q),P(a,-.0008-.0006*q,hw(a)+.0004*q)] for i,a in enumerate(aa) for q in [min(1,min(i,14-i)/1.0)]]); k.keep.add(k.g)
    # hangers between band and straps
    for d_ in (38,142,218,322): a=math.radians(d_); p=P(a,.0012,hw(a)-.002); o_=Vector((math.sin(a),-math.cos(a),0)); t=Vector((0,0,1)).cross(o_); e=Vector((math.sin(a)*(rad(a)-.0145),-math.cos(a)*(rad(a)-.0145),.0100)); w=.0070; k.m('poly',BLACK); G_=[[q-t*w,q+t*w,q+t*w+o_*.0016+Vector((0,0,.0008)),q-t*w+o_*.0016+Vector((0,0,.0008))] for q in (p-Vector((0,0,.010)),p,(p+e)/2+Vector((0,0,.004)),e)]; k.grid(G_,cv=True,cap=(True,True))
    # ratchet at the back
    c=P(math.pi,.0050,-.0010); k.m('poly',BLACK); k.grid([[Vector((c.x+sx*x_,c.y-.0009*(x_/.012)**2*1.0+yo,c.z+z_)) for z_,yo in ((-.0150*e,-.003),(-.0165*e,.0035),(-.0120*e,.0075),(.0120*e,.0075),(.0165*e,.0035),(.0150*e,-.003))] for x_,sx,e in ((.047,-1,.50),(.044,-1,.72),(.026,-1,1),(0,1,1.05),(.026,1,1),(.044,1,.72),(.047,1,.50))],cap=(True,True)); k.m('poly',DARK); k.ribs(mm([(18.5,6,0),(20,7.5,1),(20,16.5,1),(18.4,18.6,0),(11,19.2,0),(9.5,17.8,0),(0,17.8,0)]),c,(0,1,0),n=16,depth=.0020,seg=2); k.tick('inside')
    inn=k.build(sharp=42)
    # it rests on two places: tip it until both touch
    obs=[b,inn]; ang=0
    for _ in range(30):
        f=min((Matrix.Rotation(ang,4,'X')@p.co).z for o in obs for p in o.data.vertices if p.co.y<-.05); g_=min((Matrix.Rotation(ang,4,'X')@p.co).z for o in obs for p in o.data.vertices if p.co.y>.05); ang+=(f-g_)/.28
    print('DBG tip',round(math.degrees(ang),2)); [o.data.transform(Matrix.Rotation(ang,4,'X')) for o in obs]; bpy.context.view_layer.update(); return obs
# ------------------------------------------------------------------ the chainsaw. The bar points at you; the pull start is on its left-hand side (+x)
@item('road-chainsaw',views=[(1.25,-1.15,.55),(-1.35,-.75,.55),(1.1,1.2,.75)],thumb=th((1.3,-1.05,.60),1.12),size=2048,shelf=608,normal=True,ao_dist=.05,ao=.6)
def a():
    mats(); OR,MAG='#d65a16','#7d8187'; M('nose',.27,.45); pict('barpic','g_bar',.692,.0725,.27,.45,dens=.90); pict('tag','g_sawtag',.098,.034,.42,dens=1.6); pict('num','g_sawnum',.056,.014,.40,dens=1.5); zb,xb=.084,-.0580
    # tank, crankcase and back handle: one dark moulding
    BP=fil([(-.060,.030),(-.064,.100),(-.030,.122),(.150,.138),(.205,.128),(.216,.060),(.202,.012),(.170,.004),(-.020,.004),(-.046,.012)],[.01,.01,.02,.03,.02,.03,.012,.03,.03,.01],2)
    HA=path([(0,.185,.150),(0,.240,.176),(0,.300,.180),(0,.358,.166),(0,.394,.128),(0,.392,.076),(0,.352,.040),(0,.280,.024),(0,.190,.022)],3); HR=[.0205,.0190,.0175,.0170,.0170,.0170,.0165,.0165]
    def base(P):
        x,y,z=P[...,0],P[...,1],P[...,2]; d=ext(P,0,BP,-.0500,.0640,.013); h=chain(P,HA,.0178,1.12,(0,0,1)); d=smin(d,h,.020); d=smin(d,rbx(P,(-.018,.292,.0135),(.046,.074,.0085),.0080),.014); d=smin(d,rbx(P,(.006,.196,.146),(.046,.020,.026),.016),.012)
        d=cut(d,rbx(P,(0,.060,-.002),(.034,.105,.0065),.005),.002); return d
    gr=lambda v:(v[:,1]>.246)&(v[:,1]<.352)&(v[:,2]>.150)
    def ribs(v,n): y,z=v[:,1],v[:,2]; return -.0011*np.clip(np.cos((y+.35*np.abs(v[:,0]))/.0080*T)*1.6-.2,0,1)*gr(v)*(np.abs(n[:,0])>.35)-.0012*bump1(z,.0355,.0014)*(np.abs(n[:,2])<.6)*(y<.2)
    def cb(v,n): c=paintc(len(v),BLACK); c*=(1+.9*ribs(v,n)/.0012*.35)[:,None]; return c
    o1=moulded('base',base,(-.068,-.070,-.001),(.070,.418,.206),.0017,'poly',cb,1080,out=.004,smooth=2,fine=ribs)
    # the orange top: filter cover and cylinder cover
    TP=fil([(-.054,.100),(-.064,.150),(-.044,.188),(.030,.214),(.118,.214),(.180,.190),(.200,.152),(.200,.120)],[.004,.02,.03,.06,.05,.03,.02,.004],3)
    def top(P):
        x,y,z=P[...,0],P[...,1],P[...,2]; xx=P.copy(); xx[...,0]=(x-.004)/(1-.36*np.clip(z-.150,0,.064)/.064); d=ext(xx,0,TP,-.0590,.0590,.020)*.82; return np.maximum(d,.112-z)
    def tf(v,n):
        x,y,z=v.T; sd=np.abs(n[:,0])>.4; f=-.0016*bump1(y+.45*(z-.16),.066,.0011); w=y-.30*(z-.170); f=f-.0030*sd*np.clip((np.cos((w-.121)/.0105*T)-.10)*3,0,1)*(w>.1155)*(w<.1580)*np.clip((z-.150)/.002,0,1)*np.clip((.186-z)/.002,0,1)
        u_=z-.60*(y+.045); tp=(n[:,2]>.35)&(np.abs(x-.004)<.030); f=f-.0030*tp*np.clip((np.cos((y+.020)/.0100*T)-.10)*3,0,1)*(y>-.0350)*(y<.0150); return f
    def ct(v,n): f=np.clip(-tf(v,n)/.0030,0,1); c=paintc(len(v),OR); return c*(1-.90*np.clip(f*1.25-.10,0,1))[:,None]
    o2=moulded('top',top,(-.066,-.074,.106),(.074,.206,.222),.0014,'coat',ct,620,out=.004,smooth=2,fine=tf)
    # starter cover: a round grille with swirling slots
    SP=fil([(-.056,.034),(-.056,.112),(-.026,.140),(.112,.140),(.160,.112),(.160,.034),(.126,.012),(-.022,.012)],[.02,.03,.03,.03,.03,.03,.03,.03],3); cy,cz=.052,.074
    def stt(P):
        r_=np.hypot(P[...,1]-cy,P[...,2]-cz); d=ext(P,0,SP,.0580,.0960,.012); d=smin(d,cyd(P,(.080,cy,cz),(.1060,cy,cz),.0600,.007),.008); return d
    def sf(v,n):
        y,z=v[:,1]-cy,v[:,2]-cz; r_=np.hypot(y,z); a=np.arctan2(z,y)+r_*14; f=n[:,0]>.5; g=np.clip((np.cos(a*22)+.25)*2.5,0,1)*np.clip((r_-.0235)/.0015,0,1)*np.clip((.0500-r_)/.0015,0,1); return (-.0034*g-.0010*bump1(r_,.0200,.0011)+.0008*(r_<.019))*f
    def cs(v,n): f=np.clip(-sf(v,n)/.0034,0,1); c=paintc(len(v),OR); return c*(1-.92*f)[:,None]
    o3=moulded('start',stt,(.050,-.064,.006),(.110,.168,.146),.0013,'coat',cs,600,out=.004,smooth=2,fine=sf)
    k=G('saw'); SX=Matrix(((0,0,1),(1,0,0),(0,1,0))).to_4x4()
    # clutch cover over the root of the bar, with its two nuts
    CP=fil([(-.074,.052),(-.070,.112),(-.024,.130),(.066,.128),(.112,.104),(.112,.048),(.064,.026),(-.050,.030)],[.012,.02,.03,.03,.03,.03,.03,.02],2); k.m('cast',MAG); k.plate(CP,[],-.0640,-.0900,.0050,SX,1)
    k.plate([(cp[0]*.72+.004,(cp[1]-.079)*.60+.079) for cp in CP],[],-.0890,-.0945,.0022,SX,1); k.decal('num',.056,.014,frame((-.0951,.022,.107),*FACE['-x'])); [k.bolt((-.0940,y,.078),(-1,0,0),.0078,.0080) for y in (-.022,.012)]; k.bolt((-.0940,.046,.064),(-1,0,0),.0040,.0030,0)
    # muffler: a pressed steel box behind a slotted shield
    k.m('cast','#8a8d91'); k.rbox((.010,-.082,.092),(.076,.040,.070),.007,2); k.m('steel','#a4a8ac'); k.plate(rr(.070,.062,.008,2,0,0),[[(-.024,y-.0035),(.024,y-.0035),(.024,y+.0035),(-.024,y+.0035)] for y in (-.017,0,.017)],0,.0020,0,frame((.010,-.1065,.092),*FACE['-y'])); k.m('hole','#2b2b2e'); k.box(.010,-.1030,.065,.052,.0012,.054,0); k.m('steel','#8f9397'); k.cyl((.040,-.092,.112),(.060,-.099,.112),.0080,.0080,seg=10,caps=False); k.m('hole','#1c1c1e'); k.disc((.0585,-.0985,.112),(.94,-.33,0),.0076,0,10); [k.bolt((.010+a_*.029,-.1045,.092+b_*.025),(0,-1,0),.0034,.0030,0) for a_,b_ in ((-1,1),(1,-1))]
    # spikes that bite the log
    SK=[(-.060,.040),(-.060,.128)]; 
    for i in range(4): z0=.124-i*.021; SK+=[(-.068,z0),(-.094,z0-.0085),(-.071,z0-.0150)]
    k.m('steel','#9da1a5'); k.plate(SK,[],-.0535,-.0505,0,SX); k.plate([(a_,b_) for a_,b_ in SK],[],.0500,.0530,0,SX)
    # the bar in one length, so its lettering has no join, and a round nose
    y0,y1,ym=.020,-.672,-.326; hb=lambda y:interp([-.672,-.600,-.35,-.05,.02],[.0290,.0325,.0355,.0335,.0300],y)
    for (a_,b_) in ((y0,y1),):
        ys=[lerp(a_,b_,i/7) for i in range(8)]
        for s_ in (-1,1): X_=xb+s_*.0024; pu=lambda y:(y0-y)/.692; k.m('barpic'); k.grid([[Vector((X_,y,zb+q*hb(y))) for q in (-1,-.86,.86,1)] for y in ys],uv=lambda i,j:((pu(ys[i]) if s_<0 else 1-pu(ys[i])),.5+(-1,-.86,.86,1)[j]*hb(ys[i])/.0725))
    nz=[(y1-math.sin(t)*.0290,zb+math.cos(t)*.0290) for t in [i/10*math.pi for i in range(11)]]
    for s_ in (-1,1): X_=xb+s_*.0024; k.m('nose','#d2d5d7'); k.g+=1; k.keep.add(k.g); f=[Vector((X_,a_,b_)) for a_,b_ in nz]; k.face(f[::-1] if s_<0 else f); k.m('bolt','#8e9296'); [k.disc((X_,y1+.004+.0085*math.cos(q),zb+.0085*math.sin(q)),(s_,0,0),.0022,.0004,6) for q in (0,2.09,4.19)]
    # the chain: a belt of links right round, cut in lengths, then the cutters, left and right in turn
    hc=.0040; LP=[(lerp(y0,y1,i/8),) for i in range(9)]; way=[(y,zb+hb(y)+hc,0,1) for (y,) in LP]+[(y1-math.sin(t)*(.0290+hc),zb+math.cos(t)*(.0290+hc),-math.sin(t),math.cos(t)) for t in [i/12*math.pi for i in range(1,12)]]+[(y,zb-hb(y)-hc,0,-1) for (y,) in LP[::-1]]
    W=[Vector((xb,a_,b_)) for a_,b_,_,_ in way]; NN=[Vector((0,c_,d_)) for _,_,c_,d_ in way]; Ln=[0]
    for a_,b_ in zip(W,W[1:]): Ln.append(Ln[-1]+(b_-a_).length)
    M('chain',.36,.60,img=ART+'g_chain.png'); FLAT['chain']=(.0762,.0076); DENS['chain']=1.0
    # one short length after another; each is its own piece
    def at(q):
        i=max(0,min(len(Ln)-2,next((i for i in range(len(Ln)-1) if Ln[i+1]>=q),len(Ln)-2))); t=(q-Ln[i])/(Ln[i+1]-Ln[i]); return W[i].lerp(W[i+1],t),NN[i].lerp(NN[i+1],t).normalized()
    N_=int(round(Ln[-1]/.0762)); dl=Ln[-1]/N_
    for q in range(N_):
        a_,b_=q*dl,(q+1)*dl; mid=[a_+(b_-a_)*t for t in ((0,1) if way and not(Ln[8]-.05<(a_+b_)/2<Ln[20]+.05) else (0,.2,.4,.6,.8,1))]; pts=[at(m_) for m_ in mid]; hw=.0034
        for sec in (((-hw,-.0036),(-hw,.0036)),((-hw,.0036),(hw,.0036)),((hw,.0036),(hw,-.0036))): k.m('chain'); k.grid([[p+Vector((x_,0,0))+n_*h_ for x_,h_ in sec] for p,n_ in pts],uv=lambda i,j:((mid[i]-a_)/dl,j if sec[0][1]!=sec[1][1] else .5+(j-.5)*.2))
    nC=34; k.m('steel','#c3c7ca')
    for q in range(nC):
        l_=(q+.5)/nC*Ln[-1]; p,n_=at(l_); p2,_=at(min(Ln[-1],l_+.004)); d_=(p2-p).normalized() if (p2-p).length>1e-6 else Vector((0,-1,0)); d_=(d_-n_*d_.dot(n_)).normalized(); s_=1 if q%2 else -1; MM=Matrix.Translation(p+n_*.0030)@Matrix((d_.cross(n_),d_,n_)).transposed().to_4x4(); k.stack.append(MM); x_=s_*.0033
        k.poly([(x_,-.0080,0),(x_,.0040,0),(x_,.0032,.0070),(x_,-.0070,.0058)],toward=(s_*9,0,0)); k.poly([(x_*.55,-.0080,0),(x_*.55,.0040,0),(x_*.55,.0032,.0070),(x_*.55,-.0070,.0058)],toward=(-s_*9,0,0)); k.poly([(x_*1.10,.0046,.0074),(-x_*.75,.0036,.0074),(-x_*.55,-.0066,.0058),(x_*1.05,-.0074,.0058)],toward=(0,0,9)); k.poly([(x_*1.10,.0046,.0074),(-x_*.75,.0036,.0074),(-x_*.75,.0036,.0060),(x_*1.0,.0046,.0055)],toward=(0,9,0)); k.poly([(x_,.0040,0),(x_*.55,.0040,0),(x_*.55,.0032,.0070),(x_,.0032,.0070)],toward=(0,9,0)); k.poly([(x_,.0085,0),(x_,.0135,0),(x_,.0120,.0052),(x_,.0098,.0056)],toward=(s_*9,0,0)); k.poly([(x_*.5,.0085,0),(x_*.5,.0135,0),(x_*.5,.0120,.0052),(x_*.5,.0098,.0056)],toward=(-s_*9,0,0)); k.poly([(x_,.0120,.0052),(x_,.0098,.0056),(x_*.5,.0098,.0056),(x_*.5,.0120,.0052)],toward=(0,0,9)); k.poly([(x_,.0135,0),(x_,.0120,.0052),(x_*.5,.0120,.0052),(x_*.5,.0135,0)],toward=(0,9,0)); k.stack.pop()
    k.tick('metal')
    # wrap handle, hand guard
    k.m('rub',BLACK); WH=[(.058,.004,.018),(.096,-.006,.021),(.121,-.016,.044),(.127,-.026,.110),(.123,-.034,.186),(.098,-.040,.229),(.040,-.042,.240),(-.050,-.042,.240),(-.092,-.040,.226),(-.110,-.034,.190),(-.110,-.018,.140),(-.086,.000,.122)]; k.pipe(WH,.0118,10,sub=2,caps=False)
    GF=frame((0,-.064,.158),(1,0,0),(0,-.30,.954)); k.m('poly',DARK); k.plate(fil([(-.092,-.020),(-.104,.030),(-.092,.108),(-.060,.122),(.070,.122),(.098,.108),(.100,.030),(.084,-.020)],[.008,.03,.03,.03,.03,.03,.03,.008],2),[fil([(-.066,.000),(-.076,.034),(-.070,.092),(.076,.092),(.080,.034),(.064,.000)],.014,2)],-.0034,.0034,.0016,GF)
    # pull start: a black grip with an orange heart, rope into the cover; label; caps; trigger; stop switch; filter knob
    k.m('rub',BLACK); k.rbox((.0905,.040,.1550),(.021,.054,.018),.0070,2); k.m('coat',OR); k.rbox((.1008,.040,.1550),(.0030,.030,.0085),.0012,1); k.m('poly',DARK); k.turn(mm([(9,-3),(9,3),(7,5),(3,5)]),(.0900,.040,.1395),(0,0,1),12)
    k.decal('tag',.098,.034,frame((.0652,.026,.1700),(0,1,0),(-.10,0,1)))
    for c_,ax in (((.0645,.183,.058),(1,0,0)),((-.0505,.160,.060),(-1,0,0))): k.m('poly',DARK); k.ribs(mm([(17.5,-2,0),(18.5,0,1),(18.5,6,1),(17,8,0),(0,8,0)]),c_,ax,n=12,depth=.0016,seg=2); k.m('coat',OR); k.rbox(Vector(c_)+Vector(ax)*.0085,(.0040,.026,.0062),.0014,1,Matrix.Rotation(math.radians(35),4,'X'))
    k.m('coat',OR); k.plate(fil([(.272,.168),(.318,.168),(.312,.150),(.296,.136),(.288,.139),(.294,.152),(.272,.158)],.003,2),[],-.0050,.0050,.0015,SX); k.m('poly','#5a5b61'); k.plate(fil([(.262,.190),(.268,.202),(.316,.202),(.326,.188)],[.002,.006,.012,.002],2),[],-.0055,.0055,.0015,SX)
    k.m('coat','#c0261c'); k.rbox((-.030,.192,.180),(.012,.022,.012),.0030,1,Matrix.Rotation(math.radians(-32),4,'X'))
    k.m('poly',DARK); k.ribs(mm([(15,-3,0),(16.5,-1,1),(16.5,8,1),(15,10,0),(0,10,0)]),(.004,.098,.2135),(0,0,1),n=12,depth=.0018,seg=2)
    k.tick('rest'); return [o1,o2,o3,k.build(sharp=38)]
def big():
    """larger pictures to judge by: -- big id [id..]"""
    for id in sys.argv[sys.argv.index('big')+1:]:
        fn,views,thb,kw=ITEMS[id]; reset(); gpu(); stdmats(); obs=fn(); obs=obs if id in READY else rightway(obs); bpy.context.view_layer.update(); rk_materials(); print('TRIS',id,T3(obs),{o.name:tris(o) for o in obs}); fs=[]; obs=posed(obs,rx=205) if os.environ.get('FLIP') else obs; obs=posed(obs,rx=0) if os.environ.get('FLIP') else obs; id+='_flip'*bool(os.environ.get('FLIP'))
        for i,v in enumerate(views): f=TMP+'/bg_%s_%d.webp'%(id,i); shot(f,obs,v,1.25,res=860,samples=40); fs.append(f)
        montage(fs,TMP+'/big_%s.jpg'%id,3)
if __name__=='__main__': big() if 'big' in sys.argv else run()
