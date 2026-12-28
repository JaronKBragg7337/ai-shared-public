# How the robot Triceratops moves. Each function: time in seconds -> the whole pose. Four feet; the front pair has its own solver here.
from rig import *
def turn(d0,x0,d1,x1): d0=nrm(d0); d1=nrm(d1); x0=nrm(x0-d0*(x0@d0)); x1=nrm(x1-d1*(x1@d1)); return np.stack([d1,x1,np.cross(d1,x1)],1)@np.stack([d0,x0,np.cross(d0,x0)],1).T
def armleg(P,sd,S,Q,hand,yaw=0.,splay=.16,toe=0.):
    """S = where the shoulder is now, Q = where the front joint of the hand is, hand = pitch in degrees"""
    n=lambda x:x+'.'+sd; sg=1 if sd=='L' else -1; S0,E0,W0,F0=P[n('humer')],P[n('radius')],P[n('hand')],P[n('fing1')]; Y=rz(yaw); Rh=Y@rx(hand); W=Q-Rh@(F0-W0); la,lb=np.linalg.norm(E0-S0),np.linalg.norm(W0-E0)
    def solve(h,a,pole):
        u=a-h; D=np.linalg.norm(u); D2=min(D,(la+lb)*.9985); u=u/D; x=(la*la-lb*lb+D2*D2)/(2*D2); y=math.sqrt(max(0,la*la-x*x)); f=nrm(pole-u*(pole@u)); return h+u*x+f*y,np.cross(u,f)
    _,x0=solve(S0,W0,E0-(S0+W0)/2); E,x1=solve(S,W,Y@A(sg*splay,1,.05)); fx={n('humer'):turn(E0-S0,x0,E-S,x1),n('radius'):turn(W0-E0,x0,W-E,x1),n('hand'):Rh}
    for k in(1,2,3): fx[n('fing%d'%k)]=Y@rx(toe)
    fx['_gap']=np.linalg.norm(W-S)-(la+lb); return fx
GAP={}
import rig as _rg
KEYS=dict(run=48,charge=60)   # the builder writes 20-24 keys a second; the two fast moves need more or the feet sink between keys
if not hasattr(_rg,'_bake0'): _rg._bake0=_rg.bake; _rg.bake=lambda rig,ob,name,fn,dur,fps=20,loop=True: _rg._bake0(rig,ob,name,fn,dur,KEYS.get(name,fps),loop)
def moves(rig,TL=8):
    P=rig.P; s=math.sin; pi2=2*math.pi; HF={d:P['toe1.'+d] for d in 'LR'}; FF={d:P['fing1.'+d] for d in 'LR'}
    def neckhead(rot,pitch=0.,yaw=0.,head=0.,hyaw=0.,roll=0.,jaw=0.):
        for i in range(3): rot['neck%d'%(i+1)]=rz(yaw/3)@rx(pitch/3)
        rot['head']=rz(hyaw)@rx(head)@ry(roll); rot['jaw']=rx(jaw)
    def tail(rot,up=0.,wave=lambda i:0.,cur=0.):
        for i in range(TL): rot['tail%d'%(i+1)]=rz(wave(i))@rx(up/TL+cur*(i/TL))
    def cab(rot,mov,pitch=0.,roll=0.,x=0.,y=0.,z=0.): rot['cabin']=ry(roll)@rx(pitch); mov['cabin']=A(x,y,z)
    def pose(rot,hip,hipR,hind,fore,mov=None,tag=None):
        """hip = shift of the hips, hind / fore = where each foot is"""
        mov=dict(mov or {}); mov['hips']=A(*hip); hT=P['hips']+A(*hip); fx={}; rot=dict(rot); Rc=<email>('chest',np.eye(3)); tc=hT+hipR@(P['chest']-P['hips'])
        for d in 'LR':
            f=leg(P,d,hipR,hT,**{**dict(foot=0.,meta=0.,splay=.10),**hind[d]}); g=f.pop('_gap'); GAP[tag]=max(GAP.get(tag,-9),g); fx.update(f)
            Rs=<email>('scap.'+d,np.eye(3)); S=tc+Rc@(P['scap.'+d]-P['chest'])+Rs@(P['humer.'+d]-P['scap.'+d]); f=armleg(P,d,S,**{**dict(hand=0.),**fore[d]}); g=f.pop('_gap'); GAP[tag+' front']=max(GAP.get(tag+' front',-9),g); fx.update(f)
        rot['hips']=hipR; return rig.world(rot,mov,fx)
    ph=lambda d,**k: {**dict(Q=HF[d].copy()),**k}
    pf=lambda d,**k: {**dict(Q=FF[d].copy()),**k}
    def stand(t,T=6.0):
        w=pi2*t/T; b=s(2*w); rot={}; mov={}; neckhead(rot,pitch=1.2*b+1.5*s(w+.6),yaw=8*s(w),head=-1.0*b+2.0*s(w+1.1),hyaw=6.5*s(w-.55),roll=2.2*s(w-.3),jaw=2.2+1.1*s(2*w+.5)); tail(rot,up=1.5*s(2*w-.5),wave=lambda i:3.0*s(w-.35*i+.4)*(.5+i/8)); rot['chest']=rx(.7*b)@ry(-.5*s(w)); rx_=.060*s(w)
        cab(rot,mov,pitch=-.35*s(2*w-.7),roll=-.55*s(w-.5),x=.010*s(w-.6),z=-.006*s(2*w-.6))
        for d in 'LR': rot['scap.'+d]=rx(-.7*b); rot['gun.'+d]=rz(4*s(w+.7))@rx(1.5*s(2*w))
        return pose(rot,(rx_,0,-.035+.016*b),ry(.9*s(w))@rx(.35*b),{d:ph(d) for d in 'LR'},{d:pf(d) for d in 'LR'},mov,'stand')
    def gait(name,v,T,duty,off,lift,bob,crouch,lean,yawp,rollp,pitchp,headdown,nod,tw,toeoff,sway,cabk,hc=.13,fc=.06,jaw=3.,xin=.05,bph=.0,head2=0.):
        """off = when each foot lands (part of the cycle)"""
        L=v*T*duty
        def f(t):
            p=(t/T)%1.; w=pi2*p; rot={}; mov={}; hind={}; fore={}
            for key,B,cen,lf,tag in(('H.L',HF['L'],hc,lift[0],0),('H.R',HF['R'],hc,lift[0],0),('F.L',FF['L'],fc,lift[1],1),('F.R',FF['R'],fc,lift[1],1)):
                q=(p-off[key])%1.; d=key[-1]; sg=1 if d=='L' else -1; x=B[0]-sg*xin; y0=B[1]+cen
                if q<duty: u=q/duty; y=y0-L/2+L*u; r=ez(u,.66,1.); fo=toeoff[tag]*r; me=-9+13*u+26*r; toe=0.; z=0.; S=u
                else:
                    u=(q-duty)/(1-duty); e=u*u*(3-2*u); y=y0+L/2-L*(e*.93+u*.07); z=lf*math.sin(math.pi*u)*(1.10-.30*u); S=1-e
                    if tag: fo=toeoff[1]*(1-ez(u,0,.5))+52*math.sin(math.pi*ez(u,.0,.88))*(1-.35*u); me=0
                    else: fo=toeoff[0]*(1-ez(u,0,.45))+24*math.sin(math.pi*ez(u,.05,.85)); me=30*(1-ez(u,.10,.60))+14*math.sin(math.pi*ez(u,0,.65))-9*ez(u,.45,1.)
                    toe=(34 if tag else 30)*math.sin(math.pi*ez(u,.0,.78))
                Q=A(x,y,B[2]+z)
                if tag: fore[d]=dict(Q=Q,hand=fo,toe=toe); rot['scap.'+d]=rx(-7.5*(1-2*S))
                else: hind[d]=dict(Q=Q,foot=fo,meta=me,toe=toe)
            a2=2*w+bph; ro=rollp*math.sin(w-.35); ya=yawp*math.cos(w-.35); hipR=rz(ya)@ry(ro)@rx(lean+pitchp*math.sin(a2+.9)); rot['chest']=rz(-ya*1.55)@ry(-ro*1.25)@rx(-lean*.3+pitchp*.5*math.sin(a2+2.2))
            nd=nod*math.sin(a2-.9); neckhead(rot,pitch=headdown+nd,yaw=ya*.45,head=-headdown*.45-lean*.6+head2+nd*.55*math.sin(.6)-nod*.45*math.sin(a2-1.9),hyaw=ya*.35,roll=ro*.35,jaw=jaw+1.6*math.sin(a2-1.8))
            tail(rot,up=-lean*.8+2.2*math.sin(a2-1.4),wave=lambda i:-ya*.35+tw*math.sin(w-.6-.42*i)*(.45+i/8))
            k=cabk; cab(rot,mov,pitch=-k*.75*math.sin(a2-.2),roll=-k*1.15*math.sin(w-1.15),x=-k*.012*math.sin(w-1.0),y=k*.008*math.sin(a2-.4),z=k*.013*math.sin(a2-1.6))
            for d in 'LR': rot['gun.'+d]=rx(-lean+1.0*math.sin(a2-1.9))
            return pose(rot,(sway*math.sin(w-.35),.02*math.sin(a2+.6),-crouch+bob*math.sin(a2-.7)),hipR,hind,fore,mov,name)
        return f
    KD=.82
    def kneel(t):
        """lets itself down: back first a little, then the front, and settles"""
        a=ez(t,.10,1.75); b=ez(t,.35,2.05); se=.030*math.exp(-4.5*max(0,t-1.95))*s(10*max(0,t-1.95))*(t>1.95); rot={}; mov={}; dz=-KD*(.55*a+.45*b)-se; tilt=2.6*(b-a)*1.0; neckhead(rot,pitch=5*b,head=-9*b,jaw=2.2*(1-b)+.6*b); tail(rot,up=13*a,cur=-1.2*a); rot['chest']=rx(.8*b)
        cab(rot,mov,pitch=-tilt*.55-.8*se/.03*.5,z=-.02*math.sin(math.pi*ez(t,.2,2.2))+se*.5)
        for d in 'LR': rot['scap.'+d]=rx(-4*b); rot['gun.'+d]=rx(0.)
        return pose(rot,(0,.05*a,dz),rx(-tilt),{d:ph(d,meta=-36*a,splay=.10+.34*a) for d in 'LR'},{d:pf(d,splay=.16+.50*b) for d in 'LR'},mov,'kneel')
    def roar(t,T=3.0):
        a=ez(t,0,.6)*(1-ez(t,.75,1.05)); b=ez(t,.70,1.05)*(1-ez(t,2.2,2.95)); k=b*(1.0*s(t*57)+.7*s(t*83+1)); sw=b*s((t-.9)*5.2); rot={}; mov={}
        neckhead(rot,pitch=13*a-16*b+.25*k,yaw=5*sw,head=9*a-3.5*b+.35*k,hyaw=7*sw,roll=5*b*s((t-.9)*5.2+.8),jaw=2.2+25*b+.5*k); tail(rot,up=-6*a+13*b,wave=lambda i:4*b*s(t*5-.5*i)*(i/8)); rot['chest']=rx(2.0*a-2.2*b+.12*k); cab(rot,mov,pitch=-1.2*a+1.4*b-.15*k,roll=.6*sw,z=.004*k)
        for d in 'LR': rot['scap.'+d]=rx(3*a-3*b)
        return pose(rot,(0,.10*a-.10*b,-.05*a-.02*b+.004*k),rx(1.6*a-1.8*b+.08*k),{d:ph(d) for d in 'LR'},{d:pf(d) for d in 'LR'},mov,'roar')
    def fire(t,T=2.4):
        a=ez(t,0,.35)*(1-ez(t,1.95,2.4)); on=.5<t<1.8; n=(t-.5)/.325; fr=n-math.floor(n); side=int(math.floor(n))%2; kick=(math.exp(-5.5*fr)*(1-math.exp(-40*fr)) if on else 0.); rot={}; mov={}; neckhead(rot,pitch=9*a+.8*kick,head=-2*a,jaw=2.2+3*a); tail(rot,up=5*a+2.0*kick); rot['chest']=rx(-.9*kick)
        for d,g in(('L',0),('R',1)): kk=kick if side==g else 0.; rot['gun.'+d]=rx(-2.5*a-4.0*kk); mov['barrel.'+d]=A(0,.17*kk,0)
        cab(rot,mov,pitch=-.9*kick); return pose(rot,(0,.035*kick,-.06*a),rx(-.5*kick),{d:ph(d) for d in 'LR'},{d:pf(d) for d in 'LR'},mov,'fire')
    def hurt(t,T=1.2):
        a=ez(t,0,.12)*(1-ez(t,.25,1.2)); rot={}; mov={}; neckhead(rot,pitch=-7*a,yaw=-13*a,head=5*a,hyaw=-11*a,jaw=2.2+13*a,roll=8*a); tail(rot,wave=lambda i:5*a*(i/8)); rot['chest']=ry(-2.2*a)@rz(-1.5*a); cab(rot,mov,roll=2.6*a,x=.025*a); return pose(rot,(-.11*a,.07*a,-.11*a),ry(-3.2*a)@rx(-1.2*a),{d:ph(d) for d in 'LR'},{d:pf(d) for d in 'LR'},mov,'hurt')
    # lengths and landings fall on whole keys (20 a second, 24 for the run), so the loops close and the feet do not creep between keys
    WK=dict(v=1.4,T=1.6,duty=.75,off={'H.L':0.,'F.L':.25,'H.R':.5,'F.R':.75},lift=(.20,.20),bob=.016,crouch=.060,lean=.6,yawp=1.7,rollp=1.5,pitchp=.55,headdown=3,nod=2.6,tw=3.4,toeoff=(34,42),sway=.050,cabk=1.0)
    RN=dict(v=4.0,T=20/24,duty=.45,off={'H.L':0.,'F.R':.05,'H.R':.5,'F.L':.55},lift=(.26,.28),bob=.052,crouch=.095,lean=1.6,yawp=1.2,rollp=1.2,pitchp=1.1,headdown=8,nod=3.2,tw=2.8,toeoff=(40,46),sway=.022,cabk=1.7,jaw=7.,bph=-1.9)
    CH=dict(v=6.0,T=.60,duty=5/12,off={'H.L':0.,'F.R':1/12,'H.R':.5,'F.L':7/12},lift=(.30,.30),bob=.055,crouch=.13,lean=2.4,yawp=1.4,rollp=1.2,pitchp=1.4,headdown=17,nod=3.0,tw=2.6,toeoff=(42,48),sway=.018,cabk=1.9,jaw=9.,bph=-1.9,head2=4.)
    return {'stand':(stand,6.0,True,0),'walk':(gait('walk',**WK),WK['T'],True,WK['v']),'run':(gait('run',**RN),RN['T'],True,RN['v']),'charge':(gait('charge',**CH),CH['T'],True,CH['v']),'kneel':(kneel,2.5,False,0),'roar':(roar,3.0,False,0),'fire':(fire,2.4,False,0),'hurt':(hurt,1.2,False,0)}
