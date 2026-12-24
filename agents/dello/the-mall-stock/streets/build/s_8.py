import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; import random
from s_4 import mats
# ---- World 2's shop shelves: the same unit and the same goods as in its shops, with better goods on the boards
W=1.24; D=.34
def shade(c,r,a=.15): v=r.uniform(1-a,1+a); return tuple(min(.95,x*v) for x in c)
def unit(k,rows=(.12,.54,.96,1.38),H=1.80,m='oak',back='oakb',bev=.004):
    k.tex('oak_z'); [k.box(s*(W/2-.02),0,0,.04,D,H-.03,b=bev) for s in (-1,1)]; k.tex('oak_x'); k.box(0,0,H-.035,W+.05,D+.04,.035,b=.008); k.box(0,-D/2+.04,0,W-.08,.02,.092)
    for z in rows: k.box(0,.005,z-.024,W-.08,D-.02,.024,b=.003)
    k.tex(back); k.box(0,D/2-.008,.06,W-.07,.010,H-.10,skip='+x,-x,-z,+z')
    return -W/2+.06,W/2-.06
def lz(k,pr,x,y,z,sg=10,sm=True): k.lathe(pr,x,y,z,sg,'z',smooth=sm)
def paint_(k,r,x0,x1,y,z,C):
    x=x0+.075
    while x<x1-.05:
        for yy in ((y-.03,) if r.random()<.35 else (y-.045,y+.075)):
            c=r.choice(C); n=2 if r.random()<.45 and yy>y else 1
            for i in range(n): zz=z+i*.138; k.set((.62,.63,.65),.32,1); lz(k,[(.058,0),(.058,.026)],x,yy,zz,14); lz(k,[(.058,.104),(.058,.132),(.054,.136),(.050,.130),(0,.130)],x,yy,zz,14); k.set(c,.35); lz(k,[(.0585,.026),(.0585,.104)],x,yy,zz,14); k.set((.90,.88,.82),.5); k.poly([(x-.030,yy-.0592,zz+.045),(x+.030,yy-.0592,zz+.045),(x+.030,yy-.0592,zz+.088),(x-.030,yy-.0592,zz+.088)],toward=(x,yy-9,zz)); k.set((.5,.5,.52),.35,1); k.tube([(x-.060,yy,zz+.112),(x-.050,yy-.045,zz+.078),(x,yy-.066,zz+.060),(x+.050,yy-.045,zz+.078),(x+.060,yy,zz+.112)],.0016,3)
        x+=.136+r.uniform(0,.012)
def leaf(k,p,d,L,w,up=(0,0,1),bend=.35):
    """one folded leaf: starts at p, goes along d"""
    p=Vector(p); d=Vector(d).normalized(); s=d.cross(Vector(up)); s=s.normalized() if s.length>1e-4 else Vector((1,0,0)); u=s.cross(d); m=p+d*L*.5+u*L*.10; e=p+d*L*.92-u*L*bend*.5; a=m+s*w/2+u*w*.12; b=m-s*w/2+u*w*.12
    k.poly([p,m,a],toward=p+u*9); k.poly([p,b,m],toward=p+u*9); k.poly([a,m,e],toward=p+u*9); k.poly([b,e,m],toward=p+u*9)
    k.poly([p,a,e,b],toward=p-u*9)
def plants(k,r,x0,x1,y,z):
    x=x0+.10; last=None
    while x<x1-.06:
        pr=r.uniform(.058,.075); c=r.choice(((.52,.20,.09),(.52,.20,.09),(.80,.78,.72),(.10,.20,.24),(.62,.45,.16))); k.set(c,.55 if c[0]<.6 else .35); lz(k,[(pr*.68,0),(pr*.93,pr*1.45),(pr,pr*1.45),(pr,pr*1.78),(pr*.90,pr*1.78),(pr*.88,pr*1.55)],x,y,z,14); k.set((.06,.035,.02),.95); lz(k,[(pr*.88,pr*1.58),(0,pr*1.60)],x,y,z,12); t=z+pr*1.6
        q=r.choice([a for a in ('snake','round','fern','cact','tall') if a!=last]); last=q; g=r.choice(((.07,.20,.06),(.10,.26,.07),(.05,.16,.08)))
        if q=='snake':
            for i in range(9): a=i*2.4; R=.012+.03*(i%3)/2; h=r.uniform(.12,.21); k.set(shade(g,r,.3),.45); p=Vector((x+math.cos(a)*R,y+math.sin(a)*R,t-.01)); e=p+Vector((math.cos(a)*.03,math.sin(a)*.03,h)); s=Vector((-math.sin(a),math.cos(a),0))*.013; m=p.lerp(e,.55); [k.poly([p-s*.7,p+s*.7,m+s,e,m-s],toward=p+Vector((math.cos(a),math.sin(a),0))*o) for o in (9,-9)]
        elif q in('round','tall'):
            hh=.10 if q=='round' else .20
            for i in range(16): a=i*2.4; h=t+hh*(i/16)**.8; L=r.uniform(.055,.085)*(1.15-.4*i/16); d=(math.cos(a),math.sin(a),.55); s=Vector((x,y,h)); st=s+Vector(d)*.018; k.set(shade(g,r,.35),.42); leaf(k,st,d,L,L*.62)
            k.set((.12,.16,.05),.7); k.cyl((x,y,t-.01),(x,y,t+hh),.004,.0025,seg=5)
        elif q=='fern':
            for i in range(22): a=i*2.4+r.random()*.3; el=.35+.9*(i/22); d=Vector((math.cos(a),math.sin(a),el)); k.set(shade((.11,.30,.07),r,.3),.55); leaf(k,(x,y,t),d,r.uniform(.12,.17),.022,bend=.9)
        else:
            k.set(shade((.10,.24,.12),r,.2),.6); n=10
            for i in range(n):
                for (h0,h1,r0,r1) in ((0,.03,.034,.044),(.03,.075,.044,.042),(.075,.105,.042,.022),(.105,.115,.022,.002)):
                    a0,a1,a2=[(i+j)/n*math.tau for j in (0,.5,1)]; f=lambda a,rr,h:(x+math.cos(a)*rr,y+math.sin(a)*rr,t+h); k.poly([f(a0,r0*.82,h0),f(a1,r0,h0),f(a1,r1,h1),f(a0,r1*.82,h1)],away=(x,y,t+h0)); k.poly([f(a1,r0,h0),f(a2,r0*.82,h0),f(a2,r1*.82,h1),f(a1,r1,h1)],away=(x,y,t+h0))
            k.set((.80,.16,.25),.5); [leaf(k,(x,y,t+.112),(math.cos(a),math.sin(a),1.0),.03,.016) for a in [j*1.256 for j in range(5)]]
        x+=pr*2+r.uniform(.035,.07)
def yarn(k,r,x0,x1,y,z,C):
    # balls of yarn in a little pyramid: every ball wound three ways
    R=.062; n=int((x1-x0-.02)/(R*2.02)); o=(x1-x0-n*R*2.02)/2
    for lev in range(3 if r.random()<.6 else 2):
        c0=r.randrange(len(C))
        for i in range(n-lev):
            c=C[(c0+i//2+lev)%len(C)]; X=x0+o+R*1.01+(i+lev*.5)*R*2.02; Z=z+R*.97+lev*R*1.72; Y=y-.02+lev*.012; 
            with k.at(X,Y,Z,rz=r.uniform(0,180),rx=r.uniform(20,160)):
                for q in range(4): a0,a1=q/4,(q+1)/4; k.set(shade(c,r,.22),.95); f=lambda t:(R*math.sin(math.pi*t)*(1+.02*math.sin(t*40)),-R*math.cos(math.pi*t)); k.lathe([f(a0) if q else (0,-R),f((a0+a1)/2),f(a1) if q<3 else (0,R)],0,0,0,11,'z')
                k.set(shade(c,r,.05),.95); [k.lathe([(R*1.012,-R*.22+R*.22*j),(R*1.035,-R*.12+R*.22*j),(R*1.012,-R*.02+R*.22*j)],0,0,0,11,'x') for j in (0,1)]
def shoes(k,r,x0,x1,y,z):
    x=x0+.115
    while x<x1-.09:
        kind=r.choice(('run','lea','lea','boot','can')); c={'run':r.choice(((.62,.60,.56),(.09,.24,.44),(.55,.07,.05))),'lea':r.choice(((.20,.085,.035),(.035,.028,.026),(.32,.16,.07))),'boot':r.choice(((.30,.15,.06),(.05,.04,.035))),'can':r.choice(((.45,.04,.04),(.06,.10,.20),(.12,.24,.16)))}[kind]; so={'run':(.86,.85,.80),'lea':(.07,.04,.025),'boot':(.12,.08,.05),'can':(.86,.84,.78)}[kind]
        for s in (-1,1):
            with k.at(x+s*.052,y-.01,z,rz=s*3):
                P=[(-.135,.020,.018),(-.125,.034,.032),(-.095,.044,.045),(-.055,.044,.062),(-.015,.038,.086),(.03,.034,.095),(.075,.035,.092),(.108,.032,.092),(.120,.020,.080)]; up=.075 if kind=='boot' else 0; h0=.022 if kind!='lea' else .014
                n=8; ring=lambda q:[(math.cos(a)*q[1],q[0],h0+max(0,math.sin(a))*(q[2]-h0+(up if q[0]>-.02 else 0))) for a in [math.pi*j/(n-1) for j in range(n)]]
                k.set(c,.42 if kind in('lea','boot') else .8); Rg=[ring(q) for q in P]
                for a,b in zip(Rg,Rg[1:]): [k.poly([a[j],a[j+1],b[j+1],b[j]],away=(0,(a[0][1]+b[0][1])/2,h0),smooth=True) for j in range(n-1)]
                k.poly(Rg[0],toward=(0,-9,0)); k.poly(Rg[-1],toward=(0,9,0)); k.set((.05,.04,.035),.9); T=.0925+up; k.poly([(math.cos(a)*.022,.062+math.sin(a)*.040,T+.004) for a in [j/8*math.tau for j in range(8)]],toward=(0,.06,9))
                k.set(so,.6); S=[(q[1]*1.10,q[0]) for q in P]; S=[(0,-.142)]+S+[(0,.128)]; L=[(a,b) for a,b in S]+[(-a,b) for a,b in S[-2:0:-1]]; k.poly([(a,b,h0+.004) for a,b in L],toward=(0,0,9)); m=len(L); [k.poly([(*L[j],0),(*L[(j+1)%m],0),(*L[(j+1)%m],h0+.004),(*L[j],h0+.004)],away=(0,0,.01)) for j in range(m)]
                if kind=='lea': k.box(0,.092,0,.060,.055,.016)
                k.set((.88,.86,.80) if kind!='boot' else (.62,.42,.16),.8); [k.beam((-.020,-.030+j*.022,.075+j*.008+(up*.5+j*up*.18 if up else 0)),(.020,-.030+j*.022,.075+j*.008+(up*.5+j*up*.18 if up else 0)),.005,.004) for j in range(3)] if kind!='lea' or r.random()<.5 else None
        x+=.245
GL=[(.50,.16,.07),(.05,.16,.27),(.78,.73,.62),(.12,.22,.13),(.025,.03,.05),(.66,.42,.10),(.30,.48,.46),(.42,.10,.12)]
VS=[[(.045,0),(.052,.01),(.085,.09),(.082,.13),(.036,.23),(.030,.26),(.046,.30),(.041,.30),(.025,.262)],[(.050,0),(.070,.06),(.070,.16),(.040,.20),(.040,.235),(.046,.24),(.038,.24),(.034,.20)],[(.040,0),(.10,.11),(.105,.14),(.090,.18),(.060,.20),(.066,.21),(.055,.21),(.050,.19)],[(.042,0),(.030,.02),(.075,.10),(.060,.17),(.018,.20),(.016,.27),(.026,.285),(.018,.285),(.010,.26)],[(.060,0),(.064,.02),(.060,.25),(.066,.27),(.056,.27),(.050,.24)]]
def vases(k,r,x0,x1,y,z):
    x=x0+.09; i=r.randrange(5)
    while x<x1-.06:
        pr=VS[i%5]; i+=r.choice((1,2,3)); s=r.uniform(.85,1.08); w=max(a for a,_ in pr)*s; X=x+w-.06; 
        if X+w>x1: break
        c=r.choice(GL); c2=r.choice([g for g in GL if g!=c]); H=pr[-3][1]; cut=r.choice((.3,.45,.6))*H
        a=[(p*s,h*s) for p,h in pr if h<=cut]; b=[(p*s,h*s) for p,h in pr if h>cut]
        # glaze above, a second glaze or bare clay below
        p0,p1=a[-1],b[0]; f=(cut*s-p0[1])/(p1[1]-p0[1]); mid=(p0[0]+(p1[0]-p0[0])*f,cut*s); k.set(c2 if r.random()<.6 else (.42,.24,.13),.25 if r.random()<.6 else .8); lz(k,a+[mid],X,y+r.uniform(-.02,.03),z,16); k.set(c,.16); lz(k,[mid]+b,X,y,z,16)
        x=X+w+.085
def clocks(k,o,r,x0,x1,y,z,row):
    X=x0+.13; j=0
    while X<x1-.10:
        q=r.choice(('round','mantel','alarm')); c=r.choice(((.20,.085,.035),(.05,.13,.17),(.60,.10,.06),(.80,.76,.66),(.06,.055,.05))); br=(.80,.55,.20)
        if q=='round': R=.115; Z=z+R+.012; k.set(c,.35); k.lathe([(R*.86,-.052),(R,-.045),(R,.0),(R*.8,.012),(0,.012)],X,y,Z,26,'y'); k.set(br,.25,1); k.lathe([(R*.84,-.044),(R*.875,-.056),(R*.90,-.050)],X,y,Z,26,'y'); fy=y-.044; fr=R*.86; k.set(c,.5); k.beam((X-.05,y+.02,z+.006),(X+.05,y+.02,z+.006),.03,.012)
        elif q=='mantel':
            R=.075; Z=z+.118; k.set((.20,.085,.035),.35); k.box(X,y,z,.30,.10,.022,b=.004); pf=[(-.13,0),(-.12,.05),(-.085,.10),(-.05,.155),(0,.178),(.05,.155),(.085,.10),(.12,.05),(.13,0)]; k.prism([(X+a,z+.022+b) for a,b in pf],y-.04,y+.04,b=.0); k.set(br,.25,1); k.lathe([(R*.90,-.040),(R*.98,-.050),(R,-.040)],X,y,Z,24,'y'); fy=y-.0425; fr=R*.92
        else: R=.070; Z=z+R+.028; k.set(c,.25); k.lathe([(R*.86,-.034),(R,-.028),(R,.022),(R*.6,.034),(0,.034)],X,y,Z,24,'y'); k.set(br,.22,1); k.lathe([(R*.84,-.030),(R*.90,-.037),(R*.93,-.030)],X,y,Z,24,'y'); [ (k.cyl((X+s*.040,y,Z-R*.75),(X+s*.055,y,z),.005,.004,seg=6),k.lathe([(.024,0),(.022,.010),(.010,.018),(0,.020)],X+s*.038,y,Z+R*.98,10)) for s in (-1,1)]; k.tube([(X-.03,y,Z+R+.018),(X,y,Z+R+.045),(X+.03,y,Z+R+.018)],.003,5); fy=y-.0295; fr=R*.86
        o.append(disc('d%d_%d'%(row,j),M_('dial'),X,fy,Z,fr)); h=r.uniform(0,360); mi=(h%30)*12
        k.set((.03,.03,.03),.4); [k.beam((X,fy-.002,Z),(X+math.sin(math.radians(a))*fr*l,fy-.002,Z+math.cos(math.radians(a))*fr*l),.0055*w_,.0014,(0,1,0)) for a,l,w_ in ((h,.48,1.2),(mi,.74,.9))]; k.lathe([(.005,-.004),(0,-.005)],X,fy,Z,8,'y')
        X+={'round':.265,'mantel':.31,'alarm':.19}[q]; j+=1
def cams(k,o,r,x0,x1,y,z):
    x=x0+.09
    while x<x1-.07:
        dark=(.028,.028,.030); sil=(.62,.62,.64); two=r.random()<.55; w,h=r.choice(((.142,.088),(.128,.078),(.150,.092))); k.set(dark,.75); k.box(x,y,z,w,.052,h*.70,b=.008); k.set(sil if two else dark,.32,.9 if two else 0); k.box(x,y,z+h*.70,w,.050,h*.22,b=.006); k.box(x,y-.004,z+h*.90,w*.34,.044,h*.26,b=.006)
        k.set(sil,.25,1); [k.lathe([(.011,0),(.011,.010),(.008,.012),(0,.012)],x+q*w*.36,y,z+h*.92,10) for q in (-1,1)]; k.lathe([(.004,0),(.004,.016),(0,.016)],x+w*.25,y,z+h*.92,7)
        k.set((.05,.05,.052),.3,.5); L=r.choice((.034,.05,.075)); R=.030; k.lathe([(R,-.026),(R,-.026-L*.4),(R*1.06,-.026-L*.42),(R*1.06,-.026-L*.8),(R*.95,-.026-L)],x,y,z+h*.44,16,'y'); k.set((.7,.7,.72),.25,1); k.lathe([(R*1.03,-.027-L*.38),(R*1.07,-.027-L*.41)],x,y,z+h*.44,16,'y'); k.set((.05,.03,.10),.03); k.lathe([(R*.93,-.026-L),(R*.80,-.026-L*.88),(R*.4,-.026-L*.93),(0,-.026-L*.95)],x,y,z+h*.44,16,'y'); k.set((.03,.04,.06),.05); k.poly([(x-w*.11,y-.0265,z+h*.96),(x+w*.11,y-.0265,z+h*.96),(x+w*.11,y-.0265,z+h*1.09),(x-w*.11,y-.0265,z+h*1.09)],toward=(x,-9,z))
        x+=w+.065
def radios(k,r,x0,x1,y,z):
    x=x0
    while x+.30<x1+.01:
        w=r.choice((.30,.33,.27)); h=r.choice((.17,.20,.185)); X=x+w/2; c=r.choice(((.23,.095,.04),(.12,.055,.03),(.62,.58,.46),(.10,.24,.24),(.46,.07,.04))); k.set(c,.3); k.box(X,y+.01,z+.008,w,.14,h,b=.022); k.set((.05,.04,.03),.6); [k.box(X+s*w*.36,y+.01,z,.03,.10,.01) for s in (-1,1)]
        gx=X-w*.17; gw=w*.52; k.set((.30,.22,.12),.9); k.box(gx,y-.0605,z+.035,gw,.004,h*.62); k.set((.72,.52,.24),.35,1); [k.box(gx-gw/2+.012+i*gw/9,y-.065,z+.035,.005,.005,h*.62) for i in range(9)]
        dx=X+w*.30; k.set((.90,.72,.38),.3); k.lathe([(.034,-.061),(0,-.062)],dx,y,z+h*.70,18,'y'); k.set((.72,.52,.24),.3,1); k.lathe([(.033,-.060),(.038,-.066),(.041,-.060)],dx,y,z+h*.70,18,'y'); k.set((.45,.04,.02),.4); k.beam((dx,y-.064,z+h*.70),(dx+.018,y-.064,z+h*.70+.022),.003,.001,(0,1,0)); k.set((.80,.76,.64),.35); [k.lathe([(.014,-.060),(.013,-.078),(0,-.079)],dx+q*.022,y,z+h*.28,12,'y') for q in (-1,1)]
        x+=w+.05
def toys(k,r,x0,x1,y,z,order):
    X=x0+.10; i=0
    while X<x1-.07:
        q=order[i%len(order)]; i+=1; c=r.choice(((.62,.05,.03),(.05,.22,.50),(.80,.48,.04),(.08,.34,.16))); c2=r.choice(((.86,.82,.70),(.80,.48,.04),(.05,.22,.50)))
        if q=='ball':
            R=.082; k_=6
            for a in range(k_):
                k.set((.62,.05,.03) if a%3==0 else (.88,.86,.78) if a%3==1 else (.05,.22,.50),.25)
                for b in range(7):
                    for s in (0,1): t0,t1=b/7*math.pi,(b+1)/7*math.pi; a0,a1=(a+s*.5)/k_*math.tau,(a+s*.5+.5)/k_*math.tau; f=lambda t,p:(X+math.sin(t)*math.cos(p)*R,y+math.cos(t)*R*.35+math.sin(t)*math.sin(p)*R*.94,z+R+math.cos(t)*R*.94-math.sin(t)*math.sin(p)*R*.35); k.poly([f(t0,a0),f(t0,a1),f(t1,a1),f(t1,a0)][0 if b else 1:],away=(X,y,z+R),smooth=True)
            X+=.20
        elif q=='truck':
            with k.at(X+.02,y-.02,z,rz=-14):
                k.set(c,.4); k.box(-.045,0,.030,.075,.082,.062,b=.008); k.box(-.050,0,.088,.055,.076,.042,b=.008); k.set(c2,.45); k.box(.045,0,.030,.100,.090,.012); [k.box(.045,s*.041,.042,.100,.008,.034,b=.002) for s in (-1,1)]; [k.box(.045+s*.046,0,.042,.008,.09,.034,b=.002) for s in (-1,1)]; k.set((.05,.09,.12),.1); k.box(-.0785,0,.096,.002,.060,.026); [k.box(-.050,s*.0385,.096,.036,.002,.026) for s in (-1,1)]
                for wx in (-.045,.052):
                    for s in (-1,1): k.set((.03,.03,.03),.8); k.lathe([(.027,s*.040),(.027,s*.056),(.016,s*.057)],wx,0,.027,12,'y'); k.set((.80,.48,.04),.4); k.lathe([(.016,s*.057),(0,s*.060)],wx,0,.027,10,'y')
            X+=.245
        elif q=='bear':
            f_=r.choice(((.30,.16,.07),(.46,.30,.15),(.60,.50,.36))); k.set(f_,.98); S=lambda x,y_,z_,a,b,c_,sg=10: k.at(x,y_,z_,0).__enter__() if False else k.lathe([(0,-c_)]+[(a*math.sin(t*math.pi/6),-c_*math.cos(t*math.pi/6)) for t in range(1,6)]+[(0,c_)],x,y_,z_,sg)
            S(X,y,z+.068,.056,0,.068); S(X,y-.004,z+.158,.046,0,.044); [S(X+s*.036,y+.004,z+.196,.017,0,.017,8) for s in (-1,1)]; [S(X+s*.040,y-.050,z+.026,.024,0,.026,8) for s in (-1,1)]; [k.cyl((X+s*.046,y-.005,z+.100),(X+s*.064,y-.045,z+.062),.017,.014,seg=8) for s in (-1,1)]; k.set((.74,.62,.44),.98); S(X,y-.040,z+.146,.020,0,.016,8); S(X,y-.018,z+.066,.042,0,.046,9); k.set((.02,.02,.02),.2); [S(X+s*.016,y-.046,z+.170,.0045,0,.0045,6) for s in (-1,1)]; S(X,y-.060,z+.150,.006,0,.005,6); k.set(c,.5); k.lathe([(.040,.112),(.046,.118),(.040,.124)],X,y,z,14)
            X+=.165
        elif q=='rocket':
            k.set((.86,.84,.78),.3); k.lathe([(.022,.040),(.034,.075),(.037,.12),(.032,.165)],X,y,z,14); k.set((.62,.05,.03),.3); k.lathe([(.032,.165),(.020,.20),(.006,.225),(0,.228)],X,y,z,14); k.lathe([(.0345,.073),(.0355,.080),(.036,.087)],X,y,z,14); k.set((.10,.35,.45),.1); k.lathe([(.013,-.036),(0,-.039)],X,y,z+.130,12,'y')
            for a in (90,210,330): t=math.radians(a); d=Vector((math.cos(t),math.sin(t),0)); p=lambda u,h: Vector((X,y,z+h))+d*u; k.set((.62,.05,.03),.3); [k.poly([p(.026,.090),p(.030,.045),p(.058,0),p(.062,.030)],toward=p(.04,.05)+d.cross(Vector((0,0,1)))*o) for o in (9,-9)]
            X+=.14
        else: # wooden blocks
            for (a,b,w_) in ((-.047,0,0),(.0,0,8),(.047,0,-6),(-.022,.043,10),(.024,.043,-12),(0,.086,20)): k.set(shade(r.choice(((.62,.05,.03),(.05,.22,.50),(.80,.48,.04),(.08,.34,.16),(.62,.42,.22))),r,.1),.5); 
            for (a,b,w_) in ((-.047,0,0),(.0,0,8),(.047,0,-6),(-.022,.043,10),(.024,.043,-12),(0,.086,20)):
                k.set(shade(r.choice(((.62,.05,.03),(.05,.22,.50),(.80,.48,.04),(.08,.34,.16),(.62,.42,.22))),r,.1),.5)
                with k.at(X+a,y,z+b,rz=w_): k.box(0,0,0,.042,.042,.042,b=.003)
            X+=.20
def bread(k,r,x0,x1,y,z):
    x=x0+.02; last=None
    while x<x1-.10:
        q=r.choice([a for a in('loaf','bag','round','bun') if a!=last]); last=q; c=r.choice(((.48,.23,.08),(.40,.17,.055),(.58,.33,.13)))
        if q=='bag':
            w=.30; k.set((.32,.18,.08),.9); k.box(x+w/2,y-.02,z,w,.24,.05,b=.006); k.set((.42,.26,.13),.9); [k.box(x+w/2,y-.141,z+.010+j*.02,w-.01,.004,.010) for j in (0,1)]
            for i in range(5):
                X=x+.045+i*.052; k.set(shade(c,r),.7)
                k.tube([(X,y-.16,z+.07),(X,y-.10,z+.075),(X,y,z+.075),(X,y+.08,z+.075),(X,y+.12,z+.07)],.026,8); k.set((.72,.50,.26),.8); [k.box(X,y-.11+j*.05,z+.0995,.030,.010,.003) for j in range(4)]
        elif q=='loaf':
            w=.25
            for i in range(2):
                X=x+.06+i*.125; k.set(shade(c,r),.65); n=9; pf=[(.050,0),(.054,.05),(.062,.075),(.056,.105),(.030,.124),(0,.129)]; pf=pf+[(-a,b) for a,b in pf[-2::-1]]; k.prism([(X+a,z+b) for a,b in pf],y-.12,y+.09,b=0,smooth=False); k.set((.74,.56,.34),.85); k.poly([(X+a*.86,y-.1205,z+.006+b*.90) for a,b in pf],toward=(X,-9,z))
        elif q=='round':
            w=.24; X=x+.115; k.set(shade(c,r),.75); k.lathe([(.07,0),(.105,.02),(.108,.045),(.085,.085),(.045,.108),(0,.114)],X,y,z,16); k.set((.78,.62,.42),.9); [k.beam((X-.06,y-.05+j*.045,z+.098-abs(j-1)*.012),(X+.06,y-.05+j*.045,z+.098-abs(j-1)*.012),.008,.012) for j in range(3)]
        else:
            w=.26; k.set((.32,.18,.08),.9); k.box(x+w/2,y-.01,z,w,.23,.018,b=.004)
            for i in range(3):
                for j in range(2): k.set(shade((.62,.32,.10),r),.45); k.lathe([(.034,.0),(.040,.015),(.032,.038),(.015,.048),(0,.050)],x+.045+i*.083,y-.065+j*.10,z+.018,11)
        x+=w+.03
def make(id,name,fill,rows=(.12,.54,.96,1.38),H=1.80,seed=3,col=None,**kw):
    mats(); k=K(id); r=random.Random(seed); x0,x1=unit(k,rows,H); o=[]
    for i,z in enumerate(rows): fill(k,o,r,x0,x1,-.0,z,i)
    wood('oakb',(.30,.19,.10),.6,'z',.6,1,.25); o.insert(0,k.build()); finish(id,o,size=1024,shelf=512,view=(-.65,-1.6,.35),tris_max=8500,**kw)
PC=((.62,.05,.03),(.05,.20,.48),(.80,.50,.05),(.08,.30,.14),(.84,.82,.74),(.40,.10,.26),(.10,.36,.38),(.78,.28,.06)); YC=((.50,.06,.05),(.72,.42,.08),(.10,.24,.34),(.74,.68,.56),(.16,.28,.14),(.44,.16,.30),(.30,.44,.46),(.10,.09,.12))
def dialpic():
    f=words('dialp','',512,512,(248,240,220),extra="""
import math
c=256
for i in range(60):
    a=i/60*2*math.pi; big=i%5==0; r0=218 if big else 230; d.line((c+math.sin(a)*r0,c-math.cos(a)*r0,c+math.sin(a)*244,c-math.cos(a)*244),fill=(40,34,28),width=9 if big else 3)
fo=ImageFont.truetype(F+'georgiab.ttf',58)
for i in range(1,13): a=i/12*2*math.pi; d.text((c+math.sin(a)*182,c-math.cos(a)*182),str(i),font=fo,fill=(40,34,28),anchor='mm')
"""); pic('dial',f,.35)
def f_clocks(k,o,r,a,b,y,z,i):
    if i==0: dialpic()
    clocks(k,o,r,a,b,y-.02,z,i)
IT={'shelf-of-paint':lambda id:make(id,'',lambda k,o,r,a,b,y,z,i:paint_(k,r,a,b,y,z,PC),seed=4),
 'shelf-of-plants':lambda id:make(id,'',lambda k,o,r,a,b,y,z,i:plants(k,r,a,b,y-.02,z),seed=6),
 'shelf-of-yarn':lambda id:make(id,'',lambda k,o,r,a,b,y,z,i:yarn(k,r,a,b,y,z,YC),seed=2),
 'shelf-of-shoes':lambda id:make(id,'',lambda k,o,r,a,b,y,z,i:shoes(k,r,a,b,y,z),seed=8,rows=(.12,.44,.76,1.08,1.40),H=1.74),
 'shelf-of-vases':lambda id:make(id,'',lambda k,o,r,a,b,y,z,i:vases(k,r,a,b,y,z),seed=5),
 'shelf-of-clocks':lambda id:make(id,'',f_clocks,seed=7),
 'shelf-of-cameras':lambda id:make(id,'',lambda k,o,r,a,b,y,z,i:(radios(k,r,a,b,y,z) if i in(0,2) else cams(k,o,r,a,b,y-.02,z)),seed=3,rows=(.12,.50,.82,1.20),H=1.52),
 'shelf-of-toys':lambda id:make(id,'',lambda k,o,r,a,b,y,z,i:toys(k,r,a,b,y,z,(('ball','truck','blocks','bear'),('bear','rocket','truck','bear','rocket'),('truck','ball','rocket','blocks'),('rocket','bear','blocks','ball'))[i]),seed=9,rows=(.12,.50,.88,1.26),H=1.66),
 'shelf-of-bread':lambda id:make(id,'',lambda k,o,r,a,b,y,z,i:bread(k,r,a,b,y,z),seed=11,rows=(.12,.44,.76,1.08),H=1.40)}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_8.jpg')
