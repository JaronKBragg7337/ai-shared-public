# The street side: sidewalk, steps, porch, columns, the stone front, the tower. Outer face of the wall at y=-22.25
from parts import *
from hall import column
from court import dentils
FY=-22.25; G0=-.96; LIME=lambda t=1.,r=.8:(k.tx('lime',(t,t,t),r),setattr(k,'off',(R.random()*5,R.random()*5))); ASH=lambda t=1.:k.tx('ashlar',(t,t,t),.82)
FW=13.6; ZC=8.9
def stonewin(c,w,z0,zs,arch,hood=True,glassy=True,d=.22):
    """a stone surround, sash and dark glass behind it"""
    r=w/2; LIME(1.04); prof=[(.20,0),(.20,.05),(.17,.07),(.06,.055),(.03,.035),(-.006,.03),(-.006,-.02)]; casing(c-r,c+r,zs,z0,prof,arch,mat=lambda:LIME(1.05)); LIME(1.05); k.box(c,-.06,z0-.13,w+.56,.20,.13,.012)
    if arch: LIME(1.08); k.prism([(c-.09,zs+r-.02),(c+.09,zs+r-.02),(c+.14,zs+r+.32),(c-.14,zs+r+.32)],-.12,0,.012)
    elif hood: LIME(1.06); run([(0,zs+.20),(.03,zs+.21),(.03,zs+.36),(.08,zs+.40),(.14,zs+.43),(.15,zs+.49),(0,zs+.53)],c-r-.25,c+r+.25,ends=True)
def sashonly(c,w,z0,zs,arch,rows,d=.22):
    r=w/2; LIME(.95); reveal(c-r,c+r,z0,zs,d,arch); pr=[(0,-.03),(0,.03),(-.055,.03),(-.06,.0),(-.06,-.03)]; y=d-.06; k.vc((.78,.74,.66),.5)
    P=[(c-r,y,z0)]+([(c-r*math.cos(a/16*math.pi),y,zs+r*math.sin(a/16*math.pi)) for a in range(17)] if arch else [(c-r,y,zs),(c+r,y,zs)])+[(c+r,y,z0)]
    with k.dens(1.0):   # every bar gets its own strip of light: they are thinner than one dot of a shared one
        k.sweep(pr,P,n=(0,-1,0)); k.box(c,y,z0,w-.1,.06,.07,0); [k.box(c-r+w*i/3,y,z0,.028,.034,zs-z0,0) for i in(1,2)]; [k.box(c,y,z,w-.1,.034,.03 if i<len(rows)-1 else .05,0) for i,z in enumerate(rows)]
    k.vc((.030,.034,.040),.08); G=[(p[0],y+.01,p[2]) for p in P]; k.face(G,out=(0,-1,0))
def wrap(prof,L=12.85): k.sweep(prof,[(FW,L,0),(FW,0,0),(-FW,0,0),(-FW,L,0)])
def facade():
    lobbyw=[(s*3.9-.65,s*3.9+.65,1.39,3.35,'arch') for s in(-1,1)]; f1=[(s*c-.65,s*c+.65,1.39,3.35,'arch') for s in(-1,1) for c in(7.7,11.0)]; f2=[(s*c-.6,s*c+.6,5.5,7.35) for s in(-1,1) for c in(3.9,7.7,11.0)]+[(-.6,.6,5.5,7.35)]
    with k.at(0,FY,0,0):
        # plinth, ground floor, band, upper floor, cornice, parapet
        ASH(.90); 
        for a,b in((-FW,-5.6),(5.6,FW)): 
            k.tx('ashlar',(.84,.82,.80),.85); rect(a,b,G0,.22,-.10); (rect(a,b,G0,.22,-.10) if 0 else None); LIME(.98); run([(.10,.22),(.09,.27),(.03,.33),(0,.36)],a,b,ends=False)
        ASH(1.0); holewall(-FW,-.95,.0,4.75,[q for q in lobbyw+f1 if q[1]<0]); holewall(.95,FW,.0,4.75,[q for q in lobbyw+f1 if q[0]>0]); holewall(-.95,.95,2.6,4.75,[(-.95,.95,2.6,2.78,'arch')]); LIME(1.03); wrap([(0,4.75),(.03,4.76),(.05,4.80),(.05,4.95),(.10,5.0),(.11,5.06),(0,5.12)]); ASH(1.02); holewall(-FW,FW,5.12,ZC-1.0,f2)
        LIME(1.03); wrap([(0,ZC-1.0),(.03,ZC-.99),(.03,ZC-.80),(.06,ZC-.78),(.06,ZC-.40),(.12,ZC-.36),(.14,ZC-.24),(.34,ZC-.20),(.40,ZC-.08),(.44,ZC-.05),(.44,ZC+.02),(0,ZC+.08)]); 
        for a,b in((-FW,-5.9),(5.9,FW)): dentils(a+.02,b-.02,ZC-.355,-.06,.10,.11,.07,.10)
        LIME(.98); wrap([(-.10,ZC+.06),(-.10,ZC+.95),(-.04,ZC+.96),(-.04,ZC+1.04),(-.10,ZC+1.08),(-.5,ZC+1.08)])
        for q in lobbyw: stonewin((q[0]+q[1])/2,1.3,1.39,3.35,True)
        for q in f1: c=(q[0]+q[1])/2; stonewin(c,1.3,1.39,3.35,True); sashonly(c,1.3,1.39,3.35,True,(2.1,2.75))
        for q in f2: c=(q[0]+q[1])/2; stonewin(c,1.2,5.5,7.35,False); sashonly(c,1.2,5.5,7.35,False,(6.1,6.75))
        for x in(-FW+.45,-9.35,-5.95,5.95,9.35,FW-.45): pilaster(x,.70,.10,.36 if abs(x)>5.6 else 0,4.75,mat=lambda:LIME(1.02)); pilaster(x,.66,.09,5.12,ZC-1.0,mat=lambda:LIME(1.02))
        # the doorway
        casing(-.95,.95,2.78,0,[(.34,0),(.34,.10),(.29,.12),(.12,.09),(.09,.05),(.03,.05),(-.008,.03),(-.008,-.05)],True,mat=lambda:LIME(1.06)); LIME(1.1); k.prism([(-.11,3.70),(.11,3.70),(.17,4.16),(-.17,4.16)],-.17,0,.012)
        k.vc((.70,.62,.50),.6); [k.face([(s*.95,0,0),(s*.95,.12,0),(s*.95,.12,2.78),(s*.95,0,2.78)],out=(-s,0,0)) for s in(-1,1)]
        for s in(-1,1):   # lanterns by the door
            with k.at(s*1.62,0,2.35):
                with k.blob(): k.vc(BRONZE,.4,1); k.box(0,-.03,-.10,.12,.06,.34,.006); k.tube([(0,-.04,.18),(0,-.20,.24),(0,-.24,.20)],.012,5); k.lathe([(.03,.0),(.12,-.06),(.13,-.09),(.11,-.095)][::-1],0,-.24,.20,6); k.lathe([(0,-.52),(.03,-.50),(.075,-.46),(.08,-.44)],0,-.24,.20,6); [k.tube([(math.cos(a)*.105,-.24+math.sin(a)*.105,.11),(math.cos(a)*.075,-.24+math.sin(a)*.075,-.25)],.006,4) for a in[i/6*T for i in range(6)]]
                k.tx('glow',(1,.86,.62),.3); k.lathe([(.068,-.24),(.095,.10)],0,-.24,0,6,smooth=0); lamp(0,-.42,-.05,38,.06)
    for s in(-1,1):   # the ends of the building
        with k.at(s*FW,0,0,90*s):
            a,b=((FY,-9.4) if s>0 else (9.4,-FY)); w=[(v-.6,v+.6,1.39,3.55) for v in((-19.2,-16.6) if s>0 else (16.6,19.2))]; w2=[(v-.6,v+.6,5.5,7.35) for v in((-19.2,-16.6,-12.1) if s>0 else (12.1,16.6,19.2))]; c=-12.1*s; ASH(1.0)
            with k.dens(.6):
                k.tx('ashlar',(.84,.82,.80),.85); rect(a-(.10 if s>0 else 0),b+(.10 if s<0 else 0),G0,.22,-.10); LIME(.98); k.sweep([(.10,.22),(.09,.27),(.03,.33),(0,.36)],[(b,0,0),(a,0,0)]); ASH(1.0); holewall(a,b,.36,4.75,w+[(c-.95,c+.95,1.39,3.1,'arch')]); ASH(1.02); holewall(a,b,5.12,ZC-1.0,w2); 
                for q in w: stonewin((q[0]+q[1])/2,1.2,1.39,3.55,False); sashonly((q[0]+q[1])/2,1.2,1.39,3.55,False,(2.1,2.8))
                for q in w2: stonewin((q[0]+q[1])/2,1.2,5.5,7.35,False); sashonly((q[0]+q[1])/2,1.2,5.5,7.35,False,(6.1,6.75))
                stonewin(c,1.9,1.39,3.1,True)
        # the courtroom's own outside wall, with real openings on the west
    with k.dens(.5):
        with k.at(-6.95,0,0,-90): ASH(1.0); holewall(-11.6,9.4,G0,ZC,[(-c-.75,-c+.75,1.5,4.25,'arch') for c in(-6.85,-3.75,-.65,2.45)]); LIME(1.03); run([(0,ZC-.6),(.06,ZC-.55),(.10,ZC-.3),(.34,ZC-.20),(.44,ZC-.05),(.44,ZC+.02),(0,ZC+.08)],-11.6,9.4)
        with k.at(-6.95,0,0,-90): 
            for c in(-6.85,-3.75,-.65,2.45): casing(-c-.75,-c+.75,4.25,1.5,[(.20,0),(.20,.05),(.17,.07),(.06,.055),(.03,.035),(0,.03),(0,-.02)],True,mat=lambda:LIME(1.05))
        with k.at(0,-9.4,0,180): ASH(.98); rect(6.95,FW,4.0,ZC)
        LIME(.7); k.vc((.24,.24,.24),.9); top(-FW,FW,FY,-9.4,ZC+.5); top(-6.95,13.4,-9.4,11.6,ZC-.2)
def portico():
    yb,yf=FY,-23.12
    for x in(-4.75,-1.85,1.85,4.75):
        column(x,-22.86,0,6.55,.33,lambda:LIME(1.04))
        with k.at(x,-22.86,0):   # scrolls
            LIME(1.08)
            with k.blob(.8):
                for s in(-1,1): 
                    for d in(-1,1): k.lathe([(0,-.045),(.05,-.045),(.05,-.02),(.10,-.028),(.115,-.015),(.115,.05)] if d<0 else [(.115,-.05),(.115,.015),(.10,.028),(.05,.02),(.05,.045),(0,.045)],s*.31,d*.27,6.38,14,'y')
                    k.box(s*.31,0,6.29,.15,.50,.18,.02)
    for x in(-4.75,-1.85,1.85,4.75):
        with k.at(x,FY,0,0): pilaster(0,.62,.08,0,6.55,mat=lambda:LIME(1.02))
    w=5.25; P=[(w,FY,0),(w,yf-.05,0),(-w,yf-.05,0),(-w,FY,0)]; LIME(1.04); k.sweep([(0,6.55),(0,6.72),(.02,6.73),(.02,6.92),(.05,6.95),(.05,6.99),(0,7.02),(0,7.52),(.03,7.54),(.06,7.60),(.06,7.70),(.26,7.74),(.31,7.84),(.36,7.88),(.36,7.95),(0,8.0)],P); top(-w,w,yf-.05,FY,6.55,-1)
    with k.at(0,yf-.05,0): dentils(-w+.02,w-.02,7.605,-.055,.10,.09,.12,.09); letters('HARLAN COUNTY COURT HOUSE',.42,0,7.265,-.002,.03,lambda:k.vc((.20,.165,.12),.7),space=1.12)
    # the triangle on top
    h=1.62; W=w+.36; y=yf-.05
    with k.at(0,y,0):
        LIME(1.0); k.face([(-W+.25,.02,8.0),(W-.25,.02,8.0),(0,.02,8.0+h-.12)],out=(0,-1,0)); LIME(1.05); pr=[(.17,-.05),(.17,.36),(.11,.36),(.06,.31),(.03,.20),(-.05,.17),(-.09,.06),(-.10,0)]; k.sweep(pr,[(-W,0,7.97),(0,0,7.97+h),(W,0,7.97)],n=(0,-1,0))
        LIME(1.08); k.lathe([(0,-.06),(.30,-.055),(.34,-.09),(.42,-.095),(.47,-.05),(.48,.02)],0,.02,8.62,28,'y'); a,b,c,d=SG['seal']; k.m='sign'; k.c=(.95,.93,.88,fin(.6)); n=24; k.face([(math.cos(i/n*T)*.33,-.042,8.62+math.sin(i/n*T)*.33) for i in range(n)],uv=[((a+c/2+math.cos(i/n*T)*c*.33)/2048,1-(b+d/2-math.sin(i/n*T)*d*.33)/1024) for i in range(n)],out=(0,-1,0))
        LIME(1.03)
        for s in(-1,1): k.tube([(s*.62,-.02,8.42),(s*1.3,-.03,8.24),(s*2.2,-.02,8.30),(s*3.0,.0,8.16)],[.07,.10,.075,.03],7)
    k.vc((.14,.225,.185),.8); L=math.hypot(W,h)
    for s in(-1,1): k.face([(s*W,y-.36,7.97+.18),(0,y-.36,7.97+h+.18),(0,-19.5,7.97+h+.18),(s*W,-19.5,7.97+.18)],out=(0,0,1))
    LIME(1.04); [k.box(s*(W-.06),(y-.30+FY)/2,7.94,.12,FY-y+.30,.23,.01) for s in(-1,1)]   # gutters close the gap under the roof edge
    k.tx('lime',(.92,.90,.86),.55)
    # porch floor and six steps
    with k.flat((1,0,0),(0,1,0)): top(-5,5,-23.667,FY,0)
    for i in range(6):
        ya=-26+i*.4667; z=G0+.16*(i+1); LIME(.96,.6); yb_=ya+.4667 if i<5 else -23.66; 
        with k.at(0,ya,0): LIME(.98,.6); rect(-5,5,z-.16,z-.045,.02); k.sweep([(0,z-.045),(.025,z-.035),(.025,z-.010),(.012,z)],[(5,.02,0),(-5,.02,0)])
        if i<5: 
            with k.flat((1,0,0),(0,1,0)): LIME(.95,.6); top(-5,5,ya+.008,ya+.4667+.02,z)
        k.walk(-5,5,ya,ya+.4667,z)
    k.walk(-5,5,-23.2,-22.25,0); k.tx('conc',(.9,.9,.89),.85); top(-5.02,5.02,-26.03,-25.97,G0+.001)
    for s in(-1,1):   # side walls of the steps, each with a lamp post
        x=s*5.42; LIME(1.0); k.box(x,-24.55,G0,.84,3.1,1.06,.0,skip='-z,+z'); LIME(1.05); k.box(x,-24.55,G0+1.06,1.0,3.26,.16,.02); k.box(x,-22.6,G0,.84,.72,1.06,0,skip='-z'); k.stop(x,-24.3,.95,3.9,G0,1.6)
        with k.at(x,-25.35,G0+1.22):
            with k.blob(.8): LIME(1.0); k.box(0,0,0,.44,.44,.22,.015); k.vc(BRONZE,.42,1); k.lathe([(.17,.22),(.17,.27),(.10,.33),(.055,.42),(.075,.50),(.045,.60),(.038,1.75),(.06,1.80),(.04,1.86),(.09,1.95),(.10,2.0)],seg=12); [k.tube([(0,0,1.60),(d*.22,0,1.56),(d*.36,0,1.66),(d*.36,0,1.76)],[.022,.018,.018,.03],6) for d in(-1,1)]
            opal(0,0,2.18,.19,120); opal(-.36,0,1.90,.12,40); opal(.36,0,1.90,.12,40)
        k.brass(.28)
        with k.blob(.6):
            xx=s*2.75; k.tube([(xx,-26.05,G0+.02),(xx,-26.05,G0+.93),(xx,-25.95,G0+1.0),(xx,-23.70,.93),(xx,-23.50,.93),(xx,-23.50,0)],.022,7); [k.tube([(xx,y_,z_),(xx,y_,z_+.90)],.014,6) for y_,z_ in((-25.3,-.62),(-24.6,-.40))]
        k.stop(s*2.75,-24.8,.08,2.6,G0,1.0)
def floods():
    """lamps in the lawn and on the porch roof, for the night"""
    for s in(-1,1):
        with k.at(s*7.9,-25.35,G0+.03):
            with k.blob(): k.vc(BRONZE,.45,1); k.box(0,0,0,.30,.16,.05,.006); k.box(0,.02,.05,.26,.12,.14,.012)
        lamp(s*7.9,-25.35,-.62,230,.10); lamp(s*12.6,-25.35,-.62,150,.10); lamp(s*2.7,-22.55,9.45,260,.12)
def streetlamps():
    """two at the curb"""
    for s in(-1,1):
        with k.at(s*9.6,-31.08,G0):
            with k.blob(.8): k.vc(BRONZE,.42,1); k.lathe([(.17,0),(.17,.10),(.10,.17),(.072,.80),(.09,.86),(.058,.92),(.046,3.40),(.075,3.46),(.050,3.52),(.105,3.62)],seg=12)
            opal(0,0,3.83,.23,620); k.stop(0,0,.2,.2,0,3)
def ground():
    x0,x1=-15.,24.; XW=-30.   # nothing of ours lies west of XW: Canal Street has its own ground
    with k.dens(.30):
        k.tx('conc',(1,1,1),.85)
        with k.flat((1,0,0),(0,1,0),2.4):   # fine enough that the shadow of a lamp post reaches from its foot to its globe
            n=20
            for i in range(n):
                a=x0+(x1-x0)*i/n; b=x0+(x1-x0)*(i+1)/n; t=.92+R.random()*.14
                for c,d in((-31.35,-28.65),(-28.65,-26.0)): t=.92+R.random()*.14; k.tx('conc',(t,t,t*.99),.85); k.off=(R.random()*4,R.random()*4); top(a+.012,b-.012,c+(.012 if c>-31 else -.016),d-(.012 if d<-27 else 0),G0)
            k.vc((.16,.15,.13),.95); cells([x0]+[v for i in range(1,n) for v in(x0+(x1-x0)*i/n-.012,x0+(x1-x0)*i/n+.012)]+[x1],[-31.35,-28.662,-28.638,-26.0],lambda x,y:(min(abs((x-x0)%((x1-x0)/n)),(x1-x0)/n-abs((x-x0)%((x1-x0)/n)))<.012 or abs(y+28.65)<.012),G0-.002)
        k.tx('lime',(.72,.72,.72),.8); k.box((XW+40)/2,-31.43,G0-.16,40-XW,.16,.16,.015)
        with k.flat((1,0,0),(0,1,0),.4):   # the walk and the lawns go on past the building
            for a,b in((XW,x0),(x1,40)): k.tx('conc',(.97,.97,.96),.85); top(a,b,-31.366,-26,G0); k.tx('grass',(1,1,1),.95); top(a,b,-26,12,G0+.03)
        k.tx('asph',(1,1,1),.92)
        with k.flat((1,0,0),(0,1,0),.6): top(XW,40,-41,-31.5,G0-.15)
        k.vc((.72,.50,.09),.8)
        for y in(-36.18,-36.32): top(XW,40,y-.05,y+.05,G0-.146)
        k.tx('lime',(.72,.72,.72),.8); k.box((XW+40)/2,-41.08,G0-.16,40-XW,.16,.16,.015); k.tx('conc',(.95,.95,.94),.85); top(XW,40,-43.4,-41.16,G0); k.tx('grass',(1,1,1),.95); 
        with k.flat((1,0,0),(0,1,0),.35): top(XW,40,-75,-43.4,G0-.01)
        with k.flat((1,0,0),(0,1,0),.8): 
            for a,b,c,d in((-15,-5.84,-26,FY),(5.84,24,-26,FY),(-15,-FW,FY,12),(FW,24,FY,12),(-FW,-6.95,-9.4,12)): k.tx('grass',(1,1,1),.95); top(a,b,c,d,G0+.03)
        k.tx('lime',(.8,.8,.8),.8)
        for a,b in((-15,-5.84),(5.84,24)): k.box((a+b)/2,-26.06,G0,b-a,.12,.10,.01)
    k.walk(-15,24,-31.5,-26,G0); k.walk(-15,24,-41,-31.5,G0-.15); 
    for s in(-1,1): k.stop(s*14.9,-25.0,18.1,2.1,G0,.5)
    # hedges along the front, trimmed but not perfect
    for s in(-1,1):
        with k.at(s*9.7,-23.3,G0):
            with k.dens(.5):
                n=26; m=9; P=[[(-3.55+7.1*i/n+R.uniform(-.03,.03),math.cos(a)*.42*(1+.0)+R.uniform(-.035,.035),.03+max(0,math.sin(a))**.6*.80+R.uniform(-.03,.03)) for i in range(n+1)] for a in[math.pi*j/m for j in range(m+1)]]; k.tx('grass',(.42,.52,.40),.95); k.gid+=1; g=k.gid; ch=Chart(d=k.dn)
                for j in range(m):
                    for i in range(n): q=[P[j][i],P[j][i+1],P[j+1][i+1],P[j+1][i]]; k.face(q,lm=[(i*.27,j*.2),(i*.27+.27,j*.2),(i*.27+.27,j*.2+.2),(i*.27,j*.2+.2)],ch=ch,out=(0,math.cos(math.pi*(j+.5)/m),math.sin(math.pi*(j+.5)/m)),smooth=1,gid=g)
                for e in(0,n): k.face([P[j][e] for j in range(m+1)],out=(1 if e else -1,0,0))
    # a flagpole on the lawn
    with k.at(9.6,-25.0,G0):
        with k.blob(.5): LIME(1.0); k.lathe([(.42,0),(.42,.22),(.36,.28),(.10,.30)],seg=14); k.vc((.75,.75,.74),.3,1); k.lathe([(.07,.28),(.045,9.2)],seg=10); k.brass(.2); k.globe(0,0,9.28,.09,10,6)
        a,b,c,d=SG['us']; k.m='sign'; k.c=(1,1,1,fin(.7)); P=[[(.06+1.75*i/14,.10*math.sin(i*.62)*(i/14)**.6,8.95-.95*j/5-.22*(i/14)**1.6-.02*math.sin(i*.8+j)) for i in range(15)] for j in range(6)]; k.grid(P,lambda j,i:((a+4+(c-8)*i/14)/2048,1-(b+3+(d-6)*j/5)/1024),out=(0,-1,0))
def tree(x,y,h,z=G0,seed=1,near=False):
    """bare in December, a few brown leaves still holding on"""
    r=random.Random(seed*7+1); tips=[]
    def limb(p,d,L,R0,lev):
        n=(4,3,2,2)[lev]; P=[p]; q=V(p); d=V(d).normalized(); D=[d]
        for i in range(n): d=(d+V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.5,.9)))*(.07,.16,.20,.22)[lev]).normalized(); q=q+d*(L/n); P.append(tuple(q)); D.append(d)
        R1=R0*(.55,.42,.35,.3)[lev]; k.tube(P,[R0+(R1-R0)*i/n for i in range(n+1)],((8,6,4,3) if near else (6,4,3,3))[lev],False)
        last=2 if not near else 3
        m=(5,4,4,3)[lev]; 
        if lev==last: 
            for i in range(9 if near else 7): t=r.uniform(.25,1); j=min(n-1,int(t*n)); a=V(P[j]).lerp(V(P[j+1]),t*n-j); u=(D[j]+V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.3,1)))*.8).normalized(); e=a+u*L*r.uniform(.45,.95); w=u.cross(V((r.uniform(-1,1),r.uniform(-1,1),.2))).normalized()*(.007 if near else .016); k.face([tuple(a-w),tuple(a+w),tuple(e)],out=(0,-1,0)); tips.append(e)
            return
        for i in range(m):
            t=(i+.6+r.uniform(-.3,.3))/m*.62+.38 if lev else (i+.9)/m*.5+.5; j=min(n-1,int(t*n)); a=V(P[j]).lerp(V(P[j+1]),t*n-j); an=i*2.4+r.uniform(-.5,.5); s=D[j].cross(V((0,0,1)) if abs(D[j].z)<.9 else V((1,0,0))).normalized(); c=D[j].cross(s); o=(s*math.cos(an)+c*math.sin(an)); u=(D[j]*(.75 if lev else .62)+o*.62+V((0,0,.18))).normalized(); limb(tuple(a),u,L*r.uniform(.56,.80)*(1.05 if lev==0 else 1),(R0+(R1-R0)*t)*.62,lev+1)
        limb(P[-1],D[-1],L*.62,R1*.95,lev+1)
    with k.at(x,y,z,r.random()*360):
        with k.blob(.35):
            g=r.uniform(.9,1.15); k.vc((.150*g,.122*g,.098*g),.95); limb((0,0,-.05),(0,0,1),h*.46,h*.026,0); k.lathe([(h*.040,-.05),(h*.031,.12),(h*.0265,.40)],seg=8)
            for e in tips:
                if r.random()<(.20 if near else .10): s_=r.uniform(.04,.07)*(1 if near else 1.7); k.vc(r.choice([(.36,.19,.06),(.28,.13,.05),(.44,.28,.09)]),.85); a=r.random()*T; k.face([(e.x,e.y,e.z),(e.x+math.cos(a)*s_*.5,e.y+math.sin(a)*s_*.5,e.z-s_*.7),(e.x,e.y,e.z-s_*1.6),(e.x-math.cos(a)*s_*.5,e.y-math.sin(a)*s_*.5,e.z-s_*.7)],out=(0,-1,.3))
def tower():
    """the clock tower over the lobby: you see it from down the street"""
    with k.at(0,-18.2,0):
        with k.dens(.45):
            w=2.5; q=[(w,-w,0),(-w,-w,0),(-w,w,0),(w,w,0)]; ASH(1.0); k.sweep([(0,ZC),(0,12.6)],q,True); LIME(1.03); k.sweep([(0,12.6),(.06,12.65),(.10,12.8),(.30,12.95),(.36,13.05),(.36,13.12),(0,13.2)],q,True); q=[(2.2,-2.2,0),(-2.2,-2.2,0),(-2.2,2.2,0),(2.2,2.2,0)]; ASH(1.0); k.sweep([(0,13.1),(0,16.6)],q,True); LIME(1.03); k.sweep([(0,16.6),(.06,16.65),(.10,16.8),(.34,17.0),(.40,17.1),(.40,17.18),(0,17.3)],q,True)
            for z in range(4):
                with k.at(0,0,0,90*z):
                    with k.at(0,-2.2,14.75):   # clock faces
                        LIME(1.08); k.lathe([(1.02,-.06),(1.10,-.12),(1.24,-.12),(1.30,0)],0,0,0,28,'y'); a,b,c,d=SG['clock']; k.m='sign'; k.c=(1,1,1,fin(.4)); n=28; k.face([(math.cos(i/n*T)*1.02,-.05,math.sin(i/n*T)*1.02) for i in range(n)],uv=[((a+c/2+math.cos(i/n*T)*c/2)/2048,1-(b+d/2-math.sin(i/n*T)*d/2)/1024) for i in range(n)],out=(0,-1,0))
                        k.vc(BLACK,.5)
                        for L,wd,an in((.55,.05,270),(.85,.035,310)): a=math.radians(an); ux,uz=math.sin(a),math.cos(a); k.face([(-uz*wd,-.07,ux*wd),(uz*wd,-.07,-ux*wd),(ux*L,-.07,uz*L)],out=(0,-1,0))
                    with k.at(0,-2.5,0): LIME(1.04); [pilaster(x,.5,.08,ZC,12.6,mat=lambda:LIME(1.03)) for x in(-2.2,2.2)]; k.vc((.05,.055,.06),.4); rect(-.55,.55,10.0,12.0,-.01); casing(-.55,.55,12.0,10.0,[(.2,0),(.2,.06),(.05,.06),(0,.0)],mat=lambda:LIME(1.05)); k.vc((.35,.33,.30),.7); [k.box(0,-.03,10.05+i*.16,1.1,.05,.03,0) for i in range(12)]
            k.vc((.125,.215,.175),.75); k.lathe([(2.35,17.25),(2.30,17.5),(2.18,18.2),(1.85,19.0),(1.30,19.7),(.70,20.15),(.45,20.3),(.45,20.9),(.55,20.95),(.30,21.3),(.08,21.6),(.05,22.8),(0,22.9)],0,0,0,24)
def build():
    with k.node('front_lo','front'):
        ground(); floods(); streetlamps(); portico(); import fine; fine.walks()
        with k.node('front_up'): facade(); 
        with k.node('front_far'): 
            tower()
            for i,(x,y,h) in enumerate(((-11.6,-24.2,7.2),(17.2,-24.0,7.8),(-20,-46,8.5),(-11,-49,9.5),(-1,-47,8.2),(9,-50,9.8),(19,-46.5,8.4),(-27,-51,9.6),(30,-50,9.4),(4,-58,10.5),(-15,-60,11),(24,-60,10),(-24.5,-61,10.5))): tree(x,y,h*1.12,seed=i+3,near=i<2)
