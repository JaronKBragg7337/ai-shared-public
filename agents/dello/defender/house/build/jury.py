# The jury room: x 6.8..13.2, y 4.6..11.4, 3 m
from parts import *
A0,A1,B0,B1,JH=6.8,13.2,4.6,11.4,3.0
JW=(.70,.70,.60); JB=[(.018,0),(.018,.13),(.010,.15),(0,.155)]; JR=[(0,.86),(.012,.865),(.022,.885),(.022,.925),(.010,.945),(0,.95)]
JC=[(0,2.86),(.012,2.865),(.02,2.90),(.05,2.95),(.06,2.99),(.06,3.0)]
def wall(rz,x,y,a,b,holes=(),lo=True,door=None):
    with k.at(x,y,0,rz):
        seg=[(a,b)] if not door else [(a,door[0]),(door[1],b)]
        for p,q in seg: k.vc((.40,.47,.42),.7); rect(p,q,.155,.86); k.oak('x',.95); run(JB,p,q); k.oak('x',.95); run(JR,p,q)
        with k.node('jury_lo' if lo else 'jury_up'): plas(JW,.85); holewall(a,b,.95,2.86,holes); plas(IV,.7); run(JC,a,b)
def build():
    with k.node('jury_lo','jury'):
        k.tx('carp',(.34,.36,.40),.96)
        with k.flat((1,0,0),(0,1,0),1.1): cells([A0+(A1-A0)*i/8 for i in range(9)],[B0+(B1-B0)*i/8 for i in range(9)],lambda x,y:(k.tx('carp',tuple(v*(.94 if int((x-A0)/.8)%2==int((y-B0)/.85)%2 else 1.04) for v in(.33,.35,.36)),.96),1)[1])
        k.walk(A0,A1,B0,B1,0); k.oak('y',.7,.45); top(6.5,A0,6.35,7.65,.0)   # the sill of the door to the courtroom
        W_=[(8.0,9.4,.95,2.45),(10.6,12.0,.95,2.45)]; wall(0,0,B1,A0,A1,W_)
        with k.at(0,B1,0):
            for c in(8.7,11.3): window(c,1.4,.95,2.45,False,.26,rows=(1.68,),cols=1,sashy=.13)
            for c in(8.7,11.3): radiator(c,14,.62)
            # blinds, one hung a little crooked
            for c,n,t in((8.7,5,0),(11.3,9,1.6)):
                with k.at(c,.03,2.42,0,t):
                    with k.blob(.6): k.vc((.80,.76,.66),.6); k.box(0,0,-.05,1.36,.05,.05,0); [k.box(0,0,-.09-i*.042,1.34,.045,.006,0) for i in range(n)]
        wall(-90,A1,0,-B1,-B0); wall(180,0,B0,-A1,-A0,(),False); wall(90,A0,0,B0,B1,[(6.5,7.5,.95,2.25)],False,(6.35,7.65))
        with k.at(A0,0,0,90): 
            with k.node('jury_up'): casing(6.5,7.5,2.25,0); sign('p_jury',.5,.095,8.25,1.62,-.006,.4) if 0 else None
        with k.at(A1,0,0,-90):   # whiteboard and a cork strip
            k.vc((.62,.62,.60),.35,1); k.box(-8.0,-.012,1.02,2.66,.025,1.40,.004); sign('whiteboard',2.56,1.30,-8.0,1.72,-.0262,.22); k.box(-8.0,-.05,1.03,2.3,.07,.012,0)
            with k.blob(): [(k.vc(c,.4),k.cyl((-8.6+i*.16,-.05,1.05),(-8.48+i*.16,-.05,1.05),.008,seg=6)) for i,c in enumerate(((.04,.08,.30),(.45,.05,.04),(.03,.03,.03)))]; k.vc((.10,.12,.16),.8); k.box(-7.2,-.05,1.042,.13,.05,.035,.005)
            wallclock_(-5.55,2.35)
        with k.at(A1,0,0,-90):   # counter: coffee, water, paper cups
            k.oak('z',.95); 
            with k.at(-10.55,-.25,0):
                with k.at(0,-.25,0): panels(-.75,.75,[.10,.84],3)
                k.oak('y',.95); k.box(-.76,0,0,.03,.5,.84,0); k.box(.76,0,0,.03,.5,.84,0); k.vc((.60,.57,.50),.3); k.box(0,-.01,.84,1.60,.54,.04,.008); k.stop(0,0,1.6,.54,0,.9)
                with k.at(-.40,.05,.88):
                    with k.blob(1.1): k.vc((.03,.03,.032),.35); k.box(0,.08,0,.24,.16,.36,.012); k.box(0,-.05,0,.24,.18,.03,.008); k.box(0,-.05,.28,.24,.20,.09,.012); k.vc((.045,.022,.012),.1); k.lathe([(.05,.03),(.068,.06),(.070,.12),(.055,.17),(.050,.20)],0,-.06,0,12); k.tube([(.06,-.06,.17),(.12,-.06,.16),(.12,-.06,.08),(.07,-.06,.07)],.008,5)
                pitcher(.05,-.02,.88,3); [cup(.32+i*.085,.08-(i%2)*.07,.88,(.80,.72,.60)) for i in range(4)]
                with k.blob(): k.vc((.62,.20,.10),.6); k.box(.55,-.12,.88,.22,.16,.055,.006); k.vc((.86,.82,.70),.8); k.box(.55,.10,.88,.15,.15,.09,.004)
        table(10,8.0,1.4,4.4,front=False,inlay=None)
        for x,y,h in CH: woodchair(x,y,0,h,(.12,.17,.14))
        z=.76
        for i,(x,y,h) in enumerate(CH): 
            c,s=math.cos(h),math.sin(h); X,Y=x+c*.66,y+s*.66; rr=math.degrees(h)-90+R.uniform(-14,14); lay('legalpad',X,Y,z,.215,.28,rr,.008,(.75,.62,.2)); 
            if i%2==0: pens(X+.10,Y+.08,z,1)
            if i%3==1: cup(X+.05*s+c*.22,Y+.22*c+s*.1+.1,z,(.80,.72,.60))
        pitcher(10.02,9.35,z,2); filebox(9.98,7.05,z,14,False,(.55,.44,.30)); folder(10.10,8.55,z,40,5)
        for x,y,r_ in((9.95,7.62,-20),(10.15,7.95,12),(9.90,8.22,4)):
            with k.at(x,y,z,r_):
                with k.blob(1.1): k.vc((.50,.40,.26),.8); k.box(0,0,0,.24,.32,.026,.010); k.vc((.55,.10,.08),.6); k.box(0,.12,.026,.24,.022,.0012,0)
                with k.at(0,-.02,.0268,0,0,-90): sign('tag',.13,.15)
        with k.at(7.15,4.95,0):   # coat stand
            with k.blob(.8): k.oak('z',.7); k.cyl((0,0,.05),(0,0,1.75),.02,seg=8); [k.tube([(0,0,.22),(math.cos(a)*.16,math.sin(a)*.16,.12),(math.cos(a)*.25,math.sin(a)*.25,.01)],.014,5) for a in(.4,1.97,3.54,5.11)]; [k.tube([(0,0,1.55),(math.cos(a)*.12,math.sin(a)*.12,1.60),(math.cos(a)*.17,math.sin(a)*.17,1.70)],.010,5) for a in(.4,1.97,3.54,5.11)]
            for c,a in(((.10,.045,.035),.4),((.05,.07,.12),3.54)):
                with k.blob(.8): k.vc(c,.92); P=[[(math.cos(a+w)*(q+.02*math.sin(w*9)),math.sin(a+w)*(q+.02*math.sin(w*9)),z_) for w in(-.95,-.6,-.3,0,.3,.6,.95)] for q,z_ in((.10,1.62),(.17,1.55),(.20,1.30),(.21,1.0),(.23,.72))]; k.grid(P,lambda i,j:(0,0),out=(math.cos(a),math.sin(a),.1))
            k.stop(0,0,.45,.45,0,1.7)
        with k.at(7.2,11.0,0):
            with k.blob(): k.vc((.13,.14,.15),.6); k.lathe([(.13,0),(.16,.40),(.165,.42),(.15,.42),(0,.30)],seg=14)
        with k.node('jury_top'):
            plas(CEIL); top(A0,A1,B0,B1,JH,-1)
            for x in(8.6,11.4):
                for y in(6.4,9.6): opal(x,y,2.62,.13,60,.38)
        k.vc(CUTC,.9); top(A0,A1+.3,B0-.3,B0,1.498); top(A1,A1+.3,B0-.3,B1+.3,JH); top(A0-.3,A1+.3,B1,B1+.3,JH); 
        top(A0,A1+.3,-9.5,B0-.3,1.498); 
        with k.at(0,-9.5,0): rect(A0,A1+.3,0,1.498)
        for x in((A0+A1)/2,): k.stop(x,B1+.1,A1-A0,.2); k.stop(x,B0-.1,A1-A0,.2)
        k.stop(A1+.1,8,.2,6.8)
CH=[[8.85,6.2,0],[8.85,7.1,0],[8.85,8.0,0],[8.85,8.9,0],[8.85,9.8,0],[11.15,6.2,3.1416],[11.15,7.1,3.1416],[11.15,8.0,3.1416],[11.15,8.9,3.1416],[11.15,9.8,3.1416],[10,5.35,1.571],[10,10.65,-1.571]]
def wallclock_(x,z):
    from court import wallclock
    wallclock(x,z,'jury_clock_h','jury_clock_m',.15)
