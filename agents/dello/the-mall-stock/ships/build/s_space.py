# Heartbeat Rocket and Space You Land
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
import random; C0=dict(letters=0,flank=0,stand=.45)
def model(src,k,title,sub,gap=0,turn=0,view=(-1.0,-1.5,.35),to=11000,props=None,pad=.12,**kw):
    def f(id):
        A=bring(src,0); spin_(A,turn); A=cull(A); A=lean(A,to); size_to(A,k); extra=onboard(A,title,sub,gap=gap,pad=pad)
        if gap:
            lo,hi=bounds(A); q=K('stand'); q.set((.60,.61,.63),.27,1); r=min(hi.x-lo.x,hi.y-lo.y)*.36; [q.cyl((r*math.cos(a),r*math.sin(a),.08),(r*.62*math.cos(a),r*.62*math.sin(a),.085+gap+.03),.009,seg=10) for a in(math.pi/4,3*math.pi/4,5*math.pi/4,7*math.pi/4)]; extra.append(q.build()); rk_materials()
        finish(id,A+extra,size=1024,shelf=512,ao=.55,ao_dist=.1,view=view,boost=C0,**kw)
    return f
def post(A,title,sub,h,foot=.26,at=None):
    """a model held up by one steel post out of a round walnut foot, its name on a small block in front"""
    lo,hi=bounds(A); c=(lo+hi)/2 if at is None else Vector(at); shift(A,-c.x,-c.y,h-lo.z); r=foot; k=K('stand'); k.tex('oak',(.30,.19,.125)); k.lathe([(0,0),(r-.006,0),(r,.006),(r,.05),(r-.008,.06),(0,.06)],seg=48); w=max(.5,2*r); k.box(0,-r-.045,0,w,.09,.075,.006); k.set((.60,.61,.63),.27,1); k.cyl((0,0,.06),(0,0,h+(c.z-lo.z)*.75),.014,seg=16); k.cyl((0,0,.06),(0,0,.075),.034,.026,seg=24); o=k.build(); rk_materials(); br=mat('brass',(.80,.58,.22),.26,1); sm=mat('pale',(.86,.78,.64),.5)
    return [o,hide_dot(words(title,.045,side(-w/2+.02,-r-.0912,.039,'-y'),br,'letters','LEFT',wide=w*.52)),hide_dot(words(sub,.026,side(w/2-.02,-r-.0912,.039,'-y'),sm,'letters','RIGHT',res=1,bold=False,wide=w*.38))]
def wing(A):
    P=[w for o in A for w in(<email> for v in o.data.vertices) if abs(w.x)>.6]; return Vector((0,sum(p.y for p in P)/len(P),sum(p.z for p in P)/len(P)))
def sat(src,title,sub):
    def f(id):
        A=bring(src,0); A=lean(cull(A),5000); size_to(A,.25)
        # the wings turn on their arms to look at the visitor, the body only leans a little
        c=wing(A); R3=Matrix.Rotation(math.radians(42),3,'X')
        for o in A:
            o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4); hit=set()
            for I,lo,hi in isles(o):
                if (max(abs(lo[0]),abs(hi[0]))>.6 and min(abs(lo[0]),abs(hi[0]))>.03) or hi[0]-lo[0]>1.4: hit|={v for i in I for v in o.data.polygons[i].vertices}
            for i in hit: v=o.data.vertices[i]; q=R3@Vector((0,v.co.y-c.y,v.co.z-c.z)); v.co=(v.co.x,c.y+q.y,c.z+q.z)
        move(A,Matrix.Rotation(math.radians(16 if src!='sattelescope' else -14),4,'X')); S=post(A,title,sub,.95 if src!='sattelescope' else .75); finish(id,A+S,size=1024,shelf=512,ao=.5,ao_dist=.1,view=(-.8,-1.5,.35),boost=C0)
    return f
def station(id):
    A=bring('station',0); A=lean(cull(A),6000); size_to(A,1/12); move(A,Matrix.Rotation(math.radians(30),4,'X')); c=(0,0,0); S=post(A,'SPACE STATION','CORE  LAB  HOME  DOCK  SOLAR',.95,.32,at=(0,0,0)); finish(id,A+S,size=1024,shelf=512,ao=.5,ao_dist=.1,view=(-.7,-1.5,.6),boost=C0)
def modules(id):
    k=1/12; B=[]; X={'modhab':(-.80,-.12),'modcore':(-.09,-.12),'modlab':(.54,-.12),'moddock':(1.03,-.12),'modsolar':(0,.42)}; T=[]
    for n,(x,y) in X.items():
        A=bring(n,0); A=cull(A); size_to(A,k)
        if n=='modsolar': spin_(A,90)
        lo,hi=bounds(A); shift(A,x-(lo.x+hi.x)/2,y-(lo.y+hi.y)/2,-lo.z+(.045 if n!='modsolar' else .06)); B+=A
    k=K('cradle'); k.tex('oak',(.42,.28,.18))
    for n,(x,y) in X.items():
        for s in(-1,1): k.box(x+s*(.17 if n!='moddock' else .07),y,0,.03,.20 if n!='modsolar' else .10,.07 if n!='modsolar' else .062,.004)
    B.append(k.build()); rk_materials(); lo,hi=bounds(B); c=(lo+hi)/2; S=onboard(B,'STATION SET','FIVE PARTS THAT CLICK TOGETHER  1:12',pad=.07); w=mat('pale2',(.86,.78,.64),.5); d=[]
    for n,t in(('modhab','HOME'),('modcore','CORE'),('modlab','LAB'),('moddock','DOCK')): d.append(hide_dot(words(t,.045,Matrix.Translation((X[n][0]-c.x,-.375-c.y,.0885)),w)))
    finish(id,B+S+d,size=1024,shelf=512,ao=.55,ao_dist=.08,view=(-.6,-1.4,.8),boost=C0)
def capsule(id):
    """the capsule at real size, given the hatch, windows, thrusters and name its plain shell was missing"""
    A=bring('capsule',0); shift(A,0,0,.09); P=sorted((round(w.z,3),math.hypot(w.x,w.y)) for o in A for w in(<email> for v in o.data.vertices)); Z={}
    for z,r in P: Z[z]=max(Z.get(z,0),r)
    zs=sorted(Z); rs=[Z[z] for z in zs]; print('DBG cap',[(z,round(Z[z],2)) for z in zs]); tr=None
    from mathutils.bvhtree import BVHTree
    dg=[]; vs=[]
    for o in A: b0=len(vs); vs+=[<email> for v in o.data.vertices]; dg+=[tuple(b0+i for i in p.vertices) for p in o.data.polygons]
    tr=BVHTree.FromPolygons(vs,dg); memo={}
    def rr(z):
        k_=round(z,3)
        if k_ not in memo:
            h=[tr.ray_cast(Vector((5*math.sin(a),-5*math.cos(a),z)),Vector((-math.sin(a),math.cos(a),0))) for a in(.13,1.1,2.2,-1.4,-.6)]; h=[math.hypot(q[0].x,q[0].y) for q in h if q[0]]; memo[k_]=max(h) if h else rs[-1]
        return memo[k_]
    S=lambda a,z,off=0:Vector(((rr(z)+off)*math.sin(a),-(rr(z)+off)*math.cos(a),z+off*.35)); k=K('capx')
    k.set((.62,.63,.65),.3,.9); k.lathe([(.0,0),(1.42,0),(1.44,.02),(1.44,.07),(1.40,.09),(0,.09)],seg=48)
    def shape(a0,z0,w,h,t,off,n=32,p=5): r=rr(z0); return [S(a0+math.copysign(abs(math.cos(q))**(2/p),math.cos(q))*w/2*t/r,z0+math.copysign(abs(math.sin(q))**(2/p),math.sin(q))*h/2*t,off) for q in np.linspace(0,math.tau,n,endpoint=False)]
    def pane(a0,z0,w,h,off,m=5):
        c=Vector((0,0,z0)); R=[shape(a0,z0,w,h,(j+1)/m,off) for j in range(m)]; o=S(a0,z0,off)
        for i in range(32):
            q=(i+1)%32; k.poly([tuple(o),tuple(R[0][i]),tuple(R[0][q])],away=tuple(c),smooth=True); [k.poly([tuple(R[j][i]),tuple(R[j+1][i]),tuple(R[j+1][q]),tuple(R[j][q])],away=tuple(c),smooth=True) for j in range(m-1)]
    def rim(a0,z0,w,h,off,t): L=[tuple(v) for v in shape(a0,z0,w,h,1,off)]; k.tube(L+L[:2],t,6)
    HZ=1.02; al=lambda:k.set((.58,.59,.61),.32,.9); dk=lambda:k.set((.035,.038,.044),.5,.3); gl=lambda:k.set((.012,.020,.030),.06,.3)
    k.set((.74,.735,.71),.5); pane(0,HZ,.86,1.02,.014); dk(); rim(0,HZ,.90,1.06,.006,.012); al(); [k.beam(tuple(S(-.445/rr(HZ+z),HZ+z,.02)),tuple(S(-.36/rr(HZ+z),HZ+z,.028)),.09,.03) for z in(-.30,.30)]
    dk(); rim(0,HZ+.22,.36,.28,.022,.020); gl(); pane(0,HZ+.22,.36,.28,.020); al(); k.tube([tuple(S(a/rr(HZ-.18),HZ-.18+z,.016+o)) for a,z,o in((.16,-.10,0),(.16,-.10,.05),(.16,.10,.05),(.16,.10,0))],.012,8); k.set((.62,.10,.03),.5); pane(.30/rr(.66)*0+.0,HZ-.36,.30,.035,.018,2)
    for a in(-1,1):
        dk(); rim(a*.98,1.30,.34,.40,.008,.022); gl(); pane(a*.98,1.30,.34,.40,.006); al(); [k.cyl(tuple(S(a*.98+math.cos(q)*.235/rr(1.30),1.30+math.sin(q)*.265,.0)),tuple(S(a*.98+math.cos(q)*.235/rr(1.30),1.30+math.sin(q)*.265,.010)),.009,seg=6) for q in np.linspace(0,math.tau,12,endpoint=False)]
    for a in(math.pi/4+.38,-math.pi/4-.38,math.pi*.75,-math.pi*.75):
        dk(); pane(a,.62,.30,.20,.012,3); al(); [k.cyl(tuple(S(a+u/rr(.62),.62+v,.0)),tuple(S(a+u/rr(.62),.62+v,.055)),.026,.040,seg=14) for u,v in((-.07,.0),(.07,.0))]
    top=zs[-1]; al(); k.lathe([(rr(top-.06)*1.0+.012,top-.09),(rr(top-.06)+.03,top-.08),(rr(top-.06)+.03,top-.03),(rr(top-.06)+.012,top-.02)],seg=40); k.set((.30,.31,.33),.6); [k.tube([tuple(S(a,z,.003)) for z in np.linspace(.62 if abs(a)>2 else 1.75,top-.12,9)],.004,4) for a in(-2.6,-1.75,1.75,2.6,0)]
    A2=k.build(); rk_materials(); ink=mat('ink',(.05,.055,.065),.6)
    def wrap(t,size,a0,z0):
        o=words(t,size,Matrix.Identity(4),ink,res=1); hide_dot(o); r=rr(z0)
        for v in o.data.vertices:
            v.co=S(a0+v.co.x/r,z0+v.co.y,.006+v.co.z)
        return o
    T=[wrap('HEARTBEAT',.17,a,.92) for a in(-1.04,1.04)]
    finish(id,cull(A)+[A2]+T,size=1024,shelf=512,ao=.5,ao_dist=.25,view=(-.75,-1.5,.35),boost=C0)
def flag(id):
    A=bring('flag',0,weld=1e-5); cloth=min(A,key=lambda o:tris(o)); act(cloth); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.subdivide(number_cuts=15); bpy.ops.object.mode_set(mode='OBJECT'); lo,hi=bounds([cloth])
    for v in cloth.data.vertices: u=(v.co.x-lo.x)/(hi.x-lo.x); v.co.y+=math.sin(u*7.5+v.co.z*1.3)*.085*u**.7; v.co.z-=u*u*.07
    soft(cloth,60); k=K('flagx'); k.set((.055,.058,.066),.42,.5); k.lathe([(0,0),(.34,0),(.35,.01),(.34,.03),(.09,.055),(.075,.16),(0,.16)],seg=40); k.set((.80,.58,.22),.26,1); k.lathe([(0,0),(.05,.02),(.062,.06),(.05,.10),(0,.12)],0,0,3.19,seg=16); A.append(k.build()); rk_materials(); finish(id,A,size=1024,shelf=512,ao=.4,ao_dist=.15,view=(-.5,-1.6,.2),boost={cloth.name:1.6})
# ---- Space You Land
def hut():
    A=bring('sylhut',0); 
    for o in A:
        if o.name=='part_1':
            for v in o.data.vertices: x,y,z=v.co; v.co=(-(z-.8),x,.8-y)
            soft(o)
    return A
def astro(src):
    def f(id):
        A=bring(src,0); v=next(o for o in A if o.name.startswith('part_14')); gm=v.data.materials[0]; ac=next(o for o in A if o.name.startswith('part_6')).data.materials[0]; acc=tuple(prin(ac).inputs['Base Color'].default_value[:3]); A.remove(v); bpy.data.objects.remove(v); c=Vector((0,0,1.50))
        P=lambda a,e,r:c+Vector((r*math.sin(a)*math.cos(e),-r*math.cos(a)*math.cos(e),r*math.sin(e))); T=lambda t,q:(math.copysign(abs(math.cos(q))**.55,math.cos(q))*1.02*t,.04+math.copysign(abs(math.sin(q))**.55,math.sin(q))*.52*t)
        k=K('visor'); k.set((.012,.020,.030),.05,.4); Q=np.linspace(0,math.tau,37)
        for i in range(36):
            for j in range(6): a,b,t,u=Q[i],Q[i+1],j/6,(j+1)/6; W=[P(*T(t,a),.1935),P(*T(u,a),.1935),P(*T(u,b),.1935),P(*T(t,b),.1935)]; k.poly([tuple(w) for w in (W if j else W[:3])],away=tuple(c),smooth=True)
        k.set((.035,.040,.046),.5,.3); L=[tuple(P(*T(1,q),.192)) for q in Q]; k.tube(L+L[1:2],.011,6); k.set((.30,.32,.35),.4,.6); k.lathe([(.125,0),(.155,0),(.160,.012),(.155,.030),(.125,.034)],0,0,1.325,seg=32)
        k.set(acc,.55)
        for x in(-1,1): k.lathe([(0,0),(.074,0),(.079,.006),(.079,.034),(.074,.040),(0,.040)],x*.300,0,.965,seg=20); k.lathe([(0,0),(.101,0),(.106,.006),(.106,.044),(.101,.050),(0,.050)],x*.140,0,.44,seg=22)
        k.set((.035,.040,.046),.6)
        with K._P(k,Matrix.Translation((0,0,.80))@Matrix.Diagonal((1.0,.80,1,1))): k.lathe([(.20,0),(.215,.006),(.215,.046),(.20,.052)],seg=36)
        k.set((.62,.63,.65),.3,.9); k.box(0,-.178,.802,.07,.014,.048,.005); [k.tube([(x*.10,.20,1.24),(x*.17,.10,1.33),(x*.10,-.02,1.345)],.014,8) for x in(-1,1)]
        A.append(k.build()); rk_materials(); finish(id,A,size=1024,shelf=512,ao=.55,ao_dist=.12,view=(-.7,-1.5,.35),boost=C0)
    return f
def put(A,x,y,deg=0,k=1,z=0): lo,hi=bounds(A); c=(lo+hi)/2; move(A,Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(deg),4,'Z')@Matrix.Scale(k,4)@Matrix.Translation((-c.x,-c.y,-lo.z))); return A
def transport_():
    """the civil transport, given the windows, hatches, lamps and nozzles its plain blocks were missing"""
    A=bring('syltransport',0); bevel([o for o in A if 'cabin' in o.name],.55,3); bevel([o for o in A if any(t in o.name for t in('wing','keel','ramp'))],.12,2); gl=mat('glass',(.012,.018,.026),.06,.3); A=[o for o in A if 'window' not in o.name and 'nose-band' not in o.name]; k=K('tx'); G=lambda:k.set((.012,.018,.026),.06,.3); W=lambda:k.set((.70,.72,.74),.4,.2); D=lambda:k.set((.035,.040,.048),.5,.3); R=lambda:k.set((.60,.05,.035),.4)
    for s in(-1,1):
        x=s*3.755
        for i in range(9): G(); k.box(x,-6.9+i*1.38,.25,.05,.98,.86,.02); W(); [k.box(x,-6.9+i*1.38,z,.07,1.12,.07,.01) for z in(.18,1.11)]; [k.box(x,-6.9+i*1.38+q*.53,.18,.07,.07,1.0,.01) for q in(-1,1)]
        R(); k.box(x,0,-.55,.05,18.4,.22,.01); W(); k.box(x,0,-.80,.05,18.4,.10,.01); D(); k.box(x,7.6,-.9,.06,1.6,2.0,.02); W(); k.box(s*3.79,7.0,.05,.03,.10,.45,.01)
        A.append(lit(lambda q:q.box(s*7.56,2.0,-.36,.05,.5,.12,.01),mat('nav%d'%s,(.10,.80,.30) if s>0 else (.80,.05,.04),.3,0,.8)))
        D(); k.lathe([(.55,0),(.92,0),(1.04,.10),(1.04,.35),(.90,.55),(.80,.55),(.62,.18)],s*4.70,7.65,-.70,seg=28,axis='y'); A.append(lit(lambda q:q.lathe([(0,.10),(.60,.10)],s*4.70,7.65,-.70,seg=24,axis='y'),mat('jet',(.25,.62,1.0),.4,0,.8)))
        W(); k.lathe([(0,0),(.70,0),(.92,.22),(1.0,.5)],s*4.70,4.55,-.70,seg=28,axis='y')
        k.set((.12,.21,.26),.45,.2); k.poly([(s*2.9,6.4,1.58),(s*2.9,9.8,1.58),(s*3.5,10.4,3.5),(s*3.5,8.7,3.5)],away=(0,8,2)); k.poly([(s*3.08,6.4,1.58),(s*3.08,9.8,1.58),(s*3.6,10.4,3.5),(s*3.6,8.7,3.5)],toward=(s*50,8,2)); [k.beam(a,b,.20,.10) for a,b in(((s*2.99,6.4,1.55),(s*3.55,8.7,3.5)),((s*2.99,9.8,1.55),(s*3.55,10.4,3.5)),((s*3.55,8.65,3.5),(s*3.55,10.45,3.5)))]
        D(); [k.box(s*2.4,y,-2.62,.55,1.5,.16,.04) for y in(-6.2,6.0)]; W(); [k.cyl((s*2.4,y,-2.5),(s*2.1,y,-1.5),.13,seg=10) for y in(-6.2,6.0)]
    G(); k.box(0,-9.98,.10,5.6,.10,1.05,.03); W(); [k.box(x,-10.02,.10,.09,.07,1.05,.01) for x in(-1.4,0,1.4)]; [k.box(0,-10.02,z,5.75,.08,.09,.01) for z in(.03,1.13)]; R(); k.box(0,-9.98,-.42,6.2,.08,.22,.01); A.append(lit(lambda q:[q.box(s*2.6,-10.0,-.95,.65,.08,.25,.02) for s in(-1,1)],mat('head',(1,.95,.85),.3,0,.8)))
    D(); [k.box(0,y,1.585,2.6,1.5,.07,.02) for y in(-4.5,0,4.5)]; W(); [k.box(0,y,1.60,7.0,.05,.02) for y in(-7,-2.2,2.2,6.6)]; k.lathe([(0,0),(.55,0),(.55,.18),(.35,.34),(0,.38)],0,-7.8,1.6,seg=20); k.cyl((1.4,-7.4,1.55),(1.4,-7.2,3.1),.035,seg=6)
    A.append(k.build()); rk_materials(); w=mat('sylw',(.88,.90,.92),.5)
    for s,f in((-1,'-y'),(1,'+y')): M=Matrix.Rotation(math.pi/2*s,4,'Z') ; M=Matrix.Translation((s*3.765,2.0,-1.18))@Matrix.Rotation(math.pi/2*s,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'); A.append(hide_dot(words('CIVIL TRANSPORT',.52,M,w,'letters',res=1)))
    return A
def transport(id):
    A=transport_(); A=cull(A,keep=('letters',)); size_to(A,1/9); S=post(A,'CIVIL TRANSPORT','SPACE YOU LAND  1:9',.55,.30); finish(id,A+S,size=1024,shelf=512,ao=.55,ao_dist=.12,view=(-1.1,-1.4,.55),boost=C0)
def outpost(id):
    """the whole small settlement on a board, everything at one twenty-fifth"""
    B=[]; add=lambda A:B.extend(A); r=random.Random(12)
    add(put(bring('sylhall',0),-19,7,0)); add(put(hut(),-4,9.5,0)); add(put(hut(),5,9.5,0)); add(put(bring('syltower',0),14.5,9,0)); add(put(bring('syltank',0),-20.5,-7.5,0)); add(put(bring('syltank',0),-13.2,-7.5,0)); add(put(bring('sylmast',0),23.5,9.5,0)); add(put(bring('syldish',0),23.5,1.5,30)); P=bring('sylpad',0); put(P,14.5,-8.8,0,.34); add(P); T=transport_(); T=cull(T,rays=24,keep=('letters',)); T=lean(T,2600); T=[o for o in T if o.name!='letters' and not o.name.startswith('letters')]; put(T,14.5,-8.8,200,.62,.55); add(T)
    for x,y,d in((-6.5,-3.6,0),(-6.2,-6.6,4),(-1.2,-5.0,90)): add(put(bring('sylcontainer',0),x,y,d))
    for i in range(3): add(put(bring('sylsolar',0),-5.5+i*4.9,-11.2,0))
    add(put(bring('sylcanopy',0),-12.2,1.2,90,.85)); add(put(bring('sylbanner',0),.6,2.6)); add(put(bring('sylbanner',0),-9.6,-1.6))
    for n,x,y,k in(('syltree',-26.3,12.3,.62),('sylpine',-26.2,3.2,.7),('sylpine',-27,-2.8,.55),('syltree',9.7,14,.45),('sylpine',-11.6,13.6,.6),('syltree',26.8,-12.4,.5),('sylpine',1.0,14.2,.5),('sylrock',26.2,-3.6,.35),('sylrock',-26.8,-12.8,.4),('sylcrystal',3.6,-14,.35)): add(put(bring(n,0),x,y,r.randint(0,300),k,-.15))
    k=K('ground'); k.set((.30,.27,.22),.9); k.box(0,0,-.62,58,34,.60,.12); k.set((.21,.205,.195),.85)
    for x,y,w,d in((0,3.0,55,2.6),(-9.4,-4,2.4,14),(5.2,-6,2.4,16),(14.5,1,2.4,5)): k.box(x,y,-.05,w,d,.09,.02)
    k.set((.62,.56,.30),.8); [k.box(-26+i*3.1,3.0,.035,1.3,.12,.02) for i in range(18)]
    B.append(k.build()); rk_materials(); size_to(B,1/25); S=onboard(B,'SPACE YOU LAND','THE OUTPOST  1:25',pad=.05); finish(id,B+S,size=2048,shelf=1024,ao=.6,ao_dist=.06,view=(-.7,-1.3,.8),boost={**C0,'ground':.5},uv_angle=60)
def one(src,k=1,edge=0,base=None,prep=None,size=1024,shelf=512,view=(-.9,-1.4,.5),sink=0):
    def f(id):
        A=bring(src,0) if isinstance(src,str) else src()
        if edge: bevel([o for o in A if tris(o)<=60],edge,2)
        if prep: A=prep(A) or A
        size_to(A,k)
        if sink: lo,_=bounds(A); A=cut_below(A,lo.z+sink)
        finish(id,A,size=size,shelf=shelf,ao=.55,ao_dist=.25*max(k,.3),view=view,boost=C0)
    return f
def boxed(A):
    k=K('cx'); k.set((.10,.115,.125),.5,.5)
    for x in(-2.06,2.06):
        for y in(-1.06,1.06): k.box(x,y,.0,.14,.14,2.60,.015)
        for z in(.22,2.46): k.box(x,0,z,.12,2.0,.12,.012)
    for y in(-1.075,1.075):
        for z in(.22,2.46): k.box(0,y,z,4.0,.10,.12,.012)
    k.set((.45,.14,.045),.6); [k.box(-1.75+i*.25,s*1.10,.36,.12,.035,2.08,.01) for i in range(15) for s in(-1,1)]; k.set((.62,.63,.65),.3,.9); [k.cyl((2.13,y,.35),(2.13,y,2.45),.022,seg=8) for y in(-.62,-.22,.22,.62)]; k.set((.10,.115,.125),.5,.5); k.box(2.115,0,.34,.03,.03,2.12); [k.box(2.15,y,1.10,.03,.26,.04,.005) for y in(-.42,.42)]
    A.append(k.build()); rk_materials(); w=mat('w',(.90,.90,.88),.5); k2=K('plate'); k2.set((.10,.115,.125),.5,.3); k2.box(0,-1.125,1.05,1.9,.03,.62,.01); A.append(k2.build()); rk_materials(); A.append(hide_dot(words('OUTPOST 7',.30,side(0,-1.1415,1.42,'-y'),w))); A.append(hide_dot(words('SPACE YOU LAND',.13,side(0,-1.1415,1.17,'-y'),w,res=1))); return A
def canopy(A):
    k=K('cn'); k.tex('plank',(.50,.38,.27)); k.box(0,0,.70,2.6,.95,.05,.01); [k.box(0,s*.95,.42,2.6,.34,.045,.01) for s in(-1,1)]; k.set((.12,.16,.19),.5,.4); [k.beam((x,-.95,.02),(x,.95,.02),.05,.05) or k.beam((x,-.95,0),(x,-.95,.42),.05,.05) or k.beam((x,.95,0),(x,.95,.42),.05,.05) or k.beam((x,0,0),(x,0,.70),.07,.07) for x in(-1,1)]
    A.append(k.build()); rk_materials(); return A
def dish(A):
    bowl=next(o for o in A if o.name.startswith('part_1')); feed=next(o for o in A if o.name.startswith('part_2')); d=Vector((0,.77,.64)).normalized(); W=[<email> for v in bowl.data.vertices]; m=max(w.dot(d) for w in W); rim=[w for w in W if w.dot(d)>m-.12]; tip=max((<email> for v in feed.data.vertices),key=lambda w:w.dot(d)); c=sum(rim,Vector())/len(rim); e=Vector((1,0,0)); g=d.cross(e); k=K('feed'); k.set((.30,.33,.36),.45,.5)
    for a in(math.pi/2,math.pi/2+math.tau/3,math.pi/2-math.tau/3): u=e*math.cos(a)+g*math.sin(a); r=max(rim,key=lambda w:(w-c).normalized().dot(u)); k.cyl(tuple(c+(r-c)*.93),tuple(tip),.028,.022,seg=8)
    k.set((.60,.05,.035),.45); k.cyl(tuple(tip-d*.02),tuple(tip+d*.22),.13,.10,seg=16); A.append(k.build()); rk_materials(); [soft(o,40) for o in(bowl,)]; spin_(A,180); lo,hi=bounds(A); k=K('dx'); k.set((.30,.33,.36),.5,.3); k.lathe([(0,0),(.95,0),(1.0,.03),(1.0,.12),(.92,.16),(0,.16)],seg=36); k.set((.62,.63,.65),.3,.9); [k.cyl((.84*math.cos(a),.84*math.sin(a),.16),(.84*math.cos(a),.84*math.sin(a),.20),.035,seg=6) for a in np.linspace(0,math.tau,9)[:8]]; k.set((.12,.14,.16),.5,.3); k.box(.0,.62,.16,.5,.34,.62,.02); shift(A,0,0,.10); A.append(k.build()); rk_materials(); return A
def shards(low,high,glow=0,seed=3,scale=1,base=None):
    def f():
        k=K('ice'); r=random.Random(seed)
        for x,y,h,w,t in((0,0,2.3,.42,(0,.02)),(-.46,-.12,1.5,.30,(-.22,-.05)),(.44,-.10,1.7,.32,(.24,-.04)),(.12,.42,1.3,.30,(.05,.22)),(-.28,.36,1.0,.24,(-.2,.2)),(.20,-.44,.85,.22,(.08,-.24)),(-.72,.16,.65,.18,(-.3,.05)),(.76,.22,.70,.18,(.28,.1))):
            n=6; a0=r.uniform(0,1); ring=lambda z,s:[(x+t[0]*z+w*s*(1+.12*math.sin(i*2.3+x*9))*math.cos(a0+i*math.tau/n),y+t[1]*z+w*s*(1+.12*math.cos(i*1.7+y*7))*math.sin(a0+i*math.tau/n),z) for i in range(n)]; R=[ring(0,1.05),ring(h*.35,.86),ring(h*.72,.52)]; tip=(x+t[0]*h,y+t[1]*h,h)
            for j in range(2):
                for i in range(n): q=r.uniform(.78,1.0); m=[a+(b-a)*(.18 if j==0 else .5) for a,b in zip(low,high)]; k.set(tuple(c*q for c in m),.10); k.poly([R[j][i],R[j][(i+1)%n],R[j+1][(i+1)%n],R[j+1][i]],away=(x+t[0]*h*.4,y+t[1]*h*.4,h*.35))
            for i in range(n): q=r.uniform(.88,1.05); k.set(tuple(min(1,c*q) for c in high),.08); k.poly([R[2][i],R[2][(i+1)%n],tip],away=(x+t[0]*h*.6,y+t[1]*h*.6,h*.6))
        if base: rocks(k,r,*base)
        else: k.set((.80,.86,.90),.7); k.lathe([(0,.16),(.55,.13),(.95,.07),(1.18,.0),(0,0)],seg=14,smooth=False)
        o=k.build(smooth=False,merge=False); rk_materials(); scale!=1 and move([o],Matrix.Scale(scale,4)); return [o]
    return f
def rocks(k,r,col,R=1.05,h=.42,n=11):
    """a ring of broken stones and a low mound the crystals grow out of"""
    k.set(col,.85); k.lathe([(0,h*.75),(.45,h*.70),(.80,h*.40),(1.10,.0),(0,0)],seg=13,smooth=False)
    for i in range(n): stone(k,r,col,R*math.cos(i/n*math.tau)*r.uniform(.80,1.05),R*math.sin(i/n*math.tau)*r.uniform(.80,1.05),r.uniform(.18,.34))
def stone(k,r,col,x,y,w):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=w); q=r.uniform(.75,1.15); k.set(tuple(c*q for c in col),.85); a=r.uniform(0,6)
    for v in bm.verts: g=r.uniform(.80,1.15); v.co=Vector((v.co.x*g*1.15,v.co.y*g,max(-w*.25,v.co.z*g*.8)))
    R3=Matrix.Rotation(a,3,'Z'); [k.poly([tuple(<email>+Vector((x,y,w*.25))) for v in f.verts],away=(x,y,w*.25)) for f in bm.faces]; bm.free()
def vent():
    """a steam vent: a broken cone with a crater, heat glowing in the throat and down the cracks"""
    r=random.Random(8); n=18; k=K('cone'); prof=((1.45,0),(1.16,.16),(.82,.40),(.52,.72),(.36,.92),(.25,.84),(.20,.62)); R=[]; A0=[i/n*math.tau+r.uniform(-.07,.07) for i in range(n)]; cr=(1,5,8,12,15); gl=K('hot')
    for j,(rad,z) in enumerate(prof): R.append([(rad*(1+r.uniform(-.09,.09))*math.cos(a),rad*(1+r.uniform(-.09,.09))*math.sin(a),z+(0 if j in(0,6) else r.uniform(-.035,.05))) for a in A0])
    gl.set((1,1,1))
    for j in range(len(prof)-1):
        for i in range(n):
            q=r.uniform(.75,1.15); base=(.070,.052,.044) if j<4 else (.10,.045,.028); P=[R[j][i],R[j][(i+1)%n],R[j+1][(i+1)%n],R[j+1][i]]; k.set(tuple(c*q for c in base),.88); k.poly(P,away=(0,0,-.6) if j<4 else None,toward=None if j<4 else (0,0,9))
    k.set((.055,.045,.040),.9)
    o=k.build(smooth=False,merge=False); k2=K('st'); [stone(k2,r,(.085,.066,.056),1.35*math.cos(a)*q,1.35*math.sin(a)*q,w) for a,q,w in((.3,1.05,.17),(1.2,1.0,.12),(2.3,1.08,.20),(3.6,.98,.13),(4.5,1.05,.16),(5.1,1.12,.10),(5.6,1.0,.14))]; o2=k2.build(smooth=False,merge=False); rk_materials()
    for i in cr:   # the glowing cracks follow the edges of the stone plates
        for j in range(0 if i%2 else 1,4):
            a,b=Vector(R[j][i]),Vector(R[j+1][i]); w0,w1=(.010+.014*j,.010+.014*(j+1)); t=(b-a).cross(Vector((a.x,a.y,.6))).normalized(); up=Vector((a.x,a.y,.9)).normalized()*.012; gl.poly([tuple(a-t*w0+up),tuple(a+t*w0+up),tuple(b+t*w1+up),tuple(b-t*w1+up)],toward=(a.x*9,a.y*9,6))
    gl.lathe([(0,.68),(.215,.68)],seg=18); g=gl.build(); g.data.materials.clear(); g.data.materials.append(mat('lava',(1.0,.20,.02),.5,0,1.0)); return [o,o2,g]
def banner(id):
    """the settlement's flag, given a planet and the game's name"""
    W,H,Z=2.1,1.25,3.75; wy=lambda x,z:math.sin(x/W*6.2+z*.9)*.10*(x/W)**.7; me=bpy.data.meshes.new('cloth'); nx,ny=28,8; V=[(.05+W*i/nx,wy(W*i/nx,H*j/ny),Z+H*j/ny-.05*(i/nx)**2) for j in range(ny+1) for i in range(nx+1)]; F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]; F+=[tuple(reversed(f)) for f in F]; V2=[(x,y+.003,z) for x,y,z in V]; me.from_pydata(V+V2,[],F[:nx*ny]+[tuple(a+len(V) for a in f) for f in F[nx*ny:]]); me.materials.append(mat('cloth',(.56,.035,.030),.8)); c=bpy.data.objects.new('cloth',me); bpy.context.scene.collection.objects.link(c); me.uv_layers.new(name='uv'); soft(c,60); w=mat('white',(.90,.89,.85),.75); T=[]
    def lay(o,s):
        for v in o.data.vertices: x=v.co.x if s<0 else W-v.co.x; z=v.co.y; v.co=(.05+x,wy(x,z)+s*(.010 if s<0 else .013),Z+z-.05*(x/W)**2)
        return o
    for s in(-1,1):
        x0=.42 if s<0 else .50; T+=[lay(hide_dot(words(t,sz,Matrix.Translation((x0+.92,y,0)),w)),s) for t,sz,y in(('SPACE',.34,.80),('YOU LAND',.27,.44))]; k=K('planet'); k.set((.90,.89,.85),.75); q=[(x0+.02+.20*math.cos(a),H/2+.20*math.sin(a),0) for a in np.linspace(0,math.tau,29)[:-1]]; k.poly(q,toward=(x0,H/2,9)); E=lambda a,r:(x0+.02+r*math.cos(a)*math.cos(.35)-r*.28*math.sin(a)*math.sin(.35),H/2+r*math.cos(a)*math.sin(.35)+r*.28*math.sin(a)*math.cos(.35),.001); A=np.linspace(-math.pi*1.16,math.pi*.16,25); [k.poly([E(a,.29),E(a,.335),E(b,.335),E(b,.29)],toward=(x0,H/2,9)) for a,b in zip(A,A[1:])]; o=k.build(); rk_materials(); T.append(lay(o,s))
    k=K('pole'); k.set((.30,.34,.37),.35,.7); k.cyl((0,0,.04),(0,0,5.12),.055,.040,seg=20); k.set((.055,.058,.066),.42,.5); k.lathe([(0,0),(.42,0),(.43,.012),(.42,.04),(.10,.07),(.085,.22),(0,.22)],seg=40); k.set((.80,.58,.22),.26,1); k.lathe([(0,0),(.05,.02),(.062,.06),(.05,.10),(0,.12)],0,0,5.11,seg=16); k.set((.62,.63,.65),.3,.9); [k.lathe([(.045,0),(.058,.0),(.058,.05),(.045,.05)],0,0,z,seg=16) for z in(3.80,4.36,4.92)]; o=k.build(); rk_materials(); finish(id,[c,o]+T,size=1024,shelf=512,ao=.4,ao_dist=.15,view=(-.45,-1.6,.15),boost={'letters':0,'cloth':1.0})
def rock_():
    r=random.Random(21); k=K('rock'); [stone(k,r,(.25,.185,.135),x,y,w) for x,y,w in((0,0,.86),(.92,-.38,.44),(-.86,.22,.40),(.36,.86,.36),(-.42,-.92,.24),(.55,-.95,.16),(-1.15,-.25,.17))]; o=k.build(smooth=False,merge=False); rk_materials(); return [o]
def pine_():
    r=random.Random(4); k=K('pine'); k.set((.115,.075,.045),.9); k.lathe([(0,0),(.21,0),(.15,.12),(.12,.7),(.05,2.9)],seg=9,smooth=False); T=[(1.18,.48,.62),(.98,.98,.60),(.78,1.46,.58),(.57,1.92,.56),(.36,2.36,.82)]
    for t,(R,z,h) in enumerate(T):
        n=18-t*2; a0=r.uniform(0,1); P=[]
        for i in range(n): q=R*(1.0 if i%2 else .70)*r.uniform(.92,1.06); a=a0+i/n*math.tau; P.append((q*math.cos(a),q*math.sin(a),z-(.17 if i%2 else .02)*R+r.uniform(-.03,.03)))
        mid=[(.42*R*math.cos(a0+i/n*math.tau),.42*R*math.sin(a0+i/n*math.tau),z+h*.42) for i in range(n)]; top=(0,0,z+h*1.12)
        for i in range(n):
            j=(i+1)%n; q=r.uniform(.74,1.12)*(1+.06*t); k.set((.030*q,.205*q,.145*q),.85); k.poly([P[i],P[j],mid[j],mid[i]],away=(0,0,z-1)); q*=1.12; k.set((.030*q,.205*q,.145*q),.85); k.poly([mid[i],mid[j],top],away=(0,0,z-1)); k.set((.012,.085,.065),.9); k.poly([P[i],P[j],(0,0,z+h*.10)],toward=(0,0,-9))
    o=k.build(smooth=False,merge=False); rk_materials(); return [o]
def tree_():
    r=random.Random(9); k=K('tree'); k.set((.150,.105,.070),.9); k.cyl((0,0,0),(.05,.02,1.55),.19,.115,seg=9); k.lathe([(0,0),(.30,0),(.20,.14),(.17,.3)],seg=9,smooth=False); B=[(0,.0,2.75,.92),(-.62,.10,2.25,.62),(.66,-.12,2.35,.66),(.12,.58,2.30,.60),(-.08,-.60,2.18,.60),(.20,-.05,3.35,.58)]; [k.cyl((.05,.02,1.35),(x*.75,y*.75,z-.1),.085,.045,seg=7) for x,y,z,w in B[1:5]]
    for x,y,z,w in B:
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=w)
        for v in bm.verts: v.co=v.co*r.uniform(.88,1.10); v.co.z*=.86
        for f in bm.faces: c=f.calc_center_median(); q=r.uniform(.84,1.08)*(.80+.28*(c.z/w+.4)); k.set((.055*q,.420*q,.270*q),.85); k.poly([tuple(v.co+Vector((x,y,z))) for v in f.verts],away=(x,y,z))
        bm.free()
    o=k.build(smooth=False,merge=False); rk_materials(); return [o]
if __name__=='__main__': run({
 'rocket-full':model('rocketfull',1/16,'HEARTBEAT','THREE STAGES  1:16',gap=.0,view=(-.8,-1.6,.25)),
 'rocket-stage':model('stage',1/6,'BIG STAGE','TANK, ENGINE, FINS  1:6',gap=.10),
 'rocket-lander':model('rocketlegs',1/4,'LANDER','CAPSULE ON FOUR LEGS  1:4'),
 'rocket-capsule':capsule,'rocket-sat-relay':sat('satrelay','RELAY','SATELLITE  1:4'),'rocket-sat-weather':sat('satweather','WEATHER','SATELLITE  1:4'),'rocket-sat-telescope':sat('sattelescope','TELESCOPE','SATELLITE  1:4'),
 'rocket-station':station,'rocket-module-set':modules,'rocket-flag':flag,
 'syl-astronaut':astro('sylastro'),'syl-astronaut-blue':astro('sylastro2'),'syl-civil-transport':transport,'syl-outpost':outpost,
 'syl-container':one('sylcontainer',prep=boxed,view=(1.1,-1.3,.5)),'syl-canopy':one('sylcanopy',prep=canopy),'syl-dish':one('syldish',prep=dish),'syl-banner':banner,
 'syl-crystals':one(shards((.13,.045,.34),(.46,.26,.92),scale=.8,seed=5,base=((.085,.080,.095),)),1,size=512,shelf=256),'syl-ice-spire':one(shards((.48,.74,.86),(.66,.86,.94)),1,size=512,shelf=256),'syl-steam-vent':one(vent,1,size=512,shelf=256),'syl-tree':one(tree_,1,size=512,shelf=256),'syl-pine':one(pine_,1,size=512,shelf=256),'syl-rock':one(rock_,1,size=512,shelf=256)})
