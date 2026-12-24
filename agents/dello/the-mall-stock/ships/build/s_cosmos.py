# The Cosmos: rovers, crates, the port and the desert machines, at real size or as models
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
C0=dict(letters=0,flank=0,stand=.45)
def plain(src,turn=180,to=11000,size=1024,shelf=512,prep=None,view=(-1.1,-1.4,.6),ao_dist=.35,keep=(),cullit=True,**kw):
    def f(id):
        A=bring(src,turn) if isinstance(src,str) else src()
        if prep: A=prep(A) or A
        if cullit: A=cull(A,keep=('letters','flank')+tuple(keep))
        A=lean(A,to); finish(id,A,size=size,shelf=shelf,ao=.6,ao_dist=ao_dist,view=view,boost={**C0,**kw.pop('boost',{})},**kw)
    return f
def level(A):
    """a drifting thing set down flat: its biggest faces decide what is up"""
    N={}
    for o in A:
        for p in o.data.polygons: n=p.normal; k=tuple(round(abs(v),1) for v in n); s=N.setdefault(k,[0,Vector()]); s[0]+=p.area; s[1]+=(n if n.dot(s[1])>=0 else -n)*p.area
    B=sorted(N.values(),key=lambda s:-s[0]); a=B[0][1].normalized(); b=next(q[1].normalized() for q in B[1:] if abs(q[1].normalized().dot(a))<.2); b=(b-a*a.dot(b)).normalized(); c=a.cross(b); ax=[a,b,c]
    ext=[]; 
    for d in ax: v=[d.dot(w.co) for o in A for w in o.data.vertices]; ext.append(max(v)-min(v))
    o_=sorted(range(3),key=lambda i:-ext[i]); long=ax[o_[0]]; up=max((ax[i] for i in o_[1:]),key=lambda d:abs(d.z)); up=up if up.z>0 else -up; y=long; x=y.cross(up).normalized(); M=Matrix((x,y,up)).to_4x4(); move(A,M); print('DBG level',[round(e,2) for e in ext]); return A
def beacon(A):
    A=prune(A,lambda a,b,o:(b[0]-a[0]>2 and b[2]-a[2]<.2)); [print('DBG isle',o.name,[round(float(v),2) for v in a],[round(float(v),2) for v in b]) for o in A for I,a,b in isles(o) if b[2]-a[2]>.3]; return A
def stall(A):
    A=prune(A,lambda a,b,o:abs((b[2]-a[2])-.4)<.05 and .55<b[0]-a[0]<.85 and a[2]>1)  # the three plain boxes on the counter make room for real goods
    k=K('goods'); rnd=random.Random(5)
    def crate(x,y,z,w,d,h):
        k.tex('oak',(.62,.47,.30))
        for s in(-1,1): 
            for j in range(3): k.box(x,y+s*(d/2-.008),z+.012+j*h/3,w,.014,h/3-.018,.002); k.box(x+s*(w/2-.008),y,z+.012+j*h/3,.014,d-.02,h/3-.018,.002)
        k.box(x,y,z,w-.02,d-.02,.014)
    top=1.15
    crate(-1.12,-.12,top,.62,.52,.24); k.set((.80,.23,.06),.55)
    for i in range(24): k.lathe([(0,-.05),(.044,-.03),(.052,.002),(.042,.034),(0,.046)],-1.36+(i%6)*.096,-.29+(i//6)*.11+rnd.uniform(-.01,.01),top+.225+rnd.uniform(0,.03),seg=8)
    # breathing-air bottles in a rack
    k.set((.16,.17,.19),.5,.6); k.box(-.18,.02,top,.86,.34,.03,.004); k.box(-.18,.02,top+.30,.86,.30,.02,.003)
    for i,c in enumerate(((.13,.36,.58),(.85,.84,.80),(.13,.36,.58),(.78,.50,.08),(.13,.36,.58))):
        x=-.52+i*.17; k.set(c,.35,.1); k.cyl((x,.02,top+.03),(x,.02,top+.46),.062,seg=14); k.cyl((x,.02,top+.46),(x,.02,top+.51),.062,.025,seg=14); k.set((.72,.72,.74),.25,1); k.cyl((x,.02,top+.51),(x,.02,top+.57),.018,seg=8); k.box(x,.02,top+.555,.07,.02,.018,.004)
    # a helmet and a roll of patch cloth, a price board
    k.set((.86,.85,.80),.35); k.lathe([(.0,.0),(.12,.0),(.135,.03),(.155,.10),(.16,.17),(.145,.25),(.10,.31),(.0,.335)],.72,-.02,top,seg=22)
    k.set((.05,.04,.03),.08,.4); k.box(.72,-.16,top+.11,.19,.07,.12,.03)
    k.set((.60,.62,.60),.85); k.cyl((1.05,-.2,top+.07),(1.42,-.2,top+.07),.07,seg=14); k.set((.70,.16,.10),.85); k.cyl((1.05,-.04,top+.07),(1.42,-.04,top+.07),.07,seg=14); k.set((.20,.33,.42),.85); k.cyl((1.05,-.12,top+.19),(1.42,-.12,top+.19),.07,seg=14)
    k.set((.045,.05,.055),.6); k.box(0,-.5,.42,2.1,.03,.42,.006)
    k.tex('oak',(.50,.36,.22)); [k.box(0,.80,z,2.9,.30,.035,.005) for z in(.95,1.55,2.12)]; k.set((.10,.105,.115),.5,.5); [k.box(x,.80,.10,.05,.28,2.42) for x in(-1.42,0,1.42)]
    for z in(.985,1.585,2.155):
        x=-1.32
        while x<1.30:
            w=rnd.choice((.16,.22,.30)); h=rnd.uniform(.16,.36); c=rnd.choice(((.55,.40,.24),(.20,.30,.36),(.62,.60,.54),(.60,.20,.10),(.30,.36,.24))); 
            if abs(x+w/2)<w/2+.04: x=.05
            if x+w>1.38: break
            if rnd.random()<.35: k.set((.70,.66,.55),.35); k.cyl((x+.07,.78,z),(x+.07,.78,z+h*.8),.065,seg=12); k.set(c,.5); k.cyl((x+.07,.78,z+h*.8),(x+.07,.78,z+h*.8+.03),.068,seg=12); x+=.17
            else: k.set(c,.7); k.box(x+w/2,.79,z,w,.22,h,.008); k.set((.80,.77,.68),.7); k.box(x+w/2,.675,z+h*.35,w*.6,.012,h*.3,.002); x+=w+rnd.uniform(.02,.08)
    o=k.build(); rk_materials(); w=mat('chalk',(.92,.90,.84),.7); y=mat('amber',(.95,.62,.12),.6); print('DBG stall',bounds(A)); return A+[o,hide_dot(words('PORT MARKET',.19,side(0,-.517,.72,'-y'),w,'letters')),hide_dot(words('AIR   SUITS   FRESH FRUIT',.10,side(0,-.517,.54,'-y'),y,'letters',res=1))]
def gate(id):
    A=bring('gate',180,weld=.05,flip=False); A=prune(A,lambda a,b,o:(b[1]-a[1]<1 and b[0]-a[0]>400 and len(o.data.vertices)<200 and False)); lo,hi=bounds(A)
    for o in A: print('DBG gate',o.name,[m.name for m in o.data.materials],tris(o),[round(float(v)) for v in bounds([o])[0]],[round(float(v)) for v in bounds([o])[1]])
    A=[o for o in A if not any('hader' in m.name or 'embrane' in m.name for m in o.data.materials)]; A=lean(A,8000); size_to(A,1.9/976); S=stand(A,'LANE GATE','RING ROAD OF THE PLANETS  1:510',posts=(0,),foot=(6.2,.62),lift=.06,h=.085); finish(id,A+S,ao=.5,ao_dist=.08,view=(-.7,-1.5,.35),boost=C0)
def desert(src,box,turn=0,cut=0,**kw):
    def g():
        A=crop(src,*box,turn=0,lift=0); return A
    return g
def ground(src,box,z=0.0,turn=0,k=1,m=1e9):
    """cut a thing out of a place and slice it off at ground level"""
    A=bring(src,0); x0,x1,z0,z1=box[:4]; ya,yb=(box[4:] or (-9e9,9e9)); A=prune(A,lambda a,b,o:not(x0<=(a[0]+b[0])/2<=x1 and z0<=-(a[1]+b[1])/2<=z1 and ya<=(a[2]+b[2])/2<=yb and a[0]>x0-m and b[0]<x1+m and -b[1]>z0-m and -a[1]<z1+m)); A=cut_below(A,z); lo,hi=bounds(A); c=(lo+hi)/2; move(A,Matrix.Scale(k,4)@Matrix.Rotation(math.radians(turn),4,'Z')@Matrix.Translation((-c.x,-c.y,-lo.z))); lo,hi=bounds(A); print('DBG ground',src,[round(v,2) for v in hi-lo],sum(tris(o) for o in A)); return A
def real(src,box,turn=0,z=0.0,to=9000,view=(-1.1,-1.4,.6),size=1024,shelf=512,extra=None,m=1e9,**kw):
    def f(id):
        A=ground(src,box,z,turn,1,m)
        if extra: A=extra(A) or A
        A=cull(A,keep=('letters',)); A=lean(A,to); finish(id,A,size=size,shelf=shelf,ao=.6,ao_dist=kw.pop('ao_dist',.35),view=view,boost={**C0,**kw.pop('boost',{})},**kw)
    return f
def small(src,box,k,title,sub,turn=0,z=0.0,to=10000,view=(-1.1,-1.4,.5),extra=None,size=1024,shelf=512,pad=.07,m=1e9,**kw):
    def f(id):
        A=ground(src,box,z,turn,k,m)
        if extra: A=extra(A) or A
        A=cull(A,keep=('letters',)); A=lean(A,to); S=onboard(A,title,sub,pad=pad); finish(id,A+S,size=size,shelf=shelf,ao=.6,ao_dist=.12,view=view,boost={**C0,**kw})
    return f
def lander(A):
    return A
def carrier(A):
    """the base's crew carrier, given the glass, lamps, fenders, rails and tyre blocks its plain boxes were missing; the roof gun stays in the game"""
    A=prune(A,lambda a,b,o:(b[1]-a[1]>2.2 and b[0]-a[0]<.3) or (b[2]-a[2]>2 and b[0]-a[0]<.2)); lo,hi=bounds(A); print('DBG carrier',lo,hi); y0=-lo.y-3.53; k=K('cx'); Y=lambda y:y-y0 if 0 else y
    G=lambda:k.set((.012,.018,.026),.06,.3); D=lambda:k.set((.050,.056,.060),.5,.4); S=lambda:k.set((.58,.59,.61),.32,.9); O=lambda:k.set((.72,.26,.04),.5); C=lambda:k.set((.40,.43,.40),.55,.1)
    D(); k.box(0,-2.655,2.02,2.66,.07,.56,.03); G(); [k.box(x,-2.70,2.07,.80,.03,.46,.02) for x in(-.86,0,.86)]
    for q in(-1,1):
        D(); k.box(q*1.70,-.35,2.02,.06,3.5,.54,.02); G(); [k.box(q*1.735,y,2.08,.03,.72,.42,.02) for y in(-1.62,-.78,.06,.90)]; D(); k.box(q*.70,.97,2.86,.05,1.2,.36,.02); G(); k.box(q*.73,.97,2.90,.03,1.08,.28,.02)
        C(); [k.box(q*2.12,y,1.66,.78,1.86,.07,.02) for y in(-2.63,-.03,2.57)]; [k.beam((q*2.12,y+s*.93,1.70),(q*2.12,y+s*1.10,1.42),.76,.06,up=(0,1,0)) for y in(-2.63,-.03,2.57) for s in(-1,1)]
        S(); [k.lathe([(0,0),(.26,0),(.24,.05*q),(.10,.07*q),(0,.07*q)],q*2.45,y,.80,seg=16,axis='x') for y in(-2.63,-.03,2.57)]; [k.cyl((q*2.44,y+.31*math.cos(a),.80+.31*math.sin(a)),(q*2.485,y+.31*math.cos(a),.80+.31*math.sin(a)),.034,seg=6) for y in(-2.63,-.03,2.57) for a in np.linspace(0,math.tau,7)[:6]]
        D(); [k.beam((q*2.10-.34,y+.80*math.cos(a),.80+.80*math.sin(a)),(q*2.10+.34,y+.80*math.cos(a),.80+.80*math.sin(a)),.10,.05,up=(0,math.cos(a),math.sin(a))) for y in(-2.63,-.03,2.57) for a in np.linspace(0,math.tau,17)[:16]]
        D(); k.lathe([(0,0),(.20,0),(.20,-.05),(0,-.05)],q*1.45,-3.53,1.42,seg=20,axis='y'); S(); k.tube([(q*1.85,-1.20,1.80),(q*1.85,-1.20,1.98),(q*1.85,1.0,1.98),(q*1.85,1.0,1.80)],.022,6); k.tube([(q*1.45,-2.30,2.65),(q*1.45,-2.30,2.84),(q*1.45,1.40,2.84),(q*1.45,1.40,2.65)],.022,6); [k.cyl((q*1.45,y,2.65),(q*1.45,y,2.84),.02,seg=6) for y in(-1.1,.2)]
        A.append(lit(lambda z:z.lathe([(0,-.055),(.165,-.055)],q*1.45,-3.53,1.42,seg=20,axis='y'),mat('beam%d'%q,(1,.95,.84),.2,0,.9)))
    D(); k.box(0,.16,2.90,1.0,.05,.30,.02); G(); k.box(0,.13,2.94,.86,.03,.22,.02); D(); k.box(0,-3.60,.98,3.0,.14,.20,.03); S(); [k.lathe([(.05,-.02),(.09,-.02),(.09,.02),(.05,.02)],x,-3.70,1.02,seg=14,axis='x') for x in(-.9,.9)]; O(); k.box(0,-3.545,1.30,1.3,.03,.10,.005); k.box(0,-3.545,1.52,1.3,.03,.05,.005)
    S(); k.cyl((-1.4,2.47,1.78),(-1.4,2.47,2.05),.05,seg=12); k.cyl((-1.4,2.47,2.0),(-1.4,2.47,4.6),.018,.010,seg=6); [k.beam((x,1.81,1.82),(x,1.81,2.62),.04,.04) for x in(.5,.95)]; [k.beam((.5,1.81,z),(.95,1.81,z),.035,.035) for z in(2.0,2.2,2.4,2.6)]
    k.set((.30,.34,.29),.7); [k.box(x,y,2.65,w,d,h,.03) for x,y,w,d,h in((-.75,-1.5,.9,.62,.34),(.35,-1.55,.8,.52,.26),(.0,-.65,1.3,.46,.22))]; O(); [k.box(x,y,2.655,.06,d+.02,h+.01,.004) for x,y,d,h in((-1.0,-1.5,.62,.34),(-.5,-1.5,.62,.34),(.35,-1.55,.52,.26),(0,-.65,.46,.22))]
    A.append(k.build()); rk_materials(); w=mat('mark',(.10,.115,.12),.6); A+=[hide_dot(words('SHACKLETON',.19,side(q*1.703,-.35,1.90,'-x' if q<0 else '+x'),w,res=1)) for q in(-1,1)]; return A
def nolamps(A):
    """the bins without the lamp masts that stand between them in the game"""
    return prune(A,lambda a,b,o:b[2]-a[2]>.5 or (a[2]>.52 and .1<b[0]-a[0]<.2) or (.26<a[2]<.30 and b[2]-a[2]<.02 and .1<b[0]-a[0]<.14))
def rig(A,u=1/7):
    """the string lights near the derrick go; a crown block joins the legs at the top (sizes in the camp's metres times u)"""
    A=prune(A,lambda a,b,o:max(b[i]-a[i] for i in range(3))<.6*u and max(abs((a[0]+b[0])/2),abs((a[1]+b[1])/2))>1.3*u); lo,hi=bounds(A); c=(lo+hi)/2; k=K('crown')
    with K._P(k,Matrix.Translation((c.x,c.y,hi.z))@Matrix.Scale(u,4)):
        k.set((.30,.31,.33),.45,.6); k.box(0,0,-.95,1.75,1.75,.20,.04); k.set((.62,.40,.08),.5,.2); [k.box(s*.42,0,-.75,.12,.7,.50,.03) for s in(-1,1)]; k.set((.30,.31,.33),.45,.6); k.lathe([(0,-.32),(.30,-.32),(.34,-.28),(.28,-.24),(.28,.24),(.34,.28),(.30,.32),(0,.32)],0,0,-.42,seg=20,axis='x')
    A.append(k.build()); g=K('gear'); ST=lambda:g.set((.55,.56,.58),.32,.9); DK=lambda:g.set((.060,.066,.074),.5,.4); YE=lambda:g.set((.66,.42,.05),.48)
    with g._P(g,Matrix.Translation((c.x,c.y,lo.z))):
        ST(); g.cyl((0,0,.140),(0,0,.335),.021,seg=14); [g.lathe([(.021,z),(.031,z+.004),(.031,z+.030),(.021,z+.034)],seg=14) for z in(.185,.262)]; DK(); g.lathe([(.043,.300),(.052,.304),(.052,.345),(.043,.349)],seg=16); g.lathe([(.030,.150),(.060,.150),(.060,.168),(.030,.168)],seg=18)
        X=lambda z:.343-.258*z/2.145; L=(.020,.571,1.143,1.714,2.050); ST()
        for a,b in zip(L,L[1:]):
            for q in range(4):
                r=Matrix.Rotation(q*math.pi/2,3,'Z'); [g.cyl(r@Vector((-X(a)*u,-X(a),a+.012)),r@Vector((X(b)*u,-X(b),b-.012)),.0055,seg=5,caps=False) for u in(-1,1)]
        YE(); [g.box(s*.062,0,1.300,.026,.120,.110,.006) for s in(-1,1)]; g.box(0,.056,1.300,.120,.020,.110,.004); g.box(0,-.056,1.300,.120,.020,.110,.004); DK(); [g.lathe([(0,-.010),(.032,-.010),(.026,0),(.032,.010),(0,.010)],s*.062,0,1.425,seg=16,axis='x') for s in(-1,1)]; ST(); [g.cyl((s*.062,y,1.425),(s*.050,y,2.080),.0028,seg=5,caps=False) for s in(-1,1) for y in(-.030,.030)]
        DK(); g.box(0,.215,0,.250,.110,.016,.004); [g.box(s*.095,.215,.012,.014,.095,.110,.004) for s in(-1,1)]; g.set((.36,.30,.22),.55,.5); g.lathe([(0,-.086),(.022,-.086),(.022,-.080),(.040,-.080),(.040,.080),(.022,.080),(.022,.086),(0,.086)],0,.215,.072,seg=18,axis='x'); ST(); [g.lathe([(.0405,x),(.0435,x+.004),(.0405,x+.008)],0,.215,.072,seg=18,axis='x') for x in[-.076+.0095*i for i in range(16)]]; YE(); g.lathe([(0,.104),(.036,.104),(.036,.170),(.028,.178),(0,.178)],0,.215,.072,seg=16,axis='x'); ST(); g.cyl((.020,.180,.090),(.046,.022,2.080),.0028,seg=5,caps=False)
        YE(); g.box(.215,-.120,0,.110,.090,.190,.006); DK(); g.box(.215,-.166,.105,.086,.006,.062,.002); g.set((.10,.42,.46),.2); g.box(.200,-.1700,.114,.046,.003,.044,.001); [(g.set(q,.4),g.lathe([(0,0),(.0065,0),(.0065,-.006),(0,-.006)],.243,-.168,z,seg=10,axis='y')) for q,z in(((.60,.04,.03),.152),((.08,.40,.14),.136),((.80,.78,.70),.120))]; DK(); [g.box(.215,-.1655,.030+i*.011,.070,.003,.005,.001) for i in range(5)]; g.tube([(.160,-.120,.020),(.110,-.110,.012),(.060,-.060,.012),(.045,-.020,.030)],.0065,7)
        g.set((.66,.42,.05),.55); g.lathe([(.195,.0045),(.207,.0045)],seg=36)
    A.append(g.build()); rk_materials(); return A
def solar(id):
    """one table of the field, built again after the game's: two rows of glass at fifteen degrees, frames, posts, a cable"""
    k=K('table'); t=math.radians(15); c_,s_=math.cos(t),math.sin(t); P=lambda a,b,u:(a,b*c_+u*-s_,1.35+b*s_+u*c_); al=lambda:k.set((.60,.61,.62),.32,.9); st=lambda:k.set((.34,.35,.36),.5,.7)
    st(); [k.beam((x,0,0),(x,0,1.24),.10,.10) for x in(-1.4,1.4)]; [k.box(x,0,0,.34,.34,.02,.005) for x in(-1.4,1.4)]; [k.cyl((x+a*.12,b*.12,.02),(x+a*.12,b*.12,.04),.016,seg=6) for x in(-1.4,1.4) for a in(-1,1) for b in(-1,1)]; [k.beam(P(x,-.85,-.085),P(x,.85,-.085),.06,.08) for x in(-1.4,1.4)]; [k.beam((x,.02,.62),P(x,.62,-.11),.035,.035) for x in(-1.4,1.4)]; k.beam(P(-2,-.5,-.035),P(2,-.5,-.035),.05,.03); k.beam(P(-2,.5,-.035),P(2,.5,-.035),.05,.03)
    G=[]
    for i in range(4):
        x=-1.5+i; al(); [k.beam(P(x+q*.488,-.985,0),P(x+q*.488,.985,0),.022,.04) for q in(-1,1)]; [k.beam(P(x-.488,q*.985,0),P(x+.488,q*.985,0),.022,.04) for q in(-1,1)]; k.set((.012,.020,.052),.34,.1); k.poly([P(x-.48,-.975,.012),P(x+.48,-.975,.012),P(x+.48,.975,.012),P(x-.48,.975,.012)],toward=(x,-3,9)); k.set((.30,.31,.33),.7); k.poly([P(x-.48,-.975,-.008),P(x+.48,-.975,-.008),P(x+.48,.975,-.008),P(x-.48,.975,-.008)],toward=(x,3,-9)); M=Matrix(((1,0,0,x),(0,c_,-s_,0),(0,s_,c_,1.35),(0,0,0,1)))@Matrix.Translation((0,0,.0135)); G.append(grid(M,.96,1.95,6,12,.0028,mat('cells',(.42,.46,.52),.4,.5)))
    k.set((.72,.71,.68),.5); k.box(1.4,.075,.72,.22,.06,.28,.01); k.set((.03,.03,.032),.6); k.tube([(1.4,.08,.72),(1.4,.10,.35),(1.42,.16,.05),(1.62,.30,.015)],.014,8); k.tube([P(1.0,.2,-.05),(1.2,.16,1.15),(1.38,.09,1.0)],.010,6); o=k.build(); rk_materials(); finish(id,[o]+G,size=1024,shelf=512,ao=.55,ao_dist=.25,view=(-.9,-1.4,.7),boost=C0)
def lift(A):
    roof=min(v.co.y for o in A for v in o.data.vertices if v.co.z>2.6); cx=sum(b.x for b in bounds(A))/2; k=K('sign'); k.set((.045,.05,.055),.55); k.box(cx,roof-.012,2.44,1.5,.03,.24,.006); o=k.build(); rk_materials(); return A+[o,hide_dot(words('PORT TOWER LIFT',.13,side(cx,roof-.029,2.56,'-y'),mat('amber',(.95,.62,.12),.6),'letters'))]
def tripod(A):
    A=beacon(A); k=K('legs'); k.set((.05,.052,.058),.5,.4)
    for x,y in((-.26,.11),(.225,.165),(.035,-.275)): k.cyl((x*.92,y*.92,.27),(0,0,.95),.016,seg=8)
    k.set((.45,.46,.48),.35,.9); k.cyl((0,0,.90),(0,0,1.0),.062,seg=14); o=k.build(); rk_materials(); return A+[o]
if __name__=='__main__': import random; run({
 'cosmos-survey-rover':plain('survey',to=11000),
 'cosmos-rescue-rover':plain('rescue'),
 'cosmos-supply-crate':plain('crate',size=512,shelf=256,ao_dist=.15),
 'cosmos-sample-beacon':plain('beacon',size=512,shelf=256,prep=tripod,ao_dist=.2,cullit=False),
 'cosmos-cargo-module':plain('module',prep=level),
 'cosmos-port-tug':plain('tug',view=(-1.5,-1.0,.6)),
 'cosmos-market-stalls':plain('stall',prep=stall,view=(-.7,-1.5,.45)),
 'cosmos-space-elevator':plain('elevator',turn=0,prep=lift,view=(-.8,-1.5,.35),cullit=False),
 'cosmos-lane-gate':gate,
 'cosmos-old-lander':real('desertLanding',(459,469,-1307,-1297),m=.6,extra=lander,view=(-1.0,-1.4,.5)),
 'cosmos-excavator':real('desertBorrow',(150,164,-226,-212),turn=54,ao_dist=.4),
 'cosmos-ice-well':small('desertWell',(396,404,-644,-636),1/7,'ICE WELL','MARS  1:7'),
 'cosmos-weather-mast':small('desertMast',(496,520,-731,-707),1/10,'WEATHER MAST','MARS  1:10'),
 'cosmos-solar-table':solar,
 'cosmos-moon-rover':real('hub',(49,55,27,35),turn=180-8.6,view=(-1.1,-1.4,.55)),
 'cosmos-moon-rover-sand':real('hub',(63,69,28,36),turn=180+5.7,view=(-1.1,-1.4,.55)),
 'cosmos-moon-carrier':real('shackleton',(-3,3,66,74.2),turn=180,view=(-1.1,-1.4,.55),extra=carrier,to=11500),
 'cosmos-wall-tower':small('shackleton',(-127,-113,103,117),1/10,'SHACKLETON','WALL TOWER  1:10'),
 'cosmos-launch-tower':small('complex',(96,158,-193,-143),1/42,'SKYWARD','PAD 1  1:42',view=(-1.1,-1.5,.35)),
 'cosmos-ceres-foundry':small('ceres',(-23,9,-121,-87.6),1/25,'OCCATOR WORKS','CERES  1:25',view=(-1.0,-1.5,.45)),
 'cosmos-portal-crane':small('ceres',(20.5,46,-97,-74),1/10,'PORTAL CRANE','CERES  1:10'),
 'cosmos-ore-bins':small('ceres',(-66.8,-32.2,-80.8,-70.2),1/20,'ORE BINS','CERES  1:20',m=1.0,extra=nolamps),
 'cosmos-haul-truck':real('ceres',(-114,-97,27,39.5),turn=-90-5.7,view=(-1.1,-1.4,.5),ao_dist=.6),
 'cosmos-array-stone':real('callisto',(-24,-20,46.5,53),turn=-70,view=(-.6,-1.5,.3),to=2000,size=512,shelf=256),
 'cosmos-drill-rig':small('callistoport',(-7.6,-.4,12.4,19.6),1/7,'DRILL RIG','CALLISTO  1:7',m=.8,extra=rig,to=11000),
 'cosmos-tracked-buggy':real('callistoport',(-15,-8.5,1,7),turn=-90-17.2),
 'cosmos-job-board':plain('board',turn=0,view=(-.5,-1.6,.25),boost={}),
 })
