# The Cosmos space suit and duty helmet, built from the game's own measurements (crew/personRig.js) on a plain joint list of our own. No person inside.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
C0=dict(letters=0); H=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4))
COL={k:H(v) for k,v in dict(cloth='d9d6cd',soft='bfbcb2',joint='8b8e92',dark='2c3034',sole='45474a',pack='c9c6bc').items()}; RO=dict(cloth=.82,soft=.88,joint=.38,dark=.7,sole=.8,pack=.55)
V=lambda x,y,z:Vector((x,-z,y))   # the game's left, up, front
def tools(k):
    def ball(p,r,sc=(1,1,1),seg=16,n=8):
        M=Matrix.Translation(p)@Matrix.Diagonal((sc[0],sc[2],sc[1],1)) 
        with K._P(k,M): k.lathe([(r*math.cos(t)if abs(t)<1.57 else 0,r*math.sin(t)) for t in np.linspace(-math.pi/2,math.pi/2,n)],seg=seg)
    def cap(a,b,r,r2=None,seg=16): r2=r2 or r; k.cyl(a,b,r,r2,seg=seg,caps=False); ball(a,r,seg=seg); ball(b,r2,seg=seg)
    def band(a,b,t,r,w,seg=16): c=a.lerp(b,t); d=(b-a).normalized()*w/2; k.cyl(c-d,c+d,r,seg=seg); 
    return ball,cap,band
def col(k,n): k.set(COL[n],RO[n],.55 if n=='joint' else 0)
def suit(accent):
    def f(id):
        A=H(accent); k=K('suit'); ball,cap,band=tools(k); J=dict(pelvis=V(0,.96,0),waist=V(0,1.10,0),s3=V(0,1.20,0),s5=V(0,1.38,-.01),neck=V(0,1.50,-.01),head=V(0,1.60,.01)); acc=lambda:k.set(A,.6)
        for s in(-1,1):
            sh,el,wr,mid=V(s*.185,1.42,-.01),V(s*.300,1.175,-.005),V(s*.365,.935,.065),V(s*.378,.845,.095); hip,kn,an,toe=V(s*.095,.90,0),V(s*.118,.50,.018),V(s*.128,.09,-.02),V(s*.145,.02,.115); fing=wr+(mid-wr)*1.35
            col(k,'cloth'); ball(sh,.092); cap(sh,el,.070,.064); acc(); band(sh,el,.45,.0735,.045); col(k,'soft'); ball(el,.071); col(k,'cloth'); cap(el,wr,.060,.054)
            for t in(.12,.22,.32): col(k,'soft'); band(el,wr,t,.0635,.018)
            col(k,'joint'); band(el,wr,.90,.064,.034); band(sh,el,.93,.0705,.016)
            # gloves with a thumb and four short fingers
            col(k,'dark'); cap(wr,wr+(mid-wr)*.75,.043); d=(mid-wr).normalized(); w=Vector((0,-1,0)); w=(w-d*w.dot(d)).normalized(); 
            for i in range(4): p=wr+(mid-wr)*.95+w*((i-1.5)*.021); cap(p,p+d*.052+Vector((-s*.012,0,0)),.0125,.0110,seg=7); cap(p+d*.052+Vector((-s*.012,0,0)),p+d*.085+Vector((-s*.030,0,0)),.0112,.0100,seg=7)
            p=wr+d*.03+w*.036; cap(p,p+d*.045+w*.018+Vector((-s*.016,0,0)),.0140,.0115,seg=10)
            col(k,'cloth'); cap(hip,kn,.104,.088); acc(); band(hip,kn,.55,.099,.05); col(k,'soft'); ball(kn,.093); col(k,'cloth'); cap(kn,an+Vector((0,0,.05)),.084,.078)
            for t in(.14,.24): col(k,'soft'); band(kn,an,t,.0885,.022)
            col(k,'joint'); band(kn,an,.76,.088,.045); col(k,'soft'); ball(an+Vector((0,0,.01)),.084); col(k,'joint'); q=V(an.x,.068,.0)+Vector((0,.02,0)); cap(V(an.x,.072,-.035),V(toe.x,.058,.120),.063,.055); col(k,'sole'); cap(V(an.x,.040,-.048),V(toe.x,.036,.138),.058,.052)
            # knee patch and a thigh pocket
            col(k,'pack'); k.box(s*.205,-.0,.66,.02,.11,.13,.008); col(k,'joint'); k.box(s*.2165,-.0,.752,.005,.115,.025,.002)
        col(k,'cloth'); ball(V(0,.94,0),.16,(1.22,.95,.95)); col(k,'soft'); ball(V(0,1.07,0),.15,(1.16,1,.92)); [band(V(0,1.02,0),V(0,1.12,0),t,.1685,.014,28) for t in ()]; col(k,'cloth'); cy=1.29; ball(V(0,cy-.02,0),.2,(1.1,1.12,.84),28,12); ball(V(0,1.385,-.005),.12,(1.62,.6,.98),24)
        # belt, hard collar, life support pack, chest controls
        col(k,'dark'); 
        with K._P(k,Matrix.Translation((0,0,1.005))@Matrix.Diagonal((1.17,.93,1,1))): k.lathe([(.158,0),(.166,.004),(.166,.040),(.158,.044)],seg=36)
        col(k,'joint'); k.box(0,-.158,1.003,.07,.016,.048,.005); k.lathe([(.120,0),(.142,.0),(.146,.010),(.136,.05),(.126,.056),(.118,.05)],0,.007,1.488,seg=36)
        col(k,'pack'); k.box(0,.178,1.02,.37,.155,.53,.028); col(k,'joint'); k.box(0,.178,1.548,.30,.12,.028,.008); col(k,'soft'); k.box(0,.258,1.10,.26,.014,.30,.005); col(k,'dark'); [k.box(0,.2665,1.14+i*.045,.20,.006,.014,.002) for i in range(5)]; col(k,'joint'); [k.cyl((s*.12,.178,.965),(s*.12,.178,1.03),.036,seg=16) for s in(-1,1)]; k.set(A,.6); k.box(0,.2675,1.425,.20,.006,.05,.002)
        col(k,'joint'); k.box(0,-.182,1.205,.215,.065,.135,.014); k.set(A,.45); k.box(-.055,-.2165,1.272,.05,.006,.03,.002); col(k,'dark'); k.box(.045,-.2165,1.262,.075,.006,.05,.002); k.set((.70,.70,.68),.35,.6); [k.cyl((-.075+i*.03,-.213,1.238),(-.075+i*.03,-.223,1.238),.009,seg=12) for i in range(3)]; col(k,'dark'); [k.box(.02+i*.022,-.2165,1.224,.014,.006,.022,.002) for i in range(4)]
        for s in(-1,1): col(k,'dark'); k.tube([(s*.085,-.200,1.225),(s*.125,-.195,1.18),(s*.185,-.11,1.17),(s*.205,.02,1.19),(s*.185,.12,1.18)],.0125,8); col(k,'joint'); k.cyl((s*.082,-.198,1.23),(s*.094,-.199,1.215),.017,seg=12)
        # helmet: a white shell open at the face, a rim, two brow lamps
        hc=V(0,1.665,.012); HR=.19; P0,P1,T0,T1=math.pi/2-1.12,math.pi/2+1.12,.86,2.02; S=lambda p,t,r=HR:hc+Vector((-math.cos(p)*math.sin(t)*r,-math.sin(p)*math.sin(t)*r,math.cos(t)*r)); col(k,'cloth')
        def patch(p0,p1,t0,t1,n,m,r=HR):
            for i in range(n):
                for j in range(m): a,b=p0+(p1-p0)*i/n,p0+(p1-p0)*(i+1)/n; c,d=t0+(t1-t0)*j/m,t0+(t1-t0)*(j+1)/m; Q=[S(a,c,r),S(b,c,r),S(b,d,r),S(a,d,r)]; Q=[q for i_,q in enumerate(Q) if all((q-w).length>1e-5 for w in Q[:i_])]; len(Q)>2 and k.poly(Q,away=tuple(hc),smooth=True)
        patch(P1,P0+math.tau,.0,2.62,22,16); patch(P0,P1,0,T0,14,6); patch(P0,P1,T1,2.62,14,4)
        col(k,'joint'); R=[S(P0+(P1-P0)*i/16,T0,HR+.003) for i in range(17)]+[S(P1,T0+(T1-T0)*i/8,HR+.003) for i in range(1,9)]+[S(P1-(P1-P0)*i/16,T1,HR+.003) for i in range(1,17)]+[S(P0,T1-(T1-T0)*i/8,HR+.003) for i in range(1,9)]; k.tube([tuple(p) for p in R],.0115,8)
        col(k,'dark'); [k.box(hc.x+s*.165,-(.012+.075)-.0,hc.z+.066,.042,.055,.042,.006) for s in(-1,1)]; k.set(A,.6); [k.poly([S(math.pi*1.5-.09,.0+.12*j,HR+.0016),S(math.pi*1.5+.09,.12*j,HR+.0016),S(math.pi*1.5+.09,.12*(j+1),HR+.0016),S(math.pi*1.5-.09,.12*(j+1),HR+.0016)],away=tuple(hc),smooth=True) for j in range(1,1)]
        k.lathe([(0,0),(.052,0),(.052,.012),(.040,.020),(0,.020)],hc.x+HR-.006,hc.y+.02,hc.z-.02,seg=20,axis='x'); k.lathe([(0,0),(.052,0),(.052,-.012),(.040,-.020),(0,-.020)],hc.x-HR+.006,hc.y+.02,hc.z-.02,seg=20,axis='x')
        O=[k.build()]; rk_materials(); O=lean(cull(O,rays=48),8600); v=K('visor'); v.set((1,1,1)); m=14
        for i in range(18):
            for j in range(12): a,b=P0+(P1-P0)*i/18,P0+(P1-P0)*(i+1)/18; c,d=T0+(T1-T0)*j/12,T0+(T1-T0)*(j+1)/12; v.poly([S(a,c,HR-.004),S(b,c,HR-.004),S(b,d,HR-.004),S(a,d,HR-.004)],away=tuple(hc),smooth=True)
        o=v.build(); o.data.materials.clear(); o.data.materials.append(mat('goldvisor',(.50,.29,.075),.07,.85)); O.append(o); O.append(lit(lambda q:[q.box(hc.x+s*.165,-.087-.029,hc.z+.072,.030,.006,.030,.003) for s in(-1,1)],mat('lampw',(1,.93,.72),.3,0,.9)))
        w=mat('w',(.10,.11,.12),.6); O.append(hide_dot(words('HEARTBEAT',.017,side(0,-.2196,1.313,'-y'),w,res=1)) if 0 else hide_dot(words('THE COSMOS',.024,side(0,.2712,1.45,'+y'),mat('wh',(.93,.92,.88),.6))))
        b=K('foot'); b.set((.055,.058,.066),.42,.5); b.lathe([(0,0),(.36,0),(.37,.01),(.37,.035),(.355,.045),(0,.045)],0,-.03,0,seg=56); shift(O,0,0,.045-bounds(O)[0].z); O.append(b.build()); rk_materials(); finish(id,O,size=2048,shelf=512,ao=.55,ao_dist=.10,view=(-.75,-1.5,.35),boost=C0)
    return f
def helmet(id):
    """the duty helmet of the crews: shell, crest, ear pods, chin guard and a curved visor"""
    C=(5,-.3,0); R=(18,17.5,14.5); P=lambda u,y,z:Vector((z/100,y/100,u/100+.16)); k=K('helm'); acc=(.27,.075,.022)
    def ell(d,az0,az1,e0,e1,n,m,kk):
        q=lambda a,e:P(C[0]+(R[0]+d)*math.sin(e),C[1]-(R[1]+d)*math.cos(e)*math.cos(a),(R[2]+d)*math.cos(e)*math.sin(a)); c=P(*C)
        for i in range(n):
            for j in range(m):
                a,b=az0+(az1-az0)*i/n,az0+(az1-az0)*(i+1)/n; e,g=e0+(e1-e0)*j/m,e0+(e1-e0)*(j+1)/m; Q=[q(a,e),q(b,e),q(b,g),q(a,g)]; Q=[p for i_,p in enumerate(Q) if all((p-w).length>1e-5 for w in Q[:i_])]; len(Q)>2 and kk.poly([tuple(p) for p in Q],away=tuple(c),smooth=True)
        return q
    k.set((.105,.125,.150),.48,.15); ell(0,-math.pi,math.pi,-.93,math.pi/2,40,16,k)
    with K._P(k,Matrix.Translation(P(-8.4,-8.6,0))@Matrix.Diagonal((.115,.085,.062,1))): k.lathe([(math.cos(t) if abs(t)<1.57 else 0,math.sin(t)) for t in np.linspace(-math.pi/2,math.pi/2,11)],seg=28)
    k.set(acc,.45,.35); pts=[]
    for i in range(15): a=(-1+2*i/14)*1.25; pts.append(P(C[0]+(R[0]+.6)*math.cos(a),C[1]+(R[1]+.6)*math.sin(a),0))
    [k.beam(tuple(a),tuple(b+(b-a)*.06),.026,.013,up=tuple((a-P(*C)).normalized())) for a,b in zip(pts,pts[1:])]
    for s in(-1,1):
        k.set((.026,.032,.038),.8); c=P(1.5,2.5,0); x=s*(R[2]+.4)/100; k.lathe([(0,-.016*s),(.056,-.016*s),(.054,.010*s),(.048,.016*s),(0,.016*s)],x,c.y,c.z,seg=28,axis='x'); k.set(acc,.45,.35); k.lathe([(0,.016*s),(.036,.016*s),(.034,.021*s),(0,.021*s)],x,c.y,c.z,seg=24,axis='x'); k.set((.6,.61,.63),.3,.9); k.lathe([(0,.021*s),(.010,.021*s),(.010,.024*s),(0,.024*s)],x,c.y,c.z,seg=12,axis='x')
    k.set((.026,.032,.038),.8); c=P(-9.5,1,0); k.lathe([(.108,-.025),(.128,-.021),(.122,0),(.115,.021),(.105,.021)],0,c.y,c.z,seg=40); k.set(acc,.45,.35); c=P(-7.4,1,0); pr=[(.116+.007*math.cos(t),.007*math.sin(t)) for t in np.linspace(0,math.tau,9)]; k.lathe(pr,0,c.y,c.z,seg=40)
    k.set((.010,.012,.014),.35,.6); q=ell(.5,-1.22,1.22,-.72,.5,28,10,k); k.set((.62,.63,.65),.3,.9); [k.cyl(q(a,e),q(a,e)+(q(a,e)-P(*C)).normalized()*.004,.004,seg=8) for a in(-1.17,1.17) for e in(-.60,.38)]
    k.set((.04,.042,.046),.5,.4); c=P(15.2,-9.5,10.2); k.box(c.x,c.y+.004,c.z-.012,.016,.020,.022,.003); O=[k.build()]; rk_materials(); O=lean(cull(O,rays=48),2900); v=K('visor'); v.set((1,1,1)); ell(1.0,-1.12,1.12,-.62,.4,30,10,v); o=v.build(); o.data.materials.clear(); o.data.materials.append(mat('visor',(.030,.050,.070),.05,.5)); O.append(o); O.append(lit(lambda z:z.box(c.x,c.y-.0075,c.z-.0085,.010,.004,.014,.002),mat('amberlamp',(1,.52,.12),.3,0,1)))
    shift(O,0,0,.10-bounds(O)[0].z); b=K('stand'); b.tex('oak',(.30,.19,.125)); b.lathe([(0,0),(.150,0),(.156,.006),(.156,.028),(.148,.036),(0,.036)],seg=48); b.set((.60,.61,.63),.27,1); b.cyl((0,.01,.036),(0,.01,.20),.012,seg=16); b.cyl((0,.01,.095),(0,.01,.105),.085,.09,seg=32); O.append(b.build()); rk_materials(); finish(id,O,size=1024,shelf=448,ao=.5,ao_dist=.05,view=(-.8,-1.5,.35),boost=C0)
if __name__=='__main__': run({'cosmos-space-suit':suit('b8412c'),'cosmos-space-suit-teal':suit('2f8f8a'),'cosmos-duty-helmet':helmet})
