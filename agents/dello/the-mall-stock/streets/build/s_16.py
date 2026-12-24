import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; import random
from s_15 import Sheet,art,lin,pipe,round_
import s_7,s_12,s_13
from s_12 import V3,T,ring,tess
from s_11 import grain; from s_2 import weld

# ---- the TV house's big screen (8 x 4 m in World 2), a third of its size on its own two legs
def tv(id):
    art('tv'); s_7.smats(); W,H,z0=2.60,1.30,.62; k=K('t'); s=Sheet('tv3',.35)
    k.tex('blk'); k.box(0,.045,z0-.05,W+.10,.13,H+.10,b=.014)
    for a in (-1,1): k.box(a*(W/2+.036),-.030,z0-.05,.030,.050,H+.10,b=.006); k.box(0,-.030,z0+(H+.020 if a>0 else -.050),W+.044,.050,.030,b=.006)   # a raised rim round the picture
    s.quad([(-W/2,-.0225,z0),(W/2,-.0225,z0),(W/2,-.0225,z0+H),(-W/2,-.0225,z0+H)],(0,0,2048,1008),(0,-9,z0+H/2))
    # the back: eight cabinets side by side, each with its fan, handle and cable
    k.tex('stl'); 
    for i in range(4):
        for j in range(2):
            x=(i-1.5)*W/4; z=z0+.03+j*H/2; k.set((.075,.080,.090),.55,.3); k.box(x,.130,z,W/4-.035,.050,H/2-.055,b=.008); k.set((.02,.02,.022),.8); [k.box(x+.11,.1565,z+.10+q*.034,.24,.004,.014) for q in range(9)]; k.set((.10,.105,.115),.4,.6); k.lathe([(.080,0),(.080,.012),(.066,.014),(.062,.004),(0,.004)],x-.16,.1555,z+.40,18,'y') if False else [k.box(x-.17,.1575,z+.30+q*.0,.17,.006,.17,b=.004) for q in (0,)]
            k.set((.02,.02,.022),.8); [k.beam((x-.17+math.cos(t)*.012,.1615,z+.385+math.sin(t)*.012),(x-.17+math.cos(t)*.072,.1615,z+.385+math.sin(t)*.072),.016,.003,(0,1,0)) for t in [e*math.tau/7 for e in range(7)]]; k.set((.45,.46,.48),.35,1); k.tube([(x-.06,.155,z+.50),(x-.06,.185,z+.50),(x+.06,.185,z+.50),(x+.06,.155,z+.50)],.007,6)
    k.set((.02,.02,.022),.6); [k.tube([(x-.17,.157,z0+.17),(x-.17,.20,z0+.10),(x+W/8,.20,z0+.045),(x+W/4-.17,.20,z0+.10),(x+W/4-.17,.157,z0+.17)],.006,6) for x in [(i-1.5)*W/4 for i in range(3)]]
    # legs, feet and braces
    k.tex('blk')
    for a in (-1,1):
        x=a*W*.36; k.box(x,.215,.04,.085,.055,z0+H*.80,b=.008); k.box(x,.10,0,.16,.86,.045,b=.012); k.beam((x,.47,.05),(x,.235,z0+.32),.045,.040,(1,0,0)); [k.box(x,.185,z0+q,.13,.012,.09,b=.003) for q in (.16,H*.72)]
        k.tex('stl'); [k.cyl((x+u*.050,.10+v*.37,.045),(x+u*.050,.10+v*.37,.058),.015,seg=6) for u in (-1,1) for v in (-1,1)]; k.tex('blk')
    k.box(0,.215,.24,W*.72,.040,.050,b=.006)
    finish(id,[k.build(),s.build()],size=2048,shelf=768,shared='sheet_',view=(-.45,-1.6,.22))
# ---- the town's tall street lamp, whole
def lamp(id):
    stone('conc',(.44,.42,.39),.9,.35); paint('post',(.045,.055,.055),.42,(.20,.19,.17),.35,1,.25,.05); metal('stl',(.55,.56,.57),.35,.3); light('warm',(1,.80,.48),1.25); plain('drk',(.02,.02,.022),.7); metal('brs',(.66,.46,.18),.35,.35)
    k=K('l'); h=4.6; k.tex('conc'); k.lathe([(0,0),(.200,0),(.205,.02),(.200,.10),(.165,.265),(.150,.290),(0,.295)],0,0,0,24)
    k.tex('post'); k.box(0,0,.294,.27,.27,.022,b=.005); k.lathe([(.108,.316),(.110,.335),(.098,.36),(.094,.42),(.094,1.10),(.100,1.115),(.100,1.150),(.088,1.170),(.0835,1.20),(.062,h+.02)],0,0,0,20)
    k.tex('stl'); [k.lathe([(.017,.315),(.017,.333),(.010,.335),(.010,.350),(0,.352)],a*.105,b*.105,0,6) for a in (-1,1) for b in (-1,1)]
    # the little door to the wiring, with its number plate
    k.tex('post'); k.box(0,-.0935,.55,.115,.016,.29,b=.004); k.tex('stl'); [k.cyl((0,-.101,z),(0,-.1055,z),.008,seg=6) for z in (.575,.815)]; k.tex('brs'); k.box(0,-.0905,1.36,.075,.012,.10,b=.002); k.tex('drk'); [k.box(0,-.0970,1.385+i*.022,.050-.012*(i%2),.002,.008) for i in range(3)]
    # the arm: a curve out over the street, a brace under it
    k.tex('post'); P=[(0,-1.10*(1-math.cos(t))*.0-1.05*math.sin(t)*1.0,h-.28+.52*(1-math.cos(t))) for t in [0]]; A=[Vector((0,0,h-.10)),Vector((0,0,h+.30)),Vector((0,-.40,h+.34)),Vector((0,-1.00,h+.30))]; bez=lambda t:sum((A[i]*c for i,c in enumerate(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3))),Vector()); pipe(k,[bez(i/16) for i in range(17)],.044,seg=12,side=(1,0,0))
    k.lathe([(.062,h-.02),(.074,h),(.074,h+.05),(.050,h+.07)],0,0,0,20); pipe(k,round_([(0,-.055,h-.42),(0,-.30,h-.18),(0,-.42,h+.225)],3),.016,seg=8,side=(1,0,0)); k.lathe([(.078,h-.47),(.082,h-.45),(.082,h-.39),(.078,h-.37)],0,0,0,20)
    # the head, tapering to the front, with cooling ribs and a warm glass below
    y0,y1=-.86,-1.46; z=h+.215
    def sec(y,w,b,t): return [(-w,y,b),(w,y,b),(w,y,t-.030),(w-.045,y,t),(-w+.045,y,t),(-w,y,t-.030)]
    S=[sec(y0,.115,z,z+.135),sec(y0-.10,.175,z,z+.165),sec(y1+.14,.185,z,z+.140),sec(y1,.130,z,z+.070)]; c=Vector((0,(y0+y1)/2,z+.06))
    for a,b in zip(S,S[1:]):
        for i in range(6): j=(i+1)%6; q=[a[i],a[j],b[j],b[i]]; k.poly(q,away=c)
    [k.poly(q,away=c) for q in (S[0],S[-1])]; [k.box(0,y0-.14-i*.045,z+.150-i*.004,.22,.012,.030,b=.002) for i in range(6)]; k.cyl((0,y0+.10,z+.075),(0,y0-.02,z+.075),.056,seg=14)
    k.box(0,(y0+y1)/2-.015,z-.018,.335,.50,.022,b=.006); k.tex('warm'); k.box(0,(y0+y1)/2-.015,z-.040,.285,.445,.026,b=.010); k.tex('stl'); [k.cyl((a*.150,(y0+y1)/2-.015+b*.20,z-.018),(a*.150,(y0+y1)/2-.015+b*.20,z-.026),.009,seg=6) for a in (-1,1) for b in (-1,1)]; k.tex('drk'); k.lathe([(.024,0),(.024,.030),(.018,.040),(0,.042)],0,y0-.28,z+.160,12)
    finish(id,[k.build()],size=1024,shelf=448,uv_angle=50,view=(-1,-1.25,.12))
# ---- the Tessera kit laid out on a tray, 1:16
def tray(id):
    n=16; s_13.S=1; s_12.mats(); L,D,H=1.30,.92,.05; o=[]; r=random.Random(4)
    s_13.siding('wallc',(.60,.47,.31),.25/n*1.0) if False else None
    plain('t_wall',(.70,.60,.44),.6,0,.10,30); plain('t_slab',(.43,.41,.37),.8,0,.14,40); plain('t_roof',(.30,.068,.042),.5,0,.10,30); plain('t_teal',(.045,.24,.25),.45,0,.10,30); plain('t_steel',(.20,.22,.24),.4,.4,.10,30); glassy('t_gl',(.16,.27,.30),.06)
    MT=dict(M_Concrete='t_wall',M_Steel='t_steel',M_PaintedMetal='t_teal',M_RoofSheet='t_roof',M_Glass='t_gl')
    def put(f,x,y,rz=0,rx=0,ry=0,z=0,mat=None):
        """the part's own lowest corner goes to z, its middle to x,y (metres on the tray)"""
        q=join(tess([f]),f); weld(q); act(q); me=q.data
        for i,m in enumerate(list(me.materials)): b=m.name.split('.')[0]; me.materials[i]=M_(next((v if not(mat and v=='t_wall') else mat for a,v in MT.items() if b.startswith(a) or a in b),mat or 't_wall'))
        if rx=='flat':   # a sloping roof sheet: turn it until it lies flat
            hs={}
            for a in range(-60,61): R_=Matrix.Rotation(math.radians(a/2),3,'X'); zz=[(<email>).z for v in me.vertices]; hs[a/2]=max(zz)-min(zz)
            rx=min(hs,key=hs.get)
        flatten([q],Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Scale(1/n,4)); lo,hi=ext([q]); flatten([q],Matrix.Translation((x-(lo[0]+hi[0])/2,y-(lo[1]+hi[1])/2,H+.0035+z-lo[2]))); o.append(q); return (hi-lo)
    # back row: walls standing up, as they would in a house
    X=-.485
    for f in ('wall.straight.4m','wall.window.4m','wall.doorway.4m'): put(f,X,.36); X+=.29
    put('wall.corner.4m',.47,.275)
    # second row
    put('roof.panel.4m',-.47,.07,rx='flat'); put('roof.panel.4m',-.18,.07,rx='flat'); put('roof.panel.4m',-.176,.066,rx='flat',rz=1.6,z=.0135); put('stair.straight.4m',.055,.10); put('column.3m',.185,.17); put('column.3m',.185,.09)
    # front rows: floors, lying flat, one on another; ridge, beam, railing, door and window leaves
    [put('floor.slab.4m',.475,-.075+i*.004,rz=i*1.5,z=i*.0128,mat='t_slab') for i in range(2)]; put('floor.opening.4m',.20,-.165,mat='t_slab')
    put('roof.ridge.4m',-.47,-.215); put('roof.ridge.4m',-.47,-.265); put('railing.4m',-.18,-.215,rx=0); put('railing.4m',-.18,-.275)
    put('door.leaf.1m2',-.555,-.365,rx=-90); put('door.leaf.1m2',-.465,-.365,rx=-90,rz=4); put('window.leaf.1m8',-.33,-.350,rx=-90); put('window.leaf.1m8',-.195,-.350,rx=-90,rz=-3); put('beam.4m',.02,-.300); put('beam.4m',.02,-.340); put('beam.4m',.02,-.380); put('foundation.4m',.32,-.33,mat='t_slab') if False else None
    put('foundation.pad.4m',.475,-.33,mat='t_slab'); put('stair.stoop.1m2',.25,-.37,rz=90)
    B=base(L,D,'Tessera building kit, the parts',H,.05,'wood'); k=K('rim'); k.tex('st_wood'); W_,D_=L+.10,D+.10
    [k.box(0,a*(D_/2-.012),H,W_,.024,.022,b=.005) for a in (-1,1)]; [k.box(a*(W_/2-.012),0,H,.024,D_-.048,.022,b=.005) for a in (-1,1)]
    finish(id,[*o,*B,k.build()],size=2048,shelf=768,uv_angle=30,ao=.6,ao_dist=.10,weight={'st_plate':3.0},view=(-.55,-1.4,1.05))
# ---- the training sliding door
def door(id):
    s_12.mats(); t=T(); f=t.b; t.dx=Vector((0,0,1.40)); op=.62; paint('pnl',(.035,.13,.155),.4,(.36,.37,.38),.5); cloth('fel',(.05,.05,.055),300)
    lbl=lambda n,tx,w,h,px=.62:pic(n,words(n,tx,int(w*1500),int(h*1500),(12,20,22),(150,245,225),'consolab.ttf',px,"d.rectangle((4,4,w-5,h-5),outline=(70,150,140),width=4)"),.4,em=.35)
    for x in (-.84,.84): f('dkm',.16,2.63,.278,(x,.005,0),.012); f('stl',.19,.05,.32,(x,-1.375,0),.008); [t.bolt((x+q,-1.37,.165),.012) for q in (-.06,.06)]; [f('stl',.10,.16,.012,(x,y,.142),.004) for y in (-1.10,1.15)]; [t.bolt((x+q,y+e,.150),.011) for q in (-.03,.03) for y in (-1.10,1.15) for e in (-.055,.055)]
    f('dkm',1.84,.16,.28,(0,1.40,0),.012); f('stl',1.84,.10,.38,(0,-1.36,0),.012); [f('dkm',1.40,.012,.016,(0,-1.307,z),.002) for z in (-.045,.045)]
    # the rail the panel hangs from runs on past the frame, so it has somewhere to slide
    xr=.84+1.42*op+.22; f('dkm',xr+.92,.12,.10,((xr-.92)/2,1.40,.20),.010); f('stl',xr+.86,.018,.060,((xr-.92)/2,1.334,.205),.003); f('dkm',.05,.17,.13,(xr+.0,1.39,.20),.010); f('dkm',.09,2.72,.12,(xr-.06,-.03,.20) if False else (xr-.055,-.02,.115),.010); f('stl',.24,.035,.32,(xr-.055,-1.382,.115),.008)
    # the panel, slid part of the way
    px=1.42*op; Z=.215; p=lambda x,y,z=0:(px+x,y,Z+z)
    f('pnl',1.45,2.50,.085,p(0,.02),.018); f('dkm',1.07,.78,.105,p(0,.55),.014); t.c('stl',p(-.60,1.26),p(-.60,1.36),.022,seg=10); t.c('stl',p(.60,1.26),p(.60,1.36),.022,seg=10)
    [ (t.c('dkm',p(x,1.375,-.030),p(x,1.375,.030),.045,seg=18),t.c('stl',p(x,1.375,.030),p(x,1.375,.036),.018,seg=6)) for x in (-.60,.60)]
    f('gls',.91,.62,.112,p(0,.55),.004); [f('stl',1.12,.06,.112,p(0,y),.010) for y in (-.16,-.65)]; [f('stl',.05,.05,.118,p(x,y),.004) for x in (-.70,.70) for y in (-1.15,1.18)]
    [t.t('stl',[p(-.55,.16,.045*s),p(-.55,.16,.10*s),p(-.55,-.24,.10*s),p(-.55,-.24,.045*s)],.017,10) for s in (1,-1)]; [t.bolt(p(x,y,.044),.02) for x in (-.62,.62) for y in (1.05,-1.02)]; f('fel',1.30,.05,.05,p(0,-1.235),.004)
    [f('amber',.12,.035,.02,(x,1.42,.262),.006) for x in (-.55,)]
    # a small box with the open button on the post
    f('dkm',.105,.19,.06,(-.84,.02,.165),.012); t.c('stl',(-.84,.045,.19),(-.84,.045,.202),.032,seg=18); t.c('cyan',(-.84,.045,.202),(-.84,.045,.210),.022,seg=16)
    zc=1.40; a=plane('lab',lbl('bay','BAY 01',.45,.15),px,-(Z+.0435),zc-.98,.45,.15); b=plane('lab2',lbl('bay','BAY 01',.45,.15),0,.1415,zc+1.40,.36,.12); flatten([b],Matrix.Translation((0,.1415,0))@Matrix.Rotation(math.pi,4,'Z')@Matrix.Translation((0,-.1415,0)))
    finish(id,[*t.done(),a,b],size=2048,shelf=640,uv_angle=50,ao_dist=.35,view=(-.55,-1.6,.25))
IT={'tv-house-screen':tv,'ashgrove-street-lamp':lamp,'tessera-parts-tray':tray,'training-sliding-door':door}
if __name__=='__main__': run(IT)
