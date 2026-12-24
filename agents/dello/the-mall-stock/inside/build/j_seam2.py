# The Seam Room, last pieces: the workshop side of the main room (room.js buildSideB, buildSideA's floor lamp) and what was left of the kitchen (kitchen.js: fridge, open shelf).
# The room draws these as plain boxes; here they keep the room's sizes, places and colours and get joints, screws, edges and grain.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
def mats():
    for n,st in (('woodx',(.7,15,15)),('woody',(15,.7,15)),('woodz',(15,15,.7))): M(n,.46,var=.17,vs=6,stretch=st)
    M('ironx',.42,.85,var=.10,vs=30); M('blk',.45,var=.05,vs=20); M('brassy',.26,1,var=.06,vs=20); M('ssteel',.30,.92,var=.05,vs=9,stretch=(14,14,.5)); M('ssteelx',.30,.92,var=.05,vs=9,stretch=(.5,14,14)); M('cream',.5,var=.03,vs=9); M('china',.16,var=.03,vs=14); M('enamel',.2,var=.04,vs=16); M('bark',.95,var=.42,vs=9,stretch=(.35,3,3)); M('cloth',.9,var=.05,vs=60); M('lamp',.4,emit=1.6); M('shade',.9,var=.05,vs=90,stretch=(1,1,.15),emit=.62)
def rings(out='rings.png'): return text([],420,420,out,bg='#c49a62',extra="""
import random as R,math; R.seed(4)
for r in range(208,4,-9):
    q=R.randint(-14,14); d.ellipse([210-r,210-r+q/4,210+r,210+r+q/4],fill=(196+q,152+q,98+q),outline=(150+q,106+q,60+q),width=2)
d.ellipse([0,0,419,419],outline=(74,50,32),width=16)
for a in (.4,2.1,4.0): d.line([(210,210),(210+150*math.cos(a),210+150*math.sin(a))],fill=(128,88,50),width=3)
""")
def screw(k,p,axis,r=.006,mat='ironx',col='#6a6d70'): k.m(mat,col); k.turn([(r*1.05,0),(r,r*.35),(0,r*.42)],p,axis=axis,seg=10)
MAPLE,OAK='#c89c6a','#9c6f45'
# ---------------------------------------------------------------- the workbench
@thing('seam-workbench',(-.55,-1.4,.6),1.05,size=2048,shelf=640,tris_max=6800,ao_dist=.2)
def a():
    mats(); r=random.Random(12); k=S('bench'); T_=.92; H=.075
    k.m('woodx','#7d5a36'); k.box(0,0,T_-H+.004,1.994,.742,H-.010)       # the dark glue lines between the strips
    n=9; w=.75/n
    for i in range(n):       # top: maple strips glued edge to edge, their ends staggered
        x=-1.0; y=-.375+w*(i+.5); cut=r.uniform(.35,.95)
        while x<.999: L=min(cut,1.0-x); L=1.0-x if 1.0-x-L<.22 else L; k.m('woodx',mix(hx(MAPLE,.86),hx('#d9b483'),r.random())); k.box(x+L/2,y,T_-H,L-.0016,w-.0016,H,.0022 if i in (0,n-1) else 0); x+=L; cut=r.uniform(.55,1.05)
    for sx in (-1,1):       # legs, end rails and a back that carries the tool board
        for sy in (-1,1): k.m('woodz',mix(hx(OAK),hx('#8a6038'),r.random())); k.rbox((sx*.92,sy*.30,(T_-H)/2),(.085,.085,T_-H),.005,1)
        k.m('woody','#8f6540'); k.rbox((sx*.92,0,.215),(.045,.52,.085),.004,1); k.rbox((sx*.92,0,.79),(.045,.52,.10),.004,1)
        for sy in (-1,1):
            for z in (.20,.23,.77,.81): screw(k,(sx*(.92+.0425),sy*.30+(.012 if z in (.20,.77) else -.012),z),(sx,0,0))
    k.m('woodx','#8f6540'); k.rbox((0,-.317,.785),(1.76,.030,.115),.004,1); k.rbox((0,.317,.785),(1.76,.030,.115),.004,1); k.rbox((0,-.30,.205),(1.76,.045,.075),.004,1); k.rbox((0,.30,.205),(1.76,.045,.075),.004,1)
    for i in range(5): k.m('woodx',mix(hx(OAK),hx('#b08250'),r.random())); k.box(0,-.232+i*.116,.243,1.75,.110,.020,.002)
    # the vise at the left end: two iron rods, a big screw, a maple jaw and a sliding handle
    vx=-.72; k.m('ironx','#595e62'); k.rbox((vx,-.385,.845),(.25,.022,.105),.004,1); k.m('woodx','#b98a58'); k.rbox((vx,-.475,.852),(.26,.040,.130),.006,2); k.m('ironx','#62676b'); k.rbox((vx,-.502,.842),(.19,.014,.085),.005,1)
    k.turn([(0,0),(.034,0),(.036,.006),(.030,.020),(.022,.026),(.022,.062),(0,.064)],(vx,-.508,.832),axis=(0,-1,0),seg=20); k.m('ironx','#8c9094'); k.cyl((vx,-.38,.832),(vx,-.50,.832),.0135,.0135,14); [k.cyl((vx+s*.075,-.38,.832),(vx+s*.075,-.507,.832),.009,.009,12) for s in (-1,1)]
    for i in range(9): k.turn([(.0135,-.003),(.0165,0),(.0135,.003)],(vx,-.40-.006*i,.832),axis=(0,1,0),seg=12)
    k.m('ironx','#9a9ea2'); k.cyl((vx-.155,-.552,.832),(vx+.135,-.552,.832),.0075,.0075,10); [k.ball((vx+x,-.552,.832),.0135,12,8) for x in (-.157,.137)]
    [screw(k,(vx+sx*.105,-.4965,.852+sz*.045),(0,-1,0),.005) for sx in (-1,1) for sz in (-1,1)]
    # the bench's own label
    f=text([('WORKBENCH',.46,.36,None),('set a log here',.24,.74,'#6b4a2c')],1000,290,'wb.png',bg='#efe3c8',fg='#3a281a',font='georgiab.ttf',extra="d.rectangle([12,12,w-12,h-12],outline=(122,86,50),width=6)"); M('lab',.6,img=f); k.m('brassy','#b8913f'); k.rbox((.36,-.334,.785),(.355,.005,.112),.002,1); k.m('lab'); k.face([(.19,-.3372,.735),(.53,-.3372,.735),(.53,-.3372,.835),(.19,-.3372,.835)],[(0,0),(1,0),(1,1),(0,1)]); [screw(k,(.36+s*.172,-.3365,.785),(0,-1,0),.0032,'brassy','#caa45a') for s in (-1,1)]
    # a log set down on it: bark, sawn ends
    M('ring',.8,img=rings()); k.m('bark','#5d4431'); L=.46; R=.083; c0=Vector((.33,-.02,T_+R*.985)); ax=Vector((math.cos(.22),math.sin(.22),0)); s_=Vector((-ax.y,ax.x,0)); G=[]; ns=20
    for i in range(9): t=i/8-.5; G.append([c0+ax*(t*L)+(s_*math.cos(j/ns*T)+Vector((0,0,1))*math.sin(j/ns*T))*R*(1+.045*noise.noise(Vector((t*3,math.cos(j/ns*T)*2.2,math.sin(j/ns*T)*2.2)))) for j in range(ns)])
    k.grid(G,cv=True); k.m('ring')
    for e,sg in ((0,-1),(8,1)): q=G[e] if sg>0 else G[e][::-1]; k.face(q,[(.5+(p-(c0+ax*(sg*L/2))).dot(s_)/R*.47,.5+(p.z-c0.z)/R*.47) for p in q])
    k.m('woodx','#a87a4a'); [k.beam(tuple(c0+ax*x+s_*(q*.075)-Vector((0,0,R*.985-.012))),tuple(c0+ax*x+s_*(q*.155)-Vector((0,0,R*.985-.012))),.045,.024) for x in (-.13,.13) for q in (-1,1)]
    # tool board on two posts
    f=text([],1800,900,'peg.png',bg='#b9946a',extra="""
import random as R; R.seed(3)
for i in range(2600): x,y=R.randint(0,w),R.randint(0,h); c=R.randint(-9,9); d.line([(x,y),(x+R.randint(8,60),y)],fill=(185+c,148+c,106+c),width=1)
for i in range(44):
    for j in range(21): x,y=40+i*40,50+j*40; d.ellipse([x-6,y-6,x+6,y+6],fill=(70,50,32))
"""); M('peg',.85,img=f); yb=.408
    for sx in (-1,1): k.m('woodz','#a87a4a'); k.rbox((sx*.82,.4275,1.07),(.06,.040,2.14),.004,1)
    k.m('woodx','#a5825c'); k.box(0,yb-.006,1.20,1.80,.012,.90); k.m('peg'); y=yb-.0125; k.face([(-.90,y,1.20),(.90,y,1.20),(.90,y,2.10),(-.90,y,2.10)],[(0,0),(1,0),(1,1),(0,1)]); k.m('woodx','#8f6540'); [k.rbox((0,yb-.008,z),(1.84,.024,.035),.003,1) for z in (1.195,2.105)]; k.m('woodz','#8f6540'); [k.rbox((s*.905,yb-.008,1.65),(.035,.024,.945),.003,1) for s in (-1,1)]
    y=yb-.0125; hook=lambda x,z:(k.m('ironx','#9a9ea2'),k.pipe([(x,y+.004,z),(x,y-.030,z),(x,y-.036,z+.010)],.0032,6))
    # hammer
    x=-.60; k.m('woodz',MAPLE); k.pipe([(x,y-.026,1.50),(x,y-.026,1.56),(x,y-.026,1.66),(x,y-.026,1.76),(x,y-.026,1.865)],[.0155,.0175,.0135,.0115,.0125],10,ratio=1.35,up=(1,0,0)); k.m('ironx','#565b60'); k.rbox((x,y-.026,1.85),(.045,.028,.030),.004,1); k.turn([(0,0),(.0165,0),(.0170,.006),(.0125,.014),(.0115,.030),(0,.030)],(x-.052,y-.026,1.85),axis=(1,0,0),seg=14)
    for q in (-1,1): k.pipe([(x+.018,y-.026+q*.006,1.853),(x+.045,y-.026+q*.010,1.850),(x+.070,y-.026+q*.012,1.828)],[.012,.009,.004],6,sub=3,ratio=.6)
    hook(x-.025,1.825); hook(x+.025,1.825)
    # hand saw: a tapered blade with teeth, a wooden handle you can put four fingers through
    k.m('ssteelx','#aeb4b8'); x0,x1=-.40,.12; zt=1.815; N_=34; teeth=[]
    for i in range(N_+1): t=i/N_; X=x0+(x1-x0)*t; zb=zt-lerp(.052,.128,t); teeth+=[(X,zb)]+([(X+(x1-x0)/N_*.95,zb-.0065)] if i<N_ else [])
    k.prism(teeth+[(x1,zt),(x0+.02,zt),(x0,zt-.012)],y-.0125,y-.0105)
    k.m('woodx','#a8713f'); C_=[(.105,1.812),(.150,1.822),(.196,1.812),(.206,1.780),(.198,1.735),(.206,1.694),(.186,1.672),(.150,1.682),(.112,1.690),(.110,1.75)]; k.pipe([(a_,y-.0115,b_) for a_,b_ in C_],.0135,8,closed=True,sub=3,ratio=.85); [k.turn([(0,0),(.006,0),(.006,.0045),(0,.005)],(a_,y-.020,b_),axis=(0,-1,0),seg=10) for a_,b_ in ((.109,1.795),(.108,1.71))]
    hook(-.32,1.812-.0); hook(.155,1.785)
    # four chisels in a slotted rail
    k.m('woodx','#b98a58'); k.rbox((.555,y-.020,1.60),(.33,.040,.024),.003,1)
    for i,wd in enumerate((.008,.013,.019,.026)):
        x=.45+i*.07; k.m('ssteel','#b4b9bd'); k.box(x,y-.022,1.475,wd,.0045,.13); k.beam((x-wd/2,y-.0245,1.475),(x+wd/2,y-.0245,1.475),.003,.004); k.m('ironx','#7d8286'); k.cyl((x,y-.022,1.600),(x,y-.022,1.626),.0055,.0095,10); k.m('woodz',mix(hx('#8a4f2a'),hx('#b98a58'),i/3)); k.turn([(.0095,1.624),(.0125,1.632),(.0115,1.655),(.0145,1.690),(.0135,1.718),(.0095,1.728),(0,1.730)],(x,y-.022,0),seg=12)
    # reel tape
    k.m('ironx','#5a5f63'); k.turn([(0,0),(.060,0),(.062,.006),(.062,.030),(.058,.036),(.036,.038),(0,.038)],(.78,y-.004,1.80),axis=(0,-1,0),seg=26); k.m('brassy','#b8913f'); k.turn([(0,0),(.018,0),(.016,.008),(0,.009)],(.78,y-.042,1.80),axis=(0,-1,0),seg=16); k.pipe([(.78,y-.050,1.80),(.80,y-.052,1.815),(.812,y-.052,1.822)],.0035,6); k.ball((.814,y-.060,1.824),(.006,.010,.006),8,6); k.m('ssteelx','#d8d2b0'); k.box(.835,y-.022,1.742,.030,.014,.0015); hook(.78,1.864)
    return [k.build(sharp=40)]
# ---------------------------------------------------------------- saw horse, stool
@thing('seam-saw-horse',(-.75,-1.4,.6),1.05,size=1024,shelf=384,ao_dist=.2)
def a():
    mats(); k=S('horse'); r=random.Random(3); H=.72; k.m('woodx',OAK); k.rbox((0,0,H-.045),(1.0,.085,.090),.005,2); k.m('woodx','#a97c50'); k.rbox((0,0,H+.004),(1.0,.090,.020),.004,1)
    k.m('blk','#4a3220')       # years of saw cuts across the top
    for i,x in enumerate((-.31,-.12,-.095,.06,.21,.235,.36)): a_=r.uniform(-.12,.12); k.beam((x-math.sin(a_)*.044,-.0445,H+.0128),(x+math.sin(a_)*.044,.0445,H+.0128),.0036,.0040)
    sp=math.tan(.25)
    for sx in (-1,1):
        for s in (-1,1):
            top=Vector((sx*.40,s*.050,H-.022)); d=Vector((sx*.10,s*sp,-1)); bot=top+d*(H-.022); k.m('woodz',mix(hx(OAK),hx('#8a6038'),r.random())); w_=.075; th_=.034; u=Vector((1,0,0)); q=Vector((0,1,0)); P_=[]
            for p in (bot,top): P_.append([p+u*a_*w_/2+q*(s*b_*th_/2+s*.012) for a_,b_ in ((-1,-1),(1,-1),(1,1),(-1,1))])
            k.grid(P_,cv=True,cap=(True,True))
            [screw(k,(sx*.40+sx*.008+dx,s*(.050+.030+.004),H-.050-dz),(0,s,-.2),.0065) for dx,dz in ((-.018,0),(.018,0),(0,.03))]
        k.m('woody','#b08250'); xe=sx*(.40+.020); z0,z1=H-.215,H-.092; g=lambda z:.050+.020+sp*(H-.022-z)
        A=[(-g(z0),z0),(g(z0),z0),(g(z1),z1),(-g(z1),z1)]; f0=[(xe+sx*.026+sx*.10*(H-.022-z)*.9-.0,yy,z) for yy,z in A]; f1=[(p[0]+sx*.016,p[1],p[2]) for p in f0]; k.grid([f0,f1],cv=True,cap=(True,True)); [screw(k,(f1[0][0]*0+(xe+sx*.043+sx*.10*(H-.022-z)*.9),yy,z),(sx,0,0),.0055) for z in (z0+.022,z1-.022) for yy in (-g(z)+.03,g(z)-.03)]
        zc=.185; gg=.050+sp*(H-.022-zc)+.012; k.m('woody','#8f6540'); k.rbox((sx*(.40+.10*(H-.022-zc)),0,zc),(.030,2*gg-.03,.060),.004,1)
    zc=.185; xr=.40+.10*(H-.022-zc); k.m('woodx','#a0744a'); k.rbox((0,0,zc+.005),(2*xr-.030,.060,.034),.004,1); return [k.build(sharp=40)]
@thing('seam-shop-stool',(-.7,-1.4,.75),1.05,size=1024,shelf=384,ao_dist=.12)
def a():
    mats(); k=S('stool'); H=.675; k.m('woodx',MAPLE); k.turn([(0,H-.046),(.150,H-.046),(.170,H-.042),(.181,H-.030),(.182,H-.018),(.176,H-.006),(.160,H-.001),(.130,H-.004),(.070,H-.009),(0,H-.010)],seg=44)
    k.m('ironx','#1b1c1e'); k.turn([(0,H-.054),(.118,H-.054),(.120,H-.050),(.120,H-.046),(0,H-.046)],seg=30); zr=.225; Rr=lambda z:lerp(.158,.112,z/(H-.05))
    for i in range(3):
        a_=T/3*i+math.pi/2; e=lambda z,d=0:(math.cos(a_)*(Rr(z)+d),math.sin(a_)*(Rr(z)+d),z); k.m('ironx','#1b1c1e'); k.cyl(e(.012),e(H-.05),.0135,.0125,14); k.m('blk','#101113'); k.turn([(0,0),(.0175,0),(.0185,.004),(.0175,.030),(.0150,.034),(0,.034)],e(0),seg=14); k.m('ironx','#1b1c1e'); k.turn([(.0125,-.012),(.021,-.012),(.021,.012),(.0125,.012)],e(zr),axis=tuple(Vector(e(.3))-Vector(e(.1))),seg=14); [screw(k,(math.cos(a_+q)*.098,math.sin(a_+q)*.098,H-.054),(0,0,-1),.005,'ironx','#8c9094') for q in (-.22,.22)]
    k.pipe([(math.cos(i/36*T)*Rr(zr),math.sin(i/36*T)*Rr(zr),zr) for i in range(36)],.0095,8,closed=True); return [k.build(sharp=42)]
# ---------------------------------------------------------------- floor lamp
@thing('seam-floor-lamp',(-.5,-1.5,.25),1.05,size=1024,shelf=448,ao_dist=.12)
def a():
    mats(); k=S('lamp'); k.m('ironx','#1c1c1e'); k.turn([(0,0),(.178,0),(.182,.004),(.180,.012),(.166,.022),(.140,.027),(.060,.030),(.034,.036),(.022,.050),(0,.050)],seg=44)
    k.m('brassy','#b8913f'); k.turn([(.020,.048),(.024,.052),(.024,.060),(.0135,.070),(.0125,.080),(.0125,.76),(.0165,.768),(.0175,.780),(.0165,.792),(.0125,.80),(.0120,1.445),(.018,1.452),(.021,1.462),(.021,1.478),(.012,1.486),(.012,1.50)],seg=18)
    # the fitter: socket, three spokes to the shade's top ring, a finial; a pull chain with a brass drop
    zt,zb,rt,rb=1.760,1.480,.140,.220; k.m('blk','#1a1a1c'); k.turn([(.017,1.498),(.019,1.502),(.019,1.545),(.015,1.552)],seg=16); k.m('lamp','#ffd79a'); k.turn([(.012,1.550),(.017,1.562),(.032,1.592),(.036,1.615),(.030,1.640),(.016,1.654),(0,1.657)],seg=18); k.m('brassy','#b8913f')
    k.pipe([(-.020,0,1.535),(-.048,0,1.565),(-.050,0,1.640),(-.028,0,1.715),(0,0,1.735)],.0022,5,sub=4); k.pipe([(.020,0,1.535),(.048,0,1.565),(.050,0,1.640),(.028,0,1.715),(0,0,1.735)],.0022,5,sub=4)
    [k.cyl((0,0,1.740),(math.cos(q)*rt,math.sin(q)*rt,zt-.006),.0026,.0026,6) for q in (.5,.5+T/3,.5+T*2/3)]; k.turn([(.004,1.732),(.012,1.738),(.012,1.746),(.006,1.752),(.010,1.764),(.012,1.774),(.006,1.786),(0,1.790)],seg=14)
    k.pipe([(.018,-.004,1.520),(.030,-.030,1.512),(.031,-.032,1.440),(.031,-.032,1.345)],.0016,5); k.turn([(.0,0),(.0055,.004),(.0065,.014),(.0030,.030),(0,.032)],(.031,-.032,1.318),seg=10)
    k.m('shade','#f2dcb4'); n=48; q=lambda t,ins:[(math.cos(j/n*T)*(lerp(rb,rt,t)-ins),math.sin(j/n*T)*(lerp(rb,rt,t)-ins),lerp(zb,zt,t)) for j in range(n)]; k.grid([q(t,0) for t in (0,.25,.5,.75,1)],cv=True); k.m('shade','#ffe6bd'); k.grid([q(t,.0035)[::-1] for t in (0,.25,.5,.75,1)],cv=True)
    k.m('cloth','#c79a5e'); [k.turn([(R_-.005,z-.006),(R_+.0022,z-.006),(R_+.0022,z+.006),(R_-.005,z+.006)],seg=n,close=True) for R_,z in ((rb,zb+.003),(rt,zt-.003))]; return [k.build(sharp=40)]
# ---------------------------------------------------------------- the kitchen: fridge and open shelf
@thing('seam-french-door-fridge',(-.6,-1.45,.35),1.05,size=2048,shelf=640,tris_max=5200,ao_dist=.2)
def a():
    mats(); k=S('fridge'); W,H,B=.92,1.84,.36; ST='#b7bbbe'; DK='#24272a'
    k.m('blk','#4a4e52'); k.box(0,B-.335,.03,W-.004,.67,H-.03,.004); yf=B-.67       # the case (grey sides, like the real ones); its front is at yf
    k.m('blk',DK); k.box(0,yf-.004,.03,W-.03,.012,H-.05); k.box(0,yf+.02,0,W-.06,.05,.055); [k.box(-.36+i*.0655,yf-.008,.012,.042,.010,.030) for i in range(12)]
    D=.046; yd=yf-.008-D/2
    for s in (-1,1): k.m('ssteel',ST); k.rbox((s*(W/4+.0005),yd,1.265),(W/2-.007,D,1.118),.011,3)
    k.m('ssteelx',ST); k.rbox((0,yd,.380),(W-.006,D,.622),.011,3); yh=yd-D/2-.040
    k.m('chrome','#c9cdd0')
    for s in (-1,1): k.pipe([(s*.047,yd-D/2+.004,1.56),(s*.047,yh+.010,1.562),(s*.047,yh,1.545),(s*.047,yh,1.25),(s*.047,yh,.955),(s*.047,yh+.010,.938),(s*.047,yd-D/2+.004,.94)],.0115,12); [k.turn([(.012,0),(.019,0),(.019,.004),(.012,.006)],(s*.047,yd-D/2,z),axis=(0,-1,0),seg=16) for z in (1.56,.94)]
    k.pipe([(-.33,yd-D/2+.004,.605),(-.332,yh+.010,.605),(-.315,yh,.605),(0,yh,.605),(.315,yh,.605),(.332,yh+.010,.605),(.33,yd-D/2+.004,.605)],.0115,12); [k.turn([(.012,0),(.019,0),(.019,.004),(.012,.006)],(s*.33,yd-D/2,.605),axis=(0,-1,0),seg=16) for s in (-1,1)]
    k.m('blk',DK); [k.rbox((s*(W/2-.05),yf+.012,H+.006),(.07,.07,.016),.004,1) for s in (-1,1)]       # hinge covers
    f=text([('HEARTBEAT',.62,.52,None)],560,100,'fr.png',bg='#c3c7ca',fg='#33383c',font='arialbd.ttf'); M('badge',.3,.6,img=f); k.m('badge'); y=yd-D/2-.0008; k.face([(-.405,y,1.756),(-.293,y,1.756),(-.293,y,1.776),(-.405,y,1.776)],[(0,0),(1,0),(1,1),(0,1)])
    # the back a wall used to hide: grille, compressor cover, cord
    k.m('blk','#2d3033'); k.box(0,B-.002,.06,W-.08,.008,H-.16); [k.box(0,B+.004,.10+i*.022,W-.20,.006,.008) for i in range(10)]; k.m('blk','#17181a'); [k.pipe([(-.36+i*.09,B+.006,.42),(-.36+i*.09,B+.006,1.62)],.0045,5) for i in range(9)]; [k.pipe([(-.38,B+.009,.46+i*.16),(.38,B+.009,.46+i*.16)],.0032,4) for i in range(8)]; k.pipe([(.36,B+.004,.30),(.385,B+.016,.24),(.38,B+.018,.10),(.30,B+.018,.02),(.10,B+.016,.012)],.0045,6,sub=4)
    # cream panels both sides, and the cupboard over it
    CR='#ece1c8'; k.m('cream',CR); [k.box(s*(W/2+.0145),B-.31,0,.021,.62,H+.06) for s in (-1,1)]; z0=H+.06; cw=W+.05; k.box(0,B-.300,z0,cw,.600,.48); yc=B-.600-.011
    k.m('blk','#2a221a'); k.box(0,yc+.012,z0+.004,cw-.02,.006,.472)
    for s in (-1,1):
        cx=s*(cw/4); w=cw/2-.006; k.m('cream',CR); k.rbox((cx,yc+.004,z0+.24),(w,.014,.464),.002,1); [k.rbox((cx+q*(w/2-.032),yc-.007,z0+.24),(.064,.014,.464),.003,1) for q in (-1,1)]; [k.rbox((cx,yc-.007,z0+.24+q*(.232-.032)),(w-.128,.014,.064),.003,1) for q in (-1,1)]
        k.m('brassy','#b98f45'); k.turn([(.0065,0),(.0055,.010),(.006,.014),(.0135,.018),(.0155,.024),(.012,.030),(0,.032)],(s*.036,yc-.014,z0+.070),axis=(0,-1,0),seg=16)
    k.m('cream','#efe5cf'); k.rbox((0,B-.300,z0+.497),(cw+.012,.612,.034),.004,1); k.rbox((0,B-.306,z0+.525),(cw+.036,.636,.024),.008,2); return [k.build(sharp=40)]
@thing('seam-plate-shelf',(-.45,-1.5,.45),1.03,size=1024,shelf=448,ao_dist=.08,tris_max=8500)
def a():
    """x runs the way you see it in the room: mugs at the left, plates at the right"""
    mats(); k=S('shelf'); W,D=1.2,.24; zs=.20; WN='#6b3f25'; k.m('woodx',WN); k.rbox((0,0,zs+.0175),(W,D,.035),.004,2); yw=D/2
    k.m('woodx','#5d3620'); k.rbox((0,yw-.009,.1625),(W-.10,.018,.075),.004,1)       # the rail it hangs from
    for s in (-1,1):       # iron brackets: a plate, an arm, a curl
        x=s*.45; k.m('ironx','#232426'); k.rbox((x,yw-.021,.095),(.030,.006,.190),.002,1); k.rbox((x,yw-.115,zs-.004),(.030,.195,.007),.002,1); a_=[(yw-.024,.020),(yw-.055,.030),(yw-.110,.075),(yw-.160,.135),(yw-.188,.180),(yw-.180,.196)]; k.pipe([(x,y,z) for y,z in a_],.0062,7,sub=4); k.pipe([(x,yw-.075+.030*math.cos(q),.140+.030*math.sin(q)) for q in [i/14*T*.86+.6 for i in range(15)]],.0045,6)
        [screw(k,(x,yw-.0245,z),(0,-1,0),.0062,'ironx','#85898d') for z in (.045,.165)]; screw(k,(x,yw-.19,zs-.0078),(0,0,-1),.005,'ironx','#85898d')
    z=zs+.035; CH='#e9e4d6'; RIM='#8a5a36'
    def plate(x,y,z0): k.turn([(0,.0035),(.052,.0035),(.055,0),(.059,.0005),(.064,.0045),(.086,.0085),(.1095,.0150),(.1100,.0168),(.1085,.0174),(.085,.0112),(.066,.0074),(.056,.0062),(0,.0060)],(x,y,z0),seg=40,look=lambda i,j:('china',hx(RIM)) if i in (6,7) else ('china',hx(CH)))
    [plate(.30+dx,.004+dy,z+.0118*i) for i,(dx,dy) in enumerate(((0,0),(.002,-.001),(-.001,.002),(.001,.001),(-.002,-.002),(.001,0)))]
    def bowl(x,y,z0,c): k.turn([(0,.005),(.034,.005),(.036,0),(.041,0),(.043,.006),(.060,.020),(.074,.042),(.0805,.064),(.0790,.0655),(.0765,.0640),(.070,.043),(.056,.024),(.038,.011),(0,.009)],(x,y,z0),seg=36,look=lambda i,j:('china',hx(RIM)) if i in (7,8) else ('china',hx(c)))
    [bowl(-.10+dx,dy,z+i*.0225,c) for i,(dx,dy,c) in enumerate(((0,0,CH),(.002,.002,'#dfe3da'),(-.002,-.001,CH)))]
    for x,c,rz in ((-.38,'#5c6b45',2.5),(-.50,'#b03326',3.6)):
        k.m('enamel',c); k.turn([(0,.004),(.033,.004),(.036,0),(.0385,.004),(.0400,.050),(.0405,.0985),(.0385,.1000),(.0370,.0985),(.0365,.050),(.034,.010),(0,.008)],(x,0,z),seg=28,look=lambda i,j,c=c:('china',hx('#efe9dc')) if i>=6 else ('enamel',hx(c))); d=Vector((math.cos(rz),math.sin(rz),0)); k.m('enamel',c); k.pipe([Vector((x,0,z))+d*a_+Vector((0,0,b_)) for a_,b_ in ((.037,.082),(.058,.086),(.070,.070),(.069,.044),(.056,.026),(.037,.026))],.0052,8,sub=4,ratio=1.4)
    return [k.build(sharp=42)]
if __name__=='__main__': import j_run; j_run.main('seam2')
