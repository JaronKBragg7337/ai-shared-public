# Parkworks: the fountain, the planter in bloom, the shade tree
from f_atlas import *
def fountain(id):
    s=M_('st'); t=s.pic(RT+'concrete.webp',.42); w=s.ramp(s.noise(3.2,7,rough=.72),.50,.74,0,.6); c=s.mix(1,t,(2.05,1.90,1.65),'MULTIPLY'); s.put(s.mix(1,c,s.mix(w,(1,1,1),(.62,.66,.52)),'MULTIPLY'),.86,0,bump=s.noise(40,5),h=.002)
    s=M_('bz'); z=s.n('SeparateXYZ',{0:s.n('NewGeometry').outputs['Normal']}).outputs[2]; v=s.math('MULTIPLY',s.ramp(s.noise(4.5,7,s.pos((1,1,.35)),.7),.44,.66,0,.9),s.ramp(z,-.8,.6,.45,1)); c=s.mix(v,s.mix(1,(.40,.225,.085),s.ramp(s.noise(16,5),.3,.7,.7,1.25),'MULTIPLY'),(.17,.36,.29)); s.put(c,s.math('ADD',.34,s.math('MULTIPLY',v,.45)),s.math('SUBTRACT',.75,s.math('MULTIPLY',v,.7)))
    s=M_('water'); a=s.noise(7,3); r_=s.n('VectorMath',{0:s.pos((1,1,0))},operation='LENGTH').outputs['Value']; rp=s.math('SINE',s.math('ADD',s.math('MULTIPLY',r_,26),s.math('MULTIPLY',a,9))); c=s.mix(s.ramp(s.math('ADD',s.math('MULTIPLY',rp,.5),s.math('MULTIPLY',a,1.0)),.1,1.0),(.055,.20,.235),(.24,.50,.54)); s.put(c,.06,0,bump=s.math('ADD',s.math('MULTIPLY',rp,.5),a),h=.02)
    s=M_('fall'); x=s.n('SeparateXYZ',{0:s.pos()}).outputs; an=s.math('ARCTAN2',x[1],x[0]); st=s.noise(1,4,s.n('CombineXYZ',{0:s.math('MULTIPLY',an,22),1:s.math('MULTIPLY',x[2],2.2),2:0}).outputs[0],.6); s.put(s.mix(s.ramp(st,.34,.66),(.30,.56,.62),(.92,.97,.98)),.12,0,bump=st,h=.012); M_('foam').put((.90,.95,.96),.3,0); M_('spray').put((.74,.88,.92),.08,0)
    L=lambda m,p,seg=48,**k:O(m,lambda q:q.lathe(p,seg=seg),**k)
    o=[L('st',[(2.42,0),(2.42,.10),(2.38,.14),(2.26,.14),(2.24,.17),(2.15,.22),(2.13,.27),(2.13,.44),(2.16,.48),(2.26,.50),(2.34,.54),(2.36,.60),(2.33,.66),(2.24,.69),(2.06,.69),(2.0,.66),(1.98,.60),(1.98,.30)],56),L('water',[(0,.575),(.7,.575),(1.4,.575),(1.99,.575)],40)]
    # sixteen raised panels round the wall
    for i in range(16):
        a=(i+.5)/16*360; b=O('st',lambda k:k.box(0,-2.145,.235,.56,.05,.20,.018),0,smooth=0); move(b,Rz(a)); o.append(b)
    o.append(L('st',[(.74,.30),(.74,.66),(.70,.72),(.60,.76),(.56,.84),(.50,.92),(.46,1.06),(.48,1.12),(.56,1.16),(.56,1.22),(.46,1.25)],8,smooth=20))
    # fluted bronze bowls
    def bowl(R,z,h,n,seg):
        P=[(.16*R+.10,0),(.42*R,.06*h),(.66*R,.26*h),(.86*R,.60*h),(.965*R,.90*h),(1.0*R,1.0*h),(1.045*R,1.02*h),(1.06*R,1.06*h),(1.04*R,1.11*h),(.985*R,1.10*h),(.93*R,.98*h)]; V_=[];F=[]
        for j,(r0,y) in enumerate(P):
            am=.05*R*(math.sin(math.pi*min(1,j/5.5))**1 if j<6 else 0)
            for i in range(seg): t=i/seg*math.tau; q=r0-am*(1-abs(math.cos(t*n/2))**.7); V_.append((q*math.cos(t),q*math.sin(t),z+y))
        for j in range(len(P)-1):
            for i in range(seg): F.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
        me=bpy.data.meshes.new('bowl'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials['bz']); [setattr(p,'use_smooth',True) for p in me.polygons]; q=bpy.data.objects.new('bowl',me); bpy.context.scene.collection.objects.link(q); return q
    o+=[bowl(1.24,1.22,.44,16,64),L('water',[(0,1.655),(1.17,1.655)],32),L('bz',[(.30,1.60),(.30,1.70),(.24,1.74),(.17,1.86),(.15,2.05),(.20,2.14),(.23,2.20),(.20,2.27),(.13,2.36),(.14,2.52),(.22,2.60),(.24,2.64)],18),bowl(.66,2.58,.28,12,48),L('water',[(0,2.855),(.62,2.855)],24),L('bz',[(.16,2.84),(.15,2.90),(.08,2.95),(.07,3.02),(.12,3.08),(.12,3.14),(.05,3.20),(.035,3.26)],14)]
    # water: a tall jet that breaks and falls, thin curtains off each rim, small jets from the wall
    r=random.Random(8); o.append(tube('spray',[(0,0,3.24),(0,0,3.6),(.01,0,3.92),(0,.01,4.02)],[.034,.040,.055,.020],8,3))
    for i in range(10):
        a=i/10*math.tau; c,s_=math.cos(a),math.sin(a); R=r.uniform(.26,.40); o.append(tube('spray',[(0,0,3.86+r.uniform(-.05,.06)),(c*R*.45,s_*R*.45,3.92+r.uniform(-.04,.05)),(c*R*.85,s_*R*.85,3.52),(c*R,s_*R,2.90)],[.026,.022,.015,.007],5,3))
    def curtain(R,z0,z1,n,sp):
        for i in range(n):
            a=(i+r.uniform(-.2,.2))/n*math.tau; w=r.uniform(.10,.20)*R**.5; ps=[];ss=[]
            for t in(0,.12,.35,.7,1): q=R*1.045+sp*math.sqrt(max(0,t))*.9; ps.append((q*math.cos(a),q*math.sin(a),z0+.012-(z0-z1)*t**1.35)); ss.append((-math.sin(a),math.cos(a),0))
            o.append(strip('fall',ps,ss,[w,w*1.0,w*.8,w*.55,w*.42],.010,2))
    curtain(.66,2.88,1.67,14,.26); curtain(1.24,1.69,.585,24,.34)
    for i in range(6):
        a=(i+.5)/6*math.tau; c,s_=math.cos(a),math.sin(a); o.append(O('bz',lambda k:k.lathe([(.07,.56),(.06,.64),(.035,.68),(.03,.76),(0,.77)],1.82*c,1.82*s_,0,8))); o.append(tube('spray',[(q*c,q*s_,z) for q,z in((1.80,.76),(1.66,1.16),(1.45,1.32),(1.22,1.12),(1.06,.58))],[.016,.021,.025,.028,.034],6,4))
    # foam where the water lands
    for i in range(90):
        g=i%3; R,z=((1.60,.58),(1.06+.05*r.random(),.58),(.95,1.66))[g]; a=(i//3)/30*math.tau+r.uniform(-.1,.1); q=R+r.uniform(-.06,.06); k=r.uniform(.022,.05)*(1 if g!=1 else (1.3 if i%5==0 else .4)); o.append(ball('foam',(q*math.cos(a),q*math.sin(a),z),(k*1.4,k*1.4,k*.35),6,4))
    print('NOTE fountain',sum(tris(q) for q in o)); finish(id,o,size=2048,shelf=768,q=70,view=(-.7,-1.5,.42),ao_dist=.35,ao=.5,cs=8)
class Mesh_:
    """polygons that point into the shared sheet, with their own normals"""
    def __init__(s): s.V=[];s.F=[];s.U=[];s.N=[]
    def poly(s,P,uv,n=None):
        q=[Vector(p) for p in P]; a=sum(((q[j]-q[0]).cross(q[j+1]-q[0]) for j in range(1,len(q)-1)),Vector())
        if n is None: n=[tuple(a.normalized())]*len(P) if a.length>1e-12 else [(0,0,1)]*len(P)
        elif a.dot(sum((Vector(x) for x in n),Vector()))<0: q,uv,n=q[::-1],list(uv)[::-1],list(n)[::-1]
        i=len(s.V); s.V+=[tuple(p) for p in q]; s.F.append(tuple(range(i,i+len(q)))); s.U+=list(uv); s.N+=[tuple(x) for x in n]
    def add(s,o,uvf):
        """a normal object: uvf(material name, corner position, face normal) -> uv in the sheet"""
        me=o.data; M=o.matrix_world; cn=[tuple(c.vector) for c in me.corner_normals]
        for p in me.polygons: m=me.materials[p.material_index].name; i=len(s.V); s.V+=[tuple(<email>[v].co) for v in p.vertices]; s.F.append(tuple(range(i,i+len(p.vertices)))); s.U+=[uvf(m,me.vertices[v].co,p.normal) for v in p.vertices]; s.N+=[cn[l] for l in p.loop_indices]
        bpy.data.objects.remove(o)
    def build(s,name):
        me=bpy.data.meshes.new(name); me.from_pydata(s.V,[],s.F); l=me.uv_layers.new(name='UVMap'); [setattr(p,'use_smooth',True) for p in me.polygons]
        for p in me.polygons:
            for li,v in zip(p.loop_indices,p.vertices): l.data[li].uv=s.U[v]
        N=[s.N[me.loops[i].vertex_index] for i in range(len(me.loops))]; me.normals_split_custom_set(N); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); weldn=0; return o
def card(m,at,d,n,L,W,half,bend=.15,nr=None):
    """a leaf spray: from 'at' along d, lying across n, two quads long and two wide with a soft droop"""
    d=Vector(d).normalized(); sd=d.cross(Vector(n)).normalized(); up=sd.cross(d); x0=.5*half
    for a,b in((0,.5),(.5,1)):
        for s0,s1 in((-1,0),(0,1)):
            Q=[]
            for s_,t in((s0,a),(s1,a),(s1,b),(s0,b)): Q.append((Vector(at)+d*L*t+sd*s_*W/2-up*(bend*L*t*t+.12*W*abs(s_)),(x0+.25+.235*s_,.012+.975*t)))
            m.poly([q[0] for q in Q],[leafuv(*q[1]) for q in Q],[nr(q[0]) if nr else tuple(up) for q in Q])
def bark(m,p,nv):       # wrap round, the little bark square on the sheet
    a=math.atan2(p.y,p.x)/math.tau+.5; return (.006+.176*abs(((a*2)%1)*2-1),.006+.176*abs(((p.z*.55)%1)*2-1))
def shade(id):
    SW={'soil':((62,46,34),1,0,0),'iron':((46,48,50),.5,.7,0),'dark':((38,54,24),1,0,0)}; sheetpics('beech',SHEET,TMP+'/beech.png',RT+'bark.webp',json.dumps(SW),1.0); [M_(k).put((.2,.2,.2)) for k in('bark','soil','iron')]; r=random.Random(12); m=Mesh_()
    uvf=lambda n,p,nv:bark(m,p,nv) if n=='bark' else swuv(SW,n)
    m.add(O('soil',lambda k:k.lathe([(1.30,0),(1.27,.07),(1.0,.11),(.4,.17),(0,.18)],seg=20)),uvf); m.add(O('iron',lambda k:([k.lathe([(.70,z),(.735,z),(.735,z+.035),(.70,z+.035),(.70,z)],seg=20) for z in(.30,1.05)],[k.box(.717*math.cos(a),.717*math.sin(a),.05,.028,.028,1.12,0) for a in[i/14*math.tau for i in range(14)]]),smooth=30),uvf)
    m.add(tube('bark',[(0,0,.05),(.02,0,.30),(-.02,.03,1.1),(.03,.0,2.0),(0,.02,2.9),(.02,0,3.9)],[.36,.24,.20,.175,.13,.05],10,3),uvf); tips=[]
    for i in range(11):
        a=i*2.4; z=1.75+i*.17; L=1.55-.06*i; q=Vector((math.cos(a),math.sin(a),0)); e=q*L+Vector((0,0,z+.85+.03*i)); mid=q*L*.5+Vector((0,0,z+.55)); m.add(tube('bark',[(0,0,z),mid,e],[.085-.004*i,.05,.018],6,3),uvf); tips+=[mid.lerp(e,.3),mid.lerp(e,.75),e]
    c0=Vector((0,0,3.45)); rad=Vector((1.95,1.95,1.45)); lump=[Vector(q) for q in((-.95,-.05,3.45),(.8,-.12,3.6),(0,0,4.25),(-.25,.95,3.6),(.34,-.98,3.4),(-1.15,.62,3.05),(1.22,-.58,3.1),(.9,.9,3.3),(-.8,-.9,3.15))]
    nr=lambda p:tuple(((Vector(p)-c0)*Vector((1,1,1.15))+Vector((0,0,.9))).normalized())
    n=500
    for i in range(n):
        l=lump[i%len(lump)]; f=math.acos(1-2*((i//len(lump)+.5)/(n/len(lump)))); t=i*2.39996; q=Vector((math.sin(f)*math.cos(t),math.sin(f)*math.sin(t),math.cos(f))); 
        if q.z<-.75: continue
        p=l+Vector((q.x*.62,q.y*.62,q.z*.50)); ou=(p-c0).normalized(); d=(q*.8+ou*.5+Vector((r.gauss(0,.35),r.gauss(0,.35),-.12+r.gauss(0,.25)))).normalized(); s_=r.uniform(.62,.88); card(m,p-d*s_*.35,d,(ou+Vector((r.gauss(0,.3),r.gauss(0,.3),.45))),s_*1.12,s_*.74,i%2,.14,nr)
    for l in lump: m.add(ball('soil',l+Vector((0,0,-.05)),(.38,.38,.28),8,6),lambda n,p,nv:swuv(SW,'dark'))
    emit(id,m.build(id),'beech',shelf=768,view=(-.7,-1.5,.25),q=74)
def planter(id):
    SW={'soil':((58,42,30),1,0,0),'iron':((44,47,49),.45,.7,0),'brass':((196,150,74),.35,.8,0),'stone':((176,168,150),.9,0,0),'pink':((232,120,150),.7,0,.10),'pink2':((246,168,186),.7,0,.10),'cream':((250,232,184),.7,0,.10),'heart':((240,186,60),.7,0,.15),'stalk':((70,104,46),.9,0,0),'dark':((30,48,24),1,0,0)}; sheetpics('shrub',SHEET,TMP+'/shrub.png',RT+'plank.webp',json.dumps(SW),1.0); [M_(k).put((.2,.2,.2)) for k in(*SW,'wood')]; r=random.Random(3); m=Mesh_()
    def uvf(n,p,nv):
        if n!='wood': return swuv(SW,n)
        h=p.x if abs(nv.y)>.5 else p.y if abs(nv.x)>.5 else p.x; v=p.z if abs(nv.z)<.5 else p.y; return (.006+.176*min(1,max(0,(h+.8)/1.6)),.006+.176*min(1,max(0,(v-.05)/.75)))
    m.add(O('stone',lambda k:k.box(0,0,0,1.74,1.74,.08,.02),smooth=0),uvf)
    for i in range(4):
        W=[O('wood',lambda k:[k.box(0,-.70,.12+j*.145,1.32,.045,.135,.008) for j in range(4)],smooth=0),O('iron',lambda k:(k.box(-.70,-.70,.08,.09,.09,.66,.01),k.box(0,-.70,.70,1.44,.10,.045,.01)),smooth=0),O('brass',lambda k:(k.lathe([(.05,.74),(.055,.78),(.03,.81),(0,.82)],-.70,-.70,0,8),[k.cyl((x,-.735,z),(x,-.722,z),.012,seg=6) for x in(-.58,.58) for z in(.19,.335,.48,.625)]))]
        for o in W: move(o,Rz(90*i)); m.add(o,uvf)
    m.add(O('soil',lambda k:k.lathe([(.93,.64),(.5,.70),(0,.73)],seg=4),smooth=0),uvf) if 0 else m.add(O('soil',lambda k:k.box(0,0,.60,1.34,1.34,.06,0),smooth=0),uvf)
    lump=[(-.38,-.36,.30),(.36,-.40,.28),(.40,.34,.32),(-.36,.38,.30),(0,0,.40),(0,-.48,.24),(.48,0,.24),(-.48,0,.24)]; blooms=[]
    for li,(x,y,R) in enumerate(lump):
        c=Vector((x,y,.70+R*.55)); m.add(ball('dark',c-Vector((0,0,.04)),(R*.50,R*.50,R*.50),8,6),uvf); n=36 if R>.29 else 26; nr=lambda p,c=c:tuple((Vector(p)-c+Vector((0,0,.10))).normalized())
        for i in range(n):
            f=math.acos(1-1.45*(i+.5)/n); t=i*2.39996+li; q=Vector((math.sin(f)*math.cos(t),math.sin(f)*math.sin(t),math.cos(f))); s_=r.uniform(.24,.33); d=(q+Vector((r.gauss(0,.3),r.gauss(0,.3),r.gauss(0,.25)+.15))).normalized(); card(m,c+q*R*.55,d,q+Vector((r.gauss(0,.4),r.gauss(0,.4),.3)),s_,s_*.72,i%2,.18,nr)
            if i%2==0 and q.z>-.05 or i%5==0 and q.z>-.2: blooms.append((c+q*(R*.55+s_*.72),(q+Vector((0,0,.45))).normalized(),r.choice(('pink','pink','pink2','cream'))))
    def flower(c,n,k,R):
        n=Vector(n); u=n.orthogonal().normalized(); v=n.cross(u); a0=r.uniform(0,6)
        for i in range(5):
            a=a0+i/5*math.tau; d=u*math.cos(a)+v*math.sin(a); s_=n.cross(d); P=[c+n*.004,c+d*R*.55-s_*R*.34+n*R*.16,c+d*R*1.0-s_*R*.20+n*R*.26,c+d*R*1.0+s_*R*.20+n*R*.26,c+d*R*.55+s_*R*.34+n*R*.16]; m.poly(P,[swuv(SW,k)]*5,[tuple((n+d*.25).normalized())]*5)
        P=[c+n*R*.17+(u*math.cos(q)+v*math.sin(q))*R*.17 for q in[i/6*math.tau for i in range(6)]]; m.poly(P,[swuv(SW,'heart')]*6,[tuple(n)]*6)
    for c,n,k in blooms:
        flower(c,n,k,r.uniform(.050,.072))
        for j in range(2): u=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,.5))); u=(u-n*u.dot(n)).normalized(); flower(c+u*.085-n*.012,(n+u*.35).normalized(),k,r.uniform(.036,.054))
    print('NOTE blooms',len(blooms)); emit(id,m.build(id),'shrub',shelf=768,view=(-.8,-1.5,.65),q=74)
if __name__=='__main__': run({'parkworks-fountain':fountain,'parkworks-beech-tree':shade,'parkworks-blossom-planter':planter})
