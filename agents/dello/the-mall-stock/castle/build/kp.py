# small Kingdom things that also stand on the tables and shelves. Every one: (c, x,y,z, size, how many sides)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kk import *
CLAY=(.36,.17,.095)
def jug(c,x,y,z,s=1,seg=28,mat='clay',col=CLAY,rz=0,seed=1,glaze=True):
    with c.at(x,y,z,rz=rz):
        w=wob(.02,seed); pr=[(0,.004),(.050,.004),(.058,0),(.063,.006),(.079,.05),(.086,.085),(.080,.125),(.062,.165),(.047,.192),(.044,.207),(.049,.228),(.055,.240),(.051,.243),(.044,.232),(.038,.206),(.036,.195),(0,.17)]
        if seg<20: pr=pr[2:15:1][::1]; pr=[(0,.004)]+pr+[(0,.18)]
        lip=lambda a,t:w(a,t)*(1+(.16*max(0,math.cos(a-math.pi))**8 if .62<t<.86 else 0))
        pr=[(r*s,h*s) for r,h in pr]
        c.rev(pr,0,0,0,seg,lip,mat,col=col)
        if glaze and mat=='clay':      # green glaze that ran down from the shoulder
            c.rev([(.0880*s,.075*s),(.0884*s,.088*s),(.0826*s,.126*s),(.0644*s,.166*s),(.0492*s,.193*s),(.0452*s,.207*s),(.0502*s,.228*s),(.0562*s,.2405*s)],0,0,0,seg,lambda a,t:(lip(a,.297+t*.39),(-.022*s*(.5+.5*math.sin(a*5+seed))-.012*s*math.sin(a*3+1) if t<.09 else 0)),'glaze',col=(.10,.17,.045))
        P=[(.043,0,.209),(.066,0,.221),(.090,0,.211),(.104,0,.182),(.105,0,.148),(.096,0,.116),(.079,0,.088)]; P=[tuple(v*s for v in q) for q in P]; P=curve(P,3) if seg>=20 else P; Rr=[(.012 if i in (0,len(P)-1) else .0092)*s for i in range(len(P))]
        c.pipe(P,Rr,8 if seg>=20 else 5,mat if mat!='clay' or not glaze else 'glaze',col if not glaze or mat!='clay' else (.12,.18,.055))
def jar(c,x,y,z,s=1,seg=28,col=CLAY,seed=2,lid=False):
    w=wob(.022,seed); pr=[(0,.006),(.085,.006),(.098,0),(.106,.010),(.155,.09),(.196,.19),(.203,.265),(.188,.36),(.142,.45),(.104,.50),(.100,.525),(.118,.552),(.121,.562),(.112,.566),(.094,.54),(.086,.50),(0,.47)]
    if seg<20: pr=[(0,.0),(.098,0),(.155,.09),(.198,.20),(.195,.32),(.142,.45),(.102,.51),(.120,.56),(.108,.562),(.09,.50),(0,.48)]
    c.rev([(r*s,h*s) for r,h in pr],x,y,z,seg,w,'clay',col=col)
    if seg>=20:
        for h,r in ((.215,.2015),(.345,.1945)): c.rev([(r*s,h*s-.004*s),(r*s+.004*s,h*s),(r*s,h*s+.004*s)],x,y,z,seg,w,'clay',col=tuple(v*.72 for v in col))
    if lid: c.rev([(.112*s,.567*s),(.13*s,.575*s),(.125*s,.592*s),(.03*s,.60*s),(.028*s,.62*s),(.036*s,.635*s),(0,.645*s)],x,y,z,seg,None,'oak')
def cup(c,x,y,z,s=1,seg=24,col=(.36,.355,.36)):
    c.rev([(r*s,h*s) for r,h in ((0,.003),(.030,.003),(.037,0),(.038,.004),(.030,.010),(.014,.018),(.010,.030),(.015,.040),(.010,.050),(.013,.058),(.030,.066),(.040,.082),(.044,.105),(.045,.130),(.0425,.131),(.040,.106),(.034,.082),(0,.074))],x,y,z,seg,None,'pewter',col=col)
def bowl(c,x,y,z,s=1,seg=32,mat='pewter',col=(.36,.355,.36),fill=None):
    c.rev([(r*s,h*s) for r,h in ((0,.004),(.040,.004),(.046,0),(.050,.004),(.074,.022),(.088,.043),(.098,.047),(.098,.050),(.086,.048),(.070,.026),(.046,.011),(0,.009))],x,y,z,seg,None,mat,col=col)
    if fill=='water': c.tex('water',(.05,.075,.08)); c.lathe([(.082*s,.040*s),(0,.040*s)],x,y,z,seg)
    if fill=='pottage':
        c.rev([(.081*s,.0385*s),(.05*s,.042*s),(0,.043*s)],x,y,z,seg,None,'bread',col=(.30,.24,.09)); R=random.Random(3)
        for i in range(26): a=i*2.4; q=.066*s*math.sqrt((i+.5)/26); g=R.choice([(.20,.34,.07),(.55,.24,.05),(.62,.52,.30),(.20,.34,.07)]); c.ball(x+math.cos(a)*q,y+math.sin(a)*q,z+.041*s,.0065*s*R.uniform(.8,1.4),1,1,.6,7,4,'plain',g)
def loaf(c,x,y,z,r=.13,seg=30,seed=0,cross=True,col=(.50,.27,.10)):
    c.rev([(0,.002),(r*.80,0),(r*.96,r*.08),(r*1.0,r*.24),(r*.93,r*.44),(r*.74,r*.64),(r*.45,r*.77),(r*.2,r*.815),(0,r*.82)],x,y,z,seg,wob(.07,seed),'bread',col=col)
    if cross:       # flour on top, and the slashes the baker cut
        c.rev([(r*.66,r*.700),(r*.45,r*.778),(r*.2,r*.825),(0,r*.83)],x,y,z,seg,lambda a,t:wob(.07,seed)(a,.72)*(1+.035*math.sin(a*3+seed)+.02*math.sin(a*5)),'bread',col=(.60,.385,.17))
        for k in range(2):
            a=seed+k*math.pi/2; d=Vector((math.cos(a),math.sin(a),0)); P=[Vector((x,y,z))+d*(r*.62*u)+Vector((0,0,r*(.848-.30*u*u))) for u in (-1,-.6,-.2,.2,.6,1)]; c.pipe(P,[r*.012,r*.05,r*.06,r*.06,r*.05,r*.012],6,'bread',(.80,.62,.36),flat=1)
def cheese(c,x,y,z,r=.16,h=.10,cut=True,rz=0):
    """a wheel with one wedge out"""
    n=36; k0=4 if cut else 0; pr=[(r*.93,0),(r*.985,h*.10),(r,h*.3),(r,h*.7),(r*.985,h*.90),(r*.93,h)]; A=lambda i:math.radians(rz)+i/n*math.tau; p=lambda R_,a,q:(x+math.cos(a)*R_,y+math.sin(a)*R_,z+q); rind=(.62,.40,.13); top=(.68,.48,.18); paste=(.86,.69,.33)
    for i in range(k0,n):
        for (r0,h0),(r1,h1) in zip(pr,pr[1:]): c.tex('cheese',rind); c.poly([p(r0,A(i),h0),p(r0,A(i+1),h0),p(r1,A(i+1),h1),p(r1,A(i),h1)],smooth=True)
        c.tex('cheese',top); c.poly([p(0,0,h),p(pr[-1][0],A(i),h),p(pr[-1][0],A(i+1),h)],smooth=True); c.poly([p(0,0,0),p(pr[0][0],A(i+1),0),p(pr[0][0],A(i),0)],smooth=True)
    if cut:
        c.tex('cheese',paste); c.poly([p(0,0,0),*[p(q,A(k0),g) for q,g in pr],p(0,0,h)][::-1]); c.poly([p(0,0,0),*[p(q,A(0),g) for q,g in pr],p(0,0,h)])
def wedge(c,x,y,z,r=.15,h=.10,rz=0,a=.62):
    with c.at(x,y,z,rz=rz):
        P=lambda R_,t,q:(math.cos(t)*R_,math.sin(t)*R_,q); m=5; c.tex('cheese',(.62,.40,.13))
        for i in range(m): t0,t1=-a/2+a*i/m,-a/2+a*(i+1)/m; c.poly([P(r,t0,.004),P(r,t1,.004),P(r,t1,h-.004),P(r,t0,h-.004)],smooth=True)
        c.tex('cheese',(.68,.48,.18)); c.poly([P(0,0,h),*[P(r*.985,-a/2+a*i/m,h) for i in range(m+1)]]); c.tex('cheese',(.86,.69,.33)); c.poly([P(0,0,0),P(r,-a/2,.004),P(r,-a/2,h-.004),P(0,0,h)]); c.poly([P(0,0,0),P(0,0,h),P(r,a/2,h-.004),P(r,a/2,.004)])
def chamberstick(c,x,y,z,h=.22,lit=True,seed=0,mat='iron'):
    q=h*.55; pr=[(0,.002),(.062,.002),(.070,0),(.072,.006),(.064,.013),(.030,.020),(.014,.030),(.011,.045),(.016,q*.62),(.011,q*.74),(.012,q-.022),(.030,q-.014),(.044,q-.004),(.046,q),(.040,q-.002),(.022,q-.008),(0,q-.008)]
    if mat=='iron': c.rev(pr,x,y,z,24,None,'iron',col=(1.1,1.05,1))
    else: c.rev(pr,x,y,z,24,None,mat,col=(.62,.40,.10))
    c.candle(x,y,z+q-.008,.0175,h-q+.008,lit,seed)
def scroll(c,a,b,r=.03,seg=18,col=(.74,.62,.40),tie=(.36,.03,.03)):
    """a rolled parchment: you can see the turns at its ends"""
    a,b=Vector(a),Vector(b); d=(b-a).normalized(); x=d.cross(Vector((0,0,1))).normalized(); y=x.cross(d); c.tex('parch',col); c.cyl(a,b,r,r,seg,caps=False)
    for e,sg in ((a,-1),(b,1)):
        P=[]; n=26
        for i in range(n+1): t=i/n; q=r*(1-.72*t); an=t*2.6*math.tau; P.append((q,an))
        c.tex('parch',tuple(v*.45 for v in col)); c.poly([e-d*sg*.004+(x*math.cos(k/seg*math.tau)+y*math.sin(k/seg*math.tau))*r*.98 for k in range(seg)],toward=e+d*sg)
        for (q0,a0),(q1,a1) in zip(P,P[1:]): f=lambda q,an:e+(x*math.cos(an)+y*math.sin(an))*q; c.tex('parch',col); c.poly([f(q0,a0),f(q1,a1),f(q1*.86,a1),f(q0*.86,a0)],toward=e+d*sg)
    if tie: m=(a+b)/2; c.set(tie,.7); c.cyl(m-d*.006,m+d*.006,r*1.04,r*1.04,seg,caps=False)
def table(c,l,d,h,boards=3,over=.0,z=0,tint=(1,1,1),peg=True):
    """trestle table as the game has it: splayed legs, a rail each side, and pegs"""
    c.planks(0,0,z+h-.045,l,d,.045,boards,'oak','x',gap=.004,tint=tint,wob=.001,ch=.005)
    for x in (-l/2+min(.3,l*.18),l/2-min(.3,l*.18)):
        c.slab(x,0,z+h-.105,.075,d-.10,.06,'timber',ch=.006)
        for s2 in (-1,1): c.board((x,s2*(d/2-.05),z),(x,s2*(d/2-.05-min(.18,d*.22)),z+h-.10),.07,.055,'timber',(1,0,0),ch=.006,taper=.92)
        c.slab(x,0,z+h*.30,.045,d-.20,.06,'timber',ch=.004)
        if peg:
            for y in (-d/2+.12,d/2-.12): c.tex('timber',(.5,.45,.4)); c.cyl((x,y,z+h-.004),(x,y,z+h+.0012),.010,seg=10)
    lx=l/2-min(.3,l*.18); c.board((-lx-.05,0,z+h*.30+.03),(lx+.05,0,z+h*.30+.03),.035,.075,'timber',ch=.004)
