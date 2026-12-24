# The hall (x -13..13, y -14.5..-9.7, 4.6 m) and the lobby (x -6.5..6.5, y -22..-14.5, 7.5 m)
from parts import *
from court import bigcase,exitsign,wallclock,dentils
HX,HS,HN,HH=13.,-14.5,-9.7,4.6; LX,LS,LH=6.5,-22.,7.5
marb=lambda k_=1.,r=.24:(k.tx('marb',(k_,k_,k_),r),setattr(k,'off',(R.random()*5,R.random()*5)))
DK=(.30,.235,.18)
MB=[(.030,0),(.030,.16),(.018,.18),(.018,.20)]; MC=[(.018,1.30),(.030,1.31),(.036,1.335),(.036,1.375),(.026,1.39),(0,1.39)]
def dado(x0,x1):
    """marble slabs to elbow height"""
    k.tx('marb',DK,.2); run(MB,x0,x1); n=max(1,round((x1-x0)/1.05))
    with k.flat():
        for i in range(n): a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n; j=.93+R.random()*.12; marb(j); rect(a+.002,b-.002,.20,1.30,-.018); k.vc((.25,.21,.17),.6); (i and rect(a-.002,a+.002,.20,1.30,-.018))
    marb(.92); run(MC,x0,x1)
HC=[(0,4.12),(.014,4.125),(.02,4.16),(.012,4.18),(.012,4.22),(.05,4.28),(.06,4.32),(.10,4.36),(.15,4.39),(.16,4.43),(.16,4.46)]
def hwall(x0,x1,holes=(),pil=(),trim=True):
    plas(BUFF); holewall(x0,x1,1.39,4.12,holes); plas(IV,.7); trim and run(HC,x0,x1)
    for x in pil: pilaster(x,.40,.07,1.39,4.12)
def terrazzo():
    m=.42
    def f(x,y):
        if y>HS: e=min(HX-abs(x),HN-y,(y-HS) if abs(x)>4.9 else 9)
        else: e=min(4.9-abs(x),y-LS)
        if y<-20.6 and abs(x)>4.9: e=min(6.5-abs(x),y-LS)
        if e<m: k.tx('terr',(.34,.42,.36),.20)
        elif e<m+.018: k.brass(.3)
        else:
            q=min(abs((abs(x)+1.3)%2.6-2.6*0),2.6-(abs(x)+1.3)%2.6); 
            if abs(abs(x)-1.3)<.0095 or abs(abs(x)-3.9)<.0095 or abs(abs(x)-6.5)<.0095 or abs(abs(x)-9.1)<.0095 or abs(abs(x)-11.7)<.0095: k.brass(.32)
            else: k.tx('terr',(1,1,1) if int((abs(x)+1.3)//2.6)%2==0 else (.90,.86,.80),.18)
        return 1
    gx=[v*s+w for v in(1.3,3.9,6.5,9.1,11.7) for s in(-1,1) for w in(-.009,.009)]
    with k.flat((1,0,0),(0,1,0),1.05): cells([-HX,-HX+m,-HX+m+.018,HX-m-.018,HX-m,HX,-4.9,4.9,-6.5,6.5]+gx,[HS,HS+m,HS+m+.018,HN-m-.018,HN-m,HN],f)
    ry=1.42; cy=-16.4
    with k.flat((1,0,0),(0,1,0),1.05): cells([-6.5,-6.5+m,-6.5+m+.018,-4.9,-4.9+m,-4.9+m+.018,4.9-m-.018,4.9-m,4.9,6.5-m-.018,6.5-m,6.5]+[v for v in gx if abs(v)<4.9],[LS,LS+m,LS+m+.018,-20.6,HS],lambda x,y:0 if(abs(x)>4.9 and y>-20.6) else f(x,y))
    # the seal, laid into the floor
    n=56; u,v,w,q=SG['seal']
    with k.at(0,cy,.003):
        with k.flat((1,0,0),(0,1,0),1.3):
            ring=lambda r0,r1:[k.face([(r0*math.cos(a),r0*math.sin(a),0),(r1*math.cos(a),r1*math.sin(a),0),(r1*math.cos(b),r1*math.sin(b),0),(r0*math.cos(b),r0*math.sin(b),0)],out=(0,0,1)) for a,b in((i/n*T,(i+1)/n*T) for i in range(n))]
            k.m='sign'; k.c=(.92,.92,.92,fin(.22)); k.face([(1.30*math.cos(i/n*T),1.30*math.sin(i/n*T),0) for i in range(n)],uv=[((u+w/2+math.cos(i/n*T)*w*.497)/2048,1-(v+q/2-math.sin(i/n*T)*q*.497)/1024) for i in range(n)],out=(0,0,1))
            k.brass(.28); ring(1.30,1.325); k.tx('terr',(.34,.42,.36),.2); ring(1.325,1.50); k.brass(.28); ring(1.50,1.52)
def bench_(x,y,rz,L=1.9):
    with k.at(x,y,0,rz):
        with k.blob(.9):
            k.oak('x',1,.3); k.box(0,0,.405,L,.42,.045,.010); k.box(0,.20,.62,L,.030,.30,.010); k.oak('z')
            for s in(-1,1): k.prism([(-.20,0),(-.12,0),(-.10,.33),(.10,.33),(.12,0),(.23,0),(.23,.95),(.17,.95),(.16,.60),(-.22,.60),(-.22,.55),(-.19,.40)],s*(L/2-.03)-.025,s*(L/2-.03)+.025,.005) if 0 else None
            for s in(-1,1): k.oak('z'); k.box(s*(L/2-.10),0,0,.05,.38,.405,.006); k.box(s*(L/2-.10),.21,.405,.05,.04,.55,.006)
        k.stop(0,0,L,.46,0,.95)
def rope(a,b,z=.86):
    with k.blob(): k.vc((.30,.025,.035),.75); k.tube([(a[0]+(b[0]-a[0])*t/8,a[1]+(b[1]-a[1])*t/8,z-.20*(1-(t/4-1)**2)) for t in range(9)],.017,7)
def stanchion(x,y,h=.95):
    with k.blob(): k.brass(.2); k.lathe([(.16,0),(.165,.012),(.14,.03),(.04,.05),(.022,.07),(.022,h-.06),(.034,h-.05),(.034,h-.03),(.022,h-.02),(.040,h+.01),(.030,h+.045),(0,h+.06)],x,y,0,14)
    k.stop(x,y,.2,.2,0,1)
def stairs(s):
    """look-only: s=-1 west, 1 east"""
    y0=-20.6; n=14; rz,tr=.165,.30; yl=y0+(n-1)*tr; zt=n*rz; a,b=4.9,6.5; HE=HS-.30   # the stairs end where the thick wall between lobby and hall begins
    X=lambda x:s*x
    for i in range(n):
        y=y0+i*tr; z=(i+1)*rz; marb(.96,.3); ye=y+tr if i<n-1 else HE
        k.face([(X(a+.12),y-.02,z),(X(b),y-.02,z),(X(b),ye,z),(X(a+.12),ye,z)],out=(0,0,1)); marb(.90,.3); k.face([(X(a+.12),y,z-rz),(X(b),y,z-rz),(X(b),y,z),(X(a+.12),y,z)],out=(0,-1,0)); k.vc((.30,.05,.045),.95)
    P=[(y0-.10,0),(HE,0),(HE,zt+.12),(yl-.05,zt+.12),(y0-.10,.12)]
    with k.at(X(a),0,0,-90*s): marb(.95,.28); k.face([(-s*0+(p if s<0 else -p) if 0 else (-p if s>0 else p),0,z) for p,z in P],out=(0,-1,0))
    marb(.95,.28); k.face([(X(a+.12),p,z) for p,z in((y0-.1,0),(y0-.1,.12),(yl-.05,zt+.12),(HE,zt+.12),(HE,zt),(yl,zt),(y0,0))],out=(s,0,0)); L=math.hypot(yl-.05-y0+.1,zt); marb(.92,.24)
    k.face([(X(a-.01),y0-.10,.12),(X(a+.13),y0-.10,.12),(X(a+.13),yl-.05,zt+.12),(X(a-.01),yl-.05,zt+.12)],out=(0,-.5,1)); k.face([(X(a-.01),yl-.05,zt+.12),(X(a+.13),yl-.05,zt+.12),(X(a+.13),HE,zt+.12),(X(a-.01),HE,zt+.12)],out=(0,0,1)); k.face([(X(a),y0-.10,0),(X(a+.12),y0-.10,0),(X(a+.12),y0-.10,.12),(X(a),y0-.10,.12)],out=(0,-1,0))
    f=lambda y:.12+max(0,min(1,(y-y0+.1)/(yl-.05-y0+.1)))*zt; m=22
    for i in range(m): y=y0+.12+(HE-.15-y0-.12)*i/(m-1); baluster(X(a+.06),y,f(y),.70,.026,6)
    k.oak('y',.9,.22); hr=[(.03,-.05),(.045,-.03),(.045,-.005),(.030,.012),(-.030,.012),(-.045,-.005),(-.045,-.03),(-.03,-.05)]; pts=[(X(a+.06),y0-.05,f(y0-.05)+.75),(X(a+.06),yl-.05,zt+.12+.75),(X(a+.06),HE,zt+.12+.75)]
    for p,q in zip(pts,pts[1:]): k.box(0,0,0,0,0,0) if 0 else None
    k.tube([pts[0],pts[1],pts[2]],.042,8)
    with k.blob(): k.oak('z',.9); k.box(X(a+.06),y0-.10,0,.17,.17,1.10,.010); k.globe(X(a+.06),y0-.10,1.17,.075,12,7)
    # the wall of the landing, with a door that leads on up
    stanchion(X(a+.28),y0-.35); stanchion(X(b-.18),y0-.35); rope((X(a+.28),y0-.35),(X(b-.18),y0-.35))
    k.stop(X((a+b)/2),(y0-.35+HE)/2,b-a+.05,abs(HE-y0+.35),0,3)
def lobbywalls():
    U=lambda:k.node('hall_up')
    # south wall, the front doors, light from both sides
    with k.at(0,LS,0,180):
        for a,b in((-LX,-1.12),(1.12,LX)): dado(a,b)
        with U():
            H_=[(c-.65,c+.65,1.39,3.35,'arch') for c in(-3.9,3.9)]; plas(BUFF); holewall(-LX,LX,1.39,6.30,[*H_,(-.95,.95,1.39,2.6)]) if 0 else None
            plas(BUFF); holewall(-LX,-.95,1.39,6.30,[H_[0]]); holewall(.95,LX,1.39,6.30,[H_[1]]); holewall(-.95,.95,2.6,6.30,[(-.95,.95,2.6,2.78,'arch')]); 
            for c in(-3.9,3.9): window(c,1.3,1.39,3.35,d=.22,rows=(2.1,2.75),sashy=.12)
            with k.node('fan_front','hall'): fan(0,2.60,.95,2.78)
            lobbycornice(-LX,LX); 
            for x in(-5.55,-2.2,2.2,5.55): pilaster(x,.44,.08,1.39,6.30)
            exitsign(0,4.12)
            k.oak('z',.9); reveal(-.95,.95,0,2.6,.25,False,False)
            for x in(-2.2,2.2):
                with k.at(0,-.08,0): sconce(x,2.7,15)
        casing(-.95,.95,2.6,0,arch=False) if 0 else None
    for s in(-1,1):
        with k.at(s*LX,0,0,-90*s):
            a,b=(-LS*1.0-0,0) if 0 else ((-HS,-LS) if s>0 else (LS,HS)); 
            with U():
                y0=-20.6; plas(BUFF); rect(a,b,0,6.30); lobbycornice(*((a+.30,b) if s>0 else (a,b-.30))); q=(16.0 if s>0 else -16.0); 
                with k.at(q,0,2.31): casing(-.50,.50,2.15,0); k.oak('z',.8); panels(-.49,.49,[0,.92,1.62,2.14],2,y=.02); k.brass(.2); k.globe(.38,-.03,1.0,.03,8,6)
                with k.at(19.0*s,0,0): framed('hills2' if s<0 else 'hills1',1.9,1.15,0,4.15,.09)
                for p in(17.45,20.75): pilaster(s*p,.44,.08,1.92 if p<18 else 0,6.30)
    for s in(-1,1):
        with k.at(s*LX,0,0,-90*s): dado(*sorted((s*20.98,s*22.0)))
    for s in(-1,1):
        with k.at(s*4.9,HS-.15,0,-90*s): marb(.95); rect(-.15,.15,0,1.39)
        marb(1.0); k.box(s*4.915,HS+.0125,0,.05,.09,1.40,.006)   # a marble post covers the ends of the slabs
    # north side: two columns and the beam where the lobby opens into the hall
    with U():
        for s in(-1,1): column(s*2.35,HS+.0,0,3.95,.24)
        with k.at(0,HS+.30,0,180): plas(IV,.7); run([(0,3.95),(.02,3.96),(.03,4.02),(.03,4.36),(.05,4.38),(.07,4.46)],-4.9,4.9)
        plas(IV,.7); top(-4.9,4.9,HS-.30,HS+.30,3.95,-1)
        for s in(-1,1):
            with k.at(s*4.9,HS-.15,0,-90*s): plas(BUFF); rect(-.15,.15,1.39,3.95)
            with k.at(s*4.9,HS+.15,0,90*s): plas(IV,.7); rect(-.15,.22,3.95,4.46)
        for s in(-1,1): 
            with k.at(s*4.9,HS,0,90*-s if 0 else (90 if s<0 else -90)): plas(IV,.7); rect(-.30,.30,0,3.95) if 0 else None
        with k.at(0,HS-.30,0,0): 
            plas(BUFF); rect(-LX,LX,4.6,6.30); lobbycornice(-LX,LX); k.tx('lime',(1.1,1.1,1.1),.6); run([(0,3.95),(.02,3.96),(.03,4.02),(.03,4.42),(.06,4.45),(.10,4.52),(.14,4.56),(.14,4.60),(0,4.62)],-4.9,4.9)
            for x in(-5.55,-2.35,2.35,5.55): pilaster(x,.44,.08,4.62,6.30)
            letters('HARLAN COUNTY COURT HOUSE',.27,0,4.22,-.03,.016,lambda:k.vc((.55,.38,.14),.4)); wallclock(0,5.42,'hall_clock_h','hall_clock_m',.42)
            for s in(-1,1): 
                k.oak('x',.8); plas(IV,.7)
        with k.at(0,HS-.30,0,0):
            for s in(-1,1): plas(BUFF); rect(s*5.7-.8,s*5.7+.8,2.2,4.6)
def lobbycornice(a,b): plas(IV,.7); run([(0,6.30),(.02,6.305),(.03,6.34),(.02,6.36),(.02,6.62),(.05,6.66),(.055,6.80),(.12,6.86),(.20,6.92),(.24,6.98),(.24,7.06)],a,b,miter=True); dentils(a+.112,b-.112,6.69,-.053,.06,.08,.05,.06)
def column(x,y,z0,z1,r=.24,stone=None):
    m=stone or (lambda:k.tx('marb',(1,1,1),.25))
    with k.at(x,y,0):
        m(); k.box(0,0,z0,r*2.9,r*2.9,.10,.006); k.lathe([(r*1.38,z0+.10),(r*1.42,z0+.14),(r*1.36,z0+.19),(r*1.18,z0+.205),(r*1.15,z0+.23),(r*1.24,z0+.26),(r*1.14,z0+.30),(r*1.0,z0+.32),(r*1.0,z0+(z1-z0)*.35),(r*.86,z1-.34),(r*.94,z1-.33),(r*.94,z1-.30),(r*.86,z1-.29),(r*.86,z1-.22),(r*1.0,z1-.19),(r*1.24,z1-.12),(r*1.28,z1-.09)],seg=24); k.box(0,0,z1-.09,r*2.75,r*2.75,.09,.006); k.stop(0,0,r*2.3,r*2.3,z0,z1)
def fan(x,z0,r,zs):
    """a fanlight over a pair of doors"""
    P=[(x-r,0,z0)]+[(x-r*math.cos(a/16*math.pi),0,zs+r*math.sin(a/16*math.pi)) for a in range(17)]+[(x+r,0,z0)]; k.oak('z',.9); k.sweep([(.014,-.05),(.014,.05),(-.06,.05),(-.07,0),(-.07,-.05)],[(p[0],.10,p[2]) for p in P],n=(0,-1,0)); k.box(x,.10,z0+.003,2*r,.12,.09,.006); k.oak('z',.95); casing(x-r,x+r,zs,0,arch=True,prof=[(.18,0),(.18,.06),(.155,.06),(.14,.042),(.062,.036),(.05,.048),(.02,.048),(.010,.03),(0,.028),(0,-.02)])
    with k.blob(1.3):
        q=r*.36; k.sweep([(.016,-.02),(.016,.02),(-.016,.02),(-.016,-.02)],[(x-q*math.cos(a/8*math.pi),.10,zs+q*math.sin(a/8*math.pi)) for a in range(9)],n=(0,-1,0)); [k.tube([(x+math.cos(math.radians(a))*q,.10,zs+math.sin(math.radians(a))*q),(x+math.cos(math.radians(a))*(r-.04),.10,zs+math.sin(math.radians(a))*(r-.04))],.014,4,False) for a in(22,45,67,90,113,135,158)]; k.box(x,.10,zs-.02,2*r-.1,.04,.035,0)
    k.tx('glass',(1,1,1),.05); k.face([(p[0],.105,p[2]) for p in P],out=(0,-1,0)); plas(IV); reveal(x-r,x+r,z0,zs,.25,True,False)
def ceilings():
    with k.dens(.6):
        # hall: plaster beams every bay, a globe in each
        plas(CEIL)
        n=8; w=2*HX/n
        for i in range(n):
            a=-HX+w*i; m=.18; plas(IV,.7); y0,y1=HS,HN
            k.sweep([(0,4.46),(0,4.50),(.02,4.505),(.03,4.54),(.07,4.56),(.09,4.60)],[(a+m,y0+.30,0),(a+w-m,y0+.30,0),(a+w-m,y1-.16,0),(a+m,y1-.16,0)],True)
            plas(CEIL); top(a+m+.09,a+w-m-.09,y0+.39,y1-.25,4.60,-1); 
            if 1: opal(a+w/2,(HS+HN)/2,3.52,.165,95,1.08)
        plas(IV,.7)
        with k.flat((1,0,0),(0,1,0)): 
            bx=[-HX]+[v for i in range(n) for v in(-HX+w*i+.18,-HX+w*(i+1)-.18)]+[HX]; cells(bx,[HS,HS+.30,HN-.16,HN],lambda x,y:0 if any(-HX+w*i+.18<x<-HX+w*(i+1)-.18 for i in range(n)) and HS+.30<y<HN-.16 else 1,4.46,-1)
        # lobby: nine coffers and one big lantern
        cx,cy=13/3,7.2/3; plas(IV,.75)
        xs=[-LX]+[v for i in range(3) for v in(-LX+cx*i+.37,-LX+cx*(i+1)-.37)]+[LX]; ys=[LS]+[v for j in range(3) for v in(LS+cy*j+.35,LS+cy*(j+1)-.35)]+[HS-.30]; ins=lambda x,y:any(-LX+cx*i+.37<x<-LX+cx*(i+1)-.37 for i in range(3)) and any(LS+cy*j+.35<y<LS+cy*(j+1)-.35 for j in range(3))
        with k.flat((1,0,0),(0,1,0)): cells(xs,ys,lambda x,y:not ins(x,y),7.06,-1)
        for i in range(3):
            for j in range(3):
                a,b,c,d=-LX+cx*i+.37,-LX+cx*(i+1)-.37,LS+cy*j+.35,LS+cy*(j+1)-.35; plas(IV,.75); k.sweep([(0,7.06),(0,7.11),(.03,7.12),(.04,7.20),(.09,7.24),(.14,7.30),(.14,7.38),(.18,7.40),(.18,7.5)],[(a,c,0),(b,c,0),(b,d,0),(a,d,0)],True); plas(CEIL); top(a+.18,b-.18,c+.18,d-.18,7.5,-1)
    with k.at(0,LS+cy*1.5,0):   # the lantern
        k.brass(.22)
        with k.blob(.9): k.lathe([(.02,-.10),(.10,-.07),(.18,-.02),(.18,0)],0,0,7.5,14); k.cyl((0,0,5.55),(0,0,7.42),.014,seg=6); k.lathe([(.04,.30),(.10,.20),(.30,.06),(.36,.03),(.36,-.02),(.30,-.03)][::-1],0,0,5.28,8); k.lathe([(0,-.20),(.03,-.18),(.05,-.12),(.12,-.08),(.28,-.02),(.31,.02),(.26,.04)],0,0,4.42,8); [k.cyl((math.cos(a)*.30,math.sin(a)*.30,4.44),(math.cos(a)*.34,math.sin(a)*.34,5.27),.012,seg=5) for a in[i/8*T for i in range(8)]]
        k.tx('glow',(1,.88,.68),.3); k.lathe([(.27,4.46),(.31,5.25)],0,0,0,8,smooth=0); k.face([(math.cos(-i/8*T)*.27,math.sin(-i/8*T)*.27,4.46) for i in range(8)],out=(0,0,-1)); lamp(0,0,4.95,420,.22)
def hallwalls():
    U=lambda:k.node('hall_up')
    with k.at(0,HN,0,0):    # north: our courtroom, and the other one
        for a,b in((-HX,-1.13),(1.13,7.87),(10.13,HX)): dado(a,b)
        with U():
            hwall(-HX,HX,[(-.95,.95,1.39,2.6),(8.05,9.95,1.39,2.6)],(-11.6,-8.35,-5.1,-1.85,2.85,5.6,7.35,10.65))
            for x,n in((0,'p_ct1'),(9,'p_ct2')):
                with k.at(x,0,0): bigcase(.95,2.6); k.oak('x',.95); k.box(0,-.07,2.835,.98,.02,.145,.004); sign(n,.90,.115,0,2.908,-.0805,.35); k.at
            k.oak('z',.9); reveal(-.95,.95,0,2.6,.2,False,False); reveal(8.05,9.95,0,2.6,.12,False,False)
            with k.at(9,.10,0):
                with k.at(-.95,0,0): leaf(.945,2.59,'court',pull='bar')
                with k.at(.95,0,0,180): leaf(.945,2.59,'court',pull='bar')
            # the case list
            with k.at(1.9-.0,0,0): k.vc((.05,.05,.052),.35); k.box(0,-.045,1.42,.98,.055,.72,.008)
            with k.node('case_screen'):
                a,b,c,d=SG['cases']; k.m='sign'; k.c=(1,1,1,fin(.25)); k.face([(1.9-.462,-.0735,1.45),(1.9+.462,-.0735,1.45),(1.9+.462,-.0735,2.11),(1.9-.462,-.0735,2.11)],uv=[(a/2048,1-(b+d)/1024),((a+c)/2048,1-(b+d)/1024),((a+c)/2048,1-b/1024),(a/2048,1-b/1024)],out=(0,-1,0))
            sign('board',1.12,1.2,-3.5,2.02,-.03,.85); k.oak('z',.85); k.sweep([(.055,0),(.055,.045),(.04,.055),(0,.045),(0,.025)],[(-4.06,0,1.42),(-4.06,0,2.62),(-2.94,0,2.62),(-2.94,0,1.42)],True,n=(0,-1,0))
            with k.at(-6.72,0,0): framed('hills1',1.5,.91,0,2.5)
            with k.at(4.25,0,0): framed('hills2',1.5,.91,0,2.5)
            for x in(-8.35,-5.1,5.6):
                with k.at(0,-.07,0): sconce(x,2.75,14)
    with k.at(0,HS,0,180):    # south, both ends: offices
        for s in(-1,1):
            c=s*9.75; a,b=(4.9,HX) if s>0 else (-HX,-4.9); 
            for p,q in((a,c-.62-.0),(c+.62,b)): dado(p,q)
            with U():
                hwall(a,b,[(c-.5,c+.5,1.39,2.9)],(c-1.75,c+1.75))
                k.oak('x'); k.box(c,-.0,2.24,1.0,.10,.06,.004); k.vc((.62,.66,.62),.35); rect(c-.5,c+.5,2.30,2.9,.03); 
            casing(c-.5,c+.5,2.9,0); k.oak('z',.9); reveal(c-.5,c+.5,0,2.9,.10,False,False)
            with U(): 
                with k.at(c-.495,.06,0): leaf(.99,2.24,'frost')
                sign('p_records' if s>0 else 'p_clerk',.62,.12,c,1.62,.0145,.4)
        with U():
            for s in(-1,1): 
                with k.at(s*4.9,0,0,-90 if s<0 else 90): pass
    for s in(-1,1):      # the ends, a tall window each
        with k.at(s*HX,0,0,-90*s):
            a,b=((-HN,-HS) if s>0 else (HS,HN)); c=(a+b)/2; dado(a,b)
            with U(): plas(BUFF); holewall(a,b,1.39,4.12,[(c-.95,c+.95,1.39,3.1,'arch')]); plas(IV,.7); run(HC,a,b); window(c,1.9,1.39,3.1-.0,d=.30,rows=(2.0,2.62),cols=3)
            radiator(c,16); 
def security():
    # the arch you walk through
    with k.at(0,-18.6,0):
        G=(.55,.56,.55)
        for s in(-1,1): k.vc(G,.45); k.box(s*.45,0,0,.10,.56,2.12,.02); k.vc((.06,.065,.07),.4); k.box(s*.45,0,0,.16,.66,.05,.01); k.vc((.85,.30,.12) if 0 else (.10,.30,.16),.4); k.box(s*.392,-.0,.55,.006,.05,1.25,0); k.stop(s*.45,0,.12,.6,0,2.2)
        k.vc(G,.45); k.box(0,0,2.12,1.0,.56,.20,.02); k.vc((.03,.035,.04),.25); k.box(.12,-.283,2.17,.34,.01,.10,0); k.vc((.10,.55,.20),.4); k.box(-.22,-.284,2.19,.05,.01,.05,0)
    # bag table and x-ray
    with k.at(1.7,-18.6,0):
        k.vc((.50,.52,.52),.4); k.box(0,0,.10,.86,1.05,1.20,.03); k.vc((.13,.15,.17),.5); k.box(0,0,.62,.90,2.6,.10,.01); k.vc((.03,.03,.03),.8); k.box(0,0,.715,.60,2.62,.012,.004); k.vc((.34,.36,.37),.4); [k.box(sx*.38,sy*1.18,0,.06,.06,.62,0) for sx in(-1,1) for sy in(-1,1)]
        for s in(-1,1):
            k.vc((.025,.028,.03),.8); k.box(0,s*.528,.73,.60,.008,.40,0); [k.box(-.27+i*.077,s*.536,.735,.070,.004,.385,0) for i in range(8)]
        k.vc((.16,.24,.30),.4); k.box(0,-.0,1.301,.50,.62,.012,0)
        with k.at(.0,.32,1.30): monitor(0,0,0,160,.42,.27)
        for i in range(4): k.vc((.42,.45,.47),.6); k.box(0,-1.02,.728+i*.045,.38,.50,.05 if i==3 else .042,.010)
        k.vc((.24,.13,.07),.6); k.box(.02,.92,.73,.30,.40,.12,.03); k.stop(0,0,.95,2.65,0,1.4)
    # where you empty your pockets
    with k.at(1.72,-20.45,0): k.oak('x'); k.box(0,0,.72,.95,.55,.035,.006); [k.box(sx*.43,sy*.23,0,.05,.05,.72,.004) for sx in(-1,1) for sy in(-1,1)]; k.vc((.42,.45,.47),.6); k.box(-.20,0,.755,.36,.46,.07,.012); k.vc((.05,.05,.05),.7); k.box(-.20,0,.826,.32,.42,.001,0); k.brass(.3); k.box(-.26,.05,.827,.03,.06,.008,0); k.stop(0,0,.95,.55,0,.8)
    with k.at(-2.05,-20.1,0,12):
        with k.blob(): k.brass(.25); k.lathe([(.17,0),(.17,.015),(.03,.04),(.014,.06),(.014,1.05)],seg=12)
        with k.at(0,-.02,1.32): k.oak('x',.8); k.box(0,.014,-.36,.55,.02,.72,.004); sign('rules',.50,.68,0,0,.003,.5)
        with k.at(0,.008,1.32,180): sign('rules',.50,.68,0,0,.003,.5)
        k.stop(0,0,.3,.3,0,1.5)
    for a,b in(((-4.55,-18.6),(-2.95,-18.6)),((-2.95,-18.6),(-2.95,-20.3)),((2.65,-18.6),(4.55,-18.6))): 
        rope(a,b); k.stop((a[0]+b[0])/2,(a[1]+b[1])/2,abs(a[0]-b[0])+.06,abs(a[1]-b[1])+.06,0,.9)
    for p in((-4.55,-18.6),(-2.95,-18.6),(-2.95,-20.3),(2.65,-18.6),(4.55,-18.6)): stanchion(*p)
def things():
    bench_(-6.7,HN-.32,0); bench_(4.6,HN-.32,0); bench_(-11.2,HN-.32,0,1.5); bench_(11.9,HS+.32,180,1.5); bench_(-7.6,HS+.32,180,1.2); bench_(7.6,HS+.32,180,1.2)
    with k.at(6.35,HN,0):    # drinking fountain
        with k.blob(): k.vc((.60,.60,.58),.25,1); k.box(0,-.17,.62,.42,.34,.24,.03); k.lathe([(.0,-.02),(.12,-.01),(.15,.012)],0,-.18,.865,14); k.tube([(-.10,-.08,.86),(-.10,-.08,.92),(-.085,-.11,.935)],.010,6); k.vc((.35,.36,.36),.4); k.box(0,-.10,0,.30,.18,.62,.01)
        k.stop(0,-.17,.44,.34,0,.9)
    k.vc((.20,.165,.12),.45); top(-.95,.95,LS-.25,LS,.0); k.oak('x',.7,.4); top(-.95,.95,HN,HN+.2,.0); top(8.05,9.95,HN,HN+.2,.0); [top(s*9.75-.5,s*9.75+.5,HS-.2,HS,.0) for s in(-1,1)]   # door sills
    for x,y in((-1.55,HN-.28),(12.4,HN-.35)):
        with k.at(x,y,0):
            with k.blob(): k.vc((.35,.22,.13),.6); k.lathe([(.14,0),(.19,.10),(.22,.38),(.24,.42),(.21,.42),(.19,.36),(0,.35)],seg=16)
            with k.blob(.8):
                for i in range(26): a=i*2.4; q=.12+.30*R.random(); h=.75+R.random()*.75; k.vc((.045+.03*R.random(),.12+.05*R.random(),.035),.5); c_,s_=math.cos(a),math.sin(a); P=[[(c_*r-s_*w_*e,s_*r+c_*w_*e,z) for e in(-1,0,1)] for r,z,w_ in((.02,.36,.008),(q*.35,.36+h*.55,.010),(q*.75,.36+h*.92,.045),(q*1.15,.36+h*.80,.028),(q*1.35,.36+h*.60,.003))]; k.grid(P,lambda i,j:(0,0),out=(0,0,1))
            k.stop(0,0,.45,.45,0,1)
    with k.at(-12.3,-14.1,0):
        with k.blob(): k.vc(BRONZE,.45,1); k.lathe([(.16,0),(.18,.02),(.18,.70),(.20,.74),(.17,.76),(.10,.80),(0,.80)],seg=16)
        k.stop(0,0,.4,.4,0,.8)
def doors():
    for s,n in((-1,'door_front_l'),(1,'door_front_r')):
        with k.node(n,'hall',piv=(s*.95,LS-.10,0)):
            with k.at(s*.95,LS-.10,0,0 if s<0 else 180): leaf(.945,2.59,'front',pull='bar',t=.06)
            if s<0: k.oak('z',.85); k.box(-.004,LS-.064,.02,.034,.010,2.55,.002)   # the strip that covers the slit between the two doors
    k.stop(0,LS-.10,1.9,.08,0,2.3); k.solid[-1].append('front')
def build():
    with k.node('hall_lo','hall'):
        terrazzo(); import fine; fine.lobby(); lobbywalls(); hallwalls(); security(); things(); doors()
        with k.node('hall_top'): ceilings()
        for s in(-1,1): stairs(s)
        k.vc(CUTC,.9)
        for s in(-1,1): 
            a,b=sorted((s*6.5,s*13.0)); top(a,b,LS,HS,1.498); top(min(s*1.13,s*6.5),max(s*1.13,s*6.5),LS-.25,LS,1.498); k.oak('z',.9)
        with k.at(0,LS,0,180): casing(-.95,.95,2.6,0,[(.18,0),(.18,.06),(.155,.06),(.14,.042),(.062,.036),(.05,.048),(.02,.048),(.010,.03),(0,.028),(0,-.02)]) if 0 else None
        with k.node('hall_up'):
            plas(IV,.7); [k.box(s*(LX-.053),y,6.687,.108,.108,.086,0,jit=False) for s in(-1,1) for y in(LS+.053,HS-.30-.053)]
            plas(BUFF); [k.box(s*(LX+.115),LS-.115,.0,.2,.2,7.6,0) for s in(-1,1)]; [k.box(s*(HX+.115),y,.0,.2,.2,4.8,0) for s in(-1,1) for y in(HS-.115,HN+.115)]; k.box(0,LS-.035,6.2,13,.04,1.0,0)
        k.walk(-HX,HX,HS,HN,0); k.walk(-LX,LX,LS,HS,0); k.walk(-.95,.95,LS-.3,LS,0)
        for a,b in((-HX,-8.0) ,): pass
        for a,b in((-HX,-.95),(.95,HX)): k.stop((a+b)/2,HN+.1,b-a,.2)
        for s in(-1,1): k.stop(s*9.75,HS-.1,6.5,.2); k.stop(s*(HX+.1),-12.1,.2,4.8); k.stop(s*3.75,LS-.12,5.6,.25); k.stop(s*(LX+.1),-18.2,.2,7.5)
        k.stop(9,HN,1.9,.2)
