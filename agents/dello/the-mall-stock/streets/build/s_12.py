import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; import random
# ---- the smaller worlds: robots, training gadgets, the world printer, the lantern, the Tessera pieces
def mats():
    paint('org',(.72,.34,.055),.35,(.40,.40,.41),.6,1,.2,.03); paint('teal',(.09,.38,.35),.35,(.40,.40,.41),.55); paint('dkm',(.055,.06,.065),.45,(.35,.35,.36),.45,1,.2,0); metal('stl',(.60,.61,.63),.30,.2); metal('cop',(.70,.32,.16),.3,.35); metal('brs',(.72,.50,.20),.28,.3); plain('rub',(.022,.022,.024),.85,0,.2,40)
    light('cyan',(.25,.95,.85),1.2); light('amber',(1,.62,.18),1.1); paint('crm',(.74,.68,.55),.4,(.35,.34,.33),.4,.8,.2); paint('red',(.55,.06,.045),.38,(.40,.39,.38),.5); cloth('canv',(.66,.54,.36),260); paint('slate',(.05,.13,.16),.4,(.40,.40,.41),.55); glassy('gls',(.05,.09,.10),.05)
    for a in 'xyz': wood('pin_'+a,(.55,.36,.19),.55,a,.6); wood('dwd_'+a,(.22,.12,.06),.5,a,.6)
def V3(p): return Vector((p[0],-p[2],p[1]))
class T:
    """shapes given the three.js way (centre, y up, front +z), so the numbers can be copied from the game"""
    def __init__(s): s.k=K('t'); s.o=[]; s.dx=Vector((0,0,0))
    def b(s,m,sx,sy,sz,p,r=.012,seg=0,rx=0,rz=0):
        q=V3(p)+s.dx
        if seg: s.o.append(rbox('r%d'%len(s.o),m,q.x,q.y,q.z-sy/2,sx,sz,sy,r,seg,rx=rx,rz=rz)); return
        s.k.tex(m)
        with s.k.at(q.x,q.y,q.z,rx=rx,rz=rz): s.k.box(0,0,-sy/2,sx,sz,sy,b=min(r,sx*.3,sy*.3,sz*.3))
    def c(s,m,a,b,r0,r1=None,seg=16): s.k.tex(m); s.k.cyl(V3(a)+s.dx,V3(b)+s.dx,r0,r1,seg=seg)
    def s_(s,m,r,p,seg=16): s.k.tex(m); q=V3(p)+s.dx; s.k.lathe([(r*math.sin(i/8*math.pi),-r*math.cos(i/8*math.pi)) for i in range(9)],q.x,q.y,q.z,seg)
    def bolt(s,p,r=.02): s.k.tex('stl'); q=V3(p)+s.dx; s.k.cyl(q,q+Vector((0,-.012,0)),r,seg=6)
    def t(s,m,pts,r,seg=8): s.k.tex(m); s.k.tube([V3(p)+s.dx for p in pts],r,seg)
    def done(s): return [s.k.build(),*s.o]
def ring(k,m,x,y,z,R,r,axis='z',n=28,q=8):
    k.tex(m); k.lathe([(R+r*math.cos(i/q*math.tau),r*math.sin(i/q*math.tau)) for i in range(q+1)],x,y,z,n,axis)
def rvt(id):
    mats(); t=T(); t.dx=Vector((0,0,1.125)); f=t.b
    f('org',.92,.62,.68,(0,.18,0),.14,4); f('dkm',.78,.12,.70,(0,-.13,0),.04,2); f('stl',.62,.06,.03,(0,.12,.355)); [t.bolt((x,y,.348),.026) for x in (-.34,.34) for y in (.03,.24)]
    f('org',.68,.42,.55,(0,.66,0),.12,4); f('dkm',.54,.15,.04,(0,.68,.285),.022,3); f('cyan',.36,.055,.03,(0,.695,.30),.014,3); t.c('dkm',(0,.86,0),(0,.99,0),.09,.07); t.c('stl',(0,.97,0),(.12,1.23,.03),.022,.016,8); t.s_('cyan',.055,(.12,1.24,.03)); [t.bolt((x,.54,.272),.02) for x in (-.27,.27)]
    for s in (-1,1):   # arms: one held up, waving, as it does when you come near
        up=s>0; X=s*.57; Y=.36; t.c('dkm',(X-.08,Y,0),(X+.08,Y,0),.16,seg=20)
        A=lambda p:(X+s*.015+p[0],Y+p[1],p[2])
        if not up: f('org',.18,.48,.20,A((0,-.27,0)),.06,3); t.s_('stl',.105,A((0,-.55,0))); f('dkm',.16,.34,.17,A((0,-.76,.04)),.05,3,rx=-7); f('stl',.20,.13,.16,A((0,-.96,.08)),.04,2); [t.t('dkm',[A((q,-1.0,.10)),A((q,-1.11,.17))],.02,7) for q in (-.065,.065)]
        else:
            f('org',.18,.48,.20,A((.10,-.24,0)),.06,3); t.s_('stl',.105,A((.12,-.50,.02))); o=rbox('fa','dkm',0,0,0,.16,.17,.36,.05,3); o.matrix_world=Matrix.Translation(V3(A((.20,-.32,.16)))+t.dx)@Matrix.Rotation(math.radians(18),4,'Y')@Matrix.Rotation(math.radians(38),4,'X'); t.o.append(o)
            h=A((.27,-.16,.30)); o=rbox('ha','stl',0,0,0,.20,.16,.13,.04,2); o.matrix_world=Matrix.Translation(V3(h)+t.dx)@Matrix.Rotation(math.radians(20),4,'Y')@Matrix.Rotation(math.radians(30),4,'X'); t.o.append(o); [t.t('dkm',[(h[0]+q,h[1]+.05,h[2]+.02),(h[0]+q*1.3+.05,h[1]+.18,h[2]+.07)],.02,7) for q in (-.065,.065)]
        H=(s*.27,-.19); t.s_('stl',.13,(H[0],H[1],0)); f('dkm',.19,.36,.22,(H[0],H[1]-.25,.01),.05,3); t.s_('stl',.105,(H[0],H[1]-.48,0)); f('org',.22,.28,.24,(H[0],H[1]-.65,.04),.05,3); f('rub',.34,.13,.46,(H[0],H[1]-.87,.09),.05,3); f('stl',.29,.018,.03,(H[0],H[1]-.90,.315))
    t.t('cop',[(-.28,.47,-.33),(-.38,.42,-.43),(-.42,.33,-.46),(-.37,.18,-.42),(-.28,.05,-.34)],.018,6)
    p=plane('lab',pic('lab',words('rvt','RVT-01',420,150,(196,186,160),(30,30,30),'arialbd.ttf',.62),.5),0,-.3425,1.125+.30,.35,.12); finish(id,[*t.done(),p],size=1024,shelf=512,ao_dist=.25)
def rover(id):
    mats(); t=T(); f=t.b; Y=.52; f('org',1.85,.38,2.65,(0,Y+.10,0),.12,3); f('dkm',1.60,.12,2.45,(0,Y-.12,0),.03); 
    f('org',1.62,.26,.72,(0,Y+.36,.86),.10,3); f('dkm',1.36,.05,.80,(0,Y+.30,.10),.02)   # nose and floor
    for x in (-.40,.40): f('canv',.62,.16,.62,(x,Y+.40,-.18),.06,3); f('canv',.62,.62,.14,(x,Y+.72,-.52),.06,3,rx=-10); f('dkm',.50,.10,.50,(x,Y+.31,-.18))
    f('dkm',1.55,.40,.60,(0,Y+.42,-1.0),.04); [f('stl',.04,.04,.50,(x,Y+.63,-1.0)) for x in (-.6,-.2,.2,.6)]; [t.bolt((x,Y+.36,1.215),.03) for x in (-.6,.6)]
    f('dkm',1.30,.22,.10,(0,Y+.58,.52),.03,2); f('gls',.44,.13,.02,(-.05,Y+.59,.462)); f('cyan',.30,.02,.012,(-.05,Y+.60,.45)); t.c('dkm',(-.40,Y+.56,.48),(-.40,Y+.74,.24),.022,seg=10)
    with t.k.at(-.40,-.23,Y+.75,rx=52): ring(t.k,'rub',0,0,0,.19,.024); t.k.tex('stl'); [t.k.beam((0,0,0),(math.cos(a)*.18,math.sin(a)*.18,0),.024,.012) for a in (.5,2.6,4.7)]; t.k.lathe([(0,.02),(.045,.015),(.05,-.02)],0,0,0,14)
    for x in (-1,1):
        for z in (-1,1):
            X,Z=x*1.0,z*.86; t.k.tire(X,0,0,.34,.30) if False else None; R=.42; W=.30
            with t.k.at(X,-Z,R,rz=90):
                t.k.tex('rub'); t.k.lathe([(R*.55,-W/2),(R*.82,-W/2-.01),(R*.96,-W*.40),(R,-W*.25),(R,W*.25),(R*.96,W*.40),(R*.82,W/2+.01),(R*.55,W/2)],0,0,0,28,'y')
                for i in range(20): a=i/20*math.tau; [t.k.beam((math.cos(a)*R*.985,-.01,math.sin(a)*R*.985),(math.cos(a+.10*0+s*.0)*R*.985,s*W*.42,math.sin(a+.0)*R*.985),.05,.03,(math.cos(a),0,math.sin(a))) for s in (-1,1)]
                t.k.tex('stl'); s=x; t.k.lathe([(R*.56,-W*.42*s),(R*.50,-W*.30*s),(R*.24,-W*.22*s),(R*.20,-W*.46*s),(0,-W*.48*s)][::1],0,0,0,24,'y'); t.k.lathe([(R*.56,W*.42*s),(R*.50,W*.2*s),(0,W*.2*s)],0,0,0,20,'y')
            t.k.tex('org'); N_=14; P=lambda i,rr,xx:(x*xx,-Z+math.cos(math.radians(8+164*i/N_))*rr,R+math.sin(math.radians(8+164*i/N_))*rr)
            for i in range(N_):   # round mudguards over the wheels
                t.k.poly([P(i,.505,.88),P(i,.505,1.20),P(i+1,.505,1.20),P(i+1,.505,.88)],away=(x,-Z,R),smooth=True); t.k.poly([P(i,.475,.88),P(i,.475,1.20),P(i+1,.475,1.20),P(i+1,.475,.88)],toward=(x,-Z,R),smooth=True); t.k.poly([P(i,.475,1.20),P(i,.505,1.20),P(i+1,.505,1.20),P(i+1,.475,1.20)],toward=(x*9,-Z,R))
            [t.k.poly([P(i,.475,.88),P(i,.505,.88),P(i,.505,1.20),P(i,.475,1.20)],toward=(x,-Z,-9)) for i in (0,N_)]; f('dkm',.05,.16,.10,(X*.86,R*2,Z))
    [ (t.c('dkm',(x,Y+.38,1.20),(x,Y+.38,1.235),.115,seg=22),t.c('amber',(x,Y+.38,1.23),(x,Y+.38,1.25),.09,seg=20)) for x in (-.58,.58)]; f('stl',1.75,.09,.10,(0,Y-.02,1.40),.03,2); [f('dkm',.08,.08,.16,(x,Y-.02,1.33)) for x in (-.6,.6)]; [f('red',.22,.08,.02,(x,Y+.14,-1.33)) for x in (-.6,.6)]
    t.t('stl',[(-.78,Y+.62,-.72),(-.78,Y+1.12,-.80),(-.70,Y+1.20,-.80),(.70,Y+1.20,-.80),(.78,Y+1.12,-.80),(.78,Y+.62,-.72)],.032,10); t.c('stl',(.62,Y+1.2,-.80),(.66,Y+1.62,-.86),.010,.006,6); t.s_('amber',.03,(.66,Y+1.63,-.86),10)
    p=plane('lab',pic('lab',words('spark','SPARK',420,130,(196,186,160),(30,30,30),'arialbd.ttf',.66),.5),0,-1.2225,Y+.39,.52,.16); finish(id,[*t.done(),p],size=2048,shelf=640,ao_dist=.35)
def dummy(id):
    mats(); t=T(); f=t.b; t.c('dkm',(0,0,0),(0,.10,0),.44,.40,24); t.c('stl',(0,.10,0),(0,.13,0),.16,.14,18); f('pin_z',.12,1.55,.12,(0,.88,0)); f('pin_x',1.42,.09,.09,(0,1.36,-.02)); f('canv',.75,.80,.28,(0,1.16,.04),.10,4); f('canv',.36,.40,.32,(0,1.80,.03),.14,4); f('dkm',.40,.05,.35,(0,1.62,.03),.02,2)
    for x in (-1,1): f('canv',.34,.17,.17,(x*.55,1.36,0),.07,3); t.c('pin_x',(x*.70,1.36,-.02),(x*.86,1.36,-.02),.038,seg=10)
    o=t.done(); tg=words('ring','',400,400,(214,186,134),extra="""
for i,r in enumerate((176,136,96,56,22)): d.ellipse((200-r,200-r,200+r,200+r),fill=((168,34,26) if i%2==0 else (232,216,180)))
import random; q=random.Random(3); [d.ellipse((x-6,y-6,x+6,y+6),fill=(46,36,26)) for x,y in [(200+q.gauss(0,70),200+q.gauss(0,70)) for _ in range(9)]]""")
    K_=K('disc'); K_.tex('tgt'); n=36; K_.poly([(math.cos(i/n*math.tau)*.30,-.186,1.18+math.sin(i/n*math.tau)*.30) for i in range(n)],uv=[(.5+.5*math.cos(i/n*math.tau)*.9,.5+.5*math.sin(i/n*math.tau)*.9) for i in range(n)],toward=(0,-9,1.18)); pic('tgt',tg,.8)
    [K_.poly([(x+a*.045-b*.010,-.1545,1.84+a*.045+b*.010) for a,b in q],toward=(x,-9,1.84)) for x in (-.075,.075) for q in ()]; K_.tex('dkm'); [K_.beam((x-.035,-.186,1.84-.035*s),(x+.035,-.186,1.84+.035*s),.014,.014,(0,1,0)) for x in (-.08,.08) for s in (-1,1)]; finish(id,[*o,K_.build()],size=1024,shelf=448,view=(-.5,-1.6,.5))
def lamp(id):
    mats(); t=T(); t.dx=Vector((0,0,1.12)); y=-1.06; t.c('dkm',(0,y-.06,0),(0,y+.06,0),.38,.32,28); t.c('org',(0,y+.055,0),(0,y+.125,0),.31,.26,28); t.c('stl',(0,-1.01,0),(0,.61,0),.065,.055,16); t.c('dkm',(0,.56,0),(0,.70,0),.10,seg=18); t.b('red',.09,.05,.14,(.05,y+.140,.215))
    with t.k.at(0,0,1.12+.76,ry=8): 
        t.k.tex('org'); t.k.lathe([(.11,.31),(.25,-.03),(.262,-.03)],0,0,0,28); t.k.lathe([(0,.315),(.11,.31)],0,0,0,28); t.k.tex('crm'); t.k.lathe([(.24,-.025),(.10,.29),(0,.295)],0,0,0,28); ring(t.k,'dkm',0,0,-.03,.252,.022); t.k.tex('amber'); t.k.lathe([(.12*math.sin(i/8*math.pi),-.02-.12*math.cos(i/8*math.pi)) for i in range(9)],0,0,0,18); t.k.tex('stl'); [t.k.tube([(math.cos(a)*.24,math.sin(a)*.24,-.04),(math.cos(a)*.17,math.sin(a)*.17,-.13),(math.cos(a)*.05,math.sin(a)*.05,-.185)],.007,6) for a in [i/6*math.tau for i in range(6)]]
    finish(id,t.done(),size=512,shelf=384,view=(-1,-1.4,.3))
def gadgets(id):
    """switch, sensor, logic block and memory block on their own steel trolley"""
    mats(); t=T(); f=t.b; W=2.2; f('slate',W,.07,.62,(0,.86,0),.02); f('slate',W-.1,.05,.52,(0,.30,0),.02); [f('dkm',.05,.84,.05,(x*(W/2-.07),.43,z*.25)) for x in (-1,1) for z in (-1,1)]; T0=.895
    # switch
    x=-.80; f('dkm',.43,.66,.22,(x,T0+.33,0),.04,2); f('crm',.33,.50,.03,(x,T0+.35,.11),.012); f('dkm',.07,.24,.02,(x,T0+.37,.127)); f('red',.055,.20,.055,(x,T0+.47,.165),.02,2,rx=24); t.s_('red',.045,(x,T0+.58,.215)); t.s_('amber',.022,(x+.10,T0+.55,.13),12); [t.bolt((x+a*.13,T0+.35+b*.21,.125),.012) for a in (-1,1) for b in (-1,1)]
    # sensor
    x=-.20; t.c('dkm',(x,T0,0),(x,T0+.10,0),.23,.21,8); t.c('teal',(x,T0+.10,0),(x,T0+.34,0),.17,.17,24); t.c('stl',(x,T0+.34,0),(x,T0+.40,0),.18,.15,24); t.s_('gls',.13,(x,T0+.44,0),24); t.c('cyan',(x,T0+.22,.165),(x,T0+.22,.18),.035,seg=14)
    for i in range(4): a=math.pi/4+i*math.pi/2; t.k.tex('cop'); t.k.beam((x+math.cos(a)*.18,math.sin(a)*.18,T0+.12),(x+math.cos(a)*.18,math.sin(a)*.18,T0+.36),.016,.09,(math.cos(a),math.sin(a),0))
    # logic and memory blocks
    x=.32; f('teal',.42,.30,.34,(x,T0+.17,0),.05,3); [t.c('cop',(x+s*.20,T0+.10+j*.11,0),(x+s*.25,T0+.10+j*.11,0),.03,seg=12) for s in (-1,1) for j in range(2)]; f('dkm',.28,.12,.02,(x,T0+.19,.165)); [t.s_('cyan' if j<2 else 'amber',.018,(x-.08+j*.08,T0+.19,.18),10) for j in range(3)]
    x=.84; f('crm',.40,.40,.34,(x,T0+.22,0),.05,3); [f('dkm',.30,.045,.02,(x,T0+.10+j*.08,.165)) for j in range(4)]; [f('amber' if j in(0,2) else 'cyan',.03,.02,.02,(x+.11,T0+.10+j*.08,.172),.002) for j in range(4)]
    # pressure plate, leaning on the lower shelf's front edge, and spare parts below
    f('dkm',.62,.10,.50,(-.62,.38,0),.02); f('org',.52,.05,.40,(-.62,.45,0),.02); f('pin_x',.50,.26,.40,(.05,.455,0),.01); f('dkm',.52,.03,.42,(.05,.40,0)); t.t('cop',[(.62+.13*math.cos(a)*(1+i*.0),.35+i*.0035,.13*math.sin(a)) for i,a in enumerate([j*.5 for j in range(38)])],.012,6)
    o=t.done(); P=[]
    for x,z,w,s in ((-.80,T0+.045,.22,'SWITCH'),(-.20,T0+.155,.0,'SENSE'),(.32,T0+.075,.20,'LOGIC'),(.84,T0+.375,.22,'MEMORY')):
        if w: P.append(plane('l'+s,pic('l'+s,words('g'+s,s,300,80,(196,186,160),(30,30,30),'arialbd.ttf',.66),.5),x,-.1815 if s!='SWITCH' else -.1275,z,w,.05))
    P.append(plane('lSENSE',pic('lS',words('gS','SENSE',300,80,(196,186,160),(30,30,30),'arialbd.ttf',.66),.5),-.20,-.215,T0+.05,.15,.04)); finish(id,[*o,*P],size=1024,shelf=512,ao_dist=.2)
def robot(id):
    """the island's resident: rust-orange suit, dark visor"""
    mats(); t=T(); f=t.b; paint('suit',(.53,.155,.06),.5,(.40,.38,.36),.5,.8,.25); paint('creamr',(.78,.72,.60),.45,(.40,.38,.36),.35,.8,.2); f('suit',.40,.47,.24,(0,1.13,0),.045,3); f('dkm',.30,.19,.23,(0,.78,0),.03,2); t.c('stl',(0,1.36,0),(0,1.47,0),.065,seg=14); f('creamr',.28,.27,.23,(0,1.60,0),.06,3); f('gls',.23,.08,.03,(0,1.62,.11),.02,2); [t.c('cyan',(x,1.62,.122),(x,1.62,.129),.014,seg=12) for x in (-.05,.05)]; [t.c('stl',(x*.14,1.60,0),(x*.165,1.60,0),.045,seg=16) for x in (-1,1)]; t.c('stl',(.08,1.73,-.04),(.08,1.88,-.04),.007,seg=6); t.s_('amber',.018,(.08,1.885,-.04),10)
    f('dkm',.22,.16,.012,(0,1.18,.122),.01); [t.s_(m,.013,(-.06+i*.06,1.20,.128),10) for i,m in enumerate(('cyan','amber','cyan'))]; f('stl',.16,.012,.01,(0,1.145,.128)); f('dkm',.28,.32,.10,(0,1.14,-.155),.03,2); f('suit',.41,.05,.25,(0,.905,0),.01)
    for s in (-1,1):
        x=s*.12; f('suit',.115,.30,.12,(x,.60,0),.03,3); t.c('stl',(x-.055,.44,0),(x+.055,.44,0),.069,seg=18); f('creamr',.10,.28,.11,(x,.26,0),.03,3); f('dkm',.15,.08,.27,(x,.04,.045),.03,3)
        t.c('stl',(s*.21,1.31,0),(s*.36,1.31,0),.08,seg=20); bend=s>0; f('suit',.10,.30,.10,(s*.30,1.13,0),.03,3); t.s_('stl',.055,(s*.30,.965,0))
        if not bend: f('creamr',.09,.26,.10,(s*.30,.80,.015),.03,3); f('dkm',.075,.10,.085,(s*.30,.64,.02),.025,2)
        else: f('creamr',.09,.10,.26,(s*.30,.955,.15),.03,3); f('dkm',.075,.085,.10,(s*.30,.955,.31),.025,2)
    # what it carries: a basket of fruit from its garden
    k=t.k; k.tex('pin_x'); k.lathe([(.08,0),(.125,.10),(.13,.10),(.112,.092),(.075,.012),(0,.012)],.24,-.36,.985,20); r=random.Random(3)
    for i in range(9): a=i*2.4; q=.075*math.sqrt(i/9); k.set([(.70,.12,.05),(.82,.46,.06),(.40,.50,.10)][i%3],.4); k.lathe([(.034*math.sin(j/6*math.pi),-.034*math.cos(j/6*math.pi)) for j in range(7)],.24+q*math.cos(a),-.36+q*math.sin(a),1.085+.012*(i<4),10)
    finish(id,t.done(),size=1024,shelf=512,ao_dist=.18,view=(-.7,-1.5,.45))
def lantern(id):
    mats(); k=K('l'); k.tex('brs'); k.lathe([(0,0),(.40,0),(.43,.02),(.43,.05),(.38,.075),(.40,.10),(.36,.14),(.30,.155),(.29,.20),(0,.20)],0,0,0,36); n=N(M_('core')); g=n.noise(n.pos((1,1,.6)),4,3); n.bs('Base Color',(1,.70,.36)); n.bs('Emission Color',n.mix((1,.40,.10),(1,.80,.46),n.ramp(g,(.3,0),(.7,1)))); n.b.inputs['Emission Strength'].default_value=1.0; n.bs('Roughness',.2)
    k.tex('core'); k.lathe([(.28,.20),(.312,.32),(.318,.70),(.30,1.02),(.27,1.10)],0,0,.06,32); k.tex('brs'); k.lathe([(.30,1.12),(.315,1.15),(.30,1.19),(.20,1.25),(.09,1.30),(.06,1.36),(0,1.37)],0,0,0,32); k.lathe([(0,1.12),(.30,1.12)],0,0,0,32)
    ring(k,'brs',0,0,.72,.40,.022,n=40); [k.beam((math.cos(a)*.31,math.sin(a)*.31,.72),(math.cos(a)*.40,math.sin(a)*.40,.72),.03,.016) for a in [i*math.pi/2+math.pi/4 for i in range(4)]]; [k.tube([(math.cos(a)*.335,math.sin(a)*.335,.17),(math.cos(a)*.345,math.sin(a)*.345,.7),(math.cos(a)*.312,math.sin(a)*.312,1.16)],.012,8) for a in [i*math.pi/2+math.pi/4 for i in range(4)]]
    P=[(math.sin(a)*.30,0,1.33+.0+.30*(1-math.cos(a))) for a in np.linspace(-2.2,2.2,3)]; k.tube([(-.05,0,1.34),(-.20,0,1.42),(-.27,0,1.56),(-.21,0,1.70),(0,0,1.76),(.21,0,1.70),(.27,0,1.56),(.20,0,1.42),(.05,0,1.34)],.017,10); k.tex('dwd_x'); k.lathe([(0,-.10),(.028,-.10),(.036,-.05),(.038,0),(.036,.05),(.028,.10),(0,.10)],0,0,1.76,16,'x') if False else k.cyl((-.11,0,1.757),(.11,0,1.757),.034,seg=16)
    o=k.build(); flatten([o],Matrix.Scale(.32,4)); finish(id,[o],size=1024,shelf=448,ao=.35,ao_dist=.05,view=(-.6,-1.5,.5))
def printer(id):
    """the workshop-size world printer as a 1:5 working model, part way through a little island"""
    mats(); stone('rock',(.38,.35,.30),.9,.3); plain('grs',(.20,.36,.10),.9,0,.35,60); plain('sea',(.05,.32,.42),.15,0,.3,20); plain('sand',(.76,.62,.40),.9,0,.2,60); plain('fil',(.10,.50,.34),.45,0,.05)
    t=T(); f=t.b; X,Y,Z=4.5,3.6,3.82; fx,fz=X/2+.4,Z/2+.28; gy=.56+1.55; ph=.56+Y+.82+1.35-1.4
    f('dkm',X+1.55,.28,Z+1.35,(0,.14,0),.05); [f('rub',.7,.16,.9,(x*(X/2+.48),.08,z*(Z/2+.38))) for x in (-1,1) for z in (-1,1)]; f('stl',X+.3,.12,Z+.3,(0,.44,0)); f('dkm',X,.05,Z,(0,.535,0)); [f('dkm',.3,.12,.3,(x*1.9,.33,z*1.6)) for x in (-1,1) for z in (-1,1)]
    [t.c('stl',(x*fx,.2,z*fz),(x*fx,.2+ph,z*fz),.105,seg=18) for x in (-1,1) for z in (-1,1)]; [f('dkm',.42,.22,.42,(x*fx,.2+ph,z*fz),.04) for x in (-1,1) for z in (-1,1)]; [f('dkm',fx*2,.16,.20,(0,.2+ph,z*fz)) for z in (-1,1)]; [f('dkm',.20,.16,fz*2,(x*fx,.2+ph,0)) for x in (-1,1)]
    G=gy+.25; [t.c('stl',(x*fx,G,-fz),(x*fx,G,fz),.07,seg=14) for x in (-1,1)]; [f('dkm',.40,.34,.42,(x*fx,G,z*fz),.04) for x in (-1,1) for z in (-1,1)]; [f('rub',.035,.035,Z+.12,(x*fx,G-.14,0)) for x in (-1,1)]
    cz=.35; [f('dkm',.42,.34,.50,(x*fx,G,cz),.04) for x in (-1,1)]; f('dkm',X+.95,.26,.42,(0,G,cz),.04); [t.c('stl',(-fx,G-.2,cz+z),(fx,G-.2,cz+z),.045,seg=12) for z in (-.15,.15)]; [f('rub',X+.12,.025,.045,(0,G+y,cz+.255)) for y in (-.105,.105)]
    cx=.55; f('org',.66,.52,.72,(cx,G,cz),.08,3); t.c('dkm',(cx,G+.02,cz+.36),(cx,G+.02,cz+.40),.20,seg=24); [f('stl',.34,.025,.28,(cx,G-.28-i*.05,cz),.004) for i in range(4)]; f('brs',.25,.14,.25,(cx,G-.52,cz)); t.c('brs',(cx,G-.58,cz),(cx,G-.76,cz),.07,.012,18); tip=G-.76
    # the print: sea plate, sand, rock and grass in visible layers; the front right corner is still missing
    r=random.Random(8); k=t.k; lay=int((tip-.56)/.055); 
    def prof(h): return [('sea',1.75),('sea',1.75),('sand',1.45),('sand',1.38),('sand',1.28)][h] if h<5 else (('grs' if h in(5,6,9,10,13) else 'rock'),1.22-.055*(h-5))
    for h in range(lay):
        m,R=prof(h); n=40; k.tex(m); full=h<lay-1; pts=[]
        for i in range(n+1):
            a=i/n*math.tau; 
            if not full and a>4.9: continue
            R_=R*(1+(0 if m=='sea' else .16*nz(math.cos(a)*1.4+3,math.sin(a)*1.4,h*.06))); pts.append((math.cos(a)*R_,math.sin(a)*R_*.88))
        z0=.56+h*.055; [k.poly([(p[0],p[1],z0),(q[0],q[1],z0),(q[0]*.99,q[1]*.99,z0+.05),(p[0]*.99,p[1]*.99,z0+.05)],toward=(p[0]*9,p[1]*9,z0),smooth=True) for p,q in zip(pts,pts[1:])]
        for p,q in zip(pts,pts[1:]): k.poly([(0,0,z0+.05),(p[0]*.99,p[1]*.99,z0+.05),(q[0]*.99,q[1]*.99,z0+.05)],toward=(0,0,99))
    # spool as its own part (it turns), filament, sign
    sx,sy_,sz=-1.2,.2+ph+.55,-fz; [f('dkm',.08,.62,.12,(sx+a*.30,.2+ph+.30,sz)) for a in (-1,1)]; t.c('stl',(sx-.34,sy_,sz),(sx+.34,sy_,sz),.04,seg=10); t.t('fil',[(sx+.05,sy_-.36,sz+.05),(sx+.3,G+1.2,-1.0),(cx-.25,G+.75,cz-.35),(cx,G+.26,cz)],.026,8); f('dkm',.9,.5,.3,(1.6,.52,fz+.30),.03) if False else None
    f('slate',.95,.42,.10,(-1.7,.34,Z/2+.68),.03); f('cyan',.50,.18,.02,(-1.8,.36,Z/2+.735)); t.c('org',(-1.36,.36,Z/2+.73),(-1.36,.36,Z/2+.77),.07,seg=16)
    o=t.done(); o.append(plane('sg',pic('sg',words('wp','WORLD PRINTER',900,150,(18,24,24),(226,214,180),'bahnschrift.ttf',.62),.5),0,-(fz+.111),.2+ph,2.2,.15)) 
    s=K('spool'); s.tex('fil'); s.lathe([(.36,-.15),(.37,-.05),(.36,.05),(.37,.15)],sx,-sz,sy_,30,'x'); 
    for a in (-.18,.18): s.tex('dkm'); s.lathe([(.05,a-.012*1),(.46,a-.012),(.47,a),(.46,a+.012),(.05,a+.012)],sx,-sz,sy_,30,'x'); [s.box(sx+a+(.016 if a>0 else -.016),-sz+math.cos(b)*.25,sy_+math.sin(b)*.25-.05,.008,.10,.10) for b in (0,2.09,4.19)]
    s=s.build(); al=[join(o,'body'),s]; flatten(al,Matrix.Scale(.2,4)); s=al[1]; s.data.transform(s.matrix_world); s.matrix_world=Matrix.Identity(4); lo,hi=ext([s]); c=(lo+hi)/2; s.data.transform(Matrix.Translation(-Vector(map(float,c)))); s.matrix_world=Matrix.Translation(Vector(map(float,c))); finish(id,al,size=1024,shelf=640,ao=.6,ao_dist=.2,parts=True,centre=True)
def tcm(): stone('M_Concrete',(.62,.60,.56),.85,.2); stone('M_Plaster',(.78,.74,.66),.9,.08)
def tess(files):
    o=[]
    for f in files: o+=load(CL+'tessera-worldkit/build/meshes/%s.glb'%f)
    return flatten(o)
from s_11 import grain
def bench(id):
    o=[join(tess(['prop.workbench']),'w')]; lo,hi=ext(o); [wood('wb_'+a,(.46,.29,.15),.5,a,.55) for a in 'xyz']; me=o[0].data; me.materials.clear(); me.materials.append(M_('wb')); [setattr(p,'material_index',0) for p in me.polygons]; grain(o[0],('wb',)); mats(); H=float(hi[2]); k=K('t'); X=float(hi[0])
    k.tex('slate'); k.box(-X+.26,-.18,H,.18,.10,.02); k.box(-X+.26,-.16,H+.02,.14,.16,.09,b=.012); k.box(-X+.26,-.30,H+.02,.14,.04,.09,b=.01); k.tex('stl'); k.cyl((-X+.26,-.42,H+.055),(-X+.26,-.30,H+.055),.012,seg=10); k.cyl((-X+.17,-.42,H+.055),(-X+.35,-.42,H+.055),.007,seg=8); k.box(-X+.26,-.2435,H+.06,.13,.008,.052); k.box(-X+.26,-.2765,H+.06,.13,.008,.052)
    k.tex('dwd_x'); k.cyl((.16,-.05,H+.016),(.44,.03,H+.016),.014,seg=10); k.tex('stl'); 
    with k.at(.45,.034,H+.002,rz=16): k.box(0,0,0,.034,.12,.030,b=.004)
    k.tex('pin_x'); [k.box(.42+i*.01,.20,H+.001+i*.024,.62,.10,.022,b=.002) for i in range(3)]; k.tex('org'); k.box(.30,-.22,H,.22,.14,.10,b=.012); k.tex('dkm'); k.tube([(.22,-.22,H+.10),(.22,-.22,H+.145),(.38,-.22,H+.145),(.38,-.22,H+.10)],.007,6); finish(id,[*o,k.build()],size=1024,shelf=448)
def crate(id):
    """the kit's little crate, built from real boards"""
    mats(); k=K('c'); S=.60; b=.075; r=random.Random(2); [wood('cb_'+a,(.52,.34,.18),.5,a,.65) for a in 'xyz']
    for ax in range(4):
        with k.at(0,0,0,rz=ax*90):
            k.tex('cb_x' if ax%2==0 else 'cb_y'); [k.box(0,-S/2+.024,.03+i*.109,S-.05,.016,.103,b=.003) for i in range(5)]; [k.box(0,-S/2+.008,z,S-.0,.018,b,b=.004) for z in (.004,S-b-.004)]; k.tex('cb_z'); [k.box(s*(S/2-b/2),-S/2+.0075,b,b,.018,S-2*b,b=.004) for s in (-1,1)]; k.beam((-S/2+b,-S/2+.0085,b),(S/2-b,-S/2+.0085,S-b),.062,.015,(0,1,0)); k.tex('dkm'); [k.cyl((x*(S/2-b/2),-S/2-.0015,z),(x*(S/2-b/2),-S/2-.005,z),.007,seg=6) for x in (-1,1) for z in (.04,S-.04)]
    k.tex('cb_x'); [k.box(0,-S/2+.06+i*.12,S-.02,S-.05,.113,.016,b=.003) for i in range(5)]; k.tex('cb_y'); [k.box(s*.2,0,S-.004,.07,S-.03,.014,b=.003) for s in (-1,1)]; finish(id,[k.build()],size=512,shelf=384)
def thouse(id):
    """the kit's own example house, set out as its layout file says (3 by 3 bays of 4 m); two roof panels left off so you can look in. The rafters are ours."""
    from s_13 import siding; import s_13; s_13.S=9; mats(); k=K('h'); q=.45; zr=lambda y:3.5+q*min(y,12-y)
    siding('wallc',(.56,.44,.30),.30); stone('slab',(.46,.42,.36),.8,.15); stone('fnd',(.40,.39,.37),.9,.25); [wood('tw_'+a,(.40,.25,.13),.5,a,.6) for a in 'xyz']; paint('trm',(.78,.74,.64),.5); paint('roofp',(.26,.075,.045),.42); paint('dorp',(.05,.20,.21),.4); glassy('gl',(.10,.17,.20),.05); metal('stl2',(.40,.41,.42),.4)
    k.tex('fnd'); k.box(6,6,0,12.24,12.24,.30,b=.03); k.tex('slab'); k.box(6,6,.30,12.0,12.0,.17); [k.box(2+4*a,2+4*b,.46,3.95,3.95,.04,b=.012) for a in range(3) for b in range(3)]
    def wx(x0,x1,y,z0=.5,z1=3.5): k.box((x0+x1)/2,y,z0,x1-x0,.2,z1-z0)
    def wy(y0,y1,x,z0=.5,z1=3.5): k.box(x,(y0+y1)/2,z0,.2,y1-y0,z1-z0)
    k.tex('wallc'); wx(0,5.4,.1); wx(6.6,12,.1); wx(5.4,6.6,.1,2.65); wx(0,5.1,11.9); wx(6.9,12,11.9); wx(5.1,6.9,11.9,.5,1.5); wx(5.1,6.9,11.9,2.75); wy(.2,11.8,.1); wy(.2,11.8,11.9); wx(7.6,11.8,3.9)
    k.tex('trm')   # the strips that cover the joints between panels, corner posts, casings
    for t in (4,8):
        for y in (0,12): k.box(t,y,.5,.16,.07,3.0,b=.012)
        for x in (0,12): k.box(x,t,.5,.07,.16,3.0,b=.012)
        for y in (.2,11.8): k.box(t,y,.5,.12,.05,3.0)
        for x in (.2,11.8): k.box(x,t,.5,.05,.12,3.0)
    [k.box(x,y,.5,.30,.30,3.0,b=.02) for x in (.09,11.91) for y in (.09,11.91)]; k.box(7.6,3.9,.5,.14,.28,3.0,b=.012)
    for y in (-.02,.22): [k.box(x,y,.5,.13,.07,2.15,b=.01) for x in (5.36,6.64)]; k.box(6,y,2.62,1.54,.09,.15,b=.01)
    for y in (11.78,12.02): [k.box(x,y,1.4,.13,.07,1.45,b=.01) for x in (5.06,6.94)]; k.box(6,y,2.72,2.1,.09,.15,b=.01); k.box(6,y,1.36,2.1,.14,.13,b=.01)
    k.box(6,11.9,1.5,.07,.08,1.25); k.box(6,11.9,2.09,1.8,.08,.06); k.tex('gl'); k.box(6,11.9,1.5,1.8,.03,1.25)
    k.tex('dorp'); k.box(6,.08,.5,1.18,.07,2.13,b=.01); [k.box(6,.03,z,.86,.03,.8,b=.012) for z in (.70,1.64)]; k.tex('stl2'); k.lathe([(.045,0),(.045,-.03),(0,-.05)],6.44,.04,1.5,10,'y')
    k.tex('fnd'); k.box(6,-.36,0,1.5,.66,.25,b=.02); k.box(6,-.20,.24,1.5,.40,.23,b=.02)
    k.tex('tw_x'); [k.box(6,y,3.5,12.1,.24,.10,b=.01) for y in (.1,11.9)]; k.tex('tw_y'); [k.box(x,6,3.5,.24,11.6,.10,b=.01) for x in (.1,11.9)]
    k.tex('tw_x'); k.box(6,6,zr(6)-.20,12.0,.14,.22,b=.01); k.tex('tw_z'); [k.box(x,6,z,.18,.18,zr(6)-.2-z,b=.01) for x,z in ((.1,3.6),(4,.5),(8,.5),(11.9,3.6))]
    k.tex('tw_y'); [k.beam((x,.12,zr(.12)+.02),(x,5.95,zr(5.95)-.10),.11,.16) for x in (4.0,5.33,6.67,8.0,9.33,10.67,11.9)]; [k.beam((x,11.88,zr(11.88)+.02),(x,6.05,zr(6.05)-.10),.11,.16) for x in (.1,4,8,11.9)]
    def roof(x0,x1,back):
        Y=(lambda y:12-y) if back else (lambda y:y); a,b=-.42,6.0; z=lambda y:3.60+q*y
        with k.at(rz=90): P=[(Y(a),z(a)),(Y(b),z(b)),(Y(b),z(b)+.12),(Y(a),z(a)+.12)]; k.tex('roofp'); k.prism(P if not back else P[::-1],-x1,-x0,b=0)
        n=round((x1-x0)/.5); [k.beam((x0+.05+i*(x1-x0-.1)/n,Y(a),z(a)+.13),(x0+.05+i*(x1-x0-.1)/n,Y(b-.08),z(b-.08)+.13),.05,.07) for i in range(n+1)]
    roof(-.25,4.0,False); roof(-.25,12.25,True); k.tex('roofp'); k.beam((-.28,5.98,6.42),(12.28,5.98,6.42),.42,.10)
    k.tex('tw_x'); k.box(6.9,1.45,1.30,1.7,.70,.08,b=.01); k.box(6.9,1.45,.80,1.4,.10,.08); k.tex('tw_z'); [k.box(6.9+x*.72,1.45+y*.26,.5,.10,.10,.80) for x in (-1,1) for y in (-1,1)]
    for x,y,a in ((9.2,1.0,18),(10.4,1.2,-24)):
        with k.at(x,y,.5,rz=a): k.tex('tw_x'); k.box(0,0,0,.60,.60,.60,b=.01); k.tex('trm'); [k.box(0,s*.30,z,.62,.03,.09) for s in (-1,1) for z in (.01,.50)]; [k.box(s*.30,0,z,.03,.62,.09) for s in (-1,1) for z in (.01,.50)]
    display(id,[k.build()],'Tessera House Kit',9,view=(-.75,-1.4,1.15),shelf=640)
IT={'training-robot-rvt-01':rvt,'training-rover-spark':rover,'training-target-dummy':dummy,'training-lamp':lamp,'training-gadget-trolley':gadgets,'island-robot':robot,'inspection-lantern':lantern,'world-printer-model':printer,'tessera-workbench':bench,'tessera-crate':crate,'tessera-house-model':thouse}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_12.jpg')
