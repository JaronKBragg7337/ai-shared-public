# Every move, worked out on each person's own bones with plain numbers (no Blender): hands and feet are placed, the arms and legs follow.
# Space: metres, z up, the person looks along -y, their left is +x. P(left, forward, up) builds a point. Used by go.py.
import math,json,numpy as np
X,Y,Z=np.eye(3); nrm=lambda v:v/max(np.linalg.norm(v),1e-12)
def rot(ax,deg): a=math.radians(deg); x,y,z=nrm(np.asarray(ax,float)); c,s=math.cos(a),math.sin(a); C=1-c; return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
rx,ry,rz=(lambda d:rot(X,d)),(lambda d:rot(Y,d)),(lambda d:rot(Z,d))
def P(l,f,u): return np.array([l,-f,u],float)
sm=lambda t:(lambda t:t*t*(3-2*t))(max(0.,min(1.,t))); lerp=lambda a,b,t:a+(b-a)*t; s_=lambda t:math.sin(t*math.tau); c_=lambda t:math.cos(t*math.tau); step=lambda a,b,t:sm((t-a)/(b-a))
def between(a,b):
    a,b=nrm(a),nrm(b); v=np.cross(a,b); c=a@b
    if np.linalg.norm(v)<1e-8: return np.eye(3) if c>0 else rot(np.cross(a,X if abs(a[0])<.9 else Y),180)
    return rot(v,math.degrees(math.atan2(np.linalg.norm(v),c)))
def quat(R):
    t=np.trace(R)
    if t>0: s=math.sqrt(t+1)*2; q=[(R[2,1]-R[1,2])/s,(R[0,2]-R[2,0])/s,(R[1,0]-R[0,1])/s,s/4]
    else:
        i=int(np.argmax(np.diag(R))); j,k=(i+1)%3,(i+2)%3; s=math.sqrt(max(R[i,i]-R[j,j]-R[k,k]+1,1e-12))*2; q=[0,0,0,0]; q[i]=s/4; q[j]=(R[j,i]+R[i,j])/s; q[k]=(R[k,i]+R[i,k])/s; q[3]=(R[k,j]-R[j,k])/s
    return nrm(np.array(q))
def unquat(q): x,y,z,w=q; return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def slerp(A,B,t):
    a,b=quat(A),quat(B); d=a@b
    if d<0: b,d=-b,-d
    if d>.9995: return unquat(nrm(a+(b-a)*t))
    o=math.acos(d); return unquat((a*math.sin((1-t)*o)+b*math.sin(t*o))/math.sin(o))
def grip(fd,up): f=nrm(np.asarray(fd,float)); t=np.asarray(up,float); t=nrm(t-f*(t@f)); return np.stack([f,t,np.cross(f,t)],1)
def loopspline(ts,vs):
    """a smooth closed curve through (time 0..1, values)"""
    ts=np.array(ts,float); vs=np.array(vs,float).reshape(len(ts),-1); n=len(ts); h=np.r_[np.diff(ts),ts[0]+1-ts[-1]]; A=np.zeros((n,n)); B=np.zeros_like(vs)
    for i in range(n): a,b=h[i-1],h[i]; A[i,i-1]+=a; A[i,i]+=2*(a+b); A[i,(i+1)%n]+=b; B[i]=6*((vs[(i+1)%n]-vs[i])/b-(vs[i]-vs[i-1])/a)
    M=np.linalg.solve(A,B)
    def f(t):
        t=(t-ts[0])%1+ts[0]; i=int(np.searchsorted(ts,t,'right')-1); b=h[i]; x=t-ts[i]; y=b-x; j=(i+1)%n; return M[i]*y**3/(6*b)+M[j]*x**3/(6*b)+(vs[i]/b-M[i]*b/6)*y+(vs[j]/b-M[j]*b/6)*x
    return f
def path(ts,vs):
    """a smooth open curve through (time, values), standing still at both ends, no overshoot"""
    ts=np.array(ts,float); vs=np.array(vs,float).reshape(len(ts),-1); d=np.diff(vs,axis=0)/np.diff(ts)[:,None]; m=np.zeros_like(vs)
    for i in range(1,len(ts)-1): m[i]=np.where(d[i-1]*d[i]>0,2*d[i-1]*d[i]/np.where(np.abs(d[i-1]+d[i])<1e-9,1,d[i-1]+d[i]),0)
    def f(t):
        t=min(max(t,ts[0]),ts[-1]); i=min(int(np.searchsorted(ts,t,'right')-1),len(ts)-2); h=ts[i+1]-ts[i]; u=(t-ts[i])/h; return (2*u**3-3*u*u+1)*vs[i]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*vs[i+1]+(u**3-u*u)*h*m[i+1]
    return f
FING=('index','middle','ring','pinky')
class Rig:
    def __init__(s,npz,k=1.):
        J=s.J=json.loads(str(npz['info'])); b0=J['bones']; R0=npz['rest'].copy(); R0[:,:3,3]*=k; g=J['ground']*k; R0[:,2,3]-=g; at={b:R0[i] for i,b in enumerate(b0)}; H0={b:at[b][:3,3] for b in b0}; par0=dict(zip(b0,J['par'])); s.k=k; s.g=g
        for q in 'lr':          # fingers: one knuckle hinge, one middle hinge, one thumb for each hand
            kn=[H0['%s_01_%s'%(f,q)] for f in FING]; md=[H0['%s_02_%s'%(f,q)] for f in FING]; ax=nrm(kn[0]-kn[3]); y=nrm(np.mean(md,0)-np.mean(kn,0))
            for n,o in(('grip_',np.mean(kn,0)),('grip2_',np.mean(md,0))): z=nrm(np.cross(ax,y)); M=np.eye(4); M[:3,:3]=np.stack([ax,np.cross(z,ax),z],1); M[:3,3]=o; at[n+q]=M
            at['thumb_'+q]=at['thumb_01_'+q].copy()
        s.names=[b for b in b0 if b.split('_')[0] not in FING+('thumb',)]; i=s.names.index('hand_l')
        for q in 'lr': i=s.names.index('hand_'+q)+1; s.names[i:i]=['grip_'+q,'grip2_'+q,'thumb_'+q]
        s.par={b:par0.get(b,'') for b in s.names}; [s.par.update({'grip_'+q:'hand_'+q,'grip2_'+q:'grip_'+q,'thumb_'+q:'hand_'+q}) for q in 'lr']
        order=[]; 
        def go(p): [(order.append(b),go(b)) for b in s.names if s.par[b]==p]
        go(''); s.names=order; s.ix={b:i for i,b in enumerate(order)}; s.rest=np.array([at[b] for b in order]); s.H={b:s.rest[i][:3,3].copy() for b,i in s.ix.items()}; s.kids={b:[i for c,i in s.ix.items() if s.under(c,b)] for b in order}; H=s.H
        s.remap={b:('grip_' if '_01_' in b else 'grip2_')+b[-1] if b.split('_')[0] in FING else 'thumb_'+b[-1] if b.startswith('thumb') else b for b in b0}
        s.L1=np.linalg.norm(H['calf_l']-H['thigh_l']); s.L2=np.linalg.norm(H['foot_l']-H['calf_l']); s.LEG=s.L1+s.L2; s.VAB=H['ball_l']-H['foot_l']; s.VAB[0]=0; s.BZ=H['ball_l'][2]; s.LF=.17*s.LEG/.86; s.HIPX,s.HIPZ=H['thigh_l'][0],H['thigh_l'][2]; s.f=s.HIPZ/.93; s.A1=np.linalg.norm(H['lowerarm_l']-H['upperarm_l']); s.A2=np.linalg.norm(H['hand_l']-H['lowerarm_l']); s.ARM=s.A1+s.A2; s.SHZ=H['upperarm_l'][2]; s.SHX=H['upperarm_l'][0]; s.fr={}; s.hinge={}; s.foot0={}
        for q in 'lr':
            kn=np.mean([H0['%s_01_%s'%(f,q)] for f in FING],0); w=H['hand_'+q]; fd=nrm(kn-w); t=H0['index_01_'+q]-H0['pinky_01_'+q]; t=nrm(t-fd*(t@fd)); sg=1 if q=='l' else -1; n=-nrm(np.cross(H0['index_01_'+q]-w,H0['pinky_01_'+q]-w))*sg; n=nrm(n-fd*(n@fd)-t*(n@t)); s.fr[q]=(np.stack([fd,t,n],1),np.linalg.norm(kn-w)); u,l=H['lowerarm_'+q]-H['upperarm_'+q],H['hand_'+q]-H['lowerarm_'+q]; h=np.cross(u,l); s.hinge[q]=nrm(h) if np.linalg.norm(h)>.004*np.linalg.norm(u)*np.linalg.norm(l) else None
            d=H['ball_'+q]-H['foot_'+q]; s.foot0[q]=rz(-math.degrees(math.atan2(d[0],-d[1])))          # turns the resting foot straight ahead
        s.thumb={q:nrm(H0['thumb_03_'+q]-H0['thumb_01_'+q]) for q in 'lr'}; s.H0=H0; s.reset()
    def under(s,c,b):
        while c:
            if c==b: return True
            c=s.par[c]
        return False
    mem={}
    def reset(s): s.M=s.rest.copy()
    def pos(s,b): return s.M[s.ix[b]][:3,3].copy()
    def dr(s,b): return s.M[s.ix[b]][:3,:3]@s.rest[s.ix[b]][:3,:3].T          # how far a bone has turned since the resting pose
    def spin(s,b,R):
        """turn a bone and everything on it about its own joint"""
        i=s.kids[b]; c=s.M[s.ix[b]][:3,3].copy(); m=s.M[i]; m[:,:3,:3]=R@m[:,:3,:3]; m[:,:3,3]=(m[:,:3,3]-c)@R.T+c; s.M[i]=m
    def turn(s,b,ax,deg):
        if abs(deg)>1e-7: s.spin(b,rot(ax,deg))
    def point(s,b,child,d): s.spin(b,between(s.pos(child)-s.pos(b),d))
    def face(s,b,R): s.spin(b,<email>(b).T)          # R = turn from the resting pose
    def twist(s,b,child,local,want,k=1.,lim=180):
        ax=nrm(s.pos(child)-s.pos(b)); cur=s.dr(b)@local; cur=cur-ax*(cur@ax); w=np.asarray(want,float); w=w-ax*(w@ax)
        if np.linalg.norm(cur)<1e-5 or np.linalg.norm(w)<1e-5: return
        cur,w=nrm(cur),nrm(w); a=s.same(b,math.degrees(math.atan2(<email>(cur,w),cur@w))); s.turn(b,ax,max(-lim,min(lim,a*k)))
    def same(s,key,a): a=a+360*round((s.mem.get(key,0)-a)/360) if key in s.mem else a; s.mem[key]=a; return a
    # ---- one whole pose
    def pose(s,k):
        s.reset(); H=s.H; off=k.get('pel',(0,0,0)); B=k['B'] if 'B' in k else rz(k.get('pyaw',0))@rx(k.get('ppitch',0))@ry(k.get('proll',0)); c=H['pelvis']; i=s.kids['pelvis']; m=s.M[i]; m[:,:3,:3]=B@m[:,:3,:3]; m[:,:3,3]=(m[:,:3,3]-c)@B.T+c+P(*off); s.M[i]=m; bx,by,bz=B@X,B@Y,B@Z
        lean,tw,sd=k.get('lean',0),k.get('twist',0),k.get('side',0)          # forward, shoulders to their left, tipping to their right
        for b,a,t in(('spine_01',.42,.15),('spine_02',.33,.40),('spine_03',.25,.45)): s.turn(b,bx,lean*a); s.turn(b,bz,tw*t); s.turn(b,by,sd*a)
        hp,hy=k.get('head',(0,0)); tot=(lean+k.get('ppitch',0)) if 'B' not in k else lean*k.get('hk',0); ty=(tw+k.get('pyaw',0)) if 'B' not in k else tw*k.get('hk',0); s.turn('neck_01',bx,-tot*.35+hp*.4); s.turn('head',bx,-tot*.35+hp*.6); s.turn('neck_01',bz,(hy-ty*.8)*.35); s.turn('head',bz,(hy-ty*.8)*.65); s.turn('head',by,k.get('tip',0)-sd*.5)
        for q in 'lr': s.arm(q,k.get('arm'+q.upper()) or arm(),B); s.leg(q,k['leg'+q.upper()],B)
        return s.M
    def arm(s,q,a,B):
        sx=1 if q=='l' else -1; U,L,Hn='upperarm_'+q,'lowerarm_'+q,'hand_'+q; F0,kd=s.fr[q]
        if 'at' in a or 'wrist' in a:
            fd=nrm(np.asarray(a['fd'],float)); t=nrm(np.asarray(a['up'],float)); fd=nrm(fd-t*(fd@t)) if 'at' in a else fd; t=nrm(t-fd*(t@fd)); n=np.cross(fd,t)*sx*np.sign(np.linalg.det(F0)*sx); R=np.stack([fd,t,n],1)@F0.T; W=np.asarray(a['at'],float)-fd*(kd*.86)-n*.026 if 'at' in a else np.asarray(a['wrist'],float)
            C='clavicle_'+q; S=s.pos(U); d=W-S; up=d@(B@Z); out=d@(B@X)*sx; r=np.linalg.norm(d); lift=a.get('shrug',max(0,min(30,34*(up/max(r,.05)-.25)))) if r>.05 else 0; far=max(0,min(16,(r/s.ARM-.86)*90)); s.turn(C,B@Y,-sx*lift); s.turn(C,B@Z,-sx*far*max(0,-(nrm(d)@(B@Y))))
            S=s.pos(U); d=W-S; r=np.linalg.norm(d); r_=min(r,s.ARM*.995); d=nrm(d); aa=(s.A1**2-s.A2**2+r_*r_)/(2*r_); h=math.sqrt(max(s.A1**2-aa*aa,0)); e=np.asarray(a.get('pole',<email>([sx*.55,.45,-.75])),float); e=nrm(e-d*(e@d)); E=S+d*aa+e*h; W=S+d*r_; s.point(U,L,E-S); s.elbow(q,E-S,W-E); s.point(L,Hn,W-E)
            hR=R; cur=s.dr(L); rel=hR@cur.T; ax=nrm(W-E); t0=F0[:,1]; v=cur@t0; v=v-ax*(v@ax); w=hR@t0; w=w-ax*(w@ax)
            if np.linalg.norm(v)>.05 and np.linalg.norm(w)>.05: an=s.same(L,math.degrees(math.atan2(<email>(nrm(v),nrm(w)),nrm(v)@nrm(w)))); s.turn(L,ax,max(-95,min(95,an*.62)))
            s.face(Hn,hR)
        else:
            if 'pts' in a:
                el,wr,ha=a['pts']; sh=s.H[U]; du=P(sx*el[0],el[1],el[2])-sh; dl=P(sx*wr[0],wr[1],wr[2])-P(sx*el[0],el[1],el[2]); dh=P(sx*ha[0],ha[1],ha[2])-P(sx*wr[0],wr[1],wr[2]) if ha else dl
            else:
                o,w,e=[math.radians(a[x]) for x in('out','sw','el')]; du=np.array([sx*math.sin(o),-math.sin(w)*math.cos(o),-math.cos(w)*math.cos(o)]); dl=np.array([sx*(math.sin(o)-math.sin(math.radians(a['inn']))),-math.sin(w+e),-math.cos(w+e)]); dh=dl
                if a.get('body'): du,dl,dh=B@du,B@dl,B@dh
            s.point(U,L,du); s.elbow(q,du,dl); s.point(L,Hn,dl); s.spin(Hn,between(s.dr(Hn)@F0[:,0],dh)); pl=a.get('palm') or (-sx,.25,0); want=np.array([pl[0],-pl[1],pl[2]],float); ax=nrm(dh); cur=s.dr(Hn)@F0[:,2]; cur=cur-ax*(cur@ax); w=want-ax*(want@ax)
            if np.linalg.norm(cur)>1e-4 and np.linalg.norm(w)>1e-4: an=s.same(Hn,math.degrees(math.atan2(<email>(nrm(cur),nrm(w)),nrm(cur)@nrm(w)))); s.turn(L,nrm(dl),max(-80,min(80,an*.6))); s.turn(Hn,ax,an-max(-80,min(80,an*.6)))
        s.fist(q,a.get('curl',30),a.get('thumb'))
    def elbow(s,q,u,l):
        h=np.cross(u,l)
        if s.hinge[q] is not None and np.linalg.norm(h)>.10*np.linalg.norm(u)*np.linalg.norm(l): s.twist('upperarm_'+q,'lowerarm_'+q,s.hinge[q],h,.55,60)
    def fist(s,q,c,th=None):
        """0 = flat hand, 30 = relaxed, 70 = closed round a bar"""
        F0,_=s.fr[q]; R=s.dr('hand_'+q)@F0; t,n,fd=R[:,1],R[:,2],R[:,0]; ax=nrm(np.cross(fd,n)); s.turn('grip_'+q,ax,c*.88); s.turn('grip2_'+q,ax,c*1.25); T='thumb_'+q; td=nrm(s.dr(T)@s.thumb[q]); want=nrm(n*.95+fd*.75-t*.38); a=max(-.15,min(1.,(c-26)/46 if th is None else th/74))
        if a>0: s.spin(T,between(td,nrm(td*(1-a)+want*a)))
    def leg(s,q,g,B):
        sx=1 if q=='l' else -1; T,C,F,A='thigh_'+q,'calf_'+q,'foot_'+q,'ball_'+q; hip=s.pos(T); a=np.asarray(g['ank'],float); d=a-hip; r=min(np.linalg.norm(d),s.LEG*.9985); d=nrm(d); aa=(s.L1**2-s.L2**2+r*r)/(2*r); h=math.sqrt(max(s.L1**2-aa*aa,0)); kd=np.array([sx*g['auto'],d[2],-d[1]]) if 'auto' in g else np.asarray(g['pole'],float) if 'pole' in g else rz(g.get('yaw',0)+math.degrees(math.atan2(B[1,0],B[0,0]))*.5)@np.array([sx*g.get('kout',.06),-1,0]); kd=nrm(kd-d*(kd@d)); K_=hip+d*aa+kd*h; k0=s.H[C]-s.H[T]; s.point(T,C,K_-hip); s.twist(T,C,np.cross(X,nrm(k0)),kd,.85,80); s.point(C,F,hip+d*r-K_); fR=(g['R'] if 'R' in g else rz(g.get('yaw',0))@rx(g.get('pitch',0))); s.twist(C,F,-Y,(kd+fR@-Y)*1.,.8,80); s.face(F,<email>0[q]); s.face(A,(g['toe'] if 'toe' in g else (rz(g.get('yaw',0)) if g.get('pitch',0)>0 else fR))@s.foot0[q])
    def foot(s,q,fwd,lift=0.,pitch=0.,x=.09,yaw=0.,**k):
        """where the ankle goes for a foot whose ball is `fwd` ahead of the hips and `lift` over the ground; pitch > 0 lifts the heel"""
        sx=1 if q=='l' else -1; ball=np.array([sx*x,-fwd,s.BZ+lift]); return dict(ank=ball-rz(sx*yaw)@(rx(pitch)@s.VAB),pitch=pitch,yaw=sx*yaw,**k)
    def drop(s,k,straight=.990):
        """lower the hips until both ankles can be reached with the knee still a little bent"""
        off=list(k.get('pel',(0,0,0))); B=rz(k.get('pyaw',0))@rx(k.get('ppitch',0))@ry(k.get('proll',0)); c=s.H['pelvis']
        for _ in range(3):
            for q in 'lr':
                hip=P(*off)+c+B@(s.H['thigh_'+q]-c); A=k['leg'+q.upper()]['ank']; hz=math.hypot(A[0]-hip[0],A[1]-hip[1]); need=math.sqrt(max((s.LEG*k.get('straight',straight))**2-hz*hz,.01))+A[2]
                if hip[2]>need: off[2]-=hip[2]-need
        k['pel']=tuple(off); return k
def arm(sw=0.,out=7.,el=10.,inn=6.,palm=None,curl=38.,**k): return dict(sw=sw,out=out,el=el,inn=inn,palm=palm,curl=curl,**k)
def pts(e,w,h=None,palm=None,curl=22.): return dict(pts=(e,w,h),palm=palm,curl=curl)
def moves(s):
    """name -> (pictures, seconds, loops, pose at t)"""
    f=s.f; HZ=s.HIPZ; H=s.H; C={}; SZ=s.SHZ; ch=s.J['chest']; lk=s.LEG/.86          # ch: how far the chest, belly and seat stick out on this body
    def stand(**o): k=dict(pel=(0,0,-.012),legL=s.foot('l',.035*0+s_foot,x=.105,yaw=8),legR=s.foot('r',s_foot,x=.105,yaw=8),armL=arm(),armR=arm()); k.update(o); return s.drop(k)
    s_foot=-(H['ball_l'][1]-H['thigh_l'][1])          # the balls of the feet where the bones have them
    def herm(a,b,ma,mb,t): t2,t3=t*t,t*t*t; return (2*t3-3*t2+1)*a+(t3-2*t2+t)*ma+(-2*t3+3*t2)*b+(t3-t2)*mb
    def gait(p,S,D=.62,strike=14.,off=42.,clr=.055,track=.085,drop=.03,bob=.014,sway=.02,pyaw=4.5,lean=2.,swing=20.,elbow=12.,arms=None,c=.115,twist=6.,armout=8.,ppk=.4,hp=0):
        f0=c+S*D/2; k={}; LF=s.LF
        for q,o in(('l',0.),('r',.5)):
            u=(p+o)%1.
            if u<D:
                us=u/D; th=-strike*(1-us/.12) if us<.12 else 0. if us<.58 else off*sm((us-.58)/.42); ff=f0-S*u; lift=0.
                if th<0: ff-=LF*(1-math.cos(math.radians(-th))); lift=LF*math.sin(math.radians(-th))
            else: v=(u-D)/(1-D); m=-S*(1-D); ff=herm(f0-S*D,f0-LF*(1-math.cos(math.radians(strike))),m,m,v); lift=LF*math.sin(math.radians(strike))*v**3+clr*math.sin(math.pi*v)**1.1; th=lerp(off,-strike,sm(v/.8))
            k['leg'+q.upper()]=s.foot(q,ff,lift,th,track)
        a=math.tau*(p-D/2); k['pel']=(sway*math.cos(a),0.,-drop+bob*math.cos(2*a)); k['pyaw']=-pyaw*c_(p); k['proll']=-1.6*math.cos(a); k['lean']=lean; k['ppitch']=lean*ppk; k['twist']=(twist+pyaw)*c_(p); k['head']=(hp,0)
        if arms: k['armL'],k['armR']=arms(p,k)
        else: w=c_(p); k['armL']=arm(sw=-swing*w+3,el=elbow+max(0.,-w)*elbow*.9,out=armout,inn=7); k['armR']=arm(sw=swing*w+3,el=elbow+max(0.,w)*elbow*.9,out=armout,inn=7)
        return s.drop(k)
    def idle(t): u=s_(t); return stand(pel=(.016*u,0,-.012+.0015*s_(t*2)),proll=-1.2*u,side=-1.2*u,twist=1.5*s_(t+.1),lean=1.+.8*s_(t*2),head=(1.5*s_(t*2+.2),7*s_(t+.05)),armL=arm(sw=3+1.0*s_(t*2),out=9,el=14),armR=arm(sw=1+1.*s_(t*2+.1),out=9,el=18))
    C['stand']=(12,4.2,1,idle); C['walk']=(16,1.10,1,lambda t:gait(t,1.16,swing=19,elbow=13))
    # ---- running: 2.6 m a loop, a quarter of the loop on each foot, both feet in the air between
    D=.27; S=2.6; fa=.40*S*D+.04; key=[(0.,fa,.004,-3.),(D*.5,fa-S*D*.5,0.,0.),(D*.8,fa-S*D*.8,0.,20.),(D,fa-S*D,.006,48.),(.36,-.50*lk,.115,88.),(.46,-.44*lk,.285,108.),(.56,-.16*lk,.36,86.),(.68,.20*lk,.315,40.),(.80,.46*lk,.20,8.),(.91,.43*lk,.075,-8.),]; sp=loopspline([a[0] for a in key],[a[1:] for a in key])
    def run(p):
        k={}
        for q,o in(('l',0.),('r',.5)):
            u=(p+o)%1.; ff,l,th=sp(u)
            if u<=D: ff=fa-S*u; l=max(0.,l*(1 if u>D*.9 or u<D*.1 else 0)); th=th if u>D*.45 else min(0,th)
            k['leg'+q.upper()]=s.foot(q,ff,max(0,l),th,.062,yaw=3,kout=.10)
        a=math.tau*(p-D/2); w=c_(p-.03); k['pel']=(.010*math.cos(a),0,-.062*lk-.034*math.cos(2*a)); k['pyaw']=-9*w; k['proll']=-3*math.cos(a); k['ppitch']=9; k['lean']=10+2*math.cos(2*a); k['twist']=24*w; k['head']=(3,0)
        def A(q,w): return arm(sw=-14+44*w if w>0 else -14+52*w,out=15,el=86+16*w,inn=22 if w>0 else 6,palm=((-1 if q=='l' else 1),0,.15),curl=52)
        k['armL'],k['armR']=A('l',-w),A('r',w); return k
    C['run']=(16,.55,1,run)
    Dj,Sj=.40,1.9; fj=.46*Sj*Dj+.02; kj=[(0.,fj,.006,-8.),(Dj*.5,fj-Sj*Dj*.5,0.,0.),(Dj*.8,fj-Sj*Dj*.8,0.,18.),(Dj,fj-Sj*Dj,.005,44.),(.50,-.42*lk,.085,72.),(.60,-.30*lk,.185,78.),(.70,-.02*lk,.215,50.),(.80,.24*lk,.165,16.),(.92,.40*lk,.055,-8.)]; sj=loopspline([a[0] for a in kj],[a[1:] for a in kj])
    def jog(p):
        k={}
        for q,o in(('l',0.),('r',.5)):
            u=(p+o)%1.; ff,l,th=sj(u)
            if u<=Dj: ff=fj-Sj*u; l=max(0.,l*(1 if u>Dj*.9 or u<Dj*.1 else 0)); th=th if u>Dj*.45 else min(0,th)
            k['leg'+q.upper()]=s.foot(q,ff,max(0,l),th,.072,yaw=5,kout=.08)
        a=math.tau*(p-Dj/2); w=c_(p-.03); k['pel']=(.012*math.cos(a),0,-.050*lk-.024*math.cos(2*a)); k['pyaw']=-7*w; k['proll']=-2.5*math.cos(a); k['ppitch']=5; k['lean']=6+1.5*math.cos(2*a); k['twist']=17*w; k['head']=(2,0)
        def A(q,w): return arm(sw=-10+32*w if w>0 else -10+36*w,out=13,el=64+14*w,inn=18 if w>0 else 7,palm=((-1 if q=='l' else 1),0,.1),curl=48)
        k['armL'],k['armR']=A('l',-w),A('r',w); return s.drop(k,.994)
    C['jog']=(16,.73,1,jog)
    # ---- a heavy pack: bent forward, thumbs in the straps
    def straps(p,k):
        r=[]
        for q,sx in(('l',1),('r',-1)): b=rz(k['pyaw'])@rx(k['ppitch']+k['lean']*.8); c0=H['pelvis']+P(*k['pel']); at=c0+b@(P(sx*.125*f,ch['chest']+.030,SZ-.125*f)-H['pelvis']); r.append(dict(at=at,fd=b@nrm(np.array([-sx*.55,-.15,.75])),up=<email>([-sx*.8,-.1,-.5]),pole=np.array([sx*.75,.25,-.8]),curl=50,shrug=2))
        return r
    C['carry']=(16,1.15,1,lambda t:gait(t,1.0,D=.66,strike=8,off=34,clr=.04,drop=.050,bob=.010,sway=.034,pyaw=4,lean=21,twist=1.5,ppk=.42,arms=straps,track=.10,hp=6))
    # ---- up a straight ladder 0.28 in front: rungs every 0.3, each hand and foot takes every second one; rungs sit at 0.3 k - 0.6 t
    def climb(t):
        k=dict(pel=(.022*s_(t+.04),-.115,-.085+.010*s_(t*2+.1)),ppitch=2,lean=13,twist=-5*s_(t+.05),side=3*s_(t+.05),head=(-20,4*s_(t)),pyaw=2*s_(t))
        def limb(p,z1,sw,hold,air):
            """hold: height falls with the ladder; sw = share of the loop spent moving to the next rung but one"""
            p%=1.
            if p>=sw: return z1-.6*p,0.
            v=p/sw; a,b=z1-.6-.6*0-.0,z1-.6*sw; z=herm(z1-.6,b,-.6*sw,-.6*sw,v); return z+air*math.sin(math.pi*v)**1.2,math.sin(math.pi*v)
        for q,sx,o in(('l',1,0.),('r',-1,.5)):
            z,m=limb(t-o,.6 if o==0 else .6,.34,0,.045); z=z; bl=np.array([sx*.105,-(.28+.012-.13*m),z+.012+s.BZ-.0]); pit=lerp(4,24,m); k['leg'+q.upper()]=dict(ank=bl-rx(pit)@s.VAB,pitch=pit,yaw=sx*10,kout=.26)
            z,m=limb(t-o-.5-.04,2.1+(.0 if o==0 else 0)-.024,.32,0,.05); z=z+0; k['arm'+q.upper()]=dict(at=np.array([sx*.135,-(.285-.075*m),z]),fd=nrm(np.array([-sx*.08,-.45,.85-.1*m])),up=np.array([-sx,0,0]),pole=np.array([sx*.75,.25,-.75]),curl=lerp(74,20,m))
        return k
    C['climb']=(16,1.2,1,climb)
    # ---- sitting: hips .34 behind the origin, .56 up, as in the other games
    SB,SEAT=.34-H['pelvis'][1],.56-(H['pelvis'][2]-HZ)
    def sit(t,arms=True):
        a=sm(t); dn=sm((t-.08)/.92); ln=38*math.sin(math.pi*min(1.,t/.92))**1.3-3*sm((t-.8)/.2); hz=lerp(HZ-.012,SEAT,dn); w=.10*math.sin(math.pi*t); k=dict(pel=(0,-SB*a,hz-HZ),ppitch=ln*.45-6*a,lean=ln*.55+2*a,head=(2*a,0),legL=s.foot('l',lerp(s_foot,.17,a),x=.105+.03*a,yaw=8),legR=s.foot('r',lerp(s_foot,.17,a),x=.105+.03*a,yaw=8))
        for q in 'lr': k['arm'+q.upper()]=pts((.25+.01*a,lerp(0,.05,a)+w,lerp(1.12*f,HZ+.30,a)),(.19-.03*a,lerp(.03,.27,a)+w*1.5,lerp(.88*f,HZ+.125,a)),(.18-.04*a,lerp(.05,.36,a)+w*1.5,lerp(.79*f,HZ+.11,a)),palm=(-(1-a)*(1 if q=='l' else -1),.25*(1-a),-a),curl=26-6*a)
        return s.drop(k,.999)
    C['sit']=(12,1.7,0,sit)
    def drive(t):
        k=sit(1.); k['pel']=(0,k['pel'][1],k['pel'][2]-.04); hips=H['pelvis']+P(*k['pel']); a,b=.012*s_(t),.012*s_(t+.35); y=-SB; k['lean']=5+1.2*s_(t); k['ppitch']=-3; k['head']=(-2+2*s_(t*2),10*s_(t)); 
        for q,sx,m in(('l',1,a),('r',-1,b)): k['arm'+q.upper()]=dict(at=hips+P(sx*.34,.36+m,.40),fd=nrm(np.array([-sx*.18,-1,-.12])),up=np.array([0,-.10,1]),pole=np.array([sx*.55,.25,-.9]),curl=72)
        k['legL'],k['legR']=s.foot('l',.20,x=.15,yaw=10),s.foot('r',.23,x=.15,yaw=10); return k
    C['drive']=(12,5.0,1,drive)
    # ---- lying in the bunk: origin on the mattress under the hips, head towards their back
    BK=ch['seat']-.022; LY=rx(-90); toes=lambda yaw,p=0:rz(yaw)@rx(-62+p)
    def lie(t):
        b=s_(t); z=BK; nk=SZ-H['pelvis'][2]; k=dict(B=LY,pel=tuple(np.array([0,0,z])-H['pelvis'])[:1]+(H['pelvis'][1]-0.,z-H['pelvis'][2]),lean=6+1.3*b,head=(9+.6*b,14),hk=0,twist=0)
        hz=z-.0; k['legL']=dict(ank=np.array([.155,-s.LEG*.985,.085]),R=toes(16),toe=toes(16),pole=np.array([.35,0,1])); k['legR']=dict(ank=np.array([-.17,-s.LEG*.70,.075]),R=toes(-32,-14),toe=toes(-32,-14),pole=np.array([-.62,0,.8]))
        hd=H['head'][2]-H['pelvis'][2]; k['armR']=dict(wrist=np.array([-.100,hd+.105,.052]),fd=nrm(np.array([.95,.30,.0])),up=np.array([-.25,.95,.1]),pole=np.array([-1,.25,-.12]),curl=12,shrug=16)
        k['armL']=dict(at=np.array([-.02,(SZ-H['pelvis'][2])*.42,z+ch['belly']+.040+.007*b]),fd=nrm(np.array([-1,.16,-.10])),up=np.array([.1,1,0]),pole=np.array([1,-.1,-.15]),curl=16); return k
    C['sleep']=(8,5.0,1,lie)
    # ---- waking up: sits up, swings the legs out to their right, stretches, feet on the floor half a metre down
    L0=lie(0); hd=H['head'][2]-H['pelvis'][2]; Bz=.100; B0,B1,B2,B3=LY,rz(-34)@rx(-74),rz(-86)@rx(-42)@ry(-14),rz(-90)@rx(24); hips=path([0,.28,.48,.62,1],[(0,0,BK),(-.05,.03,BK+.008),(-.25,.01,Bz+.005),(-.335,0,Bz+.006),(-.345,0,Bz)]); lnw=path([0,.12,.24,.42,.56,.70,.88,1],[7,24,56,78,52,2,6,12]); hdw=path([0,.12,.24,.42,.56,.70,.88,1],[9,14,30,40,24,-20,-10,-4])          # under the upper bunk they duck: it hangs .72 above the mattress at the edge, .80 further in
    ankL=path([0,.24,.44,.62,1],[(.155,-s.LEG*.985,.085),(.08,-s.LEG*.86,.11),(-.40,-.54,.02),(-.72,-.13,-.36),(-.75,-.115,-.5+H['foot_l'][2])]); ankR=path([0,.24,.44,.60,1],[(-.17,-s.LEG*.70,.075),(-.17,-s.LEG*.74,.12),(-.62,-.30,-.12),(-.77,.10,-.5+H['foot_l'][2]),(-.77,.115,-.5+H['foot_l'][2])])
    def wake(t):
        a,b,c=step(.04,.30,t),step(.24,.50,t),step(.46,.68,t); B=slerp(slerp(slerp(B0,B1,a),B2,b),B3,c); h=hips(t); st=step(.58,.74,t)*(1-step(.86,1.,t)); k=dict(B=B,hk=.10+.45*c,pel=(h[0],-(h[1]-H['pelvis'][1]),h[2]-H['pelvis'][2]),lean=lnw(t)[0],head=(hdw(t)[0],14*(1-a)),side=5*st*math.sin((t-.56)*18))
        g=step(.24,.60,t); Rl=slerp(slerp(toes(16),rz(-45)@rx(-30),step(.1,.42,t)),rz(-90+6),g); Rr=slerp(slerp(toes(-32,-14),rz(-60)@rx(-20),step(.1,.42,t)),rz(-90-8),g); pl=lambda a0:slerp(np.eye(3),rz(-90),g)@nrm(np.array([a0*(1-g),-g,1-.75*g])); k['legL']=dict(ank=ankL(t),R=Rl,toe=Rl,pole=pl(.3)); k['legR']=dict(ank=ankR(t),R=Rr,toe=Rr,pole=pl(-.5))
        O=P(*k['pel'])+H['pelvis']; rel=lambda l,fw,u:O+B@P(l,fw,u); nz=SZ-H['pelvis'][2]; lap=step(.86,1.,t)
        def go(q,sx,w0,f0,u0):          # where they start, pushing up from the mattress, high over the head, on the knees
            push=O*0+np.array([h[0]+(rz(-90*b)@np.array([sx*.27,.13,0]))[0],h[1]+(rz(-90*b)@np.array([sx*.27,.13,0]))[1],.075]); hi=rel(sx*.30,-.04,nz+s.ARM*.86); mid=rel(sx*.36,.22,nz*.9); knee=O+rz(-90)@P(sx*.12,s.L1*.70,.105); a1,a2,a3=step(.0,.30,t),step(.48,.76,t),step(.80,1.,t)
            mid=rel(sx*.20,.36,nz*.80); w=lerp(np.array(w0,float),push,a1)<email>([sx*.08,-.30 if sx<0 else -.12,.0])*math.sin(math.pi*a1); q1,q2=step(.46,.63,t),step(.58,.78,t); w=lerp(lerp(w,mid,q1),hi,q2); w=lerp(w,knee,a3)+(rel(sx*.16,.34,nz*.8)-w)*.55*math.sin(math.pi*a3); fr=slerp(slerp(slerp(grip(f0,u0),grip(rz(-90*b)@np.array([sx*.5,.6,-.25]),rz(-90*b)@np.array([-sx*.8,.45,0])),a1),grip(<email>([-sx*.45,.05,1.]),<email>([-sx*.2,.9,.1])),a2),grip(rz(-90)@P(-sx*.15,1,-.25),rz(-90)@np.array([-sx,0,.1])),a3); fd,up=fr[:,0],fr[:,1]; po=nrm(lerp(lerp(lerp(lerp(<email>([sx,.2,.0]),<email>([sx*.9,.45,.0]),a1),<email>([sx*.7,.1,-.7]),q1),<email>([sx,-.35,-.05]),q2),rz(-90)@np.array([sx*.7,.4,-.6]),a3)); return dict(wrist=w,fd=fd,up=up,pole=po,curl=lerp(lerp(14,56,a2),22,a3))
        k['armL']=go('l',1,L0L,(-1,.16,-.1),(.1,1,0)); k['armR']=go('r',-1,L0['armR']['wrist'],L0['armR']['fd'],L0['armR']['up']); return k
    s.mem={}; s.pose(L0); L0L=s.pos('hand_l'); C['wake']=(32,1.6,0,wake)
    # ---- a crowbar at a door or crate: its tip .62 ahead, 1 m up; the right hand is .07 from its end
    TIP=P(.16,.62,1.0)
    def heave(t): return step(.04,.40,t)*(1-step(.74,.97,t))+.10*math.sin(max(0,min(1,(t-.36)/.36))*math.pi*3)*math.sin(max(0,min(1,(t-.36)/.36))*math.pi)
    def bar(u): return nrm(lerp(P(-.44,-.20,.44),P(-.52,-.27,-.17),u))
    def pry(t):
        u=heave(t); d=bar(u); R_,L_=TIP+d*.66,TIP+d*.38; k=dict(pel=(-.07-.04*u,-.17+.07*u,-.07-.13*u),ppitch=7+7*u,lean=7+19*u,side=5*u,pyaw=-6,twist=-4+10*u,head=(4,14),legL=s.foot('l',.16,x=.14,yaw=8,kout=.25),legR=s.foot('r',-.40,0,lerp(14,30,u),x=.17,yaw=24))
        k['armR']=dict(at=R_,fd=nrm(np.array([.25,-.75,-.55])),up=-d,pole=nrm(np.array([-.85,.45,.05+.35*u])),curl=74); k['armL']=dict(at=L_,fd=nrm(np.array([-.35,-.80,-.10+.2*u])),up=-d,pole=np.array([.85,.35,-.45]),curl=74); return s.drop(k)
    C['pry']=(16,1.4,1,pry)
    # ---- on one knee at a box whose near side is .36 ahead: both hands in it
    KZ=.062
    def crouch(t):
        hy=-.10; ph=s.L1*.985+KZ-.0; k=dict(pel=(.02*s_(t),hy,ph-HZ-.035),ppitch=17,lean=27+3*s_(t*2),twist=8*s_(t),side=2*s_(t),head=(15,7*s_(t+.1)))
        k['legL']=s.foot('l',.235,x=.20,yaw=14,kout=.35); kn=np.array([-.125,-(hy+.045),KZ]); Rf=rx(60); an=np.array([-.135,-(hy+.045-s.L2*.955),s.BZ+.012])<email>; an[1]=-(hy+.045-s.L2*.955); k['legR']=dict(ank=an,R=Rf,toe=rx(-4),pole=np.array([-.12,-1,-.9]))
        for q,sx,o in(('l',1,0),('r',-1,.42)): a=t+o; k['arm'+q.upper()]=dict(at=P(sx*(.13+.06*s_(a)),.56+.06*c_(a*1),.44+.075*s_(a*2+.2)),fd=nrm(np.array([-sx*(.25+.2*s_(a)),-.65,-.75])),up=nrm(np.array([-sx*.9,-.3,.2])),pole=np.array([sx*.95,.35,-.1]),curl=26+16*s_(a*2))
        return k
    C['crouch']=(16,3.0,1,crouch)
    # ---- one swing of a wrench, hit at .3 s in front of the chest
    K=[(0.,(-.30,.18,1.18),(-.1,.55,.85),0),(.22,(-.34,-.12,1.62),(.10,.35,1.0),1),(.38,(-.22,.30,1.58),(.05,.95,.45),1),(.5,(-.03,.62,1.18),(.10,1.,-.25),1),(.64,(.16,.46,.82),(.35,.75,-.75),.8),(1.,(-.30,.18,1.18),(-.1,.55,.85),0)]; sw=path([a[0] for a in K],[(*a[1],*a[2]) for a in K]); tws=path([0,.26,.5,.66,1],[0,-34,24,30,0]); lns=path([0,.26,.5,.66,1],[4,-6,20,22,4]); fws=path([0,.26,.5,.7,1],[0,-.05,.07,.07,0])
    def swing(t):
        v=sw(t); at=P(v[0],v[1],v[2]*f); hd_=nrm(P(v[3],v[4],v[5])); k=dict(pel=(0,fws(t)[0],-.045-.03*step(.3,.5,t)*(1-step(.7,1,t))),pyaw=tws(t)[0]*.35,twist=tws(t)[0]*.65,ppitch=lns(t)[0]*.35,lean=lns(t)[0]*.65,head=(0,0),legL=s.foot('l',.25,x=.12,yaw=4),legR=s.foot('r',-.13,0,10,x=.13,yaw=20))
        fd=nrm(np.cross(hd_,np.array([1.,0,0]))); fd=fd if fd@P(0,.3,-1)>0 else -fd; k['armR']=dict(at=at,fd=nrm(fd+.35*hd_),up=hd_,pole=np.array([-.75,.45,-.4]),curl=74); b=tws(t)[0]/34; k['armL']=arm(sw=20-34*b,el=52,out=20,inn=14,curl=48); return s.drop(k)
    C['swing']=(20,.6,0,swing)
    # ---- knocked over backwards: folds, flies back, lands on the seat, legs up, flat out
    hp=path([0,.12,.28,.42,.55,.75,1],[(0,HZ-.012,0),(-.10,HZ-.09,2),(-.40,HZ*.60,-12),(-.66,ch['seat']+.005,-30),(-.73,ch['seat']+.03,-64),(-.75,ch['seat'],-88),(-.75,ch['seat']-.012,-90)]); ln=path([0,.12,.28,.42,.55,.78,1],[0,26,36,34,14,2,3]); hdp=path([0,.12,.42,.58,.80,1],[0,16,26,24,-6,4])
    aL=path([0,.12,.28,.42,.57,.78,1],[(.105,-s_foot,.08,0),(.12,.0,.085,-4),(.15,.10,.26,-24),(.17,.0,.44,-40),(.18,-.10,.74,-62),(.19,-.12,.12,-40),(.20,-.12,.078,-34)]); aR=path([0,.12,.28,.42,.57,.78,1],[(.105,-s_foot,.08,0),(.13,.06,.08,-10),(.16,.16,.14,-30),(.18,.06,.56,-46),(.2,-.06,.62,-66),(.22,.02,.09,-60),(.24,.02,.078,-58)])
    def down(t):
        x,z,p=hp(t); k=dict(B=rx(p),hk=0,pel=(0,x,z-H['pelvis'][2]+(H['pelvis'][2]-HZ)*(1-step(.1,.4,t))),lean=ln(t)[0],head=(hdp(t)[0],0),twist=6*math.sin(t*9)*(1-t)); O=P(*k['pel'])+H['pelvis']; g=step(.0,.22,t); g2=step(.62,.95,t)
        for q,sx,a in(('l',1,aL(t)),('r',-1,aR(t))):
            R=rz(sx*12*g)@rx(a[3]); k['leg'+q.upper()]=dict(ank=np.array([sx*a[0],-a[1],max(a[2],.075)]),R=R,toe=R,auto=.06+.45*g2)
        nz=SZ-H['pelvis'][2]; u=ln(t)[0]*.8; T=rx(p)@rx(u)
        for q,sx in(('l',1),('r',-1)):
            S=<email>([sx*s.SHX,0,nz]); a0=S+np.array([sx*.09,.02,-.50*f]); fly=S+np.array([sx*.24,-.34,.12]); out=S+np.array([sx*.40,-.06+.12*(q=='r'),.0]); out[2]=.05; b1,b2=step(.02,.26,t),step(.42,.80,t); w=lerp(lerp(a0,fly,b1),out,b2); w[2]=max(w[2],.060); fr=slerp(slerp(grip((0,-.1,-1.),(-sx*.2,-1,.1)),grip((sx*.25,-1,.35),(-sx*.2,-.3,1)),b1),grip((sx*.85,-.35,.0),(-sx*.2,-.8,.15)),b2); k['arm'+q.upper()]=dict(wrist=w,fd=fr[:,0],up=fr[:,1],pole=nrm(np.array([sx*.8,.35,-.3+.2*b2])),curl=lerp(26,8,b1*(1-b2))+10*b2,shrug=4)
        return k
    C['down']=(18,1.1,0,down)
    # ---- a big friendly wave
    def wave(t): u=s_(t); return stand(pel=(.02,0,-.014),proll=-2,side=-3-1.5*u,twist=-4,lean=-1,head=(-5,-4),tip=4+2*u,armR=dict(wrist=P(-(.33+.15*u),.09,SZ+s.ARM*.70-.035*abs(u)),fd=nrm(np.array([-.62*u,-.06,1])),up=np.array([1,-.10,.5*u]),pole=np.array([-1,.10,-.55]),curl=3,thumb=-6),armL=arm(sw=3+2*u,out=11,el=16))
    C['wave']=(12,.9,1,wave)
    # ---- both arms up and a hop: bends, jumps at .30, lands at .62, shakes the fists
    cz=loopspline([0,.12,.24,.34,.46,.58,.68,.80],[-.035,-.120,-.090,.055,.135,.050,-.105,-.055]); cu=loopspline([0,.12,.24,.36,.50,.66,.84],[.62,.18,.55,1.,1.,.88,.80])
    def cheer(t):
        z=cz(t)[0]; u=cu(t)[0]; air=max(0.,math.sin(math.pi*(t-.29)/.34)) if .29<t<.63 else 0.; lz=max(0.,z+.012)*1.0; k=dict(pel=(.012*s_(t),-.05*max(0,-z-.02)*2,z),ppitch=60*max(0,-z-.03),lean=8-13*u+70*max(0,-z-.03),twist=5*s_(t*2),side=3*s_(t),head=(-9*u,6*s_(t)))
        for q,sx,d in(('l',1,0.),('r',-1,.05)): kick=air*(1.+d*4); k['leg'+q.upper()]=s.foot(q,s_foot+(-.16 if q=='r' else -.05)*kick,lz+(.10 if q=='r' else .045)*kick,(62 if q=='r' else 40)*kick+10*(.24<t<.30),x=.115,yaw=9,kout=.12)
        tb=rx(k['ppitch']+k['lean']*.8); c0=H['pelvis']+P(*k['pel'])
        for q,sx,o in(('l',1,0.),('r',-1,.5)):
            low=np.array([sx*(s.SHX+.10),-.24,SZ-.20-H['pelvis'][2]]); hi=np.array([sx*(s.SHX+.13+.035*s_(t*2+o)),-.06,SZ-H['pelvis'][2]+s.ARM*(.86+.05*s_(t*4+o))]); w=lerp(low,hi,u)+np.array([sx*.10,-.12,0])*math.sin(math.pi*u); k['arm'+q.upper()]=dict(wrist=c0+tb@w,fd=nrm(tb@lerp(np.array([-sx*.15,-.45,.9]),np.array([-sx*.10,-.05,1.]),u)),up=<email>([-sx,.05,0]),pole=tb@lerp(np.array([sx*.6,.5,-.7]),np.array([sx,.05,-.30]),u),curl=68)
        return s.drop(k,.996)
    C['cheer']=(24,1.2,1,cheer)
    # ---- behind a turning gun: two upright handles at (+-.22, 1.15 up, .42 ahead)
    def gunner(t):
        k=dict(pel=(.018*s_(t),-.03,-.075),ppitch=5,lean=11+1.2*s_(t*2),twist=2.5*s_(t),head=(-1,3*s_(t)),legL=s.foot('l',.21,x=.20,yaw=14),legR=s.foot('r',-.10,x=.20,yaw=26))
        for q,sx in(('l',1),('r',-1)): k['arm'+q.upper()]=dict(at=P(sx*.22,.42,1.15),fd=nrm(np.array([-sx*.10,-1,-.05])),up=np.array([0,-.12,1]),pole=np.array([sx*.75,.25,-.7]),curl=74)
        return s.drop(k)
    C['gunner']=(12,3.4,1,gunner)
    return C
ORDER=['stand','walk','jog','run','carry','climb','sit','drive','sleep','wake','pry','crouch','swing','down','wave','cheer','gunner']
WIND=dict(walk=1.05,jog=2.6,run=4.7,carry=.87); GROUND={'sleep':0.,'wake':0.,'climb':None,'sit':.47,'drive':.47}
def scarf(s,clip,frames,secs,loop):
    """the long end of a scarf: hangs, trails when they run, never goes through the back or the floor. frames = poses of the whole body"""
    B=['scarf_1','scarf_2','scarf_3']
    if B[0] not in s.ix: return
    seg=[np.linalg.norm(s.H[b]-s.H[a]) for a,b in zip(B,B[1:])]; tipp=np.array(s.J['tip']); seg.append(np.linalg.norm(tipp-s.H[B[2]])); r1,rp=s.ix['spine_03'],s.ix['pelvis']; H=s.H; dt=secs/len(frames); sub=10; h=dt/sub; root=lambda M:(M[r1]@np.linalg.inv(s.rest[r1])@np.r_[H[B[0]],1])[:3]; back=[H[b][1] for b in B]+[H[B[2]][1]+.01]; wind=WIND.get(clip,0); gz=GROUND.get(clip,0.)
    low=.060 if clip=='down' else .022
    def solids(M,p,i):
        for j,mg in((r1,.0),(rp,.0)):          # the plane of the back
            T=M[j]@np.linalg.inv(s.rest[j]); n=T[:3,:3]@Y; o=(T@np.r_[0,back[min(i,3)]-.004,H['spine_01'][2],1])[:3]; d=(p-o)@n
            if d<0 and (p-o)@(T[:3,:3]@Z)>-.45: p=p-n*d
        if gz is not None and p[2]<gz+low: p[2]=gz+low
        return p
    p0=root(frames[0]); T=frames[0][r1]@np.linalg.inv(s.rest[r1]); x=[p0]+[(T@np.r_[H[b],1])[:3] for b in B[1:]]+[(T@np.r_[tipp,1])[:3]]; v=[np.zeros(3) for _ in x]; out=[]; n=len(frames); rounds=6 if loop else 2
    for r in range(rounds):
        out=[]
        for k in range(n):
            M0,M1=frames[k-1] if (k or loop) else frames[0],frames[k]
            if not loop and r==0: M0=M1=frames[0]
            a,b=root(M0),root(M1)
            for q in range(sub):
                rt=a+(b-a)*(q+1)/sub; y=[rt]
                for i in(1,2,3): ph=(r*n+k+q/sub)*dt; g=np.array([.6*math.sin(ph*math.tau*2/secs+i) if wind>2 else 0,(wind**1.45)*(2.1+.5*math.sin(ph*math.tau*2/secs-i*1.3)) if wind>2 else wind*.6,-9.8]); v[i]=(v[i]+g*h)*(.965 if wind<=2 else .93); y.append(x[i]+v[i]*h)
                for _ in range(8):
                    for i in(1,2,3): d=y[i]-y[i-1]; L=np.linalg.norm(d); e=d*(1-seg[i-1]/L); (y.__setitem__(i,y[i]-e) if i==1 else (y.__setitem__(i,y[i]-e*.6),y.__setitem__(i-1,y[i-1]+e*.4))); y[i]=solids(M1,y[i],i)
                for i in(1,2,3): v[i]=np.clip((y[i]-x[i])/h,-7,7)
                x=y
            out.append([p.copy() for p in x])
        if not loop and r==0: continue
    for M,p in zip(frames,out):
        s.M=M
        for i,b in enumerate(B):
            c=H[B[i+1]]-H[b] if i<2 else tipp-H[B[2]]; s.spin(b,between(s.dr(b)@c,p[i+1]-p[i]))
def bake(s):
    """all clips one after the other: turns (frames, bones, 4), hip places (frames, 3), list of clips"""
    C=moves(s); Q,T,meta,W=[],[],[],[]; ip=[s.ix[s.par[b]] if s.par[b] else -1 for b in s.names]; hipi=s.ix['pelvis']
    for c in ORDER:
        n,secs,loop,fn=C[c]; s.mem={}; [s.pose(fn(i/n)) for i in range(n)] if loop else 0; fr=[s.pose(fn(i/n if loop else i/(n-1))).copy() for i in range(n)]; scarf(s,c,fr,secs,loop); meta.append([c,len(Q),n,secs,int(loop)])
        for M in fr:
            q=[]
            for i,p in enumerate(ip): L=np.linalg.inv(M[p])@M[i] if p>=0 else CV@M[i]; q.append(quat(L[:3,:3])); (T.append(L[:3,3]) if i==hipi else 0)
            q=np.array(q)
            if Q: q*=np.where((q*Q[-1]).sum(1)<0,-1,1)[:,None]
            Q.append(q); W.append(M)
    return np.array(Q),np.array(T),meta,W
CV=np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,1.]])          # to the page's axes
