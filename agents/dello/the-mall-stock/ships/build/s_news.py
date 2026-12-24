# Heartbeat News: the two anchors, their desk, the screens and the globe; the robot and the Origin Works machines; the oak pail
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
import random; C0=dict(letters=0,flank=0,stand=.45)
def chair():
    A=bring('chair',0); k=K('chairx'); k.set((.62,.63,.65),.25,.95)
    k.cyl((0,0,.06),(0,0,.12),.045,.032,seg=20); k.set((.05,.05,.055),.5,.3)
    for i in range(5): a=math.radians(-90+72*i); k.cyl((.31*math.cos(a)-.012*math.sin(a),.31*math.sin(a)+.012*math.cos(a),.03),(.31*math.cos(a)+.012*math.sin(a),.31*math.sin(a)-.012*math.cos(a),.03),.028,seg=12)
    for s in(-1,1): k.beam((s*.13,.12,.50),(s*.13,.255,.75),.03,.012); 
    k.set((.05,.05,.055),.45); k.cyl((.10,.02,.44),(.27,.02,.42),.008,seg=8)
    k.set((.030,.031,.034),.55); [k.box(0,.0,.4995+.0,.0,0,0) for _ in()]
    A.append(k.build()); rk_materials(); return A
def joe():
    A=bring('joe',0); shift(A,0,.04,-.045); suit=next(m for o in A for m in o.data.materials if o.name.startswith('part_0')); c=prin(suit).inputs['Base Color'].default_value[:3]; k=K('legs'); k.set(c,.75)
    def ball(x,y,z,r,sq=1): k.lathe([(0,-r*sq)]+[(r*math.cos(t),r*sq*math.sin(t)) for t in np.linspace(-1.2,1.2,7)]+[(0,r*sq)],x,y,z,seg=16)
    for s in(-1,1):
        h=(s*.095,.0,.640); n=(s*.125,-.40,.605); f=(s*.125,-.375,.125); ball(*h,.098); k.cyl(h,n,.096,.070,seg=16); ball(*n,.071); k.cyl(n,f,.070,.056,seg=16)
    k.set((.80,.80,.80),.8); 
    for s in(-1,1): k.cyl((s*.125,-.375,.128),(s*.125,-.378,.095),.040,seg=12)
    k.set((.020,.018,.017),.22)
    for s in(-1,1): k.box(s*.128,-.425,.012,.092,.27,.055,.024); k.box(s*.127,-.365,.045,.082,.115,.065,.025); k.box(s*.128,-.425,.0,.096,.275,.014,.004)
    A.append(k.build()); rk_materials(); return A
def team(id):
    J=joe(); C=chair(); lean(J,8000); finish(id,cull(J+C),size=1024,shelf=512,ao=.55,ao_dist=.15,view=(-.8,-1.5,.35),boost=C0)
def vexlook():
    A=bring('vex',0); shift(A,0,.05,-.080); return lean(A,9000,.10)
def vex(id):
    A=vexlook(); finish(id,A+cull(chair()),size=2048,shelf=512,ao=.5,ao_dist=.12,view=(-.8,-1.5,.35),boost={**C0,'VX_body':1.6})
def papers(k,x,y,z,ang,n=3):
    r=random.Random(int(x*100)); 
    for i in range(n): a=math.radians(ang+r.uniform(-6,6)); c,s=math.cos(a),math.sin(a); k.set((.90,.89,.86),.85); P=[(x+u*c-v*s,y+u*s+v*c,z+.0012*(i+1)) for u,v in((-.105,-.148),(.105,-.148),(.105,.148),(-.105,.148))]; k.poly(P,toward=(x,y,9))
    k.set((.10,.11,.13),.8); a=math.radians(ang); c,s=math.cos(a),math.sin(a)
    return lambda t,sz,v,m:words(t,sz,Matrix.Translation((x-v*s,y+v*c,z+.0012*n+.0022))@Matrix.Rotation(a,4,'Z'),m,res=1)
def mugs(x,y,z,turn):
    M=bring('mug',0); w=mat('china',(.84,.84,.82),.2); h=[o for o in M if o.name.startswith('part_3')]; [(o.data.materials.clear(),o.data.materials.append(w)) for o in h]; move(M,Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(turn),4,'Z')); return M
def deskset(lines=4,n=3600):
    D=bring('desk3d',0); D=lean(cull(D),n); k=K('tops'); f=papers(k,-.42,.14,.806,4); g=papers(k,.55,.13,.806,-5); o=k.build(); rk_materials(); ink=mat('inkp',(.02,.03,.06),.7); red=mat('redp',(.62,.01,.02),.7); T=[]
    for q in(f,g):
        T+=[hide_dot(q('HEARTBEAT NEWS',.017,.115,red))]
        for i in range(lines): T.append(hide_dot(q('READ THIS LINE OUT LOUD NEXT'[:28-(i*7)%11],.0088,.080-i*.024,ink)))
    return D+[o]+T+mugs(-.12,.10,.806,180)+mugs(.92,.18,.806,200)
def desk(id):
    finish(id,deskset(),size=2048,shelf=768,ao=.55,ao_dist=.25,view=(-.7,-1.5,.5),boost={**C0,'part_3':2.2})
def newsteam(id):
    """the whole morning show: both anchors behind the desk"""
    J=lean(cull(joe()+chair()),4300); V=lean(vexlook()+chair(),4600,.10); shift(J,-.62,.62,0); shift(V,.62,.62,0); [setattr(o,'name','joe_'+o.name) for o in J]; [setattr(o,'name','vex_'+o.name) for o in V]; D=deskset(0,2600); finish(id,D+J+V,size=2048,shelf=768,ao=.55,ao_dist=.25,view=(-.6,-1.5,.45),boost={**C0,'part_3':1.6},uv_angle=60)
def globe(id):
    R=.5; k=K('plinth'); k.set((.055,.058,.066),.42,.5); k.lathe([(0,0),(.41,0),(.42,.012),(.42,.05),(.405,.065),(.40,.07),(.325,.985),(.315,1.0),(0,1.0)],seg=56); k.set((.02,.022,.027),.25,.4); k.lathe([(0,1.0),(.27,1.0),(.27,1.012),(.24,1.018),(0,1.018)],seg=48); P=k.build(); rk_materials(); gl=mat('holoblue',(.05,.30,.95),.4,0,.75); rd=mat('holored',(.95,.03,.05),.4,0,.7); wh=mat('white',(.88,.90,.94),.4)
    def ring(r,t,M,m,name,seg=72,n=6):
        me=bpy.data.meshes.new(name); V=[];F=[]
        for i in range(seg):
            a=i/seg*math.tau
            for j in range(n): b=j/n*math.tau; V.append(M@Vector(((r+t*math.cos(b))*math.cos(a),(r+t*math.cos(b))*math.sin(a),t*math.sin(b))))
        F=[(i*n+j,((i+1)%seg)*n+j,((i+1)%seg)*n+(j+1)%n,i*n+(j+1)%n) for i in range(seg) for j in range(n)]; me.from_pydata([tuple(v) for v in V],[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(F)); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
    kb=K('core'); kb.set((.006,.014,.050),.30,.2); kb.lathe([(0,-R*.955)]+[(R*.955*math.cos(t),R*.955*math.sin(t)) for t in np.linspace(-1.45,1.45,17)]+[(0,R*.955)],0,0,1.64,seg=36); core=kb.build(); rk_materials(); I=Matrix.Identity(4); body=[P,core,ring(.331,.007,Matrix.Translation((0,0,1.0)),gl,'ringa')]
    # the dots of the show's globe, each a small flat diamond, with a land pattern in brighter blue left out on purpose: the show's globe is only dots
    V=[];F=[]
    for la in range(-84,85,6):
        n=max(6,round(60*math.cos(math.radians(la))))
        for q in range(n):
            a=q/n*math.tau; b=math.radians(la); d=Vector((math.cos(b)*math.sin(a),-math.cos(b)*math.cos(a),math.sin(b))); e=Vector((math.cos(a),math.sin(a),0)); u=d.cross(e); s=.0115; i=len(V); V+=[tuple(d*R+e*s),tuple(d*R+u*s),tuple(d*R-e*s),tuple(d*R-u*s)]; F.append((i,i+1,i+2,i+3))
    me=bpy.data.meshes.new('globe'); me.from_pydata(V,[],F); me.materials.append(gl); G=[bpy.data.objects.new('globe',me)]; bpy.context.scene.collection.objects.link(G[0])
    for i in range(3): body.append(ring(R*(1.12+i*.07),.0045,Matrix.Translation((0,0,1.64))@Matrix.Rotation(i*.6,4,'Z')@Matrix.Rotation(i*.35,4,'X'),rd if i==1 else gl,'r%d'%i))
    # a fine axis so it visibly stands on the plinth
    k=K('axis'); k.set((.62,.63,.66),.25,.9); k.cyl((0,0,1.02),(0,0,2.16),.004,seg=8); k.lathe([(0,2.16),(.012,2.16),(.012,2.175),(0,2.185)],seg=12); body.append(k.build()); rk_materials()
    g=merged(G,'globe'); g.location=(0,0,1.64); B=body+[hide_dot(words('HEARTBEAT NEWS',.062,Matrix.Translation((0,-.3735,.52))@Matrix.Rotation(math.radians(90-4.2),4,'X'),wh))]
    b=merged(B,'plinth'); bpy.context.view_layer.update(); finish(id,[b,g],size=1024,shelf=512,ao=.4,ao_dist=.2,parts=True,view=(-.5,-1.6,.3),boost={'letters':0,'globe':0})
def screen(src,title=None):
    def f(id):
        A=bring(src,0); shift(A,0,0,1.95); k=K('foot'); k.set((.055,.058,.066),.42,.5); k.lathe([(0,0),(.33,0),(.34,.008),(.34,.022),(.32,.032),(.075,.045),(.06,.06),(0,.06)],seg=48); k.set((.10,.105,.115),.5,.3); [k.box(0,.052,z,.9,.02,.05,.004) for z in(1.3,2.5)]; k.box(0,.062,1.15,.12,.05,1.6,.008); k.set((.30,.31,.33),.4,.8); [k.box(x,-.0415,.905,.02,.006,.02,.002) for x in(-.58,.58)]
        A.append(k.build()); rk_materials(); finish(id,A,size=2048,shelf=512,ao=.4,ao_dist=.1,view=(-.5,-1.6,.15),boost={**C0,'part_1':2.4})
    return f
def mug(id):
    M=mugs(0,0,0,180)
    finish(id,M,size=1024,shelf=384,ao=.5,ao_dist=.03,view=(-.5,-1.5,.5))
def mec(id):
    A=bring('mec',0,weld=1e-5); A=cull(A,rays=48); A=lean(A,7500); k=K('foot'); k.set((.055,.058,.066),.42,.5); lo,hi=bounds(A); shift(A,0,0,.05-lo.z); k.lathe([(0,0),(.46,0),(.47,.01),(.47,.04),(.455,.05),(0,.05)],seg=56); o=k.build(); rk_materials(); m=mat('amber',(.95,.62,.12),.5)
    finish(id,A+[o,hide_dot(words('MEC-01',.06,Matrix.Translation((0,-.36,.0508)),m))],size=2048,shelf=512,ao=.6,ao_dist=.08,view=(-.7,-1.5,.35),boost=C0)
def thin(o,q):
    if tris(o)<60: return
    act(o); d=o.modifiers.new('d','DECIMATE'); d.ratio=q; bpy.ops.object.modifier_apply(modifier='d')
def pail(id):
    A=load(SRC+'pail.glb'); flatten(A,Matrix.Identity(4)); keep=[]
    for o in A:
        if any(o.name.startswith(q) for q in('Foot','Stave','Binding','Water','Rivet','Handle','Ear')): o.data=o.data.copy(); o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4); keep.append(o)
        else: print('DBG pail leaves',o.name); bpy.data.objects.remove(o)
    lo,hi=bounds(keep); print('DBG pail',lo,hi,sum(tris(o) for o in keep)); shift(keep,-(lo.x+hi.x)/2,-(lo.y+hi.y)/2,-lo.z); keep=lean(keep,2800,.06); n=sum(tris(o) for o in keep); n>2000 and [thin(o,2000/n) for o in keep if len(o.data.polygons)>60]; finish(id,keep,size=1024,shelf=320,ao=.6,ao_dist=.06,view=(-.8,-1.4,.9))
# ---- Origin Works
def arm(src='orarm'):
    def f(id):
        A=bring(src,0); lo,hi=bounds(A); print('DBG arm',lo,hi); spin_(A,-90); shift(A,0,0,.62-lo.z); k=K('foot'); k.set((.055,.058,.066),.42,.5); k.box(0,0,0,.52,.52,.025,.006); k.set((.10,.32,.45),.42,.2); k.box(0,0,.025,.34,.34,.57,.012); k.set((.055,.058,.066),.42,.5); k.box(0,0,.595,.40,.40,.025,.006); k.set((.62,.63,.65),.25,.95)
        [k.cyl((x*.22,y*.22,.025),(x*.22,y*.22,.040),.014,seg=6) for x in(-1,1) for y in(-1,1)]; A.append(k.build()); rk_materials(); w=mat('lab',(.90,.90,.88),.5); A.append(hide_dot(words('ORIGIN WORKS',.034,side(0,-.1712,.42,'-y'),w))); A.append(hide_dot(words('SIX JOINTS',.022,side(0,-.1712,.36,'-y'),w,res=1,bold=False))); finish(id,A,size=1024,shelf=512,ao=.55,ao_dist=.1,view=(-1.0,-1.3,.4),boost=C0)
    return f
if __name__=='__main__': run({'news-alien-joe':team,'tv-vex-robot':vex,'tv-news-desk':desk,'news-morning-team':newsteam,'news-hologram-globe':globe,'news-wall-clocks':screen('clocks'),'news-logo-screen':screen('mark'),'news-mug':mug,'news-anchor-chair':lambda id:finish(id,cull(chair()),size=512,shelf=256,ao=.55,ao_dist=.15,view=(-.8,-1.4,.5)),'robot-mec-01':mec,'touch-oak-pail':pail,'origin-robot-arm':arm()})
