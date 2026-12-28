# How the T. rex moves. Each function: time in seconds -> the whole pose.
from rig import *
import random
def moves(rig,TL=12):
    P=rig.P; I=np.eye(3); s=math.sin; pi2=2*math.pi; TOE={d:P['toe1.'+d] for d in 'LR'}
    def neckhead(rot,pitch=0.,yaw=0.,head=0.,hyaw=0.,roll=0.,jaw=0.,hr=0.):
        """the same for both halves: they are one neck until it opens"""
        for d in 'LR':
            for i in range(5): rot['neck%d.%s'%(i+1,d)]=rz(yaw/5)@rx(pitch/5)
            rot['head.'+d]=rz(hyaw)@rx(head)@ry(roll); rot['jaw.'+d]=rx(jaw)
    def tail(rot,up=0.,wave=lambda i:0.,roll=0.,cur=0.):
        for i in range(TL): rot['tail%d'%(i+1)]=rz(wave(i))@rx(up/TL+cur*(i/TL))
    def arms(rot,a=0.,b=0.,c=0.):
        for d in 'LR': rot['arm1.'+d]=rx(a); rot['arm2.'+d]=rx(b); rot['claw1.'+d]=rx(c); rot['claw2.'+d]=rx(-c*.6)
    def pose(rot,hip,hipR,feet,extra=None):
        fx={}; hT=P['hips']+A(*hip); 
        for d in 'LR': f=leg(P,d,hipR,hT,**feet[d]); f.pop('_gap'); fx.update(f)
        rot=dict(rot); rot['hips']=hipR; mov={'hips':A(*hip)}; mov.update(extra or {}); return rig.world(rot,mov,fx)
    def planted(d,**k): return {**dict(Q=TOE[d].copy(),foot=0.,meta=0.),**k}
    def stand(t,T=6.0,amp=1.):
        w=pi2*t/T; rot={}; b=s(2*w); neckhead(rot,pitch=1.5*b,yaw=7*s(w)*amp,head=-1.5*b+2*s(w+1)*amp,hyaw=6*s(w-.5)*amp,roll=1.5*s(w)*amp,jaw=3.5+1.2*s(2*w+.6)); tail(rot,up=1.5*s(2*w-.5),wave=lambda i:2.2*s(w-.28*i)*(.4+i/12)); arms(rot,3*b,-4*s(2*w-.4),8*s(2*w+1))
        for d in 'LR': rot['gun.'+d]=rz(4*s(w+.7))@rx(1.5*s(2*w))
        return pose(rot,(.035*s(w),0,-.05+.018*b),ry(.8*s(w))@rx(.5*b),{d:planted(d) for d in 'LR'})
    def gait(v,T,duty,lift,bob,sway,crouch,lean,push,yawp,headdown,tw,toeoff,drive=0.):
        L=v*T*duty
        def f(t):
            p=(t/T)%1.; rot={}; feet={}; w=pi2*p
            for d,o in(('L',0.),('R',.5)):
                q=(p+o)%1.; sg=1 if d=='L' else -1; B=TOE[d].copy(); B[0]-=sg*(.30 if v<4 else .42)
                y0=-.18
                if q<duty:
                    u=q/duty; y=y0-L/2+L*u; r=ez(u,.62,1.); fo=toeoff*r; me=-13+16*u+34*r; toe=0.; z=0.; dip=0; claw=-9*(1-ez(u,.0,.1))
                    Q=A(B[0],P['toe1.'+d][1]+y+.30,B[2]); feet[d]=dict(Q=Q,foot=fo,meta=me,toe=0.,claw=claw,spread=5*ez(u,0,.12)*(1-r))
                else:
                    u=(q-duty)/(1-duty); e=u*u*(3-2*u); y=y0+L/2-L*(e*.94+u*.06); z=lift*math.sin(math.pi*min(1,u*1.02))**1.0*(1-.25*u); fo=toeoff*(1-ez(u,0,.35))+26*math.sin(math.pi*ez(u,.1,.8))-10*ez(u,.55,.85)*(1-ez(u,.86,1)); me=37*(1-ez(u,.10,.55))+12*math.sin(math.pi*ez(u,0,.6))-13*ez(u,.45,1.)
                    toe=52*math.sin(math.pi*ez(u,.0,.72))-12*ez(u,.6,.85)*(1-ez(u,.86,1)); feet[d]=dict(Q=A(B[0],P['toe1.'+d][1]+y+.30,B[2]+z),foot=fo,meta=me,toe=toe,claw=30*math.sin(math.pi*ez(u,0,.75))-9*ez(u,.75,1),spread=-6*math.sin(math.pi*u))
            # weight: the hips drop just after each foot lands and swing over it
            ph=2*w; hz=-crouch-bob*math.cos(ph-.55)-bob*.35*math.cos(2*ph-1.4); hx=sway*math.sin(w-.10); ro=yawp*.55*math.sin(w-.10); ya=yawp*math.cos(w+.2)
            hipR=rz(ya)@ry(ro)@rx(lean+1.2*math.sin(ph-.2))
            neckhead(rot,pitch=headdown+3.0*math.sin(ph-1.0),yaw=-ya*1.25,head=-headdown-lean*.8-2.4*math.sin(ph-1.3),hyaw=-ya*.2,roll=-ro,jaw=4+2.2*math.sin(ph-1.8)+(9 if v>4 else 0))
            tail(rot,up=-lean*.6+2.5*math.sin(ph-1.4),wave=lambda i:-ya*.30+tw*math.sin(w-1.0-.33*i)*(.35+i/12)); arms(rot,-6+6*math.sin(ph-1.2),8+7*math.sin(ph-1.6),10*math.sin(ph))
            for d in 'LR': rot['gun.'+d]=rx(-lean+1.6*math.sin(ph-1.9))
            return pose(rot,(hx,push*math.sin(ph+.6),hz),hipR,feet)
        return f
    CR=dict(z=-1.72,y=.34,p=10.)
    def openup(t):
        """sit down, legs out under each half, split, ramp"""
        a=ez(t,.15,1.9); o=ez(t,2.35,4.3); r1=ez(t,3.3,4.7); r2=ez(t,3.9,5.3); l=ez(t,1.75,2.4); st=ez(t,1.7,2.5); rot={}; bounce=.035*math.exp(-3.2*max(0,t-1.8))*math.sin(9*max(0,t-1.8))*(t>1.8); pz=CR['z']*a-bounce; hipR=rx(CR['p']*a)
        neckhead(rot,pitch=-9*a,head=2*a-3*o,jaw=3.5*(1-a)+1.0); tail(rot,up=-13*a,wave=lambda i:1.6*s(t*1.1-.3*i)*(i/12),cur=1.4*a); arms(rot,16*a,-26*a,14*a)
        for d,g in(('L',1),('R',-1)): rot['half.'+d]=rz(g*34*o); rot['gun.'+d]=rx(-CR['p']*a-14*a); rot['strut1.'+d]=rx(-CR['p']*a)
        rot['dash']=rz(98*ez(t,3.0,4.2)); rot['ramp1']=rx(111.5*r1); rot['ramp2']=rx(-180*r2); feet={d:planted(d,meta=-50*a,splay=.12+.30*a,spread=6*a) for d in 'LR'}
        # the strut feet reach exactly to the ground
        W=pose(rot,(0,CR['y']*a,pz),hipR,feet); mv={}
        for d in 'LR': R,q=W['strut2.'+d]; mv['strut2.'+d]=A(0,0,-max(0.,q[2]-.30)*st)
        return pose(rot,(0,CR['y']*a,pz),hipR,feet,mv)
    def roar(t,T=3.6):
        a=ez(t,.0,.7)*(1-ez(t,2.7,3.6)); b=ez(t,.75,1.05)*(1-ez(t,2.35,2.75)); k=b*(1.1*s(t*57)+.8*s(t*83+1)); rot={}; neckhead(rot,pitch=-24*a+30*b+k*.4,yaw=9*b*s(t*2.6),head=12*a-26*b+k*.5,jaw=4+40*b+k*.6,roll=3*b*s(t*3)); tail(rot,up=-8*a+14*b,wave=lambda i:3.5*b*s(t*5-.4*i)*(i/12)); arms(rot,-22*b,18*b,26*b)
        return pose(rot,(0,.16*a-.42*b,-.10*a-.16*b+k*.004),rx(-5*a+11*b+k*.15),{d:planted(d,meta=-6*a+4*b,claw=-8*b) for d in 'LR'})
    def fire(t,T=2.4):
        a=ez(t,0,.35)*(1-ez(t,1.95,2.4)); on=t>.5 and t<1.8; k=(1 if on else 0)*abs(s(t*pi2*8)); rot={}; neckhead(rot,pitch=7*a+.5*k,head=-7*a,jaw=6); tail(rot,up=5*a+.8*k); arms(rot,-8*a,8*a)
        for d,g in(('L',1),('R',-1)): rot['gun.'+d]=rx(-2*a-1.2*k)@rz(-g*1.0*a); rot['barrel.'+d]=ry(g*-1*(720*ez(t,.25,2.2)))
        return pose(rot,(0,.06*a+.028*k,-.12*a),rx(3*a+.35*k),{d:planted(d) for d in 'LR'},{'barrel.'+d:A(0,.07*k,0) for d in 'LR'})
    def hurt(t,T=1.2):
        a=ez(t,0,.12)*(1-ez(t,.25,1.2)); rot={}; neckhead(rot,pitch=-14*a,yaw=-20*a,head=8*a,hyaw=-12*a,jaw=4+16*a,roll=9*a); tail(rot,wave=lambda i:4*a*(i/12)); arms(rot,14*a,-14*a); return pose(rot,(-.16*a,.10*a,-.14*a),ry(-6*a)@rx(-3*a),{d:planted(d) for d in 'LR'})
    walk=dict(v=2.1,T=2.0,duty=.62,lift=.60,bob=.070,sway=.15,crouch=.16,lean=1.5,push=.05,yawp=4.5,headdown=5,tw=3.0,toeoff=46)
    run=dict(v=6.4,T=1.0,duty=.46,lift=.85,bob=.085,sway=.07,crouch=.30,lean=7,push=.08,yawp=5.5,headdown=16,tw=3.6,toeoff=52)
    return {'stand':(stand,6.0,True,0),'walk':(gait(**walk),walk['T'],True,walk['v']),'run':(gait(**run),run['T'],True,run['v']),'open':(openup,5.6,False,0),'roar':(roar,3.6,False,0),'fire':(fire,2.4,False,0),'hurt':(hurt,1.2,False,0)}
