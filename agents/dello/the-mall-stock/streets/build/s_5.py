import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; import random
from s_4 import mats,WAL,OAK
def link(k,a,b,r=.012,w=.0045):
    """a chain from a to b"""
    a,b=Vector(a),Vector(b); d=b-a; n=max(2,round(d.length/(r*3.1))); u=d.normalized(); s=u.cross(Vector((0,1,0)) if abs(u.y)<.9 else Vector((1,0,0))).normalized(); t=u.cross(s)
    for i in range(n): p=a+d*(i/n); q=a+d*((i+1.12)/n); e=s if i%2 else t; [k.beam(p+e*r*.45*g,q+e*r*.45*g,w,w,caps=False) for g in (-1,1)]
def nut(k,x,y,z,r,h,ax='z',seg=5): k.lathe([(r,0),(r*.86,h),(0,h)],x,y,z,seg,ax,smooth=False)
def hydrant(id):
    k=K('hy'); k.tex('red_'); k.lathe([(0,0),(.17,0),(.17,.028),(.115,.034),(.112,.10)],0,0,0,28); k.lathe([(.112,.10),(.155,.104),(.155,.13),(.110,.136),(.105,.20),(.105,.46),(.115,.50),(.15,.505),(.15,.53),(.15,.532),(.15,.556),(.138,.562)],0,0,0,28)
    for z,r,n in ((.028,.143,8),(.13,.135,8),(.556,.133,8)): [nut(k,math.cos(i/n*math.tau)*r,math.sin(i/n*math.tau)*r,z,.012,.014,seg=6) for i in range(n)]
    k.tex('cap_'); k.lathe([(.138,.562),(.138,.60),(.128,.645),(.10,.69),(.06,.722),(.035,.73)],0,0,0,28); [k.beam((math.cos(a)*.139,math.sin(a)*.139,.58),(math.cos(a)*.062,math.sin(a)*.062,.724),.014,.012) for a in [i/6*math.tau for i in range(6)]]; k.lathe([(.035,.73),(.035,.75),(.026,.755)],0,0,0,16); nut(k,0,0,.755,.024,.045)
    # two hose outlets and the big pumper outlet in front
    for ax,s,r,z in (('x',-1,.052,.40),('x',1,.052,.40),('y',-1,.078,.36)):
        P=lambda q:(q*s*1.0); L=[(r*.95,P(.09)),(r*.95,P(.125)),(r*1.22,P(.128)),(r*1.22,P(.142))]; k.tex('red_'); k.lathe(L,0,0,z,24,ax); k.tex('cap_'); k.lathe([(r*1.15,P(.142)),(r*1.15,P(.178)),(r*1.0,P(.190)),(r*.55,P(.194))],0,0,z,20,ax); k.lathe([(r*.36,P(.19)),(r*.33,P(.222)),(0,P(.222))],0,0,z,5,ax,smooth=False)
        for i in range(8): a=i/8*math.tau; e=r*1.17; c=(math.cos(a)*e,math.sin(a)*e); p=(P(.16),c[0],z+c[1]) if ax=='x' else (c[0],P(.16),z+c[1]); k.box(p[0],p[1],p[2]-.007,.03 if ax=='x' else .012,.03 if ax=='y' else .012,.014)
    k.tex('chn'); 
    for s in (-1,1): L=[(s*.165,-.0+.0,.345),(s*.150,-.035,.30),(s*.115,-.06,.31),(s*.09,-.065,.36)]; [link(k,a,b,.010,.004) for a,b in zip(L,L[1:])]
    L=[(.0,-.165,.275),(.03,-.150,.235),(.055,-.12,.245),(.06,-.095,.29)]; [link(k,a,b,.010,.004) for a,b in zip(L,L[1:])]
    paint('red_',(.42,.030,.018),.42,(.16,.07,.04),.8,.3,.28,.04); paint('cap_',(.62,.42,.06),.4,(.26,.16,.08),.8,.3,.25,.03); metal('chn',(.42,.41,.39),.5,.4); finish(id,[k.build()],size=1024,shelf=512,view=(-.8,-1.5,.45))
def bench(id):
    mats(); wood('slt',(.36,.185,.075),.5,'x',.55,1,.5); paint('irn',(.020,.028,.024),.45,(.22,.12,.06),.7,.3); k=K('b'); L=1.60; S=[]   # seat curve (y,z)
    seat=[(-.235,.425),(-.165,.436),(-.095,.434),(-.025,.426),(.045,.418)]; back=[(.135,.50,72),(.165,.585,74),(.192,.67,76),(.215,.755,78),(.236,.84,80)]
    k.tex('slt'); [k.box(0,y,z,L,.060,.026,b=.006) for y,z in seat]
    for y,z,a in back:
        with k.at(0,y,z,rx=a-90): k.box(0,0,-.033,L,.026,.066,b=.006)
    k.tex('irn')
    for x in (-L/2+.16,L/2-.16,0):
        mid=x==0; T=lambda pts,r=.014:k.tube([(x,y,z) for y,z in pts],r,6)
        k.beam((x,-.25,.412),(x,.08,.400),.05,.022); k.beam((x,.07,.40),(x,.255,.90),.05,.022,(0,1,0)); 
        if mid: k.beam((x,-.05,.40),(x,-.08,0),.045,.025,(0,1,0)); k.beam((x,.10,.42),(x,.20,0),.045,.025,(0,1,0)); k.box(x,.06,0,.06,.36,.02); continue
        # curled legs and arm
        arc=lambda cy,cz,r,a0,a1,n=9:[(cy+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cz+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
        T([(-.21,.41),(-.225,.32),(-.20,.22),(-.21,.10),(-.27,.012)],.017); T([(.10,.41),(.13,.30),(.17,.18),(.22,.08),(.30,.012)],.017); T([(-.20,.22),(-.08,.27),(.05,.25),(.15,.22)],.012); T(arc(-.055,.33,.062,-80,250,12),.009); T(arc(.05,.335,.045,-90,260,11),.008)
        T([(-.22,.43),(-.245,.52),(-.255,.60)],.015); T([(-.255,.60),(-.29,.625),(-.275,.655),(-.22,.655),(-.05,.64),(.08,.645),(.175,.655)],.016); T(arc(-.12,.545,.055,-60,250,11),.008); T(arc(.00,.545,.045,-120,200,10),.008); T([(-.19,.43),(-.12,.49)],.008)
        [k.lathe([(0,0),(.035,0),(.035,.012),(0,.016)],x,y,0,10) for y in (-.27,.30)]
    [k.lathe([(.008,0),(.008,.004),(0,.006)],x,y,z+.026,8) for x in (-L/2+.16,L/2-.16) for y,z in seat]
    finish(id,[k.build()],size=1024,shelf=512,view=(-.9,-1.4,.6))
def mailbox(id):
    k=K('mb'); k.tex('pst'); k.box(0,.10,0,.095,.095,1.02,b=.008); k.box(0,-.02,1.0,.16,.46,.035,b=.006); k.beam((0,.09,.70),(0,-.16,.99),.06,.06); k.lathe([(0,0),(.15,0),(.13,.03),(.06,.045)],0,.10,0,12) if False else None
    k.tex('box_'); W,H,D=.17,.215,.48; n=12; pr=[(-W/2,0),(W/2,0)]+[(W/2*math.cos(a),H-W/2+W/2*math.sin(a)) for a in [i/n*math.pi for i in range(n+1)]]
    with k.at(0,-.02,1.036): 
        k.prism(pr,-D/2,D/2,b=.004); pr2=[(x*1.05,(z-.002)*1.02) for x,z in pr]; k.prism(pr2,-D/2-.018,-D/2+.004,b=.004); [k.prism([(x*1.012,z*1.008) for x,z in pr],y,y+.008) for y in (-.12,.02,.16)]
        k.tex('stlx'); k.tube([(-.022,-D/2-.018,H-.035),(-.022,-D/2-.04,H-.035),(.022,-D/2-.04,H-.035),(.022,-D/2-.018,H-.035)],.005,6); [k.cyl((s*.06,-D/2-.02,.012),(s*.035,-D/2-.02,.012),.006,seg=6) for s in (-1,1)]
        k.tex('flg'); k.box(W/2+.012,-.05,.10,.004,.022,.19); k.box(W/2+.012,-.095,.235,.004,.11,.055,b=.001); k.tex('stlx'); k.cyl((W/2,-.05,.108),(W/2+.02,-.05,.108),.012,seg=10)
    o=k.build(); f=words('no7',[('7',.5,.95,(240,232,210),'georgiab.ttf')],160,160,(30,62,82,0) if False else (26,54,70)); 
    k2=K('grs'); r=random.Random(3); k2.set((.13,.20,.05),.9)
    for i in range(46): a=r.uniform(0,6.28); q=r.uniform(.05,.17); p=Vector((math.cos(a)*q,.10+math.sin(a)*q,0)); h=r.uniform(.07,.19); t=p+Vector((math.cos(a)*.05,math.sin(a)*.05,h)); s=Vector((-math.sin(a),math.cos(a),0))*.006; [k2.poly([p-s,p+s,t],toward=p+Vector((math.cos(a),math.sin(a),0))*g) for g in (1,-1)]
    wood('pst',(.40,.27,.15),.45,'z',.8,1,.2); paint('box_',(.022,.062,.090),.38,(.45,.45,.46),.8,1,.2); metal('stlx',(.55,.55,.56),.35); paint('flg',(.55,.035,.02),.4); finish(id,[o,k2.build(),plane('n',pic('n7',f,.4),0,-.2795,1.115,.075,.075)],size=1024,shelf=384,view=(1.0,-1.4,.45))
def swing(id):
    mats(); k=K('sw'); W,H,D=3.4,2.45,1.7; k.tex('pip'); k.cyl((-W/2,0,H-.04),(W/2,0,H-.04),.045,seg=14)
    for s in (-1,1):
        x=s*(W/2-.10); [k.cyl((x,0,H-.05),(x+s*.12,q*D/2,0),.036,seg=12) for q in (-1,1)]; k.cyl((x+s*.055,-D/4*1.05,H/2-.05),(x+s*.055,D/4*1.05,H/2-.05),.022,seg=10); [k.lathe([(0,0),(.075,0),(.075,.012),(.04,.03)],x+s*.12,q*D/2,0,12) for q in (-1,1)]; k.lathe([(0,0),(.05,0),(.055,.02),(.02,.04),(0,.042)],s*(W/2),0,H-.04,12,'x') if s>0 else k.lathe([(0,0),(.05,0),(.055,-.02),(.02,-.04),(0,-.042)],s*(W/2),0,H-.04,12,'x'); k.box(x,0,H-.12,.10,.12,.14,b=.012)
    fr=k; SW=[]
    for cx,sw in ((-.62,0),(.62,0)):   # each swing is its own part, hanging from its own point on the bar, so it can move
        fr.tex('brs'); [fr.lathe([(.022,-.012),(.022,.012)],cx+q*.235,0,H-.10,10,'y') for q in (-1,1)]; k=K('swing_'+'ab'[len(SW)])
        t=math.radians(sw); L=1.92; ax=Vector((0,math.sin(t),-math.cos(t)))
        for q in (-1,1): p=Vector((q*.235,0,0)); k.tex('chn'); link(k,p,p+ax*L,.016,.0062); k.tex('rub'); k.lathe([(.011,0),(.011,.01)],p.x,0,0,6) if False else None; k.tex('red_'); k.cyl(p+ax*(L*.52),p+ax*(L*.66),.011,seg=8)
        c=ax*(L+.01); k.tex('rub'); N_=8
        for i in range(N_):
            a,b=-.25+i*.5/N_,-.25+(i+1)*.5/N_; za,zb=-.075*(1-(a/.25)**2),-.075*(1-(b/.25)**2); u=Vector((0,math.cos(t),math.sin(t))); A,B=c+Vector((a,0,za)),c+Vector((b,0,zb)); nz_=Vector((0,0,.016)); k.poly([A-u*.075+nz_,B-u*.075+nz_,B+u*.075+nz_,A+u*.075+nz_],toward=c+Vector((0,0,5)),smooth=True); k.poly([A-u*.075,B-u*.075,B+u*.075,A+u*.075],toward=c-Vector((0,0,5)),smooth=True); [k.poly([A+u*g*.075,B+u*g*.075,B+u*g*.075+nz_,A+u*g*.075+nz_],away=c) for g in (-1,1)]
        SW.append((k,cx))
    paint('pip',(.09,.24,.34),.4,(.45,.44,.42),.8,1,.2,.03); paint('red_',(.48,.05,.03),.4); metal('chn',(.46,.46,.45),.45,.35); metal('brs',(.55,.42,.2),.4); plain('rub',(.022,.022,.024),.7,0,.3); P=[]
    for q,cx in SW: o=q.build(); o.matrix_world=Matrix.Translation((cx,0,H-.09)); P.append(o)
    finish(id,[fr.build(),*P],size=1024,shelf=512,tris_max=11500,parts=True,view=(-.8,-1.5,.4))
def sbin(id):
    k=K('bin'); k.tex('grb'); n=28; R0,R1,H=.235,.30,.88
    for i in range(n): a=i/n*math.tau; P=lambda r,z:(math.cos(a)*r,math.sin(a)*r,z); up=(math.cos(a),math.sin(a),0); L=[P(R0,.06),P(R0+.01,.40),P(R1-.02,.74),P(R1+.03,H)]; [k.beam(p,q,.032,.006,up,caps=False) for p,q in zip(L,L[1:])]
    for r,z,h in ((R0+.004,.05,.05),(R0+.018,.42,.04),(R1+.028,H-.03,.045)): k.lathe([(r,z),(r+.012,z),(r+.012,z+h),(r,z+h),(r,z)],0,0,0,36)
    k.lathe([(0,.045),(R0,.045),(R0,.06)],0,0,0,28); k.lathe([(0,0),(.15,0),(.15,.02),(.05,.03),(.05,.05)],0,0,0,20); k.tex('lin'); k.lathe([(0,.07),(R0-.02,.07),(R1-.04,.80)],0,0,0,28); k.lathe([(R1-.045,.80),(R0-.025,.075),(0,.075)],0,0,0,28); k.tex('blkb'); k.lathe([(R1+.035,.90),(R1+.015,.875),(R1-.04,.79),(R1-.05,.60),(0,.55)],0,0,0,32)
    k.tex('grb'); k.lathe([(R1+.048,.895),(R1+.055,.91),(R1+.045,.925),(R1+.0,.935),(.19,.955),(.185,.945),(.19,.935),(R1+.02,.905)],0,0,0,36); r=random.Random(3); k.set((.70,.66,.56),.8); [k.lathe([(.0,-.02),(.035,-.012),(.045,.01),(.02,.03),(0,.032)],r.uniform(-.1,.1),r.uniform(-.1,.1),.60+i*.02,7,'xyz'[i%3],smooth=False) for i in range(6)]; k.set((.60,.10,.07),.4); k.cyl((.08,-.05,.60),(.05,-.02,.72),.03,.036,14); k.box(-.08,-.06,.58,.12,.09,.02) 
    paint('grb',(.018,.060,.040),.42,(.24,.15,.09),.75,.4,.2,.03); metal('lin',(.45,.46,.46),.5,.35); plain('blkb',(.02,.02,.022),.35,0,.4,30); finish(id,[k.build()],size=1024,shelf=512,view=(-.8,-1.5,.7))
def bike(id):
    mats(); R=.335; f=(0,-.53,R); r_=(0,.53,R); o=[]
    def wheel(nm,c):
        k=K(nm); k.tex('tyr'); k.lathe([(R-.030,-.014),(R-.008,-.017),(R,-.008),(R,.008),(R-.008,.017),(R-.030,.014)],0,0,0,44,'x'); k.tex('rim'); k.lathe([(R-.028,.013),(R-.042,.009),(R-.042,-.009),(R-.028,-.013)],0,0,0,44,'x'); k.tex('chrome'); k.lathe([(0,-.05),(.010,-.05),(.010,-.032),(.022,-.030),(.022,-.026),(.013,-.022),(.013,.022),(.022,.026),(.022,.030),(.010,.032),(.010,.05),(0,.05)],0,0,0,12,'x')
        for i in range(28): a=i/28*math.tau; b=a+(.35 if i%4<2 else -.35); s=1 if i%2 else -1; k.cyl((s*.027,math.cos(a)*.021,math.sin(a)*.021),(0,math.cos(b)*(R-.04),math.sin(b)*(R-.04)),.0012,seg=3,caps=False)
        q=k.build(); q.location=c; return q
    k=K('frame'); bb=(0,.09,.295); seat=(0,.245,.80); hd0=(0,-.335,.655); hd1=(0,-.300,.80); k.tex('orn'); T=lambda a,b,r:k.cyl(a,b,r,seg=12,caps=False)
    T(bb,seat,.0165); T((0,.215,.735),(0,-.315,.765),.0165); T(bb,(0,-.33,.675),.019); T(hd0,hd1,.021); [T((s*.02,.10,.295),(s*.052,.53,R),.0095) for s in (-1,1)]; [T((s*.012,.225,.745),(s*.052,.53,R),.0085) for s in (-1,1)]; k.lathe([(.024,-.035),(.024,.035)],*bb,14,'x'); T((-.035,.30,.52),(.035,.30,.52),.006)
    k.tex('chrome'); k.cyl(seat,(0,.265,.895),.0125,seg=10); k.lathe([(.022,0),(.022,.02)],.0,.243,.79,12); k.box(0,.268,.89,.045,.05,.02,b=.005)
    # saddle
    k.tex('lea'); S=[(.40,.075,.012),(.36,.080,.0),(.28,.062,-.004),(.20,.030,.0),(.14,.021,.006),(.115,.012,.004)]
    for (y0,w0,d0),(y1,w1,d1) in zip(S,S[1:]):
        for s in (-1,1): k.poly([(0,y0,.955-d0+.012),(0,y1,.955-d1+.010),(s*w1,y1,.945-d1),(s*w0,y0,.945-d0)],toward=(0,(y0+y1)/2,9),smooth=True); k.poly([(s*w0,y0,.945-d0),(s*w1,y1,.945-d1),(s*w1*.9,y1,.915-d1),(s*w0*.92,y0,.912-d0)],toward=(s*9,(y0+y1)/2,.9),smooth=True)
    k.poly([(-.075,.40,.933),(.075,.40,.933),(.069,.40,.90),(-.069,.40,.90)],toward=(0,9,.9)); k.poly([(-.075,.40,.933),(0,.40,.955),(.075,.40,.933)],toward=(0,9,.9)); k.tex('chrome'); [k.tube([(s*.03,.14,.915),(s*.022,.27,.895),(s*.045,.385,.915)],.004,6) for s in (-1,1)]
    # mudguards, chain, rear rack, stand, lights
    k.tex('orn')
    for (cx,cy,cz),a0,a1 in ((r_,-20,170),):
        n=16
        for i in range(n):
            A,B=[math.radians(180-(a0+(a1-a0)*(i+j)/n)) for j in (0,1)]; P=lambda t,s,q:(s*.024,cy+math.cos(t)*(R+.018-q),cz+math.sin(t)*(R+.018-q)); [k.poly([P(A,0,-.006),P(B,0,-.006),P(B,s,.002),P(A,s,.002)],away=(0,cy,cz),smooth=True) for s in (-1,1)]; [k.poly([P(A,0,-.004),P(B,0,-.004),P(B,s,.004),P(A,s,.004)],toward=(0,cy,cz),smooth=True) for s in (-1,1)]
    k.tex('chrome'); [k.tube([(s*.055,.53,R),(s*.055,.60,.745),(s*.055,.30,.745)],.005,6) for s in (-1,1)]; k.tube([(-.055,.30,.745),(.055,.30,.745)],.005,6); k.tube([(-.055,.66,.745),(.055,.66,.745)],.005,6); [k.tube([(x,.30,.748),(x,.66,.748)],.004,6) for x in (-.055,-.02,.02,.055)]; k.tube([(.05,.45,.29),(.10,.50,.015)],.007,6); k.box(.105,.505,.0,.03,.03,.02); k.tex('redl'); k.lathe([(.022,0),(.020,.014),(0,.018)],0,.665,.72,12,'y')
    k.tex('chm'); [k.beam((.045,.10,.295+z),(.045,.53,R+w),.005,.009) for z,w in ((.085,.030),(-.085,-.030))]; k.lathe([(.032,-.002),(.032,.002)],.045,.53,R,16,'x'); fr=k.build()
    c=K('crank'); c.tex('chrome'); c.lathe([(.088,-.002),(.092,0),(.088,.002),(.066,.002),(.066,-.002),(.088,-.002)],.045,0,0,30,'x'); [c.beam((.045,0,0),(.045,math.cos(a)*.07,math.sin(a)*.07),.012,.004) for a in [i/5*math.tau for i in range(5)]]; c.beam((.058,0,0),(.066,-.12,-.115),.014,.018); c.beam((-.05,0,0),(-.058,.12,.115),.014,.018); c.cyl((-.05,0,0),(.058,0,0),.010,seg=8); c.tex('tyr'); c.box(.11,-.12,-.127,.09,.075,.022,b=.005); c.box(-.105,.12,.104,.09,.075,.022,b=.005); cr=c.build(); cr.location=bb
    s=K('steer'); s.tex('orn'); [s.tube([(q*.018,-.345,.645),(q*.045,-.385,.60),(q*.05,-.53,R)],.0105,8) for q in (-1,1)]; s.box(0,-.350,.635,.07,.03,.026,b=.006); s.tex('chrome'); s.cyl((0,-.298,.80),(0,-.278,.93),.013,seg=10); s.beam((0,-.278,.915),(0,-.345,.945),.025,.025); s.tube([(-.30,-.235,.965),(-.24,-.29,.965),(-.14,-.345,.95),(.14,-.345,.95),(.24,-.29,.965),(.30,-.235,.965)],.0105,8); s.tex('lea'); [s.cyl((q*.305,-.23,.965),(q*.225,-.303,.965),.0165,seg=10) for q in (-1,1)]; s.tex('chrome'); [s.tube([(q*.215,-.325,.958),(q*.25,-.325,.945),(q*.30,-.275,.935)],.0045,6) for q in (-1,1)]; s.lathe([(0,.03),(.018,.024),(.024,.010),(.024,0),(0,0)],.12,-.345,.962,14)
    # front rack with the wooden crate, lamp under it
    s.tex('chrome'); [s.tube([(q*.05,-.53,R),(q*.12,-.62,.70)],.006,6) for q in (-1,1)]; [s.tube([(x,-.40,.705),(x,-.80,.705)],.006,6) for x in (-.12,0,.12)]; [s.tube([(-.12,y,.705),(.12,y,.705)],.006,6) for y in (-.40,-.60,-.80)]; s.tube([(0,-.345,.66),(0,-.40,.705)],.006,6)
    CY=-.60; w,l,h=.46,.36,.28; s.tex('oak_x'); 
    for z in (0,.100,.200): [s.box(0,CY+q*(l/2-.006),.715+z,w,.012,.082,b=.002) for q in (-1,1)]
    s.tex('oak_y'); 
    for z in (0,.100,.200): [s.box(q*(w/2-.006),CY,.715+z,.012,l-.026,.082,b=.002) for q in (-1,1)]
    s.tex('oak_z'); [s.box(a*(w/2-.022),CY+b*(l/2-.022),.712,.022,.022,h+.006) for a in (-1,1) for b in (-1,1)]; s.tex('oak_y'); [s.box(-w/2+.05+i*.09,CY,.712,.08,l-.03,.010) for i in range(5)]
    s.set((.52,.36,.20),.9); s.box(-.09,CY+.02,.724,.20,.25,.24,b=.004); s.set((.70,.62,.46),.6); s.box(-.09,CY+.02,.9645,.035,.25,.001); s.box(-.09,CY-.106,.724,.035,.001,.24); s.set((.62,.55,.42),.85); s.box(.11,CY-.05,.724,.15,.17,.30,b=.004); s.set((.12,.24,.42),.8); s.cyl((.12,CY+.11,.73),(.12,CY+.11,1.08),.030,seg=12); s.tex('chrome'); s.lathe([(.034,0),(.030,.03),(.012,.045),(0,.047)],0,-.47,.655,14,'y') if False else s.lathe([(0,.05),(.03,.03),(.036,0),(.032,-.004)],0,-.435,.635,16,'y'); s.tex('bulb'); s.lathe([(.032,-.003),(0,-.010)],0,-.435,.635,16,'y')
    st=s.build(); pvt=Vector((0,-.32,.73)); st.data.transform(Matrix.Translation(-pvt)); st.location=pvt
    f_=words('cour',[('COURIER',.5,.62,(240,232,210),'arialbd.ttf')],600,130,(150,58,18)); pl=plane('co',pic('co',f_,.6),0,CY-l/2-.0005,.715+.141,.30,.066); pl.data.transform(Matrix.Translation(pl.location-pvt)); pl.matrix_world=Matrix.Identity(4); pl.name='pl_'
    act(st); st2=join([st],'steer'); 
    # the painted word belongs to the steering part
    pl.data.transform(Matrix.Translation(pvt)); st.data.transform(Matrix.Translation(pvt)); st.location=(0,0,0); st=join([st,pl],'steer'); st.data.transform(Matrix.Translation(-pvt)); st.location=pvt
    paint('orn',(.52,.115,.022),.28,wear=.25,dirt=.08,spots=0); plain('tyr',(.025,.025,.026),.85); metal('rim',(.62,.62,.63),.3,.1); leather('lea',(.22,.10,.045)); metal('chm',(.30,.27,.23),.45); light('redl',(.8,.03,.02),.5); light('bulb',(1,.9,.7),1); bpy.context.view_layer.update()
    finish(id,[fr,st,cr,wheel('wheel_f',f),wheel('wheel_r',r_)],size=1024,shelf=512,parts=True,view=(-1.5,-.75,.45))
def guitar(id):
    mats(); k=K('gt'); B=.10; z0=.13   # body outline by half widths, bottom to top
    W=[(0,.0),(.004,.055),(.018,.102),(.045,.142),(.09,.172),(.14,.181),(.19,.172),(.235,.148),(.275,.126),(.305,.119),(.335,.122),(.375,.134),(.415,.138),(.448,.124),(.468,.095),(.479,.055),(.482,.0)]
    P=[(-w,z0+z) for z,w in W]+[(w,z0+z) for z,w in W[::-1][1:-1]]
    k.tex('gsid'); k.prism(P,-B/2,B/2,b=0,smooth=True); k.tex('gtop'); k.poly([(x*.985,-B/2-.0012,z0+.241+(z-z0-.241)*.985) for x,z in P],toward=(0,-9,z0)); k.tex('gsid'); k.poly([(x*.985,B/2+.0012,z0+.241+(z-z0-.241)*.985) for x,z in P],toward=(0,9,z0))
    k.tex('crm'); n=len(P)
    for s in (-1,1):
        for i in range(n):
            a,b=P[i],P[(i+1)%n]; q=lambda p,e:(p[0]*e,s*(B/2+.0008),z0+.241+(p[1]-z0-.241)*e); k.poly([q(a,1),q(b,1),q(b,.975),q(a,.975)],toward=(0,s*9,z0)); k.poly([(a[0]*1.003,s*(B/2+.001),a[1]),(b[0]*1.003,s*(B/2+.001),b[1]),(b[0]*1.003,s*(B/2-.006),b[1]),(a[0]*1.003,s*(B/2-.006),a[1])],away=(0,0,z0+.24))
    y=-B/2-.002; hz=z0+.325; k.tex('blk'); k.lathe([(.050,0),(0,0)],0,y-.0004,hz,30,'y'); 
    for r0,r1,m in ((.050,.054,'crm'),(.054,.060,'blk'),(.060,.063,'crm')): k.tex(m); k.lathe([(r1,-.0006),(r0,-.0006)],0,y,hz,32,'y')
    k.tex('blk'); k.poly([(.050,y-.0008,hz-.005),(.095,y-.0008,hz-.02),(.108,y-.0008,hz-.065),(.082,y-.0008,hz-.10),(.045,y-.0008,hz-.062)],toward=(0,-9,hz))
    k.tex('wal_x'); k.box(0,y-.004,z0+.105,.155,.010,.030,b=.003); k.tex('crm'); k.box(0,y-.012,z0+.122,.075,.006,.004); [k.lathe([(.0032,0),(.0025,-.003),(0,-.0035)],-.0275+i*.011,y-.009,z0+.113,6,'y') for i in range(6)]
    k.tex('neck'); nk0,nk1=z0+.415,z0+.86; 
    with k.at(rz=0): k.prism([(-.028,nk0),(.028,nk0),(.022,nk1),(-.022,nk1)],y+.0,y+.026,b=.006)
    k.box(0,-.012,z0+.40,.058,.065,.075,b=.01); k.tex('fbd'); k.prism([(-.0275,z0+.385),(.0275,z0+.385),(.0215,nk1),(-.0215,nk1)],y-.008,y-.001); k.tex('nick'); sc=.645; 
    for i in range(1,20): zf=nk1-(sc-sc/2**(i/12))*(nk1-z0-.124)/sc; w=.0215+(nk1-zf)/(nk1-z0-.385)*.006; k.box(0,y-.0088,zf,w*2,.0018,.0015)
    k.tex('crm'); [k.lathe([(.003,0),(0,0)],0,y-.0083,nk1-(sc-sc/2**((i-.5)/12))*(nk1-z0-.124)/sc,8,'y') for i in (3,5,7,9,12,15)]; k.box(0,y-.007,nk1,.043,.008,.005)
    with k.at(0,y+.006,nk1+.004,rx=12): 
        k.tex('gsid'); k.prism([(-.024,0),(.024,0),(.034,.03),(.031,.165),(.012,.175),(0,.168),(-.012,.175),(-.031,.165),(-.034,.03)],-.004,.012,b=.002); k.tex('chrome'); 
        for i in range(3):
            for s in (-1,1): zz=.045+i*.045; k.cyl((s*.018,-.004,zz),(s*.018,-.012,zz),.0032,seg=8); k.lathe([(.006,0),(.006,-.001)],s*.018,-.004,zz,10,'y'); k.cyl((s*.030,.005,zz),(s*.044,.005,zz),.003,seg=6); k.box(s*.049,.005,zz-.008,.013,.005,.016,b=.002)
    k.tex('strn'); [k.cyl((-.0275+i*.011,y-.0145,z0+.124),((-.0175+i*.007),y-.0105,nk1+.004),.0009-.0001*i,seg=3,caps=False) for i in range(6)]
    # stand
    g=K('std'); g.tex('blkm'); g.tube([(0,.10,.02),(0,.075,.13),(0,.075,.66)],.009,8); [g.tube([(0,.095,.06),(s*.20,-.10,.008)],.008,8) for s in (-1,1)]; g.tube([(0,.095,.06),(0,.30,.008)],.008,8); [g.tube([(0,.075,.17),(s*.085,.06,.165),(s*.085,-.075,.118),(s*.085,-.082,.150)],.0065,8) for s in (-1,1)]; [g.tube([(0,.075,.66),(s*.045,.05,.665),(s*.045,-.055,.665)],.0065,8) for s in (-1,1)]; g.tex('fom'); [g.cyl((s*.085,.05,.152),(s*.085,-.07,.115),.011,seg=8) for s in (-1,1)]; [g.lathe([(0,-.006),(.010,-.004),(.010,.004),(0,.006)],*p,8) for p in ((.20,-.10,.008),(-.20,-.10,.008),(0,.30,.008))]
    gt=k.build(); gt.matrix_world=Matrix.Translation((0,-.012,.0))
    wood('gsid',(.24,.085,.035),.45,'z',.22,.8,.05); wood('gtop',(.66,.40,.16),.72,'z',.20,.5,.02); wood('neck',(.40,.22,.10),.6,'z',.4,.8,.1); plain('fbd',(.045,.028,.02),.45,0,.3); plain('crm',(.80,.72,.55),.4); metal('strn',(.72,.62,.42),.3); plain('blkm',(.025,.025,.027),.45); plain('fom',(.03,.03,.032),.9); finish(id,[gt,g.build()],size=1024,shelf=512,view=(-.6,-1.5,.3))
def till(id):
    mats(); k=K('till'); k.tex('tgr'); W,D=.46,.42; k.box(0,0,.012,W,D,.115,b=.008); k.tex('blk'); [k.lathe([(.015,0),(.015,.013)],sx*.19,sy*.17,0,10) for sx in (-1,1) for sy in (-1,1)]; k.tex('tgr2'); k.box(0,-D/2-.004,.024,W-.03,.012,.09,b=.004); k.tex('brass'); k.lathe([(.013,0),(.013,-.004),(0,-.005)],.15,-D/2-.01,.07,14,'y'); k.box(0,-D/2-.013,.066,.11,.006,.018,b=.002); [k.box(0,-D/2-.0105,z,W-.05,.002,.004) for z in (.030,.106)]
    # body: sloped key deck
    pr=[(-.185,.127),(.17,.127),(.17,.34),(.10,.40),(.02,.40),(-.02,.375),(-.165,.20),(-.185,.185)]
    with k.at(rz=90): k.tex('tgr'); k.prism(pr,-.20,.20,b=.012); k.tex('brass'); [k.prism([(y*1.0,z) for y,z in ((-.172,.135),(.158,.135),(.158,.335),(.095,.388),(.025,.388),(-.012,.366),(-.155,.198),(-.172,.180))],s*.2005-.002,s*.2005+.002) for s in (-1,1)]; k.tex('tgr2'); [k.prism([(y*.93-.004,z*.93+.018) for y,z in ((-.172,.135),(.158,.135),(.158,.335),(.095,.388),(.025,.388),(-.012,.366),(-.155,.198),(-.172,.180))],s*.2015-.002,s*.2015+.002) for s in (-1,1)]
    a=math.degrees(math.atan2(.175,.145)); 
    with k.at(0,-.0925,.2875,rx=a): 
        k.tex('tgr2'); k.box(0,0,.0,.36,.19,.004)
        for r in range(4):
            for c in range(6):
                x=-.135+c*.05+(0 if c<5 else .012); yy=-.066+r*.044; k.tex('brass'); k.cyl((x,yy,.002),(x,yy,.014),.0045,seg=6); k.lathe([(.0165,.014),(.0165,.019),(.014,.021)],x,yy,0,14); k.tex('keyw' if c<5 else 'keyr'); k.lathe([(.014,.021),(0,.0215)],x,yy,0,14)
    # crest with the amount window
    k.tex('tgr'); n=14; cr=[(-.17,0),(.17,0),(.17,.09)]+[(.17*math.cos(t),.09+.045*math.sin(t)) for t in [i/n*math.pi for i in range(1,n)]]+[(-.17,.09)]
    with k.at(0,.055,.395): k.prism(cr,-.035,.035,b=.006); k.tex('brass'); k.prism([(x*1.03,z*1.03) for x,z in cr],-.028,-.022); k.prism([(x*1.03,z*1.03) for x,z in cr],.022,.028); k.box(0,-.036,.022,.25,.006,.082,b=.002)
    k.tex('brass'); k.lathe([(0,.0),(.02,.004),(.024,.02),(.012,.034),(.016,.045),(0,.058)],0,.055,.532,14); k.cyl((.205,.05,.24),(.235,.05,.24),.022,seg=14); k.tube([(.235,.05,.24),(.245,-.03,.345),(.245,-.05,.37)],.0065,8); k.tex('keyr'); k.lathe([(0,-.02),(.016,-.012),(.02,0),(.016,.012),(0,.02)],.245,-.055,.385,14)
    k.set((.86,.84,.78),.9); k.box(-.11,-.005,.372,.055,.002,.07); o=k.build(); f=words('amt',[('$ 4.25',.52,.72,(24,20,16),'georgiab.ttf')],480,130,(240,232,208),extra="d.rectangle((0,0,w-1,h-1),outline=(120,90,40),width=6)"); f2=words('tb',[('SALE',.5,.8,(240,214,150),'georgiab.ttf')],200,60,(20,62,44))
    paint('tgr',(.018,.082,.050),.30,(.36,.28,.14),.7,.8,.12,.02); paint('tgr2',(.026,.110,.068),.35,(.36,.28,.14),.4,.8); plain('keyw',(.82,.78,.66),.25,0,.03); plain('keyr',(.45,.03,.02),.25,0,.03); finish(id,[o,plane('am',pic('am',f,.15,em=.25),0,.0145,.458,.232,.066),plane('tb',pic('tb',f2,.5),-.13,-D/2-.0105,.07,.06,.018)],size=1024,shelf=512)
def barber(id):
    mats(); k=K('bar'); k.tex('chrome'); k.lathe([(0,0),(.33,0),(.33,.02),(.30,.035),(.12,.055),(.075,.09),(.07,.26),(.09,.28),(.09,.31),(.05,.32),(.05,.42)],0,.03,0,36); k.box(0,.03,.40,.34,.36,.03,b=.006)
    k.tube([(.09,.05,.25),(.20,.12,.27),(.30,.17,.33)],.010,8); k.tex('blk'); k.cyl((.29,.165,.325),(.36,.20,.365),.016,seg=10)
    o=[rbox('seat','redl_',0,-.02,.43,.50,.52,.13,.045,3,.018),rbox('cu','redl_',0,.255,.56,.48,.11,.56,.045,3,.018,rx=-10),rbox('hd','redl_',0,.375,1.19,.27,.085,.15,.035,3,.010,rx=-10)]
    k.tex('enw'); 
    for s in (-1,1):
        x=s*.31; k.box(x,-.02,.50,.045,.50,.05,b=.012); k.tex('chrome'); k.tube([(x,-.24,.52),(x,-.27,.62),(x,-.25,.70),(x,.17,.735),(x,.24,.66),(x,.235,.52)],.013,10); k.tex('enw'); o.append(rbox('arm%d'%s,'redl_',x,-.05,.725,.075,.36,.045,.018,3))
    k.tex('chrome'); k.box(0,.31,.60,.42,.02,.50,b=.006); [k.beam((s*.055,.385,1.05),(s*.055,.405,1.26),.012,.022) for s in (-1,1)]; [k.lathe([(.05,0),(.05,s*.02),(.03,s*.03),(0,s*.03)],s*.265,.225,.53,20,'x') for s in (-1,1)]
    [k.tube([(s*.17,-.24,.44),(s*.17,-.42,.28),(s*.17,-.50,.20)],.012,8) for s in (-1,1)]; k.box(0,-.535,.165,.42,.17,.022,b=.006); [k.box(0,-.60+i*.032,.187,.36,.012,.006,b=.002) for i in range(5)]; k.tube([(-.17,-.42,.28),(.17,-.42,.28)],.010,8); o.append(rbox('calf','redl_',0,-.36,.27,.32,.05,.17,.02,3,.006,rx=-42)); k.tex('brass'); [k.lathe([(.007,-.0),(.005,-.004),(0,-.005)],-.20+i*.05,-.292,.53,8,'y') for i in range(9)]
    leather('redl_',(.36,.030,.022),.32); paint('enw',(.78,.77,.73),.2,wear=.2); o.append(k.build()); finish(id,o,size=1024,shelf=512,view=(-.9,-1.4,.6))
def recordbin(id):
    mats(); k=K('rb'); W,D=1.30,.66; k.tex('oak_z'); [k.beam((sx*(W/2-.05),sy*(D/2-.05),.45),(sx*(W/2-.02),sy*(D/2-.02),0),.05,.05,(0,1,0)) for sx in (-1,1) for sy in (-1,1)]; k.tex('oak_x'); 
    pr=[(-D/2,.40),(D/2,.40),(D/2,.92),(-D/2,.70)]
    k.box(0,-D/2+.01,.40,W-.03,.02,.30,b=.004); k.box(0,D/2-.01,.40,W-.03,.02,.52,b=.004); k.box(0,0,.40,W-.03,D-.02,.02); k.box(0,-D/2-.012,.40,W+.01,.03,.045,b=.005); k.tex('oak_y')
    with k.at(rz=90):
        for x in (-W/2+.012,-W/6,W/6,W/2-.012): k.prism(pr if abs(x)>W/4 else [(-D/2+.021,.42),(D/2-.021,.42),(D/2-.021,.914),(-D/2+.021,.709)],-x-.011,-x+.011,b=.002)
    r=random.Random(9); pal=[(.60,.10,.06),(.08,.20,.42),(.78,.50,.08),(.10,.32,.22),(.40,.10,.30),(.82,.74,.58),(.04,.04,.05),(.80,.30,.10),(.24,.44,.52)]; pl=[]; arts=[]
    for i in range(6):
        c=[tuple(int(255*(v**.4545)) for v in r.choice(pal)) for _ in range(3)]; ex=["d.ellipse((60,90,240,270),fill=%s); d.ellipse((110,140,190,220),fill=%s)"%(c[1],c[2]),"[d.rectangle((0,120+i*34,w,120+i*34+16),fill=(%s if i%%2 else %s)) for i in range(5)]"%(c[1],c[2]),"d.polygon([(150,80),(270,270),(30,270)],fill=%s); d.ellipse((120,170,180,230),fill=%s)"%(c[1],c[2]),"import math\n[d.pieslice((-60,40,360,460),180+i*20,190+i*20,fill=%s) for i in range(9)]"%(c[1],),"[d.ellipse((150-q,190-q,150+q,190+q),outline=%s,width=9) for q in (30,60,90,120)]"%(c[1],),"d.rectangle((40,90,150,270),fill=%s); d.rectangle((150,90,260,270),fill=%s); d.ellipse((90,120,210,240),fill=(20,20,24)); d.ellipse((135,165,165,195),fill=(240,230,200))"%(c[1],c[2])][i]; t=['FIRST LIGHT','NIGHT BUS','THE GAZETTE','ASHGROVE','LOOP 1','LONG WAY HOME'][i]; arts.append(words('lp%d'%i,[(t,.13,.11,(246,240,224) if sum(c[0])<420 else (24,22,20),'arialbd.ttf')],300,300,c[0],extra=ex))
    for b in range(3):
        cx=(b-1)*W/3; n=17
        for i in range(n):
            y=D/2-.05-i*.031; tilt=14+r.uniform(-2,2); z=.42; c=r.choice(pal); 
            with k.at(cx+r.uniform(-.018,.018),y,z,rx=-tilt): k.set(c,.55); k.box(0,0,0,.315,.0055 if i<n-1 else .006,.315); (k.set((.88,.84,.72),.8),k.box(r.uniform(-.09,.09),0,.315,.10,.002,.035)) if i%6==3 else None
        for i,a in ((n-1,b*2),(5,b*2+1)): y=D/2-.05-i*.031; p=plane('lp',pic('lp%d'%a,arts[a],.5),0,0,0,.31,.31); p.matrix_world=Matrix.Translation((cx,y,.42))@Matrix.Rotation(math.radians(-14),4,'X')@Matrix.Translation((0,-.0042,.158)); pl.append(p)
    f=words('rbs',[('RECORDS',.5,.62,(246,226,176),'georgiab.ttf')],800,130,(74,38,18)); pl.append(plane('rs',pic('rs',f,.6),0,-D/2-.0008+.0,.62,.62,.10)); finish(id,[k.build(),*pl],size=1024,shelf=512,view=(-.7,-1.4,1.0))
def garment(k,x,z,c,kind,r):
    """one thing on a hanger seen from the side: flat pieces across Y"""
    w=.21; th=.012; L={'shirt':.62,'coat':.95,'dress':1.02,'jacket':.70}[kind]; k.tex('chrome'); k.tube([(x,0,z),(x,.012,z+.035),(x,-.002,z+.055),(x,-.018,z+.040)],.0022,5); k.tex('wal_y'); k.beam((x,-.19,z-.055),(x,0,z-.005),.010,.016,(1,0,0)); k.beam((x,.19,z-.055),(x,0,z-.005),.010,.016,(1,0,0))
    n=10; zt=z-.02; flare={'shirt':1.0,'coat':1.18,'dress':1.55,'jacket':1.05}[kind]; ph=r.uniform(0,6); k.set(c,.92); rows=6
    def P(s,i,j):
        v=j/rows; u=2*i/n-1; hw=(.205 if j==0 else .215+(.235*flare-.215)*v); y=u*hw; top=-.055*abs(u)**1.2; zz=zt+top*(1-v)-L*v; f=(.010+.020*v)*math.sin(u*9+ph+v*1.5)+(.006*math.sin(u*17+ph)); q=th*(1-abs(u)**4)+.002; return (x+s*q+f,y,zz)
    for s in (-1,1):
        for j in range(rows):
            for i in range(n): k.poly([P(s,i,j),P(s,i+1,j),P(s,i+1,j+1),P(s,i,j+1)],toward=(x+s*9,0,zt-L/2),smooth=True)
    if kind!='dress':
        sl=.52 if kind!='shirt' or r.random()<.4 else .24
        for s in (-1,1): a=Vector((x,s*.20,zt-.055)); b=Vector((x+.012,s*(.235+.03),zt-.06-sl)); [k.poly([a+Vector((g*.018,-.035*s,.02)),a+Vector((g*.018,.035*s,-.02)),b+Vector((g*.014,.035*s,0)),b+Vector((g*.014,-.045*s,0))],toward=a+Vector((g*9,0,-.2)),smooth=True) for g in (-1,1)]; k.poly([a+Vector((-.018,.035*s,-.02)),a+Vector((.018,.035*s,-.02)),b+Vector((.014,.035*s,0)),b+Vector((-.014,.035*s,0))],toward=a+Vector((0,s*9,0)))
def rack(id):
    mats(); k=K('rk'); r=random.Random(14); W,H=1.55,1.52; k.tex('chrome'); [k.cyl((s*W/2,0,.08),(s*W/2,0,H),.015,seg=10) for s in (-1,1)]; k.cyl((-W/2-.06,0,H),(W/2+.06,0,H),.015,seg=10); [k.lathe([(0,0),(.02,.002),(.022,.014),(0,.02)],s*(W/2+.06)-.0,0,H,10,'x') for s in (-1,1)]; [k.cyl((s*W/2,-.27,.075),(s*W/2,.27,.075),.015,seg=10) for s in (-1,1)]; k.cyl((-W/2,0,.10),(W/2,0,.10),.010,seg=8); k.tex('blk'); [k.lathe([(.032,-.012),(.034,0),(.032,.012)],s*W/2,q*.25,.034,14,'x') for s in (-1,1) for q in (-1,1)]; [k.lathe([(.032,-.012),(0,-.012)],s*W/2,q*.25,.034,14,'x') for s in (-1,1) for q in (-1,1)]; [k.lathe([(.032,.012),(0,.012)],s*W/2,q*.25,.034,14,'x') for s in (-1,1) for q in (-1,1)]
    cs=[(.07,.13,.22),(.50,.10,.06),(.62,.55,.42),(.10,.20,.13),(.58,.33,.08),(.035,.036,.042),(.70,.66,.58),(.22,.10,.06),(.28,.38,.44),(.42,.16,.24)]; n=17
    for i in range(n): garment(k,-W/2+.10+i*(W-.20)/(n-1)+r.uniform(-.008,.008),H-.040,cs[(i*7+i//3)%len(cs)],r.choice(('shirt','coat','dress','jacket','shirt')) if i not in (0,n-1) else ('coat','dress')[i>0],r)
    finish(id,[k.build()],size=1024,shelf=512,tris_max=11000,view=(-1.1,-1.3,.45))
def telescope(id):
    mats(); k=K('tel'); top=1.14; k.tex('oak_z')
    for i in range(3): a=math.radians(90+120*i); f=Vector((math.cos(a)*.46,math.sin(a)*.46,.03)); t=Vector((math.cos(a)*.06,math.sin(a)*.06,top)); m=f.lerp(t,.42); sd=Vector((-math.sin(a),math.cos(a),0)); [k.beam(m+sd*.024*s-(t-f).normalized()*.12,t+sd*.030*s,.018,.028,sd) for s in (-1,1)]; k.beam(f,m+(t-f).normalized()*.10,.026,.026,sd); k.tex('brass'); k.cyl(f-Vector((0,0,.03)),f+(t-f).normalized()*.05,.007,.019,8); k.beam(m-sd*.045,m+sd*.045,.036,.03); k.lathe([(.013,0),(.013,.012),(0,.014)],*(m+sd*.045),8,'x'); k.cyl(f.lerp(t,.5),Vector((0,0,.56)),.005,seg=6); k.tex('oak_z')
    k.tex('brass'); k.lathe([(0,.545),(.09,.545),(.09,.555),(0,.555)],0,0,0,20); k.lathe([(0,top-.03),(.085,top-.03),(.085,top+.01),(.05,top+.02),(.035,top+.05),(.035,top+.10),(.05,top+.11),(.05,top+.13)],0,0,0,24)
    [k.box(s*.052,0,top+.12,.012,.06,.13,b=.004) for s in (-1,1)]; k.cyl((-.075,0,top+.21),(.075,0,top+.21),.014,seg=10); [k.lathe([(.024,0),(.024,s*.012),(0,s*.014)],s*.072,0,top+.21,10,'x') for s in (-1,1)]
    with k.at(0,0,top+.21,rx=-58):   # tube along local z: objective end up toward -Y
        k.tex('tubw'); k.lathe([(.046,-.42),(.046,.50)],0,0,0,28); k.tex('brass'); k.lathe([(.046,.50),(.052,.505),(.056,.52),(.056,.66),(.052,.665),(.050,.52),(0,.52)],0,0,0,28); [k.lathe([(.047,z),(.049,z+.004),(.049,z+.014),(.047,z+.018)],0,0,0,28) for z in (-.42,-.06,.06,.48)]; k.lathe([(.052,-.05),(.054,-.045),(.054,.045),(.052,.05)],0,0,0,24); k.tex('lns'); k.lathe([(.048,.54),(.03,.548),(0,.551)],0,0,0,24)
        k.tex('brass'); k.lathe([(.046,-.42),(.036,-.44),(.026,-.45),(.026,-.56),(.030,-.565),(.030,-.585),(.020,-.59)],0,0,0,22); k.lathe([(.020,-.59),(.020,-.65),(.026,-.655),(.028,-.69),(.012,-.70),(0,-.70)],0,0,0,18); [k.cyl((s*.02,0,-.50),(s*.05,0,-.50),.005,seg=6) for s in (-1,1)]; [k.lathe([(.016,0),(.018,s*.004),(.016,s*.012),(0,s*.013)],s*.048,0,-.50,12,'x') for s in (-1,1)]
        k.lathe([(0,-.40),(.010,-.40),(.012,-.36),(.012,-.14),(.017,-.13),(.017,-.08),(0,-.08)],0,.075,0,14); [k.box(0,.058,z,.012,.024,.012) for z in (-.33,-.18)]
    plain('tubw',(.80,.78,.72),.18,0,.04); glassy('lns',(.06,.05,.14),.04); finish(id,[k.build()],size=1024,shelf=512,view=(-1.3,-1.1,.35))
def espresso(id):
    mats(); k=K('es'); W,D=.74,.50; k.tex('steel'); [k.lathe([(.02,0),(.022,.03),(.016,.05)],sx*.30,sy*.18,0,12) for sx in (-1,1) for sy in (-1,1)]; k.box(0,.06,.05,W,D-.12,.34,b=.012); k.box(0,-D/2+.07,.05,W,.16,.07,b=.008); k.box(0,-D/2+.10,.30,W,.20,.10,b=.018); k.tex('teal'); [k.box(s*(W/2+.006),.0,.05,.018,D-.04,.36,b=.008) for s in (-1,1)]; k.box(0,-D/2-.002,.315,W-.10,.012,.07,b=.003); k.tex('blk'); k.box(0,-D/2+.07,.12,W-.06,.13,.006); k.tex('chrome'); [k.box(-W/2+.06+i*(W-.12)/22,-D/2+.07,.126,.006,.125,.004) for i in range(23)]
    for x in (-.19,.19): k.tex('chrome'); k.lathe([(.040,0),(.040,-.03),(.046,-.032),(.046,-.055)],x,-D/2+.06,.30,20); k.lathe([(.034,-.055),(.034,-.080),(.02,-.09),(0,-.09)],x,-D/2+.06,.30,18); k.tube([(x+q*.012,-D/2+.06,.215) if j==0 else (x+q*.018,-D/2+.055,.19) for q in (-1,) for j in (0,1)],.006,6); k.tube([(x+.012,-D/2+.06,.215),(x+.018,-D/2+.055,.19)],.006,6); k.beam((x,-D/2+.03,.232),(x+.01,-D/2-.05,.222),.014,.012); k.tex('wal_y'); k.cyl((x+.01,-D/2-.045,.222),(x+.018,-D/2-.16,.212),.013,.017,12); k.tex('porc'); k.lathe([(0,0),(.018,0),(.030,.045),(.032,.05),(.028,.048),(.016,.006),(0,.006)],x,-D/2+.05,.131,16); k.tube([(x+.030,-D/2+.05,.168),(x+.047,-D/2+.05,.160),(x+.026,-D/2+.05,.142)],.0035,6); k.set((.10,.04,.015),.2); k.lathe([(.025,.036),(0,.036)],x,-D/2+.05,.131,14)
    k.tex('chrome'); [k.tube([(s*.335,-D/2+.02,.31),(s*.34,-D/2-.035,.26),(s*.335,-D/2-.02,.135)],.005,6) for s in (-1,1)]; [k.lathe([(.022,0),(.022,-.018),(.016,-.024),(0,-.024)],s*.33,-D/2-.006,.35,14,'y') for s in (-1,1)]; [k.lathe([(.026,0),(.026,-.008),(.022,-.010)],x,-D/2-.008,.35,20,'y') for x in (-.05,.05)]; k.tex('porc'); [k.lathe([(.022,-.009),(0,-.009)],x,-D/2-.008,.35,18,'y') for x in (-.05,.05)]; k.set((.5,.03,.02),.4); [k.beam((x,-D/2-.0185,.35),(x+.012,-D/2-.0185,.362),.002,.002) for x in (-.05,.05)]; k.tex('brass'); [k.lathe([(.007,0),(.007,-.003),(0,-.004)],x+q,-D/2-.008,.35,8,'y') for x in (-.19,.19) for q in (-.03,0,.03)]
    k.tex('chrome'); k.box(0,.06,.39,W-.04,D-.18,.012); [k.tube([(-W/2+.04,y,.40),(-W/2+.04,y,.455),(W/2-.04,y,.455),(W/2-.04,y,.40)],.005,6) for y in (-.08,.20)]; [k.tube([(s*(W/2-.04),-.08,.455),(s*(W/2-.04),.20,.455)],.005,6) for s in (-1,1)]
    k.tex('porc'); 
    for i in range(6):
        for j in range(2):
            for l in range(2): k.lathe([(0,.052),(.018,.052),(.030,.007),(.033,0),(.029,.002),(.016,.044),(0,.044)],-.26+i*.10+(.0),.0+j*.11,.402+l*.032,14)
    o=k.build(); f=words('esp',[('STEAM & CO.',.5,.62,(250,236,206),'georgiab.ttf')],600,90,(24,98,102)); paint('teal',(.022,.15,.16),.25,wear=.2,spots=0,dirt=.05); finish(id,[o,plane('e',pic('espl',f,.35),0,-D/2-.0085,.0,.0001,.0001)] if False else [o],size=1024,shelf=512)
def booth(id):
    mats(); k=K('bo'); o=[]; W=1.25; 
    for s in (-1,1):   # benches left and right, table across the middle: seen from the aisle at -Y
        y=0; x=s*.74; k.tex('blk'); k.box(x,0,0,.50,W-.08,.10); k.tex('wal_z'); k.box(x+s*.02,0,.10,.50,W-.04,.24,b=.006); o.append(rbox('st%d'%s,'redl_',x-s*.02,0,.335,.52,W,.13,.045,3,.012)); n=8
        for i in range(n): o.append(rbox('ch%d%d'%(s,i),'redl_',x+s*.235,-W/2+W/n*(i+.5),.40,.12,W/n-.004,.66,.036,2))
        k.tex('chrome'); k.box(x+s*.265,0,1.04,.11,W+.01,.03,b=.010); k.tex('wal_z'); k.box(x+s*.29,0,.10,.045,W-.01,.95,b=.006); k.tex('chrome'); [k.box(x+s*.02,q*(W/2-.018),.33,.50,.012,.012) for q in (-1,1)]
    k.tex('chrome'); k.lathe([(0,0),(.24,0),(.24,.012),(.10,.035),(.045,.06),(.035,.10),(.035,.66),(.09,.70),(.09,.715)],0,.0,0,28); k.tex('ltop'); k.box(0,-.0,.715,.72,W-.06,.032,b=.004); k.tex('chrome'); [k.box(q*.363,0,.713,.010,W-.05,.036,b=.003) for q in (-1,1)]; [k.box(0,q*(W/2-.028),.713,.735,.010,.036,b=.003) for q in (-1,1)]; [k.box(0,q*(W/2-.024),.728,.74,.004,.006) for q in (-1,1)]
    y=W/2-.16; k.set((.50,.03,.02),.2); k.lathe([(0,0),(.027,0),(.028,.01),(.028,.10),(.012,.135)],-.10,y,.747,16); k.set((.85,.84,.80),.4); k.lathe([(.013,.135),(.013,.15),(0,.165)],-.10,y,.747,12); k.set((.75,.45,.03),.2); k.lathe([(0,0),(.027,0),(.028,.01),(.028,.10),(.012,.135)],-.035,y,.747,16); k.set((.85,.84,.80),.4); k.lathe([(.013,.135),(.013,.15),(0,.165)],-.035,y,.747,12); k.tex('chrome'); k.box(.08,y,.747,.11,.09,.12,b=.012); k.set((.86,.85,.82),.9); k.box(.08,y,.862,.08,.05,.02); 
    for x,yy in ((-.19,-.12),(.19,-.05)): k.tex('porc'); k.lathe([(0,0),(.032,0),(.040,.085),(.036,.085),(.030,.008),(0,.008)],x,yy+.16,.747,18); k.tube([(x+.038,yy+.16,.815),(x+.065,yy+.16,.80),(x+.060,yy+.16,.77),(x+.034,yy+.16,.762)],.005,6); k.set((.08,.03,.012),.2); k.lathe([(.034,.074),(0,.074)],x,yy+.16,.747,16); k.set((.82,.80,.72),.6); k.box(x,yy-.06,.747,.17,.12,.003); k.set((.55,.06,.04),.6); k.box(x,yy-.06,.7503,.15,.02,.0006)
    leather('redl_',(.40,.032,.024),.30); n=N(M_('ltop')); a=n.noise(n.pos(),30,2,.5,2.5); n.bs('Base Color',n.ramp(a,(.40,(.66,.64,.58)),(.50,(.80,.79,.74)),(.60,(.60,.62,.60)))); n.bs('Roughness',.22); o.append(k.build()); finish(id,o,size=1024,shelf=512,view=(-.8,-1.4,.75))
IT={'fire-hydrant':hydrant,'park-bench-iron':bench,'curb-mailbox':mailbox,'swing-set':swing,'street-litter-bin':sbin,'courier-bike':bike,'acoustic-guitar':guitar,'shop-till':till,'barber-chair':barber,'record-bin':recordbin,'clothes-rack':rack,'brass-telescope':telescope,'espresso-machine':espresso,'diner-booth':booth}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_5.jpg')
