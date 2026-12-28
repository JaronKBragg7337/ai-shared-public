# How the flyer moves. Time in seconds -> the whole pose. The left wing is worked out, the right one is the same sum in a mirror.
from rig import *
from flyer import RIBS,NR,ribcurve,cable,PROU,PA,PB,S_,E_,W_,K_,SOLE,HAND
MI=np.diag([-1.,1.,1.]); I3=np.eye(3)
ARM=('hum','fore','mc','hand','hcl1','hcl2','hcl3','fin1','fin2','fin3','fin4')
def slerp(Ra,Rb,t):
    if t<=0: return Ra
    if t>=1: return Rb
    a,b=rq(Ra),rq(Rb); c=float(a@b); b=b if c>=0 else -b; c=min(1.,abs(c)); w=math.acos(c)
    q=a+(b-a)*t if w<1e-4 else (math.sin((1-t)*w)*a+math.sin(t*w)*b)/math.sin(w); w_,x,y,z=q/np.linalg.norm(q)
    return np.array([[1-2*(y*y+z*z),2*(x*y-z*w_),2*(x*z+y*w_)],[2*(x*y+z*w_),1-2*(x*x+z*z),2*(y*z-x*w_)],[2*(x*z-y*w_),2*(y*z+x*w_),1-2*(x*x+y*y)]])
def frame(d,x): d=nrm(d); x=nrm(x-d*(x@d)); return np.stack([d,x,np.cross(d,x)],1)
def turn(d0,x0,d1,x1): return frame(d1,x1)@frame(d0,x0).T
Z=A(0,0,1); ang=lambda v: math.degrees(math.atan2(v[1],v[0]))
# ---- the folded wing: every rib and finger ends up pointing up and back, side by side (angle in the plane of the wing) ----
BETA=-8.; FIN=(137.,138.,139.5,141.); RT={4:141.,5:142.5,6:142.,7:141.,8:141.,9:141.2,10:141.5,11:141.5}
from flyer import F2,F3,F4,FT
_f=[ang(F2-K_),ang(F3-F2),ang(F4-F3),ang(FT-F4)]; _ft=[FIN[i]-_f[i] for i in range(4)]; FL_=[_ft[0]-BETA]+[_ft[i]-_ft[i-1] for i in range(1,4)]   # turn of each finger piece against the one before
_ra=[ang(RIBS[i][2]-RIBS[i][1]) for i in range(NR)]; _host={'mc.L':BETA,'fin1.L':_ft[0],'fin2.L':_ft[1],'fin3.L':_ft[2],'fin4.L':_ft[3]}
RA={i:RT[i]-_ra[i]-_host[RIBS[i][0]] for i in RT}; G0=rx(26)@ry(52)@rz(86-_ra[0]); SB={1:.26,2:.52,3:.80}
IN={4:.02,5:.035,6:.05,7:.075,8:.065,9:.055,10:.045,11:.035}   # how far each one slides in along its hinge so they lie next to each other
GP=dict(yaw=0.,lean=7.,beta=BETA,pole=A(.55,1.,.10))
def wing_ground(Sw,Q,hipR,yaw=0.,lean=7.,beta=BETA,pole=A(.55,1.,.10),heel=0.,curl=0.,tilt=0.):
    """the hand flat on the floor at Q. returns turns against the parent for the whole arm"""
    Rm=rz(yaw)@rx(tilt)@ry(90-lean)@rz(beta); Rh_=rz(yaw)@rx(heel)@ry(90.); Hw=Q-Rh_@(SOLE-HAND); Wp=Hw-Rm@(HAND-W_); u=Wp-Sw; D=np.linalg.norm(u); la,lb=np.linalg.norm(E_-S_),np.linalg.norm(W_-E_); D2=min(D,(la+lb)*.998); u=u/D
    x=(la*la-lb*lb+D2*D2)/(2*D2); y=math.sqrt(max(0,la*la-x*x)); f=nrm(pole-u*(pole@u)); E=Sw+u*x+f*y; h=np.cross(u,f); R1=turn(E_-S_,Z,E-Sw,h); R2=turn(W_-E_,Z,Wp-E,h)
    o=dict(hum=hipR.T@R1,fore=R1.T@R2,mc=R2.T@Rm,hand=Rm.T@Rh_); o['gap']=D-(la+lb)
    o['k']=1.; o['give']=.88*tilt   # the knuckle gives as the long bone swings, so the folded wing keeps lying back
    for i in range(4): o['fin%d'%(i+1)]=rz(FL_[i]-(o['give'] if i==0 else 0.))
    for k in(1,2,3): o['hcl%d'%k]=rz(curl*.6)
    return o
def wing_air(hf=0.,hs=0.,ht=0.,ff=0.,fe=0.,mf=0.,mw=0.,k=0.,kf=0.,tf=0.,curl=1.):
    """hf up, hs back, ht front edge up, ff/mf/kf/tf more up further out, fe elbow closes, mw wrist back, k knuckle back"""
    return dict(hum=rz(hs)@ry(-hf)@rx(-ht),fore=ry(-ff)@rz(-fe),mc=ry(-mf)@rz(mw),hand=rz(32*curl),hcl1=rz(26*curl),hcl2=rz(26*curl),hcl3=rz(26*curl),fin1=ry(-kf)@rz(k),fin2=ry(-tf)@rz(k*.12),fin3=ry(-tf)@rz(k*.10),fin4=ry(-tf)@rz(k*.08),k=min(1.,abs(k)/FL_[0]),give=0.)
def wmix(a,b,t):
    """a -> b. t may be one number or one per bone"""
    g=lambda n: t.get(n,t['*']) if isinstance(t,dict) else t
    o={n:slerp(a[n],b[n],g(n)) for n in ARM}; o.update({n:a[n]+(b[n]-a[n])*g('fin1') for n in('k','give')}); return o
_rc=[(ribcurve(i,[0,1])) for i in range(NR+1)]
def finish(W,P,side,billow=0.,k=0.,give=0.):
    """ribs, pleats and the front skin, from where the arm is"""
    m=I3 if side=='L' else MI; n=lambda x:x+'.'+side; T=lambda b:(m@W[b if b=='hips' else n(b)][0]@m,m@W[b if b=='hips' else n(b)][1]); PL=lambda b:P[b if b=='hips' else b+'.L']
    B={b:T(b) for b in('hips','hum','fore','mc','fin1','fin2','fin3','fin4')}; at=lambda b,p:B[b][1]+B[b][0]@(np.asarray(p)-PL(b))
    R=[None]*(NR+1); X=[None]*(NR+1); hb=lambda i: RIBS[i][0].replace('.L','')
    R[0]=B['hips'][0]@slerp(I3,G0,k)
    for i in range(4,NR): R[i]=B[hb(i)][0]@rz(k*RA[i]-(give if hb(i)=='mc' else 0.))
    for i in(1,2,3): R[i]=slerp(R[0],R[4],SB[i])
    for i in range(NR): X[i]=at(hb(i),RIBS[i][1])-B[hb(i)][0]@Z*(IN.get(i,0)*ease(k)); 
    R[NR],X[NR]=B['fin4'][0],B['fin4'][1]; O=lambda i: RIBS[i][1] if i<NR else P['fin4.L']
    for i in range(NR): W[n('rib%d'%i)]=(m@R[i]@m,m@X[i])
    for i in range(NR):
        a0,t0=_rc[i]; a1,t1=_rc[i+1]; pt=lambda q,j:X[j]+R[j]@(q-O(j)); A0,T0,A1,T1=pt(a0,i),pt(t0,i),pt(a1,i+1),pt(t1,i+1); r0=(a0+a1)/2; e0=(t0+t1)/2; r1=(A0+A1)/2; e1=(T0+T1)/2; d0=e0-r0; d1=e1-r1; perp=lambda v,d:np.linalg.norm(v-nrm(d)*(v@nrm(d)))
        h=nrm(R[i]@Z+R[i+1]@Z); h=nrm(h-nrm(d1)*(h@nrm(d1))); wt0,wt1=perp(t1-t0,d0),perp(T1-T0,d1); wr0,wr1=perp(a1-a0,d0),perp(A1-A0,d1); ht=.5*math.sqrt(max(0,wt0**2-wt1**2)); hr=.5*math.sqrt(max(0,wr0**2-wr1**2)); b=billow*(1-k)*(wt0+wr0)*.5
        r2=r1+h*(b*.6-.30*min(hr,.5*wt0)); e2=e1+h*(b*.5-.92*ht); W[n('fold%d'%i)]=(m@turn(d0,Z,e2-r2,h)@m,m@r2)
    a,b=at('hips',PA),at('fore',PB); a0,b0=PA,PB; s=np.linalg.norm(b-a)/np.linalg.norm(b0-a0); up=nrm(B['hum'][0]@Z+B['fore'][0]@Z)
    for i,u in enumerate(PROU):
        q,bn=armedge(u); qw=at(bn,q); c0=cable(u)[0]; l=a+(b-a)*u; v=qw-l; c=l+nrm(v)*(.16*4*u*(1-u)*min(1.,s)); W[n('pro%d'%(i+1))]=(m@turn(q-c0,Z,qw-c,up)@m,m@c)
UE=.40
def armedge(u):
    """the arm's own line behind the front skin"""
    return (S_+(E_-S_)*(u/UE),'hum') if u<=UE else (E_+(W_-E_)*((u-UE)/(1-UE))*.96,'fore')
def key(T,V,t):
    """a smooth line through (time, value) points that never overshoots"""
    return float(kit.pchip(T,np.asarray(V,float),[min(max(t,T[0]),T[-1])])[0])
def mix(a,b,t): return {k:a[k]+(b[k]-a[k])*t for k in a}
DOWN=.55   # part of a beat spent on the downstroke
def beat(u):
    u=u%1.; return math.cos(math.pi*u/DOWN) if u<DOWN else -math.cos(math.pi*(u-DOWN)/(1-DOWN))
def moves(rig):
    P=rig.P; s=math.sin; pi2=2*math.pi; HIP=P['hips']; TOE=P['toe1.L'].copy(); FLY=6.0; HX,HY,FX,FY=1.00,-.60,.46,.21   # where hands and feet stand
    B0=dict(x=0.,y=.18,z=1.98,bp=-22.,ro=0.,ya=0.,np=17.,ny=0.,look=6.,hy=0.,hr=0.,jaw=2.,curl=0.,ty=0.,t1=7.,t2=5.,ty2=0.)
    def bR_(p): return rz(p['ya'])@ry(p['ro'])@rx(p['bp'])
    def side(p,d):
        """the body as the left wing would see it"""
        R=bR_(p); return (R,A(p['x'],p['y'],p['z'])) if d=='L' else (MI@R@MI,A(-p['x'],p['y'],p['z']))
    def garm(p,d,x=HX,y=HY,z=0.,**k): R,h=side(p,d); return wing_ground(h+R@(S_-HIP),A(x,y,z),R,**k)
    def gleg(p,d,x=FX,y=FY,z=0.,foot=0.,meta=0.,toe=0.,claw=0.,yaw=0.,spread=0.,splay=.25):
        """front joint of the foot at x,y, z above its resting height"""
        R,h=side(p,d); f=leg(P,'L',R,h,A(x,y,TOE[2]+z),foot,meta,yaw=yaw,splay=splay,toe=toe,claw=claw); g_=f.pop('_gap'); f={k[:-2]:v for k,v in f.items()}
        return dict(femur=R.T@f['femur'],tibia=f['femur'].T@f['tibia'],meta=f['tibia'].T@f['meta'],foot=f['meta'].T@f['foot'],toe=f['foot'].T@f['toe1'],nail=f['toe1'].T@f['nail1'],spread=spread,gap=g_)
    def legair(a=1.,sp=0.): return dict(femur=rz(4*a+sp)@rx(118*a),tibia=rx(-74*a),meta=rx(58*a),foot=rx(58*a),toe=rx(16*a),nail=rx(12*a))
    def lmix(a,b,t): return {n:slerp(a[n],b[n],t) for n in('femur','tibia','meta','foot','toe','nail')}
    GAP=rig.__dict__.setdefault('gaps',[])
    def pose(p,arms,legs,extra=None,billow=0.,gun=None,tag=''):
        """p = body, neck, head, tail numbers; arms/legs: per side, turns against the parent"""
        rot={'hips':bR_(p)}
        for i in range(6): rot['neck%d'%(i+1)]=rz(p['ny']/6)@rx(p['np']/6+p['curl']*(i-2.5))
        rot['head']=rz(p['hy'])@rx(p['look']-p['bp']-p['np'])@ry(p['hr']); rot['jaw']=rx(p['jaw']); rot['tail1']=rz(p['ty'])@rx(p['t1']); rot['tail2']=rz(p['ty2'])@rx(p['t2'])
        for d in 'LR':
            m=I3 if d=='L' else MI
            for b in ARM: rot[b+'.'+d]=m@arms[d][b]@m
            for b in('femur','tibia','meta','foot'): rot[b+'.'+d]=m@legs[d][b]@m
            for q,a in((1,0),(2,-1),(3,1)): rot['toe%d.%s'%(q,d)]=rz(a*legs[d].get('spread',0.))@legs[d]['toe']; rot['nail%d.%s'%(q,d)]=legs[d]['nail']
            rot['gun.'+d]=rx(-p['bp']*.96) if gun is None else gun
            for n,q in(('arm',arms[d]),('leg',legs[d])):
                if 'gap' in q: GAP.append((tag,n,q['gap']))
        W=rig.world(rot,{'hips':A(p['x'],p['y'],p['z'])-HIP,**(extra or {})}); [finish(W,P,d,billow,arms[d]['k'],arms[d]['give']) for d in 'LR']; return W
    # ---- on the ground ----
    def SP(t,T=6.):
        w=pi2*t/T; b=s(2*w); return {**B0,'x':.03*s(w),'z':B0['z']+.016*b,'bp':B0['bp']-.7*b,'ro':.8*s(w),'np':B0['np']+1.8*b,'ny':16*s(w)+3*s(2*w),'look':6+3*s(w),'hy':15*s(w-.45)+15*s(.45),'hr':4*s(w),'jaw':2.+1.6*max(0,s(2*w))**2,'ty':3*s(w),'t1':7+2*b,'ty2':5*s(w)}
    def stand(t): p=SP(t); return pose(p,{d:garm(p,d) for d in 'LR'},{d:gleg(p,d) for d in 'LR'},tag='stand')
    V,TW,DU=1.4,1.45,.66
    def walk(t):
        L=V*TW*DU; ph=t/TW; w=pi2*ph; p={**B0}; p.update(z=B0['z']-.055-.030*math.cos(2*w-.5),x=.045*s(w-.2),bp=-21.+1.3*s(2*w+.4),ro=1.8*s(w-.2),ya=2.2*math.cos(w+.3),np=19+3.*s(2*w-1.0),look=7+1.6*s(2*w-1.6),ny=-2.6*math.cos(w+.3),hy=.6*math.cos(w),hr=-1.5*s(w-.2),jaw=2.+1.*s(2*w),ty=-2.5*math.cos(w-.4),ty2=-4*math.cos(w-1.1),t1=7+2.5*s(2*w-1.2),t2=5+3*s(2*w-1.9))
        legs={}; arms={}
        for d,o in(('L',0.),('R',.5)):
            q=(ph+o)%1.; y0=FY+.10; k={}   # foot
            if q<DU: u=q/DU; r=ez(u,.66,1.); legs[d]=gleg(p,d,y=y0-L/2+L*u,foot=40*r,meta=-15+20*u+30*r,claw=-7*(1-ez(u,0,.1)),spread=5*ez(u,0,.12)*(1-r))
            else:
                u=(q-DU)/(1-DU); e=u*u*(3-2*u); legs[d]=gleg(p,d,y=y0+L/2-L*(e*.94+u*.06),z=.30*s(math.pi*min(1,u*1.02))*(1-.2*u),foot=40*(1-ez(u,0,.35))+24*s(math.pi*ez(u,.1,.8))-8*ez(u,.55,.85)*(1-ez(u,.86,1)),meta=35*(1-ez(u,.10,.55))+10*s(math.pi*ez(u,0,.6))-15*ez(u,.45,1.),toe=44*s(math.pi*ez(u,0,.72))-10*ez(u,.6,.85)*(1-ez(u,.86,1)),claw=24*s(math.pi*ez(u,0,.75))-7*ez(u,.75,1),spread=-5*s(math.pi*u))
            q=(ph+o-.24)%1.; y0=HY+.06   # wing hand, a quarter of a step behind its foot
            if q<DU: u=q/DU; arms[d]=garm(p,d,y=y0-L/2+L*u,tilt=-15+32*u,lean=7+2*s(math.pi*u))
            else:
                u=(q-DU)/(1-DU); e=u*u*(3-2*u); arms[d]=garm(p,d,x=HX+.10*s(math.pi*u),y=y0+L/2-L*(e*.94+u*.06),z=.27*s(math.pi*min(1,u*1.02)),tilt=17*(1-ez(u,.15,.8))-15*ez(u,.35,1.)+26*s(math.pi*ez(u,0,.85)),heel=46*s(math.pi*ez(u,0,.80))-7*ez(u,.6,.85)*(1-ez(u,.86,1)),lean=7+6*s(math.pi*u))
        return pose(p,arms,legs,tag='walk')
    def fire(t,T=2.4):
        a=ez(t,0,.35)*(1-ez(t,1.95,2.4)); on=.5<t<1.8; k=abs(s(t*pi2*4)) if on else 0.; p={**SP(0)}; p['z']-=.10*a; p['y']+=.05*a+.030*k; p['bp']+=5*a-.5*k; p['np']+=-7*a; p['look']+=3*a+.6*k; p['jaw']+=3*a; p['t1']+=4*a
        return pose(p,{d:garm(p,d) for d in 'LR'},{d:gleg(p,d) for d in 'LR'},{'barrel.'+d:A(0,.085*k,0) for d in 'LR'},gun=rx(-p['bp']*.96-1.2*k),tag='fire')
    def hurt(t,T=1.2):
        a=ez(t,0,.12)*(1-ez(t,.28,1.2)); p={**SP(0)}; p['x']-=.12*a; p['y']+=.10*a; p['z']-=.16*a; p['bp']+=4*a; p['ro']-=6*a; p['np']-=16*a; p['ny']-=24*a; p['hy']-=12*a; p['look']-=6*a; p['jaw']+=20*a; p['hr']+=9*a; p['curl']+=2.*a; p['ty']+=9*a; p['ty2']+=12*a
        return pose(p,{d:garm(p,d) for d in 'LR'},{d:gleg(p,d) for d in 'LR'},tag='hurt')
    # ---- in the air ----
    def flapwing(u,amp=1.,f=1.):
        """one beat: down with the wing stretched, up with it bent and the tip trailing"""
        b=lambda q: beat(u-q); v=u%1.; e=max(0.,s(math.pi*(v-.50)/.52)) if v>.5 else 0.; e=e**1.3*f; dn_=s(math.pi*v/DOWN) if v<DOWN else 0.; dn_=dn_**1.5
        return wing_air(hf=(4+29*b(0))*1.*amp,hs=-5*dn_+11*e,ht=-9*dn_+12*e+2,ff=(8*b(.07)-1)*amp-8*e,fe=-4+26*e,mf=6*b(.12)*amp-6*e,mw=-3+27*e,k=2+34*e,kf=7*b(.17)*amp-5*e,tf=(5.5*b(.22)+1.)*amp),dn_,e
    AIR=dict(x=0.,y=.10,z=FLY,bp=-4.,ro=0.,ya=0.,np=27.,ny=0.,look=4.,hy=0.,hr=0.,jaw=1.5,curl=-1.,ty=0.,t1=-3.,t2=-2.,ty2=0.)
    def FP(u):
        c=lambda q: math.cos(pi2*(u-q)); return {**AIR,'z':FLY+.21*c(.62),'y':.10-.05*c(.45),'bp':-4+2.6*c(.20),'np':27-2.6*c(.24)+3.2*c(.66),'look':4+1.2*c(.4),'t1':-3+5*c(.70),'t2':-2+5*c(.80)}
    def flap(t,T=1.1):
        u=t/T; a,dn_,e=flapwing(u); p=FP(u); l=legair(1+.035*math.cos(pi2*(u-.75))); return pose(p,{d:a for d in 'LR'},{d:l for d in 'LR'},billow=.05+.26*dn_-.16*e,gun=I3)
    def GL(t,T=5.):
        w=pi2*t/T; return {**AIR,'x':.08*s(w),'z':FLY+.07*s(2*w),'ro':2.6*s(w),'bp':-3+1.0*s(2*w),'np':26+1.5*s(2*w),'ny':13*s(w),'look':5+3*s(2*w),'hy':14*s(w-.4)+14*s(.4)*math.cos(w),'hr':-2.*s(w),'ty':4*s(w),'t1':-3+3*s(2*w)}
    def glarm(t,g,T=5.):
        w=pi2*t/T; return wing_air(hf=5+g*2.*s(w)+.8*s(4*w),hs=-2,ht=3+g*2.2*s(w),ff=-3+.7*s(3*w),fe=-4,mf=-1,mw=-3,k=3,kf=3+1.2*s(3*w),tf=3.2+.8*s(4*w))
    def glide(t,T=5.): w=pi2*t/T; return pose(GL(t),{d:glarm(t,g) for d,g in(('L',1),('R',-1))},{d:legair(1+.02*s(w)*g,1.5*s(w)) for d,g in(('L',1),('R',-1))},billow=.10,gun=I3)
    # ---- up and down ----
    def takeoff(t):
        TF,TH=.76,.92   # feet leave, hands leave
        K=[0,.22,.50,.76,.92,1.16,1.60,1.98,2.50,2.72,3.]; f0=FP(0.); a0=SP(0); z=key([0,.25,.52,.76,.92,1.16,1.60,1.98,2.50,2.70,3.],[a0['z'],1.72,1.44,2.02,2.66,3.40,4.45,4.95,5.92,5.96,f0['z']],t); q=ez(t,.9,2.2); p=mix(a0,f0,q)
        def body(tt,p): p=dict(p); p['z']=key([0,.25,.52,.76,.92,1.16,1.60,1.98,2.50,2.70,3.],[a0['z'],1.72,1.44,2.02,2.66,3.40,4.45,4.95,5.92,5.96,f0['z']],tt); p['bp']=key([0,.50,.76,.95,1.35,1.9,2.5,3.],[a0['bp'],-9,-30,-40,-34,-16,-9,f0['bp']],tt); p['y']=key([0,.50,.92,1.6,3.],[a0['y'],.34,.02,-.05,f0['y']],tt); p['np']=key([0,.50,.92,1.35,2.2,3.],[a0['np'],2,34,38,30,f0['np']],tt); p['curl']=key([0,.50,.92,1.4,3.],[0,3.5,-1.5,-1.5,f0['curl']],tt); p['look']=key([0,.50,.92,1.35,2.2,3.],[a0['look'],-4,-22,-14,-2,f0['look']],tt); p['jaw']=key([0,.55,.95,1.5,3.],[a0['jaw'],3,15,8,f0['jaw']],tt); p['t1']=key([0,.5,.95,1.5,3.],[a0['t1'],16,-10,-6,f0['t1']],tt); return p
        p=body(t,p); arms={}; legs={}; u=key([1.12,1.60,1.98,2.50,3.],[0,.55,1.,1.55,2.],t) if t>1.12 else 0.; amp=1.32+(1.-1.32)*ez(t,1.6,2.8); air,dn_,e=flapwing(u,amp); pf=body(TF,mix(a0,f0,0.)); ph=body(TH,mix(a0,f0,ez(TH,.9,2.2)))
        for d in 'LR':
            if t<=TF: r=ez(t,.56,TF); legs[d]=gleg(p,d,foot=30*r,meta=-6*ez(t,.1,.5)*(1-r)+28*r)
            else: legs[d]=lmix(gleg(pf,d,foot=30,meta=28),legair(1+.03*math.cos(pi2*(u-.75))),{0:0}.get(0,0)+ez(t,TF,1.55))
            if t<=TH: arms[d]=garm(p,d,tilt=-6*ez(t,.1,.5)*(1-ez(t,.6,TH))+10*ez(t,.66,TH))
            else: g=garm(ph,d,tilt=10); o=lambda a,b: ez(t,a,b); arms[d]=wmix(g,air,{'hum':o(TH,1.20),'fore':o(TH+.03,1.24),'mc':o(TH+.03,1.26),'hand':o(TH,1.3),'fin1':o(TH+.04,1.30),'fin2':o(1.02,1.34),'fin3':o(1.04,1.36),'fin4':o(1.06,1.38),'*':o(TH,1.3)})
        return pose(p,arms,legs,billow=(.05+.34*dn_-.16*e)*ez(t,1.1,1.4),gun=rx(-p['bp']*.96*(1-ez(t,.9,2.))),tag='takeoff')
    def land(t):
        TF,TH=2.02,2.50; g0=GL(0.); s0=SP(0)
        def body(tt): p=mix(g0,s0,ez(tt,1.2,2.8)); p['z']=key([0,.55,1.15,1.65,2.02,2.26,2.52,2.76,3.],[g0['z'],5.45,4.10,2.92,2.32,2.06,1.84,1.94,s0['z']],tt); p['bp']=key([0,.35,1.15,1.85,2.10,2.55,3.],[g0['bp'],4,-30,-44,-40,-17,s0['bp']],tt); p['y']=key([0,1.15,2.02,2.5,3.],[g0['y'],.25,.52,.24,s0['y']],tt); p['np']=key([0,.4,1.3,2.0,2.55,3.],[g0['np'],24,46,48,24,s0['np']],tt); p['look']=key([0,.4,1.4,2.1,2.6,3.],[g0['look'],12,14,16,9,s0['look']],tt); p['curl']=key([0,1.2,2.,3.],[g0['curl'],1.5,2.,0.],tt); p['jaw']=key([0,1.4,2.1,3.],[g0['jaw'],7,9,s0['jaw']],tt); p['t1']=key([0,1.2,2.1,3.],[g0['t1'],14,18,s0['t1']],tt); return p
        p=body(t); a=ez(t,.30,1.0); w=ez(t,.75,1.05)*(1-ez(t,1.85,2.05)); v=(t-.80)/.62; air,dn_,e=flapwing(v if t>.8 else 0.,.80,.7); hold=wing_air(hf=5+17*a,hs=-2-9*a,ht=3+17*a,ff=-3+6*a,fe=-4,mf=-1+3*a,mw=-3,k=3,kf=3+4*a,tf=3.2+2.*a); up=wmix(hold,air,w*.75); arms={}; legs={}
        for d in 'LR':
            if t>=TF: r=1-ez(t,TF,2.3); legs[d]=gleg(p,d,meta=-16*r-6*s(math.pi*ez(t,TF,2.9)),spread=6*s(math.pi*ez(t,TF,2.6)),claw=-6*s(math.pi*ez(t,TF,2.5)))
            else: legs[d]=lmix(legair(),gleg(body(TF),d,meta=-16.),ez(t,.85,TF-.04))
            if t>=TH: arms[d]=garm(p,d,tilt=-8*(1-ez(t,TH,2.95)))
            else: g=garm(body(TH),d,tilt=-8.); o=lambda a_,b_: ez(t,a_,b_); arms[d]=wmix(up,g,{'hum':o(1.98,TH),'fore':o(1.95,TH-.02),'mc':o(1.95,TH),'hand':o(2.0,TH-.04),'fin1':o(1.92,2.42),'fin2':o(1.92,2.36),'fin3':o(1.92,2.34),'fin4':o(1.92,2.32),'*':o(2.05,TH-.04)})
        return pose(p,arms,legs,billow=.10+.16*a*(1-ez(t,1.9,2.2)),gun=rx(-p['bp']*.96*ez(t,1.6,2.9)),tag='land')
    return {'stand':(stand,6.,True,0),'walk':(walk,TW,True,V),'takeoff':(takeoff,3.,False,0),'flap':(flap,1.1,True,11.),'glide':(glide,5.,True,11.),'land':(land,3.,False,0),'fire':(fire,2.4,False,0),'hurt':(hurt,1.2,False,0)}
