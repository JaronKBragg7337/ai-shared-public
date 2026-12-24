# Second batch of toys (12/23): kitchen, kids' room and hallway for the dollhouse, five more toy cars, a second street and a second city block.
# Loose pieces are Kenney's (CC0). What his furniture kit does not have (counters, stove, sink, fridge, tent, toy chest, coats, clock) is built here to match.
from m_kenney import *
Y1,X0=1.2,-1.5           # inside faces of the back wall and the left wall
WOOD=(.62,.36,.19); PALE=(.80,.56,.34); STEEL=(.50,.51,.54); DARK=(.075,.08,.095); CREAM=(.88,.84,.74)
def disc(k,x,y,z,r,t,seg=18,ax='y',s=-1):
    """a flat round thing on a wall: ax y = back wall (faces -y), ax x = left wall (faces +x)"""
    k.cyl((x,y,z),(x,y+s*t,z),r,seg=seg) if ax=='y' else k.cyl((x,y,z),(x+t,y,z),r,seg=seg)
def frame(k,x,z,w,h,pic,wood=WOOD):
    """a picture on the back wall; pic(k,x0,z0,w,h,y) paints it"""
    y=Y1-.012; k.set(wood,.55); k.box(x,y-.006,z-h/2,w,.022,h,.004); k.set((.93,.91,.85),.8); q=y-.0185; k.poly([(x-w*.41,q,z-h*.39),(x+w*.41,q,z-h*.39),(x+w*.41,q,z+h*.39),(x-w*.41,q,z+h*.39)],toward=(x,-9,z)); pic(k,x-w*.36,z-h*.33,w*.72,h*.66,q-.0012)
def flatpoly(k,P,y): k.poly([(a,y,b) for a,b in P],toward=(P[0][0],-9,P[0][1]))
def rnd(x,z,r,n=14): return [(x+math.cos(i/n*math.tau)*r,z+math.sin(i/n*math.tau)*r) for i in range(n)]
def hill(k,x,z,w,h,y,sky=(.45,.68,.85),grass=(.22,.45,.16),sun=(.95,.68,.10)):
    k.set(sky,.8); flatpoly(k,[(x,z),(x+w,z),(x+w,z+h),(x,z+h)],y); k.set(sun,.8); flatpoly(k,rnd(x+w*.72,z+h*.72,h*.15),y-.001); k.set(grass,.8); flatpoly(k,[(x,z)]+[(x+w,z)]+[(x+w*t,z+h*(.30+.16*math.sin(t*5+.4))) for t in np.linspace(1,0,9)],y-.002)
def boat(k,x,z,w,h,y):
    k.set((.62,.80,.90),.8); flatpoly(k,[(x,z),(x+w,z),(x+w,z+h),(x,z+h)],y); k.set((.10,.28,.50),.8); flatpoly(k,[(x,z),(x+w,z),(x+w,z+h*.30),(x,z+h*.30)],y-.001); k.set((.55,.12,.06),.8); flatpoly(k,[(x+w*.30,z+h*.20),(x+w*.70,z+h*.20),(x+w*.78,z+h*.38),(x+w*.22,z+h*.38)],y-.002); k.set((.93,.90,.82),.8); flatpoly(k,[(x+w*.50,z+h*.42),(x+w*.74,z+h*.42),(x+w*.50,z+h*.90)],y-.002); flatpoly(k,[(x+w*.46,z+h*.42),(x+w*.46,z+h*.78),(x+w*.28,z+h*.42)],y-.002)
def cat(k,x,z,w,h,y):
    k.set((.85,.60,.28),.8); flatpoly(k,[(x,z),(x+w,z),(x+w,z+h),(x,z+h)],y); k.set((.05,.05,.06),.8); flatpoly(k,rnd(x+w*.5,z+h*.24,h*.22),y-.001); flatpoly(k,rnd(x+w*.5,z+h*.58,h*.17),y-.0015); [flatpoly(k,[(x+w*.5+s*h*.16,z+h*.60),(x+w*.5+s*h*.03,z+h*.72),(x+w*.5+s*h*.15,z+h*.88)][::s],y-.002) for s in (-1,1)]; k.set((.80,.85,.20),.5); [flatpoly(k,rnd(x+w*.5+s*h*.065,z+h*.60,h*.030,8),y-.003) for s in (-1,1)]
# ---------------------------------------------------------------- kitchen
def kitchen():
    obs=room((.80,.64,.33),'tile',band=None)(); k=K('fit'); CAB=(.16,.34,.33); T=lambda c,r=.5,m=0:k.set(c,r,m)
    def knob(x,y,z): T((.70,.52,.25),.3,1); k.cyl((x,y,z),(x,y-.014,z),.010,.012,8)
    def fronts(x0,x1,n,z0,z1,y,side=None):
        w=(x1-x0)/n
        for i in range(n): T(CAB,.55); k.box(x0+(i+.5)*w,y,z0,w-.012,.016,z1-z0,.005); knob(x0+(i+.5)*w+(w*.34 if i%2==0 else -w*.34),y-.008,z1-.05 if z0<.5 else z0+.05)
    def base(x0,x1,n):
        T(DARK,.8); k.box((x0+x1)/2,1.05,0,x1-x0,.28,.05); T((.13,.27,.26),.6); k.box((x0+x1)/2,1.03,.05,x1-x0,.33,.375); fronts(x0,x1,n,.06,.415,.862)
    # fridge with a child's drawing on it
    T((.87,.88,.86),.3); k.box(-1.265,1.01,.03,.43,.36,.90,.022); k.box(-1.265,.822,.05,.42,.036,.50,.014); k.box(-1.265,.822,.565,.42,.036,.355,.014); T(DARK,.7); k.box(-1.265,1.02,0,.38,.32,.03); T(STEEL,.3,1); [k.cyl((-1.09,.786,z0),(-1.09,.786,z1),.011,seg=8) for z0,z1 in ((.32,.52),(.60,.78))]; [k.cyl((-1.09,.786,z),(-1.09,.806,z),.007,seg=6) for z in (.34,.50,.62,.76)]
    T((.95,.94,.90),.8); q=.8028; k.poly([(-1.40,q,.62),(-1.22,q,.615),(-1.218,q,.80),(-1.398,q,.805)],toward=(-1.3,-9,.7)); T((.85,.55,.08),.7); k.poly([(a,q-.001,b) for a,b in rnd(-1.275,.752,.024)],toward=(-1.3,-9,.7)); T((.70,.12,.08),.7); k.poly([(-1.365,q-.001,.64),(-1.285,q-.001,.64),(-1.285,q-.001,.70),(-1.365,q-.001,.70)],toward=(-1.3,-9,.7)); T((.12,.25,.55),.7); k.poly([(-1.378,q-.0012,.70),(-1.272,q-.0012,.70),(-1.325,q-.0012,.748)],toward=(-1.3,-9,.7)); T((.75,.10,.10),.4); [k.cyl((x,.805,z),(x,.797,z),.011,seg=8) for x,z in ((-1.31,.797),(-1.18,.86))]; T((.10,.35,.60),.4); k.cyl((-1.23,.805,.88),(-1.23,.797,.88),.011,seg=8)
    base(-1.03,.02,4); base(.42,1.03,2)
    # worktop with a real hole for the sink
    ty=1.015; W=lambda x0,x1,y0,y1:(k.tex('oak',(1.15,.95,.75)),k.box((x0+x1)/2,(y0+y1)/2,.425,x1-x0,y1-y0,.035,.004)); W(-1.04,-.70,.835,1.2); W(-.30,.025,.835,1.2); W(-.70,-.30,.835,.90); W(-.70,-.30,1.10,1.2); W(.415,1.04,.835,1.2)
    T(STEEL,.28,1); B=((-.70,-.30),(.90,1.10)); [k.box(-.50,y,.458,.42,.014,.007,.002) for y in B[1]]; [k.box(x,1.0,.458,.014,.21,.007,.002) for x in B[0]]
    k.box(-.50,1.0,.335,.40,.20,.004); [k.box(x,1.0,.337,.004,.20,.122) for x in (-.698,-.302)]; [k.box(-.50,y,.337,.40,.004,.122) for y in (.902,1.098)]; T(DARK,.6); k.cyl((-.50,1.0,.340),(-.50,1.0,.343),.022,seg=12)
    T(STEEL,.22,1); k.cyl((-.50,1.145,.46),(-.50,1.145,.475),.026,seg=12); k.tube([(-.50,1.145,.47),(-.50,1.145,.60),(-.50,1.125,.635),(-.50,1.085,.645),(-.50,1.055,.625),(-.50,1.05,.595)],.011,8); k.cyl((-.50,1.145,.52),(-.445,1.13,.545),.007,seg=6)
    # stove, pot and kettle
    T((.87,.88,.86),.3); k.box(.22,1.01,.02,.385,.36,.425,.010); T(DARK,.12); k.box(.22,1.01,.445,.39,.365,.014,.004); k.box(.22,.822,.13,.28,.012,.17,.006); T((.20,.20,.22),.25); k.box(.22,.816,.150,.22,.006,.13,.002); T(STEEL,.25,1); k.cyl((.08,.800,.325),(.36,.800,.325),.009,seg=8); [k.cyl((x,.800,.325),(x,.828,.325),.006,seg=6) for x in (.10,.34)]; T(DARK,.4); [k.cyl((x,.830,.395),(x,.812,.395),.016,.014,10) for x in (.09,.17,.27,.35)]
    T((.23,.23,.25),.5); [k.lathe([(r,.0),(r,.003),(r*.72,.003),(r*.72,.0)],x,y,.459,16) for x,y,r in ((.12,.93,.052),(.32,.93,.066),(.12,1.10,.066),(.32,1.10,.052))]
    T((.70,.10,.06),.25); k.lathe([(0,.0),(.064,.0),(.070,.008),(.070,.085),(.073,.090)],.32,.93,.463,18); k.lathe([(.073,.090),(.060,.102),(0,.110)],.32,.93,.463,18); T(DARK,.4); k.lathe([(.012,.108),(.017,.122),(0,.126)],.32,.93,.463,10); [k.box(.32+s*.080,.93,.525,.026,.04,.012,.004) for s in (-1,1)]
    T((.20,.42,.50),.25); k.lathe([(0,0),(.060,0),(.064,.02),(.050,.062),(.030,.078),(0,.082)],.12,1.10,.463,16); T(DARK,.4); k.lathe([(.010,.08),(.012,.094),(0,.097)],.12,1.10,.463,8); k.tube([(.075,1.10,.525),(.080,1.10,.575),(.12,1.10,.595),(.160,1.10,.575),(.165,1.10,.525)],.007,6); T((.20,.42,.50),.25); k.cyl((.165,1.085,.485),(.205,1.06,.535),.012,.007,8)
    # tiles behind the counter, wall cupboards, open shelf with plates
    T((.86,.85,.80),.8); k.box(0,Y1-.004,.46,2.08,.010,.34); n=24
    for i in range(n):
        for j in range(4): T([(.88,.87,.82),(.62,.76,.74),(.80,.84,.80)][(i*7+j*5+i*j)%3],.22); a=-1.035+i*2.07/n; z=.464+j*.084; k.poly([(a+.004,Y1-.0105,z+.004),(a+2.07/n-.004,Y1-.0105,z+.004),(a+2.07/n-.004,Y1-.0105,z+.080),(a+.004,Y1-.0105,z+.080)],toward=(0,-9,z))
    T((.13,.27,.26),.6); k.box(-.525,1.11,.80,.99,.18,.34,.004); fronts(-1.02,-.03,4,.808,1.132,1.012); T((.13,.27,.26),.6); k.box(-.525,1.105,1.14,1.02,.20,.022,.004)
    for z in (.80,.98): k.tex('oak',(1.15,.95,.75)); k.box(.755,1.12,z,.57,.16,.018,.003); T(STEEL,.4,1); [k.beam((x,1.195,z-.05),(x,1.09,z-.002),.012,.008) for x in (.52,.99)]
    for i in range(5): T([(.88,.87,.82),(.55,.72,.74),(.88,.87,.82),(.80,.45,.30),(.88,.87,.82)][i],.3); k.lathe([(0,0),(.052,.0),(.066,.008),(.064,.010),(0,.006)],.60,1.12,.819+i*.0085,18)
    for i,c in enumerate(((.75,.20,.10),(.90,.62,.14),(.20,.42,.50),(.88,.86,.80))): x=.70+i*.080; T(c,.35); k.lathe([(0,0),(.024,0),(.027,.004),(.027,.055),(.024,.055),(.023,.01),(0,.008)],x,1.10,.818,12); k.tube([(x+.026,1.10,.862),(x+.040,1.10,.856),(x+.040,1.10,.838),(x+.026,1.10,.830)],.0045,5)
    for i,(c,h,r) in enumerate((((.80,.52,.22),.10,.030),((.62,.28,.14),.085,.030),((.86,.82,.70),.115,.026),((.30,.46,.18),.08,.032))): x=.56+i*.09; T(c,.35); k.lathe([(0,0),(r,0),(r,h),(r*.86,h+.006)],x,1.12,.998,14); k.tex('oak',(1,.85,.65)); k.lathe([(r*.92,h+.002),(r*.92,h+.018),(0,h+.018)],x,1.12,.998,14)
    # bread board and loaf
    k.tex('oak',(.95,.75,.55)); k.box(.88,.96,.460,.22,.13,.012,.004); T((.62,.34,.12),.85); k.box(.85,.965,.472,.115,.070,.052,.022); T((.86,.70,.44),.9); [k.box(.93+.018*i,.965,.472,.008,.066,.050,.003) for i in range(2)]
    # bar under the window
    k.tex('oak',(1.15,.95,.75)); k.box(-1.355,-.30,.505,.285,1.0,.030,.005); T((.13,.27,.26),.6); [k.box(-1.36,y,0,.24,.035,.505,.004) for y in (-.775,.175)]; T((.90,.62,.14),.35); k.lathe([(0,0),(.024,0),(.027,.004),(.027,.055),(.024,.055),(.023,.01),(0,.008)],-1.30,-.10,.535,12)
    # the table is laid
    for x,y in ((.24,-.29),(.66,-.29),(.24,-.51),(.66,-.51)): T((.90,.89,.85),.3); k.lathe([(0,.002),(.042,.002),(.060,.010),(.058,.013),(.040,.006),(0,.006)],x,y,.352,18); T((.30,.52,.55),.35); k.lathe([(0,.0),(.018,0),(.022,.045),(.019,.045),(.016,.006),(0,.006)],x+(.085 if x<.45 else -.085),y+(.03 if y>-.4 else -.03),.352,10)
    T((.86,.82,.70),.4); k.lathe([(0,0),(.035,0),(.075,.045),(.070,.046),(.032,.008),(0,.006)],.45,-.40,.352,18)
    for x,y,z,r,c in ((-.026,.010,.040,.026,(.75,.09,.05)),(.026,.016,.040,.026,(.88,.42,.05)),(.0,-.028,.040,.026,(.35,.55,.10)),(.002,.004,.075,.025,(.80,.14,.05))): T(c,.35); k.lathe([(0,-r)]+[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(-1.2,1.2,5)]+[(0,r*.92)],.45+x,-.40+y,.355+z,10)
    # clock
    T((.60,.12,.08),.4); disc(k,1.27,Y1,1.02,.095,.022,22); T((.93,.92,.88),.5); disc(k,1.27,Y1-.020,1.02,.080,.004,22); T(DARK,.5); k.beam((1.27,Y1-.026,1.02),(1.27,Y1-.026,1.075),.008,.003); k.beam((1.27,Y1-.027,1.02),(1.305,Y1-.027,1.00),.009,.003)
    return obs+[k.build()]
KITCHEN=[P('f','hoodmodern',.22,1.055,0,z=.83,s=1.0),P('f','toaster',.58,1.02,8,z=.46),P('f','plantsmall1',-.93,1.10,0,z=.46),P('f','plantsmall2',-.13,1.12,0,z=.46),P('f','tablecrosscloth',.45,-.40),P('f','chaircushion',.24,-.12),P('f','chaircushion',.66,-.12),P('f','chaircushion',.26,-.70,180),P('f','chaircushion',.72,-.80,154),P('f','stoolbar',-1.08,-.53,90),P('f','stoolbar',-1.06,-.08,74),P('f','trashcan',1.26,1.03),P('f','rugdoormat',-.50,.70),P('f','plantsmall3',-1.38,-.62,0,z=.535),P('f','books',-1.38,.02,70,z=.535)]
# ---------------------------------------------------------------- kids' room
def star(k,x,y,z,r,c):
    k.set(c,.6); P_=[(math.cos(math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.45),math.sin(math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.45)) for i in range(10)]
    for i in range(10): a,b=P_[i],P_[(i+1)%10]; k.poly([(x,y,z),(x,y+a[0],z+a[1]),(x,y+b[0],z+b[1])],toward=(9,y,z))
def kids():
    obs=room((.80,.50,.36),'plank',band=(.86,.83,.75))(); k=K('kid'); T=lambda c,r=.6,m=0:k.set(c,r,m); C5=((.75,.14,.09),(.90,.60,.10),(.16,.42,.52),(.30,.50,.20),(.88,.84,.74))
    # bunting along the back wall
    y=Y1-.02; A=[(-.80,1.17),(-.42,1.10),(-.02,1.075),(.38,1.10),(.72,1.165),(1.06,1.105),(1.44,1.17)]; T(CREAM,.8); [k.beam((a,y,b),(c,y,d),.007,.007) for (a,b),(c,d) in zip(A,A[1:])]; n=17
    for i in range(n):
        t=(i+.5)/n*(len(A)-1); j=int(t); f=t-j; x=A[j][0]+(A[j+1][0]-A[j][0])*f; z=A[j][1]+(A[j+1][1]-A[j][1])*f; T(C5[i%5],.8); P_=[(x-.046,z),(x+.046,z),(x,z-.105)]; flatpoly(k,P_,y-.005)
    for i,(yy,z,r) in enumerate(((.28,1.10,.050),(.52,1.17,.036),(.72,1.04,.042),(.98,1.12,.052),(1.10,.99,.030),(.10,1.18,.030),(-.78,1.05,.046),(-.95,.90,.034),(-.90,1.16,.030))): star(k,X0+.004,yy,z,r,(.93,.72,.20) if i%3 else (.90,.88,.80))
    frame(k,-.42,.915,.21,.17,hill,PALE); frame(k,-.14,.930,.17,.21,cat,PALE)
    # tent in the corner under the window, its open side to the front right
    cx,cy,R,H,GAP=-1.03,-.70,.40,.80,8; n=10; T(PALE,.6)
    pt=lambda i,h,o=0:Vector((cx+math.cos(i/n*math.tau)*(R*(1-h/H)+o),cy+math.sin(i/n*math.tau)*(R*(1-h/H)+o),h))
    for i in range(0,n,2): u=pt(i,0); t=Vector((cx,cy,H)); k.cyl(u,u+(t-u)*1.17,.011,.009,6)
    for i in range(n):
        for z0,z1,q in ((0,.10,1),(.10,.52,0),(.52,.735,1)):
            if i==GAP and z1<.6: continue
            a_,b_,c_,d_=pt(i,z0),pt(i+1,z0),pt(i+1,z1),pt(i,z1); T((.80,.36,.26) if q else (.90,.86,.76),.9); k.poly([a_,b_,c_,d_],away=(cx,cy,z0)); T((.62,.27,.20) if q else (.72,.68,.60),.9); k.poly([p-Vector((p.x-cx,p.y-cy,0))*.02 for p in (a_,b_,c_,d_)],toward=(cx,cy,z0))
    for i,s in ((GAP,-1),(GAP+1,1)):                                                                      # flaps tied back
        P_=[pt(i,0,.010),pt(i,.52,.006),pt(i+s*.62,.20,.030)]; T((.80,.36,.26),.9); k.poly(P_,away=(cx,cy,.2)); T((.62,.27,.20),.9); k.poly([p-Vector((p.x-cx,p.y-cy,0))*.012 for p in P_],toward=(cx,cy,.2))
    T((.36,.50,.62),.9); k.cyl((cx,cy,0),(cx,cy,.018),R*.90,seg=20)
    # toy chest with its lid up
    with k.at(1.14,-.24,0,rz=-90):
        T((.16,.42,.52),.5); k.box(0,0,.02,.26,.52,.20,.008); T((.12,.33,.42),.5); k.box(0,0,0,.23,.48,.02); T((.06,.14,.17),.8); k.box(0,0,.2202,.22,.48,.001)
        with k.at(-.128,0,.222,ry=-74): T((.16,.42,.52),.5); k.box(.13,0,0,.26,.53,.018,.006)
        T((.75,.55,.22),.3,1); k.box(.133,0,.15,.008,.05,.035,.003)
        for x,yy,r,c in ((-.03,-.13,.060,(.75,.14,.09)),(.03,.06,.052,(.90,.60,.10)),(-.05,.17,.050,(.30,.50,.20)),(.045,-.045,.036,(.88,.84,.74))): ball(k,x,yy,.226,r,c)
    # things on the floor
    ball(k,.70,-.72,.075,.075,(.75,.14,.09),band=(.90,.88,.80))
    for x,yy,z,rz,c in ((-.34,-.58,0,12,0),(-.24,-.60,0,-8,1),(-.29,-.50,0,30,2),(-.30,-.575,.075,20,3),(-.12,-.72,0,48,4),(-.44,-.76,0,-20,1),(-.292,-.567,.150,-6,0)): T(C5[c],.5); q=k.at(x,yy,z,rz=rz); q.__enter__(); k.box(0,0,0,.075,.075,.075,.006); q.__exit__()
    for i,c in enumerate((0,1,2,3)):                                                                      # stacking rings
        T(C5[c],.45); r=.062-.011*i; k.lathe([(r-.018,0),(r-.006,-.001),(r,.010),(r-.006,.022),(r-.018,.022)],.42,-.86,.010+i*.022,16)
    T(PALE,.6); k.cyl((.42,-.86,0),(.42,-.86,.010),.060,seg=16); k.cyl((.42,-.86,0),(.42,-.86,.115),.010,seg=8); ball(k,.42,-.86,.120,.017,C5[0])
    return obs+[k.build()]
def ball(k,x,y,z,r,c,band=None):
    A=np.linspace(-math.pi/2,math.pi/2,9)
    for i,(a,b) in enumerate(zip(A,A[1:])): k.set(band if band and i in (3,4) else c,.4); k.lathe([(max(0,r*math.cos(a)) if i else 0,r*math.sin(a)),(r*math.cos(b) if i<7 else 0,r*math.sin(b))],x,y,z,16)
KIDS=[P('f','bedbunk',-1.195,.63),P('f','bookcaseclosedwide',-.36,1.06),P('f','bear',-.60,1.06,-12,z=.79,s=.42),P('f','books',-.20,1.06,10,z=.79),P('f','desk',.80,.98),P('f','chairdesk',.74,.52,168),P('f','laptop',.74,.95,0,z=.38,s=.85),P('f','lamproundtable',1.07,1.02,0,z=.38,s=.85),P('f','books',.50,1.02,80,z=.38),P('f','ruground',.10,-.34,s=1.15),P('f','bear',.36,-.10,20,s=.62),P('f','pillowblue',-1.02,-.66,50,z=.018),P('f','trashcan',1.32,.92,0,s=.7),
      P('c','race',-.24,-.22,120,s=.062,z=.012),P('c','firetruck',.38,-.52,-60,s=.062,z=.012),P('c','taxi',-.32,-.98,75,s=.062)]
# ---------------------------------------------------------------- hallway
def coat(k,y,c,L,w,x=X0+.075,z=.74):
    """a coat hanging from its hook, with a collar and sleeves"""
    k.set(c,.9); S=[(.0,.018,.014),(-.022,.050,.030),(-.05,w*.5,.045),(-L*.55,w*.53,.050),(-L,w*.62,.055)]
    for (z0,w0,d0),(z1,w1,d1) in zip(S,S[1:]):
        Q=[[(x+sx*d,y+sy*w_,z+zz) for sx,sy in ((-1,-1),(1,-.72),(1,.72),(-1,1))] for zz,w_,d in ((z0,w0,d0),(z1,w1,d1))]
        for i in range(4): j=(i+1)%4; k.poly([Q[0][i],Q[0][j],Q[1][j],Q[1][i]],away=(x,y,z+(z0+z1)/2),smooth=False)
        if zz==-L if 0 else z1==-L: k.poly(Q[1],toward=(x,y,-9))
    for s in (-1,1): k.cyl((x+.005,y+s*w*.46,z-.055),(x+.022,y+s*w*.66,z-L*.72),.030,.026,8)
    k.set([v*.62 for v in c],.9); k.beam((x+.052,y,z-.06),(x+.058,y,z-L+.01),.006,.004); [k.cyl((x+.054,y+.014,z-q),(x+.062,y+.014,z-q),.007,seg=6) for q in np.linspace(.10,L*.75,3)]
def hall():
    obs=hall_room(); k=K('hall'); T=lambda c,r=.6,m=0:k.set(c,r,m)
    # mirror over the little table
    k.tex('oak',(.95,.75,.55)); k.lathe([(.150,0),(.158,-.010),(.150,-.022),(.132,-.022),(.128,-.008)],-.545,Y1,.86,28,'y'); T((.60,.70,.74),.10); disc(k,-.545,Y1-.004,.86,.133,.004,28)
    T((.88,.86,.78),.3); k.lathe([(0,0),(.028,0),(.052,.020),(.048,.021),(.026,.005),(0,.004)],-.62,1.06,.382,16); T((.72,.52,.22),.3,1); k.cyl((-.625,1.055,.392),(-.60,1.075,.395),.005,seg=6); T((.92,.90,.84),.8); [k.box(-.44+.01*i,1.05+.006*i,.381+.004*i,.10,.065,.003) for i in range(3)]
    # pictures climbing the stairs
    frame(k,-.06,.80,.17,.20,boat); frame(k,.19,.965,.17,.15,hill); frame(k,.45,1.10,.17,.20,cat)
    # coats, boots, umbrella stand
    for y,c,L,w in ((.09,(.62,.12,.07),.30,.115),(.245,(.11,.23,.33),.36,.13),(.40,(.80,.52,.10),.22,.095)): coat(k,y,c,L,w)
    for y,c in ((-.045,(.75,.52,.06)),(.025,(.75,.52,.06))):
        T(c,.35); k.box(-1.345,y,0,.115,.044,.042,.012); k.cyl((-1.385,y,.03),(-1.385,y,.135),.026,.029,10); T([v*.5 for v in c],.4); k.box(-1.345,y,0,.120,.048,.010,.003); T(DARK,.9); k.cyl((-1.385,y,.1352),(-1.385,y,.1356),.024,seg=10)
    T((.20,.40,.42),.35); k.lathe([(0,.0),(.056,0),(.066,.010),(.060,.10),(.070,.235),(.062,.235),(.053,.10),(0,.02)],-1.385,-.215,0,16)
    for a,c,h in (((-.02,.02),(.65,.10,.08),.44),((.022,-.012),(.08,.09,.12),.40)): p=Vector((-1.385,-.215,.03)); q=Vector((-1.385+a[0]*1.6,-.215+a[1]*1.6,h)); T(c,.7); k.cyl(p+(q-p)*.35,p+(q-p)*.92,.026,.012,8); k.cyl(p+(q-p)*.1,p+(q-p)*.35,.008,.026,8); T(WOOD,.5); k.tube([q-(q-p)*.08,q+Vector((0,0,.02)),q+Vector((.018,0,.035)),q+Vector((.036,0,.022))],.006,6)
    # tall clock
    X,Y=X0+.085,.83; k.tex('oak',(.62,.42,.30)); k.box(X,Y,0,.17,.24,.14,.006); k.box(X,Y,.14,.13,.18,.52,.004); k.box(X,Y,.66,.16,.24,.25,.006); k.box(X,Y,.905,.18,.27,.025,.006); T((.93,.90,.80),.5); disc(k,X+.080,Y,.785,.086,.004,24,'x'); T((.70,.50,.20),.3,1); [k.cyl((X+.081,Y+math.sin(i/12*math.tau)*.072,.785+math.cos(i/12*math.tau)*.072),(X+.086,Y+math.sin(i/12*math.tau)*.072,.785+math.cos(i/12*math.tau)*.072),.005,seg=5) for i in range(12)]; T(DARK,.5); k.beam((X+.087,Y,.785),(X+.087,Y+.012,.845),.003,.008,up=(0,1,0)); k.beam((X+.088,Y,.785),(X+.088,Y-.038,.800),.003,.009,up=(0,1,0)); T((.05,.045,.04),.2); k.box(X+.064,Y,.20,.004,.115,.40,.001); T((.75,.55,.22),.25,1); k.beam((X+.068,Y+.01,.58),(X+.068,Y-.012,.36),.004,.007,up=(0,1,0)); k.cyl((X+.066,Y-.013,.345),(X+.073,Y-.013,.345),.032,seg=16)
    # school bag at the foot of the stairs
    T((.16,.36,.52),.8); k.box(-.335,.28,0,.15,.09,.17,.026); k.box(-.335,.225,.02,.11,.035,.085,.014); T((.88,.60,.12),.6); k.box(-.335,.206,.085,.09,.006,.010,.002); T((.10,.22,.33),.8); k.tube([(-.36,.29,.165),(-.36,.29,.19),(-.31,.29,.19),(-.31,.29,.165)],.007,6)
    return obs+[k.build()]
def hall_room(W=3.0,D=2.4,H=1.28):
    k=K('room'); t=.06; wall=(.085,.225,.255); wh=(.86,.84,.77); k.tex('oak',(1,1,1)); k.box(0,0,-.10,W+2*t,D+2*t,.06,.012); k.tex('parquet',(1.15,1.05,.95)); k.box(0,0,-.045,W,D,.045); k.set(wall,.85); k.box(0,D/2+t/2,-.04,W+2*t,t,H+.04); k.box(-W/2-t/2,0,-.04,t,D,H+.04)
    k.set(wh,.6); k.box(0,D/2-.004,0,W,.012,.50); k.box(-W/2+.004,0,0,.012,D,.50); k.box(0,D/2-.010,0,W,.025,.07); k.box(-W/2+.010,0,0,.025,D,.07); k.box(0,D/2-.012,.50,W,.032,.028,.004); k.box(-W/2+.012,0,.50,.032,D,.028,.004); [k.box(-W/2+.12+i*.24,D/2-.010,.07,.030,.016,.43) for i in range(12)]; [k.box(-W/2+.010,-D/2+.10+i*.22,.07,.016,.030,.43) for i in range(11)]
    k.set((.90,.88,.82),.5); k.box(0,D/2+t/2,H,W+2*t+.02,t+.02,.03,.005); k.box(-W/2-t/2,0,H,t+.02,D,.03,.005); return [k.build()]
HALL=[P('f','stairs',.655,.840,0,s=.925),P('f','doorway',-1.10,1.150),P('f','sidetabledrawers',-.545,1.075,0,s=.95),P('f','lampsquaretable',-.36,1.09,0,z=.361,s=.75),P('f','doorwayfront',-1.450,-.62,90),P('f','rugdoormat',-1.17,-.62,90),P('f','coatrack',-1.432,.245,90,z=.60),P('f','benchcushionlow',-1.36,.245,90),P('f','rugrectangle',.20,-.42,0,s=.92),P('f','pottedplant',1.24,.24),P('f','cardboardboxclosed',.94,-.86,14),P('f','cardboardboxclosed',1.19,-.80,-9,s=.75)]
# ---------------------------------------------------------------- street and city, second of each
def paint_of(obs,name):
    """the kit's own other colours (variation-a, -b, -c)"""
    for o in obs:
        for m in o.data.materials:
            for n in m.node_tree.nodes:
                if n.type=='TEX_IMAGE' and n.image: n.image=bpy.data.images.load(name,check_existing=True)
def light(obs,n):
    for o in obs:
        k=n*tris(o)/max(1,sum(tris(q) for q in obs))
        if tris(o)>k: act(o); d=o.modifiers.new('d','DECIMATE'); d.ratio=k/tris(o); bpy.ops.object.modifier_apply(modifier='d')
def scene2(items,base,scale,**kw):
    """items: (piece, colour or None, most triangles or None)"""
    def f(id):
        obs=base()
        for it,var,cap in items:
            o=piece(*it[:2],**it[2]); cap and light(o,cap); var and paint_of(o,KN+KIT[it[0]]+'/Textures/variation-%s.png'%var); obs+=o
        scale_all(obs,scale); bake_in(obs); rk_materials(); print('NOTE',id,sum(tris(o) for o in obs)); finish(id,obs,**kw)
    return f
def lane_base():
    """a street that ends in a turning circle"""
    k=K('b'); W,D=9.4,6.2; k.tex('oak'); k.box(0,0,-.26,W+.3,D+.3,.20,.045); k.set((.125,.27,.075),.95); k.box(0,0,-.07,W,D,.07); cx=2.55; R=1.02; w=.84
    def road(q,z,c,r): k.set(c,r); n=30; a0=math.asin((w/2+q)/(R+q)); P_=[(-W/2,-w/2-q,z),(cx-math.cos(a0)*(R+q),-w/2-q,z)]+[(cx+math.cos(a)*(R+q),math.sin(a)*(R+q),z) for a in np.linspace(math.pi+a0,3*math.pi-a0,n)]+[(-W/2,w/2+q,z)]; k.poly(P_[:],toward=(0,0,9)); [k.poly([(a[0],a[1],z),(b[0],b[1],z),(b[0],b[1],0),(a[0],a[1],0)],away=(cx if a[0]>cx-R else a[0],0,z)) for a,b in zip(P_,P_[1:])]
    road(.17,.014,(.64,.63,.60),.85); road(0,.017,(.115,.118,.125),.9); k.set((.135,.29,.080),.95); k.lathe([(.36,.017),(.36,.040),(.33,.050),(0,.055)],cx,0,0,24); k.set((.64,.63,.60),.85); k.lathe([(.41,.017),(.41,.036),(.36,.036),(.36,.045)],cx,0,0,24); k.set((.85,.80,.55),.7); [k.box(-W/2+.35+i*.62,0,.0172,.30,.035,.004) for i in range(9)]
    k.set((.55,.54,.52),.85)
    for x,y0,y1 in DRIVE: k.box(x,(y0+y1)/2,-.005,.30,abs(y1-y0),.016)
    return [k.build()]
DRIVE=[(-3.02,.58,1.35),(-1.05,.58,1.35),(.70,.58,1.35),(-3.30,-.58,-1.35),(-1.62,-.58,-1.35),(.10,-.58,-1.35)]
S=lambda n,x,y,rz=0,var=None,cap=None:(P('s','building-type-'+n,x,y,rz),var,cap)
TR=lambda k_,x,y,s=1:(P('s','tree-'+k_,x,y,0,s=s),None,None); FE=lambda x,y,rz=0:(P('s','fence',x,y,rz),None,None)
STREET=[S('d',-3.75,1.82,0,'b'),S('e',-1.92,1.80,0,None),S('f',-.22,1.98,0,'c'),S('j',1.45,1.86,0,'a'),
        S('n',-3.72,-1.92,180,'a'),S('o',-1.95,-1.80,180,'c'),S('p',-.45,-1.80,180,'b'),S('r',.98,-1.78,180,None),
        S('l',2.72,2.12,0,'b'),S('s',4.02,1.18,-90,'c'),S('u',4.00,-.62,-90,None),S('q',2.72,-2.02,180,'a'),
        *[FE(-4.42+i*.48,2.86) for i in range(9)],*[FE(-.10+i*.48,-2.90) for i in range(6)],*[FE(-2.72,1.55+i*.48,90) for i in range(3)],*[FE(-1.05,-1.55-i*.48,90) for i in range(3)],
        (P('s','fence-low',3.55,-2.36,180,s=.92),None,None),(P('s','planter',-2.45,.86,0),None,None),(P('s','planter',.35,-.88,0),None,None),
        *[TR(a,x,y,s) for a,x,y,s in (('large',-4.45,.92,1),('large',-2.86,2.45,1.1),('small',-1.12,2.62,1),('large',.62,2.60,1.1),('small',2.05,1.25,1),('large',3.62,2.62,1.15),('large',4.42,.28,1),('small',4.40,-1.72,1),('large',1.78,-2.55,1.1),('small',.30,-2.55,1),('large',-1.30,-2.55,1.1),('small',-2.70,-.95,1),('large',-2.88,-2.60,1.15),('small',-4.42,-.90,1),('large',2.55,.0,.9),('small',.62,.90,1))],
        (P('c','suv-luxury',-2.6,.21,-90,s=.18,z=.017),None,700),(P('c','hatchback-sports',.45,-.21,90,s=.18,z=.017),None,700),(P('c','delivery',2.05,-.66,42,s=.18,z=.017),None,700),(P('c','sedan',-3.30,-1.05,180,s=.18,z=.012),None,600)]
C=lambda n,x,y,rz=0,var=None,s=1.2:(P('b','building-'+n,x,y,rz,s=s),var,None); PA=lambda q,x,y,rz=0:(P('b','detail-parasol-'+q,x,y,rz,s=1.05,z=.01),None,None)
CITY=[C('j',-3.0,2.18,0,'a'),C('h',-1.18,2.40,0,None),C('m',1.48,2.36,0,'b'),C('l',3.36,2.28,0,None),C('k',-2.92,-1.02,0,'b'),C('i',1.42,-1.18,0,'a'),C('f',2.88,-1.02,0,None),C('g',3.72 if 0 else 3.72,-2.52,180 if 0 else 0,'b',1.0),
      PA('a',-3.9,-2.45,20),PA('b',-3.2,-2.75,80),PA('a',-2.5,-2.40,140),PA('b',-1.75,-2.72,10),PA('b',2.45,.62,40),PA('a',3.05,.66,0),PA('a',3.70,.60,90),
      TR('small',-4.05,-.45 if 0 else -1.95),TR('large',-1.02,-2.75),TR('large',-1.0,-.75),TR('small',-1.02,.62),TR('small',1.0,.62),TR('large',4.05,-.60 if 0 else .62),TR('small',1.05,-2.75),TR('large',1.95,-2.75),TR('small',2.80,-2.95),TR('small',-4.05,.62),
      (P('c','taxi',-.24,-2.1,180,s=.20,z=-.035),None,600),(P('c','delivery',-2.6,.18,-90,s=.20,z=-.035),None,600),(P('c','sedan-sports',2.4,-.18,90,s=.20,z=-.035),None,600),(P('c','firetruck',.24,1.7,0,s=.20,z=-.035),None,700),(P('c','suv',-3.6,-.18,90,s=.20,z=-.035),None,600)]
if __name__=='__main__':
    V=(1.0,-1.45,.95)
    run({'toy-room-kitchen':scene(KITCHEN,kitchen,.10,view=V,tris_max=14000,size=2048,shelf=640),'toy-room-kids':scene(KIDS,kids,.10,view=V,tris_max=14000,size=2048,shelf=640),'toy-room-hallway':scene(HALL,hall,.10,view=V,tris_max=12000,size=2048,shelf=640),
     'toy-delivery-truck':toy('c','delivery-flat',.19),'toy-sports-car':toy('c','sedan-sports',.15),'toy-luxury-suv':toy('c','suv-luxury',.165),'toy-police-tractor':toy('c','tractor-police',.145),'toy-truck':toy('c','truck',.17),
     'toy-street-two':scene2(STREET,lane_base,.056,size=2048,shelf=768,tris_max=26000,ao_dist=.035,view=(-.8,-1.5,1.25)),'toy-city-block-two':scene2(CITY,city_base,.05,size=2048,shelf=768,tris_max=26000,ao_dist=.035,view=(-.9,-1.5,.95))})
