# castle aisle, round 2: what the remakes of the twelve older King's Chest things share. Same ids, same real sizes, same facing as the files they replace.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kp import *; import bmesh,inspect,shelf,kk; from c2_furniture import *; from c3_rooms import RED,GRN,BLU,BRN,LIN,GOLD,sack
_n,_mul=kk._n,kk._mul
# gold for a dim shop: the mall turns reflections down indoors, so a purely metal thing goes brown there. A little plain yellow under the shine keeps it gold.
kk.STUFF.update({'gem':(40,.10,.07,0)}); SHINE=(1.0,.575,.135)
# carved wood: the same dark wood, but its streaks held back so the carving is what you see
kk.PIC['dwood']=(*kk.PIC['dwood'][:3],(.47,.80,.86),*kk.PIC['dwood'][4:]); kk.PIC['carved']=(*kk.PIC['dwood'][:7],.42); kk.STUFF["plush"]=(11,.42,.95,0)      # browner than the room's own light would make it
TILE['carved']=TILE['dwood']
_km=kk.kk_mats
def _mats():
    """polished gold: its shade bends with the surface, bright and dark streaks, the way a polished thing carries the room round it"""
    for m in list(bpy.data.materials):
        if m.name.split('.')[0]=='gold' and not m.get('kk'):
            m['kk']=1; m['done']=1; m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; v=_n(nt,'ShaderNodeVertexColor',layer_name='c'); g=_n(nt,'ShaderNodeNewGeometry'); z=_n(nt,'ShaderNodeTexNoise'); z.inputs['Scale'].default_value=3.3; z.inputs['Detail'].default_value=1; nt.links.new(g.outputs['Normal'],z.inputs[0])
            k=_n(nt,'ShaderNodeValToRGB'); e=k.color_ramp.elements; e[0].position=.37; e[0].color=(.60,.47,.36,1); e[1].position=.66; e[1].color=(1,1.36,2.7,1); q=e.new(.50); q.color=(1,1,1,1); q=e.new(.585); q.color=(1,1.07,1.2,1); nt.links.new(z.outputs[0],k.inputs[0]); nt.links.new(_mul(nt,v.outputs[0],k.outputs[0]),b.inputs['Base Color']); b.inputs['Metallic'].default_value=.46; b.inputs['Roughness'].default_value=.15
    _km()
kk.kk_mats=_mats
OLD=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/old_sizes.json'))
def _dens(me):
    z=np.empty(len(me.polygons),np.int32); me.attributes['part'].data.foreach_get('value',z); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',lt); b=np.empty(len(me.loops)*2,np.float32); me.uv_layers['atlas'].data.foreach_get('uv',b); b=b.reshape(-1,2); b*=np.array(shelf.DENS,np.float32)[np.repeat(z,lt)][:,None]; me.uv_layers['atlas'].data.foreach_set('uv',b.ravel())
def _own():
    s=inspect.getsource(shelf.finish); a="bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale();"; assert a in s; E="bpy.ops.object.mode_set(mode='%s');"
    s=s.replace(a,a+E%'OBJECT'+" _dens(me);"+E%'EDIT'+" bpy.ops.uv.select_all(action='SELECT');").replace('def finish(','def finish_dens('); shelf._dens=_dens; exec(s,shelf.__dict__); return shelf.__dict__['finish_dens']
_fd=_own()
def fit(obs,id,at=None):
    """bring the finished shape to exactly the old file's box, middle on the origin, feet on the floor"""
    bpy.context.view_layer.update(); W,D,H=OLD[id]
    for o in obs:
        for md in list(o.modifiers):
            if md.type=='WEIGHTED_NORMAL': act(o); bpy.ops.object.modifier_apply(modifier=md.name)
    P=np.concatenate([np.array([tuple(<email>) for v in o.data.vertices]) for o in obs]); lo,hi=P.min(0),P.max(0); e=hi-lo; s=[W/e[0],D/e[1],H/e[2]]; print('NOTE',id,'made',[round(float(v),3) for v in e],'scaled by',[round(float(v),3) for v in s])
    M=Matrix.Diagonal((*[float(v) for v in s],1))@Matrix.Translation(-Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2])))
    for o in obs: o.data.transform(<email>_world); o.matrix_world=Matrix.Identity(4)
    return obs
def out(id,groups,**kw):
    """groups: [(objects, how much sharper their pictures are than the rest)]"""
    obs=[o for g,_ in groups for o in g if len(o.data.polygons)]; shelf.DENS=[q for g,q in groups for o in g if len(o.data.polygons)]; fit(obs,id); return _fd(id,obs,**{**dict(usdz=False),**kw})
def gem(c,w,h,d,col,n=8,seed=1):
    """a cut stone lying on z=0, w by h across, d high: flat top, two rows of facets, each facet its own shade the way light breaks in a real stone"""
    R=random.Random(seed); P=lambda r,i,z:(math.cos(i/n*math.tau)*r*w/2,math.sin(i/n*math.tau)*r*h/2,z); T=[P(.60,i+.5,d) for i in range(n)]; G=[P(1,i,d*.34) for i in range(n)]; B=[P(1,i,0) for i in range(n)]
    def f(p,k): c.tex('gem',tuple(min(1,v*k+.012*k) for v in col)); c.poly(p,toward=(0,0,99) if p is not B else None)
    for i in range(n):
        j=(i+1)%n; f([B[i],B[j],G[j],G[i]],.35); f([G[i],G[j],T[i]],R.choice((.55,.9,1.5,2.4))); f([T[i],G[j],T[j]],R.choice((.7,1.1,1.9,3.2)))
        f([T[i],T[j],(0,0,d)],(.55,1.9,.8,2.8)[i%4] if n==8 else R.choice((.5,1,2)))
def loaf_obj(x,y,z,r=.105,h=1.0,seed=0,turn=.5,ratio=.05,tilt=0):
    """the slashed round loaf from the shelf of single things, at any size and place"""
    k0=r/.135; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); sm=lambda e0,e1,v:(lambda t:t*t*(3-2*t))(max(0,min(1,(v-e0)/(e1-e0)))); ca,sa=math.cos(turn),math.sin(turn); G={}; S0=Vector((seed*1.7,seed*.9,seed*2.3)); r0=.135
    for v in bm.verts:
        d=v.co.normalized(); w=1+.05*NZ.noise(d*1.3+S0)+.014*NZ.noise(d*4+S0); X0,Y0=d.x*r0*w,d.y*r0*w; Z=.034+(d.z*.074 if d.z>0 else d.z*.040)*(1+.06*NZ.noise(d*2+S0)); X,Y=X0*ca+Y0*sa,-X0*sa+Y0*ca; k=lip=0
        if d.z>0:
            for p,q in ((X,Y),(Y,X)):
                q+=.004*math.sin(p*38); wd=.0135*max(0,1-(abs(p)/(r0*.70))**2.4)
                if wd>1e-4: a=abs(q)/wd; k=max(k,1-sm(.35,1.0,a)); lip=max(lip,sm(.7,1.05,a)*(1-sm(1.1,2.1,a))*min(1,wd/.006))
        Z+=-.0065*k+.0042*lip*(1-k); v.co=(X0,Y0,max(Z,0)); G[v.index]=(k,lip)
    me=bpy.data.meshes.new('loaf'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('loaf',me); bpy.context.scene.collection.objects.link(o); a=me.color_attributes.new('c','FLOAT_COLOR','POINT')
    for v in me.vertices:
        X,Y,Z=v.co; k,lip=G[v.index]; t=max(0,min(1,Z/.105)); n1=NZ.noise(Vector((X*22,Y*22,Z*22))+S0)+.5*NZ.noise(Vector((X*75,Y*75,Z*75))); q=[a_*(1-t)+b_*t for a_,b_ in zip((.46,.235,.085),(.30,.13,.042))]; q=[p*(1+.22*n1) for p in q]
        f=sm(-.10,.55,n1)*sm(.40,.85,t)*.62*(1-lip*.75); q=[p*(1-f)+g*f for p,g in zip(q,(.70,.60,.46))]; q=[p*(1-lip*.45)+g*lip*.45 for p,g in zip(q,(.17,.065,.020))]; q=[p*(1-k)+g*(1+.12*n1)*k for p,g in zip(q,(.70,.47,.235))]; a.data[v.index].color=(*[max(.01,p) for p in q],1)
    act(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=ratio; bpy.ops.object.modifier_apply(modifier='d'); me=o.data; me.uv_layers.new(name='uv'); [setattr(p,'use_smooth',True) for p in me.polygons]; me.materials.append(vmat('crust',.82)); me.transform(Matrix.Translation((x,y,z))@Matrix.Rotation(tilt,4,'X')@Matrix.Diagonal((k0,k0,k0*h,1))); return o
def vmat(name,rough,metal=0):
    """a plain material that takes its colour from the shape itself"""
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; m['kk']=1; m['done']=1; nt=m.node_tree; b=nt.nodes['Principled BSDF']; v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'; nt.links.new(v.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; return m
def dome(c,x,y,z,r,mat,col,h=.75):
    """a bead you only see from above: ten triangles"""
    c.tex(mat,col); A=[(math.cos(i*math.pi/2+.4),math.sin(i*math.pi/2+.4)) for i in range(4)]; L=[(x+a*r,y+b*r,z) for a,b in A]; U=[(x+a*r*.62,y+b*r*.62,z+r*h) for a,b in A]
    for i in range(4): j=(i+1)%4; c.poly([L[i],L[j],U[j],U[i]],smooth=True)
    c.poly(U,smooth=True)
def stick(c,x,y,z,h=.19,lit=True,seed=0):
    """the iron chamber stick with its candle, for a table with a lot on it"""
    q=h*.50; c.rev([(.066,0),(.070,.005),(.030,.018),(.012,.034),(.016,q*.62),(.012,q-.020),(.042,q-.004),(.045,q),(.018,q-.007)],x,y,z,16,None,'iron',col=(1.1,1.05,1)); r=.0165; T=h-q; Z=z+q-.007
    c.rev([(r*1.05,0),(r,.012),(r*.97,T-.012),(r*.93,T-.002),(r*.70,T-.003),(0,T-.007)],x,y,Z,14,lambda a,t:1+.025*math.sin(a*3+seed),'wax',col=(.88,.79,.58)); a=.7+seed; X,Y=x+math.cos(a)*r,y+math.sin(a)*r; c.pipe([(X,Y,Z+T*.35),(X,Y,Z+T*.45),(X,Y,Z+T-.004)],[.0014,.0034,.0022],5,'wax',(.90,.81,.61)); c.pipe([(x,y,Z+T-.008),(x+.001,y,Z+T+.008)],.0013,4,'soot',(.03,.022,.018))
    if lit: c.flame(x+.001,y,Z+T+.003,h=.042)
def goblet(c,x,y,z,seg=18,col=(.62,.60,.57),wine=True):
    c.rev([(.036,0),(.038,.005),(.014,.017),(.010,.030),(.0155,.040),(.010,.050),(.028,.064),(.041,.084),(.0455,.112),(.0455,.130),(.0425,.131),(.040,.108)],x,y,z,seg,None,'pewter',col=col)
    if wine: c.tex('plain',(.17,.010,.020)); c.lathe([(.0418,.114),(0,.114)],x,y,z,seg=seg)
def tassel(c,x,y,z,l=.075,r=.013,col=None,lean=(0,0),seg=12):
    """hangs down from x,y,z: cap, neck and a skirt of cords"""
    col=col or GOLD; f=lambda a,t:1+(.13*math.cos(a*8) if t>.45 else 0)
    with c.at(x,y,z,rx=lean[1],ry=lean[0]): c.rev([(0,-l*.98),(r*1.02,-l*.97),(r*.98,-l*.68),(r*.44,-l*.37),(r*.84,-l*.24),(r*.80,-l*.10),(r*.30,0)],0,0,0,seg,lambda a,t:1+(.12*math.cos(a*6) if t<.42 else 0),'gilt',col=col)
