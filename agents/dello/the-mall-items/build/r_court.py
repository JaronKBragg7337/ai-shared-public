# The arcade: air hockey, pool table, balls, cue, two cabinets, and a claw machine full of friends. Everything drawn from nothing.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from r_lib import *
rnd=random.Random(7); U=rnd.uniform; ART=TMP+"/art/"; X,Y,Z=Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1)); V=lambda *a:Vector(a)
def rr(w,d,z,r=.05,c=6):
    """rounded rectangle ring, c steps round each corner"""
    r=min(r,w/2-1e-4,d/2-1e-4); return [V(sx*(w/2-r)+math.cos(a)*r,sy*(d/2-r)+math.sin(a)*r,z) for sx,sy,a0 in ((1,1,0),(-1,1,.5),(-1,-1,1),(1,-1,1.5)) for a in [a0*math.pi+q/c*math.pi/2 for q in range(c+1)]]
def fil(p,r,n=5):
    """a flat outline with its corners rounded: p [(a,b)], r one radius or a list"""
    o=[]; m=len(p); r=r if hasattr(r,'__len__') else [r]*m
    for i in range(m):
        a,b,c=Vector(p[i-1]),Vector(p[i]),Vector(p[(i+1)%m]); u,v=(a-b).normalized(),(c-b).normalized(); t=math.acos(max(-1,min(1,u.dot(v)))); q=r[i]
        if q<=1e-5 or t>3.1: o.append(tuple(b)); continue
        e=min(q/math.tan(t/2),(a-b).length*.49,(c-b).length*.49); q=e*math.tan(t/2); w=(u+v).normalized(); k=b+w*(q/math.sin(t/2)); s,f=b+u*e-k,b+v*e-k; an=math.atan2(s.x*f.y-s.y*f.x,s.dot(f)); o+=[(k.x+s.x*math.cos(an*j/n)-s.y*math.sin(an*j/n),k.y+s.x*math.sin(an*j/n)+s.y*math.cos(an*j/n)) for j in range(n+1)]
    return o
def mats():
    M('walnut',.26,var=.20,vs=22,stretch=(6,.55,6),var2=(tuple(v*.42 for v in hx('#7a4526')),.50,.74,6)); M('walnutx',.26,var=.20,vs=22,stretch=(.55,6,6),var2=(tuple(v*.42 for v in hx('#7a4526')),.50,.74,6)); M('walnutz',.28,var=.20,vs=22,stretch=(6,6,.55),var2=(tuple(v*.42 for v in hx('#7a4526')),.50,.74,6)); M('cloth',.93,var=.07,vs=700); M('leather',.5,var=.12,vs=90); M('brass',.22,1); M('neon',.4,emit=1); M('lit',.35,emit=.75); M('plastic',.30); M('black',.42); M('plush',.95,var=.14,vs=260)
def pic(n,f,rough=.3,emit=0): M(n,rough,emit=emit,img=ART+f+'.png'); return n
# ---------------------------------------------------------------- air hockey
HW,HL,HZ=1.06,2.24,.785
@item('air-hockey-table',[(-1.0,-1.5,.95),(1.5,-.2,.35),(-.02,-1.0,1.6)],th((-1.0,-1.45,1.0),1.12),parts=True,centre=False,size=2048,shelf=1024,ao_dist=.3)
def a():
    mats(); pic('ice','hockey',.14); k=S('table'); C=.11; R=lambda off,z:rr(HW+2*off,HL+2*off,z,C+off,7); N='#1b2f4a'
    k.m('ice'); q=R(.004,HZ); k.face(q,[(p.x/HW+.5,p.y/HL+.5) for p in q]); k.keep.add(k.g)
    pr=[(0,HZ-.003,'plastic','#f3ead6'),(0,HZ+.030,'plastic','#f3ead6'),(.003,HZ+.036,'plastic','#f3ead6'),(.012,HZ+.040,'alu','#d8dadb'),(.062,HZ+.040,'alu','#d8dadb'),(.076,HZ+.036,'alu','#d8dadb'),(.082,HZ+.026,'alu','#d8dadb'),(.082,HZ+.002,'black','#16181c'),(.074,HZ-.004,'black','#16181c'),(.072,HZ-.010,'paint',N),(.069,HZ-.215,'paint','#e2562c'),(.0685,HZ-.240,'paint','#f0a93e'),(.068,HZ-.265,'paint','#1f8f8c'),(.0675,HZ-.290,'paint',N),(.066,HZ-.330,'paint',N),(.050,HZ-.348,'paint',N)]
    k.g+=1; k.grid([R(o,z) for o,z,_,_ in pr],cv=True,look=lambda i,j:(pr[i][2],pr[i][3])); k.m('paint',N); k.face(R(.050,HZ-.348)[::-1])
    for s in (-1,1):   # goals, and the pocket the puck drops into
        y=s*HL/2; k.m('black','#07080a'); k.rbox((0,y+s*.0045,HZ+.0115),(.32,.012,.020),.004,2); k.m('chrome'); k.pipe([V(-.163,y-s*.001,HZ+.001),V(-.163,y-s*.001,HZ+.0225),V(.163,y-s*.001,HZ+.0225),V(.163,y-s*.001,HZ+.001)],.0028,6)
        yo=s*(HL/2+.0705); k.m('chrome'); k.rbox((0,yo,HZ-.105),(.27,.022,.120),.018,3); k.m('black','#08090b'); k.rbox((0,yo+s*.0045,HZ-.100),(.235,.016,.090),.014,3); k.m('chrome'); k.rbox((0,yo+s*.013,HZ-.152),(.27,.040,.012),.005,2); k.rbox((0,yo+s*.030,HZ-.142),(.27,.008,.026),.003,2)
    for s in (-1,1):   # a neon heartbeat down each side
        x=s*(HW/2+.0745); b=lambda y,z:V(x,y*s,HZ-.110+z); H=[(-1.02,0),(-.34,0),(-.26,.028),(-.18,0),(-.10,0),(-.055,-.026),(0,.078),(.055,-.050),(.10,0),(.22,0),(.30,.034),(.39,0),(1.02,0)]; k.m('neon','#ff9a45'); k.pipe([b(*p) for p in H],.0062,8)
        k.m('chrome'); [k.turn([(0,0),(.013,0),(.013,.006),(.009,.010),(0,.010)],V(x-s*.004,y,HZ-.110),(s,0,0),14) for y in (-1.02,1.02)]
    for sx in (-1,1):
        for sy in (-1,1):
            x,y=sx*.435,sy*.88; o=V(x,y,0); k.m('paint',N); z=HZ-.340; P=[(.20,.24,z,.05),(.19,.23,z-.05,.05),(.125,.150,z-.14,.045),(.105,.125,.075,.04),(.105,.125,.060,.04)]; k.grid([[p+o for p in rr(w,d,h,r,4)] for w,d,h,r in P],cv=True,cap=(False,True)); k.m('paint','#e2562c'); k.grid([[p+o for p in rr(w,d,h,r,4)] for w,d,h,r in ((.111,.131,.115,.042),(.111,.131,.095,.042))],cv=True); k.m('chrome'); k.turn([(0,.062),(.022,.062),(.022,.022),(.044,.018),(.047,.004),(.044,0),(0,0)],(x,y,0),seg=20)
    k.m('chrome'); [k.rbox((sx*(HW/2+.037),sy*(HL/2+.037-.0),HZ+.0405),(.012,.012,.003),.0014,1) for sx in (-1,1) for sy in (-1,1)] if 0 else None
    for sx in (-1,1):   # scorer pods sit outside the rail
        x=sx*(HW/2+.046); k.m('black','#15181d'); k.rbox((x,0,HZ+.060),(.055,.20,.046),.010,3); k.m('neon','#ffb25a'); [k.rbox((x-sx*.027,y,HZ+.062),(.004,.010,.022),.0015,1) for y in (-.070,-.050,-.030)]; k.m('neon','#58e0d0'); [k.rbox((x-sx*.027,y,HZ+.062),(.004,.010,.022),.0015,1) for y in (.030,.050,.070)]
    t=k.build(sharp=35); p=S('puck'); p.m('plastic','#d92f2a'); z=HZ; p.turn([(0,.0005),(.036,.0005),(.0405,.002),(.0413,.0035),(.0405,.0052),(.036,.0067),(.030,.0067),(.029,.0060),(0,.0060)],(0,0,z),seg=36,look=lambda i,j:('plastic',hx('#d92f2a' if i!=7 and i!=6 else '#f2ead8'))); p.m('plastic','#f2ead8'); tr=lambda r:[V(r*math.cos(a),r*math.sin(a),z+.0063) for a in (math.pi/2,math.pi/2+T/3,math.pi/2+2*T/3)]; A,B=tr(.018),tr(.010); [p.poly([A[i],A[(i+1)%3],B[(i+1)%3],B[i]],toward=(0,0,9)) for i in range(3)]; ob=[t,p.build(at=(0,0,z))]
    for n,y,c in (('mallet_a',-.80,'#ea5a2a'),('mallet_b',.80,'#1d918d')):
        m=S(n); f='#f2ead8'; m.turn([(0,.0012),(.043,.0012),(.0485,.003),(.0500,.008),(.0500,.024),(.0475,.0300),(.042,.0315),(.036,.0285),(.030,.0225),(.0225,.0215),(.0175,.026),(.0160,.038),(.0175,.050),(.0205,.058),(.0195,.0665),(.0130,.0725),(0,.0745)],(0,y,z),seg=36,look=lambda i,j,c=c:('plastic',hx('#1a1c20' if i<2 else c))); ob.append(m.build(at=(0,y,z),sharp=50))
    note('air-hockey-table',surface=[HW,HL],surface_z=HZ,corner_radius=C,rail_top_z=round(HZ+.040,3),wall_height=.036,goal_width=.32,goal_centres=[[0,-HL/2,HZ],[0,HL/2,HZ]],puck=dict(radius=.0413,height=.0067),mallet=dict(radius=.05,height=.0745),outside=[round(HW+.164,3),round(HL+.164,3)]); return ob
# ---------------------------------------------------------------- pool
PW,PL,PZ=1.27,2.54,.785; PK=[(sx*(PW/2+.024),sy*(PL/2+.024),.063) for sx in (-1,1) for sy in (-1,1)]+[(sx*(PW/2+.052),0,.060) for sx in (-1,1)]
@item('pool-table',[(-1.0,-1.5,.95),(1.5,-.3,.3),(-.02,-1.0,1.6)],th((-1.05,-1.45,1.05),1.14),parts=True,centre=False,size=2048,shelf=1024,ao_dist=.3)
def a():
    mats(); CL='#17705f'; k=S('rail'); R=lambda off,z,c=.10:rr(PW+2*off,PL+2*off,z,max(.004,c*off/.185),6); pr=[(.046,PZ-.02),(.046,PZ+.036),(.050,PZ+.0405),(.150,PZ+.0405),(.172,PZ+.036),(.185,PZ+.022),(.185,PZ-.012),(.176,PZ-.032),(.150,PZ-.040),(.046,PZ-.040)]
    wd=lambda i,j:('walnut' if (j%7==6 and (j//7)%2==1) or (j%7<6 and 0) else 'walnutx' if j%7==6 else 'walnut',hx('#8a5230')); k.grid([R(o,z) for o,z in pr],cu=True,cv=True,look=wd); r=k.build(sharp=35)
    for x,y,rd in PK: c=S('cut'); c.m('leather','#2a1a12'); c.turn([(0,PZ-.2),(rd,PZ-.2),(rd,PZ+.2),(0,PZ+.2)],(x,y,0),seg=28); boolean(r,c.build(sharp=40))
    k=S('body'); n=24; edge=[]; e=.052; hw,hl=PW/2+e,PL/2+e   # the cloth, with a bite at each pocket
    def bite(x,y,rd,a0,a1): return [(x+rd*math.cos(a0+(a1-a0)*i/12),y+rd*math.sin(a0+(a1-a0)*i/12)) for i in range(13)]
    out=[]
    for sx,sy in ((1,1),(-1,1),(-1,-1),(1,-1)):
        x,y,rd=sx*(PW/2+.024),sy*(PL/2+.024),.063; dx,dy=hw-abs(x),hl-abs(y); p1=(sx*hw,y-sy*math.sqrt(rd*rd-dx*dx)); p2=(x-sx*math.sqrt(rd*rd-dy*dy),sy*hl)
        if sx*sy<0: p1,p2=p2,p1
        an=lambda p:math.atan2(p[1]-y,p[0]-x); a0,a1=an(p1),an(p2); mid=math.atan2(-sy,-sx)
        while a0>mid+math.pi: a0-=T
        while a0<mid-math.pi: a0+=T
        while a1>mid+math.pi: a1-=T
        while a1<mid-math.pi: a1+=T
        out+=bite(x,y,rd,a0,a1)
        if (sx,sy) in ((-1,1),(1,-1)):
            X_=sx*(PW/2+.052); rd=.060; s=1 if sx<0 else -1; out+=[(X_+(-sx)*rd*math.sin(i/12*math.pi),s*rd*math.cos(i/12*math.pi)) for i in range(13)]
    k.m('cloth',CL); k.g+=1; k.face([V(x,y,PZ) for x,y in out]); k.keep.add(k.g)
    if sum(out[i-1][0]*out[i][1]-out[i][0]*out[i-1][1] for i in range(len(out)))<0: print('CLOTH FLIPPED')
    for x,y,rd in PK: k.m('leather','#24170f'); k.turn([(rd,PZ+.002),(rd*.98,PZ-.05),(rd*.8,PZ-.10),(0,PZ-.11)],(x,y,0),seg=28)
    prof=[(0,.0357-.004),(.0015,.0357),(.010,.0385),(.049,.0395),(.049,.001),(.012,.001)]
    def cush(p0,p1,out_,e0,e1):   # nose from p0 to p1, back edge longer by e0/e1
        p0,p1=V(*p0,0),V(*p1,0); d=(p1-p0).normalized(); o=V(*out_,0); G=[[p0-d*(e0*a/.049)+o*a+Z*(PZ+h) for a,h in prof],[p1+d*(e1*a/.049)+o*a+Z*(PZ+h) for a,h in prof]]; k.m('cloth',mix(hx(CL),(1,1,1),.05)); k.grid(G,cv=True,cap=(True,True))
    a,b=PL/2-.083,.066
    for s in (-1,1): cush((s*PW/2,b),(s*PW/2,a),(s,0),-.004+.012,.037); cush((s*PW/2,-a),(s*PW/2,-b),(s,0),.037,.008); cush((-PW/2+.083,s*PL/2),(PW/2-.083,s*PL/2),(0,s),.037,.037)
    zt=PZ+.0408; k.m('brass','#d9a648')   # sights
    dia=lambda x,y:k.poly([V(x+.0085,y,zt),V(x,y+.013,zt),V(x-.0085,y,zt),V(x,y-.013,zt)],toward=(x,y,9))
    for s in (-1,1): [dia(s*(PW/2+.112),i*PL/8) for i in (-3,-2,-1,1,2,3)]; [k.poly([V(i*PW/4+.013,s*(PL/2+.112),zt),V(i*PW/4,s*(PL/2+.112)+.0085,zt),V(i*PW/4-.013,s*(PL/2+.112),zt),V(i*PW/4,s*(PL/2+.112)-.0085,zt)],toward=(0,0,9)) for i in (-1,0,1)]
    for i,(x,y,rd) in enumerate(PK):   # brass-studded leather lips
        mid=math.atan2(y,x) if i<4 else (0 if x>0 else math.pi); w=math.radians(122 if i<4 else 88); mid=math.atan2(math.copysign(1,y),math.copysign(1,x)) if i<4 else mid; P=[V(x+math.cos(q)*(rd+.004),y+math.sin(q)*(rd+.004),PZ+.0415) for q in [mid-w+2*w*j/20 for j in range(21)]]; k.m('leather','#4a2c1a'); k.pipe(P,.0095,8,ratio=.62); k.m('brass','#d9a648'); [k.ball((x+math.cos(q)*(rd+.0045),y+math.sin(q)*(rd+.0045),PZ+.0462),(.0042,.0042,.0026),8,5) for q in [mid+w*g for g in (-.8,-.4,0,.4,.8)]]
    A=[(.125,PZ-.038),(.118,PZ-.055),(.112,PZ-.075),(.106,PZ-.215),(.118,PZ-.226),(.118,PZ-.244),(.100,PZ-.254)]; col=lambda i,j:(('walnut' if (j//7)%2==1 else 'walnutx') if j%7==6 else 'walnut',hx('#74421f' if i in (2,) else '#8a5230')); k.grid([R(o,z,.09) for o,z in A],cv=True,look=col); k.m('walnut','#5a3218'); k.face(R(.100,PZ-.254,.09)[::-1])
    k.m('brass','#d9a648')   # triangle inlays
    for s in (-1,1):
        for y in (-.62,0,.62):
            x=s*(PW/2+.1105); r2=.052 if y==0 else .036; t=lambda q:[V(x,y+q*math.cos(g),PZ-.150+q*math.sin(g)) for g in (math.pi/2,math.pi/2+T/3,math.pi/2+2*T/3)]; A_,B_=t(r2),t(r2*.62); [k.poly([A_[i],A_[(i+1)%3],B_[(i+1)%3],B_[i]],toward=(s*9,y,PZ-.15)) for i in range(3)]
        y=s*(PL/2+.1105); t=lambda q:[V(q*math.cos(g),y,PZ-.150+q*math.sin(g)) for g in (math.pi/2,math.pi/2+T/3,math.pi/2+2*T/3)]; A_,B_=t(.052),t(.032); [k.poly([A_[i],A_[(i+1)%3],B_[(i+1)%3],B_[i]],toward=(0,s*9,PZ-.15)) for i in range(3)]
    for sx in (-1,1):
        for sy in (-1,1):
            o=V(sx*.545,sy*1.06,0); L=[(.250,PZ-.236,.03),(.250,PZ-.262,.03),(.215,PZ-.280,.03),(.205,PZ-.300,.03),(.215,PZ-.330,.035),(.185,.300,.035),(.135,.110,.03),(.130,.090,.03),(.150,.082,.03),(.150,.060,.03)]; k.g+=1; k.grid([[p+o for p in rr(w,w,z,r,4)] for w,z,r in L],cv=True,look=lambda i,j:('walnutz',hx('#8a5230'))); k.m('brass','#d9a648'); k.grid([[p+o for p in rr(w,w,z,.03,4)] for w,z in ((.152,.061),(.152,.012),(.144,.0),(.02,.0))],cv=True,cap=(False,True))
    b=k.build(sharp=38); t=join([b,r],'table')
    note('pool-table',surface=[PW,PL],surface_z=PZ,nose_z=round(PZ+.0357,4),rail_top_z=round(PZ+.0405,4),ball_radius=.0286,pockets=[[round(x,3),round(y,3),q] for x,y,q in PK],mouth_corner=.117,mouth_side=.132,foot_spot=[0,round(PL/4,3)],head_spot=[0,round(-PL/4,3)],outside=[round(PW+.37,3),round(PL+.37,3)]); return [t]
BR=.028575
@item('pool-balls',[(-.5,-1.5,1.0),(1.5,-.5,.6),(-.02,-.7,1.5)],th((-.55,-1.4,1.0),1.2),parts=True,size=2048,shelf=1024,centre=False,ao_dist=.05)
def a():
    mats(); pic('ballp','balls',.07); rnd.seed(12); obs=[]; dx=BR*2.004; h=dx*math.sqrt(3)/2; order=[1,9,2,10,8,3,11,4,12,5,6,13,7,14,15]; pos=[]
    for row in range(5):
        for i in range(row+1): pos.append(((i-row/2)*dx,.02+row*h))
    pos[4],pos[4]=pos[4],pos[4]; items=[('cue_ball',0,(-.035,-.115))]+[('ball_%d'%n,n,p) for n,p in zip(order,pos)]
    for n,b,(x,y) in items:
        k=S(n); c=V(x,y,BR); U_=rnd.uniform; q=Matrix.Rotation(U_(-.45,.45),4,'Z')@Matrix.Rotation(math.radians(U_(30,58)),4,'X')@Matrix.Rotation(U_(-.35,.35),4,'Y')@Matrix.Rotation(-math.pi/2-T*.25,4,'Z'); q=Matrix.Rotation(U_(-.4,.1),4,'Z')@Matrix.Rotation(-math.radians(U_(28,52)),4,'X')@Matrix.Rotation(U_(-.4,.4),4,'Y')@Matrix.Rotation(math.pi,4,'Z')
        nl,nm=10,18; k.m('ballp'); g=[[c+q@V(BR*math.sin(t)*math.cos(l),BR*math.sin(t)*math.sin(l),BR*math.cos(t)) for l in [j/nm*T for j in range(nm+1)]] for t in [i/nl*math.pi for i in range(nl+1)]]; cu,cv_=b%4,3-b//4; m=.004; k.grid(g,uv=lambda i,j:((cu+m+(1-2*m)*j/nm)/4,(cv_+m+(1-2*m)*(1-i/nl))/4)); obs.append(k.build(at=c,sharp=170))
    k=S('rack'); cy=.02+4*h/2+h*.33; Rr=4*dx/math.sqrt(3)+BR*2+.0015; tri_=[(Rr*math.cos(a),cy+h*.335*0+Rr*math.sin(a)) for a in (-math.pi/2,-math.pi/2+T/3,-math.pi/2+2*T/3)]; cy2=sum(p[1] for p in pos)/15; tri_=[(x,y-cy+cy2) for x,y in tri_]
    def off(o): f=1+o*2/Rr; return fil([((x)*f,(y-cy2)*f+cy2) for x,y in tri_],[BR+.0015+max(0,o)]*3,8)
    P=[(0,.012),(0,.042),(.0025,.0445),(.0085,.0445),(.011,.042),(.011,.012),(.0085,.0095),(.0025,.0095)]; Q=[off(o) for o,z in P]; nq=len(Q[0]); k.m('walnutx','#9a5c34')
    for a_ in range(3):   # corner and straight as separate strips, so the picture sheet packs well
        for i0,i1 in ((a_*9,a_*9+8),(a_*9+8,a_*9+9)): k.grid([[V(*Q[r][i%nq],P[r][1]) for r in range(len(P))] for i in range(i0,i1+1)],cv=True)
    obs.append(k.build(sharp=40)); note('pool-balls',radius=BR,rack_apex=[0,.02,BR],pieces=[o.name for o in obs]); return obs
@item('pool-cue',[(-.35,-1.5,.5),(1.5,-.3,.6),(-.3,1.5,.6)],th((-.30,-1.5,.42),1.2),parts=True,centre=False,ao_dist=.05)
def a():
    mats(); pic('cuep','cue',.16); k=S('cue'); n=20; pr=[(0,.0065,0),(.0008,.0125,0),(.008,.0142,.004),(.030,.0146,.02),(.30,.0138,.20),(.70,.0112,.47),(.75,.0109,.505),(1.10,.0088,.75),(1.42,.0064,.970),(1.434,.0063,.972),(1.4555,.0063,.982),(1.456,.0063,.985),(1.4635,.0058,.992),(1.4665,.0035,1.0)]
    k.m('cuep'); L=1.4665; k.grid([[V(math.cos(j/n*T)*r,L/2-y,.0146+math.sin(j/n*T)*r) for j in range(n+1)] for y,r,v in pr],uv=lambda i,j:(j/n,1-pr[i][2])); k.m('rubber','#1a1a1c'); k.turn([(0,-.004),(.0100,-.003),(.0125,.0008)],(0,L/2,.0146),(0,-1,0),n); k.m('cloth','#2b7fa0'); k.turn([(.0058,-.0005),(.0035,.0028),(0,.0036)],(0,-L/2,.0146),(0,-1,0),n); c=k.build(at=(0,0,.0146),sharp=60)
    h=S('chalk'); h.stack.append(Matrix.Translation((-.055,-.60,0))@Matrix.Rotation(.5,4,'Z')); h.m('matte','#f2e6cc'); h.rbox((0,0,.0085),(.0225,.0225,.017),.0012,2); h.m('cloth','#2f8fb4'); h.grid([[V(x,y,.0168+.0045-.0038*math.exp(-((x*x+y*y)/.0062**2))*1.0) if max(abs(x),abs(y))<.0108 else V(x,y,.0168) for x in [-.0109+i/8*.0218 for i in range(9)]] for y in [-.0109+i/8*.0218 for i in range(9)]]); o=h.build(at=(-.055,-.60,0),sharp=40); note('pool-cue',length=L,tip=[0,round(-L/2-.0036,3),.0146],butt=[0,round(L/2,3),.0146],tip_radius=.0058); return [c,o]
# ---------------------------------------------------------------- arcade cabinets
def cabinet(id,p,ink,edge,stick,btn,trim):
    mats(); pic('side',p+'_side',.28); pic('marq',p+'_marq',.35,.85); pic('deck',p+'_deck',.24); pic('scr',p+'_scr',.12,.9); k=S('cabinet'); W=.66; x1=W/2
    ol=fil([(.40,0),(.40,1.70),(.27,1.845),(-.345,1.845),(-.375,1.585),(-.165,1.44),(-.225,1.06),(-.455,.955),(-.455,.845),(-.345,.765),(-.315,.09),(-.27,0)],[.02,.06,.05,.03,.045,.10,.12,.035,.035,.06,.02,.01],5); n=len(ol)
    area=sum(ol[i-1][0]*ol[i][1]-ol[i][0]*ol[i-1][1] for i in range(n))/2; nr=[]
    for i in range(n): d=(Vector(ol[(i+1)%n])-Vector(ol[i-1])).normalized(); nr.append(Vector((d.y,-d.x))*(1 if area>0 else -1))
    OF=lambda x,o:[V(x,a+q.x*o,b+q.y*o) for (a,b),q in zip(ol,nr)]; uv=lambda q:[((v.y+.46)/.92,v.z/1.90) for v in q]; uvm=lambda q:[((.46-v.y)/.92,v.z/1.90) for v in q]
    for s in (-1,1):
        a,b=s*(x1-.022),s*x1; rows=[(a,0),(a+s*.003,.004),(b-s*.004,.0045),(b,.0008)]; k.m('plastic',edge); k.grid([OF(x,o) for x,o in rows],cv=True); k.m('side'); q=OF(b,.0008); k.face(q if s>0 else q[::-1],(uvm if s<0 else uv)(q if s>0 else q[::-1])); k.m('black',ink); q=[V(a,*p) for p in ol if p[0]<=-.1]+[V(a,*p) for p in ((-.23,0),(-.23,.93),(.01,1.0),(.01,1.845))]; k.g+=1; k.face(q[::-1] if s>0 else q); k.keep.add(k.g)
    xi=x1-.021; pan=lambda a,b,mat,col='#ffffff',u=None,x=xi:(k.m(mat,col),setattr(k,'g',k.g+1),k.face([V(-x,*a),V(x,*a),V(x,*b),V(-x,*b)],[(0,0),(1,0),(1,1),(0,1)] if u else None),k.keep.add(k.g))
    I=ink; pan((-.245,0),(-.245,.09),'black','#0c0d10'); pan((-.245,.09),(-.300,.09),'black','#0c0d10'); pan((-.300,.09),(-.318,.755),'paint',I); pan((-.318,.755),(-.425,.850),'paint',I); pan((-.425,.850),(-.436,.925),'paint',trim); pan((-.436,.925),(-.420,.940),'paint',trim); D0,D1=V(0,-.420,.940),V(0,-.165,1.040); pan((-.420,.940),(-.165,1.040),'deck',u=1); S0,S1=V(0,-.165,1.040),V(0,-.018,1.505); pan((-.165,1.040),(-.018,1.505),'black','#101216'); pan((-.018,1.505),(-.335,1.600),'black','#15171c'); pan((-.340,1.600),(-.318,1.822),'marq',u=1); pan((-.318,1.822),(.27,1.832),'paint',I); pan((.27,1.832),(.385,1.70),'paint',I); pan((.385,1.70),(.385,.0),'black','#121317')
    up=(S1-S0).normalized(); nm=X.cross(up).normalized(); nm=nm if nm.y<0 else -nm; mid=S0.lerp(S1,.5); w,h=.480,.360; fr=lambda a,b,o:mid+X*a+up*b+nm*o   # the screen
    F_=lambda ww,hh,o,r=.02:[fr(q.x,q.y,o) for q in rr(ww,hh,0,r,4)]; k.m('black','#1b1e24'); k.g+=1; k.grid([F_(.585,.450,.001,.01),F_(.580,.445,.010,.012),F_(w+.050,h+.050,.012,.03),F_(w+.006,h+.006,.0035,.014)],cv=True); k.m('neon',btn[0]); k.pipe(F_(w+.062,h+.062,.0125,.034),.0026,6,closed=True)
    for q in range(2):   # speakers under the sign
        cx=(-1,1)[q]*.165; a,b=V(0,-.018,1.505),V(0,-.335,1.600); d=(b-a).normalized(); m_=a.lerp(b,.55); dn=X.cross(d).normalized(); dn=dn if dn.z<0 else -dn
        for i in range(5): k.m('black','#050506'); c=m_+X*cx+d*((i-2)*.024)+dn*.001; hw=.060*math.sqrt(1-((i-2)/2.9)**2); k.pipe([c-X*hw,c+X*hw],.0055,6,ratio=.4)
    k.m('neon','#fff0cf'); k.pipe([V(-xi+.01,-.330,1.594),V(xi-.01,-.330,1.594)],.006,6); k.m('chrome'); [k.pipe([V(-xi,a,b),V(xi,a,b)],.005,6) for a,b in ((-.343,1.602),(-.322,1.824))]
    dk=(D1-D0).normalized(); dn=X.cross(dk).normalized(); dn=dn if dn.z>0 else -dn; pt=lambda x,t,o=0:D0+X*x+dk*t+dn*o   # stick and buttons
    c=pt(-.176,.150); k.m('black','#101114'); k.turn([(.034,0),(.033,.004),(.012,.006),(.0095,.012),(0,.012)],c,dn,22); k.m('chrome'); k.pipe([c+dn*.010,c+dn*.058+dk*.002],.0052,10); k.m('gloss',stick); k.ball(c+dn*.071+dk*.003,.0185,18,12)
    pos=[(.030,.128),(.092,.152),(.158,.158),(.040,.062),(.102,.086),(.168,.092)]
    for i,(x,t) in enumerate(pos): k.m('plastic',btn[i%len(btn)]); k.turn([(.0205,0),(.0205,.004),(.0185,.0065),(.0155,.0060),(.0150,.0050)],pt(x,t),dn,20); k.m('lit',mix(hx(btn[i%len(btn)]),(1,1,1),.18)); k.turn([(.0150,.0045),(.0148,.0095),(.0125,.0115),(0,.0112)],pt(x,t),dn,20)
    for x,cc in ((-.045,'#fff3d6'),(-.090,'#fff3d6')): k.m('plastic','#22252b'); k.turn([(.0135,0),(.0135,.004),(.0115,.005)],pt(x,.222),dn,16); k.m('lit',cc); k.turn([(.0115,.004),(.0112,.0075),(0,.0085)],pt(x,.222),dn,16)
    fy=lambda z:lerp(-.300,-.318,(z-.09)/.665)   # coin door
    o=V(0,fy(.40),.40); k.m('chrome'); k.rbox(o,(.285,.018,.36),.012,2); k.m('black','#17191e'); k.rbox(o+V(0,-.004,0),(.262,.018,.338),.008,2)
    for x in (-.064,.064): k.m('chrome'); k.rbox(o+V(x,-.014,.075),(.082,.012,.105),.006,2); k.m('lit','#ff8a3a'); k.rbox(o+V(x,-.021,.085),(.056,.010,.062),.005,2); k.m('black','#0a0a0c'); k.rbox(o+V(x,-.0265,.090),(.005,.003,.036),.001,1); k.m('black','#060607'); k.rbox(o+V(x,-.014,-.085),(.070,.010,.062),.008,2); k.m('chrome'); k.rbox(o+V(x,-.018,-.122),(.076,.012,.010),.003,1)
    k.m('chrome'); k.turn([(0,.006),(.011,.006),(.012,0)],o+V(0,-.013,-.010),(0,-1,0),14); k.m('black','#0a0a0c'); [k.turn([(0,.0),(.03,.0),(.03,-.012),(0,-.012)],(sx*.26,sy*.26+.03,.012),seg=12) for sx in (-1,1) for sy in (-1,1)] if 0 else None
    cb=k.build(sharp=32); s=S('screen'); s.m('scr'); q=[fr(a*w/2,b*h/2,.0045) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; s.g+=1; s.face(q,[(0,0),(1,0),(1,1),(0,1)]); s.keep.add(s.g); so=s.build(at=fr(0,0,.0045)); r3=lambda v:[round(c,4) for c in v]
    note(id,screen=dict(bottom_left=r3(q[0]),bottom_right=r3(q[1]),top_right=r3(q[2]),top_left=r3(q[3]),width=w,height=h,normal=r3(nm),centre=r3(fr(0,0,.0045))),stick=r3(c+dn*.07),buttons=[r3(pt(x,t,.011)) for x,t in pos],size=[W,.86,1.85]); return [cb,so]
AK=dict(parts=True,centre=False,size=2048,shelf=1024,ao_dist=.2)
@item('arcade-sunrise',[(-.9,-1.5,.45),(1.3,-1.0,.3),(-.02,-1.2,.9)],th((-.85,-1.5,.42),1.1,dark=.35),**AK)
def a(): return cabinet('arcade-sunrise','arcA','#1a283e','#e4542a','#e23a2a',['#e4542a','#f2a63a','#22918f'],'#f2a63a')
@item('arcade-midnight',[(-.9,-1.5,.45),(1.3,-1.0,.3),(-.02,-1.2,.9)],th((.85,-1.5,.42),1.1,dark=.35),**AK)
def a(): return cabinet('arcade-midnight','arcB','#121430','#56d6be','#56d6be',['#e8487a','#7a56d8','#56d6be'],'#e8487a')
if __name__=='__main__' and 'r_claw' not in sys.modules:
    if os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/r_claw.py'): sys.modules['r_court']=sys.modules['__main__']; import r_claw
    run()
