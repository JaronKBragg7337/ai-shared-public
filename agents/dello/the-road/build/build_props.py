# The Road: everything that moves and is not a person. Real sizes (sources in REALISM.md). All ours, CC0.
#   blender -b --python build_props.py -- [preview]
import sys,os,math,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy; from rk import *; from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=ROOT+'/site/road/assets/props/'
reset(); gpu(); PARTS=[]; T=math.tau
GLASS=(.03,.045,.055)
def part(k,parent=None,at=(0,0,0),**ex):
    ob=k.build(); ob.location=at; ob['ao']=1
    if parent: ob.parent=parent
    for a,b in ex.items(): ob[a]=b
    PARTS.append(ob); return ob
# ------------------------------------------------ road tractor (conventional), front axle at x=0, facing +X
def tractor(name,col,sleeper=False,stripe=None):
    k=K(name); L=5.0 if not sleeper else 6.2; cb=-1.35; back=cb-1.75-(1.55 if sleeper else 0)
    k.set((.05,.05,.055),.6)
    for y in (-.43,.43): k.box((1.0-L-1.0)/2,y,.72,L+2.2,.09,.28,.01)
    for x in (.4,-1.6,-3.2,-L+.3): k.box(x,0,.76,.12,.80,.16)
    k.set((.10,.10,.11),.55,1); k.box(.1,0,.55,.7,.5,.35,.05)
    # hood and fenders, cab
    k.set(col,.24); k.prism([(-.72,1.02),(1.05,1.0),(1.13,1.12),(1.10,1.62),(.92,1.74),(-.72,2.03)],-.70,.70,.07)
    for s in (-1,1):
        arc=[(.72*math.cos(a),.52+.72*math.sin(a)) for a in [math.radians(d) for d in range(12,176,15)]]; ys=sorted((s*.62,s*1.20)); k.prism([*arc,(-.86,.62),(-.95,.98),(-.62,1.36),(.05,1.42),(.80,1.30),(1.02,1.0),(.98,.72)][::-1] if False else [(.70,.62),(.98,.72),(1.03,1.02),(.80,1.30),(.05,1.40),(-.60,1.36),(-.95,1.02),(-.88,.60),*[(p[0],p[1]) for p in arc[::-1]]],ys[0],ys[1],.03)
    H=2.98; k.prism([(-.72,1.0),(-.72,2.02),(-1.18,H-.18),(-1.42,H),(cb-1.75,H),(cb-1.75,1.0)],-1.08,1.08,.06)
    if sleeper:
        k.prism([(cb-1.72,1.0),(cb-1.72,H-.1),(cb-2.3,H+.62),(back,H+.70),(back,1.0)],-1.20,1.20,.08); k.prism([(-1.45,H-.02),(cb-1.75,H-.02),(cb-1.75,H+.5),(cb-1.0,H+.45)],-1.0,1.0,.06)
        k.set((.85,.86,.88),.3,1); [k.box(back+.6,s*1.206,1.35,.62,.02,.5,.01) for s in (-1,1)]
    if stripe:
        k.set(stripe,.25)
        for s in (-1,1): k.box((-.74+back)/2-.02,s*(1.092 if not sleeper else 1.205),1.52,abs(back+.74)-.1,.012,.09)
    # glass
    k.set(GLASS,.06); k.poly([(-.715,-.93,2.09),(-.715,.93,2.09),(-1.125,.90,H-.22),(-1.125,-.90,H-.22)],toward=(5,0,4)); k.set((.03,.03,.032),.6); k.box(-.90,0,2.10,.03,.03,.02)
    for s in (-1,1): k.poly([(-1.02,s*1.085,2.02),(-1.95,s*1.085,2.02),(-1.95,s*1.085,2.66),(-1.24,s*1.085,2.66)],toward=(-1.5,s*9,2.3)); k.poly([(-2.05,s*1.085,2.02),(-2.5,s*1.085,2.02),(-2.5,s*1.085,2.62),(-2.05,s*1.085,2.62)],toward=(-2.2,s*9,2.3))
    # bright work
    ch=(.80,.81,.83); k.set(ch,.14,1); k.box(1.14,0,1.02,.05,.98,.66,.02); k.box(1.20,0,.42,.16,2.36,.36,.05); k.box(1.14,0,1.72,.03,.5,.04)
    k.set((.05,.05,.05),.5); [k.box(1.17,-.42+i*.105,1.07,.02,.045,.55) for i in range(9)]
    for s in (-1,1):
        k.set(ch,.14,1); k.cyl((cb-.35,s*.98,.92),(cb-1.65,s*.98,.92),.33,seg=20); k.box(cb-1.0,s*1.10,.50,1.2,.32,.06,.01); k.box(cb-1.0,s*1.02,.34,1.1,.3,.04,.01)
        k.cyl((cb-1.92 if not sleeper else back-.12,s*.98,1.0),(cb-1.92 if not sleeper else back-.12,s*.98,3.55),.075,seg=12); k.cyl((cb-1.92 if not sleeper else back-.12,s*.98,1.5),(cb-1.92 if not sleeper else back-.12,s*.98,2.5),.115,seg=12)
        k.box(-.98,s*1.38,1.95,.09,.20,.52,.03); k.tube([(-.95,s*1.08,2.50),(-.95,s*1.40,2.50),(-.95,s*1.40,1.92),(-.95,s*1.08,1.92)],.014,6)
        k.set((.9,.9,.82),.1,mat='lamp'); k.box(1.10,s*.93,1.0,.07,.26,.17,.03); k.set((.9,.35,.03),.3,mat='amber'); k.box(1.06,s*1.12,1.0,.07,.08,.12,.02)
        k.set((.03,.03,.032),.8); k.box(-1.35,s*1.02,.46,.55,.28,.05,.01); k.box(-1.35,s*1.0,.80,.5,.24,.04,.01)
    k.set((.9,.35,.03),.3,mat='amber'); [k.box(-1.50,y,H,.10,.10,.05,.02) for y in (-.8,-.2,0,.2,.8)]
    k.set((.04,.04,.045),.6); k.cyl((-L+.65,0,1.0),(-L+.65,0,1.14),.50,seg=20); k.box(-L+.2,0,1.0,.7,.6,.05)     # fifth wheel
    for x in (-L,-L+1.32): 
        for s in (-1,1): k.set((.05,.05,.055),.55); k.poly([(x-.55,s*.62,1.10),(x+.55,s*.62,1.10),(x+.55,s*1.20,1.10),(x-.55,s*1.20,1.10)],toward=(x,0,9)); k.poly([(x-.55,s*.62,1.09),(x+.55,s*.62,1.09),(x+.55,s*1.20,1.09),(x-.55,s*1.20,1.09)],toward=(x,0,-9))
    k.set((.03,.03,.032),.9); [k.box(-L-1.0,s*.90,.28,.015,.6,.72) for s in (-1,1)]
    k.set((.7,.03,.02),.3,mat='red'); [k.box(-L-1.09,s*.38,.80,.03,.14,.10,.01) for s in (-1,1)]
    b=part(k,wheels=[0,-L+1.32,-L],kind='truck',fifth=-L+.65)
    f=K(name+'_steer'); f.tire(0,0,0,.52,.28,rim=ch,seg=22); part(f,b,(0,1.02,.52),spin=.52); f=K(name+'_steer2'); f.tire(0,0,0,.52,.28,rim=ch,seg=22,side=-1); part(f,b,(0,-1.02,.52),spin=.52)
    for i,x in enumerate((-L+1.32,-L)):
        f=K(name+'_dr%d'%i)
        for s in (-1,1):
            for w in (0,1): f.tire(0,s*(1.05-w*.33),0,.51,.27,rim=ch,side=s,seg=20)
        part(f,b,(x,0,.51),spin=.51)
    return b
def bogie(name,parent,xs,r=.51):
    for i,x in enumerate(xs):
        f=K(name+'_w%d'%i)
        for s in (-1,1):
            for w in (0,1): f.tire(0,s*(1.05-w*.33),0,r,.27,rim=(.62,.63,.65),side=s,seg=20)
        part(f,parent,(x,0,r),spin=r)
def underframe(k,L,col,z=1.05,legs=True):
    k.set(col,.5)
    for s in (-1,1): k.box(-L/2,s*.46,z-.42,L-.2,.13,.42,.02)
    for x in range(1,int(L)): k.box(-x,0,z-.30,.09,2.3,.12)
    if legs: k.set((.12,.12,.13),.5); [(k.box(-2.9,s*.72,.28,.14,.14,.75),k.box(-2.9,s*.72,.22,.3,.3,.05)) for s in (-1,1)]
    k.set((.03,.03,.032),.9); [k.box(-L+.35,s*.90,.25,.015,.6,.7) for s in (-1,1)]
    k.set((.7,.03,.02),.3,mat='red'); [k.box(-L-.01,s*1.0,z-.22,.03,.24,.12,.01) for s in (-1,1)]
    k.set((.9,.35,.03),.3,mat='amber'); [k.box(-x,s*1.285,z-.10,.10,.03,.05) for x in (1,L/2,L-1) for s in (-1,1)]
# trailers: kingpin at x=0, body runs back along -X
def log_trailer():
    L=12.2; k=K('log_trailer'); underframe(k,L,(.30,.035,.03)); k.set((.30,.035,.03),.5); k.box(-.7,0,1.05,.16,2.45,1.7,.02); k.box(-.7,0,1.5,.10,2.1,1.1)
    for x in (-1.9,-3.9,-5.6,-7.6,-9.3,-11.3):
        k.set((.30,.035,.03),.5); k.box(x,0,1.05,.18,2.56,.20,.02); [k.box(x,s*1.22,1.05,.13,.10,2.15,.02) for s in (-1,1)]; k.set((.8,.8,.1),.5); [k.box(x,s*1.22,3.10,.135,.105,.12) for s in (-1,1)]
    b=part(k,kind='trailer',bed=1.25); bogie('log_trailer',b,(-9.9,-11.2)); return b
def flatbed():
    L=14.6; k=K('flatbed'); underframe(k,L,(.05,.06,.09),1.35); k.tex('plank',(1.5,1.35,1.2)); k.box(-L/2,0,1.35,L,2.4,.06); k.set((.62,.64,.66),.35,1); [k.box(-L/2,s*1.25,1.30,L,.10,.12,.01) for s in (-1,1)]; k.box(-.05,0,1.41,.08,2.5,1.1,.02)
    b=part(k,kind='trailer',bed=1.41); bogie('flatbed',b,(-12.3,-13.6)); return b
def van():
    L=16.15; k=K('van'); underframe(k,L,(.08,.08,.09),1.2); k.set((.86,.87,.88),.34); z0,z1=1.2,4.11; w=1.295
    for s in (-1,1): k.box(-L/2,s*(w-.02),z0,L,.04,z1-z0,.0)
    k.box(-L/2,0,z1-.05,L,2.59,.05); k.box(-.03,0,z0,.06,2.59,z1-z0); k.set((.33,.25,.17),.7); k.box(-L/2,0,z0-.02,L-.1,2.5,.06)
    k.set((.70,.71,.73),.3,1)
    for s in (-1,1): [k.box(-x*1.22-.6,s*(w+.004),z0+.12,.05,.012,z1-z0-.3) for x in range(13)]; k.box(-L/2,s*(w+.008),z0,L,.025,.16); k.box(-L/2,s*(w+.008),z1-.12,L,.025,.12)
    k.box(-L+.04,0,z1-.14,.08,2.59,.14); [k.box(-L+.04,s*(w-.05),z0,.08,.10,z1-z0) for s in (-1,1)]
    k.set((.02,.10,.09),.4); [k.box(-L/2+1.0,s*(w+.012),2.35,8.4,.006,.95) for s in (-1,1)]      # the maker's band; the lettering is added in the page
    b=part(k,kind='trailer',bed=1.24); bogie('van',b,(-13.2,-14.5))
    for s,n in ((1,'l'),(-1,'r')):
        d=K('van_door_'+n); d.set((.84,.85,.86),.34); d.box(-.02,-s*.63,0,.04,1.25,2.72,.01); d.set((.72,.73,.75),.28,1); [d.cyl((-.05,-s*q,.05),(-.05,-s*q,2.65),.018,seg=6) for q in (.35,.95)]; [d.box(-.06,-s*q,.95,.05,.22,.05) for q in (.35,.95)]; part(d,b,(-L,s*(w-.03),z0+.03),door=s)
    return b
# ------------------------------------------------ grapple skidder: John Deere 648L-II sizes: 8.13 long, 3.23 wide, 3.37 high, wheelbase 3.68
YEL=(.80,.42,.02); GRN=(.03,.16,.05); BLK=(.045,.045,.05)
def skidder():
    k=K('skidder'); k.set(YEL,.38); k.prism([(-1.0,.95),(2.15,.95),(2.35,1.25),(2.30,1.95),(.95,2.18),(-1.0,2.2)],-.62,.62,.07); k.set(BLK,.5); k.box(2.32,0,1.15,.06,1.0,.72,.02); [k.box(1.2,s*.63,1.45+i*.12,1.1,.02,.05) for i in range(4) for s in (-1,1)]
    k.set(YEL,.38); k.prism([(-1.75,1.55),(-.05,1.55),(.10,2.2),(-.10,3.25),(-1.75,3.25)],-.72,.72,.05); k.set(GLASS,.08); k.poly([(.06,-.6,2.25),(.06,.6,2.25),(-.09,.58,3.12),(-.09,-.58,3.12)],toward=(9,0,3)); [k.poly([(-.12,s*.728,2.2),(-1.55,s*.728,2.0),(-1.55,s*.728,3.1),(-.22,s*.728,3.1)],toward=(-1,s*9,2.6)) for s in (-1,1)]
    k.set(BLK,.6); [k.box(-.15-i*.12,s*.75,2.02,.015,.02,1.12) for i in range(13) for s in (-1,1)]; [k.box(-.8,s*.75,2.05+i*.18,1.55,.02,.015) for i in range(7) for s in (-1,1)]; k.set(YEL,.38); k.box(-.85,0,3.25,1.95,1.62,.12,.04); k.set((.9,.9,.82),.1,mat='lamp'); [k.box(.10,y,3.22,.08,.18,.12,.02) for y in (-.6,-.3,.3,.6)]; k.set(BLK,.5,1); k.cyl((.9,-.45,2.1),(.9,-.45,3.0),.06)
    for s in (-1,1): k.set(BLK,.6); k.box(.0,s*1.05,.62,.6,.4,.06); k.box(.0,s*1.05,.95,.5,.4,.06)
    k.set(YEL,.42); k.beam((1.6,-.55,.95),(2.95,-.75,.55),.14,.2); k.beam((1.6,.55,.95),(2.95,.75,.55),.14,.2); k.set((.42,.42,.43),.45,1); k.prism([(2.95,.12),(3.12,.10),(3.02,.55),(3.12,1.02),(2.98,1.05),(2.86,.55)],-1.45,1.45,.02)
    f=part(k,kind='skidder')
    for s in (-1,1): w=K('skidder_wf%d'%s); w.tire(0,0,0,.93,.76,rim=YEL,lug=18,side=s,seg=22,rimr=.46); w.v and part(w,f,(1.45,s*1.23,.93),spin=.93)
    r=K('skidder_rear'); r.set(YEL,.4); r.prism([(0,.85),(0,1.55),(-1.2,1.75),(-2.6,1.45),(-2.6,.8)],-.55,.55,.05); r.set((.3,.3,.31),.5,1); r.cyl((0,0,.7),(0,0,1.7),.16)
    r.set(YEL,.4); [r.beam((-1.5,s*.5,1.6),(-2.9,s*.42,3.0),.2,.26) for s in (-1,1)]; r.beam((-2.9,-.6,3.0),(-2.9,.6,3.0),.26,.26); r.set((.7,.7,.72),.2,1); [r.cyl((-1.3,s*.30,1.7),(-2.45,s*.30,2.55),.05,seg=8) for s in (-1,1)]
    R=part(r,f,(-1.35,0,0),joint='rear')
    for s in (-1,1): w=K('skidder_wr%d'%s); w.tire(0,0,0,.93,.76,rim=YEL,lug=18,side=s,seg=22,rimr=.46); part(w,R,(-.88,s*1.23,.93),spin=.93)
    g=K('skidder_grapple'); g.set((.25,.25,.26),.5,1); g.cyl((0,0,-.1),(0,0,-.75),.09); g.box(0,0,-1.0,.5,.8,.3,.04); part(g,R,(-3.0,0,2.95),joint='grapple')
    for s in (-1,1):
        j=K('skidder_jaw%d'%s); j.set(YEL,.45); pts=[(0,0),(.55,-.25),(.95,-.85),(.85,-1.45),(.35,-1.75)]
        for x in (-.22,.22): [j.beam((x,s*a[0],a[1]),(x,s*b[0],b[1]),.07,.2,up=(1,0,0)) for a,b in zip(pts,pts[1:])]
        j.set((.3,.3,.31),.4,1); j.beam((-.3,s*.35,-1.75),(.3,s*.35,-1.75),.1,.08); part(j,bpy.data.objects['skidder_grapple'],(0,s*.28,-.95),joint='jaw',side=s)
# ------------------------------------------------ knuckleboom loader: Tigercat 234B sizes: base 4.9 x 2.59, 3.53 high, reach 9.75
def knuckle():
    k=K('kb_base'); C=(.62,.05,.03); k.set(BLK,.55); [k.box(0,s*.5,.75,5.6,.18,.3,.02) for s in (-1,1)]; k.box(0,0,.85,2.2,2.2,.2,.03)
    for x in (-1.6,1.6):
        for s in (-1,1): k.set(C,.4); k.beam((x,s*.6,.95),(x,s*1.75,.85),.2,.2); k.set((.7,.7,.72),.2,1); k.cyl((x,s*1.75,.9),(x,s*1.75,.15),.06); k.set(BLK,.6); k.box(x,s*1.75,.02,.55,.55,.1,.02); k.set((.42,.33,.22),.9); k.box(x,s*1.75,-.05,.9,.9,.08)
    b=part(k,kind='loader'); bogie('kb',b,(-2.1,))
    t=K('kb_turret'); t.set(BLK,.5); t.cyl((0,0,0),(0,0,.25),.62,seg=22); t.set(C,.36); t.box(-.75,0,.25,1.9,2.3,1.05,.06); t.box(.25,.0,.25,.7,.9,1.35,.05); t.set(BLK,.5); [t.box(-1.71,y,.45,.03,.12,.6) for y in (-.8,-.5,-.2,.1,.4,.7)]
    t.set(C,.36); t.prism([(.15,.28),(1.5,.28),(1.62,.75),(1.35,2.35),(.15,2.35)],.55,1.55,.05); t.set(GLASS,.07); t.poly([(1.60,.63,.85),(1.60,1.47,.85),(1.36,1.45,2.2),(1.36,.65,2.2)],toward=(9,1,2)); t.poly([(1.45,1.556,.9),(.35,1.556,.9),(.35,1.556,2.2),(1.25,1.556,2.2)],toward=(1,9,2)); t.poly([(1.45,.544,1.3),(.7,.544,1.3),(.7,.544,2.2),(1.25,.544,2.2)],toward=(1,-9,2)); t.set((.9,.9,.82),.1,mat='lamp'); [t.box(1.38,y,2.36,.1,.16,.1,.02) for y in (.7,1.4)]
    T_=part(t,b,(0,0,1.05),joint='swing')
    m=K('kb_boom'); L=5.0; m.set(C,.36); m.prism([(0,-.16),(L*.55,.06),(L,-.13),(L,.13),(L*.5,.42),(0,.2)],-.16,.16,.02); m.set((.75,.75,.77),.15,1); m.cyl((.4,-.24,.1),(L*.55,-.24,.45),.055,seg=8); m.set(BLK,.6); m.tube([(.3,.2,.3),(L*.5,.2,.55),(L*.95,.2,.25)],.03,6)
    M=part(m,T_,(.25,0,1.45),joint='boom',len=L)
    n=K('kb_stick'); L2=4.4; n.set(C,.36); n.prism([(-.35,-.12),(L2,-.09),(L2,.09),(.6,.2),(-.35,.22)],-.13,.13,.02); n.set((.75,.75,.77),.15,1); n.cyl((-.3,.18,.3),(1.6,.18,.28),.045,seg=8); N=part(n,M,(L,0,0),joint='stick',len=L2)
    g=K('kb_grapple'); g.set(BLK,.45); g.cyl((0,0,0),(0,0,-.5),.07); g.cyl((0,0,-.45),(0,0,-.7),.2,seg=14); g.box(0,0,-.95,.42,.62,.26,.03); G=part(g,N,(L2,0,0),joint='hang')
    for s in (-1,1):
        j=K('kb_jaw%d'%s); j.set(C,.42); pts=[(0,0),(.42,-.18),(.68,-.62),(.55,-1.05),(.18,-1.25)]; [j.beam((x,s*a[0],a[1]),(x,s*b[0],b[1]),.06,.16,up=(1,0,0)) for x in (-.16,.16) for a,b in zip(pts,pts[1:])]; part(j,G,(0,s*.22,-.88),joint='jaw',side=s)
    k=K('slasher'); k.set((.62,.05,.03),.45); [k.box(0,s*.55,.55,6.2,.16,.22,.02) for s in (-1,1)]; [k.box(x,0,0,.16,1.3,.6) for x in (-2.6,-.9,.9,2.6)]; [k.beam((x,s*.45,.75),(x,s*.8,1.5),.12,.12) for x in (-2.2,2.2) for s in (-1,1)]; S=part(k,kind='slasher')
    k=K('slasher_arm'); k.set(YEL,.4); k.box(0,.35,-.12,.5,.8,.35,.03); k.set((.55,.55,.57),.25,1); k.box(.0,-.75,-.02,.03,1.5,.17); part(k,S,(0,1.35,1.55),joint='saw')
# ------------------------------------------------ wheel loader with log forks
def wloader():
    k=K('wloader'); k.set(YEL,.36); k.prism([(-.2,.9),(-2.7,.9),(-2.95,1.2),(-2.9,2.0),(-1.2,2.15),(-.2,2.15)],-.85,.85,.08); k.set(BLK,.5); k.box(-2.93,0,1.15,.05,1.3,.75,.02); k.set(YEL,.36); k.box(-.5,0,1.5,1.7,1.5,.2); k.set(BLK,.5); [k.box(x,s*.72,1.7,.09,.09,1.6) for x in (.28,-1.2) for s in (-1,1)]; k.set(YEL,.36); k.box(-.5,0,3.28,1.8,1.7,.14,.05)
    k.set(GLASS,.07); k.poly([(.33,-.68,1.75),(.33,.68,1.75),(.30,.68,3.25),(.30,-.68,3.25)],toward=(9,0,2)); [k.poly([(.25,s*.75,1.75),(-1.15,s*.75,1.75),(-1.15,s*.75,3.25),(.25,s*.75,3.25)],toward=(0,s*9,2)) for s in (-1,1)]; k.set((.9,.5,.03),.3,mat='amber'); k.cyl((-.9,0,3.42),(-.9,0,3.58),.07)
    k.set(BLK,.5); [k.box(-1.6,s*1.15,1.55,1.5,.55,.06) for s in (-1,1)]; r=part(k,kind='wloader')
    for s in (-1,1): w=K('wl_wr%d'%s); w.tire(0,0,0,.80,.62,rim=YEL,lug=16,side=s,seg=20,rimr=.48); part(w,r,(-1.65,s*1.05,.80),spin=.8)
    f=K('wl_front'); f.set(YEL,.36); f.prism([(0,.75),(.2,1.7),(.9,1.95),(1.5,1.2),(1.5,.7)],-.45,.45,.05); [f.box(1.35,s*1.15,1.6,1.5,.55,.06) for s in (-1,1)]; F=part(f,r,(0,0,0),joint='rear')
    for s in (-1,1): w=K('wl_wf%d'%s); w.tire(0,0,0,.80,.62,rim=YEL,lug=16,side=s,seg=20,rimr=.48); part(w,F,(1.35,s*1.05,.80),spin=.8)
    a=K('wl_arm'); a.set(YEL,.36); [a.prism([(0,-.1),(1.2,.0),(2.2,-1.05),(2.35,-.95),(1.3,.35),(0,.2)],s*.42-.06,s*.42+.06,.01) for s in (-1,1)]; a.box(1.2,0,-.05,.2,.9,.2); A_=part(a,F,(.75,0,1.85),joint='arm')
    g=K('wl_forks'); g.set((.22,.22,.23),.45,1); g.box(.05,0,-.1,.12,1.9,1.05,.02); [g.prism([(.1,-.12),(1.65,-.10),(1.75,-.06),(.1,.02)],y-.07,y+.07) for y in (-.7,-.25,.25,.7)]; g.set(YEL,.4); [g.beam((.05,y,.90),(.85,y,1.12),.1,.14) for y in (-.5,.5)]; [g.beam((.82,y,1.15),(1.35,y,.55),.09,.12) for y in (-.5,.5)]; g.beam((.45,-.55,1.02),(.45,.55,1.02),.08,.08); part(g,A_,(2.3,0,-1.0),joint='forks')
# ------------------------------------------------ forklift (5,000 lb class)
def forklift(name='forklift',col=(.85,.30,.02)):
    k=K(name); k.set(col,.34); k.prism([(-1.25,.35),(-1.3,.75),(-1.2,1.12),(-.35,1.12),(-.2,.62),(.75,.55),(.78,.28),(-1.1,.28)],-.55,.55,.05); k.set(BLK,.55); k.box(-.45,0,1.12,.55,.5,.12,.04); k.box(-.72,0,1.2,.12,.48,.45,.05); k.box(.55,0,.6,.35,.7,.45,.04); k.cyl((.42,0,1.05),(.22,0,1.28),.03); k.lathe([(.15,0),(.17,.015),(.19,0),(.17,-.015),(.15,0)],.2,0,1.3,14)
    k.set(BLK,.5); [k.tube([(.62,s*.48,.8),(.38,s*.46,2.12),(-.85,s*.46,2.12),(-1.0,s*.46,1.1)],.03,6) for s in (-1,1)]; [k.box(.38-i*.17,0,2.12,.03,.92,.03) for i in range(8)]; k.set((.9,.5,.03),.3,mat='amber'); k.cyl((-.8,.3,2.14),(-.8,.3,2.28),.05); k.set((.8,.8,.82),.25); k.cyl((-1.12,-.3,1.22),(-1.12,.3,1.22),.15,seg=14)
    b=part(k,kind='forklift')
    for i,(x,s) in enumerate(((.5,1),(.5,-1),(-.85,1),(-.85,-1))): w=K('%s_w%d'%(name,i)); r=.33 if x>0 else .26; w.tire(0,0,0,r,.2,rim=(.8,.8,.8),side=s,seg=16); part(w,b,(x,s*.48,r),spin=r)
    m=K(name+'_mast'); m.set((.10,.10,.11),.4,1); [m.box(0,s*.30,.12,.11,.07,2.0) for s in (-1,1)]; [m.box(0,0,z,.08,.6,.07) for z in (.2,1.1,2.02)]; m.set((.7,.7,.72),.2,1); [m.cyl((-.03,s*.18,.2),(-.03,s*.18,1.9),.03,seg=8) for s in (-1,1)]; M=part(m,b,(.92,0,0),joint='mast')
    c=K(name+'_forks'); c.set((.13,.13,.14),.4,1); [c.box(.09,0,z,.05,1.0,.1) for z in (.12,.48)]; [c.box(.10,y,.05,.05,.12,.6) for y in (-.32,.32)]; [c.prism([(.08,.0),(1.2,.015),(1.2,.03),(.08,.05)],y-.06,y+.06) for y in (-.32,.32)]; [c.box(.06,y,.55,.03,.03,.75) for y in (-.45,-.15,.15,.45)]; c.box(.06,0,1.27,.03,.95,.03); part(c,M,(0,0,0),joint='forks')
def pickup(name,col):
    k=K(name); k.set(col,.22); k.prism([(-2.75,.48),(-2.8,.95),(-2.7,1.12),(-.95,1.12),(-.95,1.12),(.85,1.12),(2.45,1.02),(2.75,.90),(2.78,.45),(2.2,.42),(1.2,.42),(-1.2,.42),(-2.3,.42)],-.98,.98,.07); k.prism([(-.95,1.10),(-.88,1.80),(-.70,1.86),(.42,1.86),(1.15,1.12)],-.84,.84,.09); k.set((.03,.03,.032),.85); k.box(-1.85,0,1.08,1.6,1.65,.05)
    k.set(GLASS,.06); k.poly([(1.13,-.70,1.17),(1.13,.70,1.17),(.50,.64,1.81),(.50,-.64,1.81)],toward=(9,0,4)); [(k.poly([(.98,s*.845,1.15),(.15,s*.845,1.15),(.15,s*.845,1.76),(.48,s*.845,1.76)],toward=(0,s*9,1.4)),k.poly([(.05,s*.845,1.15),(-.78,s*.845,1.15),(-.74,s*.845,1.76),(.05,s*.845,1.76)],toward=(0,s*9,1.4))) for s in (-1,1)]
    k.set((.8,.81,.83),.15,1); k.box(2.78,0,.42,.12,1.9,.2,.04); k.box(-2.82,0,.45,.12,1.9,.18,.04); k.set((.04,.04,.045),.4); k.box(2.76,0,.68,.05,1.1,.26,.02); k.set((.9,.9,.82),.1,mat='lamp'); [k.box(2.72,s*.76,.72,.1,.34,.2,.03) for s in (-1,1)]; k.set((.7,.03,.02),.3,mat='red'); [k.box(-2.77,s*.86,.75,.06,.16,.32,.02) for s in (-1,1)]
    
    for x in (1.72,-1.72):
        for s in (-1,1):
            k.set((.012,.012,.013),.95); k.cyl((x,s*.70,.44),(x,s*.984,.44),.46,seg=22); k.set(col,.22)
            for i in range(9): a0=math.radians(2+i*19.5); a1=math.radians(2+(i+1)*19.5); k.beam((x+.475*math.cos(a0),s*.985,.44+.475*math.sin(a0)),(x+.475*math.cos(a1),s*.985,.44+.475*math.sin(a1)),.05,.045,up=(0,1,0))
    k.set((.04,.04,.045),.6); [k.box(.0,s*1.0,.44,2.2,.14,.05,.01) for s in (-1,1)]; [k.box(1.02,s*1.08,1.12,.12,.20,.16,.03) for s in (-1,1)]
    b=part(k,kind='car')
    for i,(x,s) in enumerate(((1.72,1),(1.72,-1),(-1.72,1),(-1.72,-1))): w=K('%s_w%d'%(name,i)); w.tire(0,0,0,.41,.27,rim=(.6,.61,.63),side=s,seg=22,rimr=.62); part(w,b,(x,s*.90,.41),spin=.41)
# ------------------------------------------------ the chair: 19 3/4 in wide, 45 in tall (C8), solid white oak, mission slat back
def chair():
    k=K('chair'); W=.50; D=.46; SH=.455; TH=1.14; tx=lambda t=1: k.tex('oak',(1.05*t,.92*t,.72*t))
    tx(); 
    for s in (-1,1):
        k.beam((D/2-.03,s*(W/2-.025),0),(D/2-.03,s*(W/2-.025),SH-.02),.042,.042,up=(1,0,0)); tx(.97); k.beam((-D/2+.0,s*(W/2-.025),0),(-D/2+.035,s*(W/2-.025),SH),.042,.042,up=(1,0,0)); k.beam((-D/2+.035,s*(W/2-.025),SH-.005),(-D/2-.055,s*(W/2-.025),TH),.042,.040,up=(1,0,0)); tx(); k.beam((D/2-.03,s*(W/2-.025),.13),(-D/2+.012,s*(W/2-.025),.13),.022,.04); k.beam((D/2-.03,s*(W/2-.03),SH-.055),(-D/2+.03,s*(W/2-.03),SH-.055),.022,.065)
    k.beam((D/2-.03,-W/2+.03,SH-.055),(D/2-.03,W/2-.03,SH-.055),.022,.065); k.beam((-D/2+.03,-W/2+.03,SH-.055),(-D/2+.03,W/2-.03,SH-.055),.022,.065); k.beam((0,-W/2+.03,.13),(0,W/2-.03,.13),.022,.04)
    c=part(k,kind='chair'); k=K('chair_seat')
    # the scooped seat
    N=10; X=lambda i:-D/2+.045+(D+.0-.03)*i/N; Y=lambda j:-W/2-.004+(W+.008)*j/N; dip=lambda x,y:-.013*max(0,1-((x+.02)/.19)**2)*max(0,1-(y/.21)**2)-.004*(abs(y)>W/2-.03)-.004*(x>D/2-.02)
    k.tex('oak',(1.12,.98,.78))
    for i in range(N):
        for j in range(N): P=[(X(a),Y(b),SH+.012+dip(X(a),Y(b))) for a,b in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))]; k.poly(P,uv=[(p[1]/1.2+.3,p[0]/1.2) for p in P],toward=(0,0,9),smooth=True)
    k.box(X(0)/2+X(N)/2,0,SH-.016,X(N)-X(0),W+.008,.024,.006,skip='+z')
    part(k,c); k=K('chair_back'); bx=lambda z:-D/2+.035-.09*(z-SH)/(TH-SH); tx(1.02); k.beam((bx(TH-.05),-W/2+.03,TH-.05),(bx(TH-.05),W/2-.03,TH-.05),.024,.085); k.beam((bx(.60),-W/2+.03,.60),(bx(.60),W/2-.03,.60),.022,.05)
    for i in range(5): y=(i-2)*.083; tx((.96,1.06,.99,1.08,.95)[i]); zm=.86; k.beam((bx(.62),y,.62),(bx(zm)-.018,y,zm),.052,.011,up=(1,0,0)); k.beam((bx(zm)-.018,y,zm),(bx(TH-.09),y,TH-.09),.052,.011,up=(1,0,0))
    part(k,c); return c
def carton():
    k=K('carton'); k.set((.50,.34,.19),.85); k.box(0,0,0,.62,.60,1.20,.008); k.set((.58,.44,.28),.35); k.box(0,0,1.199,.10,.602,.004); k.box(0,.302,.95,.10,.004,.25); k.set((.86,.86,.84),.6); k.box(.312,0,.72,.004,.34,.22); k.box(0,-.302,.62,.30,.004,.20); k.set((.05,.05,.05),.6); [k.box(.3145,-.13+i*.028,.76,.002,.010+(i%3)*.005,.06) for i in range(10)]; part(k,kind='carton')
def pallet():
    k=K('pallet'); k.tex('roughwood',(1.35,1.15,.9)); [k.box(0,y,0,1.2,.09,.09) for y in (-.45,0,.45)]; [k.box(-.55+i*.183,0,.09,.12,1.0,.018) for i in range(7)]; part(k)
def handtruck():
    k=K('cart'); k.set((.08,.13,.22),.5); k.box(0,0,.22,1.3,.7,.05,.01); [k.tube([(-.63,s*.3,.25),(-.63,s*.3,1.05)],.018,6) for s in (-1,1)]; k.tube([(-.63,-.3,1.05),(-.63,.3,1.05)],.018,6); [k.tire(x,s*.26,.10,.10,.05,seg=12,side=s) for x in (-.5,.5) for s in (-1,1)]; part(k,kind='cart')
def saw_tool():
    k=K('chainsaw'); k.set((.85,.20,.02),.4); k.box(-.02,0,-.08,.34,.20,.20,.04); k.set((.05,.05,.055),.6); k.tube([(-.18,0,.02),(-.34,0,.05),(-.36,0,-.06),(-.18,0,-.08)],.018,6); k.tube([(.08,-.12,-.02),(.08,-.12,.14),(.08,.12,.14),(.08,.12,-.02)],.014,6); k.set((.62,.62,.64),.25,1); k.prism([(.14,-.05),(.72,-.035),(.78,0),(.72,.035),(.14,.05)],-.006,.006); part(k)
tractor('truck_log',(.03,.10,.24),False,(.75,.75,.77)); tractor('truck_semi',(.32,.02,.025),True,(.80,.78,.72)); tractor('truck_flat',(.75,.75,.73),False,(.10,.22,.10)); log_trailer(); flatbed(); van(); skidder(); knuckle(); wloader(); forklift(); pickup('pickup',(.16,.17,.18)); pickup('pickup2',(.42,.05,.04)); chair(); carton(); pallet(); handtruck(); saw_tool()
ROOTS=[o for o in PARTS if o.parent is None]
# each thing is shaded alone, parts posed in place, standing on a floor
for o in ROOTS: o.hide_render=True
fl=None; tris={}
def fam(o): return [o]+[d for c in o.children for d in fam(c)]
for o in PARTS: o.hide_render=True
bpy.ops.mesh.primitive_plane_add(size=60); fl=bpy.context.object; tall={'chair','carton','pallet','cart','chainsaw'}
if 'noao' not in A:
    for r in ROOTS:
        F=fam(r); [setattr(o,'hide_render',False) for o in F]; fl.location.z=-.002 if r.name!='chainsaw' else -5; ao_points(F,dist=.25 if r.name in tall else 1.1,samples=24,strength=.72); [setattr(o,'hide_render',True) for o in F]
for r in ROOTS: tris[r.name]=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in fam(r))
print('TRIS',tris,sum(tris.values()))
bpy.data.objects.remove(fl); export(OUT+'props.glb',PARTS)
bpy.ops.wm.save_as_mainfile(filepath=os.environ['ROAD_TMP']+'/props.blend')
if 'preview' in A:
    exec(open(os.path.dirname(os.path.abspath(__file__))+'/preview.py').read())
    sheet(ROOTS,os.environ['ROAD_TMP']+'/props')
