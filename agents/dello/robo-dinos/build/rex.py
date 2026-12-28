# The robot T. rex: 13 m long, hips 3.6 m up. A machine frame that always stays, and armour pieces that come off.
import sys, os; sys.path.insert(0,os.path.dirname(__file__))
from kit import *
import kit
# ---- joints (left side; .R is made by mirroring) ----
J={}
def j(n,parent,p): J[n]=(parent,A(*p))
j('root',None,(0,0,0)); j('hips','root',(0,.10,3.62))
TL=12; ty=[1.25]; 
for i in range(TL): ty.append(ty[-1]+.57-.022*i)
tz=lambda y:3.74-.42*(max(y,1.25)-1.25)/5.4+.46*(max(y-1.25,0)/5.4)**2.2
for i in range(TL): j('tail%d'%(i+1),'hips' if i==0 else 'tail%d'%i,(0,ty[i],tz(ty[i])))
TEND=A(0,ty[TL],tz(ty[TL]))
NK=[(-3.40,4.18),(-3.68,4.40),(-3.93,4.62),(-4.15,4.83),(-4.36,5.00)]; HEAD=(-4.58,5.12); HS=1.16
for sd in('L',):
    j('half.L','hips',(.80,-1.15,3.70))
    for i,(y,z) in enumerate(NK): j('neck%d.L'%(i+1),'half.L' if i==0 else 'neck%d.L'%i,(0,y,z))
    j('head.L','neck5.L',(0,*HEAD)); j('jaw.L','head.L',(0,HEAD[0]-.10*HS,HEAD[1]-.24*HS))
    j('arm1.L','half.L',(.70,-2.92,3.34)); j('arm2.L','arm1.L',(.80,-2.70,3.00)); j('hand.L','arm2.L',(.74,-3.06,2.80)); j('claw1.L','hand.L',(.80,-3.18,2.74)); j('claw2.L','hand.L',(.68,-3.18,2.73))
    j('gun.L','half.L',(1.02,-2.30,4.42)); j('barrel.L','gun.L',(1.20,-2.75,4.56)); j('strut1.L','half.L',(.60,-2.82,3.86)); j('strut2.L','strut1.L',(.60,-2.82,3.74))
    j('femur.L','hips',(.90,.10,3.62)); j('tibia.L','femur.L',(1.08,-.80,2.50)); j('meta.L','tibia.L',(1.03,.14,1.27)); j('foot.L','meta.L',(1.03,-.16,.26))
    for k,(dx,a) in enumerate(((0,0),(.0,-24),(.0,24))):
        d=rz(a)@A(0,-1,0); j('toe%d.L'%(k+1),'foot.L',A(1.03,-.16,.20)+d*.30); j('nail%d.L'%(k+1),'toe%d.L'%(k+1),A(1.03,-.16,.14)+d*(.72 if k==0 else .64))
j('ramp1','hips',(0,-2.60,3.01)); j('ramp2','ramp1',(0,-2.637,4.21)); j('topmount','hips',(0,-.35,4.72)); j('dash','hips',(.37,-2.36,3.05)); j('tailtip','tail12',tuple(TEND))
for n in list(J):
    if n.endswith('.L'): p,q=J[n]; J[flipname(n)]=(flipname(p),q*A(-1,1,1))
P=lambda n: J[n][1]
# ---- body shapes ----
def sec(w,ht,hb,k=1.,sp=.16): return [(0,ht),(sp*w/.9,ht*.985),(.62*w,ht*.74*k),(.97*w,ht*.22),(1.0*w,-hb*.18),(.80*w,-hb*.62),(.42*w,-hb*.93),(0,-hb)]
TORSO=Cage([((0,1.62,3.74),0,sec(.36,.46,.44)),((0,1.05,3.76),0,sec(.50,.70,.60)),((0,.35,3.76),0,sec(.60,.92,.78)),((0,-.45,3.74),0,sec(.68,1.0,.90)),((0,-1.15,3.72),0,sec(.80,1.03,.98)),
  ((0,-1.95,3.76),-4,sec(.92,1.04,1.06,1.05)),((0,-2.60,3.84),-12,sec(.88,.98,1.02,1.06)),((0,-3.10,4.00),-26,sec(.72,.80,.86)),((0,-3.46,4.22),-36,sec(.57,.64,.66)),((0,-3.70,4.40),-40,sec(.50,.56,.56))],soft=.022)
SPL=TORSO.s_y(-1.15)
def nsec(w,ht,hb): return [(0,ht),(.14*w/.4,ht*.98),(.70*w,ht*.62),(w,0.0),(.86*w,-hb*.55),(.45*w,-hb*.93),(0,-hb)]
NECK=Cage([((0,-3.44,4.20),-38,nsec(.54,.60,.62)),((0,-3.80,4.51),-42,nsec(.48,.54,.54)),((0,-4.12,4.80),-41,nsec(.44,.49,.49)),((0,-4.40,5.02),-32,nsec(.42,.46,.46)),((0,-4.68,5.15),-14,nsec(.42,.44,.44))],soft=.03)
def tsec(w,ht,hb): return [(0,ht),(.16*w,ht*.97),(.72*w,ht*.52),(w,-.02*hb),(.78*w,-hb*.58),(.34*w,-hb*.95),(0,-hb)]
TAIL=Cage([((0,y,tz(y)),0,tsec(w,h,b)) for y,w,h,b in ((1.10,.52,.62,.60),(1.9,.42,.50,.48),(2.9,.33,.39,.36),(4.0,.235,.28,.26),(5.2,.145,.18,.17),(6.2,.075,.10,.09),(6.72,.035,.05,.045))],soft=.03)
# skull, built level (snout toward -Y) at the head joint; (forward distance, points)
SK=[(.00,[(0,.36),(.20,.35),(.33,.24),(.37,.08),(.40,-.12),(.36,-.30),(.0,-.30)]),(.24,[(0,.455),(.24,.45),(.42,.33),(.43,.16),(.49,-.05),(.44,-.31),(0,-.31)]),(.48,[(0,.485),(.24,.485),(.455,.405),(.365,.21),(.44,.00),(.41,-.29),(0,-.29)]),
    (.70,[(0,.43),(.19,.43),(.42,.385),(.295,.205),(.345,.03),(.345,-.27),(0,-.27)]),(.94,[(0,.375),(.13,.375),(.235,.31),(.25,.17),(.285,.01),(.295,-.26),(0,-.26)]),(1.24,[(0,.345),(.12,.345),(.205,.28),(.235,.13),(.26,-.04),(.265,-.275),(0,-.275)]),
    (1.50,[(0,.315),(.115,.315),(.19,.25),(.22,.10),(.235,-.08),(.23,-.285),(0,-.285)]),(1.69,[(0,.225),(.10,.225),(.165,.17),(.195,.03),(.20,-.12),(.185,-.28),(0,-.28)]),(1.765,[(0,.08),(.07,.08),(.12,.04),(.15,-.05),(.155,-.15),(.13,-.262),(0,-.262)])]
SKULL=Cage([((0,-f,0),0,q) for f,q in SK],soft=.016)
JW=[(.02,[(.36,-.24),(.385,-.36),(.33,-.54),(.0,-.56)]),(.26,[(.395,-.315),(.42,-.44),(.35,-.635),(0,-.655)]),(.60,[(.335,-.33),(.355,-.44),(.28,-.62),(0,-.64)]),(1.00,[(.25,-.32),(.27,-.42),(.21,-.555),(0,-.575)]),(1.36,[(.205,-.325),(.225,-.41),(.175,-.525),(0,-.54)]),(1.58,[(.155,-.32),(.17,-.39),(.13,-.485),(0,-.50)]),(1.69,[(.085,-.315),(.095,-.36),(.07,-.42),(0,-.43)])]
JAWC=Cage([((0,-f,0),0,q) for f,q in JW],soft=.02,half=False)
HM=M4(rx(4)*HS,(0,*HEAD))   # the head's own space -> resting place (nose a little down)
for c in(SKULL,JAWC): c.P=ap(HM,c.P); c.N=nrm(c.N@HM[:3,:3].T); c.du*=HS; c.dv*=HS; c.C=ap(HM,c.C)
def H(x,f,h): return ap(HM,A(x,-f,h))
# legs: closed rings of points round a line from joint to joint
def limb(a,b,fw,st,soft=.03):
    """st: (part of the way, [(out, forward)...]) ; fw = which way is forward"""
    a=np.asarray(a,float); b=np.asarray(b,float); d=nrm(b-a); f=nrm(np.asarray(fw,float)-d*(np.asarray(fw,float)@d)); o=np.cross(f,d); o=o if o[0]>0 else -o; R=np.stack([o,f,d],1); L=np.linalg.norm(b-a)
    c=Cage([((0,0,t*L),90,[(x,-y) for x,y in q]) for t,q in st],soft=soft,half=False,ring=True); sg=np.array([1,1,1]); c.P=a+(c.P*sg)@R.T; c.N=c.N@R.T; c.C=a+c.C@R.T; m=c.P.mean(1,keepdims=True); 
    if np.mean(np.sum((c.P-m)*c.N,2))<0: c.N=-c.N; c.flip=not c.flip
    c.R=R; return c
