# Origin Works: the flatbed, the forklift with a load, the saw line, the pallet and the roller conveyor
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
import random; C0=dict(letters=0,flank=0)
def flatbed(id):
    A=bring('ortruck',0); A=[o for o in A if o.name not in('OW-T7_3',)]; bevel([o for o in A if tris(o)==12 and not o.name.endswith(('_9','_0','_1'))],.045,3); k=K('truckx'); gl=(.012,.018,.024); G=lambda:k.set(gl,.06,.3); D=lambda:k.set((.035,.036,.040),.5); S=lambda:k.set((.62,.63,.65),.25,.95)
    G(); k.box(3.452,0,1.60,.02,1.96,.80,.006); D(); k.box(3.455,0,1.555,.03,2.06,.045,.008); k.box(3.455,0,2.40,.03,2.06,.045,.008); [k.box(3.455,s*1.01,1.56,.03,.05,.88,.008) for s in(-1,1)]
    for s in(-1,1):
        k.beam((3.475,s*.18+.05,1.62),(3.475,s*.18+.52,1.98),.012,.02)   # wipers
        y=s*1.172; G(); k.box(2.80,y,1.62,.82,.014,.72,.004); D(); [k.box(2.80,y,z,.92,.020,.05,.006) for z in(1.58,2.33)]; [k.box(x,y,1.58,.05,.020,.80,.006) for x in(2.36,3.24)]
        [k.box(x,y,.98,.012,.012,1.45) for x in(2.30,3.29)]; k.box(2.80,y,.98,1.0,.012,.012); S(); k.box(2.48,s*1.185,1.42,.20,.035,.04,.012); D(); k.box(3.20,s*1.13,2.42,.03,.10,.03); k.box(2.85,s*1.09,.52,.60,.16,.05,.01); k.box(2.85,s*1.09,.28,.60,.16,.05,.01); [k.box(x,s*1.09,.28,.04,.12,.50) for x in(2.58,3.12)]
        k.box(2.40,s*1.06,.97,1.10,.26,.05,.015)   # over the front wheel
        k.box(-1.80,s*1.06,.955,1.10,.30,.05,.015); k.box(-2.42,s*1.02,.40,.03,.34,.52,.004)   # mud flap
        S(); k.lathe([(0,0),(.115,0),(.115,.02),(.10,.03),(0,.03)],3.515,s*.80,1.30,seg=20,axis='x'); k.set((.85,.42,.05),.35); k.box(3.52,s*1.00,.86,.04,.12,.10,.012); k.set((.70,.03,.03),.35); k.box(-3.505,s*.95,.55,.03,.20,.10,.01)
    D(); [k.box(3.555,0,.86+i*.095,.02,1.10,.045,.008) for i in range(5)]; S(); k.box(3.60,0,.50,.12,2.30,.22,.03); D(); k.box(-3.48,0,.52,.06,2.2,.16,.012); k.set((.90,.90,.88),.5); k.box(3.664,0,.53,.008,.36,.13,.004); k.box(-3.515,0,.66,.008,.36,.13,.004)
    k.tex('plank',(.62,.47,.31)); [k.box(-2.88+.13+i*.1525,0,1.078,.145,2.29,.028,.004) for i in range(30)]
    k.set((.62,.63,.65),.25,.95); [k.cyl((-2.9,s*1.0,1.09),(-2.9,s*1.0,1.62),.016,seg=8) for s in(-1,1)]; k.set((.42,.055,.035),.45); k.box(-2.92,0,1.09,.04,2.30,.58,.012)
    # a short stack of boards strapped to the bed
    r=random.Random(4); k.tex('oak',(.80,.64,.42))
    for z in range(5):
        for y in range(6): L=3.2+r.uniform(-.08,.08); k.box(-.75+r.uniform(-.03,.03),-.60+y*.225,1.19+z*.052,L,.215,.046,.004)
    [k.box(x,0,1.105,.09,1.4,.085,.004) for x in(-1.9,-.75,.4)]; k.set((.85,.42,.05),.7); [k.box(x,-.0375,1.10,.045,1.40,.356,.003) for x in(-1.5,0)]
    A.append(k.build()); rk_materials(); w=mat('w',(.90,.90,.88),.5); d=mat('d',(.04,.045,.06),.5)
    for s,f in((-1,'-y'),(1,'+y')): A.append(hide_dot(words('ORIGIN WORKS',.17,side(-.6,s*1.193,1.38,f),w))); A.append(hide_dot(words('ORIGIN WORKS',.085,side(2.80,s*1.171,1.22,f),w)))
    A.append(hide_dot(words('OW-T7',.075,Matrix.Translation((3.6695,0,.595))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'),d))); spin_(A,-90); A=cull(A,keep=('letters',)); finish(id,A,size=2048,shelf=512,ao=.6,ao_dist=.35,view=(-1.3,-1.2,.55),boost=C0)
def pallet_(x=0,y=0,z=0,deg=0): 
    P=bring('orpallet',0); [setattr(o.data.materials[i],'use_nodes',True) for o in P for i in range(len(o.data.materials))]; move(P,Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(deg),4,'Z')); return P
def forklift(id):
    A=bring('orfork',0); up=[o for o in A if o.name in('part_10','part_11','part_12','part_13','part_14','part_15','part_16')]; shift(up,0,0,.24); bevel([o for o in A if tris(o)==12 and o.name not in('part_11','part_14')],.028,2); A=[o for o in A if o.name!='OW-F15_2']; k=K('forkx'); D=lambda:k.set((.035,.036,.040),.55); S=lambda:k.set((.62,.63,.65),.25,.95)
    D(); k.box(-.62,0,.85,.56,.52,.14,.03); k.box(-.62,0,.99,.48,.48,.09,.035); k.box(-.87,0,1.05,.10,.46,.52,.04); k.set((.10,.105,.12),.7); [k.box(-.61,y,1.075,.34,.02,.012,.002) for y in(-.12,0,.12)]
    D(); k.box(-.10,0,.85,.20,.62,.30,.03); k.cyl((-.16,0,1.12),(-.30,0,1.30),.022,seg=10); c=Vector((-.30,0,1.30)); n=Vector((-.14,0,.18)).normalized(); u=n.cross(Vector((0,1,0))).normalized(); P=[c+(Vector((0,1,0))*math.cos(t)+u*math.sin(t))*.15 for t in np.linspace(0,math.tau,17)]; k.tube([tuple(p) for p in P],.013,6); [k.cyl(tuple(c),tuple(c+(Vector((0,1,0))*math.cos(t)+u*math.sin(t))*.15),.009,seg=6) for t in(.5,2.6,4.7)]
    [k.cyl((-.18,y,1.13),(-.21,y,1.32),.008,seg=6) for y in(-.24,-.19)]; k.set((.70,.05,.04),.4); [k.lathe([(0,-.018),(.018,0),(0,.018)],-.21,y,1.335,seg=8) for y in(-.24,-.19)]
    S(); [k.cyl((.18,s*.38,.10),(.18,s*.38,1.95),.018,seg=8) for s in(-.55,.55)]; D(); [k.box(.18,0,z,.09,.80,.07,.008) for z in(.95,2.02)]; [k.beam((.12,s*.38,.55),(-.03,s*.38,.62),.05,.05) for s in(-1,1)]
    k.set((.10,.10,.105),.5,.6); [k.box(.235,0,z,.03,.86,.05,.006) for z in(.36,.62,1.02)]; [k.box(.235,y,.36,.025,.03,.70,.004) for y in(-.40,-.13,.13,.40)]
    for s in(-1,1): S(); k.lathe([(0,0),(.055,0),(.055,.03),(0,.04)],-.02,s*.36,1.86,seg=16,axis='x'); k.set((.70,.03,.03),.35); k.box(-1.41,s*.40,.62,.02,.12,.07,.006)
    D(); [k.box(-1.405,0,.30+i*.06,.02,.60,.028,.004) for i in range(6)]
    r=random.Random(9); k.tex('oak',(.74,.55,.34))   # three crates on the pallet
    for x,y,w,d,h in((.56,-.24,.52,.46,.40),(.56,.24,.52,.46,.34),(1.08,0,.46,.92,.44)):
        z=.24+.115; 
        for q in(-1,1):
            for j in range(3): k.box(x,y+q*(d/2-.01),z+j*h/3+.004,w,.02,h/3-.012,.003); k.box(x+q*(w/2-.01),y,z+j*h/3+.004,.02,d-.03,h/3-.012,.003)
            [k.box(x+p*(w/2-.02),y+q*(d/2+.006),z,.05,.016,h,.003) for p in(-1,1)]
        k.box(x,y,z+h-.02,w+.01,d+.01,.022,.004)
    A.append(k.build()); rk_materials(); A+=pallet_(.82,0,.235); w=mat('w',(.05,.05,.055),.5)
    for s,f in((-1,'-y'),(1,'+y')): A.append(hide_dot(words('ORIGIN WORKS',.085,side(-.46,s*.5412,.50,f),w)))
    spin_(A,-90); A=cull(A,keep=('letters',)); finish(id,A,size=1024,shelf=512,ao=.6,ao_dist=.2,view=(-1.3,-1.2,.6),boost=C0)
def pallet(id): finish(id,pallet_(),size=1024,shelf=256,ao=.6,ao_dist=.08,view=(-.9,-1.3,.7))
def saw(id):
    A=bring('orsaw',0); bevel([o for o in A if tris(o)==12 and o.name in('OW-S1_0','OW-S1_46','part_58','OW-S1_56','OW-S1_57','part_51')],.02,2); k=K('sawx'); D=lambda:k.set((.045,.048,.055),.5,.3)
    D(); [k.box(x,y,0,.06,.06,.862,.006) for x in(-1.6,1.55) for y in(-.32,.32)]; [k.box(x,0,.20,.04,.62,.04,.004) for x in(-1.6,1.55)]; [k.box(x,y,-.0,.11,.11,.012,.003) for x in(-1.6,1.55) for y in(-.32,.32)]
    k.tex('oak',(.80,.64,.42)); k.box(-.95,-.275,.9005,1.86,.19,.045,.004); k.box(.52,-.275,.9005,.60,.19,.045,.004)   # a board halfway through the job
    k.set((.80,.80,.78),.6); k.box(0,-.405,.32,.52,.012,.30,.003); D(); [k.box(0,.405,.25+i*.07,.60,.02,.03,.004) for i in range(6)]
    k.set((.62,.63,.65),.3,.9); [k.cyl((x,-.408,z),(x,-.414,z),.012,seg=8) for x in(-.52,.52) for z in(.08,.82)]; k.set((.12,.12,.13),.7); k.tube([(.60,.20,.45),(.80,.30,.42),(1.05,.45,.38)],.065,12)
    A.append(k.build()); rk_materials(); A.append(hide_dot(words('ORIGIN WORKS',.052,side(0,-.4118,.53,'-y'),mat('b',(.02,.16,.26),.5)))); A.append(hide_dot(words('CROSSCUT  S1',.036,side(0,-.4118,.44,'-y'),mat('b2',(.10,.10,.11),.5),res=1))); A=cull(A,keep=('letters',)); finish(id,A,size=1024,shelf=512,ao=.6,ao_dist=.15,view=(-.8,-1.4,.6),boost=C0)
def conveyor(id):
    A=bring('orconv',0); bevel([o for o in A if tris(o)==12 and o.name in('OW-C_0','OW-C_2','OW-C_11','OW-C_4','OW-C_5','OW-C_7','OW-C_8')],.008,2); k=K('convx'); k.set((.045,.048,.055),.5,.3); [k.box(x,y,0,.12,.12,.012,.003) for x in(-1.2,1.2) for y in(-.35,.35)]; k.set((.62,.63,.65),.3,.9); [k.cyl((-1.13+i*.0983,s*.361,.875),(-1.13+i*.0983,s*.367,.875),.012,seg=6) for i in range(24) for s in(-1,1)]
    k.tex('oak',(.70,.52,.32)); x,y,w,d,h=.35,0,.50,.42,.30; z=.905   # one crate on its way
    for q in(-1,1):
        for j in range(3): k.box(x,y+q*(d/2-.01),z+j*h/3+.004,w,.02,h/3-.010,.003); k.box(x+q*(w/2-.01),y,z+j*h/3+.004,.02,d-.03,h/3-.010,.003)
    k.box(x,y,z+h-.02,w+.01,d+.01,.022,.004); k.box(x,y,z,w-.03,d-.03,.02); A.append(k.build()); rk_materials(); A.append(hide_dot(words('ORIGIN WORKS',.055,side(0,-.3612,.83,'-y'),mat('w',(.90,.90,.88),.5)))); A=cull(A,keep=('letters',)); A=lean(A,4200); finish(id,A,size=1024,shelf=512,ao=.6,ao_dist=.12,view=(-.8,-1.4,.6),boost=C0)
if __name__=='__main__': run({'origin-flatbed':flatbed,'origin-forklift-pallet':forklift,'origin-pallet':pallet,'origin-crosscut-saw':saw,'origin-conveyor':conveyor})
