# Spectral GT-RS: Jaron's own sports car, rebuilt light and sleek (the original has 151,722 triangles). Same idea and same kit: blue clear-coat, smoked glass, carbon blade, big wing, six-spoke wheels, red calipers, gold hub caps, ice-blue lamps, a red bar across the tail. No badge of any real maker.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from m_common import *
from mathutils.bvhtree import BVHTree
shelf.PAINT[0]=24
def pchip(xs,ys,x):
    xs=np.array(xs,float); ys=np.array(ys,float); h=np.diff(xs); d=np.diff(ys)/h; m=np.zeros(len(xs)); m[0],m[-1]=d[0],d[-1]
    for i in range(1,len(xs)-1): m[i]=0 if d[i-1]*d[i]<=0 else 2*d[i-1]*d[i]/(d[i-1]+d[i])*1.0
    for i in range(1,len(xs)-1):
        if d[i-1]*d[i]>0: w1=2*h[i]+h[i-1]; w2=h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    i=int(np.clip(np.searchsorted(xs,x)-1,0,len(h)-1)); t=(x-xs[i])/h[i]; t=min(1,max(0,t)); return float((2*t**3-3*t*t+1)*ys[i]+(t**3-2*t*t+t)*h[i]*m[i]+(-2*t**3+3*t*t)*ys[i+1]+(t**3-t*t)*h[i]*m[i+1])
def spline(P,n):
    """n points along a smooth curve through P (even by length)"""
    P=[np.array(p,float) for p in P]; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1:i+3]; t0=0; t1=t0+np.linalg.norm(p1-p0)**.5; t2=t1+np.linalg.norm(p2-p1)**.5; t3=t2+np.linalg.norm(p3-p2)**.5
        for t in np.linspace(t1,t2,12,endpoint=False):
            a1=(t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1; a2=(t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2; a3=(t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3; b1=(t2-t)/(t2-t0)*a1+(t-t0)/(t2-t0)*a2; b2=(t3-t)/(t3-t1)*a2+(t-t1)/(t3-t1)*a3; o.append((t2-t)/(t2-t1)*b1+(t-t1)/(t2-t1)*b2)
    o.append(P[-1]); o=np.array(o); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))]; u=np.linspace(0,s[-1],n); return np.stack([np.interp(u,s,o[:,k]) for k in range(o.shape[1])],1)
YB=[-2.27,-2.17,-1.88,-1.36,-.86,-.2,.45,.95,1.36,1.8,2.12,2.24]
B=dict(w=[.62,.80,.935,.985,.955,.925,.945,.985,1.0,.985,.935,.905],zs=[.455,.535,.665,.762,.722,.695,.735,.812,.848,.842,.812,.795],zc=[.475,.55,.625,.690,.800,.86,.88,.88,.872,.856,.835,.820],zl=[.155,.125,.115,.112,.112,.112,.112,.112,.12,.15,.23,.285],wa=[.97,.97,.97,.97,.925,.900,.895,.955,.98,.985,.985,.98],si=[.92,.95,.95,.95,.955,.965,.97,.97,.96,.95,.92,.90])
def body_ring(y,n):
    g={k:pchip(YB,v,y) for k,v in B.items()}; w,zs,zc,zl,wa,si=(g[k] for k in ('w','zs','zc','zl','wa','si')); h=zs-zl; m=lambda t:zs+(zc-zs)*t
    return spline([(0,zl),(w*si*.55,zl),(w*si*.93,zl+.004),(w*si,zl+.055),(w*wa,zl+.42*h),(w*.997,zl+.76*h),(w*.968,zs-.022),(w*.87,zs+.010),(w*.64,m(.50)),(w*.33,m(.90)),(0,zc)],n)
YC=[-.98,-.62,-.25,.10,.50,.95,1.40,1.82]
C_=dict(b=[.50,.665,.745,.765,.755,.705,.605,.50],r=[.34,.455,.520,.545,.535,.475,.385,.30],t=[.785,.975,1.108,1.160,1.152,1.078,.965,.858])
def cab_ring(y,n):
    b,r,t=(pchip(YC,C_[k],y) for k in 'brt'); z0=.64; m=lambda a,c,k:a+(c-a)*k; q=min(.80,t-.03); return spline([(b*1.01,z0),(b,q*.98),(m(b,r,.50),m(q,t,.58)),(r*1.02,t-.034),(r*.70,t-.008),(0,t)],n)
def loft(name,ring,ys,n,mats,pick,caps=True):
    """closed skin from half rings, mirrored; pick(i,j) = material number of a face"""
    V=[];F=[];M_=[]; N_=2*n-2 if caps else 2*n-1
    for y in ys:
        P=ring(y,n); L=[(x,y,z) for x,z in P]+[(-x,y,z) for x,z in P[::-1][1:-1 if caps else None]]; V+=L
    for i in range(len(ys)-1):
        for j in range(N_ if caps else N_-1): a=i*N_+j; b=i*N_+(j+1)%N_; F.append((a,b,b+N_,a+N_)); jj=j if j<n-1 else (2*n-3-j if caps else 2*n-3-j); M_.append(pick((ys[i]+ys[i+1])/2,jj))
    if caps: F.append(tuple(range(N_))[::1]); M_.append(0); F.append(tuple((len(ys)-1)*N_+j for j in range(N_))[::-1]); M_.append(0)
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); [me.materials.append(bpy.data.materials[m]) for m in mats]; [setattr(p,'material_index',m) for p,m in zip(me.polygons,M_)]; o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return o
def cut(o,x0,x1,y,z,r,seg=36):
    bpy.ops.mesh.primitive_cylinder_add(vertices=seg,radius=r,depth=abs(x1-x0),location=((x0+x1)/2,y,z),rotation=(0,math.pi/2,0)); c=bpy.context.object; c.data.materials.append(bpy.data.materials['well']); act(o); m=o.modifiers.new('b','BOOLEAN'); m.object=c; m.operation='DIFFERENCE'; m.solver='EXACT'; m.material_mode='TRANSFER'; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(c)
class Deck:
    """thin pieces laid onto a skin: lamps, vents, shut lines"""
    def __init__(s,obs): s.T=[BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()) for o in obs]; s.V=[];s.F=[];s.M=[];s.mats=[]
    def hit(s,p,d):
        d=Vector(d).normalized(); H=[t.ray_cast(Vector(p)-d*4,d) for t in s.T]; H=[h for h in H if h[0]]; return min(H,key=lambda h:h[3])[:2] if H else (None,None)
    def patch(s,f,nu,nv,d,mat,lift=.003,both=True,edge=True):
        if mat not in s.mats: s.mats.append(mat)
        for sg in ((1,-1) if both else (1,)):
            G={}; D=(d[0]*sg,d[1],d[2])
            for i in range(nu+1):
                for j in range(nv+1):
                    p=f(i/nu,j/nv); h,n=s.hit((p[0]*sg,p[1],p[2]),D)
                    if h is None: continue
                    if n.dot(Vector(D))>0: n=-n
                    G[i,j]=len(s.V); s.V.append(tuple(h+n*lift)); 
                    if edge and (i in(0,nu) or j in(0,nv)): G['e',i,j]=len(s.V); s.V.append(tuple(h-n*.004))
            q=lambda *k:s.F.append(tuple(G[a] for a in k)) or s.M.append(s.mats.index(mat)) if all(a in G for a in k) else None
            for i in range(nu):
                for j in range(nv): q((i,j),(i+1,j),(i+1,j+1),(i,j+1))
            if edge:
                for i in range(nu): q((i,0),('e',i,0),('e',i+1,0),(i+1,0)); q((i,nv),(i+1,nv),('e',i+1,nv),('e',i,nv))
                for j in range(nv): q((0,j),(0,j+1),('e',0,j+1),('e',0,j)); q((nu,j),('e',nu,j),('e',nu,j+1),(nu,j+1))
    def line(s,pts,w,d,mat='gap',lift=.0015,n=14,both=True):
        """a shut line w metres wide following a drawn path"""
        P=spline(pts,n+1); D=Vector(d).normalized()
        def f(u,v):
            k=min(n,int(round(u*n))); a,b=P[max(0,k-1)],P[min(n,k+1)]; t=Vector(b-a).normalized(); o=t.cross(D).normalized(); return tuple(Vector(P[k])+o*w*(v-.5))
        s.patch(f,n,1,d,mat,lift,both,edge=False)
    def build(s,name='deck'):
        me=bpy.data.meshes.new(name); me.from_pydata(s.V,[],s.F); [me.materials.append(bpy.data.materials[m]) for m in s.mats]; [setattr(p,'material_index',m) for p,m in zip(me.polygons,s.M)]; o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
        for p in me.polygons: p.use_smooth=True
        return o
def quad(a,b,c,d): return lambda u,v:tuple((1-u)*(1-v)*a[i]+u*(1-v)*b[i]+u*v*c[i]+(1-u)*v*d[i] for i in range(3))
def paints():
    m=new_mat('paint'); n=N(m); g=n.new('NewGeometry'); x=n.new('SeparateXYZ'); n.put(x.inputs[0],g.outputs['Normal']); up=n.step(x.outputs[2],-.15,.95); c=n.mix(up,(.020,.022,.255),(.008,.120,.480)); fl=n.noise(900,1,.5); c=n.mix(n.math('MULTIPLY',n.step(fl,.60,.75),.10),c,(.25,.50,.95)); n.done(c,.17,.42)
    flat('glass',(.008,.011,.017),.045,.0); flat('gap',(.004,.004,.006),.8); flat('well',(.010,.010,.011),.92); flat('mesh',(.012,.012,.013),.55,.2); flat('lens',(.012,.016,.022),.06); flat('ice',(.6,.85,1),.2,0,(.55,.86,1),1); flat('red',(.5,.01,.01),.2,0,(1,.03,.02),1); flat('caliper',(.62,.012,.010),.28); flat('gold',(.85,.55,.13),.22,.95); flat('steel',(.50,.51,.53),.26,.95); flat('disc',(.33,.33,.34),.32,.9); flat('brush',(.60,.62,.66),.24,.95); rubber('rub',(.020,.020,.021),grime=0); flat('leather',(.16,.012,.025),.5); flat('plate',(.75,.76,.78),.4); flat('line',(.62,.70,.80),.25,.4)
    m=new_mat('carbon'); n=N(m); x=n.math; w=lambda ax,k:n.step(n.math('SINE',n.math('MULTIPLY',ax,k)),-.35,.35); a=w(n.math('ADD',n.axis(0),n.axis(1)),420); b=w(n.math('SUBTRACT',n.axis(0),n.math('ADD',n.axis(1),n.axis(2))),420); f=n.math('ABSOLUTE',n.math('SUBTRACT',a,b)); n.done(n.mix(f,(.013,.014,.016),(.040,.042,.047)),.20,.15)
def wheel(name,r,w,side):
    """tyre, turned rim, six split spokes, brake disc, gold cap; axle along x, face towards side"""
    k=K(name); k.c=(1,1,1,1); s=side; h=w/2; R=r*.74; k.mat='rub'; k.lathe([(R,-h*.80),(R*1.05,-h*.98),(r*.93,-h),(r*.985,-h*.86),(r,-h*.55),(r*.993,-h*.50),(r*.993,-h*.42),(r,-h*.38),(r,h*.38),(r*.993,h*.42),(r*.993,h*.50),(r,h*.55),(r*.985,h*.86),(r*.93,h),(R*1.05,h*.98),(R,h*.80)],axis='x',seg=26)
    k.mat='steel'; k.lathe([(R,s*h*.80),(R*1.02,s*h*.90),(R*.97,s*h*.93),(R*.935,s*h*.80),(R*.90,s*h*.10),(R*.90,-s*h*.80)],axis='x',seg=26); k.mat='disc'; k.lathe([(R*.80,s*h*.02),(R*.80,s*h*.10),(R*.42,s*h*.10)],axis='x',seg=24); k.mat='well'; k.lathe([(R*.92,-s*h*.10),(0,-s*h*.10)],axis='x',seg=16)
    k.mat='brush'
    for i in range(6):
        with k.at(rx=i*60):
            for e in (-1,1):   # each spoke splits in two near the rim; a flat-topped bar with sloped sides
                a=(0,e*.018,R*.20); b=(0,e*.030,R*.55); c=(0,e*.085,R*.955)
                for (p,wp,hp),(q,wq,hq) in (((a,.030,.62),(b,.024,.80)),((b,.024,.80),(c,.022,.86))):
                    def S(o,ww,f): return [(s*h*(f-.22),o[1]-ww*.72,o[2]),(s*h*f,o[1]-ww*.40,o[2]),(s*h*f,o[1]+ww*.40,o[2]),(s*h*(f-.22),o[1]+ww*.72,o[2])]
                    A=S(p,wp,hp); Q=S(q,wq,hq); cc=(s*h*(hp+hq)/2-s*h*.2,(p[1]+q[1])/2,(p[2]+q[2])/2)
                    for t in range(3): k.poly([A[t],A[t+1],Q[t+1],Q[t]],away=cc)
    k.lathe([(R*.30,s*h*.30),(R*.29,s*h*.60),(R*.24,s*h*.66),(R*.15,s*h*.66)],axis='x',seg=18); k.mat='gold'; k.lathe([(R*.15,s*h*.66),(R*.135,s*h*.78),(R*.05,s*h*.82),(0,s*h*.82)],axis='x',seg=14)
    k.mat='steel'
    for i in range(5): a=i/5*math.tau; c=(math.cos(a)*R*.215,math.sin(a)*R*.215); k.cyl((s*h*.64,*c),(s*h*.72,*c),.009,seg=6)
    return k.build()
AX=[(-1.36,.33,.27,.362),(1.36,.345,.31,.380)]
def car(id):
    paints(); ys=[-2.27,-2.24,-2.18,-2.08,-1.95,-1.82,-1.70,-1.58,-1.47,-1.36,-1.25,-1.13,-1.0,-.86,-.70,-.52,-.32,-.10,.14,.38,.58,.76,.92,1.07,1.22,1.36,1.50,1.65,1.80,1.95,2.08,2.18,2.24]
    n=18; body=loft('skin',body_ring,ys,n,['paint','carbon'],lambda y,j:1 if j<5 else 0); cy=[-.98,-.88,-.76,-.64,-.50,-.36,-.21,-.04,.16,.36,.58,.80,1.02,1.22,1.42,1.62,1.82]
    cab=loft('cab',cab_ring,cy,13,['glass','paint','carbon','mesh'],lambda y,j:1 if j in(6,7) else (2 if j>7 and -.20<y<.80 else (3 if j>7 and y>1.02 else 0)),caps=False); print('NOTE body',tris(body),'cab',tris(cab))
    D=Deck([body]); E_=Deck([body,cab]); fr=(0,1,-.0001); top=(0,.0001,-1); sd=(-1,0,0)
    # nose: wide mouth, corner ducts, lamps
    D.patch(lambda u,v:(-.58+1.16*u,-2.3,.185+v*(.125+.035*math.cos((u-.5)*3))),12,2,fr,'mesh',.002,both=False); D.patch(quad((.66,-2.3,.17),(.86,-2.3,.20),(.88,-2.3,.40),(.72,-2.3,.36)),4,4,fr,'mesh',.002)
    lamp=lambda u,v:(.50+.385*u,-2.0,.505+.085*u**.8+(.050-.018*u)*v); hd=(0,1,-.42)
    D.patch(lambda u,v:(.50+.37*u,-2.3,.435+.150*u**.9+(.058-.020*u)*v),10,3,fr,'lens',.003); D.patch(lambda u,v:(.525+.325*u,-2.3,.443+.150*(u*.93+.03)**.9+.012*v),10,1,fr,'ice',.006,edge=False); [D.patch(lambda u,v,q=q:(.60+.075*q+.045*u,-2.3,.470+.034*q+.006*u+.018*v),2,1,fr,'ice',.006,edge=False) for q in range(3)]
    # sides: arches, door, ducts
    for (y,r,w,R) in AX: D.patch(lambda u,v:(2,y+math.cos(math.radians(-14+208*u))*(R+.001+.030*v),r+.008+math.sin(math.radians(-14+208*u))*(R+.001+.030*v)),20,1,sd,'carbon',.007)
    D.patch(quad((2,.58,.36),(2,.90,.33),(2,.88,.60),(2,.64,.655)),5,5,sd,'mesh',.002); D.line([(2,.575,.345),(2,.60,.50),(2,.632,.668),(2,.76,.655),(2,.895,.612)],.022,sd,'carbon',.008,14)
    for q in range(3): D.patch(quad((2,-.93+.055*q,.40),(2,-.905+.055*q,.40),(2,-.925+.055*q,.60),(2,-.95+.055*q,.60)),1,4,sd,'mesh',.002)
    D.line([(2,-.70,.20),(2,-.70,.42),(2,-.66,.60),(2,-.60,.70)],.007,sd,n=10); D.line([(2,.50,.20),(2,.53,.40),(2,.56,.58),(2,.52,.72)],.007,sd,n=10); D.line([(2,-.70,.205),(2,-.10,.20),(2,.50,.205)],.007,sd,n=10); D.patch(quad((2,.27,.60),(2,.43,.61),(2,.43,.625),(2,.27,.615)),3,1,sd,'gap',.002)
    # top: bonnet lines and two heat vents, a pale double stripe as on the original
    D.line([(.60,-1.98,2),(.63,-1.6,2),(.58,-1.2,2),(.50,-.95,2)],.007,top,n=14); D.patch(quad((.20,-1.62,2),(.46,-1.62,2),(.40,-1.32,2),(.22,-1.36,2)),4,4,top,'mesh',.002)
    # tail: full-width lamp, vent, plate-less panel
    bk=(0,-1,-.0001); D.patch(lambda u,v:(-.86+1.72*u,2.3,.705+.022*math.cos((u-.5)*2.6)+.030*v),20,1,bk,'lens',.004,both=False); D.patch(lambda u,v:(-.845+1.69*u,2.3,.712+.022*math.cos((u-.5)*2.6)+.015*v),20,1,bk,'red',.008,both=False,edge=False); D.patch(quad((-.80,2.3,.42),(.80,2.3,.42),(.83,2.3,.66),(-.83,2.3,.66)),10,3,bk,'mesh',.002,both=False)
    E_.line([(.70,-.42,2),(.735,.05,2),(.71,.6,2)],.0,top,n=2) if 0 else None
    deck=D.build()
    for (y,r,w,R) in AX: [cut(body,s*.60,s*1.15,y,r+.008,R) for s in (-1,1)]
    act(body); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(42)); act(cab); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(42))
    k=K('trim'); k.c=(1,1,1,1); M=lambda m:setattr(k,'mat',m)
    def plan(pts,z0,z1,m):                                                                                  # a flat blade from half of its outline
        M(m); P=pts+[(-x,y) for x,y in pts[::-1] if x>1e-6]; k.poly([(x,y,z1) for x,y in P],toward=(0,0,9)); k.poly([(x,y,z0) for x,y in P],toward=(0,0,-9)); c=(0,sum(p[1] for p in P)/len(P),(z0+z1)/2)
        for a,b in zip(P,P[1:]+P[:1]): k.poly([(*a,z0),(*b,z0),(*b,z1),(*a,z1)],away=c)
    plan([(0,-2.36),(.40,-2.345),(.68,-2.28),(.90,-2.10),(.975,-1.82),(.93,-1.74),(0,-1.74)],.088,.104,'carbon')
    for s in (-1,1):
        M('carbon'); k.prism([(-.94,.085),(.94,.085),(.94,.10),(-.94,.10)],0,0) if 0 else None; k.poly([(s*.86,-.93,.10),(s*1.0,-.90,.10),(s*1.005,.92,.10),(s*.86,.95,.10)],toward=(0,0,9)); k.poly([(s*.86,-.93,.085),(s*1.0,-.90,.085),(s*1.005,.92,.085),(s*.86,.95,.085)],toward=(0,0,-9)); k.poly([(s*1.0,-.90,.085),(s*1.0,-.90,.10),(s*1.005,.92,.10),(s*1.005,.92,.085)],away=(0,0,.09)); k.beam((s*.985,.55,.10),(s*.985,.92,.20),.012,.10,up=(0,0,1))
        k.poly([(s*.90,-2.20,.10),(s*.985,-1.86,.10),(s*.965,-1.86,.22),(s*.90,-2.12,.20)],away=(0,-2,.1)); k.poly([(s*.895,-2.20,.10),(s*.98,-1.86,.10),(s*.96,-1.86,.22),(s*.895,-2.12,.20)],toward=(0,-2,.1))
        # mirror on a thin arm
        M('carbon'); k.beam((s*.755,-.46,.80),(s*.93,-.50,.885),.035,.012); M('paint'); k.lathe([(0,-.115),(.030,-.10),(.048,-.05),(.050,.03),(.044,.065)],s*.985,-.50,.905,12,'y'); M('glass'); k.lathe([(.044,.065),(0,.063)],s*.985,-.50,.905,12,'y')
        # brake calipers sit still while the wheels turn
        for (y,r,w,R) in AX:
            M('caliper'); xo=s*(.985-w*.5+w*.5*.24-.008); A=[(xo,y+math.cos(a)*r*.50,r+math.sin(a)*r*.50) for a in np.linspace(math.radians(-32),math.radians(32),4)]; [k.beam(p,q,.060,r*.17,up=(0,(p[1]+q[1])/2-y,(p[2]+q[2])/2-r)) for p,q in zip(A,A[1:])]
        # wing post, end plate
        M('carbon'); W=[(1.62,.84),(1.80,.84),(2.02,1.115),(2.05,1.165),(1.95,1.165),(1.90,1.10)]; X=s*.40
        for d in (-.008,.008): k.poly([(X+d,y,z) for y,z in W],toward=(X+d*99,1.8,1))
        for a,b in zip(W,W[1:]+W[:1]): k.poly([(X-.008,*a),(X+.008,*a),(X+.008,*b),(X-.008,*b)],away=(X,1.85,1.0))
        E=[(1.80,1.02),(2.26,1.06),(2.26,1.20),(2.14,1.215),(1.80,1.165)]; X=s*.93; M('paint')
        for d in (-.007,.007): k.poly([(X+d,y,z) for y,z in E],toward=(X+d*99,2,1.1))
        M('carbon'); [k.poly([(X-.007,*a),(X+.007,*a),(X+.007,*b),(X-.007,*b)],away=(X,2.03,1.12)) for a,b in zip(E,E[1:]+E[:1])]
        # exhausts and diffuser fins
        M('steel'); k.lathe([(.040,-.10),(.052,-.02),(.054,.06),(.045,.062),(.042,-.02)],s*.105,2.27,.50,16,'y'); M('gap'); k.lathe([(.042,-.02),(0,-.02)],s*.105,2.27,.50,12,'y')
        M('carbon')
        for x in (.18,.44,.70): [k.poly([(s*x+d,1.92,.13),(s*x+d,2.30,.20),(s*x+d,2.30,.36),(s*x+d,1.92,.24)],toward=(s*x+d*99,2.1,.2)) for d in (-.005,.005)]; k.poly([(s*x-.005,2.30,.20),(s*x+.005,2.30,.20),(s*x+.005,2.30,.36),(s*x-.005,2.30,.36)],toward=(0,9,.2))
    F=[(1.84,1.150),(1.86,1.165),(1.96,1.172),(2.10,1.186),(2.22,1.212),(2.22,1.206),(2.08,1.165),(1.94,1.145),(1.86,1.142)]; M('carbon')          # the wing: a real wing shape, not a plank
    X=np.linspace(-.93,.93,9); dz=lambda x:-.022*math.cos(x*1.6)
    for a,b in zip(X,X[1:]):
        for p,q in zip(F,F[1:]+F[:1]): k.poly([(a,p[0],p[1]+dz(a)),(b,p[0],p[1]+dz(b)),(b,q[0],q[1]+dz(b)),(a,q[0],q[1]+dz(a))],away=((a+b)/2,2.0,1.165+dz((a+b)/2)),smooth=True)
    M('carbon'); k.poly([(-.82,1.90,.150),(.82,1.90,.150),(.86,2.30,.30),(-.86,2.30,.30)],toward=(0,2.5,-3)); k.poly([(-.82,1.90,.155),(.82,1.90,.155),(.86,2.30,.305),(-.86,2.30,.305)],toward=(0,1.5,3))
    M('paint')                                                                                              # slats over the engine
    for i in range(6): y=1.10+i*.105; t=pchip(YC,C_['t'],y); r=pchip(YC,C_['r'],y)*.80; k.poly([(-r,y,t+.004),(r,y,t+.004),(r*.97,y+.085,t+.006),(-r*.97,y+.085,t+.006)],toward=(0,y,9)); k.poly([(-r,y,t+.004),(r,y,t+.004),(r,y+.01,t-.02),(-r,y+.01,t-.02)],toward=(0,-9,1))
    M('carbon'); k.lathe([(0,.0),(.035,.004),(.030,.03),(0,.034)],0,.62,1.143,10); trim=k.build()
    # lower strakes and a thin pale stripe down the middle, as on the original
    S=Deck([body,cab]); [S.patch(lambda u,v,x=x:(x+.055*(v-.5),-2.14+1.10*u,3),16,1,top,'line',.0030,both=True,edge=False) for x in (.075,)]; S.patch(lambda u,v:(.075+.055*(v-.5),-.17+.92*u,3),8,1,top,'line',.0030,edge=False); st=S.build('stripe')
    L=[]
    for (y,r,w,R) in AX:
        for s in (-1,1): o=wheel('wh',r,w,s); o.location=(s*(.985-w/2),y,r); L.append([o])
    bpy.context.view_layer.update(); obs=[body,cab,deck,trim,st]; print('NOTE all',sum(tris(o) for o in obs)+sum(tris(l[0]) for l in L),[tris(o) for o in obs],tris(L[0][0])); finish(id,car_parts(obs+[w for l in L for w in l],L),size=2048,shelf=896,parts=True,tris_max=14000,view=(-1.15,-1.5,.50),ao_dist=.30,ao=.45,uv_angle=50)
if __name__=='__main__': run({'spectral-gt-rs':car})
