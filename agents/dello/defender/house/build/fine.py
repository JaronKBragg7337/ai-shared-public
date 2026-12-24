# the small things: carving, beads, glasses, papers, brass plates. Called from court.py, hall.py and front.py
from parts import *
GILT=lambda r=.42:k.vc((.80,.57,.23),r)
def rosette(x,z,r=.055,y=0):
    k.oak('z',1.02,.3); k.lathe([(0,-.022),(r*.22,-.020),(r*.34,-.010),(r*.62,-.017),(r*.92,-.006),(r,-.008),(r*1.06,0)],x,y,z,16,'y',ridge=.72)
def beads(x0,x1,z,y=0,r=.0085,gap=.030,m=None):
    n=max(1,int((x1-x0)/gap)); (m or (lambda:k.oak('x',1.04,.3)))()
    with k.blob(.5): [k.lathe([(0,-r),(r*.72,-r*.7),(r,0)],x0+(x1-x0)*(i+.5)/n,y,z,6,'y') for i in range(n)]
def corner(x,y,z0,z1,w=.10):
    """a square post with flutes on four sides and a turned top"""
    with k.at(x,y,0):
        k.oak('z',.96); k.box(0,0,z0,w,w,z1-z0,.004); k.oak('z',1.0); k.box(0,0,z0,w+.03,w+.03,.10,.008)
        for a in range(4):
            with k.at(0,0,0,90*a): fluted(0,w*.72,.0,z0+.13,z1-.10,3) if 0 else None; rosette(0,z1-.055,.028,-w/2-.001); [(k.oak('z',.72),rect(s*w*.24-.006,s*w*.24+.006,z0+.14,z1-.12,-w/2-.0012)) for s in(-1,0,1)]
def scales(z,r=.27):
    """a carved round with a balance, level, in old gold"""
    with k.at(0,-.016,z):
        k.oak('x',.80,.4); n=36; k.face([(math.cos(i/n*T)*r*.95,-.004,math.sin(i/n*T)*r*.95) for i in range(n)],out=(0,-1,0)); k.oak('x',1.05,.28); k.lathe([(r*.93,-.004),(r*.945,-.020),(r*.985,-.028),(r*1.02,-.020),(r*1.05,-.024),(r*1.10,-.012),(r*1.12,.002)],0,0,0,n,'y')
        with k.blob(1.2):
            GILT(); k.lathe([(r*.885,-.004),(r*.895,-.012),(r*.915,-.012),(r*.925,-.004)],0,0,0,n,'y'); k.lathe([(0,-.030),(.014,-.028),(.022,-.014),(.022,-.004)],0,0,.125,10,'y')
            k.tube([(0,-.012,-.175),(0,-.016,-.10),(0,-.014,.0),(0,-.014,.12)],[.016,.011,.008,.009],6); k.box(0,-.012,-.195,.12,.018,.022,.005); k.box(0,-.012,-.176,.07,.016,.014,.004); k.tube([(-.150,-.014,.105),(-.09,-.016,.122),(0,-.016,.128),(.09,-.016,.122),(.150,-.014,.105)],[.004,.0065,.008,.0065,.004],6)
            for s in(-1,1):
                x=s*.150; [k.tube([(x,-.014,.105),(x+d*.052,-.014,-.055)],.0022,4,False) for d in(-1,0,1)]; k.face([(x+math.cos(math.pi+a/8*math.pi)*.060,-.016,-.056+math.sin(math.pi+a/8*math.pi)*.030) for a in range(9)],out=(0,-1,0)); k.box(x,-.014,-.060,.128,.014,.007,.002)
def tumbler(x,y,z,fill=.6,r=.034,h=.105):
    """a real glass with water in it"""
    with k.at(x,y,z):
        with k.blob(1.2):
            k.tx('glass',(1,1,1),.05); k.lathe([(r*.80,.001),(r*.88,h*.3),(r,h)],seg=18); k.lathe([(0,h*fill),(r*.93,h*fill)],seg=18); k.lathe([(0,.012),(r*.80,.010)],seg=18); k.lathe([(r*.82,.001),(0,.001)],seg=18); k.vc((.80,.86,.86),.08); k.lathe([(r*.985,h-.0010),(r,h+.0008),(r*1.012,h-.0010)],seg=18); k.vc((.46,.54,.53),.08); k.lathe([(r*.915,h*fill-.0006),(r*.94,h*fill+.0004),(r*.95,h*fill-.0006)],seg=18); k.lathe([(r*.78,.0005),(r*.83,.0045),(r*.79,.0085)],seg=18)
def coaster(x,y,z):
    with k.blob(): k.vc((.16,.07,.045),.7); k.lathe([(.050,0),(.050,.004),(0,.004)],x,y,z,16)
def pen(x,y,z,a,c=(.03,.05,.16),L=.14):
    a=math.radians(a); u,v=math.cos(a),math.sin(a)
    with k.blob(1.2): k.vc(c,.22); k.cyl((x,y,z+.0055),(x+u*L*.62,y+v*L*.62,z+.0055),.0052,seg=8); k.vc((.62,.60,.55),.25,1); k.cyl((x+u*L*.62,y+v*L*.62,z+.0055),(x+u*L*.66,y+v*L*.66,z+.0055),.0056,seg=8); k.vc(c,.22); k.cyl((x+u*L*.66,y+v*L*.66,z+.0055),(x+u*L*.94,y+v*L*.94,z+.0055),.0048,seg=8); k.brass(.25); k.tube([(x+u*L*.94,y+v*L*.94,z+.0055),(x+u*L,y+v*L,z+.0055)],[.0036,.0008],6); k.box(x+u*L*.16,y+v*L*.16,z+.0105,.002,.002,.001,0)
def sticky(x,y,z,rot=0,c=(.86,.70,.20)):
    with k.at(x,y,z,rot):
        with k.blob(1.3): k.vc(c,.85); k.grid([[(u*.036,v*.036,.0012+max(0,-v)*max(0,-v)*.012+(.004*u if v<0 else 0)) for u in(-1,0,1)] for v in(-1,-.4,.2,1)],lambda i,j:(0,0),out=(0,0,1)); k.vc((.08,.08,.18),.8); [k.box(-.004+.004*(i%2),.018-i*.013,.0016,.046-.012*(i%3),.0018,.0004,0) for i in range(3)]
def specs(x,y,z,rot=0):
    """reading glasses, folded"""
    with k.at(x,y,z,rot):
        with k.blob(1.2):
            k.vc((.10,.045,.02),.25)
            for s in(-1,1): k.tube([(s*.034+math.cos(a/12*T)*.026,0,.020+math.sin(a/12*T)*.019) for a in range(13)],.0018,5,False); k.tube([(s*.062,0,.026),(s*.060,.045,.022),(s*-.02,.050,.012)],.0017,4)
            k.tube([(-.009,0,.026),(0,-.001,.030),(.009,0,.026)],.0018,4); k.tx('glass',(1,1,1),.05); [k.face([(s*.034+math.cos(a/12*T)*.026,0,.020+math.sin(a/12*T)*.019) for a in range(12)],out=(0,-1,0)) for s in(-1,1)]
def phone(x,y,z,rot=0):
    with k.at(x,y,z,rot):
        with k.blob(1.2): k.vc((.045,.055,.075),.3); k.box(0,0,0,.073,.150,.0085,.003); k.vc((.02,.02,.022),.15); k.box(-.018,.052,.0085,.028,.030,.0016,.001); k.vc((.30,.31,.33),.2,1); [k.cyl((-.024+.012*i,.052,.0098),(-.024+.012*i,.052,.0106),.0048,seg=10) for i in(0,1)]
def binder(x,y,z,rot=0,c=(.05,.08,.14),h=.045,tabs=6):
    """a trial notebook with colored tabs"""
    with k.at(x,y,z,rot):
        with k.blob(1.1):
            k.vc(c,.5); k.box(0,0,0,.27,.295,.003,.001); k.box(0,0,h-.003,.27,.295,.003,.001); k.box(-.1335,0,0,.004,.295,h,.001); k.vc(PAPER,.85); k.box(.006,0,.003,.235,.280,h-.007,0); k.vc((.70,.68,.62),.8); [k.box(.1238,0,.006+i*(h-.012)/7,.0012,.279,.0008,0) for i in range(8)]
            for i in range(tabs): k.vc(((.70,.12,.08),(.80,.52,.10),(.16,.42,.20),(.10,.28,.55),(.45,.20,.45),(.75,.70,.62))[i%6],.7); k.box(.133,.115-i*.046,h*.5+.004*(i%2),.018,.034,.0012,0)
            k.vc(PAPER,.8); k.box(0,.02,h,.12,.06,.0008,0); k.vc((.15,.14,.13),.8); k.box(0,.03,h+.0008,.09,.006,.0004,0); k.box(0,.015,h+.0008,.06,.005,.0004,0)
def paperball(x,y,z,s=.034):
    r=random.Random(int(x*1000)+7)
    with k.blob(): k.vc((.80,.78,.72),.9); k.grid([[(x+math.cos(u/8*T)*s*math.sin(v/5*math.pi)*(1+(.35*r.random()-.2 if 0<v<5 and u%8 else 0)),y+math.sin(u/8*T)*s*math.sin(v/5*math.pi)*(1+(.35*r.random()-.2 if 0<v<5 and u%8 else 0)),z+s*.9-s*.9*math.cos(v/5*math.pi)) for u in range(9)] for v in range(6)],lambda i,j:(0,0),smooth=0,out=None)
def clips(x,y,z):
    with k.at(x,y,z):
        with k.blob(): k.vc((.035,.037,.04),.55); k.lathe([(.028,0),(.030,.030),(.027,.030),(.025,.006),(0,.006)],seg=14); k.vc((.60,.60,.58),.25,1); [k.tube([(math.cos(i*2.1)*.012,math.sin(i*2.1)*.012,.012+.003*i),(math.cos(i*2.1+.8)*.016,math.sin(i*2.1+.8)*.016,.016+.003*i)],.0012,3) for i in range(6)]
def plate(x,z,w=.10,h=.045,y=-.001):
    with k.blob(): k.brass(.25); k.box(x,y-.002,z-h/2,w,.004,h,.0015); k.vc((.25,.17,.06),.5); [k.box(x+s*w*.42,y-.0045,z-.002,.004,.001,.004,0) for s in(-1,1)]
def steno(x,y,z,rot=0):
    with k.at(x,y,z,rot):
        with k.blob(1.2): k.vc((.42,.30,.16),.8); k.box(0,0,0,.125,.20,.004,0); k.vc(PAPER,.85); k.box(0,-.004,.004,.121,.188,.006,0); k.vc((.55,.55,.53),.3,1); [k.tube([(-.05+i*.0145,.092,.002),(-.05+i*.0145,.102,.007),(-.05+i*.0145,.092,.012)],.0011,3,False) for i in range(8)]; k.vc((.12,.12,.25),.8); [k.box(-.012+.006*(i%2),.066-i*.020,.0102,.080-.014*(i%3),.0018,.0003,0) for i in range(5)]
def court():
    # the front of the bench: carving, beads, brass
    with k.at(0,7.2,0):
        scales(.80); beads(-2.28,2.28,1.347,-.004,.010,.034); beads(-2.10,2.10,.178+.028,-.012,.007,.030) if 0 else None
        for x in(-2.21,-.93,.93,2.21): rosette(x,1.315-.0,.045,-.040); rosette(x,.225,.040,-.040)
        for s in(-1,1): rosette(s*1.47,.78,.075,-.018)
    tumbler(-.86,7.60,1.36,.7); coaster(-.86,7.60,1.356); specs(.16,7.60,1.374,165); sticky(.36,7.84,1.374,170); pen(-.10,7.66,1.36,200)
    # the reredos gets its own beads
    with k.at(0,9.38,0): beads(-1.00,1.00,3.90,-.004,.012,.045); [rosette(s*1.18,3.86,.060,-.052) for s in(-1,1)]; [rosette(s*2.80,3.86,.060,-.052) for s in(-1,1)]; [rosette(s*.93,q,.035,-.034) for s in(-1,1) for q in(2.19,3.89)] if 0 else None
    # witness stand
    with k.at(3.4,6.7,0): beads(-.66,.66,1.028,-.004,.008,.028); rosette(0,.61,.060,-.018); k.oak('x',.7); plate(0,.96,.26,.052,-.014); letters('WITNESS',.034,0,.96,-.0195,.0015,lambda:k.vc((.16,.10,.03),.5))
    with k.at(2.7,0,0,-90): beads(-8.26,-6.74,1.028,-.004,.008,.028)
    corner(2.705,6.705,0,1.045,.085); corner(4.095,6.705,0,1.045,.085); tumbler(3.90,6.86,1.010,.75); lay('legalpad',3.05,6.89,1.011,.15,.20,-4,.006,(.75,.62,.2)); pen(3.14,6.84,1.018,60)
    k.brass(.3); k.box(4.425,7.9,.128,.008,.80,.024,.002); k.box(4.105,7.9,.278,.008,.80,.024,.002)
    # clerk
    with k.at(-3.4,6.60,0): beads(-.82,.82,1.035,-.004,.008,.028); plate(0,.975,.20,.05,-.014); letters('CLERK',.032,0,.975,-.0195,.0015,lambda:k.vc((.16,.10,.03),.5)); [rosette(s*.77,.62,.0,0) if 0 else None for s in(-1,1)]
    sticky(-3.68,7.17+.0,.92,8); sticky(-4.0,7.26,.90,-12,(.75,.42,.45)); tumbler(-2.72,6.92,.90,.5); clips(-3.95,6.71,1.12)
    # jury box
    with k.at(4.01,0,0,-90): beads(-5.70,-.02,.855,-.004,.009,.032); [plate(-y,.795,.075,.040,-.004) for y in(.6,1.5,2.4,3.3,4.2)]
    with k.at(0,-.04,0): beads(4.06,6.48,.855,-.004,.009,.034)
    for x,y in((4.05,0),(4.05,5.75)): corner(x,y,0,.88,.115); 
    steno(4.05,.92,.951,86); steno(4.06,2.06,.951,97); steno(4.05,3.72,.951,84); pen(4.03,1.14,.951,80); pen(4.05,3.45,.951,100,(.30,.03,.03)); tumbler(4.05,2.92,.951,.4); 
    with k.at(4.05,4.72,.951,88):
        with k.blob(1.2): k.vc((.50,.30,.22),.7); k.box(0,0,0,.20,.10,.075,.004); k.vc((.90,.89,.86),.9); k.grid([[(math.cos(a/9*T)*(.02+.018*i),math.sin(a/9*T)*(.008+.010*i),.072+i*.024+.010*math.sin(a*2.3)*i) for a in range(10)] for i in range(4)],lambda i,j:(0,0))
    # your table, close up
    z=.76; tumbler(-1.04,1.42,z+.004,.62); coaster(-1.04,1.42,z); pen(-1.34,1.02,z,72); sticky(-1.17+.02,1.19-.02,z+.0145,-7); sticky(-1.50,1.36,z,12,(.42,.62,.72)); specs(-1.44,1.48,z,200); phone(-1.02,1.22,z,-84) if 0 else None; binder(-1.62,1.02+.0,z,-4) if 0 else None; clips(-1.24,1.60,z)
    binder(-2.36,1.42,z,6,(.16,.035,.03)); binder(-2.35,1.43,z+.045,-3,(.05,.08,.14)); phone(-2.02,1.28,z,18); tumbler(-2.52,1.12,z,.3); sticky(-1.80,1.24,z+.031,4)
    # theirs
    binder(1.30,1.45,z,-5,(.045,.10,.07)); binder(1.31,1.46,z+.045,4,(.05,.08,.14)); tumbler(1.62,1.40,z+.004,.8); coaster(1.62,1.40,z); pen(1.56,1.02,z,95,(.02,.02,.02)); sticky(1.94,1.12,z+.036,-6); bankers(3.02,1.56,z,12); phone(3.02,1.34,z,80); pen(2.98,1.24,z,30); specs(2.20,1.10,z,170)
    # the evidence table
    pen(-2.18,4.72,z,120); clips(-2.12,4.82,z); lay('paper3',-2.62,4.40,z,.215,.28,3,.002); [plate(-2.9+s*.45,.62,.0,.0) if 0 else None for s in(-1,1)]; tumbler(-3.70,4.80,z,.2)
    # under foot and on the wall
    paperball(-3.30,.78,0); paperball(2.02,-9.05,0)
    for x,y in((-1.95,1.95),(2.45,1.95)): k.brass(.35); k.lathe([(.055,0),(.055,.006),(.02,.010),(0,.010)],x,y,0,12); k.vc(BLACK,.5); k.tube([(x,y,.008),(x+.02,y-.10,.006),(x-.03,y-.22,.006)],.005,4)
def walks():
    # the front: cornerstone, bronze plates, pots, leaves, a bench, a mat
    F_=-22.25
    with k.at(-8.3,F_-.10,0):
        k.tx('lime',(1.0,.98,.95),.7); k.box(0,-.0,-.78,1.05,.05,.62,.008); letters('1891',.30,0,-.46,-.027,.012,lambda:k.vc((.20,.165,.12),.7))
    with k.at(1.95+.42,F_,0):
        with k.blob(): k.vc(BRONZE,.38,1); k.box(0,-.012,1.30,.52,.024,.70,.006); k.vc((.10,.07,.045),.4,1); k.box(0,-.026,1.33,.46,.004,.64,0)
        letters('HARLAN COUNTY',.048,0,1.88,-.030,.004,lambda:k.brass(.3)); letters('COURT HOUSE',.048,0,1.81,-.030,.004,lambda:k.brass(.3)); letters('OPEN 8 TO 5',.040,0,1.66,-.030,.004,lambda:k.brass(.3)); letters('MONDAY',.036,0,1.56,-.030,.004,lambda:k.brass(.3)); letters('TO FRIDAY',.036,0,1.50,-.030,.004,lambda:k.brass(.3)); letters('ALL ARE WELCOME',.032,0,1.39,-.030,.004,lambda:k.brass(.3))
    k.vc((.050,.045,.040),.95); k.box(0,-22.62,0,1.7,.62,.014,.004); k.vc((.16,.13,.10),.95); [top(-.8,.8,-22.62+s*.27-.01,-22.62+s*.27+.01,.0155) for s in(-1,1)]
    for s in(-1,1):   # stone urns at the top of the steps, a little overgrown
        with k.at(s*5.42,-23.45,.26):
            k.tx('lime',(1.0,1.0,1.0),.7)
            with k.blob(.8): k.box(0,0,0,.42,.42,.08,.01); k.lathe([(.16,.08),(.17,.12),(.09,.16),(.08,.22),(.14,.28),(.26,.38),(.31,.52),(.31,.60),(.36,.64),(.36,.69),(.31,.70),(.29,.62),(0,.60)],seg=20)
            q=random.Random(5+s)
            with k.blob(.6):
                for i in range(44): a=q.random()*T; r=.10+.30*q.random(); h=.72+.42*q.random()*(1-r); g=.10+.10*q.random(); k.vc((g*.55,g,g*.30),.7); u,v=math.cos(a),math.sin(a); k.grid([[(u*t_*r-v*w*e,v*t_*r+u*w*e,z_) for e in(-1,0,1)] for t_,z_,w in((.1,.62,.010),(.55,h+.06,.028),(1.0,h,.022),(1.25,h-.12,.002))],lambda i,j:(0,0),out=(0,0,1))
    q=random.Random(9)    # leaves that blew in overnight
    if 1:
        for i in range(150):
            x=q.uniform(-5,5); y=q.choice([q.uniform(-31,-26.1),q.uniform(-26,-23.3),q.uniform(-26.6,-26.1)]); 
            if y<-26: x=q.uniform(-13,16); z=-.96
            elif y>-23.67: z=0
            else: z=-.96+.16*(int((y+26)/.4667)+1); y=-26+.4667*(int((y+26)/.4667)+1)-.06*q.random()-.03
            s=q.uniform(.030,.055); a=q.random()*T; k.vc(q.choice([(.34,.17,.05),(.42,.26,.07),(.25,.12,.05),(.30,.28,.09)]),.85); u,v=math.cos(a)*s,math.sin(a)*s; L_=[(x-u,y-v,z+.006),(x-v*.55,y+u*.55,z+.016),(x+u,y+v,z+.007),(x+v*.55,y-u*.55,z+.013)]
            with k.blob(2.2): k.face(L_,out=(0,0,1))
    for x,rz in((8.6,0),(-10.4,0)):   # benches by the lawn
        with k.at(x,-26.55,-.96,rz):
            with k.blob(.8):
                k.vc((.045,.06,.05),.45,0); [k.tube([(s*.78,.24,.0),(s*.78,.20,.40),(s*.78,-.24,.42)],.022,6) for s in(-1,1)]; [k.tube([(s*.78,-.24,.42),(s*.78,-.24,0)],.022,6) for s in(-1,1)]; [k.tube([(s*.78,.20,.40),(s*.78,.30,.86)],.022,6) for s in(-1,1)]; k.oak('x',.95,.6); [k.box(0,-.20+i*.10,.42,1.75,.082,.030,.006) for i in range(5)]; 
                for i in range(3):
                    with k.at(0,.225+i*.028,.56+i*.12,0,0,-12): k.oak('x',.95,.6); k.box(0,0,0,1.75,.028,.085,.006)
            k.stop(0,0,1.75,.55,-1,.0)
    with k.at(6.9,-26.6,-.96):
        with k.blob(.8): k.vc((.045,.06,.05),.45); k.lathe([(.20,0),(.22,.03),(.24,.78),(.27,.80),(.27,.84),(.20,.90),(.12,.92),(.12,.88)],seg=18); [k.tube([(math.cos(a)*.235,math.sin(a)*.235,.06),(math.cos(a)*.255,math.sin(a)*.255,.77)],.010,4,False) for a in[i/14*T for i in range(14)]]
        k.stop(0,0,.5,.5,-1,0)
def lobby():
    S_=-22.0
    with k.at(0,S_,0,180):    # by the front doors: a directory, a stand with umbrellas
        with k.node('hall_up'):
            for x,n in((-2.98,'direct'),): k.oak('z',.85); k.box(x,-.02,1.50,.60,.04,1.26,.006); k.vc((.012,.014,.013),.8); k.box(x,-.042,1.55,.50,.006,1.16,0); sign('direct',.48,1.11,x,2.13,-.0465,.3)
    with k.at(1.75,-21.62,0):
        with k.blob(.9): k.brass(.3); k.lathe([(.12,0),(.13,.02),(.13,.50),(.14,.52),(.125,.52),(.12,.04),(0,.03)],seg=16); [((k.vc(c,.7)),k.tube([(math.cos(a)*.05,math.sin(a)*.05,.05),(math.cos(a)*.085,math.sin(a)*.085,.60)],[.020,.030],7),k.vc((.22,.10,.04),.4),k.tube([(math.cos(a)*.085,math.sin(a)*.085,.60),(math.cos(a)*.095,math.sin(a)*.095,.78),(math.cos(a)*.13,math.sin(a)*.13,.82),(math.cos(a)*.16,math.sin(a)*.16,.78)],.009,5)) for a,c in((.6,(.03,.035,.05)),(2.4,(.24,.03,.04)),(4.4,(.04,.09,.07)))]
        k.stop(0,0,.3,.3,0,.8)
    # radiators under the lobby windows, brass kick plates, a yellow wet-floor sign somebody forgot
    with k.at(0,S_,0,180): [radiator(x,16,.95) for x in(-3.9,3.9)]
    with k.at(4.15,-15.9,0,24):
        for s in(-1,1):
            with k.at(0,s*.12,0,0,0,s*11): k.vc((.80,.56,.03),.5); k.box(0,0,0,.28,.014,.60,.004); k.vc((.03,.03,.03),.6); 
            with k.at(0,s*.12,0,0 if s<0 else 180,0,-11 if s<0 else -11): letters('WET',.075,0,.44,-.0085,.001,lambda:k.vc((.03,.03,.03),.6)); letters('FLOOR',.060,0,.35,-.0085,.001,lambda:k.vc((.03,.03,.03),.6))
        k.stop(0,0,.32,.36,0,.6)
    # what people leave on benches, and what guards keep on tables
    lay('paper1',-5.93,-9.99,.452,.215,.28,20,.003); 
    with k.at(5.36,-9.98,.452,-20):
        with k.blob(): k.vc((.30,.05,.05),.9); k.grid([[(u*.11,v*.045,.012+.012*math.sin(u*3+v)) for u in(-1,-.6,-.2,.2,.6,1)] for v in(-1,0,1)],lambda i,j:(0,0),out=(0,0,1)); [k.tube([(.10,(i-1.5)*.020,.016),(.17+.01*(i%2),(i-1.5)*.028,.012)],.010,5) for i in range(4)]
    tumbler(1.55,-20.36,.755,.3); lay('legalpad',2.0,-20.45,.755,.15,.20,4,.006,(.75,.62,.2)); pen(2.10,-20.42,.755,70); k.brass(.3); 
    with k.at(1.52,-20.55,.83):
        with k.blob(): k.brass(.3); [k.lathe([(.009,0),(.012,.0),(.012,.002),(.009,.002)],i*.012,.01*(i%3),0,8) for i in range(5)]; k.vc((.55,.54,.50),.3,1); [k.box(.03+i*.018,-.04,0,.045,.012,.002,0) for i in range(3)]
    # brass rail plates on the detector, a floor mat before it
    k.vc((.045,.05,.055),.95); k.box(0,-19.75,0,1.1,1.5,.010,.003); k.box(0,-17.75,0,1.1,.9,.010,.003)
