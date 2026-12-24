# shared bits for the "streets" shop scripts: surfaces made in Blender (wood, enamel, cloth ...), words on planes, and the wooden display base with a brass name plate
import shelf,w_common; from w_common import *; _py=w_common._py=shelf._py
DW='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets/'; RAW=DW+'src/raw/'; LIB='C:/Users/lilli/Projects/hb-core/libraries/world/assets/'
CL='C:/Users/lilli/AI-Shared/projects/accumulation-sort/clones/'
F='C:/Windows/Fonts/'
LIM={'walk-in-ship-model':8500,'ashgrove-fire-engine':11800,'ashgrove-sofa':5500,'ashgrove-bed':5000,'roll-top-bath':5200,'shop-shelf-gondola':6000,'barber-chair':5200,'grand-palace-marquee':6000,'pirate-loot-chest':5500,'town-square-visitor':3600,**{'shelf-of-'+q:6000 for q in ('paint','yarn','shoes','clocks','cameras','toys','bread')}}   # fewer triangles for phones
def finish(id,obs,**k):
    rk_materials(); k['tris_max']=LIM.get(id,k.get('tris_max'));
    if id.endswith('-model') or id in('record-bin','news-ticker-sign'): k.setdefault('uv_angle',25)   # at 66 a wall can be flattened from far off to the side: signs and roof sheets came out smeared
    return shelf.finish(id,obs,**k)
class N:
    """tiny helper for node trees"""
    def __init__(s,m): s.m=m; m.use_nodes=True; s.t=m.node_tree; s.t.nodes.clear(); s.o=s.t.nodes.new('ShaderNodeOutputMaterial'); s.b=s.t.nodes.new('ShaderNodeBsdfPrincipled'); s.t.links.new(s.b.outputs[0],s.o.inputs[0])
    def put(s,sock,v):
        if hasattr(v,'links'): s.t.links.new(v,sock)
        elif hasattr(sock.default_value,'__len__'): sock.default_value=(*v,1)[:len(sock.default_value)] if hasattr(v,'__len__') else (v,)*len(sock.default_value)
        else: sock.default_value=v
    def bs(s,k,v): s.put(s.b.inputs[k],v)
    def math(s,op,a,b=0,c=None,clamp=False):
        n=s.t.nodes.new('ShaderNodeMath'); n.operation=op; n.use_clamp=clamp; s.put(n.inputs[0],a); s.put(n.inputs[1],b)
        if c is not None: s.put(n.inputs[2],c)
        return n.outputs[0]
    def mix(s,a,b,f,mode='MIX'): n=s.t.nodes.new('ShaderNodeMix'); n.data_type='RGBA'; n.blend_type=mode; n.clamp_result=False; s.put(n.inputs[0],f); s.put(n.inputs[6],a); s.put(n.inputs[7],b); return n.outputs[2]
    def pos(s,scale=(1,1,1),rot=(0,0,0)): c=s.t.nodes.new('ShaderNodeTexCoord'); m=s.t.nodes.new('ShaderNodeMapping'); m.inputs['Scale'].default_value=scale; m.inputs['Rotation'].default_value=rot; s.t.links.new(c.outputs['Object'],m.inputs[0]); return m.outputs[0]
    def noise(s,p,sc=5,det=4,rough=.5,dist=0,out=0): n=s.t.nodes.new('ShaderNodeTexNoise'); s.put(n.inputs['Vector'],p); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rough; n.inputs['Distortion'].default_value=dist; return n.outputs[out]
    def ramp(s,f,*st):
        n=s.t.nodes.new('ShaderNodeValToRGB'); e=n.color_ramp.elements
        while len(e)<len(st): e.new(.5)
        for q,(p,c) in zip(e,st): q.position=p; q.color=(*c,1) if hasattr(c,'__len__') else (c,c,c,1)
        s.t.links.new(f,n.inputs[0]); return n.outputs[0]
    def island(s): return s.t.nodes.new('ShaderNodeNewGeometry').outputs['Random Per Island']
    def edge(s,r=.006,lo=.02,hi=.2):
        """1 on sharp outer corners, where paint wears off"""
        b=s.t.nodes.new('ShaderNodeBevel'); b.samples=6; b.inputs[0].default_value=r; g=s.t.nodes.new('ShaderNodeNewGeometry'); d=s.t.nodes.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; s.t.links.new(b.outputs[0],d.inputs[0]); s.t.links.new(g.outputs['Normal'],d.inputs[1]); return s.ramp(s.math('SUBTRACT',1,d.outputs['Value']),(lo,0),(hi,1))
    def vcol(s,a='c'): v=s.t.nodes.new('ShaderNodeVertexColor'); v.layer_name=a; return v
def M_(name): return bpy.data.materials.get(name) or bpy.data.materials.new(name)
def wood(name,col=(.42,.24,.11),dark=.45,axis='x',rough=.5,scale=1,vary=.35):
    """boards: grain runs along axis; every separate piece gets its own shade"""
    n=N(M_(name)); m=n.m; a='xyz'.index(axis); sc=[11/scale]*3; sc[a]=.8/scale; p=n.pos(sc); isl=n.island()
    add=n.t.nodes.new('ShaderNodeVectorMath'); add.operation='ADD'; n.t.links.new(p,add.inputs[0]); k=n.t.nodes.new('ShaderNodeCombineXYZ'); [n.put(k.inputs[i],n.math('MULTIPLY',isl,37.0*(i+1))) for i in range(3)]; n.t.links.new(k.outputs[0],add.inputs[1]); q=add.outputs[0]
    big=n.noise(q,1.1,3,.5,1.4); fine=n.noise(q,7,5,.65); g=n.ramp(n.math('ADD',n.math('MULTIPLY',big,.65),n.math('MULTIPLY',fine,.35)),(.33,dark),(.5,.86),(.68,1.12))
    c=n.mix(col,g,1,'MULTIPLY'); c=n.mix(c,n.ramp(isl,(0,1-vary),(1,1+vary*.45)),1,'MULTIPLY'); e=n.edge(.004,.03,.3); c=n.mix(c,(1.45,1.4,1.3),n.math('MULTIPLY',e,.35),'MULTIPLY'); n.bs('Base Color',c); n.bs('Roughness',n.math('ADD',rough-.08,n.math('MULTIPLY',fine,.2))); return m
def paint(name,col,rough=.35,worn=(.42,.42,.43),wear=.6,metal=1,dirt=.18,spots=.02):
    """painted metal: colour, a bit of grime, corners rubbed to bare metal"""
    n=N(M_(name)); p=n.pos(); a=n.noise(p,2.6,4); b=n.noise(p,38,3); e=n.edge(.007,.03,.25); e=n.math('MULTIPLY',n.math('MULTIPLY',e,n.ramp(b,(.42,0),(.6,1))),wear); sp=n.ramp(n.noise(p,60,2),(.74-spots,0),(.76,1)) if spots else 0; e=n.math('MAXIMUM',e,n.math('MULTIPLY',sp,wear)) if spots else e
    c=n.mix(col,n.ramp(a,(.3,1-dirt),(.7,1.05)),1,'MULTIPLY'); n.bs('Base Color',n.mix(c,worn,e)); n.bs('Roughness',n.math('ADD',rough-.05,n.math('MULTIPLY',a,.14))); n.bs('Metallic',n.math('MULTIPLY',e,metal)); return n.m
def metal(name,col=(.62,.62,.64),rough=.32,dirt=.25,brush=None):
    n=N(M_(name)); p=n.pos(); a=n.noise(p,5,5); q=n.noise(n.pos([3 if i=='xyz'.index(brush) else 260 for i in range(3)]),1,2) if brush else n.noise(p,90,2); n.bs('Base Color',n.mix(col,n.ramp(a,(.3,1-dirt),(.7,1.05)),1,'MULTIPLY')); n.bs('Metallic',1.0); n.bs('Roughness',n.math('ADD',rough-.1,n.math('ADD',n.math('MULTIPLY',a,.12),n.math('MULTIPLY',q,.12)))); return n.m
def rusty(name,col=(.30,.29,.28),rough=.6,much=.5):
    n=N(M_(name)); p=n.pos(); a=n.noise(p,7,8,.65); f=n.ramp(a,(.62-much*.2,0),(.70-much*.12,1)); r=n.ramp(n.noise(p,45,4),(.3,(.20,.07,.03)),(.7,(.42,.17,.06))); n.bs('Base Color',n.mix(col,r,f)); n.bs('Metallic',n.math('MULTIPLY',n.math('SUBTRACT',1,f),.8)); n.bs('Roughness',n.math('ADD',rough-.1,n.math('MULTIPLY',f,.35))); return n.m
def cloth(name,col,weave=420,rough=.95,mott=.16,stripe=None):
    n=N(M_(name)); w=[]; 
    for i in range(3): t=n.t.nodes.new('ShaderNodeTexWave'); t.wave_type='BANDS'; t.bands_direction='XYZ'[i]; t.inputs['Scale'].default_value=weave/20; n.t.links.new(n.pos(),t.inputs[0]); w.append(t.outputs[1])
    g=n.math('MULTIPLY',n.math('ADD',n.math('ADD',w[0],w[1]),w[2]),.333); c=n.mix(col,n.ramp(g,(.2,.86),(.8,1.08)),1,'MULTIPLY'); c=n.mix(c,n.ramp(n.noise(n.pos(),6,5,.6),(.3,1-mott),(.7,1+mott*.4)),1,'MULTIPLY')
    if stripe: c=n.mix(c,stripe[0],n.ramp(stripe_f(n,*stripe[1:]),(.49,0),(.51,1)))
    n.bs('Base Color',c); n.bs('Roughness',rough); return n.m
def stripe_f(n,axis,period,duty=.5):
    x=n.t.nodes.new('ShaderNodeSeparateXYZ'); n.t.links.new(n.pos(),x.inputs[0]); return n.math('SUBTRACT',n.math('ADD',.5,duty*0),n.math('SUBTRACT',n.math('FRACT',n.math('ADD',n.math('DIVIDE',x.outputs['XYZ'.index(axis.upper())],period),100)),duty)) if False else n.math('SUBTRACT',1,n.math('LESS_THAN',n.math('FRACT',n.math('ADD',n.math('DIVIDE',x.outputs['XYZ'.index(axis.upper())],period),100)),duty))
def leather(name,col,rough=.42):
    n=N(M_(name)); p=n.pos(); v=n.t.nodes.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=70; n.t.links.new(p,v.inputs[0]); cr=n.ramp(v.outputs[0],(0,.78),(.09,1)); a=n.noise(p,5,5); c=n.mix(col,cr,1,'MULTIPLY'); c=n.mix(c,n.ramp(a,(.3,.78),(.7,1.12)),1,'MULTIPLY'); e=n.edge(.012,.04,.35); n.bs('Base Color',n.mix(c,(1.5,1.4,1.3),n.math('MULTIPLY',e,.5),'MULTIPLY')); n.bs('Roughness',n.math('ADD',rough-.08,n.math('MULTIPLY',a,.2))); return n.m
def plain(name,col,rough=.5,met=0,mott=.08,sc=9):
    n=N(M_(name)); a=n.noise(n.pos(),sc,5,.6); n.bs('Base Color',n.mix(col,n.ramp(a,(.3,1-mott),(.7,1+mott*.5)),1,'MULTIPLY')); n.bs('Roughness',rough); n.bs('Metallic',met); return n.m
def stone(name,col=(.62,.60,.56),rough=.9,grain=.35):
    n=N(M_(name)); p=n.pos(); a=n.noise(p,4,8,.7); b=n.noise(p,120,3,.7); c=n.mix(col,n.ramp(a,(.3,.8),(.7,1.1)),1,'MULTIPLY'); n.bs('Base Color',n.mix(c,n.ramp(b,(.3,1-grain),(.7,1+grain*.3)),1,'MULTIPLY')); n.bs('Roughness',rough); return n.m
def terrazzo(name,col=(.82,.80,.76),chips=((.45,.42,.38),(.7,.5,.36),(.3,.32,.34)),sc=55):
    n=N(M_(name)); v=n.t.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc; n.t.links.new(n.pos(),v.inputs[0]); r=n.t.nodes.new('ShaderNodeSeparateColor'); n.t.links.new(v.outputs['Color'],r.inputs[0]); f=n.math('MULTIPLY',n.math('LESS_THAN',v.outputs['Distance'],.34),n.math('GREATER_THAN',r.outputs[0],.45)); n.bs('Base Color',n.mix(col,n.ramp(r.outputs[1],*[(i/len(chips),c) for i,c in enumerate(chips)]),f)); n.bs('Roughness',.3); return n.m
def light(name,col=(1,.86,.62),k=1): n=N(M_(name)); n.bs('Base Color',col); n.bs('Emission Color',col); n.b.inputs['Emission Strength'].default_value=k; n.bs('Roughness',.4); return n.m
def glassy(name,col=(.10,.13,.15),rough=.06): n=N(M_(name)); n.bs('Base Color',col); n.bs('Roughness',rough); return n.m
def pic(name,file,rough=.6,met=0,em=0,alpha=False):
    n=N(M_(name)); t=n.t.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(file,check_existing=True); n.bs('Base Color',t.outputs[0]); n.bs('Roughness',rough); n.bs('Metallic',met)
    if em: n.bs('Emission Color',t.outputs[0]); n.b.inputs['Emission Strength'].default_value=em
    if alpha: n.t.links.new(t.outputs[1],n.b.inputs['Alpha'])
    return n.m
def words(key,lines,w,h,bg=(20,24,30),fg=(240,230,205),font='georgiab.ttf',size=.6,extra=''):
    """a small picture with words on it (w,h in pixels); lines = text or [(text,relative y,size,colour,font)]"""
    f=TMP+'/w_%s.png'%key; ls=[(lines,.5,size,fg,font)] if isinstance(lines,str) else lines
    _py("""
import sys,json; from PIL import Image,ImageDraw,ImageFont
f,w,h,bg,ls,ex,F=json.loads(sys.argv[1]); im=Image.new('RGBA' if len(bg)>3 else 'RGB',(w,h),tuple(bg)); d=ImageDraw.Draw(im)
exec(ex)
for t,y,s,c,fn in ls:
    z=int(h*s); fo=ImageFont.truetype(F+fn,z)
    while d.textlength(t,font=fo)>w*.92 and z>6: z-=1; fo=ImageFont.truetype(F+fn,z)
    d.text((w/2,h*y),t,font=fo,fill=tuple(c),anchor='mm')
im.save(f)
""",json.dumps([f,w,h,bg,ls,extra,F])); return f
def plane(name,mat,x,y,z,w,h,rz=0,rx=0):
    """upright picture facing -Y, centre at x,y,z"""
    me=bpy.data.meshes.new(name); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); u=me.uv_layers.new(name='uv'); [setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(mat); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(rx),4,'X'); return o
def disc(name,mat,x,y,z,R,n=30):
    """a round picture facing -Y"""
    me=bpy.data.meshes.new(name); P=[(math.cos(i/n*math.tau),math.sin(i/n*math.tau)) for i in range(n)]; me.from_pydata([(a*R,0,b*R) for a,b in P],[],[tuple(range(n))]); u=me.uv_layers.new(name='uv'); [setattr(u.data[i],'uv',(.5+a*.5,.5+b*.5)) for i,(a,b) in enumerate(P)]; me.materials.append(mat); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.matrix_world=Matrix.Translation((x,y,z)); return o
def tinted(obs,k=1.0):
    """imported models: multiply the picture by the painted-on colours"""
    done=set()
    for o in obs:
        if 'c' not in o.data.color_attributes: continue
        for m in o.data.materials:
            if not m or m.name in done: continue
            done.add(m.name); nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); s=b.inputs['Base Color']; v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'
            if any(l.from_node.type in('VERTEX_COLOR','ATTRIBUTE') for l in nt.links): continue
            x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.clamp_result=False; x.inputs[0].default_value=1
            if s.links: nt.links.new(s.links[0].from_socket,x.inputs[6])
            else: x.inputs[6].default_value=s.default_value
            nt.links.new(v.outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],s)
    return obs
def dull(obs,r):
    """some of our library models carry an empty roughness picture (everything comes out wet): give them one plain value"""
    for o in obs:
        for m in o.data.materials:
            for n in m.node_tree.nodes if m and m.use_nodes else []:
                if n.type=='BSDF_PRINCIPLED':
                    for k,v in (('Roughness',r),('Metallic',0)):
                        for l in list(n.inputs[k].links): m.node_tree.links.remove(l)
                        n.inputs[k].default_value=v
    return obs
def drop(obs,pat):
    import re; r=[o for o in obs if not re.search(pat,(o.data.materials[0].name if o.data.materials and o.data.materials[0] else '')+' '+o.name)]; return r
def ext(obs):
    bpy.context.view_layer.update(); P=np.concatenate([(lambda a,M:(<email>(M.to_3x3()).T+np.array(M.translation)))((lambda v:(o.data.vertices.foreach_get('co',v),v.reshape(-1,3))[1])(np.empty(len(o.data.vertices)*3,np.float32)),o.matrix_world) for o in obs]); return P.min(0),P.max(0)
def hollow(o,W_,D_,H):
    """the stand without the wood and grass nobody can see (inside, between the layers): that room in the picture goes to the house instead"""
    bm=bmesh.new(); bm.from_mesh(o.data); bm.normal_update(); big=[f for f in bm.faces if abs(f.normal.z)>.99 and f.calc_area()>.25*W_*D_]; gone=[]; ring=[]
    zs=lambda f:sum(v.co.z for v in f.verts)/len(f.verts)
    low=sorted([f for f in big if f.normal.z<0 and zs(f)<.002],key=lambda f:f.calc_area()); gone+=low[:-1]; gone+=[f for f in big if f.normal.z<0 and zs(f)>=.002]
    up=sorted([f for f in big if f.normal.z>0],key=zs)      # foot, stand, ground: only the ground shows whole
    for f,t in zip(up[:-1],(.018,.026)): ring.append((f,t))
    bmesh.ops.delete(bm,geom=gone,context='FACES')
    for f,t in ring: bmesh.ops.inset_region(bm,faces=[f],thickness=t,use_even_offset=True); bmesh.ops.delete(bm,geom=[f],context='FACES')
    n=(len(gone),len(ring)); bm.to_mesh(o.data); bm.free(); return n
def base(L,D,name,H=.05,m=.05,ground='grass'):
    """the collection's stand: dark walnut with a rounded edge, a thin ground inside, one brass plate on the front"""
    k=K('stand'); k.tex('st_wood'); W_,D_=L+2*m,D+2*m; k.box(0,0,0,W_,D_,H,b=.008); k.box(0,0,0.0,W_+.024,D_+.024,.016,b=.005)
    k.tex('st_ground'); k.box(0,0,H-.004,L+m*.8,D+m*.8,.007,b=.002)
    wood('st_wood',(.20,.105,.05),.5,'x',.42,1,.1)
    if ground=='grass': n=N(M_('st_ground')); p=n.pos(); n.bs('Base Color',n.mix(n.ramp(n.noise(p,260,3,.7),(.3,(.10,.14,.045)),(.7,(.22,.27,.10))),n.ramp(n.noise(p,9,4),(.35,.82),(.65,1.12)),1,'MULTIPLY')); n.bs('Roughness',.95)
    elif ground=='sand': stone('st_ground',(.60,.52,.40),.95)
    elif ground=='wood': wood('st_ground',(.20,.105,.05),.5,'x',.42,1,.1)
    elif ground=='water': plain('st_ground',(.05,.20,.26),.12,0,.35,14)
    else: stone('st_ground',(.36,.36,.36),.92)
    s=k.build(); hollow(s,W_,D_,H); pw=min(.30,max(.14,.0115*len(name)+.05)); ph=.028; f=words('plate_'+''.join(c for c in name if c.isalnum()),name,int(1200*pw/.3)*1,112,(196,150,72),(46,30,12),'georgiab.ttf',.56,"d.rectangle((6,6,w-7,h-7),outline=(120,84,34),width=3)\nfor x in (16,w-17): d.ellipse((x-5,h/2-5,x+5,h/2+5),fill=(110,78,32))")
    q=K('plate'); q.set((.72,.50,.20),.3,1); q.box(0,-D_/2-.0008,H*.5-ph/2+.004,pw+.006,.004,ph+.006,b=.001); b=q.build(); p=plane('platetext',pic('st_plate',f,.32,.85),0,-D_/2-.0031,H*.5+.004,pw,ph); return [s,b,p]
def display(id,obs,name,n,ground='grass',H=.05,m=.05,tris_max=11500,size=2048,shelf=768,sink=0,view=(-.85,-1.5,.85),**kw):
    """obs in real metres, front to -Y: shrink 1:n and stand it on the base"""
    lo,hi=ext(obs); c=(lo+hi)/2; flatten(obs,Matrix.Translation((0,0,H+.002-sink))@Matrix.Scale(1/n,4)@Matrix.Translation((-c[0],-c[1],-lo[2])))
    if tris_max:
        t=sum(tris(o) for o in obs); 
        if t>tris_max:
            for o in obs:
                if tris(o)>300: act(o); d=o.modifiers.new('d','DECIMATE'); d.ratio=max(.12,(tris_max-600)/t); d.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='d')
    L,D=(hi-lo)[:2]/n; B=base(L,D,name,H,m,ground); rk_materials(); return finish(id,[*obs,*B],size=size,shelf=shelf,ao=.6,ao_dist=.12,view=view,**kw)
def act(o):
    bpy.context.view_layer.update(); [q.select_set(False) for q in bpy.context.view_layer.objects if q]
    o.select_set(True); bpy.context.view_layer.objects.active=o
def bricksheet(ids,name): sheet(ids,DW+'src/sheet_%s.jpg'%name)
# ---- soft things and small helpers for furniture
def grid(name,f,nu,nv,mat,closed=False,smooth=True):
    """surface from f(u,v) with u,v in 0..1"""
    V=[tuple(f(i/nu,j/nv)) for j in range(nv+1) for i in range(nu+1)]; F_=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F_); me.materials.append(M_(mat)); [setattr(p,'use_smooth',smooth) for p in me.polygons]; me.uv_layers.new(name='uv'); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def nz(x,y,z=0): from mathutils import noise; return noise.noise(Vector((x,y,z)))
def soft(name,mat,x,y,z,sx,sy,sz,rx=0,ry=0,rz=0,edge=3.2,ear=.05,n=12,wr=.02,seed=0,flat=.0):
    """a cushion: thick in the middle, thin seam all round, little ears at the corners"""
    obs=[]
    def F_(sg):
        def f(u,v):
            a,b=2*u-1,2*v-1; h=max(0,(1-abs(a)**edge))**.55*max(0,(1-abs(b)**edge))**.55; k=1-ear*(1-b*b)*abs(a)**3; q=1-ear*(1-a*a)*abs(b)**3; w=wr*(nz(a*2.3+seed,b*2.3,sg)+.5*nz(a*5+seed,b*5,sg))*h; return Vector((a*sx/2*k,b*sy/2*q,sg*(sz/2*(h*(1-flat)+flat*(h>0)*min(1,h*3))+w)))
        return f
    o=[grid(name+'a',F_(1),n,n,mat),grid(name+'b',F_(-1),n,n,mat)]; o[1].data.flip_normals(); M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')
    for q in o: q.matrix_world=M
    return o
def rbox(name,mat,x,y,z,sx,sy,sz,r=.04,seg=3,puff=0,rz=0,rx=0):
    """box with really round edges (upholstery, appliances, porcelain); z = bottom"""
    me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts)
    r=min(r,sx*.49,sy*.49,sz*.49)
    if not puff: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=r,segments=seg,profile=.5,affect='EDGES')
    else:   # an upholstered block: exact round edges, faces swelling a little
        bm.clear(); H=(sx/2,sy/2,sz/2); T=[[-h+r*(1-math.tan(math.pi/4*(1-i/seg))) for i in range(seg)]+[(-h+r)+(2*h-2*r)*i/4 for i in range(5)]+[h-r*(1-math.tan(math.pi/4*(1-i/seg))) for i in range(seg)][::-1] for h in H]
        for ax in range(3):
            u,v=[i for i in range(3) if i!=ax]
            for sg in (-1,1):
                G=[]
                for a_ in T[u]:
                    R_=[]
                    for b_ in T[v]:
                        p=[0,0,0]; p[ax]=sg*H[ax]; p[u]=a_; p[v]=b_; q=[min(H[i]-r,max(-H[i]+r,p[i])) for i in range(3)]; d=(Vector(p)-Vector(q)).normalized()*r; w=puff*(1-(a_/H[u])**2)**.8*(1-(b_/H[v])**2)**.8; e=Vector((0,0,0)); e[ax]=sg*w; R_.append(bm.verts.new(Vector(q)+d+e))
                    G.append(R_)
                for i in range(len(G)-1):
                    for j in range(len(G[0])-1): f=bm.faces.new((G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1])); f.normal_update(); (f.normal_flip() if f.normal[ax]*sg<0 else None)
        bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bm.to_mesh(me); bm.free(); me.materials.append(M_(mat)); [setattr(p,'use_smooth',True) for p in me.polygons]; me.uv_layers.new(name='uv'); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.matrix_world=Matrix.Translation((x,y,z+sz/2))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(rx),4,'X'); return o
BK=[(.30,.05,.04),(.06,.12,.24),(.08,.20,.12),(.42,.28,.10),(.16,.08,.05),(.50,.44,.34),(.05,.05,.06),(.24,.10,.20),(.10,.26,.28),(.55,.20,.07),(.36,.33,.28)]
def books(k,x0,x1,y,z,hmax,r,d=.20,lean=True,k2='gilt'):
    """a row of real separate books standing on z, spines at y (front, -Y)"""
    x=x0
    while x<x1-.03:
        t=r.uniform(.022,.05); h=hmax*r.uniform(.72,.97); dd=d*r.uniform(.8,1); 
        if x+t>x1: break
        if r.random()<.05: x+=r.uniform(.03,.09); continue
        c=r.choice(BK); c=tuple(v*r.uniform(.8,1.25) for v in c); k.set(c,.62); X=x+t/2; a,b=x+.001,x+t-.001; Q=lambda p,w: k.poly(p,toward=w)
        Q([(a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h)],(X,y-9,z+h/2)); Q([(a,y,z),(a,y+dd,z),(a,y+dd,z+h),(a,y,z+h)],(X-9,y,z+h/2)); Q([(b,y,z),(b,y+dd,z),(b,y+dd,z+h),(b,y,z+h)],(X+9,y,z+h/2)); k.set((.70,.64,.50),.9); Q([(a,y,z+h),(b,y,z+h),(b,y+dd,z+h),(a,y+dd,z+h)],(X,y+dd/2,z+9))
        if r.random()<.75:
            g=r.choice([(.62,.45,.16),(.75,.70,.60)]); k.set(g,.4); S=lambda z0,z1,w: Q([(X-w/2,y-.0006,z0),(X+w/2,y-.0006,z0),(X+w/2,y-.0006,z1),(X-w/2,y-.0006,z1)],(X,y-9,z0)); [S(z+h*q,z+h*q+.006,t-.003) for q in ((.14,.84) if r.random()<.6 else (.80,.86))]; (S(z+h*.45,z+h*.67,t*.55) if r.random()<.5 else None)
        x+=t
