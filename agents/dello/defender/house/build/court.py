# The courtroom: x -6.5..6.5, y -9.5..9.5, 6.2 m tall
from parts import *
X0,X1,Y0,Y1=-6.5,6.5,-9.5,9.5
N_=lambda:k.at(0,Y1,0,0); E_=lambda:k.at(X1,0,0,-90); W_=lambda:k.at(X0,0,0,90); S_=lambda:k.at(0,Y0,0,180)
WIN=[-6.85,-3.75,-.65,2.45]
SHADE=(.46,.36,.26); BORD=(.42,.33,.25)
def floor():
    run_=lambda x:abs(x)<.75
    def f(x,y):
        if abs(x)<2.3 and y>7.2: return 0
        if x>4.09 and 0<y<5.75: return 0
        if -5.3<x<3.7 and -1.05<y<6.2:
            e=min(x+5.3,3.7-x,y+1.05,6.2-y)
            if e<.02: k.brass(.4)
            elif .20<e<.225: k.tx('carp',(.80,.55,.22),.95)
            else: k.tx('carp',tuple(v*(1 if e>.2 else .62) for v in(.080,.195,.130)),.97)
            return 1
        if abs(x)<.75 and -9.0<y<-1.75:
            e=min(.75-abs(x),y+9.0,-1.75-y)
            if e<.02: k.brass(.4)
            elif .10<e<.125: k.tx('carp',(.80,.55,.22),.95)
            else: k.tx('carp',tuple(v*(1 if e>.1 else .62) for v in(.080,.195,.130)),.97)
            return 1
        e=min(x-X0,X1-x,y-Y0,Y1-y)
        if e<.40: k.tx('terr',(.40,.33,.27),.22)
        elif e<.418: k.brass(.3)
        else: k.tx('terr',(1,1,1),.20)
        return 1
    xs=[X0,X0+.4,X0+.418,-5.3,-5.28,-5.1,-5.075,-2.3,-.75,-.73,-.65,-.625,.625,.65,.73,.75,2.3,3.475,3.5,3.68,3.7,4.09,X1-.418,X1-.4,X1]; ys=[Y0,Y0+.4,Y0+.418,-9.0,-8.98,-8.9,-8.875,-1.875,-1.85,-1.77,-1.75,-1.05,-1.03,-.85,-.825,0,5.75,5.975,6.0,6.18,6.2,7.2,Y1-.418,Y1-.4,Y1]
    with k.flat((1,0,0),(0,1,0),1.15): cells(xs,ys,f)
    k.walk(X0,X1,Y0,Y1,0)
CORN=[(0,5.24),(.016,5.245),(.024,5.27),(.016,5.30),(.016,5.34),(.045,5.40),(.052,5.44),(.052,5.52),(.085,5.525),(.095,5.555),(.13,5.60),(.18,5.63),(.215,5.66),(.225,5.70),(.225,5.75)]
def upper(x0,x1,holes=(),pil=(),fields=(),field=BUFF):
    """plaster above the paneling, with its cornice"""
    plas(field); holewall(x0,x1,1.5,5.24,holes); plas(IV,.7); run(CORN,x0,x1,miter=True); dentils(x0+.112,x1-.112,5.445,-.052); 
    for x in pil: pilaster(x,.42,.075,1.5,5.24)
    for a,b,c,d in fields: plas(IV,.7); k.sweep([(.045,0),(.045,.012),(.030,.022),(.012,.016),(0,.004)],[(a,0,c),(a,0,d),(b,0,d),(b,0,c)],True,n=(0,-1,0))
def ceiling():
    px,py=2.6,19/7; ow,od=2.18,2.28; xs=[X0]; ys=[Y0]
    for i in range(5): c=X0+px*(i+.5); xs+=[c-ow/2,c+ow/2]
    for j in range(7): c=Y0+py*(j+.5); ys+=[c-od/2,c+od/2]
    xs.append(X1); ys.append(Y1); ino=lambda x,y:any(abs(x-(X0+px*(i+.5)))<ow/2 for i in range(5)) and any(abs(y-(Y0+py*(j+.5)))<od/2 for j in range(7))
    def f(x,y): plas(IV,.75); return not ino(x,y)
    with k.dens(.62):
        with k.flat((1,0,0),(0,1,0)): cells(xs,ys,f,5.75,-1)
        for i in range(5):
            for j in range(7):
                with k.at(X0+px*(i+.5),Y0+py*(j+.5),0):
                    a,b=ow/2,od/2; plas(IV,.75); pr=[(0,5.75),(0,5.79),(.022,5.80),(.034,5.83),(.034,5.92),(.060,5.93),(.085,5.985),(.13,6.01),(.13,6.10),(.15,6.11),(.15,6.20)]; k.sweep(pr,[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0)],True); a-=.15; b-=.15
                    if i==2 and j in(2,3,4):
                        n=5; g=.0
                        for u in range(n):
                            for v in range(n): e=u in(0,n-1) or v in(0,n-1); c=((u in(0,n-1)) and (v in(0,n-1))); k.tx('lay',(.95,.62,.20) if c else ((.42,.66,.46) if e else (1,.95,.82)),.3); w=[-1,-.80,-.27,.27,.80,1]; top(a*w[u],a*w[u+1],b*w[v],b*w[v+1],6.17,-1)
                        with k.blob(.5):
                            k.vc(BRONZE,.4,1); [k.box(a*w_,0,6.14,.022,2*b,.03,0) for w_ in(-.8,-.27,.27,.8)]; [k.box(0,b*w_,6.14,2*a,.022,.03,0) for w_ in(-.8,-.27,.27,.8)]
                    else:
                        plas(CEIL); top(-a,a,-b,b,6.2,-1)
                        if not(i in(1,3) and j in(1,3,5)): 
                            with k.blob(.8): plas(IV,.7); k.lathe([(0,-.055),(.030,-.05),(.045,-.03),(.06,-.022),(.11,-.05),(.16,-.030),(.175,-.018),(.205,-.022),(.215,0)],0,0,6.2,16,ridge=.80)
                        else: chandelier(0,0)
def chandelier(x,y,zb=4.42):
    with k.at(x,y,0):
        with k.blob(.9):
            k.brass(.2); k.lathe([(.012,-.16),(.028,-.15),(.06,-.10),(.13,-.04),(.15,-.02),(.15,0)],0,0,6.2,16); k.cyl((0,0,zb+.50),(0,0,6.06),.011,seg=6); [k.globe(0,0,z,.024,8,5) for z in(zb+.9,zb+1.3)]
            k.lathe([(0,-.16),(.014,-.155),(.022,-.135),(.010,-.115),(.06,-.095),(.13,-.06),(.15,-.03),(.11,.0),(.05,.03),(.032,.07),(.045,.12),(.075,.16),(.055,.21),(.022,.25),(.018,.36),(.036,.40),(.030,.44),(.011,.50)],0,0,zb,14)
            for i in range(6):
                a=i/6*T+.26; c,s=math.cos(a),math.sin(a); k.tube([(c*r,s*r,zb+z) for r,z in((.05,.05),(.16,-.045),(.30,-.075),(.42,-.03),(.475,.05),(.475,.10))],[.013,.012,.011,.011,.011,.011],6,False); k.lathe([(.012,-.02),(.046,0),(.052,.018),(.042,.028)],c*.475,s*.475,zb+.11,10)
        k.tx('glow',(1,.90,.72),.3)
        for i in range(6): a=i/6*T+.26; r=.098; k.lathe([(.036,0),(.074,.022),(r,.080),(.090,.130),(.056,.166),(.030,.178)],math.cos(a)*.475,math.sin(a)*.475,zb+.135,12)
        for i in(0,2,4): a=i/6*T+.26; lamp(math.cos(a)*.475,math.sin(a)*.475,zb+.22,64,.07)
def walls():
    U=lambda:k.node('court_up')
    # north, behind the judge
    with N_():
        for a,b,c in((X0,-4.225,2),(-2.975,-2.95,0),(2.95,X1,4)):
            if c: wainscot(a,b,cols=c)
        plas(BUFF); rect(-4.225,-2.95,1.5,2.42) if 0 else None
        upper(X0,X1,[(-4.075,-3.125,0,2.25)],(-2.62-.62,),[(3.35,6.15,1.78,4.95)]) if 0 else None
        plas(BUFF); holewall(X0,-2.95,1.5,5.24,[(-4.075,-3.125,1.5,2.25)]); holewall(2.95,X1,1.5,5.24); rect(-2.95,2.95,4.4,5.24); plas(IV,.7); run(CORN,X0,X1,miter=True); dentils(X0+.112,X1-.112,5.445,-.052)
        k.sweep([(.045,0),(.045,.012),(.030,.022),(.012,.016),(0,.004)],[(3.35,0,1.78),(3.35,0,4.95),(6.15,0,4.95),(6.15,0,1.78)],True,n=(0,-1,0))
        doorway(-4.075,-3.125,2.25,.3,'p_chambers')
        with k.at(4.75,0,0): framed('hills1',1.62,.98,0,3.02); k.brass(.25); k.box(0,-.07,3.68,.55,.03,.03,.008); k.box(0,-.03,3.66,.03,.06,.03,0)
        reredos()
        # lower wall between the door and the oak screen
        wainscot(-2.975,-2.30,cols=1); wainscot(2.30,2.95,cols=1)
    # west, the windows
    with W_():
        H_=[(c-.75,c+.75,1.5,4.25,'arch') for c in WIN]+[(3.7,4.7,1.5,2.25)]
        upper(Y0,Y1,H_,(-8.42,-5.3,-2.2,.9,5.35),[(5.85,9.15,1.78,4.95)])
        for a,b,c in((Y0,3.55,17),(4.85,Y1,6)): wainscot(a,b,cols=c)
        for c in WIN: window(c,1.5,1.5,4.25); radiator(c)
        for x in(-5.3,-2.2,.9): 
            with k.at(0,-.075,0): sconce(x,2.75)
        doorway(3.7,4.7,2.25,.3,None)
        # small things: a thermostat, a switch plate, a coat hook with a scarf nobody claimed
        with k.blob(): k.vc((.82,.80,.74),.4); k.box(5.0,-.012,1.60,.085,.024,.12,.006); k.brass(.3); k.box(5.0,-.004,1.62+.16,.075,.008,.115,.002)
    # east: jury side. Above the paneling it goes away when you look in from above
    with E_():
        wainscot(Y0,Y1-2.5-.15-9.5+0 if 0 else -7.65,cols=2); wainscot(-6.35,Y1,cols=20)
        with U():
            upper(Y0,Y1,[(-7.5,-6.5,1.5,2.25)],(-8.72,-4.8,-.9,2.2,5.3,8.42),[])
            for a,b in((-4.45,-1.25),): pass
            for x in(-4.8,-.9,2.2,5.3):
                with k.at(0,-.075,0): sconce(x,2.75)
            for a,b in((-.55,1.85),(2.55,4.95),(5.65,8.07)): plas(IV,.7); k.sweep([(.045,0),(.045,.012),(.030,.022),(.012,.016),(0,.004)],[(a,0,1.78),(a,0,4.95),(b,0,4.95),(b,0,1.78)],True,n=(0,-1,0))
            framed('hills2',1.55,.94,3.75,3.1); wallclock(-2.85,3.45,'clock_h','clock_m')
            with k.blob(): k.vc((.80,.78,.72),.5); k.box(-6.15,-.06,3.9,.20,.12,.30,.01)
            casing(-7.5,-6.5,2.25,0); exitsign(-7.0,2.62)
        doorway(-7.5,-6.5,2.25,.3,'p_jury',trim=False)
    # south, the big doors
    with S_():
        wainscot(X0,-1.13,cols=7); wainscot(1.13,X1,cols=7)
        with U():
            upper(X0,X1,[(-.95,.95,1.5,2.6)],(-5.0,-1.75,1.75,5.0),[(-4.45,-2.3,1.78,4.95),(2.3,4.45,1.78,4.95)]); bigcase(.95,2.6); exitsign(0,3.42)
            for x in(-5.0,5.0):
                with k.at(0,-.075,0): sconce(x,2.75)
    # tops of the walls, seen when the room is open
    with k.node('court_lo'):
        k.vc(CUTC,.9); top(-.95-.18+X0*0-5.37,-.95,Y0-.2,Y0,1.498); top(.95,X1,Y0-.2,Y0,1.498); top(X1,X1+.3,Y0-.2,6.5,1.498); top(X1,X1+.3,7.5,Y1+.3,1.498)
        k.vc(IV,.8); top(X0-.45,X0,Y0-.2,Y1+.3,6.2); top(X0,X1+.3,Y1,Y1+.3,6.2); 
        with k.at(X1+.3,Y1,0,90): plas(BUFF); rect(0,.3,1.5,6.2)
        with k.at(X1,Y1,0,-90): plas(BUFF)
def doorway(x0,x1,h,d,plate=None,trim=True):
    """trim, thickness and a name plate round a single door"""
    if trim: casing(x0,x1,h,0)
    k.oak('z',.9); reveal(x0,x1,0,h,d,False,False); k.oak('x',.9,.5); k.box((x0+x1)/2,d/2,0,x1-x0,d,.012,0) if trim else None
    if plate:
        with k.at(0,-.056 if trim else -.056,0): pass
def exitsign(x,z):
    with k.blob(): k.vc((.70,.68,.62),.4); k.box(x,-.03,z-.105,.40,.06,.21,.006)
    sign('exit',.36,.17,x,z,-.0612,.4)
def bigcase(w,h):
    """trim and a shallow cornice over a pair of doors"""
    casing(-w,w,h,0,[(.18,0),(.18,.06),(.155,.06),(.14,.042),(.062,.036),(.05,.048),(.02,.048),(.010,.03),(0,.028),(0,-.02)]); k.oak('x'); k.box(0,-.03,h+.18,2*w+.36,.06,.20,.004); run([(.06,h+.38),(.075,h+.385),(.085,h+.41),(.12,h+.44),(.155,h+.455),(.165,h+.50),(0,h+.515)],-w-.18,w+.18,ends=True)
def wallclock(x,z,a,b,r=.26,h_=9,m_=0):
    with k.at(x,0,z):
        k.oak('z',.62,.3); k.lathe([(r*1.02,-.050),(r*1.10,-.062),(r*1.20,-.055),(r*1.26,-.030),(r*1.28,0)],0,0,0,28,'y'); k.brass(.2); k.lathe([(r*.985,-.036),(r*1.0,-.054),(r*1.03,-.052)],0,0,0,28,'y')
        n=28; u,v,w,q=SG['clock']; k.m='sign'; k.c=(1,1,1,fin(.35)); P=[(math.cos(i/n*T),math.sin(i/n*T)) for i in range(n)]; k.face([(c*r,-.034,s*r) for c,s in P],uv=[((u+w/2+c*w/2)/2048,1-(v+q/2-s*q/2)/1024) for c,s in P],out=(0,-1,0))
        for nm,L,wd,y in((a,r*.56,.016,-.040),(b,r*.86,.010,-.044)):
            with k.node(nm,piv=(0,y,0)):
                with k.blob(): k.vc(BLACK,.4); k.face([(-wd*.6,y,-L*.18),(wd*.6,y,-L*.18),(wd*.75,y,L*.6),(0,y,L),(-wd*.75,y,L*.6)],out=(0,-1,0))
        with k.blob(): k.brass(.2); k.lathe([(0,-.050),(.010,-.048),(.012,-.040),(.012,-.034)],0,0,0,8,'y')
def reredos():
    """the tall oak wall behind the bench"""
    w=2.95; d=.12
    with k.dens(.12): plas(BUFF); rect(-w,w,0,4.4)   # the real wall behind it, so no daylight gets in
    with k.at(0,-d,0):
        B=[-2.80,-1.18,1.18,2.80]
        for a,b,c in((-2.65,-1.33,2),(1.33,2.65,2)): panels(a,b,[.60,1.50,3.0,3.95],c,rl=.12)
        panels(-1.03,1.03,[.60,1.50,2.12],3,rl=.12); seal()
        for x in B: k.oak('z',.94); rect(x-.15,x+.15,.6,3.95,0); fluted(x,.26,.05,.60,3.95,5)
        k.oak('x',.9); run(BASE,-w,w,z=.6)
        # entablature
        k.oak('x',.85); top(-w,w,-.052,.0,3.952,-1)
        pth=[(w,d,0),(w,-.05,0),(-w,-.05,0),(-w,d,0)]; k.oak('x',.98); e=[(0,3.95),(.012,3.955),(.012,4.03),(.022,4.035),(.022,4.085),(.034,4.10),(.034,4.12),(.0,4.13),(.0,4.42),(.02,4.43),(.03,4.46),(.03,4.52),(.06,4.525),(.075,4.56),(.12,4.60),(.155,4.62),(.165,4.665),(.0,4.70)]; k.sweep(e,pth); k.oak('x',.95); dentils(-w,w,4.463,-.08,.05,.055,.035,.05)
        letters('HEAR BOTH SIDES',.215,0,4.275,-.05,.014,lambda:k.vc((.86,.62,.24),.42))
        # a low arched crown over the middle, with a wreath of nothing, just good oak
        r=2.6; a1=math.asin(1.2/r); cz=4.695-r*math.cos(a1); A=[(r*math.sin(a1*(1-i/7)),-.05,cz+r*math.cos(a1*(1-i/7))) for i in range(15)]; k.oak('x',.98); k.sweep([(.13,-.02),(.13,.14),(.10,.13),(.055,.10),(.03,.05),(0,.03),(0,0)],A[::-1],n=(0,-1,0)); k.oak('x',.9); k.face([(p[0],-.052,p[2]) for p in A]+[(-1.2,-.052,4.69),(1.2,-.052,4.69)],out=(0,-1,0)); k.oak('z')
        with k.at(0,-.05,0): k.lathe([(0,-.045),(.038,-.04),(.056,-.018),(.075,-.024),(.095,-.010),(.10,0)],0,0,4.85,16,'y',ridge=.85)
        for s in(-1,1): 
            k.oak('z',.9); k.face([(s*w,-0.0,.6),(s*w,d,.6),(s*w,d,3.95),(s*w,0,3.95)],out=(s,0,0))
def seal():
    k.oak('z',1.0); 
    with k.flat():
        rect(-1.03,1.03,2.12,3.95)
    k.oak('z',.98); k.sweep([(.05,0),(.05,.020),(.030,.034),(.010,.022),(0,.0)],[(-.86,0,2.26),(-.86,0,3.82),(.86,0,3.82),(.86,0,2.26)],True,n=(0,-1,0))
    r=.60; n=40; u,v,w,q=SG['seal']
    with k.at(0,0,3.04):
        k.brass(.24); k.lathe([(r*.985,-.030),(r*1.01,-.048),(r*1.045,-.045),(r*1.075,-.020),(r*1.08,0)],0,0,0,40,'y'); k.m='sign'; k.c=(1,1,1,fin(.42)); P=[(math.cos(i/n*T),math.sin(i/n*T)) for i in range(n)]
        with k.dens(1.4): k.face([(c*r,-.030,s*r) for c,s in P],uv=[((u+w/2+c*w*.497)/2048,1-(v+q/2-s*q*.497)/1024) for c,s in P],out=(0,-1,0))
def flag(x,y,z,n,rot,seed=0):
    """a flag on an indoor pole, hanging in folds"""
    with k.at(x,y,z,rot):
        with k.blob(): k.brass(.22); k.lathe([(.15,0),(.155,.02),(.12,.035),(.05,.05),(.028,.10),(.018,.12)],seg=16); k.oak('z',.7,.25); k.cyl((0,0,.10),(0,0,2.36),.0145,seg=8); k.brass(.2); k.lathe([(.016,0),(.024,.02),(.012,.05),(.030,.10),(.022,.15),(0,.24)],0,0,2.36,8)
        u0,v0,w,h=SG[n]; NV,NU=26,16; P=[]; top_=2.30; hoist=.90; fly=1.42
        for i in range(NU+1):
            f=i/NU; row=[]
            for j in range(NV+1):
                q=j/NV; ph=q*3.35*math.pi+seed; am=min(1,f*3.2); az=math.radians(-150+q*235); rr=.022+(.05+.13*q+.03*math.sin(seed+q*9))*am+.034*math.sin(ph*2.0)*am+.02*math.sin(ph*4.1+1+f*2)*am*f; tw=.10*math.sin(ph+f*2.4)*am; z_=top_-q*hoist*(1-.52*am)-f*fly*(.985-.10*q)-.02*math.sin(ph*2)*f; row.append((math.cos(az+tw)*rr,math.sin(az+tw)*rr,z_))
            P.append(row)
        k.m='sign'; k.c=(1,1,1,fin(.62)); ch=Chart(d=k.dn*1.0); k.gid+=1; g=k.gid; uv=lambda i,j:((u0+3+(w-6)*i/NU)/2048,1-(v0+3+(h-6)*j/NV)/1024)
        for i in range(NU):
            for j in range(NV):
                q=[P[i][j],P[i][j+1],P[i+1][j+1],P[i+1][j]]; c=sum((V(p) for p in q),V())/4; k.face(q,uv=[uv(i,j),uv(i,j+1),uv(i+1,j+1),uv(i+1,j)],lm=[(j*.045,i*.09),((j+1)*.045,i*.09),((j+1)*.045,(i+1)*.09),(j*.045,(i+1)*.09)],ch=ch,out=(c.x,c.y,.02),smooth=1,gid=g)
        with k.blob(): k.brass(.3); 
        with k.blob(): [k.tube([(.02,.0,2.33),(.035+.012*s,.03*s,2.05),(.03+.02*s,.045*s,1.62)],.0055,4) for s in(-1,1)]; [k.lathe([(.018,-.11),(.020,-.03),(.012,0),(.006,.012)],.03+.02*s,.045*s,1.62,7) for s in(-1,1)]
def bench():
    zt=1.55
    with k.at(0,7.2,0):
        xs=[-2.3,-1.42,-.5,.5,1.42,2.3]
        for a,b in((-2.12,-1.02),(-.84,.84),(1.02,2.12)): panels(a,b,[.17,1.39],1,st=.10,rl=.11)
        for x in(-2.21,-.93,.93,2.21): k.oak('z',.94); rect(x-.09,x+.09,.17,1.39); fluted(x,.15,.038,.17,1.39,4)
        k.oak('x',.9); path=[(2.3,2.1,0),(2.3,0,0),(-2.3,0,0),(-2.3,1.25,0)]; bs=[(.060,0),(.060,.13),(.050,.155),(.040,.165),(.0,.19)]; k.sweep(bs,path); k.oak('x',.98); k.sweep([(0,1.36),(.014,1.365),(.02,1.385),(.045,1.42),(.075,1.445),(.085,1.47),(.085,1.505)],path)
        k.oak('x',1.02,.24); ls=[(.105,1.505),(.118,1.512),(.118,1.538),(.105,1.55)]; k.sweep(ls,path)
        with k.flat((1,0,0),(0,1,0),1.3): k.oak('x',1.03,.36); top(-2.405,2.405,-.105,.30,1.55); k.oak('y',1.03,.36); top(-2.405,-2.02,.30,1.25,1.55); top(2.02,2.405,.30,2.1,1.55)
        k.oak('x',.7); top(-2.40,2.40,-.10,0,1.505,-1)
        for s,L in((-1,1.25),(1,2.1)):
            with k.at(s*2.3,0,0,-90 if s<0 else 90):
                a,b=(-L,0) if s<0 else (0,L); panels(a,b,[.17,1.39],2 if L<1.5 else 3)
        # the judge's side
        with k.at(0,.30,0,180): panels(-2.02,2.02,[.60,1.50],4,deep=.006)
        for s,L in((-1,1.25),(1,2.1)):
            with k.at(s*2.02,0,0,90 if s<0 else -90): a,b=(.30,L) if s<0 else (-L,-.30); panels(a,b,[.60,1.50],1,deep=.006)
        with k.at(0,1.25,0): k.oak('z'); rect(-2.3,-2.02,.60,1.505,0,1)
        k.oak('x',1.0,.25); k.box(0,.52,1.325,4.0,.46,.035,.006); k.oak('z'); [k.box(x,.52,.60,.04,.42,.725,0) for x in(-1.98,-.62,.62,1.98)]
    k.tx('carp',(.080,.195,.130),.97)
    with k.flat((1,0,0),(0,1,0)): top(-2.02,2.02,7.5,9.4,.60); top(-2.3,-2.02,8.45,9.4,.60)
    for i,(a,b) in enumerate(((-3.14,-2.86),(-2.86,-2.58),(-2.58,-2.30))):
        z=.15*(i+1); k.oak('y',1.0,.3); k.box((a+b)/2-.012,8.93,z-.035,.30,.86,.035,.006); k.oak('y',.9); 
        with k.at(a,8.93,0,-90): rect(-.43,.43,z-.15,z-.035)
        with k.at(0,8.50,0): k.oak('z',.95); rect(a,b,0,z-.035)
        k.walk(a,b,8.5,9.4,z)
    with k.at(-2.30,8.93,0,-90): k.oak('y',.9); rect(-.43,.43,.40,.60); k.oak('z',.9); rect(.43,.485,0,.60); rect(-.57,-.43,0,.60)   # the platform's side, before and behind the steps
    with k.at(2.30,9.45,0,90): k.oak('z',.9); rect(-.055,.055,0,1.55); rect(-.15,-.055,0,.60)
    with k.blob(): k.brass(.22); k.tube([(-3.10,8.52,.15),(-3.10,8.52,1.03),(-3.03,8.52,1.08),(-2.40,8.50,1.42),(-2.31,8.49,1.44)],.014,7)
    k.walk(-2.3,2.3,7.5,9.4,.6); k.stop(0,7.35,4.7,.42,0,1.55); k.stop(-2.16,7.95,.28,1.0,0,1.55); k.stop(2.16,8.3,.28,2.2,0,1.55); k.stop(0,7.72,4.0,.46,.6,1.4)
    swivel(0,8.35,.6,-1.571,True)
    # what a judge keeps in reach
    bankers(-1.72,7.31,1.55,8); mic(-.40,7.66,1.36,-80,.42,.10); pitcher(-1.12,7.68,1.36,1); monitor(1.02,7.62,1.36,180-14,.50,.29); 
    with k.at(1.90,7.33,1.55,0): books(-.24,0,0,5)
    with k.at(.58,7.32,1.55,20):
        with k.blob(1.4): k.oak('x',.62,.25); k.lathe([(.055,0),(.058,.006),(.055,.022),(.045,.026),(0,.026)],seg=16); k.lathe([(0,-.045),(.020,-.043),(.024,-.030),(.019,-.024),(.019,.024),(.024,.030),(.020,.043),(0,.045)],0,.0,.050,12,'x'); k.tube([(0,0,.050),(.0,-.10,.044),(0,-.20,.036)],[.007,.006,.009],6); k.brass(.2); k.lathe([(.0205,-.006),(.0205,.006)],0,0,.050,12,'x')
    with k.at(0,7.245,1.55): 
        with k.blob(1.2): k.oak('x',.7); k.box(0,0,0,.30,.05,.018,.004); k.brass(.25); k.prism([(-.14,.018),(.14,.018),(.14,.066),(-.14,.066)],-.010,.0,.002)
        letters('JUDGE',.030,0,.042,-.0112,.0012,lambda:k.vc((.14,.09,.03),.5))
    lay('paper2',.05,7.72,1.36,.215,.28,184,.006); lay('legalpad',.36,7.74,1.36,.215,.28,172,.012,(.75,.62,.2)); folder(-.62,7.76,1.36,176,4); pens(.30,7.86,1.36,2)
    flag(-1.72,9.02,.60,'us',25,.4); flag(1.72,9.02,.60,'county',-30,2.2)
def witness():
    x0,x1,y0,y1=2.7,4.1,6.7,8.3; k.tx('carp',(.080,.195,.130),.97)
    with k.flat((1,0,0),(0,1,0)): top(x0,x1,y0,y1,.30)
    k.walk(x0,x1,y0,y1,.30); k.walk(4.1,4.42,7.5,8.3,.15); k.oak('y',1,.3); k.box(4.26,7.9,.115,.34,.82,.035,.006); k.oak('y',.9)
    with k.at(4.42,7.9,0,90): rect(-.4,.4,0,.115)
    with k.at(4.26,7.49,0): k.oak('x',.9); rect(-.16,.16,0,.115)
    with k.at(4.1,7.9,0,90): k.oak('x',.9); rect(-.4,.4,.115,.30)
    with k.at(3.4,y0,0): panels(-.70,.70,[.16,1.06],2)
    with k.at(x0,0,0,-90): panels(-y1,-y0,[.16,1.06],2)
    with k.at(x1,0,0,90): panels(y0,7.5,[.16,1.06],1)
    pth=[(x1,7.5,0),(x1,y0,0),(x0,y0,0),(x0,y1,0)]; k.oak('x',.9); k.sweep([(.045,0),(.045,.12),(.030,.15),(0,.165)],pth); k.oak('x',.98); k.sweep([(0,1.045),(.018,1.05),(.022,1.075),(.045,1.10),(.045,1.105),(.058,1.112),(.058,1.138),(.046,1.15)],pth); k.sweep([(-.10,1.15),(-.112,1.138),(-.112,1.112),(-.10,1.10),(-.06,1.10)][::-1] if 0 else [(-.06,1.10),(-.10,1.10),(-.112,1.112),(-.112,1.138),(-.10,1.15)][::-1],pth)
    with k.flat((1,0,0),(0,1,0),1.4): k.oak('x',1.02,.24); top(x0-.046,x1+.046,y0-.046,y0+.10,1.15); k.oak('y',1.02,.24); top(x0-.046,x0+.10,y0+.10,y1,1.15); top(x1-.10,x1+.046,y0+.10,7.5,1.15)
    # inside faces
    with k.at(3.4,y0+.06,0,180): k.oak('z',.95); rect(-.64,.64,.30,1.10)
    with k.at(x0+.06,0,0,90): k.oak('z',.95); rect(y0,y1,.30,1.10)
    with k.at(x1-.06,0,0,-90): k.oak('z',.95); rect(-7.5,-y0,.30,1.10)
    with k.at(x1-.03,7.5,0,180): k.oak('z'); rect(-.03,.03,.30,1.10)
    with k.at(x0+.03,y1,0,180): k.oak('z'); rect(-.03,.03,0,1.10)
    k.oak('x',1,.3); k.box(3.4,6.88,.985,1.24,.20,.025,.004)
    k.stop(3.4,6.73,1.5,.14,0,1.15); k.stop(2.73,7.5,.14,1.6,0,1.15); k.stop(4.07,7.1,.14,.8,0,1.15); k.stop(3.3,8.33,1.3,.06,0,.6)
    woodchair(3.4,7.55,.30,-1.85,OX,True); mic(3.18,6.73,1.15,78,.34,.17)
    # a box of tissues on the rail, one pulled up
    with k.at(3.72,6.727,1.15,6):
        with k.blob(1.4):
            k.vc((.30,.44,.46),.7); k.box(0,0,0,.225,.115,.085,.004); k.vc((.86,.84,.78),.7); k.box(0,-.0578,.02,.16,.0006,.045,0); k.vc((.03,.04,.04),.9); k.lathe([(.05,.0),(0,.0005)],0,0,.0855,10); k.vc((.90,.89,.86),.9)
            P=[[(math.cos(a/9*T)*(.026+.020*i+.010*math.sin(a*2.1+i))*(.5+.5*(i>0)),math.sin(a/9*T)*(.008+.012*i+.006*math.sin(a*3+i)),.082+i*.028+.012*math.sin(a*2.3)*i) for a in range(10)] for i in range(4)]; k.grid(P,lambda i,j:(0,0))
    None; lay('paper3',3.36,6.885,1.012,.20,.17,4,.003)
def clerk():
    x0,x1,y0,y1=-4.5,-2.35,6.42,8.40; k.tx('carp',(.080,.195,.130),.97)
    with k.flat((1,0,0),(0,1,0)): top(x0,x1,y0,y1,.15)
    k.walk(x0,x1,y0,y1,.15); k.oak('x',.95,.3); path=[(x1,y1,0),(x1,y0,0),(x0,y0,0),(x0,y1,0)]; k.sweep([(0,0),(0,.115),(.014,.12),(.014,.145),(.006,.151),(-.05,.151)],path)
    with k.at(-3.4,0,0):
        with k.at(0,6.60,0): panels(-.85,.85,[.16,1.06],3)
        for s in(-1,1):
            with k.at(s*.85,0,0,90*s): a,b=(6.60,7.40) if s>0 else (-7.40,-6.60); panels(a,b,[.16,1.06 if 0 else .86],1)
        k.oak('x',.98,.28); P=[(.85,6.84,0),(.85,6.60,0),(-.85,6.60,0),(-.85,6.84,0)]; k.sweep([(0,1.04),(.02,1.05),(.03,1.08),(.045,1.085),(.045,1.112),(.036,1.12)],P); top(-.886,.886,6.564,6.86,1.12); k.oak('x',.9); 
        with k.at(0,6.86,0,180): rect(-.85,.85,.90,1.12)
        for s in(-1,1): 
            with k.at(s*.85,6.73,0,90*s): k.oak('z'); rect(-.13,.13,.86,1.06)
        k.oak('x',1,.28); k.box(0,7.12,.862,1.74,.58,.038,.006); k.oak('z',.9); [k.box(s*.80,7.10,.15,.05,.55,.71,0) for s in(-1,1)]
        monitor(-.36,7.06,.90,168); monitor(.24,7.04,.90,190)
        with k.blob(): k.vc((.06,.06,.06),.5); k.box(-.08,7.27,.90,.43,.14,.018,.004); k.box(.27,7.27,.90,.065,.105,.022,.006); k.vc((.62,.61,.57),.45); k.box(.66,7.08,.90,.30,.34,.17,.012); k.vc(PAPER,.8); k.box(.66,7.02,1.07,.22,.25,.006,0)
        lay('paper1',-.70,7.15,.90,.215,.28,6,.018); folder(-.68,6.72,1.12,86,3); bankers(.62,6.71,1.12,0); lay('paper2',.05,6.715,1.12,.215,.28,92,.004)
        with k.at(-.30,6.71,1.12): 
            with k.blob(): k.vc((.40,.22,.12),.8); k.lathe([(.045,0),(.060,.09),(.066,.095),(.056,.09),(0,.08)],seg=12); k.vc((.07,.19,.05),.6); [k.tube([(math.cos(a)*.01,math.sin(a)*.01,.08),(math.cos(a)*.05,math.sin(a)*.05,.17+.02*math.sin(a*3)),(math.cos(a)*.11,math.sin(a)*.11,.15+.05*math.sin(a*5))],[.004,.013,.002],4,False) for a in[i*.62 for i in range(10)]]
    k.stop(-3.4,7.0,1.8,.86,0,1.1); swivel(-3.4,7.75,.15,-1.571,False,(.05,.055,.06))
def reporter():
    with k.at(1.7,6.35,0,-33):
        with k.blob(1.2):
            k.vc(BLACK,.4); [k.tube([(0,0,.50),(math.cos(a)*.21,math.sin(a)*.21,.01)],.009,5) for a in(.5,2.6,4.7)]; k.cyl((0,0,.42),(0,0,.70),.012,seg=7); k.vc((.10,.10,.105),.35); k.prism([(-.115,.70),(.115,.70),(.115,.745),(.04,.80),(-.115,.80)] if 0 else [(-.12,.70),(.12,.70),(.12,.76),(-.12,.76)],-.10,.11,.008); k.vc((.70,.69,.66),.35); [k.box(-.075+i*.0215,-.055,.760,.017,.045,.008,0) for i in range(8)]; [k.box(-.075+i*.0215,-.012,.760,.017,.030,.008,0) for i in range(8)]
            k.vc((.03,.035,.04),.2); k.box(0,.10,.76,.20,.012,.11,.002); k.vc(PAPER,.8); k.box(0,.135,.70,.06,.05,.075,0)
    k.stop(1.7,6.35,.3,.3,0,.8)
    with k.at(1.35,5.75,0,math.degrees(1.0)-90):
        with k.blob():
            k.leather((.05,.055,.06))
            with k.at(0,0,.37): k.cushion(.43,.42,.08,.06,.0)
            with k.at(0,-.215,.62,0,0,-82): k.cushion(.38,.24,.055,.06,.012)
            k.vc(BRONZE,.4,1); k.tube([(0,-.05,.36),(0,-.235,.36),(0,-.255,.62)],.012,5); k.cyl((0,0,.08),(0,0,.37),.022,seg=8)
            for i in range(5): a=i/5*T; k.tube([(0,0,.09),(math.cos(a)*.26,math.sin(a)*.26,.055)],[.02,.012],5); k.vc(BLACK,.5); k.globe(math.cos(a)*.26,math.sin(a)*.26,.027,.026,6,4); k.vc(BRONZE,.4,1)
def lectern():
    with k.at(0,3.0,0):
        with k.at(0,.20,0,180): panels(-.28,.28,[.12,1.00],1)
        for s in(-1,1):
            with k.at(s*.28,0,0,90*s): panels(-.20,.20,[.12,1.00],1)
        k.oak('x',.9); q=[(.28,-.2,0),(-.28,-.2,0),(-.28,.2,0),(.28,.2,0)]; k.sweep([(.05,0),(.05,.075),(.035,.10),(0,.12)],q[::1],True,flip=1) if 0 else k.sweep([(.05,0),(.05,.075),(.035,.10),(0,.12)],[(.28,-.2,0),(-.28,-.2,0),(-.28,.2,0),(.28,.2,0)],True)
        k.oak('z',.8); 
        with k.at(0,-.17,0): rect(-.26,.26,.12,.99)
        k.oak('x',.95); k.box(0,-.02,.52,.52,.32,.022,0)
        with k.at(0,-.02,1.045,0,0,12): k.oak('x',1.02,.26); k.box(0,0,0,.64,.50,.03,.008); k.oak('x'); k.box(0,-.235,.03,.60,.018,.018,.004); lay('legalpad',.13,-.01,.031,.215,.28,0,.010,(.75,.62,.2)); 
        mic(-.24,.12,1.09,-70,.22,.10); k.stop(0,0,.66,.5,0,1.12); k.brass(.25)
        with k.at(0,.2005,0,180): pass
def jurybox():
    x0,xm,x1,y0,y1=4.05,5.2,6.5,0.0,5.75; k.tx('carp',(.080,.195,.130),.97)
    with k.flat((1,0,0),(0,1,0)): top(x0+.04,xm,y0,y1,.15); top(xm,x1,y0,y1,.35)
    with k.at(xm,0,0,-90): k.oak('x',.95); rect(-y1,-y0,.15,.33); k.brass(.35); rect(-y1,-y0,.33,.35)
    k.walk(x0+.04,xm,y0,y1,.15); k.walk(xm,x1,y0,y1,.35)
    with k.at(x0-.04,0,0,-90): panels(-y1,-y0,[.10,.87],8)
    with k.at(x0+.04,0,0,90): k.oak('x',.95); rect(y0,y1,.15,.87)
    for s,y in((0,y0-.04),(1,y1+.04)):
        with k.at(0,y,0,180*s): 
            if not s: panels(x0-.04,x1,[.10,.87],3)
            else: panels(-x1,-4.98,[.10,.87],2)
    with k.at(0,y0+.04,0,180): k.oak('x',.95); rect(-x1,-x0,.15,.87)
    with k.at(0,y1-.04,0,0): k.oak('x',.95); rect(4.98,x1,.35,.87)
    with k.at(0,y1,0,180): k.oak('x',.9); rect(-4.98,-x0,0,.135); k.brass(.35); rect(-4.98,-x0,.135,.15); k.oak('x',.88); rect(-x1,-4.94,0,.105,-.05); top(-x1,-4.94,-.05,-.04,.105)   # the step at the jury's gate and the foot of the end panel
    pth=[(x1,y0,0),(x0,y0,0),(x0,y1+.04,0)][::1]; cap=[(.04,.865),(.055,.87),(.062,.895),(.085,.90),(.092,.912),(.092,.934),(.080,.95),(-.080,.95),(-.092,.934),(-.092,.912),(-.085,.90),(-.04,.89)]
    k.oak('x',1.0,.24); k.sweep(cap,pth); k.oak('x',1.0,.24); k.sweep(cap,[(4.98,y1,0),(x1,y1,0)][::-1]); k.oak('x',.9); k.sweep([(.04,0),(.085,.0),(.085,.075),(.065,.10),(.04,.11)][1:],pth)
    k.oak('z'); k.box(4.98,y1,0,.09,.09,.98,.005); k.box(x0,y1,0,.10,.10,1.0,.005); k.box(x0,y0,0,.10,.10,1.0,.005); [k.globe(x,y,z+.03,.045,10,6) for x,y,z in((4.98,y1,.98),(x0,y1,1.0),(x0,y0,1.0))]
    with k.node('gate_jury',piv=(4.94,y1,0)):
        with k.at(4.94,y1,0,180): gate(.84,.30,.88,1)
    k.brass(.22)
    with k.blob(.7): k.tube([(x0+.16,y0+.1,.30),(x0+.16,y1-.95,.30)],.014,6); [k.tube([(x0+.16,y,.30),(x0+.16,y,.15)],.010,5) for y in(.3,1.8,3.3,4.7)]
    for x,z in((4.75,.15),(5.7,.35)):
        for y in(.6,1.5,2.4,3.3,4.2,5.1): swivel(x,y,z,math.pi,False,OX,True,'post')
    k.stop(x0,2.87,.12,5.8,0,.95); k.stop(5.27,y0,2.5,.12,0,.95); k.stop(5.75,y1,1.5,.12,0,.95); k.stop(5.7,2.85,.5,5.1,.15,1); k.stop(4.78,2.85,.34,5.0,.15,1)
    k.stop(4.5,y1,.8,.08,0,.95); k.solid[-1].append('gate_jury')
    lay('legalpad',4.02,1.42,.951,.13,.19,90,.008,(.75,.62,.2)) if 0 else None
def gate(w,z0,z1,n=3):
    """a low swinging leaf, hinge at x=0"""
    k.oak('z'); [k.box(x,0,z0-.16,.055,.045,z1-z0+.16,.004) for x in(.03,w-.03)]; k.oak('x'); [k.box(w/2,0,z,w-.11,.035,h,.004) for z,h in((z0-.12,.12),(z1-.09,.07))]; k.oak('x',1,.26); k.box(w/2,0,z1,w,.075,.035,.010)
    with k.at(0,-.0165,0): panels(.055,w-.055,[z0,z1-.09],1,st=.05,rl=.05,deep=.010)
    with k.at(w,.0165,0,180): panels(.055,w-.055,[z0,z1-.09],1,st=.05,rl=.05,deep=.010)
    with k.blob(): k.brass(.22); [k.box(0,0,z,.03,.055,.07,.0) for z in(z0,z1-.12)]
def bar():
    y=-1.4; P=[.62,1.97,3.32,4.67,6.42]
    for s in(-1,1):
        for i,x in enumerate(P): 
            k.oak('z'); k.box(s*x,y,0,.125,.125,.90,.006); k.box(s*x,y,0,.155,.155,.14,.010); k.box(s*x,y,.80,.145,.145,.03,.006)
            if i==0: k.box(s*x,y,.90,.15,.15,.06,.010); k.globe(s*x,y,1.005,.052,12,7)
        a,b=P[0],6.5; k.oak('x',1.0,.24); k.sweep([(.035,.845),(.045,.855),(.048,.875),(.075,.890),(.082,.905),(.080,.925),(.060,.944),(.03,.95),(-.03,.95),(-.060,.944),(-.080,.925),(-.082,.905),(-.075,.890),(-.048,.875),(-.045,.855),(-.035,.845)],[(s*a+s*.07,y,0),(s*b,y,0)] if s>0 else [(s*b,y,0),(s*a+s*.07,y,0)]); k.oak('x',.8); k.box(s*(a+b)/2,y,.845,b-a,.07,.012,0) if 0 else None
        k.oak('x'); k.box(s*(a+b)/2,y,.10,b-a-.1,.085,.07,.006); k.oak('x'); k.box(s*(a+b)/2,y,.815,b-a-.1,.075,.035,.004)
        for p,q in zip(P,P[1:]):
            n=round((q-p-.125)/.150); [baluster(s*(p+.0625+(q-p-.125)*(i+.5)/n),y,.17,.645) for i in range(n)]
        k.stop(s*(a+b)/2+s*-.03,y,b-a+.14,.14,0,.95)
    for s,n in((-1,'gate_l'),(1,'gate_r')):
        with k.node(n,piv=(s*.55,y,0)):
            with k.at(s*.55,y,0,0 if s<0 else 180): gate(.535,.32,.86,2)
def tables():
    table(2.1,1.3,2.3,.9); table(-2.3,1.3,2.7,.9)
    for x in(-1.45,-2.3,-3.15,1.6,2.6): swivel(x,.5,0,1.571,False,(.10,.052,.030) if 0 else OX)
    z=.76
    # yours: neat, but used
    lay('legalpad',-1.17,1.08,z,.215,.28,-7,.014,(.75,.62,.2)); folder(-1.80,1.16,z,5,6); folder(-2.98,1.10,z,-8,3,(.50,.28,.20)); lay('paper3',-2.18,1.10,z,.215,.28,3,.003); lay('paper1',-2.10,1.13,z+.003,.215,.28,14,.002); mic(-2.12,1.64,z,-118,.095,.07); cup(-2.72,1.50,z); lay('legalpad',-3.26,1.08,z,.215,.28,4,.010,(.75,.62,.2)); books(-2.98,1.55,z,2,True,12); None
    filebox(-3.86,1.42,0,8); filebox(-3.90,.92,0,-12,False); 
    lay('paper2',2.95,1.10,z,.215,.28,-4,.004); lay('legalpad',1.42,1.08,z,.215,.28,3,.012,(.75,.62,.2)); folder(1.92,1.18,z,-6,8); folder(1.95,1.20,z+.040,3,4,(.36,.42,.40)); pitcher(2.42,1.48,z,3); mic(1.70,1.62,z,-70,.36,.17); None; 
    with k.at(2.66,1.17,z,8):   # their laptop
        with k.blob(1.2): k.vc((.30,.30,.31),.35,1); k.box(0,0,0,.31,.215,.014,.004); k.vc((.03,.03,.03),.6); k.box(0,.015,.014,.27,.10,.001,0); k.vc((.30,.30,.31),.35,1)
        with k.at(0,.108,.012,0,0,-14):
            with k.blob(1.2): k.box(0,.004,0,.31,.008,.205,.003)
            sign('monitor',.29,.185,0,.105,-.0004,.25)
    filebox(3.05,1.40,z,-4,False); filebox(3.52,1.30,0,82); filebox(3.50,1.27,.265,86)
    table(-2.9,4.6,1.8,.7,front=False,inlay=None)
    filebox(-3.52,4.62,z,6,False,(.55,.44,.30))
    for x,y,r,c in((-3.02,4.50,14,(.50,.40,.26)),(-2.66,4.66,-8,(.52,.42,.28)),(-2.33,4.50,4,(.50,.40,.26))):
        with k.at(x,y,z,r):
            with k.blob(1.1): k.vc(c,.8); k.box(0,0,0,.24,.32,.028,.012); k.vc((.55,.10,.08),.6); k.box(0,.12,.028,.24,.022,.0012,0)
            with k.at(0,-.02,.0288,0,0,-90): sign('tag',.13,.15)
    # a stack of blank exhibit stands leaning where someone left them
    with k.at(-4.55,5.95,0,38):
        for s,yy in((-.33,0),(.33,0)): k.oak('z',.95); k.tube([(s,-.20,0),(s*.25,.02,1.62)],.016,4)
        k.oak('z'); k.tube([(0,.42,0),(0,.05,1.58)],.015,4); k.oak('x'); k.box(0,-.135,.62,.78,.07,.022,.004)
        with k.at(0,-.112,.645,0,0,-8): k.vc((.80,.78,.72),.85); k.box(0,0,0,.86,.008,.62,.001)
        k.stop(0,.1,.7,.5,0,1.6)
def gallery():
    for y in(-2.7,-3.8,-4.9,-6.0):
        for x in(-3.375,3.375): pew(x,y,4.65)
    for x in(-5.4,-4.75,4.75,5.4): woodchair(x,-9.02,0,1.571)
    with k.at(-2.35,-9.18,0):
        k.oak('x'); k.box(0,0,.72,.95,.38,.03,.006); [k.box(sx*.43,sy*.15,0,.045,.045,.72,.004) for sx in(-1,1) for sy in(-1,1)]; k.box(0,.15,.62,.82,.02,.10,0); k.stop(0,0,.95,.38,0,.8)
        for i,(x,n) in enumerate(((-.30,'paper1'),(-.05,'paper3'),(.22,'paper2'))): lay(n,x,0,.75,.16,.22,R.uniform(-9,9),.012+.01*i)
    with k.at(2.15,-9.22,0):
        with k.blob(): k.vc(BRONZE,.45,1); k.lathe([(.13,0),(.15,.02),(.165,.55),(.17,.60),(.155,.60),(.14,.50),(0,.40)],seg=16)
        k.stop(0,0,.34,.34,0,.6)
    # a coat over a bench, and a paper someone left
    lay('paper2',-1.55,-3.80,.445,.215,.28,24,.002)
    with k.at(4.9,-4.9,0):
        with k.blob(): k.vc((.055,.07,.10),.9); P=[[(x*.42+.03*math.sin(i*1.7+x*3),(.17,.02,-.17,-.215,-.262,-.300,-.338,-.330)[i]+.012*math.sin(x*9+i),(.452,.449,.452,.60,.83,.950,.85,.55)[i]+.006*math.sin(x*11+i*2)) for x in(-.5,-.38,-.25,-.12,0,.12,.25,.38,.5)] for i in range(8)]; k.grid(P[::-1],lambda i,j:(0,0),out=(0,.2,1))
def screen():
    with k.at(-5.42,8.42,0,36.87):
        w,h,z=2.0,1.125,2.50; k.vc((.035,.035,.037),.35); k.box(0,.0,z-h/2-.022,w+.044,.055,h+.044,.008)
        with k.node('exhibit_screen'): k.tx('dark',(.02,.024,.03),.18); k.face([(-w/2,-.0285,z-h/2),(w/2,-.0285,z-h/2),(w/2,-.0285,z+h/2),(-w/2,-.0285,z+h/2)],uv=[(0,0),(1,0),(1,1),(0,1)],out=(0,-1,0))
        k.vc((.06,.06,.065),.45); k.box(0,.10,z-.18,.36,.16,.36,.01); k.cyl((0,.18,z),(0,.78,z),.035,seg=8); k.vc((.02,.02,.02),.6); k.box(0,-.005,z-h/2-.075,1.1,.06,.05,.006)
def stubs():
    """the little hallways behind the side doors"""
    for m,x0,x1,d in((k.at(0,Y1+.3,0,0),-4.7,-2.5,1.5),(k.at(X0-.3,0,0,90),3.2,5.2,1.5)):
        with m:
            with k.dens(.35):
                plas((.62,.58,.48)); rect(x0,x1,0,2.7,d); 
                with k.at(x0,0,0,90): rect(0,d,0,2.7)
                with k.at(x1,0,0,-90): rect(-d,0,0,2.7)
                k.tx('terr',(.8,.8,.8),.3); top(x0,x1,-.3,d,.0); plas(CEIL); top(x0,x1,0,d,2.7,-1); lamp((x0+x1)/2,d*.6,2.5,18,.1)
def doors():
    with k.node('door_public_l','hall',piv=(-.95,Y0-.1,0)):
        with k.at(-.95,Y0-.1,0): leaf(.945,2.59,'court',pull='bar')
    with k.node('door_public_r','hall',piv=(.95,Y0-.1,0)):
        with k.at(.95,Y0-.1,0,180): leaf(.945,2.59,'court',pull='bar')
    with k.node('door_judge',piv=(-4.07,Y1+.06,0)):
        with k.at(-4.07,Y1+.06,0): leaf(.94,2.24,'six')
    with k.node('door_holding',piv=(X0-.06,3.705,0)):
        with k.at(X0-.06,3.705,0,90): leaf(.99,2.24,'six')
    with k.node('door_jury',piv=(X1+.10,7.495,0)):
        with k.at(X1+.10,7.495,0,-90): leaf(.99,2.24,'six')
    for x,y,sx,sy,n in((0,Y0-.1,1.9,.08,'public'),(-3.6,Y1+.06,.95,.08,'judge'),(X0-.06,4.2,.08,1.0,'holding'),(X1+.10,7.0,.08,1.0,'jury')): k.stop(x,y,sx,sy,0,2.3); k.solid[-1].append(n)
def view():
    a,b,c,d=SG['view']
    with k.node('view_west'):
        with k.at(-11.5,0,0,90):
            k.m='view'; k.c=(1,1,1,1); u0,u1=a/2048,(a+c-1)/2048; v0,v1=1-(b+d-2)/1024,1-(b+2)/1024
            k.face([(-13,0,.7),(13,0,.7),(13,0,9.6),(-13,0,9.6)],uv=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)],out=(0,-1,0)); k.face([(-13,0,-3),(13,0,-3),(13,0,.7),(-13,0,.7)],uv=[(u0,v0),(u1,v0),(u1,v0),(u0,v0)],out=(0,-1,0))
def build():
    with k.node('court_lo','court'):
        floor(); walls(); bench(); witness(); clerk(); reporter(); lectern(); jurybox(); bar(); tables(); gallery(); screen(); doors()
        with k.node('nook'): stubs()
        with k.node('court_top'): ceiling()
        with k.node('court_up'): plas(BUFF); [k.box(sx*(X1+.125),(Y1+.125) if sy>0 else Y0-.08,1.52,.22,.22 if sy>0 else .13,4.6,0) for sx in(-1,1) for sy in(-1,1)]; plas(IV,.7); [k.box(sx*(X1-.052),sy*(Y1-.052),5.442,.106,.106,.076,0,jit=False) for sx in(-1,1) for sy in(-1,1)]
        view(); import fine; fine.court()
        # what stops a body: the walls
        for a,b in((X0,-.95),(.95,X1)): k.stop((a+b)/2,Y0-.1,b-a,.2)
        for a,b in((X0,-4.075),(-3.125,X1)): k.stop((a+b)/2,Y1+.15,b-a,.3)
        for a,b in((Y0,3.7),(4.7,Y1)): k.stop(X0-.15,(a+b)/2,.3,b-a)
        for a,b in((Y0,6.5),(7.5,Y1)): k.stop(X1+.15,(a+b)/2,.3,b-a)
        k.walk(X0-1.8,X0,3.2,5.2,0); k.walk(-4.7,-2.5,Y1,Y1+1.8,0); k.walk(X1,X1+.3,6.5,7.5,0); k.walk(-.95,.95,Y0-.2,Y0,0)
