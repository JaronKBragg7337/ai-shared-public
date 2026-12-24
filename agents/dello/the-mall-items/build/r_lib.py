# The Mall, "rides" helper: shared modelling tools for the things we shape ourselves (skateboards, bikes, scooters, the Triangle, Shift, food, court games).
#   blender -b --python r_xxx.py -- look id id     quick pictures from a few sides, nothing baked  (TMP/look_<id>.jpg)
#   blender -b --python r_xxx.py -- make id id     the real thing through shelf.finish             (no ids = all)
import sys,os,time,math,random,json,struct; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shelf import *; from shelf import _py; from mathutils import noise,Quaternion
T=math.tau; ART=TMP+'/art/'; os.makedirs(ART,exist_ok=True)
def hx(h,k=1):
    h=h.lstrip('#'); h=''.join(c*2 for c in h) if len(h)==3 else h; return tuple(k*(lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in (0,2,4))
def mix(a,b,t): t=max(0,min(1,t)); return tuple(x+(y-x)*t for x,y in zip(a,b))
def ss(a,b,x): t=max(0,min(1,(x-a)/(b-a) if b!=a else float(x>a))); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def M(name,rough=.5,metal=0,var=0,vs=30,var2=None,rvar=0,bump=0,bs=200,bd=.001,emit=0,img=None,stretch=None,bimg=0,det=4):
    """colour comes from the 'c' colours. var: light/dark mottling at scale vs. var2=(colour,lo,hi,scale): a second colour in patches. bump: relief (needs normal=True). img: picture on the 'uv' map"""
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m['done']=1; m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=lambda t:nt.nodes.new('ShaderNode'+t); L=nt.links.new
    b=N('BsdfPrincipled'); o=N('OutputMaterial'); L(b.outputs[0],o.inputs[0]); v=N('VertexColor'); v.layer_name='c'; col=v.outputs[0]; tc=N('TexCoord'); crd=tc.outputs['Object']
    if stretch: mp=N('Mapping'); mp.inputs['Scale'].default_value=stretch; L(crd,mp.inputs[0]); crd=mp.outputs[0]
    def ns(sc,d=det): n=N('TexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=d; L(crd,n.inputs['Vector']); return n.outputs[0]
    def mx(a,bb,mode,f=1):
        x=N('Mix'); x.data_type='RGBA'; x.blend_type=mode; x.clamp_result=False; (L(f,x.inputs[0]) if hasattr(f,'links') else setattr(x.inputs[0],'default_value',f)); L(a,x.inputs[6]); (L(bb,x.inputs[7]) if hasattr(bb,'links') else setattr(x.inputs[7],'default_value',(*bb,1))); return x.outputs[2]
    def rng(s,a,bb,c,d): r=N('MapRange'); L(s,r.inputs[0]); [setattr(r.inputs[i+1],'default_value',q) for i,q in enumerate((a,bb,c,d))]; return r.outputs[0]
    if img: t=N('TexImage'); t.image=bpy.data.images.load(img,check_existing=True); t.extension='REPEAT'; u=N('UVMap'); u.uv_map='uv'; L(u.outputs[0],t.inputs[0]); col=mx(t.outputs[0],col,'MULTIPLY')
    if var2: c2,lo,hi,sc=var2; col=mx(col,c2,'MIX',rng(ns(sc),lo,hi,0,1))
    if var: g=rng(ns(vs),.3,.7,1-var,1+var); c=N('CombineColor'); [L(g,c.inputs[i]) for i in range(3)]; col=mx(col,c.outputs[0],'MULTIPLY')
    L(col,b.inputs['Base Color']); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough
    if rvar: L(rng(ns(vs*1.7),.3,.7,max(.03,rough-rvar),min(1,rough+rvar)),b.inputs['Roughness'])
    if emit: L(col,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    if bump or bimg:
        bp=N('Bump'); bp.inputs['Strength'].default_value=min(1,bump or bimg); bp.inputs['Distance'].default_value=bd; L(t.outputs[0] if bimg else ns(bs),bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    return name
def stdmats():
    M('rubber',.88); M('grip',.95,var=.55,vs=900); M('ply',.6,var=.12,vs=60,stretch=(8,.6,8)); M('paint',.25); M('satin',.45); M('matte',.75); M('chrome',.10,1); M('alu',.34,1); M('brushed',.42,1,var=.05,vs=90); M('dark',.5); M('gloss',.08); M('glow',.4,emit=1); M('skin_leather',.55,var=.10,vs=120); M('urethane',.38); M('steel',.28,1)
class S(K):
    """shape kit plus smooth things. every shape is its own welded piece, so touching parts never melt together"""
    def __init__(s,name): super().__init__(name); s.g=0; s.dep=0; s.G=[]; s.keep=set()
    def m(s,mat,col=(1,1,1)): s.mat=mat; s.c=(*(hx(col) if isinstance(col,str) else col),1); return s
    def poly(s,*a,**k):
        if not s.dep: s.g+=1; s.keep.add(s.g)
        n=len(s.f); K.poly(s,*a,**k); s.G+=[s.g]*(len(s.f)-n)
    def _w(s,fn,*a,**k):
        if not s.dep: s.g+=1
        s.dep+=1
        try: fn(s,*a,**k)
        finally: s.dep-=1
    def box(s,*a,**k): s._w(K.box,*a,**k)
    def beam(s,*a,**k): s._w(K.beam,*a,**k)
    def cyl(s,*a,**k): s._w(K.cyl,*a,**k)
    def lathe(s,*a,**k): s._w(K.lathe,*a,**k)
    def prism(s,*a,**k): s._w(K.prism,*a,**k)
    def face(s,pts,uv=None): MM=s.stack[-1]; i0=len(s.v); s.v+=[tuple(MM@Vector(p)) for p in pts]; s.f.append((list(range(i0,i0+len(pts))),s.mat,s.c,uv,True)); s.G.append(s.g)
    def grid(s,P,cu=False,cv=False,look=None,uv=None,cap=(False,False)):
        """P[i][j] points. cu/cv: joined round in i / j. look(i,j)->(mat,colour) or None. cap: close the two ends of a tube (needs cv)"""
        s.g+=1; n,m=len(P),len(P[0]); m0,c0=s.mat,s.c
        for i in range(n if cu else n-1):
            for j in range(m if cv else m-1):
                a,b=(i+1)%n,(j+1)%m; q=[P[i][j],P[a][j],P[a][b],P[i][b]]; u=[uv(x,y) for x,y in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))] if uv else None
                if look: r=look(i,j); (s.m(*r) if r else None)
                z=[Vector(p) for p in q]; keep=[k for k in range(4) if (z[k]-z[k-1]).length>1e-6]
                if len(keep)>2: s.face([q[k] for k in keep],[u[k] for k in keep] if u else None)
        for w,e in zip(cap,(0,n-1)):
            if w:
                if look: r=look(e if e==0 else n-2,1); (s.m(*r) if r else None)
                s.face(P[e][::-1] if e==0 else P[e])
        s.mat,s.c=m0,c0
    def pipe(s,pts,r,seg=8,caps=True,sub=0,closed=False,ratio=1,up=None,look=None,sq=2,uvl=None):
        """one smooth tube along points. r: number or list. sub: curve it, that many steps per span. ratio: flatten (height/width). sq>2: squarer section"""
        pts=[Vector(p) for p in pts]; R=list(r) if hasattr(r,'__len__') else [r]*len(pts)
        if sub: pts,R=curve(pts,sub,closed,R)
        n=len(pts); tn=[((pts[(i+1)%n]-pts[i-1]) if closed else (pts[min(i+1,n-1)]-pts[max(i-1,0)])).normalized() for i in range(n)]
        u=Vector(up) if up else (Vector((0,0,1)) if abs(tn[0].z)<.9 else Vector((0,1,0))); G=[]; Ln=0
        for i in range(n):
            u=(Vector(up) if up else u); u=(u-tn[i]*u.dot(tn[i])).normalized(); w=tn[i].cross(u); ring=[]
            for j in range(seg): a=j/seg*T+(T/seg/2 if seg==4 else 0); ca,sa=math.cos(a),math.sin(a); k=1 if sq==2 else (abs(ca)**sq+abs(sa)**sq)**(-1/sq); ring.append(pts[i]+(w*ca*k+u*sa*k*ratio)*R[i])
            G.append(ring)
        s.grid(G,cu=closed,cv=True,cap=(caps and not closed,)*2,look=look,uv=uvl)
    def add(s,bm,smooth=True):
        s.g+=1; bm.verts.ensure_lookup_table(); [s.face([v.co for v in f.verts]) for f in bm.faces]; bm.free()
    def rbox(s,c,size,r=.01,seg=2,rot=None):
        """box with truly round edges, c = its middle"""
        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=size,verts=bm.verts); bmesh.ops.bevel(bm,geom=bm.edges[:]+bm.verts[:],offset=min(r,min(size)*.49),segments=seg,profile=.5,affect='EDGES'); MM=Matrix.Translation(c)@(rot if rot is not None else Matrix.Identity(4)); bm.transform(MM); s.add(bm)
    def ball(s,c,r,u=12,v=8,rot=None):
        r=r if hasattr(r,'__len__') else (r,)*3; bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=u,v_segments=v,radius=1); bmesh.ops.scale(bm,vec=r,verts=bm.verts); bm.transform(Matrix.Translation(c)@(rot if rot is not None else Matrix.Identity(4))); s.add(bm)
    def ico(s,c,r,sub=2,rot=None):
        r=r if hasattr(r,'__len__') else (r,)*3; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); bmesh.ops.scale(bm,vec=r,verts=bm.verts); bm.transform(Matrix.Translation(c)@(rot if rot is not None else Matrix.Identity(4))); s.add(bm)
    def turn(s,prof,c=(0,0,0),axis=(0,0,1),seg=24,sub=0,look=None,close=False):
        """a turned shape about any axis: prof [(radius,along)]; sub rounds the profile; look(i,j) paints bands"""
        if sub: prof=[(max(p.x,0),p.y) for p in curve([Vector((a,b,0)) for a,b in prof],sub)[0]]
        ax=Vector(axis).normalized(); x=(ax.cross(Vector((0,0,1))) if abs(ax.z)<.9 else Vector((1,0,0))); x=(x-ax*x.dot(ax)).normalized(); y=ax.cross(x); c=Vector(c); s.grid([[c+ax*h+(x*math.cos(j/seg*T)+y*math.sin(j/seg*T))*max(r,0) for j in range(seg)] for r,h in prof],cu=close,cv=True,look=look)
    def build(s,at=(0,0,0),sharp=38,recalc=True):
        """at: where this piece's own middle (axle) is; shapes were drawn in world places"""
        at=Vector(at); key={}; V=[]; F=[]; Q=[]; fg=[]
        for g,f in zip(s.G,s.f):
            ids=[]
            for i in f[0]:
                p=s.v[i]; k=(g,round(p[0]*5e4),round(p[1]*5e4),round(p[2]*5e4))
                if k not in key: key[k]=len(V); V.append(Vector(p)-at)
                ids.append(key[k])
            u=f[3]; kp=[j for j in range(len(ids)) if ids[j]!=ids[j-1]]
            if len(set(ids[j] for j in kp))<3: continue
            F.append([ids[j] for j in kp]); Q.append((f[1],f[2],[u[j] for j in kp] if u else None)); fg.append(g)
        me=bpy.data.meshes.new(s.name); me.from_pydata(V,[],F); mats=[]; [mats.append(q[0]) for q in Q if q[0] not in mats]
        for m in mats: me.materials.append(bpy.data.materials.get(m) or bpy.data.materials.new(m))
        uvl=me.uv_layers.new(name='uv'); ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER')
        for p,(m,c,u) in zip(me.polygons,Q):
            p.material_index=mats.index(m); p.use_smooth=True; n=p.normal; tl=TILE.get(m,1)
            tx,ty=(Vector((1,0,0)),Vector((0,1,0))) if abs(n.z)>.7 else (lambda a:(a,n.cross(a)))(Vector((0,0,1)).cross(n).normalized())
            for k,li in enumerate(p.loop_indices):
                co=me.vertices[me.loops[li].vertex_index].co; uvl.data[li].uv=u[k] if u else (co.dot(tx)/tl,co.dot(ty)/tl); ca.data[li].color=c
        if recalc: bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.recalc_face_normals(bm,faces=[f for f in bm.faces if fg[f.index] not in s.keep]); bm.to_mesh(me); bm.free()
        me.set_sharp_from_angle(angle=math.radians(sharp)); ob=bpy.data.objects.new(s.name,me); ob.location=at; bpy.context.scene.collection.objects.link(ob); me.color_attributes.active_color=me.color_attributes['c']; bpy.context.view_layer.update(); return ob
def curve(pts,sub,closed=False,R=None):
    """a smooth line through the points (Catmull-Rom)"""
    n=len(pts); R=R or [0]*n; o=[]; r=[]
    for i in range(n if closed else n-1):
        g=lambda k:pts[k%n] if closed else pts[max(0,min(n-1,k))]; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        if not closed: a=b*2-c if i==0 else a; d=c*2-b if i==n-2 else d
        for k in range(sub): t=k/sub; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)); r.append(lerp(R[i],R[(i+1)%n],t))
    if not closed: o.append(pts[-1]); r.append(R[-1])
    return o,r
def interp(xs,ys,x):
    """smooth 1-D curve through (xs,ys)"""
    if x<=xs[0]: return ys[0]
    if x>=xs[-1]: return ys[-1]
    i=next(k for k in range(len(xs)-1) if xs[k+1]>=x); h=xs[i+1]-xs[i]; t=(x-xs[i])/h; d=lambda k:(ys[min(k+1,len(ys)-1)]-ys[max(k-1,0)])/(xs[min(k+1,len(xs)-1)]-xs[max(k-1,0)]); a,b=d(i)*h,d(i+1)*h
    return (2*t**3-3*t*t+1)*ys[i]+(t**3-2*t*t+t)*a+(-2*t**3+3*t*t)*ys[i+1]+(t**3-t*t)*b
def paint(ob,fn,mats=None):
    """recolour by place: fn(position in world, normal, old colour) -> colour"""
    me=ob.data; ca=me.color_attributes['c'].data; W=ob.matrix_world; nm=[m.name for m in me.materials]
    for p in me.polygons:
        if mats and nm[p.material_index] not in mats: continue
        for li in p.loop_indices: v=me.vertices[me.loops[li].vertex_index]; ca[li].color=(*fn(<email>,v.normal,tuple(ca[li].color)[:3]),1)
    return ob
def jig(ob,amp,scale,seed=0,mats=None,fn=None,oct=2):
    """push the surface in and out with soft noise (fn(position)->multiplier)"""
    me=ob.data; W=ob.matrix_world; ok=None
    if mats: nm=[m.name for m in me.materials]; ok={i for p in me.polygons if nm[p.material_index] in mats for i in p.vertices}
    n=[v.normal.copy() for v in me.vertices]
    for v in me.vertices:
        if ok is not None and v.index not in ok: continue
        w=<email>; q=w*scale+Vector((seed*7.3,seed*3.1,seed*5.7)); d=sum(noise.noise(q*2**o)/2**o for o in range(oct)); v.co+=n[v.index]*d*amp*(fn(w) if fn else 1)
    me.update(); return ob
def boolean(ob,cut,op='DIFFERENCE'):
    m=ob.modifiers.new('b','BOOLEAN'); m.object=cut; m.operation=op; m.solver='EXACT'; act(ob); bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(cut); return ob
def join(obs,name=None):
    act(obs[0]); [o.select_set(True) for o in obs]; bpy.ops.object.join() if len(obs)>1 else None; o=bpy.context.view_layer.objects.active; o.name=name or o.name; return o
def T3(v): return sum(tris(o) for o in v)
def posed(obs,loc=(0,0,0),rx=0,ry=0,rz=0,only=None):
    """copies for a picture, moved and turned together"""
    MM=Matrix.Translation(loc)@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X'); r=[]
    for o in obs:
        if only and not only(o): continue
        c=o.copy(); bpy.context.scene.collection.objects.link(c); c.matrix_world=<email>_world; r.append(c)
    bpy.context.view_layer.update(); return r
def glass_mat(id,names=('glass',)):
    """a finished file made with alpha: only the named pieces stay see-through, the rest become solid (two materials, same pictures)"""
    for p in (SITE+'get/%s.glb'%id,SITE+'assets/shelf/%s.glb'%id):
        d=open(p,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); rest=d[20+n:]; m=j['materials'][0]; s=json.loads(json.dumps(m)); s['name']=m['name']+'_solid'; s.pop('alphaMode',None); m['alphaMode']='BLEND'; j['materials'].append(s)
        for nd in j['nodes']:
            if 'mesh' in nd and not any(nd['name'].startswith(q) for q in names): [q.__setitem__('material',1) for q in j['meshes'][nd['mesh']]['primitives']]
        b=json.dumps(j,separators=(',',':')).encode(); b+=b' '*(-len(b)%4); o=struct.pack('<4sII',b'glTF',2,20+len(b)+len(rest))+struct.pack('<I4s',len(b),b'JSON')+b+rest; open(p,'wb').write(o)
def shot(path,obs,view=(-.9,-1.5,.75),zoom=1.12,res=640,samples=72,back=(.72,.665,.60),dark=0,expo=.30,look='None',aim=(0,0,0),vt='Khronos PBR Neutral'):
    """the same warm studio as shelf.picture, closer, with a seamless paper backdrop instead of a horizon. dark: 0-1 dims the room so glowing things glow"""
    scn=bpy.context.scene; vis={o:o.hide_render for o in scn.objects}; [setattr(o,'hide_render',o not in obs) for o in scn.objects]; bpy.context.view_layer.update(); P=np.array([tuple(<email>) for o in obs for v in o.data.vertices]); lo,hi=P.min(0),P.max(0); c=Vector((lo+hi)/2); R=float(np.linalg.norm(P-np.array(c),axis=1).max()); mk=[]; v=Vector(view).normalized(); az=Vector((v.x,v.y,0)).normalized(); sd=Vector((-az.y,az.x,0)); z0=float(lo[2])-.0004*R
    prof=[(9,0)]+[(-2.6-3*math.sin(a),3-3*math.cos(a)) for a in [i/14*math.pi/2 for i in range(15)]]+[(-5.6,22)]; pl=S('floor_'); pl.m('floor_x'); pl.grid([[Vector((c.x,c.y,z0))+az*(d*R)+sd*(q*R)+Vector((0,0,h*R)) for q in (-16,16)] for d,h in prof]); f=pl.build(sharp=80); fm=bpy.data.materials.new('fl'); fm.use_nodes=True; b=fm.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*back,1); b.inputs['Roughness'].default_value=.8; f.data.materials[0]=fm; mk.append(f); D=1-dark
    for d,e,sz,cl in (((-1.2,-1.4,1.9),62*D,1.5,(1,.93,.84)),((1.9,-.5,1.0),20*D,2.0,(.80,.90,1)),((.3,1.8,1.7),52*D,1.2,(1,.86,.68))): l=bpy.data.lights.new('l','AREA'); l.energy=e*R*R; l.size=sz*R; l.color=cl; o=bpy.data.objects.new('l',l); rot=Matrix.Rotation(math.atan2(az.y,az.x)+math.pi/2,4,'Z'); o.location=c+rot@Vector(d)*R*1.5; o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler(); scn.collection.objects.link(o); mk.append(o)
    w=scn.world; w.use_nodes=True; bg=next((n for n in w.node_tree.nodes if n.type=='BACKGROUND'),None) or w.node_tree.nodes.new('ShaderNodeBackground'); wo=next((n for n in w.node_tree.nodes if n.type=='OUTPUT_WORLD'),None) or w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bg.outputs[0],wo.inputs[0]); bg.inputs[0].default_value=(.92,.86,.78,1); bg.inputs[1].default_value=.42*D+.03
    cd=bpy.data.cameras.new('c'); cd.lens=70; co=bpy.data.objects.new('c',cd); up=v.cross(sd); U=np.array([[(Vector(p)-c).dot(sd),(Vector(p)-c).dot(up)] for p in P]); m0,m1=U.min(0),U.max(0); t=c+sd*float((m0[0]+m1[0])/2)+up*float((m0[1]+m1[1])/2)+Vector(aim)*R; H=max(float((m1-m0).max())/2,.42*R); co.location=t+v*(H*70/18*1.42/zoom+R*.35); co.rotation_euler=(t-co.location).to_track_quat('-Z','Y').to_euler(); cd.clip_end=R*90; cd.clip_start=R*.01; scn.collection.objects.link(co); mk.append(co); scn.camera=co
    scn.render.resolution_x=scn.render.resolution_y=res; scn.cycles.samples=samples; scn.cycles.use_denoising=True; scn.view_settings.view_transform=vt; scn.view_settings.look=look; scn.view_settings.exposure=expo; t_=TMP+'/'+os.path.basename(path)+'.png'; scn.render.filepath=t_; scn.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
    _py("import sys; from PIL import Image; Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2],quality=86,method=6)",t_,path); os.remove(t_); [bpy.data.objects.remove(o) for o in mk]
    for o,h in vis.items(): o.hide_render=h
def th(view,zoom=1.12,**k):
    """thumbnail with shot() from one side"""
    return lambda id,obs:shot(SITE+'assets/thumb/%s.webp'%id,obs,view,zoom,**k)
ITEMS={}
def item(id,views=None,thumb=None,**kw):
    def d(fn): ITEMS[id]=(fn,views,thumb,kw); return fn
    return d
def montage(files,out,cols=3): _py("import sys; from PIL import Image; f=sys.argv[3:]; im=[Image.open(x).convert('RGB') for x in f]; w,h=im[0].size; c=min(int(sys.argv[2]),len(im)); r=-(-len(im)//c); s=Image.new('RGB',(w*c,h*r)); [s.paste(q,(w*(i%c),h*(i//c))) for i,q in enumerate(im)]; s.save(sys.argv[1],quality=88)",out,cols,*files)
def run():
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['make']; mode=a[0]; ids=a[1:] or list(ITEMS); fails=[]; done=[]
    for id in ids:
        fn,views,thb,kw=ITEMS[id]; t=time.time(); reset(); gpu(); stdmats()
        try:
            obs=fn(); bpy.context.view_layer.update(); rk_materials(); bpy.context.scene.view_settings.view_transform='AgX'; bpy.context.scene.view_settings.look='None'; print('TRIS',id,T3(obs),{o.name:tris(o) for o in obs})
            if mode=='look':
                fs=[]
                for i,v in enumerate(views or [(-.9,-1.5,.75),(1.5,-.3,.35),(.6,1.4,.6)]): f=TMP+'/lk_%s_%d.webp'%(id,i); shot(f,obs,v,res=520,samples=28); fs.append(f)
                montage(fs,TMP+'/look_%s.jpg'%id,3)
            elif mode=='thumb': (thb or th((-.9,-1.5,.75)))(id,obs)
            else:
                k=dict(kw); g=k.pop('glass',None); b=set(bpy.context.scene.objects)
                md=finish(id,obs,thumb=False,**k); fin=[o for o in bpy.context.scene.objects if o.name.startswith('x_')]
                (thb or th((-.9,-1.5,.75)))(id,fin)
                if g: glass_mat(id,g)
        except Exception as e:
            import traceback; traceback.print_exc(); fails.append(id)
        print('TOOK',id,round(time.time()-t,1))
    print('FAILED',fails)
def note(id,**k): os.makedirs(TMP+'/notes',exist_ok=True); json.dump(k,open(TMP+'/notes/%s.json'%id,'w')); print('NOTE',id,json.dumps(k))
