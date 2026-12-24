# The Mall: ONE set of motions for everybody. Worked out on a plain reference body (The Road's "buyer": a middle-sized man) with the maths from the Kingdom's walk,
# written once, and fitted to each body in the browser (site/mall/js/people.js): feet land on the floor, hands on the bars, whatever the person's size.
#   python moves.py      ->  site/mall/assets/people/moves.json + moves.bin
# Axes: x = their left, y = up, z = where they face. Metres. Every number below is on the reference body.
import os,sys,json,math,numpy as np; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from light import read,measure,BONES,PAR,mq
OUT=HERE.replace('\\','/')+'/../site/mall/assets/people/'; RIG=json.load(open(HERE+'/meta/rig_m.json'))
A=read(OUT+'buyer.glb'); MS=measure(A); V=lambda *a:np.array(a,float); rad=math.radians; tau=math.tau; s_=lambda t:math.sin(t*tau); c_=lambda t:math.cos(t*tau)
GY=min(p[1] for p in MS['sole_l'])+A['P'][BONES.index('foot_l')][1]; P0={b:A['P'][i]-V(0,GY,0) for i,b in enumerate(BONES)}; R0={b:A['R'][i] for i,b in enumerate(BONES)}
def rx(a): c,s=math.cos(rad(a)),math.sin(rad(a)); return np.array([[1,0,0],[0,c,-s],[0,s,c]])          # + leans forward
def ry(a): c,s=math.cos(rad(a)),math.sin(rad(a)); return np.array([[c,0,s],[0,1,0],[-s,0,c]])          # + turns to their left
def rz(a): c,s=math.cos(rad(a)),math.sin(rad(a)); return np.array([[c,-s,0],[s,c,0],[0,0,1]])          # + tips to their right
def about(ax,a): x,y,z=ax/np.linalg.norm(ax); c,s=math.cos(a),math.sin(a); C=1-c; return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
U=lambda v:v/max(np.linalg.norm(v),1e-9)
def ft(a,b):
    a,b=U(a),U(b); ax=np.cross(a,b); s=np.linalg.norm(ax); c=a@b
    if s<1e-7: return np.eye(3) if c>0 else about(np.cross(a,V(1,0,0)) if abs(a[0])<.9 else np.cross(a,V(0,1,0)),math.pi)
    return about(ax,math.atan2(s,c))
# the hand: which way it points, which way the palm looks, where a held bar sits. From the full finger skeleton of the same body.
b2=lambda n:V(RIG[n][0],RIG[n][2],-RIG[n][1]); HD,PN={},{}
for s,sx in(('l',1),('r',-1)):
    h=b2('hand_'+s); HD[s]=U(b2('middle_01_'+s)-h); n=np.cross(b2('index_01_'+s)-h,b2('pinky_01_'+s)-h); n=U(n-HD[s]*(n@HD[s])); PN[s]=n if n[0]*sx<0 else -n
GRIP=lambda D,s:D@(HD[s]*.088+PN[s]*.034)
L=lambda a,b:np.linalg.norm(P0[b]-P0[a]); UA,LA=L('upperarm_l','lowerarm_l'),L('lowerarm_l','hand_l'); TH,CA=L('thigh_l','calf_l'),L('calf_l','foot_l'); SOLE={s:np.array(MS['sole_'+s]) for s in 'lr'}; BALL={s:V(*MS['ball_'+s]) for s in 'lr'}; HIPY=P0['thigh_l'][1]
def ang(sw=4,out=8,el=14,inn=3,palm=None): return dict(sw=sw,out=out,el=el,inn=inn,palm=palm)      # a hanging arm: swing forward, away from the body, bend at the elbow
def at(g=None,w=None,el=(.7,-1,-.35),hand=(0,0,1),palm=(-1,0,0)): return dict(g=g,w=w,pole=el,hand=hand,palm=palm)      # a hand at a place (out, up, forward): g = middle of the grip, w = the wrist
def ft_(ball,lift=0,pitch=0,x=.1,yaw=6,kout=.06): return dict(ball=ball,lift=lift,pitch=pitch,x=x,yaw=yaw,kout=kout)
def solve2(a,t,l1,l2,pole):
    d=t-a; n=np.linalg.norm(d); m=min(n,(l1+l2)*.9995); d=d/max(n,1e-9); t=a+d*m; k=(l1*l1-l2*l2+m*m)/(2*m); h=math.sqrt(max(l1*l1-k*k,0)); p=pole-d*(pole@d); return a+d*k+U(p)*h,t
def pose(pel=(0,0,0),hip=None,py=0,pp=0,pr=0,lean=0,twist=0,side=0,head=(0,0),roll=0,al=None,ar=None,ll=None,lr=None,shrug=0,turn=0):
    D={}; D['pelvis']=ry(py)@rx(pp)@rz(pr); D['spine_01']=D['pelvis']@rx(lean*.45)@rz(side*.3); D['spine_02']=D['spine_01']@rx(lean*.33)@ry(twist*.5)@rz(side*.35); D['spine_03']=D['spine_02']@rx(lean*.22)@ry(twist*.5)@rz(side*.35)
    tot=lean+pp; D['neck_01']=D['spine_03']@rx(-tot*.35+head[0]*.4)@ry((head[1]-twist*.8-py*.8)*.4); D['head']=D['neck_01']@rx(-tot*.35+head[0]*.6)@ry((head[1]-twist*.8-py*.8)*.6)@rz(roll)
    ll=ll or ft_(P0['thigh_l'][2]+.115); lr=lr or ft_(P0['thigh_l'][2]+.115); al=al or ang(); ar=ar or ang(); Q=V(*hip) if hip is not None else P0['pelvis']+V(*pel); O=P0['pelvis']; ank={}
    for s,g,sx in(('l',ll,1),('r',lr,-1)):
        F=ry(sx*g['yaw'])@rx(g['pitch']); D['foot_'+s]=F; B=F@BALL[s]; ank[s]=V(sx*g['x']-B[0],g['lift']-(F@SOLE[s].T)[1].min(),g['ball']-B[2])
    for _ in range(4):                                                              # sink until both feet can be reached
        for s in 'lr':
            h=Q+D['pelvis']@(P0['thigh_'+s]-O); lim=(TH+CA)*.995; hz=(h[0]-ank[s][0])**2+(h[2]-ank[s][2])**2; need=math.sqrt(max(lim*lim-hz,.01))+ank[s][1]
            if h[1]>need: Q=Q-V(0,h[1]-need,0)
    X={'pelvis':Q}
    for s,g,sx in(('l',ll,1),('r',lr,-1)):
        h=Q+D['pelvis']@(P0['thigh_'+s]-O); X['thigh_'+s]=h; k,a=solve2(h,ank[s],TH,CA,ry(sx*g['yaw']+py*.5)@V(sx*g['kout'],0,1)); D['thigh_'+s]=ft(D['pelvis']@(P0['calf_'+s]-P0['thigh_'+s]),k-h)@D['pelvis']; D['calf_'+s]=ft(D['thigh_'+s]@(P0['foot_'+s]-P0['calf_'+s]),a-k)@D['thigh_'+s]
    for b in('spine_01','spine_02','spine_03'): X[b]=X[PAR[b]]+D[PAR[b]]@(P0[b]-P0[PAR[b]])
    for s,a,sx in(('l',al,1),('r',ar,-1)):
        m=lambda v:V(sx*v[0],v[1],v[2]); C='clavicle_'+s; X[C]=X['spine_03']+D['spine_03']@(P0[C]-P0['spine_03']); up=shrug+(0 if 'sw' in a else 26*max(0,min(1,((a['w'] or a['g'])[1]-1.45)/.4))); D[C]=D['spine_03']@rz(sx*up); S=X[C]+D[C]@(P0['upperarm_'+s]-P0[C]); T=D['spine_03'] if 'sw' in a else np.eye(3)
        if 'sw' in a:
            o,w,e=rad(a['out']),rad(a['sw']),rad(a['el']); u=ry(twist+py)@V(sx*math.sin(o),-math.cos(w)*math.cos(o),math.sin(w)*math.cos(o)); f=ry(twist+py)@V(sx*(math.sin(o)-math.sin(rad(a['inn']))),-math.cos(w+e),math.sin(w+e)); hd=f; pn=ry(twist+py)@m(a['palm'] or (-1,0,-.28)); E=S+U(u)*UA; W=E+U(f)*LA
        else:
            hd=U(m(a['hand'])); pn=m(a['palm']); pn=U(pn-hd*(pn@hd)); HM=np.stack([pn,hd,np.cross(pn,hd)],1)@np.stack([PN[s],HD[s],np.cross(PN[s],HD[s])],1).T; W=m(a['w']) if a['w'] else m(a['g'])-GRIP(HM,s); E,W=solve2(S,W,UA,LA,m(a['pole']))
        D['upperarm_'+s]=ft(D[C]@(P0['lowerarm_'+s]-P0['upperarm_'+s]),E-S)@D[C]; D['lowerarm_'+s]=ft(D['upperarm_'+s]@(P0['hand_'+s]-P0['lowerarm_'+s]),W-E)@D['upperarm_'+s]
        hd=U(hd); H=ft(D['lowerarm_'+s]@HD[s],hd)@D['lowerarm_'+s]; cur=H@PN[s]; pn=U(pn-hd*(pn@hd)); r=math.atan2(<email>(cur,pn),cur@pn); D['hand_'+s]=about(hd,r)@H; D['lowerarm_'+s]=about(U(W-E),r*.5)@D['lowerarm_'+s]
    if turn: T=ry(turn); D={b:T@d for b,d in D.items()}; Q=T@Q
    return Q,D
def mouth(**k):
    Q,D=pose(**k); X=Q
    for b in('spine_01','spine_02','spine_03','neck_01','head'): X=X+D[PAR[b]]@(P0[b]-P0[PAR[b]])
    return X+D['head']@V(0,.012,.125)
sm=lambda t:(lambda q:q*q*(3-2*q))(max(0.,min(1.,t))); lerp=lambda a,b,t:a+(b-a)*t
def key(t,*ks):
    """ks: (when, value or tuple) ... eased between"""
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<=b: u=sm((t-a)/max(b-a,1e-6)); return tuple(lerp(p,q,u) for p,q in zip(x,y)) if isinstance(x,tuple) else lerp(x,y,u)
    return ks[-1][1]
def herm(a,b,ma,mb,t): t2,t3=t*t,t*t*t; return (2*t3-3*t2+1)*a+(t3-2*t2+t)*ma+(-2*t3+3*t2)*b+(t3-t2)*mb
ZH=P0['thigh_l'][2]
def gait(p,S,D=.62,strike=15,off=33,clr=.045,track=.085,drop=.026,bob=.014,sway=.02,pyaw=5,lean=2,swing=21,elbow=13,arms=None,c=.105,tw=6,armout=8,stance=0):
    """one moment of two steps, S metres long; the left heel lands at p=0, the right at p=.5"""
    f0=c+S*D/2+ZH; k={}
    for s,o in(('l',0),('r',.5)):
        u=(p+o)%1
        if u<D: us=u/D; th=-strike*(1-us/.13) if us<.13 else 0 if us<.56 else off*sm((us-.56)/.44); f=f0-S*u-(.17*(1-math.cos(rad(th))) if th<0 else 0); lift=stance
        else: v=(u-D)/(1-D); m=-S*(1-D); f=herm(f0-S*D,f0-.17*(1-math.cos(rad(strike))),m,m,v); lift=stance+clr*math.sin(math.pi*v)**1.1; th=lerp(off,-strike,sm(v/.82))
        k['l'+s]=ft_(f,lift,th,track,5)
    a=tau*(p-D/2); w=c_(p); k.update(pel=(sway*math.cos(a),-drop+bob*math.cos(2*a),0),py=-pyaw*w,pr=1.8*math.cos(a),lean=lean,pp=lean*.4,twist=(tw+pyaw)*w)
    if arms: k['al'],k['ar']=arms(p)
    else: k['al']=ang(3-swing*w,armout,elbow+max(0,-w)*elbow,2); k['ar']=ang(3+swing*w,armout,elbow+max(0,w)*elbow,2)
    return pose(**k)
wide=lambda b=0,x=.15,fw=.05:dict(ll=ft_(ZH+.115+b+fw,x=x,yaw=9),lr=ft_(ZH+.115+b-fw*1.4,x=x,yaw=13))
SIT=dict(ll=ft_(.42,x=.12,yaw=7,kout=.1),lr=ft_(.45,x=.13,yaw=9,kout=.12)); SEAT=.45; SB=.045+.5*MS['butt']; shift=lambda t,a=.018:dict(pel=(a*s_(t),-.012,0),pr=1.6*s_(t),side=-1.8*s_(t))
C={}      # name: frames, seconds, loop, hands (free / body / abs), feet (plant / abs / pedal), pose, extras
br=lambda t,n=2:s_(t*n)
C['stand']=(48,6.0,1,'free','plant',lambda t:pose(**shift(t),lean=1+.9*br(t),shrug=.8+.8*br(t),head=(1.2*br(t,1),5*s_(t+.2)),al=ang(4+1.2*s_(t),9,15),ar=ang(5-1.2*s_(t+.1),9,17)))
def stand2(t):
    y=key(t,(0,0),(.10,0),(.22,38),(.40,34),(.54,-30),(.74,-36),(.88,0),(1,0)); return pose(**shift(t),lean=1+.8*br(t,3),shrug=.8+.6*br(t,3),head=(-3*abs(y)/38,y),twist=y*.22,al=ang(4,9,15),ar=ang(5,9,17))
C['stand2']=(60,8.0,1,'free','plant',stand2)
C['walk']=(16,1.10,1,'free','plant',lambda t:gait(t,1.22)); BX=dict(hand=(-.28,.05,1),palm=(-.45,1,-.05),el=(.55,-1,-.5))
C['carry']=(16,1.12,1,'body','plant',lambda t:gait(t,.94,D=.65,strike=10,off=27,clr=.038,drop=.03,bob=.01,sway=.026,pyaw=3,lean=-5,tw=2,arms=lambda p:(at(g=(.15,1.045+.006*c_(2*p),.40),**BX),at(g=(.15,1.045+.006*c_(2*p),.40),**BX))))
HO=dict(hand=(-.32,.22,1),palm=(-1,.42,.1),el=(.6,-1,-.4))
C['hold']=(40,5.0,1,'body','plant',lambda t:pose(**shift(t),lean=.8*br(t),head=(9,4*s_(t)),shrug=.6*br(t),al=at(g=(.125,1.17+.006*br(t),.34),**HO),ar=at(g=(.125,1.17+.006*br(t),.34),**HO)))
LAP=dict(hand=(-.22,-.16,1),palm=(-.1,-1,-.2),el=(.7,-.6,-.6))
def sit(t,**o): k=dict(hip=(.004*s_(t),SEAT+SB,-.06),pp=-7,lean=5+1.1*br(t),shrug=.7*br(t),head=(3+1.5*s_(t),12*s_(t+.1)),al=at(g=(.13,.665,.21),**LAP),ar=at(g=(.12,.665,.19),**LAP),**SIT); k.update(o); return pose(**k)
C['sit']=(48,6.0,1,'lap','seat',sit)
def sit_eat(t):
    u=key(t,(0,0),(.12,0),(.34,1),(.46,1),(.66,0),(1,0)); d=key(t,(0,0),(.06,1),(.14,0),(.66,0),(.8,1),(.9,0),(1,0)); ch=1.1*s_(t*6)*(.46<t<.96); B=dict(pp=-2+3*u,lean=11+7*u,head=(10-4*u+ch,2*(1-u))); k=dict(hip=(0,SEAT+SB,-.06),**B); mo=mouth(**k)
    d2=U(V(-.62,.42,-.42)); e=(-mo[0]-d2[0]*.125,mo[1]-.012-d2[1]*.125,mo[2]+.012-d2[2]*.125); g=(lerp(.135,e[0],u),lerp(.81-.018*d,e[1],u)+.05*math.sin(math.pi*u),lerp(.42,e[2],u)); return sit(t,**B,al=at(g=(.18,.79,.40),hand=(-.55,-.05,1),palm=(-.2,-1,0),el=(.9,-.5,-.3)),ar=at(g=g,hand=(lerp(-.35,-.62,u),lerp(-.12,.42,u),lerp(1,-.42,u)),palm=(-.6,-.7+.1*u,-.2-.5*u),el=(1,-.8,-.1)))
C['sit_eat']=(54,4.6,1,'abs','seat',sit_eat)
def drink(t):
    u=key(t,(0,0),(.22,0),(.40,1),(.56,1),(.74,0),(1,0)); B=dict(**shift(t,.014),lean=1-3*u+.7*br(t),head=(4-14*u,5*s_(t)*(1-u))); mo=mouth(**B)
    return pose(**B,al=ang(4,9,15),ar=at(g=(lerp(.17,.025-mo[0],u),lerp(1.13,mo[1]-.035,u),lerp(.33,mo[2]+.075,u)),hand=(-.40-.50*u,.05+.22*u,1-.45*u),palm=(-1,0,-.1-.8*u),el=(.9,-1,-.2)))
C['drink']=(54,6.0,1,'body','plant',drink)
C['wave']=(30,2.2,1,'free','plant',lambda t:pose(**shift(t,.012),head=(-2,-4+3*s_(t)),roll=3*s_(t),twist=5,al=ang(4,9,15),ar=at(w=(.335+.075*s_(t*2),1.665-.012*abs(s_(t*2)),.16),hand=(.34*s_(t*2),1,.06),palm=(-.12,0,1),el=(1,-.75,.05))))
C['point']=(32,3.6,1,'free','plant',lambda t:pose(**shift(t,.012),twist=9,lean=2,head=(1,-15+3*s_(t)),al=ang(2,9,12),ar=at(w=(.30+.008*s_(t),1.37+.018*s_(t*2),.485),hand=(.24,.0+.05*s_(t*2),1),palm=(-.75,-1,0),el=(.8,-1,0))))
def talk(t):
    a=key(t,(0,0),(.12,1),(.28,.55),(.42,1),(.58,.15),(.72,.8),(.86,.3),(1,0)); b=key(t,(0,.2),(.2,.3),(.36,1),(.52,.5),(.66,1),(.8,.2),(1,.2)); G=lambda q,x:at(g=(.15+x*q,1.045+.11*q,.27+.075*q),hand=(-.30+.55*q,.10+.25*q,1),palm=(-.8+.35*q,.35+.65*q,.1),el=(.65,-1,-.35)); return pose(**shift(t,.022),lean=1.5+2*a,twist=6*(a-b),head=(2+3*s_(t*3),7*s_(t)),roll=3*s_(t+.25),al=G(b,.07),ar=G(a,.09))
C['talk']=(66,6.6,1,'body','plant',talk)
def type_(t):
    H=lambda o:(max(0,s_(t*3+o))**2); return pose(pel=(0,-.014,-.01),lean=6,pp=2,head=(20-9*key(t,(0,0),(.55,0),(.66,1),(.8,1),(.9,0),(1,0)),4*s_(t)),al=at(g=(.115+.03*s_(t),1.045+.022*H(0),.40),hand=(-.16,-.10-.14*H(.5),1),palm=(0,-1,-.1),el=(.8,-1,-.5)),ar=at(g=(.115-.04*s_(t+.3),1.045+.022*H(.5),.40+.02*s_(t)),hand=(-.16,-.10-.14*H(0),1),palm=(0,-1,-.1),el=(.8,-1,-.5)))
C['type']=(40,3.0,1,'abs','plant',type_)
C['wipe']=(28,2.2,1,'abs','plant',lambda t:pose(pel=(.02*c_(t),-.03,-.04),pp=8,lean=14,twist=8+7*c_(t),head=(13,-6*c_(t)),al=at(g=(.24,.95,.33),hand=(-.15,-.12,1),palm=(0,-1,0),el=(.9,-.6,-.6)),ar=at(g=(.10+.15*c_(t),.945,.44+.075*s_(t)),hand=(-.30,-.10,1),palm=(0,-1,0),el=(1,-.6,-.4)),**wide(fw=.06,x=.13)))
def mop(t):
    sw=s_(t); fw=c_(t*2); bot=V(.26*sw,.02,.92+.09*fw); top=V(-.06*sw,1.26,.32+.03*fw); q=lambda k:top+(bot-top)*k; r,l=q(.10),q(.36); ax=U(top-bot); hd=U(V(0,0,1)-ax*ax[2]); return pose(pel=(.03*sw,-.045,-.02+.02*fw),pp=7,lean=12+3*fw,twist=11*sw,head=(12,6*sw),ar=at(g=(-r[0],r[1],r[2]),hand=(-hd[0]-.55,hd[1],hd[2]),palm=(-1,-.1,-.45),el=(1,-.55,-.2)),al=at(g=(l[0],l[1],l[2]),hand=(hd[0]-.55,hd[1],hd[2]),palm=(-1,-.1,-.45),el=(.8,-1,-.3)),**wide(fw=.11,x=.15))
C['mop']=(36,2.8,1,'abs','plant',mop)
def cook(t):
    f=key(t,(0,0),(.60,0),(.68,-.35),(.75,1),(.84,0),(1,0)); a=t*3; st=1-key(t,(0,0),(.56,0),(.64,1),(.86,1),(.96,0),(1,0)); return pose(pel=(.015*s_(t),-.02,-.02),pp=3,lean=8-3*f,twist=5*f,head=(17-9*max(0,f),4*s_(t)),al=at(g=(.17,1.045+.085*f,.37-.03*f),hand=(-.25,-.08+.30*f,1),palm=(-.75,-.55,0),el=(.9,-.9,-.5)),ar=at(g=(.12+.055*c_(a)*st,1.075+.05*(1-st),.415+.05*s_(a)*st),hand=(-.30,-.25,1),palm=(-.85,-.6,0),el=(1,-.8,-.3)),**wide(fw=.03,x=.12))
C['cook']=(54,4.5,1,'abs','plant',cook)
def wrench(t):
    a=rad(key(t,(0,-62),(.52,8),(.62,12),(1,-62))); r=.17; cx,cy,cz=.015,1.03,.43; pull=key(t,(0,0),(.3,1),(.52,.3),(1,0)); return pose(pel=(0,-.035,-.03),pp=6,lean=12+3*pull,twist=-4+8*pull,head=(17,-4),al=at(g=(.12,1.03,.42),hand=(-.55,-.12,1),palm=(-.5,-1,0),el=(.9,-.8,-.4)),ar=at(g=(-cx+r*math.cos(a),cy+.004,cz+r*math.sin(a)),hand=(-.55,-.15,.85),palm=(-.1,-1,.1),el=(1,-.55,-.4)),**wide(fw=.08,x=.14))
C['wrench']=(30,2.0,1,'abs','plant',wrench)
def water(t):
    u=key(t,(0,0),(.18,1),(.70,1),(.88,0),(1,0)); x=.05*s_(t); return pose(pel=(-.015,-.02,0),lean=5+3*u,pp=2,side=2,twist=8+4*s_(t),head=(17,-6-6*s_(t)),al=ang(-4,11,20),ar=at(g=(.13+x,1.09+.05*u,.40),hand=(-.12,.12-.62*u,1),palm=(-1,-.08,0),el=(.9,-.9+.5*u,-.35)),**wide(fw=.05,x=.12))
C['water']=(48,5.0,1,'body','plant',water)
OF=lambda t:at(g=(.095,1.12+.03*key(t,(0,0),(.25,1),(.6,1),(.85,0),(1,0)),.375+.03*key(t,(0,0),(.25,1),(.6,1),(.85,0),(1,0))),hand=(-.22,.10,1),palm=(-.16,1,-.1),el=(.5,-1,-.5))
C['offer']=(36,4.0,1,'body','plant',lambda t:pose(pel=(0,-.012,0),lean=-3+1.2*br(t),shrug=1,head=(-1+4*s_(t),3*s_(t)),roll=3*s_(t),al=OF(t),ar=OF(t)))
C['guard']=(48,6.0,1,'body','plant',lambda t:pose(**shift(t,.012),lean=-2+.8*br(t),shrug=.6*br(t),head=(-1,16*s_(t)),al=at(g=(-.005,.985,.215),hand=(-1,-.42,.30),palm=(-.25,-.1,-1),el=(1,-.6,-.35)),ar=at(g=(-.005,1.0,.26),hand=(-1,-.42,.22),palm=(-.2,-.1,-1),el=(1,-.6,-.35)),**wide(fw=0,x=.135)))
DECK=.11; RIDE=dict(turn=-90)
def skate(t): b=s_(t); return pose(pel=(.02*b,-.13+.012*s_(t*2),-.035),pp=13,lean=13+2*b,twist=24,side=2*b,head=(-1,68),al=ang(8+4*b,50+5*b,22,-4,palm=(0,-1,0)),ar=ang(-6-4*b,46-6*b,30,-2,palm=(0,-1,0)),ll=ft_(.045,DECK,0,.27,20,.25),lr=ft_(.045,DECK,0,.25,4,.25),**RIDE)
C['skate']=(36,4.0,1,'free','deck',skate)
def push(t):
    G=.46
    if t<G: u=t/G; z=lerp(.30,-.40,u); th=key(u,(0,-10),(.15,0),(.55,0),(1,34)); lift=0
    else: v=(t-G)/(1-G); z=herm(-.40,.30,-.7*(1-G)/G,-.7*(1-G)/G,v); th=key(v,(0,34),(.7,-10),(1,-10)); lift=.10*math.sin(math.pi*v)
    w=c_(t-.05); return pose(pel=(.035,-.10-.015*c_(t*2),.02),py=-7*w,pp=11,lean=15,twist=16*w,head=(-4,0),al=ang(4+30*w,17,32),ar=ang(4-30*w,17,32),ll=ft_(.14,DECK,0,.015,2,.1),lr=ft_(z,lift,th,.20,4))
C['skate_push']=(22,1.15,1,'free','deck',push); CR=(.285,.17); SAD=(-.21,.90); BARS=dict(bike=(.27,1.03,.39),scoot=(.22,1.0,.36))
def bike(t):
    k={}
    for s,o in(('r',0),('l',.5)): a=(t+o)*tau; k['l'+s]=dict(ft_(CR[1]*math.sin(a),0,7+9*math.sin(a+.9),.115,2,.03),py=CR[0]+CR[1]*math.cos(a)+.012)
    for s in 'lr': g=k['l'+s]; F=rx(g['pitch']); g['lift']=g.pop('py')-(F@BALL[s])[1]+(F@SOLE[s].T)[1].min()        # the ball of the foot sits on the pedal
    b=dict(g=BARS['bike'],hand=(-.05,-.18,1),palm=(0,-1,-.15),el=(1,-.55,-.4)); return pose(hip=(.007*s_(t),SAD[1]+SB,SAD[0]),pp=22,lean=17,pr=1.4*s_(t),head=(-7,0),al=at(**b),ar=at(**b),**k)
C['bike']=(24,.95,1,'abs','pedal',bike); DS=.15
C['scoot']=(36,4.0,1,'abs','deck',lambda t:(lambda b:pose(pel=(.008*s_(t),DS-.055+.006*s_(t*2),-.03),py=-6,pp=5,lean=9,twist=5,head=(-2,5*s_(t)),al=at(**b),ar=at(**b),ll=ft_(.17,DS,0,.035,2),lr=ft_(-.13,DS,0,.055,20)))(dict(g=BARS['scoot'],hand=(-.05,-.25,1),palm=(0,-1,-.25),el=(1,-.6,-.4))))
C['shoot']=(28,3.0,1,'free','plant',lambda t:pose(pel=(0,-.03,0),twist=20,lean=3+.8*br(t),head=(1,1),al=ang(-6,13,26),ar=at(g=(.05,1.43+.004*br(t),.66),hand=(-.05,.0,1),palm=(-1,0,0),el=(.6,-1,0)),ll=ft_(ZH+.24,x=.11,yaw=4),lr=ft_(ZH-.05,x=.13,yaw=22)))
def shiver(t): e=math.sin(math.pi*t)**.7; q=e*s_(t*8); r=e*s_(t*7+.3); return pose(pel=(.007*q,-.012-.03*e,0),pr=1.5*r,twist=4.5*q,lean=1+7*e,shrug=9*e,head=(8*e,5*r),roll=3*q,al=ang(4+12*e+3*r,9+8*e,15+48*e),ar=ang(4+12*e-3*q,9+8*e,15+48*e))
C['shiver']=(24,.8,0,'free','plant',shiver)
def laugh(t): e=key(t,(0,0),(.2,1),(.75,1),(1,0)); h=e*abs(s_(t*5)); return pose(pel=(0,-.012-.012*h,0),pp=-2*e,lean=1-9*e+5*h,shrug=5*h,head=(-11*e+5*h,4*s_(t)),roll=4*e*s_(t),al=ang(6,10,18+8*e),ar=at(g=(.03+.10*(1-e),1.0+.10*e,.225),hand=(-1,.05,.25),palm=(-.2,0,-1),el=(1,-.8,-.1)))
C['laugh']=(40,2.8,1,'body','plant',laugh)
def cheer(t): j=abs(s_(t)); h=.10*j; up=dict(hand=(-.05,1,.05),palm=(-.35,0,1),el=(1,0,.12)); w=(.27-.03*j,1.85+.05*j,.07); k=17*j; return pose(pel=(0,-.03+.055*j,0),lean=-3,head=(-9,4*s_(t)),shrug=3*j,al=at(w=w,**up),ar=at(w=w,**up),ll=ft_(ZH+.125,0,k,.12,8),lr=ft_(ZH+.125,0,k,.12,8))
C['cheer']=(24,1.7,1,'free','plant',cheer)
if __name__=='__main__':
    recs=[]; clips=[]; hips=[]; n0=0
    for nm,(n,secs,loop,hands,feet,fn) in C.items():
        prev={}
        for i in range(n):
            Q,D=fn(i/n if loop else i/(n-1)); hips.append(Q/HIPY)
            for b in BONES:
                q=mq(D[b]); k=int(np.argmax(np.abs(q))); q=q*(1 if q[k]>0 else -1); r=[int(round((q[j]*.70711+.5)*32767)) for j in range(4) if j!=k]; recs+=[r[0]|((k&1)<<15),r[1]|((k>>1)<<15),r[2]]     # three 16-bit numbers; the biggest of the four is left out and its place kept in two spare bits
        clips.append(dict(name=nm,start=n0,frames=n,seconds=secs,loop=bool(loop),hands=hands,feet=feet)); n0+=n
    clips[[c['name'] for c in clips].index('walk')]['stride']=1.22; clips[[c['name'] for c in clips].index('carry')]['stride']=.94
    h=np.round(np.array(hips)*16384).astype(np.int16); r=np.array(recs,np.uint16); open(OUT+'moves.bin','wb').write(r.tobytes()+h.tobytes()); rr=lambda v,k=5:[round(float(x),k) for x in v]
    J=dict(about='Shared motions for every person in the mall. moves.bin: first all turns (frames x bones x 3 uint16, smallest-three, world turn away from the rest pose), then the hips (frames x 3 int16, /16384 = hip heights). Fitted to each body in js/people.js.',fps=15,frames=n0,bones=BONES,hipHeight=round(HIPY,5),clips=clips,
        ref=dict(P=[rr(P0[b]) for b in BONES],R=[rr(mq(R0[b])) for b in BONES],**MS),grip={s:dict(point=rr(HD[s]),palm=rr(PN[s])) for s in 'lr'},fit=dict(seat=SEAT,deck=dict(skate=DECK,skate_push=DECK,scoot=DS),bike=dict(crank=CR[0],arm=CR[1],saddle=SAD,bars=BARS['bike']),scoot=dict(bars=BARS['scoot'])))
    json.dump(J,open(OUT+'moves.json','w'),separators=(',',':')); print(len(C),'clips',n0,'frames bin',os.path.getsize(OUT+'moves.bin')//1024,'KB json',os.path.getsize(OUT+'moves.json')//1024,'KB hip',round(HIPY,3),'GY',GY,'arms',UA,LA,'leg',TH,CA)
