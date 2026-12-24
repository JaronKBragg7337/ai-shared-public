# Rustfall, first batch: machines and vehicles
from m_rust import *
from m_modkit import label,concrete
W2=lambda o:o.matrix_world.to_translation()
def offroad(name,r,w,seg=24,lugs=13,rim=True):
    """a chunky off-road tyre on a steel wheel, axle along x"""
    h=w/2; k=K(name); k.c=(1,1,1,1); k.mat='tyre'; k.lathe([(r*.58,-h*.74),(r*.66,-h*.96),(r*.84,-h*1.0),(r*.925,-h*.88),(r*.94,-h*.6),(r*.94,h*.6),(r*.925,h*.88),(r*.84,h*1.0),(r*.66,h*.96),(r*.58,h*.74)],axis='x',seg=seg)
    for i in range(lugs):
        for s in (-1,1):
            with k.at(rx=(i+(.5 if s>0 else 0))/lugs*360):
                with k.at(s*h*.50,0,r*.90,rz=s*24): k.box(0,0,0,h*.92,r*.17,r*.10)
                k.box(s*h*.97,0,r*.80,h*.10,r*.13,r*.14)
    if rim:
        for s in (-1,1):
            k.mat='rim'; k.lathe([(r*.60,s*h*.78),(r*.565,s*h*.86),(r*.54,s*h*.74),(r*.48,s*h*.26),(r*.25,s*h*.34),(r*.23,s*h*.52),(0,s*h*.55)],axis='x',seg=seg); k.mat='dark'
            for i in range(6): a=i/6*math.tau; c=(math.cos(a)*r*.375,math.sin(a)*r*.375); k.cyl((s*h*.24,*c),(s*h*.315,*c),r*.075,seg=8)
            k.mat='nut'
            for i in range(5): a=(i+.5)/5*math.tau; c=(math.cos(a)*r*.17,math.sin(a)*r*.17); k.cyl((s*h*.40,*c),(s*h*.60,*c),r*.030,seg=6)
    return k.build()
def wheels(G,r,w,rim=(.20,.045,.028)):
    rubber('tyre',(.030,.029,.028),grime=.6,gh=3); painted('rim',rim,.5,.1,wear=.6,rust=.6,grime=.4,gh=3,edge=.008); flat('dark',(.01,.01,.01),.9); bare('nut',(.3,.29,.28),.4,.8,rust=.4); L=[]
    for k in sorted(q for q in G if q[0]=='w'):
        lo,hi=bounds(G[k]); [bpy.data.objects.remove(o) for o in G[k]]; o=offroad(k,r,w); o.location=((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,(lo[2]+hi[2])/2); L.append([o])
    bpy.context.view_layer.update(); return L
def go(id,obs,size=1024,sh=512,view=(-.9,-1.5,.6),tm=11000,parts=False,aod=.3,**kw): rk_materials(); print('NOTE',id,total(obs)); return finish(id,obs,size=size,shelf=sh,view=view,tris_max=tm,parts=parts,ao_dist=aod,**kw)
def head_parts(G,at,name='body'):
    b=join(G['b'],name); h=join(G['t'],'head'); c=Vector(at); h.data.transform(Matrix.Translation(-c)); h.location=c; bpy.context.view_layer.update(); return [b,h]
def stick(obs,far=.03):
    """bolts and scraps that hang in the air (the game never shows them) are taken off"""
    from mathutils.bvhtree import BVHTree
    from m_modkit import islands
    big=[]; small=[]
    for o in obs:
        for I in islands(o):
            P=[<email>[i].co for f in I for i in o.data.polygons[f].vertices]; d=max((max(p[a] for p in P)-min(p[a] for p in P)) for a in range(3)); (small if d<.075 else big).append((o,I,P))
    V=[];F=[]
    for o,I,P in big:
        for f in I: n=len(V); q=[<email>[i].co for i in o.data.polygons[f].vertices]; V+=[tuple(v) for v in q]; F.append(tuple(range(n,n+len(q))))
    T=BVHTree.FromPolygons(V,F); kill={}
    for o,I,P in small:
        c=sum(P,Vector())/len(P); h=T.find_nearest(c)
        if h[3] is None or h[3]>far: kill.setdefault(o.name,[]).extend(I)
    for n,I in kill.items():
        o=bpy.data.objects[n]; bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in I],context='FACES'); bm.to_mesh(o.data); bm.free()
    for o in list(obs):
        if not len(o.data.polygons): obs.remove(o); bpy.data.objects.remove(o)
    return obs
def tracks(x,L=1.30,H=.50,w=.27,y=0):
    """a pair of proper crawler tracks: belt with cleats, two end wheels, three road wheels, a guard above"""
    k=K('tracks'); k.c=(1,1,1,1); r=H/2; rubber('belt',(.040,.038,.036),grime=.7,gh=.5); painted('twheel',(.17,.165,.155),.5,.4,wear=.5,rust=.55,grime=.5,gh=.5); bare('hub',(.30,.29,.28),.4,.7,rust=.3); s_=L/2-r
    prof=[(s_+math.sin(a)*r,r-math.cos(a)*r) for a in np.linspace(0,math.pi,9)]+[(-s_-math.sin(a)*r,r+math.cos(a)*r) for a in np.linspace(0,math.pi,9)]; per=[]
    for a,b in zip(prof,prof[1:]+prof[:1]): per.append(math.hypot(b[0]-a[0],b[1]-a[1]))
    tot=sum(per); n=round(tot/.085)
    for s in (-1,1):
        k.mat='belt'
        with k.at(s*x,y,0,rz=90): k.prism([(p[0],p[1]) for p in prof],-w/2,w/2,.012)
        for i in range(n):
            d=(i+.5)/n*tot; j=0
            while d>per[j]: d-=per[j]; j+=1
            a,b=prof[j],prof[(j+1)%len(prof)]; t=d/per[j]; p=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t); u=Vector((0,b[0]-a[0],b[1]-a[1])).normalized(); nn=Vector((0,u.z,-u.y)); c=Vector((s*x,y+p[0],p[1])); k.beam(c-nn*.004,c+nn*.020,w*1.04,.034,up=tuple(u))
        for (yy,R,z) in ((-s_,r*.74,r),(s_,r*.74,r),(-.24,.095,.12),(0,.095,.12),(.24,.095,.12)):
            xo=s*(x+w/2); k.mat='twheel'; k.cyl((xo-s*.01,y+yy,z),(xo+s*.018,y+yy,z),R,R*.94,14); k.mat='hub'; k.cyl((xo+s*.018,y+yy,z),(xo+s*.040,y+yy,z),R*.34,seg=8)
            if R>.12:
                for q in range(6): e=q/6*math.tau; k.cyl((xo+s*.018,y+yy+math.cos(e)*R*.66,z+math.sin(e)*R*.66),(xo+s*.026,y+yy+math.cos(e)*R*.66,z+math.sin(e)*R*.66),.014,seg=5)
        k.mat='twheel'; k.box(s*x,y,H+.035,w*1.12,L*.86,.022,.006); k.box(s*(x+w*.52),y,.27,.012,L*.42,.05,.004); [k.box(s*(x-w*.30),y+q,H*.5,.05,.05,H*.5+.04) for q in (-.35,.35)]
    k.mat='twheel'; [k.box(0,y+q,.20,2*x,.09,.10,.01) for q in (-.33,.33)]
    return k.build()
def robot(key,at,x=.665,**kw):
    def f(id):
        G=get(key)
        for o in list(G['b']):
            lo,hi=bounds([o])
            if (lo[2]+hi[2])/2<.56 and max(-lo[0],hi[0])>.60: G['b'].remove(o); bpy.data.objects.remove(o)
        G['b']=stick(G['b']); G['b'].append(tracks(x)); go(id,head_parts(G,at),parts=True,tm=6200,sh=512,**kw)
    return f
def mid(o): lo,hi=bounds([o]); return (lo+hi)/2,hi-lo
def drop(b,test):
    for o in list(b):
        c,d=mid(o)
        if test(o,c,d): b.remove(o); bpy.data.objects.remove(o)
def buggy(id):
    """the game's buggy: its frame, seats, cage and wheels kept; the flat front board, the engine box and the loose rod swapped for a real nose, a finned engine, mudguards and shock absorbers"""
    G=get('buggy'); b=G['b']; is_=lambda o,k:any(m.name.startswith(k) for m in o.data.materials); c=bounds([o for o in b if is_(o,'S_CRV03')]); drop(b,lambda o,c,d:is_(o,'S_CRV03') or is_(o,'S_MET07') or (d.max()>2.8 and sorted(d)[1]<.06) or (c[1]>1.50 and .75<c[2]<1.10 and abs(c[0])<.4) or (c[1]<-.6 and c[2]>.95 and not (c[2]>1.80)) )
    L=wheels(G,.46,.34); s=offroad('spare',.40,.24,seg=18,lugs=11); s.rotation_euler=(0,0,math.radians(90)); s.location=(0,1.74,1.18)
    k=K('kit'); k.c=(1,1,1,1); painted('can',(.21,.040,.024),.5,wear=.5,rust=.5,grime=.2,gh=1.4); bare('tube',(.15,.145,.14),.45,.7,rust=.45); bare('alu',(.36,.36,.35),.48,.7,rust=.12); flat('lampface',(.9,.85,.7),.25,0,(1,.86,.55),.9); flat('hole',(.01,.01,.01),.9); camo='S_CRV04'; T=lambda m:setattr(k,'mat',m)
    T(camo)
    with k.at(rz=90): k.prism([(-.98,.80),(-.98,1.17),(-1.22,1.15),(-1.60,1.00),(-1.72,.88),(-1.70,.78)],-.60,.60,.03)
    for sx in (-1,1):                                                                                      # mudguards, arms and shock absorbers
        for wy in (-1.08,1.08):
            T(camo); A=[(sx*.925,wy+math.cos(a)*.575,.44+math.sin(a)*.575) for a in np.linspace(math.radians(28),math.radians(152),6)]
            for p,q in zip(A,A[1:]): m=Vector(((p[0]),(p[1]+q[1])/2-wy,(p[2]+q[2])/2-.44)); k.beam(p,q,.34,.022,up=(0,m.y,m.z))
            T('tube'); [k.cyl((sx*.60,wy+q,.56),(sx*.79,wy,.44),.022,seg=6) for q in (-.20,.20)]; k.cyl((sx*.76,wy,.82),(sx*.80,wy,1.0),.018,seg=6); T('can'); k.cyl((sx*.60,wy+.02,.90),(sx*.78,wy+.02,.52),.042,seg=8)
        T('tube'); k.cyl((sx*.78,-1.02,.82),(sx*.78,-.72,1.93),.045,seg=8); k.cyl((sx*.78,-.90,1.24),(sx*.78,.55,1.04),.030,seg=6); k.cyl((sx*.30,.56,1.45),(sx*.12,1.62,1.20),.026,seg=6); k.box(sx*.52,1.64,.70,.05,.04,.36,.006)
        k.cyl((sx*.44,-1.50,1.08),(sx*.44,-1.63,1.08),.105,.125,14); T('lampface'); k.cyl((sx*.44,-1.625,1.08),(sx*.44,-1.637,1.08),.108,seg=14); T('tube'); k.cyl((sx*.44,-1.55,.95),(sx*.44,-1.55,1.05),.022,seg=6)
        T('can'); k.box(sx*.93,.28,.84,.14,.34,.42,.03); k.box(sx*.93,.28,1.26,.05,.16,.05,.015)
    k.mat='tube'; k.cyl((-.78,-.90,1.24),(.78,-.90,1.24),.030,seg=8); k.box(0,-.700,1.90,1.10,.07,.05,.01)
    for x in (-.45,-.15,.15,.45): T('tube'); k.cyl((x,-.64,2.0),(x,-.77,2.0),.078,.092,14); T('lampface'); k.cyl((x,-.765,2.0),(x,-.774,2.0),.080,seg=14)
    for x in np.linspace(-.42,.42,8): T('hole'); k.box(x,-1.712,.84,.055,.02,.10)
    T('tube'); k.box(0,1.16,.78,.44,.56,.34,.03); T('alu')                                                  # a flat twin-bank engine with cooling fins
    for sx in (-1,1):
        for yy in (1.02,1.30):
            k.cyl((sx*.20,yy,.96),(sx*.56,yy,1.03),.085,seg=12); [k.cyl((sx*(.27+.05*q),yy,.974+.0097*q),(sx*(.285+.05*q),yy,.977+.0097*q),.118,seg=12) for q in range(6)]
        T('tube'); k.tube([(sx*.46,1.30,.94),(sx*.50,1.46,.90),(sx*.32,1.50,1.10)],.032,7); T('alu')
    T('can'); k.cyl((0,1.10,1.12),(0,1.10,1.25),.14,seg=16); T('alu'); k.cyl((0,1.10,1.25),(0,1.10,1.27),.15,seg=16)
    k=k.build(); bpy.context.view_layer.update(); obs=b+[s,k]; go(id,car_parts(obs+[w for l in L for w in l],L),size=2048,sh=576,view=(-1.2,-1.35,.55),tm=9800,parts=True)
def truck(id):
    G=get('truck'); L=wheels(G,.54,.38,(.24,.23,.21)); obs=G['b']; go(id,car_parts(obs+[w for l in L for w in l],L),size=2048,sh=640,view=(-1.2,-1.35,.6),tm=11000,parts=True)
def stencil(txt,h,loc,rot=(90,0,0),col=(.62,.58,.48)): flat('stencil',col,.7); return label(txt,h,loc,rot,'stencil',res=2)
def mech(id):
    G=get('mech'); obs=G['b']; obs+=[stencil('07',.34,(1.42,-.475,3.74),(90,0,0)),stencil('07',.34,(-1.42,-.475,3.74),(90,0,0)),stencil('RUSTFALL SALVAGE',.10,(0,-.728,2.78))]
    k=K('hoses'); k.c=(1,1,1,1); rubber('hose',grime=.3,gh=2); k.mat='hose'
    for s in (-1,1): k.tube([(s*.55,.75,2.9),(s*.85,.80,2.55),(s*.80,.62,2.25),(s*.76,.30,2.12)],.045,7); k.tube([(s*1.05,.45,3.3),(s*1.30,.52,3.15),(s*1.50,.42,2.85),(s*1.54,.28,2.45)],.038,7)
    M=lambda m:setattr(k,'mat',m); painted('hip',(.12,.115,.11),.5,.4,wear=.5,rust=.5,grime=.3,gh=3); bare('rod',(.42,.42,.42),.25,.9,rust=.08); M('hip'); k.box(0,0,2.06,1.50,.62,.30,.05); k.box(0,0,2.02,.44,.86,.22,.04); k.box(0,.0,1.80,.30,.40,.26,.04)
    for s in (-1,1):
        M('hip'); k.cyl((s*.30,-.40,2.18),(s*.30,.40,2.18),.10,seg=12); M('rod'); k.cyl((s*.52,-.30,2.36),(s*.62,-.44,1.72),.045,seg=8); M('hip'); k.cyl((s*.50,-.27,2.50),(s*.57,-.37,2.05),.065,seg=10)
        for y in (-.30,-.10,.10,.30): k.box(s*1.52,y-.02,1.16,.13 if abs(y)>.2 else .15,.13,.36,.025)            # blunt steel fingers
        k.box(s*1.52,0,1.44,.40,.70,.14,.03)
    obs=stick(obs); obs.append(k.build()); go(id,obs,size=2048,sh=768,view=(-1.0,-1.5,.35),tm=9000,aod=.5)
def boar(id):
    """the boar's blocks melted into one body, then its tusks, bristles and glowing sores put back on"""
    G=get('boar'); fl=[o for o in G['b'] if any(m.name.startswith('S_CRV01') for m in o.data.materials)]; rest=[o for o in G['b'] if o not in fl]
    for o in list(rest):
        if any(m.name.startswith('P_2e2a24') for m in o.data.materials): rest.remove(o); bpy.data.objects.remove(o)
    for c,r in (((0,.02,.98),(.55,1.06,.47)),((0,-.50,1.26),(.45,.52,.40)),((.28,.62,.80),(.25,.36,.46)),((-.28,.62,.80),(.25,.36,.46)),((.30,-.60,.80),(.24,.32,.44)),((-.30,-.60,.80),(.24,.32,.44)),((0,-.98,1.08),(.34,.42,.34)),((0,-1.22,.98),(.27,.34,.27)),((0,.80,1.10),(.38,.34,.32))):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,location=c); e=bpy.context.object; e.scale=r; e.data.materials.append(fl[0].data.materials[0]); fl.append(e)
    bpy.context.view_layer.update(); b=join(fl,'flesh'); act(b); m=b.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.036; bpy.ops.object.modifier_apply(modifier='r'); m=b.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=34; bpy.ops.object.modifier_apply(modifier='s')
    t=bpy.data.textures.new('lump','CLOUDS'); t.noise_scale=.16; m=b.modifiers.new('d','DISPLACE'); m.texture=t; m.strength=.045; m.mid_level=.5; m.texture_coords='LOCAL'; bpy.ops.object.modifier_apply(modifier='d'); m=b.modifiers.new('d','DECIMATE'); m.ratio=min(1,5200/tris(b)); bpy.ops.object.modifier_apply(modifier='d'); bpy.ops.object.shade_smooth()
    R=random.Random(4); k=K('hair'); k.c=(1,1,1,1); flat('bristle',(.030,.024,.018),.95); k.mat='bristle'
    from mathutils.bvhtree import BVHTree
    T_=BVHTree.FromObject(b,bpy.context.evaluated_depsgraph_get()); lo,hi=bounds([b])
    for i in range(260):
        y=lo[1]+.45+(hi[1]-lo[1]-.75)*i/260; x=R.gauss(0,.06); h=T_.ray_cast(Vector((x,y,4)),Vector((0,0,-1)))[0]
        if h: L=R.uniform(.10,.20)*(1.25-.7*i/260); k.cyl(h-Vector((0,0,.02)),h+Vector((x*.8+R.uniform(-.03,.03),L*.75,L)),.010,.001,4,caps=False)
    go(id,[b,*rest,k.build()],size=1024,sh=512,view=(-1.3,-1.3,.45),tm=7000,aod=.25)
def turret(id): G=get('turret'); k=K('neck'); k.c=(1,1,1,1); bare('neck',(.16,.155,.15),.42,.6,rust=.4); k.mat='neck'; k.cyl((0,0,-.20),(0,0,.02),.075,seg=14); k.cyl((0,0,-.045),(0,0,.0),.17,seg=18); k.box(0,0,.0,.36,.30,.06,.012); G['b'].append(k.build()); go(id,head_parts(G,(0,0,0),'stand'),parts=True,sh=512,view=(-1.1,-1.4,.5))
def spike(id): go(id,get('spike')['b'],sh=384,view=(-.9,-1.4,.8),aod=.15)
def flood(id):
    G=get('flood'); flat('lit',(.95,.92,.8),.2,0,(1,.88,.62),1)
    for o in G['b']:
        for i,m in enumerate(o.data.materials):
            if m.name.startswith('P_20211f'): o.data.materials[i]=bpy.data.materials['lit']
    go(id,G['b'],sh=384,view=(-.8,-1.5,.15))
if __name__=='__main__':
    run({'rustfall-buggy':buggy,'rustfall-mech':mech,'rustfall-truck':truck,'rustfall-worker-robot':robot('worker',(0,0,1.2)),'rustfall-hostile-robot':robot('hostile',(0,0,1.2)),'rustfall-stalker-bot':robot('stalker',(0,.05,1.0),view=(-1.1,-1.4,.5)),'rustfall-spore-boar':boar,'rustfall-turret':turret,'rustfall-spike-trap':spike,'rustfall-floodlight':flood})
