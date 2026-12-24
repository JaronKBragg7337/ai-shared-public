import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; import random
from s_4 import mats
# ---- people from the two towns, as sets of little figures on a stand
def loft(k,rings,seg=10,cap=True,ref=(1,0,0)):
    """rings=[(centre,rx,ry)]: a smooth limb; rx along ref, ry across"""
    C=[Vector(c) for c,_,_ in rings]; R=[]
    for i,(c,rx,ry) in enumerate(rings):
        d=(C[min(i+1,len(C)-1)]-C[max(i-1,0)]).normalized(); y=d.cross(Vector(ref)).normalized(); x=y.cross(d).normalized(); R.append([C[i]+x*math.cos(a)*rx+y*math.sin(a)*ry for a in [j/seg*math.tau for j in range(seg)]])
    for i in range(len(R)-1):
        m=(C[i]+C[i+1])/2
        for j in range(seg): q=[R[i][j],R[i][(j+1)%seg],R[i+1][(j+1)%seg],R[i+1][j]]; k.poly(q,away=m,smooth=True)
    if cap: k.poly(R[0],toward=C[0]+(C[0]-C[1])*9,smooth=True); k.poly(R[-1],toward=C[-1]+(C[-1]-C[-2])*9,smooth=True)
def ball(k,c,r,sg=10,n=6,s=(1,1,1),a0=0,a1=1):
    c=Vector(c); P=lambda i,j:c+Vector((math.sin(t(i))*math.cos(j/sg*math.tau)*r*s[0],math.sin(t(i))*math.sin(j/sg*math.tau)*r*s[1],math.cos(t(i))*r*s[2])); t=lambda i:math.pi*(a0+(a1-a0)*i/n)
    for i in range(n):
        for j in range(sg):
            q=[P(i,j),P(i,j+1),P(i+1,j+1),P(i+1,j)]; q=q[1:] if i==0 and a0==0 else q[:3] if i==n-1 and a1==1 else q; k.poly(q,away=c,smooth=True)
def H(h): return tuple(((v/255+.055)/1.055)**2.4 if v>10 else v/3294.6 for v in ((h>>16)&255,(h>>8)&255,h&255))
def person(k,x,y,rz,skin,hair,top,bot,st='',ph=1,s=1):
    """one walker, front to -Y, stepping; st: coat skirt long hat bag case cup dog"""
    skin,hair,top,bot=H(skin),H(hair),H(top),H(bot); sw=.24*ph
    with k.at(x,y,0,rz=rz,sc=s):
        for sd in (-1,1):
            f=-sd*sw; hip=Vector((sd*.088,0,.90)); kn=Vector((sd*.092,f*.95-.02,.485+abs(f)*.02)); an=Vector((sd*.094,f*1.55+(.07 if f>0 else -.01),.085+(.055 if f>0 else 0))); lc=skin if 'skirt' in st else bot; lr=.8 if 'skirt' in st else 1
            k.set(lc,.8); loft(k,[(hip,.082,.088),(hip.lerp(kn,.5),.074,.080),(kn,.056*lr,.060*lr),(kn.lerp(an,.35),.054*lr,.060*lr),(an,.042*lr,.046*lr)],9)
            k.set(H(0x2a1c14) if sd else 0,.4); e=an+Vector((0,0,-.045)); tilt=.35 if f>0 else (-.12 if f<0 else 0); a=Vector((0,-1,-tilt)).normalized(); u=Vector((0,0,1)); loft(k,[(e-a*.075+u*.012,.034,.030),(e-a*.03+u*.015,.042,.045),(e+a*.05+u*.0,.044,.034),(e+a*.12-u*.010,.040,.024),(e+a*.165-u*.014,.022,.014)],8,ref=(1,0,0))
            sh=Vector((sd*.195,.0,1.385)); g=sd*sw*.85; el=sh+Vector((sd*.035,g*.75+.015,-.275)); ha=el+Vector((-sd*.012,g*.55-.105,-.215))
            if ('cup' in st and sd>0): el=sh+Vector((.05,-.03,-.265)); ha=el+Vector((-.045,-.215,.085))
            k.set(top,.85); loft(k,[(sh+Vector((-sd*.03,0,.02)),.05,.055),(sh,.055,.060),(sh.lerp(el,.5),.048,.052),(el,.043,.046),(el.lerp(ha,.85),.034,.037)],8); k.set(skin,.6); d=(ha-el).normalized(); loft(k,[(ha-d*.02,.024,.026),(ha+d*.03,.026,.036),(ha+d*.075,.022,.032),(ha+d*.10,.012,.018)],7)
            if 'case' in st and sd<0: k.set(H(0x5a3a22),.45); p=ha+d*.06; k.box(p.x,p.y,p.z-.33,.085,.40,.28,b=.012); k.set((.70,.50,.2),.3,1); [k.box(p.x-.044,p.y+q,p.z-.10,.006,.03,.03) for q in (-.12,.12)]; k.set(H(0x2a1a10),.5); k.tube([(p.x,p.y-.06,p.z-.05),(p.x,p.y-.05,p.z-.01),(p.x,p.y+.05,p.z-.01),(p.x,p.y+.06,p.z-.05)],.009,5)
            if 'cup' in st and sd>0: p=ha+d*.05; k.set((.86,.84,.78),.5); k.lathe([(.028,-.06),(.036,.055),(0,.055)],p.x-.0,p.y-.03,p.z+.01,12); k.set((.10,.05,.03),.5); k.lathe([(.039,.055),(.039,.068),(0,.07)],p.x,p.y-.03,p.z+.01,12)
            if 'shop' in st and sd<0: p=ha+d*.07; k.set(H(0xb8862a),.7); k.prism([(p.x-.05,p.z-.40),(p.x+.05,p.z-.40),(p.x+.045,p.z-.08),(p.x-.045,p.z-.08)],p.y-.13,p.y+.13); k.set((.85,.82,.75),.7); [k.tube([(p.x,p.y-.06,p.z-.08),(p.x,p.y-.04,p.z+.0),(p.x,p.y+.04,p.z+.0),(p.x,p.y+.06,p.z-.08)],.005,4)]
        lean=-.02; k.set(bot,.8); loft(k,[((0,0,.86),.165,.115),((0,0,.95),.168,.118),((0,0,1.02),.150,.105)],14); k.set(top,.85)
        w=1 if 'long' not in st else .93; loft(k,[((0,0,.985),.158*w,.112),((0,0,1.08),.150*w,.108),((0,lean*.5,1.22),.172*w,.122),((0,lean,1.34),.192*w,.118),((0,lean,1.42),.172*w,.098),((0,lean,1.468),.095*w,.070),((0,lean,1.485),.062,.056)],14,ref=(1,0,0))
        if 'coat' in st: loft(k,[((0,0,1.04),.160,.118),((0,.0,.90),.186,.140),((0,.0,.72),.205,.170),((0,.01,.56),.214,.185)],14,cap=False); loft(k,[((0,.01,.565),.206,.177),((0,.0,.72),.197,.162)],14,cap=False); k.set(tuple(v*.45 for v in top),.6); [k.lathe([(.010,-.004),(0,-.006)],.028,-.119-abs(z-1.1)*.03,z,7,'y') for z in (1.12,1.24)]; k.box(0,-.0,1.0,.33,.24,.035,b=.01)
        if 'skirt' in st: k.set(bot,.8); loft(k,[((0,0,1.0),.155,.112),((0,0,.86),.190,.150),((0,0,.66),.222,.200),((0,0,.56),.236,.216)],16,cap=False); loft(k,[((0,0,.565),.230,.210),((0,0,.72),.205,.175)],16,cap=False)
        if 'collar' in st: k.set((.84,.82,.76),.7); k.poly([(-.05,-.095,1.455),(.05,-.095,1.455),(0,-.122,1.30)],toward=(0,-9,1.4)); k.set(H(0x6b1f24),.6); k.poly([(-.014,-.110,1.44),(.014,-.110,1.44),(.018,-.127,1.26),(0,-.130,1.235),(-.018,-.127,1.26)],toward=(0,-9,1.4))
        if 'bag' in st: k.set(H(0x4a3020),.5); k.box(.215,.03,.84,.09,.28,.22,b=.02); k.tube([(.20,.03,1.04),(.10,-.11,1.24),(-.08,-.10,1.42),(-.13,.0,1.46),(-.05,.11,1.36),(.14,.10,1.14),(.20,.04,1.04)],.011,5)
        if 'pack' in st: k.set(H(0x8a2a1a),.75); k.box(0,.185,1.04,.28,.15,.38,b=.045); k.set(H(0x3a1a14),.7); k.box(0,.265,1.08,.20,.05,.17,b=.02); [k.tube([(q*.10,.12,1.42),(q*.125,.0,1.475),(q*.125,-.115,1.36),(q*.14,-.09,1.18),(q*.15,.06,1.09)],.014,5) for q in (-1,1)]
        k.set(skin,.6); loft(k,[((0,lean,1.46),.050,.050),((0,lean-.008,1.56),.046,.048)],9,cap=False); hc=(0,lean-.018,1.655); ball(k,hc,.1,14,8,(.90,1.0,1.18)); k.lathe([(.016,-.120),(.0,-.150)],0,lean+.002,1.635,5,'y') if False else ball(k,(0,lean-.118,1.635),.016,6,4,(.8,1.1,1)); [ball(k,(q*.090,lean-.005,1.65),.020,6,4,(.5,.9,1.2)) for q in (-1,1)]
        k.set((.02,.018,.016),.25); [ball(k,(q*.034,lean-.107,1.672),.0095,6,4,(1.1,.6,1)) for q in (-1,1)]; k.set(tuple(v*.8 for v in hair),.8); [k.beam((q*.020,lean-.114,1.697),(q*.052,lean-.103,1.697),.006,.007) for q in (-1,1)]; k.set(tuple(v*n for v,n in zip(skin,(.72,.45,.42))),.5); k.beam((-.019,lean-.1085,1.603),(.019,lean-.1085,1.603),.006,.006)
        k.set(hair,.75)
        if 'bald' not in st: ball(k,(0,lean+.004,1.672),.108,14,6,(.93,1.03,1.17),0,.52 if 'long' not in st else .56); ball(k,(0,lean+.028,1.640),.100,12,6,(.95,.95,1.15),.2,.80)
        if 'long' in st: loft(k,[((0,lean+.045,1.68),.095,.065),((0,lean+.062,1.56),.105,.060),((0,lean+.070,1.44),.100,.045),((0,lean+.072,1.36),.070,.028)],10)
        if 'bun' in st: ball(k,(0,lean+.115,1.745),.048,9,6)
        if 'hat' in st: hz=1.735; k.set(H(0x4a3a2a),.8); k.lathe([(.112,.005),(.165,-.006),(.172,.0),(.165,.006),(.112,.014)],0,lean-.01,hz,18); k.lathe([(.108,.008),(.100,.085),(.075,.10),(0,.090)],0,lean-.01,hz,18); k.set(H(0x1c1410),.6); k.lathe([(.1095,.010),(.107,.034)],0,lean-.01,hz,18)
        if 'cap' in st: hz=1.70; k.set(top,.75); ball(k,(0,lean-.002,hz-.02),.112,14,5,(.94,1.03,1.0),0,.5); k.box(0,lean-.150,hz-.012,.13,.11,.012,b=.004)
def walkers(id):
    k=K('w'); person(k,-1.45,-.10,90,0xe0b899,0x2e2018,0x23324a,0x3a3226,'coat collar case hat',1); person(k,-.62,.30,90,0x8a5a3a,0x1a1410,0x8a2a1a,0x1f2a3a,'long skirt bag',-1); person(k,.18,-.22,-90,0xc99a74,0x4a3020,0xb8862a,0x2a3a4a,'pack cap',1); person(k,.98,.22,90,0xf1d3bd,0x9a7a4a,0x2f4a36,0x4a5466,'long coat cup',-1); person(k,1.70,-.18,-90,0x4a2c1c,0x1a1410,0xd8d4cc,0x2a2a2c,'collar shop',1)
    # a piece of World 2's street with its crosswalk stripes
    b=K('st'); b.set((.055,.055,.058),.92); b.box(0,0,-.02,4.6,1.7,.02); b.set((.74,.72,.66),.85); [b.box(-2.0+i*.80,0,0,.42,1.5,.006) for i in range(6)]
    display(id,[k.build(),b.build()],'City Walkers',6,'stone',H=.045,m=.03,tris_max=11500,size=1024,shelf=512,view=(-.5,-1.6,.55))
def folk(id):
    # Ashgrove's people really are made of boxes, so here they are as painted wooden toys
    P=[(-1.35,.05,8,1.0,1,2,1,0,'hat'),(-.72,-.05,-5,.96,0,1,0,3,'skirt'),(-.10,.08,4,1.0,2,4,3,2,''),(.48,-.10,-10,.62,3,5,5,1,''),(.94,.05,12,.85,1,0,4,0,'long')]
    SK=[[.87,.68,.54],[.72,.52,.38],[.58,.42,.30],[.93,.76,.62],[.66,.48,.34]]; HA=[[.22,.16,.12],[.42,.30,.18],[.62,.52,.36],[.75,.72,.68],[.28,.24,.22],[.52,.34,.24]]; SH=[[.62,.24,.20],[.24,.36,.56],[.30,.50,.34],[.76,.62,.28],[.52,.34,.52],[.32,.44,.44],[.80,.78,.72]]; PA=[[.24,.26,.30],[.34,.30,.26],[.30,.34,.42],[.42,.38,.32]]
    L=lambda c:tuple(v**2.2 for v in c); k=K('f'); done={}
    def tw(c):
        key='tw_%02d'%len(done); c=tuple(c)
        if c not in done: done[c]=key; wood(key,tuple(min(.9,v*1.12) for v in L(c)),.80,'z',.42,.30,.04)
        k.tex(done[c])
    for x,y,rz,s,sk,ha,sh,pa,st in P:
        with k.at(x,y,0,rz=rz,sc=s):
            b=.022; tw(PA[pa]); [k.box(q*.11,0,.05,.16,.18,.80,b=b) for q in (-1,1)] if 'skirt' not in st else k.prism([(-.25,.42),(.25,.42),(.17,.88),(-.17,.88)],-.14,.14,b=.02); 
            if 'skirt' in st: tw(SK[sk]); [k.box(q*.09,0,.05,.12,.13,.40,b=.015) for q in (-1,1)]
            tw([.16,.11,.08]); [k.box(q*(.11 if 'skirt' not in st else .09),-.03,0,.165 if 'skirt' not in st else .13,.25,.075,b=.02) for q in (-1,1)]
            tw(SH[sh]); k.box(0,0,.82,.40,.24,.54,b=.03); [k.box(q*.262,0,.93,.10,.14,.40,b=.025) for q in (-1,1)]; tw(SK[sk]); [k.box(q*.262,0,.835,.085,.115,.10,b=.02) for q in (-1,1)]; k.box(0,0,1.355,.10,.10,.05); k.box(0,0,1.385,.235,.215,.25,b=.032); k.box(0,-.115,1.485,.035,.03,.045,b=.008)
            tw(HA[ha]); k.box(0,.005,1.595,.255,.235,.075,b=.025); k.box(0,.112,1.44 if 'long' not in st else 1.24,.25,.035,.20 if 'long' not in st else .40,b=.012); 
            if 'long' in st: [k.box(q*.122,.03,1.36,.025,.15,.26,b=.01) for q in (-1,1)]
            k.set((.02,.018,.015),.3); [k.box(q*.052,-.1085,1.53,.022,.006,.030,b=.002) for q in (-1,1)]; k.set((.30,.06,.05),.5); k.box(0,-.1085,1.435,.062,.005,.012); 
            if 'hat' in st: tw([.55,.42,.25]); k.box(0,0,1.655,.38,.36,.028,b=.012); k.box(0,0,1.68,.25,.23,.10,b=.025); k.set((.18,.03,.02),.5); k.box(0,0,1.685,.256,.236,.026)
            else: k.set((.70,.62,.42),.4); [k.box(0,-.1215,z,.022,.004,.022,b=.003) for z in (1.02,1.14,1.26)]
    # a dog and a cat
    with k.at(1.52,.12,0,rz=-28):
        c=[.55,.38,.22]; d=[.36,.24,.14]; tw(c); k.box(0,0,.20,.26,.56,.24,b=.035); k.box(0,-.36,.40,.21,.20,.21,b=.03); [k.box(q*.085,w,0,.075,.085,.24,b=.018) for q in (-1,1) for w in (-.20,.20)]; tw(d); k.box(0,-.485,.42,.11,.12,.09,b=.02); [k.box(q*.085,-.36,.565,.06,.05,.11,b=.014) for q in (-1,1)]; k.beam((0,.27,.40),(0,.42,.58),.055,.055); k.set((.02,.018,.015),.3); [k.box(q*.052,-.462,.525,.024,.006,.030) for q in (-1,1)]; k.box(0,-.547,.475,.045,.008,.032); k.set((.45,.04,.03),.5); k.box(0,-.265,.40,.225,.035,.17,b=.01)
    with k.at(1.88,-.28,0,rz=22):
        c=[.62,.60,.57]; d=[.40,.38,.36]; tw(c); k.box(0,0,.12,.19,.38,.18,b=.03); k.box(0,-.25,.26,.17,.14,.16,b=.025); [k.box(q*.06,w,0,.055,.06,.15,b=.014) for q in (-1,1) for w in (-.13,.13)]; tw(d); [k.prism([(q*.055-.03,.415),(q*.055+.03,.415),(q*.055,.495)],-.27,-.235) for q in (-1,1)]; k.beam((0,.18,.27),(0,.24,.54),.04,.04); k.set((.10,.30,.10),.2); [k.box(q*.040,-.3215,.345,.026,.005,.022) for q in (-1,1)]; k.set((.45,.15,.15),.5); k.box(0,-.3215,.318,.02,.006,.014)
    display(id,[k.build()],'Ashgrove Townsfolk',5,'grass',H=.045,m=.05,tris_max=11500,size=1024,shelf=512,view=(-.35,-1.6,.45))
IT={'city-walkers-set':walkers,'ashgrove-townsfolk':folk}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_9.jpg')
