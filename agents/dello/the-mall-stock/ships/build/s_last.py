# The last ships pieces: the news truck's cab opened up, the Valhalla Camp hall with its mast and dishes, the crash cabin cut open
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *; import random
C0=dict(letters=0,flank=0,stand=.45); PT='C:/Users/lilli/AI-Shared/projects/heartbeat-tv/pioneer-episode/space/tex/'
def screen(name,img,glow=.9):
    m=mat(name,(1,1,1),.25); nt=m.node_tree; b=prin(m); t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img,check_existing=True); nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=glow; return m
def torus(k,c,ax,R,r,seg=36,s2=10):
    c=Vector(c); ax=Vector(ax).normalized(); u=ax.orthogonal().normalized(); v=ax.cross(u); P=lambda i,j:c+(u*math.cos(i/seg*math.tau)+v*math.sin(i/seg*math.tau))*(R+r*math.cos(j/s2*math.tau))+ax*r*math.sin(j/s2*math.tau)
    for i in range(seg):
        m=c+(u*math.cos((i+.5)/seg*math.tau)+v*math.sin((i+.5)/seg*math.tau))*R
        for j in range(s2): k.poly([P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)],away=m,smooth=True)
def kit(fn,name,bev=0,seg=2):
    k=K(name); fn(k); o=k.build(); 
    if bev: bevel([o],bev,seg,35)
    return o
# ------------------------------------------------------------------ inside the news truck
def cab(id):
    """sizes from the film's own cab (pioneer-episode/space/meshgen.py, cab()): x forward, y right, z up, centimetres. Here the front looks to the left and the driver's side is open"""
    p=lambda x,y,z:Vector((-x/100,y/100,z/100-.55)); out=[]
    def bx(k,x,y,z,sx,sy,sz,b=.4): q=p(x,y,z); k.box(q.x,q.y,q.z-sz/200,sx/100,sy/100,sz/100,b/100)
    WH=lambda k:k.set((.80,.81,.83),.32); DK=lambda k:k.set((.035,.036,.040),.55); GR=lambda k:k.set((.13,.135,.145),.6); LG=lambda k:k.set((.42,.42,.41),.7); CH=lambda k:k.set((.62,.63,.65),.25,.9); RD=lambda k:k.set((.62,.012,.02),.4)
    def shell(k):
        GR(k); bx(k,75,0,58,450,226,6,.6); DK(k); bx(k,75,0,64,446,218,7,.4); [bx(k,75,y,67.6,440,3.2,1.0,.2) for y in range(-100,-22,9)]; [bx(k,75,y,67.6,440,3.2,1.0,.2) for y in range(26,104,9)]
        WH(k); bx(k,75,110,118,450,6,100,1); bx(k,75,-111,66,450,4,22,.8)                       # the driver's side is cut down to the sill
        bx(k,-15,110,200,270,6,70,1); bx(k,10,110,240,320,6,12,1); bx(k,-150,20,155,8,186,190,1.2); bx(k,-150,-92,96,8,38,72,1.2); bx(k,160,0,244,24,226,13,1.5)
        for s,z1 in((1,245),(-1,245)): k.beam(p(236,s*104,160),p(163,s*104,z1),.12,.085)
        LG(k); bx(k,70,106.2,118,300,1.6,78,1.5); GR(k); bx(k,150,104.6,112,74,2,40,2); DK(k); bx(k,120,101,134,58,8,6,2); bx(k,170,104,96,34,2,20,1); [bx(k,157+i*4.2,102.7,96,2,1,15,.2) for i in range(7)]; CH(k); bx(k,96,102.6,146,14,3,3,1); bx(k,205,102.6,150,3,3,3,.8)
        k.set((.30,.31,.33),.4,.6); [bx(k,x,106.9,200,1.2,1.2,66,.2) for x in(-120,-60,0,60)]; CH(k); k.cyl(p(150,104.5,228),p(100,104.5,228),.012,seg=10); [k.cyl(p(x,104.5,228),p(x,108,228),.010,seg=8) for x in(102,148)]
    out.append(kit(shell,'shell'))
    def dash(k):
        GR(k); k.prism([(-x/100,z/100-.55) for x,z in((196,112),(300,112),(300,156),(238,162),(205,158),(192,136))],-1.06,1.06,.02); DK(k); bx(k,265,0,90,70,212,44,2); bx(k,180,0,98,60,40,70,3)
        k.prism([(-x/100,z/100-.55) for x,z in((197,155),(236,160),(234,176),(218,181),(199,176))],-.83,-.21,.012)        # the hood over the dials
        LG(k); bx(k,193.4,-52,121,3,60,3,.5); bx(k,192,64,128,2.4,52,18,1.2); CH(k); bx(k,190.4,64,133,1.2,12,1.6,.3)
        DK(k); bx(k,196,8,143,8,34,22,1); [bx(k,191.6,x,138.5,1,8,4,.4) for x in(-3,8,19)]
        for y in(-96,40,92): DK(k); bx(k,197.5,y,148,6,17,9,.8); LG(k); [bx(k,194.2,y,144.8+i*2.4,.8,15,.7,.1) for i in range(4)]
        DK(k); k.cyl(p(178,-6,132),p(172,-6,152),.010,seg=8); k.cyl(p(172.4,-6,150),p(171,-6,156),.021,.017,seg=12); [k.lathe([(.040,0),(.046,.002),(.046,.012),(.040,.014)],p(166,8,0).x,.08,p(0,0,133).z,seg=18) for _ in(0,)]
    out.append(kit(dash,'dash'))
    def dials(k):
        for y,r in((-64,8.6),(-41,8.6),(-52.5,3.6)):
            c=p(198.3,y,168 if r>5 else 173); n=Vector((1,0,.06)).normalized(); CH(k); k.cyl(c,c+n*.006,(r+.7)/100,seg=24); k.set((.012,.014,.02),.3); k.cyl(c+n*.006,c+n*.0075,r/100,seg=24); u=Vector((0,1,0)); w=n.cross(u)
            k.set((.85,.86,.88),.4)
            for i in range(9): a=math.radians(-130+i*32.5); d=-w*math.cos(a)*-1+u*math.sin(a); q=c+n*.0085+d*(r*.80/100); k.beam(q-d*.007,q+d*.007,.0022,.0012,up=n)
            RD(k); a=math.radians(38 if y<-60 else -40); d=w*math.cos(a)+u*math.sin(a); k.beam(c+n*.0095,c+n*.0095+d*r*.0072,.0036,.0014,up=n); CH(k); k.cyl(c+n*.008,c+n*.013,.007,seg=10)
    out.append(kit(dials,'dials'))
    # lights on the panel: radio, warning lamps, the red LIVE key
    gl=lambda n,c,g=1.0:mat(n,c,.3,0,g)
    out.append(lit(lambda k:[bx(k,191.8,8,149.5,1,26,6,.3)],gl('radio',(.10,.75,.95),.8))); out.append(lit(lambda k:[bx(k,197.2,y,161.5,1,3,2,.3) for y in(-58,-52.5,-47)],gl('amber',(1,.45,.05),.9))); out.append(lit(lambda k:[bx(k,191.2,30,140,1.6,9,9,.8)],gl('livekey',(.95,.03,.03),.7))); out.append(hide_dot(words('LIVE',.030,side(p(190.2,30,140).x,p(190.2,30,140).y,p(190.2,30,140).z,'+x'),mat('livew',(.95,.95,.95),.4,0,.5),'letters')))
    # steering wheel and column
    def wheel(k):
        DK(k); c=p(200,-52,150); ax=(p(-1,0,.55)-p(0,0,0)).normalized(); torus(k,c,ax,.18,.019,40,10); k.cyl(c-ax*.02,p(234,-52,132),.035,.045,seg=14); k.cyl(c-ax*.018,c+ax*.012,.055,.048,seg=20)
        u=Vector((0,1,0)); w=ax.cross(u).normalized(); [k.beam(c+d*.04,c+d*.175,.034,.014,up=ax) for d in(u,-u,w if w.z<0 else -w)]; RD(k); k.cyl(c+ax*.012,c+ax*.0145,.026,seg=18); DK(k); [k.beam(c-ax*.05+s*u*.03,c-ax*.03+s*u*.21+Vector((0,0,.02)),.016,.012,up=ax) for s in(-1,1)]
    out.append(kit(wheel,'wheel'))
    def pedals(k): DK(k); [k.beam(p(226,y,72),p(214,y,88),.075,.012) for y in(-44,-60)]
    out.append(kit(pedals,'pedals'))
    # the seats: soft shapes with a red stripe
    for s in(-1,1):
        y=s*52
        def base(k): DK(k); bx(k,78,y,74,46,34,16,1); bx(k,78,y,82,58,46,4,1.2); CH(k); [k.cyl(p(32,y+q*8,190),p(35,y+q*8,203),.008,seg=8) for q in(-1,1)]
        out.append(kit(base,'seatbase'))
        t=math.radians(14); T_=lambda M:Matrix.Translation(p(40,y,150))@Matrix.Rotation(t,4,'Y')
        def soft_(k):
            k.set((.055,.075,.13),.92); q=p(78,y,95); k.box(q.x,q.y,q.z-.075,.62,.34,.17,.0); [k.box(q.x,q.y+d*.215,q.z-.075,.62,.095,.21,.0) for d in(-1,1)]
            with k._P(k,T_(0)): k.box(0,0,-.46,.135,.32,.90,0); [k.box(-.022,d*.205,-.44,.165,.100,.80,0) for d in(-1,1)]
            with k._P(k,Matrix.Translation(p(30,y,206))@Matrix.Rotation(t*.6,4,'Y')): k.box(0,0,-.115,.115,.30,.23,0)
        o=kit(soft_,'seat',.034,3); out.append(o)
        def trim(k):
            RD(k)
            with k._P(k,T_(0)): k.box(-.0690,0,-.40,.006,.045,.80,.001); k.box(.0690,0,-.40,.006,.045,.80,.001)
            k.set((.012,.012,.014),.7); k.tube([p(26,y+s*31,196),p(44,y+s*30,150),p(62,y+s*30,112),p(66,y+s*30,92)],.012,6); CH(k); bx(k,66,y+s*30,92,5,3,7,.6)
        out.append(kit(trim,'trim'))
        out.append(hide_dot(words('HBN',.075,Matrix.Translation(p(30,y,206))@Matrix.Rotation(t*.6,4,'Y')@Matrix.Translation((.0590,0,0))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'),mat('stitch',(.85,.85,.83),.7),'letters')))
    # the three monitors: signal on the dash, track over the wheel, sound on the wall
    def monitor(i,c,w,h,f):
        n=(p(*f)-p(0,0,0)).normalized(); r=Vector((0,0,1)).cross(n).normalized(); u=n.cross(r); M=Matrix((r,u,n)).transposed().to_4x4(); M.translation=p(*c); w/=100; h/=100
        def case(k):
            DK(k)
            with k._P(k,M): k.box(0,0,-.035,w+.045,h+.045,.036,.007); k.box(0,0,-.055,w*.6,h*.6,.022,.006); GR(k); [k.box(s*(w/2+.012),0,.0005,.018,h+.04,.006,.002) for s in(-1,1)]; [k.box(0,s*(h/2+.012),.0005,w+.04,.018,.006,.002) for s in(-1,1)]
        out.append(kit(case,'case')); k=K('screen%d'%i); k.set((1,1,1)); k.poly([(-w/2,-h/2,.0022),(w/2,-h/2,.0022),(w/2,h/2,.0022),(-w/2,h/2,.0022)],uv=[(0,0),(1,0),(1,1),(0,1)],toward=(0,0,9)); o=k.build(smooth=False); o.data.transform(M); o.data.materials.clear(); o.data.materials.append(screen('mon%d'%i,PT+'T_Mon%d.png'%i)); out.append(o); return M
    monitor(1,(214,56,176),34,21.5,(-1,-.34,.30)); monitor(2,(150,-66,222),33,20.6,(-1,-.30,-.22)); monitor(3,(118,97,198),36,22.5,(-.42,-1,.03))
    def arms(k):
        DK(k); k.cyl(p(221,57,158),p(218,56.5,168),.014,seg=10); k.cyl(p(221,57,157),p(221,57,160),.05,seg=18); k.cyl(p(154,-65,234),p(156,-65,239),.012,seg=10); k.cyl(p(156,-65,237),p(156,-65,240),.04,seg=16); k.beam(p(119,100,198),p(119,107,198),.05,.05)
        k.set((.014,.014,.016),.55)
        for a,b,sag in(((219,64,170),(150,88,240),15),((153,-58,214),(158,-20,238),7),((158,-20,238),(158,60,239),4),((121,101,190),(60,104,150),12),((60,104,150),(-60,104,140),10),((-60,104,140),(-104,70,165),12)):
            a,b=Vector(a),Vector(b); k.tube([p(*(a.lerp(b,t)-Vector((0,0,sag*math.sin(math.pi*t))))) for t in[i/9 for i in range(10)]],.0085,7)
    out.append(kit(arms,'arms'))
    # the rack behind the seats
    R=random.Random(3)
    def rack(k):
        k.set((.055,.057,.062),.5); bx(k,-140,0,150,3,160,172,.5); [bx(k,-120,s*79,150,42,4,172,.6) for s in(-1,1)]; bx(k,-120,0,235,44,164,4,.8); bx(k,-120,0,66,44,164,6,.8); CH(k); [[bx(k,-98.6,s*78.6,z,.8,2.4,1.6,.1) for z in range(76,232,12)] for s in(-1,1)]
        for j in range(5):
            z=85+j*32; k.set([(.16,.165,.175),(.10,.105,.115)][j%2],.45,.3); bx(k,-118,0,z,38,152,26,.8); CH(k); [k.tube([p(-98.5,s*70,z-8),p(-94.5,s*70,z-7),p(-94.5,s*70,z+7),p(-98.5,s*70,z+8)],.008,6) for s in(-1,1)]; DK(k)
            if j in(0,3): [bx(k,-98.6,-20+q*8,z,1,3,17,.3) for q in range(8)]
            elif j==1: [[(k.cyl(p(-98.8,-50+q*13,z+w_*6),p(-96.4,-50+q*13,z+w_*6),.026 if w_<0 else .018,.022 if w_<0 else .015,seg=12)) for q in range(6)] for w_ in(-1,1)]
            elif j==2: bx(k,-98.6,-34,z,1.2,46,19,.6); [k.cyl(p(-98.8,8+q*11,z),p(-96,8+q*11,z),.032,.027,seg=16) for q in range(4)]
            else: [bx(k,-98.6,-44+q*11,z,1.2,8,10,.5) for q in range(9)]
    out.append(kit(rack,'rack')); G=[(-98,y,z) for z,ys in((85,(50,54,58)),(181,(48,52,56,60)),(117,(40,46)),(213,(-52,))) for y in ys]
    out.append(lit(lambda k:[bx(k,-97.9,y,z+5,1.2,1.8,1.8,.2) for _,y,z in G[::2]],gl('ledg',(.05,.95,.25),1.0))); out.append(lit(lambda k:[bx(k,-97.9,y,z+5,1.2,1.8,1.8,.2) for _,y,z in G[1::2]],gl('leda',(1,.40,.04),1.0))); k=K('rackscreen'); k.set((1,1,1)); a=p(-97.8,-34,149); k.poly([(a.x*1,a.y+s*.205,a.z+t*.08) for s,t in((1,-1),(-1,-1),(-1,1),(1,1))],uv=[(1,0),(0,0),(0,1),(1,1)],toward=(-9,a.y,a.z)); o=k.build(smooth=False); o.data.materials.clear(); o.data.materials.append(screen('mon3b',PT+'T_Mon3.png')); out.append(o)
    # the coffee is still there, and the outside wears the livery
    def cup(k): q=p(166,8,0); k.set((.88,.88,.86),.4); k.lathe([(.026,0),(.034,.098),(.036,.100),(.033,.100),(.0325,.092),(0,.092)],q.x,q.y,p(0,0,134).z,seg=20); RD(k); k.lathe([(.0292,.030),(.0296,.030),(.0322,.066),(.0318,.066)],q.x,q.y,p(0,0,134).z,seg=20); k.set((.045,.018,.008),.1); k.lathe([(.0326,.093),(0,.0935)],q.x,q.y,p(0,0,134).z,seg=20)
    out.append(kit(cup,'cup'))
    y=1.1312; blue=mat('hbnblue',(.008,.045,.40),.35); red=mat('hbnred',(.62,.007,.018),.35)
    for m,z0,z1 in((blue,92,104),(red,106,114)): k=K('stripe'); k.set((1,1,1)); k.poly([(-3.0,y,z0/100-.55),(1.5,y,z0/100-.55),(1.5,y,z1/100-.55),(-3.0,y,z1/100-.55)],toward=(0,9,1)); o=k.build(smooth=False); o.data.materials.clear(); o.data.materials.append(m); out.append(o)
    out.append(hide_dot(words('HBN',.42,side(.95,y,1.42,'+y'),blue,'letters'))); out.append(hide_dot(words('HEARTBEAT NEWS',.13,side(-.05,y,1.50,'+y'),mat('ink',(.014,.018,.026),.4),'letters'))); out.append(hide_dot(words('LIVE',.13,side(-.05,y,1.30,'+y'),red,'letters')))
    out+=[hide_dot(words('HBN',.62,side(1.5412,-.20,1.36,'+x'),blue,'letters')),hide_dot(words('HEARTBEAT NEWS',.155,side(1.5412,-.20,.92,'+x'),mat('ink',(.014,.018,.026),.4),'letters'))]
    for m,z0,z1 in((blue,92,104),(red,106,114)): k=K('stripe'); k.set((1,1,1)); k.poly([(1.5412,-.73,z0/100-.55),(1.5412,1.13,z0/100-.55),(1.5412,1.13,z1/100-.55),(1.5412,-.73,z1/100-.55)],toward=(9,0,1)); o=k.build(smooth=False); o.data.materials.clear(); o.data.materials.append(m); out.append(o)
    rk_materials(); finish(id,out,size=2048,shelf=1024,ao=.55,ao_dist=.35,view=(.55,-1.5,.62),boost={'letters':0,'screen1':2.2,'screen2':2.2,'screen3':2.2,'rackscreen':1.6,'dials':1.9,'shell':.62,'rack':.8})
# ------------------------------------------------------------------ Valhalla Camp's hall, mast and dishes
def valhalla(id):
    import s_cosmos; H=s_cosmos.ground('callisto',(-26,10,-106,-78),m=1.2); G=1/32; lo,hi=bounds(H); print('DBG hall',[round(v,2) for v in lo],[round(v,2) for v in hi]); move(H,Matrix.Translation((-9.5,6,0))); out=list(H)
    ice=lambda k:k.set((.50,.49,.56),.85); st=lambda k:k.set((.60,.62,.66),.38,.75); dk=lambda k:k.set((.085,.088,.10),.5,.6); con=lambda k:k.set((.40,.41,.46),.85)
    def bowl(k,c,r,tilt,turn,depth=.30,seg=36):
        """a listening dish that is really a bowl: skin, back ribs, rim, a three-legged feed horn, a yoke"""
        M=Matrix.Translation(c)@Matrix.Rotation(math.radians(turn),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X'); N=8; f=lambda q:depth*r*q*q
        with k._P(k,M):
            k.set((.78,.80,.84),.42); k.lathe([(r*i/N,f(i/N)) for i in range(N+1)],seg=seg); k.set((.46,.48,.52),.5,.3); k.lathe([(r*i/N,f(i/N)-.10-.10*(1-i/N)) for i in range(N,-1,-1)],seg=seg); st(k); k.lathe([(r-.02,f(1)-.12),(r+.10,f(1)-.10),(r+.10,f(1)+.05),(r-.02,f(1)+.05)],seg=seg)
            k.set((.36,.38,.42),.5,.4)
            for i in range(12):
                a=i/12*math.tau; P=[Vector((r*q*math.cos(a),r*q*math.sin(a),f(q)-.22-.16*(1-q))) for q in(.12,.4,.7,.97)]; [k.beam(p_,q_,.09,.20,up=(0,0,1)) for p_,q_ in zip(P,P[1:])]
            fz=r*.78; dk(k); [k.cyl((r*.72*math.cos(a),r*.72*math.sin(a),f(.72)),(.10*math.cos(a),.10*math.sin(a),fz),.055,seg=6) for a in(.5,.5+math.tau/3,.5+2*math.tau/3)]; k.cyl((0,0,fz-.35),(0,0,fz+.25),.26,.20,seg=14); k.lathe([(0,-.55),(.30,-.55),(.42,-.30),(.42,0),(0,0)],0,0,-.05,seg=16)
    lamps=[]
    def dishes(k):
        for (x,y),pad,r,tilt,turn in(((16.5,-10.5),9.4,4.4,42,18),((26.0,1.5),6.8,2.9,34,-28)):
            con(k); k.box(x,y,0,pad,pad,.6,.12); k.set((.72,.55,.12),.6); [k.box(x+s*(pad/2-.45),y,.6,.18,pad-1.0,.012) for s in(-1,1)]; h=r*.78+.6; dk(k); k.cyl((x,y,.55),(x,y,h*.72),r*.17,r*.13,seg=18); k.cyl((x,y,h*.70),(x,y,h*.80),r*.22,seg=18); [k.beam(Vector((x,y,h*.74))+Matrix.Rotation(math.radians(turn),3,'Z')@Vector((s*r*.20,0,0)),Vector((x,y,h+.18*r))+Matrix.Rotation(math.radians(turn),3,'Z')@Vector((s*r*.20,0,0)),.16*r**.5,.26*r**.5) for s in(-1,1)]
            bowl(k,(x,y,h+.10*r),r,tilt,turn); st(k); k.box(x+pad*.32,y-pad*.34,.6,1.3,.8,1.5,.08); q=Vector((x,y,h+.10*r))+(Matrix.Rotation(math.radians(turn),3,'Z')@Matrix.Rotation(math.radians(tilt),3,'X'))@Vector((0,0,r*.78+.45)); lamps.append((q,.20))
    out.append(kit(dishes,'dishes'))
    def mast(k):
        x,y=22.5,14.5; con(k); k.box(x,y,0,2.6,2.6,.5,.08); H_=26; w=lambda z:.78-.50*z/H_; dk(k)
        for sx in(-1,1):
            for sy in(-1,1): k.beam((x+sx*w(0),y+sy*w(0),.4),(x+sx*w(H_),y+sy*w(H_),H_),.11,.11)
        for i in range(13):
            z0,z1=.5+i*1.96,.5+(i+1)*1.96; a,b=w(z0),w(z1); s=1 if i%2 else -1; [k.beam((x+q*a,y-s*a,z0),(x+q*b,y+s*b,z1),.055,.055) for q in(-1,1)]; [k.beam((x-s*a,y+q*a,z0),(x+s*b,y+q*b,z1),.055,.055) for q in(-1,1)]
            if i%2==0: k.set((.62,.10,.05) if i%4==0 else (.80,.80,.80),.5); [k.beam((x+q*b,y-b,z1),(x+q*b,y+b,z1),.10,.10) for q in(-1,1)]; [k.beam((x-b,y+q*b,z1),(x+b,y+q*b,z1),.10,.10) for q in(-1,1)]; dk(k)
        k.cyl((x,y,H_),(x,y,H_+1.6),.05,seg=6); bowl(k,(x-.95,y-.55,21),1.0,80,-28,.32,20); bowl(k,(x+.85,y-.65,16.5),.72,80,30,.32,18); [k.cyl((x,y,22),(x+6.2*math.cos(a),y+6.2*math.sin(a),.2),.035,seg=5) for a in(.75,2.85,4.9)]; con(k); [k.box(x+6.2*math.cos(a),y+6.2*math.sin(a),0,.8,.8,.35,.05) for a in(.75,2.85,4.9)]; lamps.append((Vector((x,y,H_+1.75)),.30))
    out.append(kit(mast,'mast'))
    def ground_(k):      # old blue-violet ice with the camp's worn ways on it
        import mathutils.noise as mn; X0,X1,Y0,Y1=-28.5,32,-21,23; nx,ny=30,22; Z=lambda i,j:-.05 if i in(0,nx) or j in(0,ny) else -.02+.10*mn.noise((i*.7,j*.7,3)); ice(k)
        for i in range(nx):
            for j in range(ny): P=[(X0+(X1-X0)*a/nx,Y0+(Y1-Y0)*b/ny,Z(a,b)) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]; k.poly(P,toward=(P[0][0],P[0][1],99),smooth=True)
        k.box((X0+X1)/2,(Y0+Y1)/2,-.9,X1-X0,Y1-Y0,.84,.1); k.set((.27,.27,.31),.9); k.box(-9.5,-14,.06,5,13.5,.05); k.box(1.5,-16.5,.055,27,4.6,.05)
        k.set((.72,.55,.12),.5,.3); k.tube([(-1.6,8,1.0),(9,15.5,1.0),(21.2,14.8,1.0)],.10,6); k.set((.12,.26,.55),.5,.3); k.tube([(-1.6,7.4,.8),(9.2,14.9,.8),(21.2,14.2,.8)],.09,6); dk(k); [k.box(-1.6+a*22.8,8+7.2*min(1,a*2),0,.26,.26,1.0) for a in(.1,.28,.46,.64,.82)]
        R=random.Random(4); k.set((.60,.60,.68),.8)
        for i in range(34):
            x,y,s=R.uniform(X0+1,X1-1),R.uniform(Y0+1,Y1-1),R.uniform(.2,.75)
            if -28<x<9 and -13<y<16 or math.hypot(x-16.5,y+10.5)<7 or math.hypot(x-26,y-1.5)<5.5 or math.hypot(x-22.5,y-14.5)<2 or y<-12: continue
            k.lathe([(s,0),(s*.8,s*.5),(s*.35,s*.8),(0,s*.85)],x,y,0,seg=6,smooth=False)
        for x,y,c in((4.4,-12.2,(.5,.44,.26)),(5.3,-12.6,(.3,.28,.4)),(4.9,-11.4,(.35,.4,.48))): k.set(c,.5,.2); k.lathe([(0,0),(.34,0),(.36,.05),(.36,.95),(.34,1.0),(0,1.0)],x,y,.05,seg=12)
    out.append(kit(ground_,'ground')); rk_materials(); red=mat('redlamp',(1,.05,.03),.3,0,1.2)
    out.append(lit(lambda k:[k.lathe([(0,-r),(r*.7,-r*.7),(r,0),(r*.7,r*.7),(0,r)],*q,seg=10) for q,r in lamps],red)); out=cull(out,keep=('ground','lamps')); out=lean(out,13500)
    move(out,Matrix.Scale(G,4)); S=onboard(out,'VALHALLA CAMP','CALLISTO  1:32',h=.07,pad=.05); finish(id,out+S,size=2048,shelf=1024,ao=.6,ao_dist=.10,view=(-.75,-1.5,.62),boost={**C0,'ground':.45,'dishes':1.2,'mast':1.1})
# ------------------------------------------------------------------ the crash cabin, cut open
def wreck(id):
    """x = the cabin's width, y = its length, z = up, metres, until it is turned: the side at +x is cut away so the seats show"""
    XR,XW,ZW,ZR=.55,2.90,.62,2.35; A=bring('cabinwreck',0)
    skin=lambda o:any(q in o.name for q in('hull','wall','ceil','glass'))
    # what hung from the part of the roof and the wall that goes away, goes away with it
    A=prune(A,lambda a,b,o:(a[2]>1.15 and (a[0]+b[0])/2>XR-.25) or (a[0]>2.25 and a[2]>.5))
    for o in A:
        bm=bmesh.new(); bm.from_mesh(o.data)
        for co,no in(((XR,0,0),(1,0,0)),((XW,0,0),(1,0,0)),((0,0,ZW),(0,0,1)),((0,0,ZR),(0,0,1))): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no)
        bad=[f for f in bm.faces for c in(f.calc_center_median(),) if (c.x>XW and c.z>ZW) or (c.x>XR and c.z>ZR)]; bmesh.ops.delete(bm,geom=bad,context='FACES'); bm.to_mesh(o.data); bm.free()
    A=[o for o in A if len(o.data.polygons)]; A=prune(A,lambda a,b,o:(a[2]>1.6 and a[0]>XR-.02) or (a[0]>2.6 and a[2]>.63))
    def edge(k):      # the cut itself, painted red like a museum cutaway
        k.set((.55,.03,.025),.5); k.box(3.245,-1.05,.585,.40,25.7,.045,.008); k.box(.545,8.0,3.10,.05,7.6,.47,.008); k.box(.545,-6.85,3.10,.05,14.1,.47,.008)
    A.append(kit(edge,'edge'))
    def sand(k):
        import mathutils.noise as mn; X0,X1,Y0,Y1=-6.4,6.6,-17.6,18.6; nx,ny=26,72; H=lambda x,y:-.17+.16*mn.noise((x*.35,y*.30,1))+.07*mn.noise((x*1.3,y*1.2,5))+.42*math.exp(-((abs(x)-4.35)/.85)**2)*(.55+.45*mn.noise((x*.5,y*.45,9)))*(1 if -15<y<15 else max(0,1-(abs(y)-15)/2.4))-.10*math.exp(-(x/2.2)**2)
        P=lambda i,j:(X0+(X1-X0)*i/nx,Y0+(Y1-Y0)*j/ny,-.5 if i in(0,nx) or j in(0,ny) else H(X0+(X1-X0)*i/nx,Y0+(Y1-Y0)*j/ny)); k.set((.40,.165,.075),.95)
        for i in range(nx):
            for j in range(ny): q=[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)]; k.poly(q,toward=(q[0][0],q[0][1],99),smooth=True)
        k.box((X0+X1)/2,(Y0+Y1)/2,-1.0,X1-X0,Y1-Y0,.52,.08); R=random.Random(6)
        for _ in range(38):
            x,y,r=R.choice((-1,1))*R.uniform(3.9,6.0),R.uniform(-16.6,17.4),R.uniform(.10,.36); k.set((.30,.13,.07) if R.random()<.6 else (.22,.12,.085),.9); k.lathe([(r,-.1),(r*.95,r*.35),(r*.5,r*.72),(0,r*.8)],x,y,H(x,y),seg=7,smooth=False)
    S0=kit(sand,'sand'); A=cull(A+[S0],keep=('edge','sand')); A=lean([o for o in A if o is not S0],15500)+[S0]
    move(A,Matrix.Rotation(math.radians(-90),4,'Z')@Matrix.Scale(1/16,4)); B=onboard(A,'CRASH CABIN','THE COSMOS  1:16',h=.06,pad=.035); lo,hi=bounds(A); print('DBG cabin',[round(v,2) for v in lo],[round(v,2) for v in hi])
    finish(id,A+B,size=2048,shelf=1024,ao=.55,ao_dist=.08,view=(-.55,-1.5,.72),boost={**C0,'sand':.42,'fabric':1.5,'edge':.7})
if __name__=='__main__': run({'tv-news-truck-inside':cab,'cosmos-valhalla-camp':valhalla,'cosmos-crash-cabin':wreck})
