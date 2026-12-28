# The robot flyer: a giant pterosaur, 10.6 m of wings, stands about 4.5 m tall on folded wings and small legs. Same kit as the T. rex.
# At rest the wings are open and flat, the body level. Blender space: Z up, faces -Y, metres. Left = +X, the right is mirrored.
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
J={}
def j(n,parent,p): J[n]=(parent,A(*p))
def lerp(a,b,t): return np.asarray(a,float)+(np.asarray(b,float)-np.asarray(a,float))*t
j('root',None,(0,0,0)); j('hips','root',(0,.10,2.20))
# neck: six joints, a slow S
NA=[28,38,45,45,38,28]; NL=.335; q=[(-1.42,2.38)]
for a in NA: q.append((q[-1][0]-NL*math.cos(math.radians(a)),q[-1][1]+NL*math.sin(math.radians(a))))
NK=q[:6]; HEAD=q[6]
for i,(y,z) in enumerate(NK): j('neck%d'%(i+1),'hips' if i==0 else 'neck%d'%i,(0,y,z))
j('head','neck6',(0,*HEAD)); HM=M4(rx(4),(0,*HEAD))   # the head's own space -> resting place (beak a little down)
def H(x,f,h): return ap(HM,A(x,-f,h))
j('jaw','head',H(0,.10,-.20))
j('tail1','hips',(0,1.20,2.25)); j('tail2','tail1',(0,1.52,2.27)); TEND=A(0,1.86,2.29)
# legs
j('femur.L','hips',(.36,.60,2.04)); j('tibia.L','femur.L',(.50,.06,1.49)); j('meta.L','tibia.L',(.50,.57,.71)); j('foot.L','meta.L',(.50,.36,.19))
for k,a in enumerate((0,-26,26)):
    d=rz(a)@A(0,-1,0); j('toe%d.L'%(k+1),'foot.L',A(.50,.36,.145)+d*.21); j('nail%d.L'%(k+1),'toe%d.L'%(k+1),A(.50,.36,.10)+d*(.50 if k==0 else .45))
# wings. WZ = the height of the open wing
WZ=2.42; S_,E_,W_,K_=A(.60,-.62,WZ),A(1.31,-.20,WZ),A(2.33,-.63,WZ),A(3.23,-.60,WZ); F2,F3,F4,FT=A(3.98,-.42,WZ),A(4.56,-.15,WZ),A(5.00,.17,WZ),A(5.28,.52,WZ)
j('hum.L','hips',S_); j('fore.L','hum.L',E_); j('mc.L','fore.L',W_); j('fin1.L','mc.L',K_); j('fin2.L','fin1.L',F2); j('fin3.L','fin2.L',F3); j('fin4.L','fin3.L',F4)
HAND=K_+A(.03,-.15,0); SOLE=K_+A(.215,-.20,0)   # the sole looks outward while the wing is open
j('hand.L','mc.L',HAND)
for k,dz in enumerate((0,-.075,.075)): j('hcl%d.L'%(k+1),'hand.L',HAND+A(.115,-.17-(0 if k else .02),dz))
# ribs: (bone they hinge on, root, tip, how much they arch up)
RIBS=[('hips',A(.52,-.34,WZ),A(.47,1.34,WZ),.05),('hum.L',lerp(S_,E_,.60),A(1.03,1.26,WZ),.075),('fore.L',lerp(E_,W_,.03),A(1.57,1.27,WZ),.085),('fore.L',lerp(E_,W_,.52),A(2.10,1.15,WZ),.085),
      ('mc.L',lerp(W_,K_,.05),A(2.62,1.04,WZ),.080),('mc.L',lerp(W_,K_,.50),A(3.09,.94,WZ),.075),('mc.L',lerp(W_,K_,.90),A(3.53,.86,WZ),.070),('fin1.L',lerp(K_,F2,.50),A(3.95,.80,WZ),.060),
      ('fin2.L',lerp(F2,F3,.06),A(4.33,.765,WZ),.050),('fin2.L',lerp(F2,F3,.72),A(4.66,.75,WZ),.040),('fin3.L',lerp(F3,F4,.52),A(4.93,.745,WZ),.030),('fin4.L',lerp(F4,FT,.14),A(5.14,.735,WZ),.018)]
NR=len(RIBS)
def ribcurve(i,s,dz=0.):
    """points along rib i (s 0..1): a slow bend toward the tip of the wing and an arch, like the top of a wing. rib NR = the last finger itself"""
    s=np.atleast_1d(np.asarray(s,float))[:,None]
    if i==NR: a,b=RIBS[NR-1][1],FT; return a+(b-a)*s+A(0,0,1)*(.012*4*s*(1-s)+dz)
    _,a,b,ar=RIBS[i]; d=b-a; L=np.linalg.norm(d); o=nrm(np.cross(d,(0,0,1))); bow=0. if i==0 else .035*L
    return a+d*s+o*(bow*4*s*(1-s))+A(0,0,1)*(ar*3.2*s*np.maximum(1-s,0)**1.25+dz)
for i,(b,a,t,_) in enumerate(RIBS): j('rib%d.L'%i,b,a)
def midcurve(i,s,dz=0.): return (ribcurve(i,s,dz)+ribcurve(i+1,s,dz))/2
for i in range(NR): j('fold%d.L'%i,'hips',midcurve(i,0)[0])
# the small skin in front of the elbow: a cable from the body to the wrist, three loose points on it
PA,PB=A(.44,-.96,WZ-.02),W_+A(-.10,-.13,0); PROU=(.25,.5,.75)
def cable(u): u=np.atleast_1d(np.asarray(u,float))[:,None]; return PA+(PB-PA)*u+A(0,.16,0)*(4*u*(1-u))
for i,u in enumerate(PROU): j('pro%d.L'%(i+1),'hips',cable(u)[0])
# jets are fixed; guns turn
j('gun.L','hips',(.50,-1.00,1.82)); j('barrel.L','gun.L',(.50,-1.16,1.82)); SEAT=A(0,-.40,2.985)
for n in list(J):
    if n.endswith('.L'): p,q=J[n]; J[flipname(n)]=(flipname(p),q*A(-1,1,1))
P=lambda n: J[n][1]
def bolts(g,c,d,R,cnt,r=.014,h=.012,mat='steel',a0=0,**k):
    if DET_()<1 and r<.017: return
    B=basis(d); c=np.asarray(c,float)
    for i in range(cnt): a=2*math.pi*i/cnt+a0; g.lathe(c+B[:,:2]@A(math.cos(a),math.sin(a))*R,d,[(-.002,r),(h,r*.78)],5,mat,cap=(0,1),**k)
DET_=lambda: kit.DET
def drum(g,c,d,r,w,mat='steel',n=None,bolt=0,core='dark',cap2=None,**k):
    """a round joint housing on axis d (a lighter one than the kit's: this robot has about 70 of them)"""
    c=np.asarray(c,float); d=nrm(d); q=c-d*w/2; n=24 if r>.12 else 20 if r>.085 else 16 if r>.055 else 12
    if kit.DET<1: return g.lathe(q,d,[(0,r*.8),(w*.10,r),(w*.90,r),(w,r*.8)],10 if r<.085 else 14,mat,**k)
    if r<.055: g.lathe(q,d,[(0,r*.84),(w*.10,r),(w*.90,r),(w,r*.84)],n,mat,**k); [g.lathe(c+e*d*w/2,e*d,[(0,r*.42),(.008,r*.34)],6,cap2 or core,cap=(0,1),**k) for e in(-1,1)]; return
    g.lathe(q,d,[(0,r*.52),(0,r*.87),(w*.07,r*.98),(w*.20,r*.98),(w*.23,r*.90),(w*.77,r*.90),(w*.80,r*.98),(w*.93,r*.98),(w,r*.87),(w,r*.52)],n,mat,cap=(0,0),**k)
    for e in(-1,1):
        p=c+d*e*w/2; g.lathe(p-d*e*.012,d*e,[(.012,r*.52),(0,r*.50),(.004,r*.36),(.022,r*.30)],n//2+4,core,cap=(0,1),**k); g.lathe(p+d*e*.008,d*e,[(0,r*.17),(.012,r*.13)],6,cap2 or 'steel',cap=(0,1),**k)
        if bolt and r>.08: bolts(g,p,d*e,r*.70,6 if r<.12 else 8,r=max(.007,r*.055),h=max(.006,r*.05),**k)
# ---- body shapes ----
def sec(w,ht,hb,k=1.,sp=.16,v=0.): return [(0,ht),(sp*w/.9,ht*.985),(.62*w,ht*.76*k),(.97*w,ht*.26),(1.0*w,-hb*.16),(.82*w-v*w,-hb*.60),(.42*w-v*w*1.1,-hb*.92),(0,-hb)]
TORSO=Cage([((0,1.34,2.26),0,sec(.150,.16,.15)),((0,1.04,2.25),0,sec(.25,.26,.26)),((0,.62,2.23),0,sec(.355,.36,.37)),((0,.15,2.21),0,sec(.45,.45,.48,v=.03)),((0,-.35,2.20),0,sec(.53,.50,.59,v=.07)),
  ((0,-.80,2.22),-4,sec(.545,.49,.62,v=.10)),((0,-1.12,2.28),-13,sec(.47,.43,.53,v=.08)),((0,-1.36,2.37),-23,sec(.355,.35,.40,v=.03)),((0,-1.54,2.45),-30,sec(.285,.30,.33))],soft=.022)
def nsec(w,ht,hb): return [(0,ht),(.35*w,ht*.98),(.76*w,ht*.62),(w,0.0),(.86*w,-hb*.55),(.45*w,-hb*.93),(0,-hb)]
_n=[(NK[0][0]+.06,NK[0][1]-.03)]+[tuple(p) for p in NK[1:]]+[tuple(HEAD),(HEAD[0]-.10,HEAD[1]+.03)]; _a=[-28,-33,-41,-45,-41,-33,-20,-6]; _w=[(.285,.30,.33),(.255,.27,.29),(.225,.24,.25),(.200,.215,.225),(.185,.20,.205),(.175,.19,.195),(.170,.185,.185),(.165,.18,.175)]
NECK=Cage([((0,*p),a,nsec(*w)) for p,a,w in zip(_n,_a,_w)],soft=.03)
TAIL=Cage([((0,y,z),0,[(0,h),(.30*w,h*.97),(.74*w,h*.60),(w,0),(.80*w,-h*.58),(.36*w,-h*.95),(0,-h)]) for y,z,w,h in ((1.12,2.25,.23,.24),(1.36,2.262,.165,.165),(1.60,2.275,.115,.110),(1.80,2.287,.070,.066),(1.90,2.292,.035,.035))],soft=.03)
SK=[(.00,[(0,.170),(.070,.165),(.135,.11),(.165,.02),(.17,-.07),(.15,-.16),(0,-.16)]),(.22,[(0,.255),(.075,.250),(.155,.18),(.185,.06),(.192,-.06),(.172,-.175),(0,-.175)]),(.46,[(0,.285),(.070,.280),(.150,.205),(.168,.09),(.188,-.04),(.170,-.170),(0,-.170)]),
    (.76,[(0,.245),(.055,.240),(.112,.172),(.138,.06),(.156,-.05),(.148,-.156),(0,-.156)]),(1.12,[(0,.180),(.042,.175),(.085,.118),(.108,.03),(.122,-.055),(.118,-.146),(0,-.146)]),(1.58,[(0,.098),(.030,.094),(.058,.052),(.075,-.012),(.086,-.07),(.084,-.137),(0,-.137)]),
    (2.02,[(0,.005),(.018,.001),(.036,-.022),(.047,-.06),(.054,-.095),(.052,-.137),(0,-.137)]),(2.34,[(0,-.085),(.009,-.087),(.018,-.098),(.023,-.113),(.026,-.127),(.024,-.144),(0,-.144)]),(2.45,[(0,-.132),(.004,-.133),(.008,-.137),(.010,-.142),(.010,-.148),(.008,-.154),(0,-.154)])]
JW=[(.02,[(.150,-.170),(.160,-.225),(.130,-.29),(0,-.30)]),(.30,[(.168,-.188),(.174,-.25),(.136,-.33),(0,-.342)]),(.76,[(.146,-.170),(.149,-.228),(.110,-.288),(0,-.302)]),(1.22,[(.108,-.160),(.110,-.205),(.080,-.248),(0,-.262)]),(1.72,[(.070,-.150),(.072,-.180),(.050,-.208),(0,-.217)]),(2.12,[(.040,-.147),(.042,-.163),(.028,-.181),(0,-.187)]),(2.38,[(.013,-.156),(.014,-.162),(.009,-.169),(0,-.172)])]
SKULL=Cage([((0,-f,0),0,q) for f,q in SK],soft=.016); JAWC=Cage([((0,-f,0),0,q) for f,q in JW],soft=.02,half=False)
# crest: a tall thin fin swept back over the neck. (forward, bottom, top, half thickness)
CR=[(1.30,.125,.160,.014),(1.02,.150,.262,.024),(.72,.17,.385,.032),(.42,.17,.505,.038),(.12,.14,.610,.041),(-.18,.17,.695,.041),(-.48,.29,.760,.038),(-.80,.450,.805,.032),(-1.10,.62,.830,.024),(-1.34,.765,.842,.013)]
CREST=Cage([((0,-f,(b+t)/2),0,[(0,(t-b)/2),(w*.55,(t-b)*.47),(w,(t-b)*.22),(w*1.05,0),(w,-(t-b)*.22),(w*.7,-(t-b)*.46),(0,-(t-b)/2)]) for f,b,t,w in CR],soft=.02)
for c in(SKULL,JAWC,CREST): c.P=ap(HM,c.P); c.N=nrm(c.N@HM[:3,:3].T); c.C=ap(HM,c.C)
# round shapes about a line. ring: 0 = b side, .25 = u side, .5 = f side, .75 = under
def tube(a,b,u,f,st,soft=.03):
    """st: (part of the way, up, front, under, back) half sizes; u = which way is up, f = front"""
    a=np.asarray(a,float); b=np.asarray(b,float); d=nrm(b-a); L=np.linalg.norm(b-a); u=np.asarray(u,float); u=nrm(u-d*(u@d)); f=np.asarray(f,float); f=nrm(f-d*(f@d)-u*(f@u)); R=np.stack([u,f,d],1)
    ring=lambda U,F,D,B: [(0,-B),(U*.72,-B*.72),(U,0),(U*.74,F*.72),(0,F),(-D*.74,F*.72),(-D,0),(-D*.72,-B*.72)]
    c=Cage([((0,0,t*L),90,[(x,-y) for x,y in ring(U,F,D,B)]) for t,U,F,D,B in st],soft=soft,half=False,ring=True); c.P=a+c.P@R.T; c.N=c.N@R.T; c.C=a+c.C@R.T; m=c.P.mean(1,keepdims=True)
    if np.mean(np.sum((c.P-m)*c.N,2))<0: c.N=-c.N; c.flip=not c.flip
    c.R=R; return c
UP=(0,0,1); FR=(0,-1,0)
HUMC=tube(S_,E_,UP,FR,[(.10,.150,.185,.140,.15),(.30,.165,.200,.150,.16),(.62,.140,.165,.130,.14),(.90,.115,.130,.110,.11)])
FORC=tube(E_,W_,UP,FR,[(.0,.125,.150,.120,.13),(.16,.140,.175,.130,.14),(.45,.125,.150,.118,.13),(.80,.098,.112,.092,.10),(1.,.085,.095,.080,.09)])
MCC=tube(W_,K_,UP,FR,[(.0,.090,.100,.085,.09),(.18,.105,.115,.095,.10),(.55,.092,.100,.085,.09),(.92,.085,.092,.080,.085),(1.,.08,.085,.075,.08)])
FINC=[tube(a,b,UP,FR,[(0,r0*.94,r0*1.05,r0*.86,r0),(.25,r0,r0*1.15,r0*.90,r0),(1.,r1,r1*1.1,r1*.88,r1)]) for a,b,r0,r1 in ((K_,F2,.088,.068),(F2,F3,.068,.053),(F3,F4,.054,.040),(F4,FT,.041,.014))]
def limbring(w,d,wi=None): wi=w*.78 if wi is None else wi; return w,d,wi,d
_l=lambda a,b,st: tube(a,b,(1,0,0),FR,st)
THIGH=_l(P('femur.L'),P('tibia.L'),[(-.20,.10,.15,.07,.13),(.02,.145,.24,.10,.20),(.28,.155,.235,.105,.20),(.65,.125,.160,.095,.15),(1.,.090,.105,.075,.10)])
SHIN=_l(P('tibia.L'),P('meta.L'),[(0,.095,.115,.080,.10),(.16,.105,.125,.085,.135),(.40,.092,.100,.078,.115),(.75,.070,.076,.062,.075),(1.,.066,.070,.058,.066)])
META=_l(P('meta.L'),P('foot.L'),[(0,.070,.076,.060,.07),(.4,.064,.066,.054,.062),(1.,.076,.080,.064,.072)])
JA,JD=A(.355,.34,2.70),nrm(A(.10,1,-.10)); JL=1.02
JETC=tube(JA,JA+JD*JL,UP,(1,0,0),[(0,.170,.170,.170,.170),(.10,.200,.200,.200,.200),(.35,.212,.212,.212,.212),(.70,.185,.185,.185,.185),(1.,.140,.140,.140,.140)])
