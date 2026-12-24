# The Loft (Heartbeat Homes): its furniture, shaped again piece by piece from the numbers in projects/homes/blender/loft.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
def mats():
    M('boucle',.95,var=.16,vs=70,var2=((.80,.76,.69),.45,.75,24),bump=.5,bs=170,bd=.004); M('walnut',.42,var=.30,vs=7,stretch=(1,8,8)); M('walnutx',.42,var=.30,vs=7,stretch=(8,1,8)); M('brass',.28,1,var=.05,vs=20); M('trav',.5,var=.14,vs=9,stretch=(1,1,6),var2=((.50,.42,.32),.56,.70,22)); M('bsteel',.38,.7,var=.06,vs=20); M('led',.4,emit=1.6); M('seam',.9); M('pu',.42,var=.10,vs=40); M('plastic',.45,var=.05,vs=30)
def pad(k,a,b,r=.05,seg=3): k.rbox([(a[i]+b[i])/2 for i in range(3)],[abs(b[i]-a[i]) for i in range(3)],r,seg)
BO='#b7ab98'
@thing('loft-corner-sofa',(-.55,-1.4,.85),size=2048,shelf=512,tris_max=5000,normal=True,ao_dist=.3)
def a():
    """page: x 2.6-5.05, y 2.55-7.35 with its back along x=5. here: long side along x, seat faces the visitor (-y), the chaise comes forward on the left"""
    mats(); k=S('b'); k.m('boucle',BO); L=4.8; D=1.15
    # local: u along the sofa (0..L), v depth from the back (0) to the front
    B=lambda u0,u1,v0,v1,z0,z1,r=.05,s=3: pad(k,(u0-L/2,-v1+D,z0),(u1-L/2,-v0+D,z1),r,s)
    B(0.02,L-.02,.05,D,.09,.40,.05); B(0,1.02,D-.12,2.45,.09,.40,.06); B(0.02,L-.02,0,.30,.36,.93,.07)
    B(0,.24,0,2.0,.10,.70,.07) ; B(L-.28,L,0,D+.02,.09,.68,.07)
    B(.26,1.0,.34,2.43,.40,.57,.065)
    for i in range(3): u=1.03+i*1.16; B(u,u+1.14,.36,D+.02,.40,.58,.065)
    for i in range(3): u=1.03+i*1.16; k.rbox((u+.57-L/2,D-.40,.79),(1.06,.24,.46),.095,3,Matrix.Rotation(math.radians(-11),4,'X'))
    k.rbox((.64-L/2,D-.40,.78),(.70,.24,.44),.095,3,Matrix.Rotation(math.radians(-11),4,'X'))
    # two loose cushions and a throw over the chaise, walnut plinth feet
    k.m('boucle','#8c4a34'); k.rbox((L/2-.62,D-.63,.80),(.46,.16,.44),.075,3,Matrix.Rotation(math.radians(-22),4,'X')@Matrix.Rotation(math.radians(9),4,'Y')); k.m('boucle','#46586a'); k.rbox((1.25-L/2,D-.60,.79),(.44,.15,.42),.07,3,Matrix.Rotation(math.radians(-20),4,'X')@Matrix.Rotation(math.radians(-12),4,'Y'))
    P=[]
    for i in range(9):
        t=i/8; x=.20-L/2+t*.86; P.append([(x,-1.95+D+.02*math.sin(t*9),.30),(x,-1.96+D,.45),(x,-1.90+D,.585+.006*math.sin(t*14)),(x,-1.70+D,.592+.006*math.sin(t*11)),(x,-1.50+D-.02*math.sin(t*7),.585),(x,-1.49+D-.02*math.sin(t*7),.575)][2:])
    k.m('boucle','#c9a25a'); k.grid(P)
    k.m('bsteel','#1c1a18')
    for u,v in ((.12,.15),(.12,2.35),(.92,2.35),(L-.14,.15),(L-.14,1.05),(2.4,.15),(2.4,1.05)): k.cyl((u-L/2,D-v,0),(u-L/2,D-v,.10),.022,.028,10)
    return [k.build(sharp=60)]
@thing('loft-arc-lamp',(-.6,-1.5,.35),1.05,size=1024,shelf=256,ao_dist=.2)
def a():
    mats(); k=S('b'); k.m('trav','#b9a78a'); k.turn([(0,0),(.205,0),(.215,.012),(.215,.052),(.205,.064),(0,.064)],(.75,0,0),seg=36)
    k.m('brass','#c99a4a'); k.turn([(.034,.064),(.034,.085),(.018,.098),(.018,.30)],(.75,0,0),seg=14)
    pts=[(.75,0,.25),(.75,0,.9),(.735,0,1.5),(.62,0,1.98),(.30,0,2.20),(-.15,0,2.24),(-.52,0,2.14),(-.72,0,2.02)]
    k.pipe(pts,.014,10,sub=5); k.turn([(.0,.02),(.02,.02),(.028,-.02),(.028,-.05),(0,-.05)],(-.72,0,2.03),seg=12)
    prof=[(.028,.165),(.12,.155),(.215,.115),(.278,.045),(.300,-.035),(.302,-.045),(.294,-.045),(.270,.035),(.21,.10),(.12,.138),(.0,.145)]
    k.turn(prof,(-.72,0,1.83),seg=36,look=lambda i,j:('brass','#c99a4a') if i<6 else ('satin','#f3e2bd')); k.m('led','#ffd79a'); k.ball((-.72,0,1.885),.062,14,10)
    return [k.build(sharp=50)]
@thing('loft-ring-lamp',(-.5,-1.5,.42),1.05,size=1024,shelf=256,ao_dist=.15)
def a():
    mats(); k=S('b'); n=56; k.m('brass','#c99a4a'); R=1.1
    k.pipe([(R*math.cos(i/n*T),R*math.sin(i/n*T),.055) for i in range(n)],.045,8,closed=True,ratio=.85); k.m('led','#ffcb86'); k.pipe([(R*math.cos(i/n*T),R*math.sin(i/n*T),.022) for i in range(n)],.034,8,closed=True,ratio=.8)
    k.m('bsteel','#2a2724')
    for i in range(3): a_=i*T/3+.4; k.pipe([(R*math.cos(a_),R*math.sin(a_),.09),(.09*math.cos(a_),.09*math.sin(a_),1.36)],.0045,6); k.m('brass','#c99a4a'); k.cyl((R*math.cos(a_),R*math.sin(a_),.085),(R*math.cos(a_),R*math.sin(a_),.13),.014,.009,10); k.m('bsteel','#2a2724')
    k.m('brass','#c99a4a'); k.turn([(0,1.35),(.15,1.35),(.155,1.36),(.155,1.395),(.15,1.40),(0,1.40)],seg=28)
    return [k.build(sharp=50)]
def screen_pic(kind,out,w,h):
    ex={'c':"""
import random as R,math; R.seed(4)
for y in range(h): t=y/h; d.line([(0,y),(w,y)],fill=(int(22+40*t),int(18+20*t),int(52+50*t)))
for i in range(90): x,y=R.random()*w,R.random()*h*.6; d.ellipse([x,y,x+3,y+3],fill=(230,220,255))
d.ellipse([w*.62,h*.16,w*.80,h*.16+w*.18],fill=(255,196,140))
for k,c in enumerate([(70,44,110),(48,30,84),(30,20,58)]):
    pts=[(0,h)]+[(x,h*(.55+.13*k)-60*math.sin(x/90+k*2)-30*math.sin(x/37+k)) for x in range(0,w+20,20)]+[(w,h)]; d.polygon(pts,fill=c)
d.rectangle([24,24,300,64],fill=(255,60,130)); d.text((40,28),'LIVE  THE LOFT',font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',30),fill='white')
""",'l':"""
import random as R; R.seed(8)
d.rectangle([0,0,w,46],fill=(40,42,60)); f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',26); d.text((18,8),'CHAT',font=f,fill=(255,120,180)); g=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',24)
for i in range(9):
    y=64+i*(h-70)/9; c=R.choice([(120,220,255),(255,150,210),(190,150,255),(255,210,120)]); d.ellipse([16,y,44,y+28],fill=c); d.rectangle([58,y+3,58+R.randint(90,190),y+13],fill=c); d.rectangle([58,y+18,58+R.randint(160,360),y+27],fill=(170,172,190))
""",'r':"""
import random as R,math; R.seed(2)
d.rectangle([0,0,w,46],fill=(40,42,60)); f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',26); d.text((18,8),'SOUND',font=f,fill=(120,230,255))
for r in range(4):
    y0=66+r*(h-80)/4; 
    for x in range(20,w-20,7): a=(h-110)/9*abs(math.sin(x/23+r)*math.sin(x/61+r*2))*R.uniform(.5,1); y=y0+(h-110)/9; d.line([(x,y-a),(x,y+a)],fill=[(120,230,255),(255,120,190),(190,150,255),(255,205,120)][r],width=4)
"""}[kind]; return text([],w,h,out,bg='#1b1c28',extra=ex)
@thing('loft-streaming-desk',(-.5,-1.45,.75),1.08,size=2048,shelf=640,ao_dist=.2)
def a():
    mats(); k=S('b'); W=2.4; D=.83
    k.m('walnut','#5a3822'); k.rbox((0,0,.74),(W,D,.04),.006,1); k.m('bsteel','#201f21')
    for s in (-1,1):
        x=s*(W/2-.12); [k.box(x,y,0,.05,.05,.72) for y in (-.36,.36)]; k.box(x,0,0,.05,.70,.04); k.box(x,0,.68,.05,.70,.04)
    k.box(0,.36,.60,W-.24,.02,.12); k.m('led','#27d8ff'); k.box(0,D/2+.004,.722,W,.008,.02)
    # monitors: a wide one and two at the sides, turned in a little
    def mon(x,y,z,w,h,rz,pic,nm):
        k.stack.append(k.stack[-1]@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')); M(nm,.3,img=pic,emit=.75); k.m('plastic','#17171a'); k.rbox((0,.022,0),(w+.03,.04,h+.03),.012,2); k.rbox((0,.055,0),(w*.45,.05,h*.45),.02,2); k.m(nm); k.face([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,0),(1,0),(1,1),(0,1)])
        k.m('bsteel','#201f21'); k.cyl((0,.10,.76-z),(0,.10,0),.018,.018,10); k.box(0,.085,-.03,.06,.05,.06); k.rbox((0,.08,.766-z),(.24,.18,.012),.005,1); k.stack.pop()
    mon(0,.20,1.27,1.06,.58,0,screen_pic('c','scr_c.png',1280,700),'sc'); mon(-.86,.10,1.21,.60,.40,32,screen_pic('l','scr_l.png',720,480),'sl'); mon(.86,.10,1.21,.60,.40,-32,screen_pic('r','scr_r.png',720,480),'sr')
    # microphone on its arm, keyboard, mouse, headphones, mug
    k.m('bsteel','#2a292c'); k.cyl((-.56,-.02,.76),(-.56,-.02,.80),.035,.03,14); k.pipe([(-.56,-.02,.80),(-.62,.0,1.02),(-.42,-.14,1.13),(-.36,-.20,1.09)],.009,7,sub=4); k.m('plastic','#3a3a40'); k.turn([(0,-.085),(.03,-.085),(.036,-.07),(.036,.02),(.04,.03),(.04,.075),(.028,.10),(0,.105)],(-.35,-.21,1.06),axis=(.10,-.35,.93),seg=14); k.m('brass','#c99a4a'); k.turn([(.0415,.024),(.0415,.032)],(-.35,-.21,1.06),axis=(.10,-.35,.93),seg=14)
    kp=text([],900,300,'keys.png',bg='#141417',extra="""
import colorsys
rows=[15,14,13,12]
for r,n in enumerate(rows):
    kw=(w-24)/n
    for i in range(n): c=tuple(int(v*255) for v in colorsys.hsv_to_rgb((i/n*.55+.5+r*.03)%1,.55,.95)); x=12+i*kw; y=12+r*56; d.rounded_rectangle([x+1,y+1,x+kw-3,y+51],6,fill=c); d.rounded_rectangle([x+4,y+4,x+kw-6,y+48],5,fill=(38,38,44))
for a,b in ((0,.10),(.11,.21),(.22,.68),(.69,.79),(.80,.90),(.91,1)): d.rounded_rectangle([12+a*(w-24),238,12+b*(w-24)-4,288],6,fill=(120,90,220)); d.rounded_rectangle([15+a*(w-24),241,9+b*(w-24)-4,285],5,fill=(38,38,44))
"""); M('keys',.55,img=kp); k.m('plastic','#17171a'); k.rbox((-.02,-.17,.771),(.46,.16,.022),.006,1); k.m('keys'); k.face([(-.245,-.245,.7825),(.205,-.245,.7825),(.205,-.095,.7825),(-.245,-.095,.7825)],[(0,0),(1,0),(1,1),(0,1)])
    k.m('seam','#2b2540'); k.box(.42,-.17,.76,.34,.26,.003); k.m('plastic','#e9e6e0'); k.ball((.40,-.17,.772),(.030,.052,.020),14,8)
    k.m('plastic','#ff5f98'); k.pipe([(.80+.085*math.cos(a_),-.17,.80+.085*math.sin(a_)) for a_ in [math.pi*i/10 for i in range(11)]],.009,7,ratio=1.6); [k.rbox((.80+s*.085,-.17,.80),(.035,.07,.08),.016,2) for s in (-1,1)]
    k.m('plastic','#c9a25a'); k.turn([(0,.76),(.038,.76),(.042,.77),(.042,.85),(.038,.85),(.036,.775),(0,.775)],(-.86,-.20,0),seg=18); k.pipe([(-.90,-.20,.83),(-.93,-.20,.815),(-.93,-.20,.79),(-.90,-.20,.78)],.006,6,sub=2)
    # the honeycomb lights from the wall behind it, on a slim back bar
    k.m('bsteel','#201f21'); [k.box(x,D/2-.02,.76,.03,.03,1.02) for x in (-.62,.62)]
    for x,z,c in ((-.62,1.92,'#27d8ff'),(-.31,2.10,'#a15bff'),(0,1.92,'#ff3f9a'),(.31,2.10,'#27d8ff'),(.62,1.92,'#a15bff'),(-.31,1.74,'#ff3f9a'),(.31,1.74,'#a15bff')):
        z-=.05; h6=[(x+.172*math.cos(i*T/6),z+.172*math.sin(i*T/6)) for i in range(6)]; k.m('plastic','#d9d6d0'); y=D/2-.035
        k.prism([(p,q) for p,q in h6],y,y+.025,'y') if 0 else k.turn([(0,.03),(.178,.03),(.178,0),(.165,-.006),(0,-.006)],(x,y,z),axis=(0,1,0),seg=6); k.m('led',c); k.turn([(0,-.0085),(.158,-.0085)],(x,y,z),axis=(0,1,0),seg=6)
    return [k.build(sharp=40)]
@thing('loft-gaming-chair',(-.7,-1.45,.45),1.08,size=1024,shelf=384,ao_dist=.2,normal=False)
def a():
    mats(); k=S('b'); k.m('pu','#e6ddcc'); Z=.0
    k.rbox((0,-.02,.485),(.50,.50,.10),.045,3); k.m('pu','#22242b'); [k.rbox((s*.235,-.03,.505),(.09,.50,.12),.042,3,Matrix.Rotation(math.radians(-s*14),4,'Y')) for s in (-1,1)]
    tilt=Matrix.Translation((0,.24,.56))@Matrix.Rotation(math.radians(-10),4,'X'); k.stack.append(tilt)
    # shell of the back: wide at the shoulders, two harness holes
    prof=[(0,.19),(.12,.215),(.30,.235),(.46,.265),(.60,.245),(.72,.175),(.83,.150),(.88,.12)]; P=[]
    for z,w in prof:
        n=16; P.append([(w*math.copysign(abs(math.cos(a_))**.75,math.cos(a_)),.0+.050*math.copysign(abs(math.sin(a_))**.7,math.sin(a_))-(.045 if abs(math.cos(a_))>.7 else 0),z) for a_ in [i/n*T for i in range(n)]])
    k.m('pu','#22242b'); k.grid(P,cv=True,cap=(True,True)); k.m('pu','#e6ddcc'); k.rbox((0,-.048,.30),(.27,.05,.52),.022,3); k.rbox((0,-.060,.72),(.24,.075,.15),.034,3); k.rbox((0,-.080,.16),(.30,.075,.18),.036,3)
    k.m('led','#ff4f98'); [k.pipe([(s*(w-.012),-.052,z) for z,w in prof[1:6]],.0045,6,sub=3) for s in (-1,1)]; k.stack.pop()
    # base
    k.m('bsteel','#26262a'); k.rbox((0,.0,.415),(.26,.30,.04),.012,1); k.cyl((0,0,.12),(0,0,.41),.028,.024,14); k.m('chrome','#d5d8dc'); k.cyl((0,0,.24),(0,0,.40),.016,.016,12)
    for i in range(5):
        a_=i*T/5+.3; c,s=math.cos(a_),math.sin(a_); k.m('bsteel','#26262a'); k.pipe([(0,0,.115),(c*.15,s*.15,.112),(c*.31,s*.31,.078)],[.030,.026,.017],8,ratio=.8); k.m('plastic','#141416'); k.cyl((c*.31,s*.31,.045),(c*.31,s*.31,.085),.010,.010,8)
        for q in (-1,1): cc=(c*.31-s*q*.016,s*.31+c*q*.016,.030); k.turn([(0,-.011),(.026,-.011),(.030,-.004),(.030,.004),(.026,.011),(0,.011)],cc,axis=(-s,c,0),seg=14)
    for s in (-1,1): k.m('bsteel','#26262a'); k.pipe([(s*.20,.05,.44),(s*.315,.05,.45),(s*.315,.03,.66)],.016,8,sub=3); k.m('pu','#22242b'); k.rbox((s*.315,-.03,.685),(.085,.27,.035),.015,2)
    k.m('bsteel','#26262a'); k.pipe([(.19,.02,.41),(.30,-.03,.405)],.006,6); [k.pipe([(s*.20,.17,.45),(s*.235,.25,.50),(s*.20,.275,.62)],.018,7,sub=2,ratio=.6) for s in (-1,1)]
    return [k.build(sharp=48)]
@thing('loft-heartbeat-neon',(-.35,-1.5,.18),1.05,size=1024,shelf=384,ao_dist=.1)
def a():
    """the pink HEARTBEAT sign over the television wall, as real bent glass on a clear board"""
    mats(); k=S('b'); W=2.5; H=.62; LET={'H':[[(0,0),(0,1)],[(.6,0),(.6,1)],[(0,.5),(.6,.5)]],'E':[[(.58,0),(0,0),(0,1),(.58,1)],[(0,.52),(.48,.52)]],'A':[[(0,0),(.32,1),(.64,0)],[(.12,.36),(.52,.36)]],'R':[[(0,0),(0,1),(.36,1),(.56,.88),(.58,.74),(.50,.56),(.34,.48),(0,.48)],[(.30,.48),(.62,0)]],'T':[[(0,1),(.64,1)],[(.32,1),(.32,0)]],'B':[[(0,0),(0,1),(.34,1),(.52,.88),(.52,.66),(.34,.54),(0,.54)],[(.34,.54),(.56,.42),(.58,.14),(.38,0),(0,0)]]}
    k.m('plastic','#2a1720'); k.rbox((0,.03,H/2),(W,.02,H),.008,1); h=.30; s=.27; x=-(9*s-.11)/2; k.m('led','#ff3f97')
    for ch in 'HEARTBEAT':
        for st in LET[ch]:
            pts=[(x+px*h*.56,-.012,.16+pz*h) for px,pz in st]; k.m('led','#ff3f97'); k.pipe(pts,.0095,8,sub=2 if len(pts)>4 else 0)
            k.m('plastic','#e8e2d8'); [k.cyl((p[0],-.012,p[2]),(p[0],.022,p[2]),.0065,.0065,6) for p in (pts[0],pts[-1])]
        x+=s
    k.m('brass','#c99a4a'); [k.cyl((sx*(W/2-.05),.012,z),(sx*(W/2-.05),.022,z),.012,.012,12) for sx in (-1,1) for z in (.05,H-.05)]
    return [k.build(sharp=50)]
if __name__=='__main__': main('loft')
