# Tidemark 72 and Prism Court. The suits, stall, hand prism, Keeper, gate and rostrum come out of their own code (f_grab2.sh); the Chorus, drone, case and ferry are rebuilt to their measures
from f_mats import *
import collections
from f_rides1 import loft
from f_park import load,SRC,srgb
def cv(s): return s.n('VertexColor',layer_name=s.vc).outputs[0]
def dress(A,vc):
    """the game's plain finishes: its own colour on every piece, with cloth weave, paint wear, bare metal under it"""
    def new(n): s=M_('x_'+n); s.vc=vc; return s
    s=new('cloth'); g=s.n('RGBToBW',{0:s.pic(KT+'rough_linen.webp',9)}).outputs[0]; f=s.noise(5,5,rough=.65); c=s.mix(1,s.mix(1,cv(s),s.math('ADD',s.math('MULTIPLY',g,.9),.62),'MULTIPLY'),s.ramp(f,.3,.7,.78,1.18),'MULTIPLY'); s.put(c,.88,0,bump=g,h=.0012)
    s=new('shell'); e=s.math('MULTIPLY',s.edge(.004),s.ramp(s.noise(60,5,rough=.7),.40,.60)); n=s.noise(16,5); c=s.mix(1,cv(s),s.ramp(n,.3,.7,.86,1.08),'MULTIPLY'); s.put(s.mix(s.math('MULTIPLY',e,.8),c,(.40,.40,.38)),s.ramp(s.noise(38,4),.3,.7,.34,.52),0)
    s=new('alloy'); n=s.noise(30,6,s.pos((1,1,.12)),.7); s.put(s.mix(1,cv(s),s.ramp(n,.3,.7,.75,1.1),'MULTIPLY'),s.ramp(n,.25,.75,.22,.42),1); s=new('glass'); s.put(s.mix(1,cv(s),(.62,.55,.5),'MULTIPLY'),.07,.75); s=new('glow'); s.put(cv(s),.3,0,emit=cv(s),k=1)
    s=new('concrete'); t=s.pic(RT+'concrete.webp',.5); s.put(s.mix(1,s.mix(1,t,(2.2,2.1,1.95),'MULTIPLY'),s.mix(.35,cv(s),(1,1,1)),'MULTIPLY'),.88,0); s=new('paint'); e=s.math('MULTIPLY',s.edge(.012),s.ramp(s.noise(9,6,rough=.7),.45,.62)); d=s.ramp(s.noise(2.2,6,rough=.7),.48,.78,0,.45); s.put(s.mix(e,s.mix(d,s.mix(1,cv(s),s.ramp(s.noise(6,4),.3,.7,.86,1.08),'MULTIPLY'),(.12,.09,.065)),(.24,.15,.09)),s.ramp(d,0,.45,.42,.8),0); image('x_market',TMP+'/sg_market.png',.6)
    for o in A:
        n=o.data.materials[0].name.split('.')[0]; n=n if 'x_'+n in bpy.data.materials else 'shell'; o.data.materials.clear(); o.data.materials.append(bpy.data.materials['x_'+n])
def got(f):
    A=load(SRC+f+'.glb'); flatten(A); vc=A[0].data.color_attributes[0].name if A[0].data.color_attributes else 'c'
    for o in A:
        if o.data.color_attributes and o.data.color_attributes[0].name!=vc: o.data.color_attributes[0].name=vc
    print('NOTE',f,sum(tris(o) for o in A),collections.Counter(o.data.materials[0].name for o in A),vc); return A,vc
def fewer(o,ratio):
    if ratio>=1: return
    d=o.modifiers.new('d','DECIMATE'); d.ratio=ratio; d.use_collapse_triangulate=True; act(o); bpy.ops.object.modifier_apply(modifier='d')
def suit(i):
    def g(id):
        A,vc=got('tm_suit%d'%i); [move(o,Rz(180)) for o in A]; [weld(o,2e-5) for o in A]; dress(A,vc); t=sum(tris(o) for o in A); [fewer(o,min(1,8600/t*(1.05 if 'cloth' in o.data.materials[0].name else 1))) for o in A]; [shadeauto(o,40) for o in A]
        finish(id,A,size=2048,shelf=768,q=70,tris_max=9000,view=(-.65,-1.5,.2),ao_dist=.10,ao=.6,cs=8)
    return g
def stall(id):
    A,vc=got('tm_stall'); [weld(o,1e-5) for o in A]; dress(A,vc); r=random.Random(4)
    # what the ferry brought: crates of fish, melons and rope on the counter
    FBp=wood('cr',(1.0,.72,.48),2.2,.7,gain=1.6,wear=.3); plain('ice',(.72,.80,.84),.35); M_('fish').put((.30,.38,.42),.22,.35); plain('mel',(.14,.28,.06),.5); plain('or',(.80,.28,.03),.5); plain('lem',(.85,.62,.06),.45); cloth('rope',(.52,.40,.22),scale=8); o=[]
    def tray(x,y,rz,fill):
        q=[O('cr',lambda k:(k.box(0,0,0,.62,.42,.02,0),[k.box(0,s_*.21,.01,.62,.02,.13,0) for s_ in(1,-1)],[k.box(s_*.31,0,.01,.02,.42,.13,0) for s_ in(1,-1)]),smooth=0)]
        if fill=='fish': q.append(O('ice',lambda k:k.box(0,0,.02,.58,.38,.07,.015),smooth=0)); q+=[loft('fish',[(-.16,.115,.004,.012),(-.10,.12,.020,.030),(.0,.12,.026,.036),(.10,.118,.012,.016),(.13,.118,.005,.022),(.17,.118,.004,.040)],side=-.22+.075*i,n=8,sub=1) for i in range(7)]
        else: q+=[ball(fill,(-.22+.11*(i%5)+(.03 if i//5%2 else 0),-.13+.13*(i//5),.085+.0*i),(.058,.058,.055),8,6) for i in range(15)]+([ball(fill,(-.16+.11*i,-.06+.12*(j),.17),(.058,.058,.055),8,6) for i in range(4) for j in range(2)])
        [move(p,T_(x,y,.815)@Rz(rz)@Rx(9)) for p in q]; o.extend(q)
    # the shutter is down in the game and its own counter is head high, so the goods stand on a trestle table in front, where you can see them
    Y=-2.02
    for x,rz,f in((-1.40,2,'fish'),(-.70,-3,'fish'),(.02,2,'or'),(.74,-2,'lem')): tray(x,Y,rz,f)
    o.append(O('cr',lambda k:([k.box(-.33,Y-.235+.157*i,.745,2.95,.148,.030,.003) for i in range(4)],[(k.box(x,Y,.700,.07,.60,.045,.003),[k.beam((x,Y+s_*.10,.70),(x,Y+s_*.29,.0),.05,.035) for s_ in(1,-1)],k.box(x,Y,.26,.03,.42,.05,.003)) for x in(-1.55,.89)],k.box(-.33,Y,.30,2.40,.03,.06,.003)),smooth=0))
    o.append(O('cr',lambda k:([k.box(1.72+s_*.36,Y,.02+.14*h,.03,.62,.11,.003) for s_ in(1,-1) for h in range(3)],[k.box(1.72,Y+s_*.31,.02+.14*h,.72,.03,.11,.003) for s_ in(1,-1) for h in range(3)],[k.box(1.72+a*.325,Y+b*.275,0,.045,.045,.43,.002) for a in(1,-1) for b in(1,-1)],k.box(1.72,Y,.03,.70,.60,.02,0)),smooth=0))
    [o.append(ball('mel',(1.72+x,Y+y,z),(.150,.142,.138),14,9,rot)) for x,y,z,rot in((-.17,-.13,.30,(0,0,20)),(.16,-.13,.29,(20,0,0)),(-.02,.14,.31,(0,30,0)),(.02,-.02,.50,(0,10,50)))]
    o.append(tube('rope',[((.20+.012*math.sin(i))*math.cos(i*.52)-2.08,Y+.10+.20*math.sin(i*.52),.03+.0075*i) for i in range(40)],.024,5,1))
    finish(id,A+o,size=2048,shelf=1024,q=64,tris_max=12000,view=(-.7,-1.5,.35),ao_dist=.4,ao=.6,boost={'market':2.2},cs=6)
def base_mats():
    metal('ash',(.62,.64,.66),.28,.3,40); paint('iv',(.82,.77,.64),.34,.6,(.38,.37,.34),.0014,.08,60); paint('or',(.86,.17,.035),.36,.6,(.42,.40,.36),.0014,.08,60); paint('dk',(.030,.042,.052),.42,.5,(.30,.31,.32),.0012,.12,60,metal=.3); s=M_('fin'); z=s.noise(14,3); s.put(s.mix(s.ramp(z,.35,.65),(.10,.42,.52),(.30,.72,.80)),.06,.15,emit=(.10,.42,.50),k=.35); glow('cy',(.38,.98,1),1); M_('gl').put((.02,.09,.12),.04,.4); cloth('gr',(.05,.06,.068),scale=20,h=.7); metal('br',(.80,.55,.22),.28,.25,60)
def chorus(id):
    """three glass fins over a ceramic sleeve body, ringed at the muzzle, on a small cradle"""
    base_mats(); wood('wd',(.8,.55,.38),4,.4,gain=1.6); o=[]; Z=.155
    o.append(loft('iv',[(-.150,Z,.040,.040),(-.142,Z,.050,.052),(-.09,Z+.002,.0535,.056),(.0,Z+.004,.052,.056),(.09,Z,.047,.050),(.140,Z-.004,.040,.042),(.152,Z-.004,.030,.032)],n=20,sub=3)); [o.append(O('or',lambda k:k.box(s_*.049,.0,Z-.012,.012,.215,.036,.005),smooth=30)) for s_ in(1,-1)]; [o.append(O('br',lambda k:[k.cyl((s_*.054,y,Z+.006),(s_*.0572,y,Z+.006),.0042,seg=8) for y in(-.09,.09)])) for s_ in(1,-1)]
    o.append(O('dk',lambda k:(k.box(0,.005,Z+.040,.052,.236,.028,.007),k.box(0,.02,Z-.066,.044,.17,.022,.006)),smooth=30))
    for i in range(3):
        y=-.075+.066*i; q=[O('fin',lambda k:k.prism([(-.012,0),(.026,0),(.022,.030),(.006,.072),(-.010,.092),(-.020,.094),(-.023,.070),(-.020,.030)],-.0045,.0045,.0022),smooth=20),O('cy',lambda k:k.box(0,.0,-.004,.018,.050,.010,.002),smooth=0),O('ash',lambda k:([k.box(s_*.0165,.005,-.006,.009,.046,.020,.003) for s_ in(1,-1)]),smooth=0)]; move(q[0],Rz(90)); [move(p,T_(0,y,Z+.068)) for p in q]; o+=q
    # muzzle: ring, glowing inner ring, three prongs
    yb=-.150; o.append(O('ash',lambda k:k.lathe([(.043,0),(.052,-.004),(.056,-.014),(.052,-.024),(.043,-.026),(.040,-.013),(.043,0)],0,yb,Z,30,'y'))); o.append(O('cy',lambda k:k.lathe([(.034,-.010),(.040,-.012),(.040,-.018),(.034,-.020),(.031,-.015),(.034,-.010)],0,yb,Z,28,'y'))); o.append(O('dk',lambda k:k.lathe([(.034,.0),(.032,-.012),(.012,-.010),(0,-.004)],0,yb,Z,24,'y'))); o.append(O('gl',lambda k:k.lathe([(0,-.022),(.008,-.019),(.012,-.010)],0,yb,Z,16,'y'))); [o.append(tube('ash',[(.050*math.cos(a),yb-.010,Z+.050*math.sin(a)),(.056*math.cos(a),yb-.034,Z+.056*math.sin(a)),(.046*math.cos(a),yb-.056,Z+.046*math.sin(a))],[.0055,.0048,.0022],7,3)) for a in(math.pi/2,math.pi/2+2.094,math.pi/2+4.189)]
    # back plate with a dial, strap, grip
    o.append(O('dk',lambda k:k.lathe([(.034,0),(.034,.012),(.028,.017),(0,.018)],0,.148,Z-.004,22,'y'))); o.append(O('br',lambda k:k.lathe([(.028,.016),(.031,.019),(.028,.022),(.025,.019)],0,.148,Z-.004,22,'y'))); o.append(O('cy',lambda k:[k.box(.018*math.cos(a)-0,.166,Z-.006+.018*math.sin(a),.004,.003,.004,0) for a in[i*.6+.3 for i in range(9)]],smooth=0)); [o.append(tube('gr',[(s_*.036,y,Z-.045),(s_*.030,y,Z-.082),(0,y,Z-.094)],[.0055]*3,6,3,flat=2.4)) for s_ in(1,-1) for y in(-.045,.075)]; o.append(tube('dk',[(.030,.10,Z+.045),(.062,.05,Z+.052),(.066,-.05,Z+.040),(.050,-.13,Z+.022)],.0042,6,4))
    # cradle
    o.append(O('wd',lambda k:k.prism([(-.075,0),(.075,0),(.068,.018),(-.068,.018)],-.175,.175,.004),smooth=0)); [o.append(O('br',lambda k:(k.prism([(-.046,.018),(.046,.018),(.046,.024),(.020,.030),(.016,.052),(-.016,.052),(-.020,.030),(-.046,.024)],y-.004,y+.004,.0012),),smooth=20)) for y in(-.072,.095)]; [o.append(tube('br',[(-.048,y,Z-.020),(-.038,y,Z-.056),(0,y,Z-.104),(.038,y,Z-.056),(.048,y,Z-.020)],.0046,7,3)) for y in(-.072,.095)]
    print('NOTE',sum(tris(q) for q in o)); finish(id,o,size=1024,shelf=512,q=76,tris_max=8000,view=(-1.1,-1.3,.7),ao_dist=.05,ao=.6,cs=8)
def drone(id):
    base_mats(); plain('rot',(.03,.035,.04),.5); o=[]; Z=.24; pr=[]
    o.append(O('iv',lambda k:k.lathe([(0,.112),(.06,.108),(.12,.092),(.17,.062),(.198,.026),(.205,0),(.200,-.012)],0,0,0,30))); o.append(O('dk',lambda k:k.lathe([(.200,-.012),(.194,-.022),(.165,-.030),(.15,-.075),(.11,-.118),(.05,-.138),(0,-.142)],0,0,0,30))); o.append(O('br',lambda k:k.lathe([(.201,-.004),(.208,-.008),(.207,-.018),(.197,-.021)],0,0,0,30))); [move(q,T_(0,0,Z)@Matrix.Diagonal((1,.86,1,1))) for q in o]
    o.append(O('or',lambda k:[k.box(s_*.105,.0,Z+.058,.042,.19,.040,.012) for s_ in(1,-1)],smooth=30)); o.append(O('iv',lambda k:k.box(0,.03,Z+.098,.07,.12,.022,.008),smooth=30)); o.append(O('dk',lambda k:[k.box(0,-.005+.022*i,Z+.118,.048,.010,.005,0) for i in range(4)],smooth=0))
    # the eye
    o.append(O('ash',lambda k:k.lathe([(.060,.05),(.074,.02),(.080,-.016),(.072,-.030),(.062,-.026)],0,-.150,Z-.028,26,'y'))); o.append(O('cy',lambda k:k.lathe([(.056,-.022),(.062,-.028),(.066,-.024),(.060,-.018)],0,-.150,Z-.028,26,'y'))); o.append(O('gl',lambda k:k.lathe([(.058,-.018),(.045,-.034),(.025,-.043),(0,-.046)],0,-.150,Z-.028,24,'y'))); o.append(O('cy',lambda k:k.lathe([(0,-.052),(.010,-.049),(.012,-.040)],0,-.150,Z-.028,14,'y')))
    for s_ in(1,-1):
        o.append(tube('ash',[(s_*.085,.01,Z-.10),(s_*.125,.01,Z-.155),(s_*.142,.0,Z-.225)],.0095,8,2)); o.append(tube('dk',[(s_*.142,-.115,Z-.222),(s_*.142,-.09,Z-.231),(s_*.142,.10,Z-.231),(s_*.142,.125,Z-.222)],.011,8,2)); o.append(tube('dk',[(s_*.05,.12,Z+.05),(s_*.055,.145,Z+.10),(s_*.055,.15,Z+.165)],[.006,.004,.0022],6,2)); 
        for v in(1,-1):
            c=Vector((s_*.268,v*.180,Z+.034)); o.append(tube('dk',[(s_*.13,v*.07,Z+.006),(s_*.185,v*.115,Z+.010),(c.x-s_*.02,c.y-v*.015,Z+.020)],[.030,.024,.020],10,3)); o.append(O('iv',lambda k:k.lathe([(.128,-.020),(.138,-.024),(.148,-.010),(.146,.012),(.136,.024),(.127,.018),(.124,0),(.128,-.020)],c.x,c.y,c.z,32))); o.append(O('or',lambda k:k.lathe([(.1475,-.007),(.1505,-.004),(.1500,.004),(.1470,.007)],c.x,c.y,c.z,32))); o.append(O('dk',lambda k:[k.beam((c.x+.022*math.cos(a),c.y+.022*math.sin(a),c.z-.016),(c.x+.128*math.cos(a),c.y+.128*math.sin(a),c.z-.010),.008,.012) for a in[i*math.tau/3+.4 for i in range(3)]],smooth=0)); o.append(O('ash',lambda k:k.lathe([(0,-.030),(.022,-.028),(.026,-.010),(.022,.004),(0,.004)],c.x,c.y,c.z,14)))
            k=K('b'); k.set(mat='rot')
            for i in range(3):
                a0=i*math.tau/3
                for j in range(4):
                    r0,r1=.018+j*.0258,.018+(j+1)*.0258; w=lambda r_:.020*(1-abs(r_-.055)/.12); Q=lambda r_,s2,dz:(r_*math.cos(a0)-s2*w(r_)*math.sin(a0),r_*math.sin(a0)+s2*w(r_)*math.cos(a0),.006+s2*.0065*(1-r_*3)*(1 if s_*v>0 else -1)+dz); 
                    for dz,up in((.0012,1),(-.0012,-1)): k.poly([Q(r0,-1,dz),Q(r1,-1,dz),Q(r1,1,dz),Q(r0,1,dz)],toward=(0,0,99*up))
            q=[k.build(smooth=False),O('cy',lambda k:k.lathe([(.012,.004),(.024,.006),(.022,.014),(0,.017)],0,0,0,12))]; w=join(q,'rotor_%d'%(len(pr)+1)); w.location=c; pr.append(w)
    b=join(o,'body'); print('NOTE',tris(b),[tris(q) for q in pr]); finish(id,[b]+pr,size=1024,shelf=512,q=76,tris_max=11000,parts=True,view=(-.8,-1.5,.65),ao_dist=.06,ao=.55,cs=8)
def case(id):
    base_mats(); paint('nv',(.022,.075,.095),.45,.8,(.34,.35,.35),.004,.12,14,dirt=.3,undermetal=1); paint('am',(.74,.42,.10),.42,.8,(.34,.33,.30),.004,.10,14,dirt=.3,undermetal=1); paint('gp',(.028,.042,.055),.6,.4,(.25,.26,.27),.004,.1,14); W,D=.90,.58; o=[]
    o.append(O('nv',lambda k:(k.box(0,0,.03,W-.02,D-.02,.34,.035),[k.box(-.27+.18*i,s_*(D/2-.012),.09,.09,.022,.22,.008) for i in range(4) for s_ in(1,-1)],[k.box(s_*(W/2-.012),.0,.09,.022,.30,.22,.008) for s_ in(1,-1)]),smooth=30)); o.append(O('am',lambda k:(k.box(0,0,.385,W+.01,D+.01,.125,.035),k.box(0,0,.505,W-.24,D-.18,.022,.010)),smooth=30)); o.append(O('dk',lambda k:k.box(0,0,.365,W-.03,D-.03,.028,0),smooth=0))
    for s_ in(1,-1):
        o.append(O('gp',lambda k:(k.box(s_*.306,0,.005,.078,D+.035,.535,.018),),smooth=30)); [o.append(O('ash',lambda k:(k.box(s_*.306,v*(D/2+.022),.335,.052,.014,.10,.004),k.box(s_*.306,v*(D/2+.032),.405,.040,.012,.034,.003)),smooth=0)) for v in(1,-1)]
        [o.append(O('gp',lambda k:k.box(s_*(W/2-.05),v*(D/2-.05),0,.13,.13,.085,.03),smooth=30)) for v in(1,-1)]
        o.append(O('cy',lambda k:k.box(0,s_*(D/2+.002),.272,.32,.012,.045,.004),smooth=0)); o.append(O('gp',lambda k:k.box(0,s_*(D/2-.004),.250,.37,.014,.090,.006),smooth=0)); o.append(tube('dk',[(s_*(W/2+.006),-.11,.31),(s_*(W/2+.050),-.09,.30),(s_*(W/2+.050),.09,.30),(s_*(W/2+.006),.11,.31)],.014,8,3)); o.append(O('ash',lambda k:[k.box(s_*(W/2+.001),v*.115,.285,.016,.035,.055,.003) for v in(1,-1)],smooth=0))
    o.append(O('ash',lambda k:[k.cyl((sx*(W/2-.05),sy*(D/2-.05),.508),(sx*(W/2-.05),sy*(D/2-.05),.513),.012,seg=8) for sx in(1,-1) for sy in(1,-1)])); o.append(O('iv',lambda k:[k.box(-.09+.022*i,-.10,.527,.010,.05 if i%3 else .08,.0015,0) for i in range(9)],smooth=0))
    finish(id,o,size=1024,shelf=512,q=74,view=(-.75,-1.5,.65),ao_dist=.12,ao=.6,cs=8)
def ferry(id):
    """the moored harbour ferry, 31 m, as a 1:15 model on a stand"""
    st=lambda n,c,**k:paint(n,c,.40,.6,(.32,.20,.13),.02,.12,.9,dirt=.45,**k); BL,CR,RU,HO,DK=st('bl',(.030,.085,.115)),st('cr',(.72,.67,.54)),st('ru',(.56,.12,.035)),st('ho',(.80,.42,.05)),st('dk_',(.035,.045,.05)); rusty('und',(.26,.055,.035),.35,.7,.35); FBw=wood('deck',(1.0,.75,.5),.35,.6,(0,0,90),tex='plank',gain=1.7,wear=.2); s=M_('win'); s.put(s.mix(s.ramp(s.noise(.7,3),.35,.65),(.05,.10,.12),(.16,.27,.31)),.05,.35); glow('lit',(1,.76,.40),1); metal('st',(.55,.57,.58),.35,.35,3,dark=.25); wood('wd',(.75,.5,.35),.25,.4,(0,0,90),gain=1.6); metal('br',(.80,.55,.22),.28,.25,4); image('sg',TMP+'/sg_market.png',.5); o=[]
    # hull along Y, bow at -Y; double-ended a little: keel z -1.3, water at 0, deck 2.1
    L=15.5; N=26; hw=lambda t:4.1*(1-max(0,-t-.42)**2.0*2.55)*(1-max(0,t-.70)**2*2.2); dk=lambda t:2.1+.9*max(0,-t-.35)**1.7
    def sec(t):
        w=max(.03,hw(t)); b=max(0,-t-.5)*1.4; k0=-1.35+.5*b*b; y=L*t; f=lambda q:-b*b*2.0*(1-q)*0; return [(0,y+b*b*1.1,k0),(w*(.45-.25*b),y+b*b*.9,k0+.05),(w*(.86-.30*b),y+b*b*.5,-.55),(w*(.95-.16*b),y+b*b*.25,.25),(w,y,1.2),(w*1.015,y-.12*b,dk(t)),(w*1.015,y-.14*b,dk(t)+.62)]
    T=[-1+2*i/N for i in range(N+1)]
    for m,lo,hi in(('und',0,3),(BL,3,5),(CR,5,6)): o.append(O(m,lambda k:[k.poly([(s_*p[0],p[1],p[2]) for p in(sec(a)[i],sec(b)[i],sec(b)[i+1],sec(a)[i+1])],away=(0,L*(a+b)/2,1.0),smooth=True) for a,b in zip(T,T[1:]) for i in range(lo,hi) for s_ in(1,-1)],smooth=50))
    o.append(O(BL,lambda k:k.poly([(s_*p[0],p[1],p[2]) for s_,Q in((1,sec(1)),(-1,sec(1)[::-1][:-1])) for p in Q],toward=(0,99,0)),smooth=0)); o.append(O(CR,lambda k:[k.poly([(s_*p[0]*.975,p[1]+(.10 if a<-.8 else 0),p[2]) for p in(sec(a)[5],sec(b)[5],sec(b)[6],sec(a)[6])],toward=(0,L*(a+b)/2,2.3),smooth=True) for a,b in zip(T,T[1:]) for s_ in(1,-1)],smooth=50)); o.append(O('deck',lambda k:[k.poly([(-hw(a),L*a,dk(a)+.02),(hw(a),L*a,dk(a)+.02),(hw(b),L*b,dk(b)+.02),(-hw(b),L*b,dk(b)+.02)],toward=(0,0,99)) for a,b in zip(T,T[1:])],smooth=50))
    [o.append(tube(HO,[(s_*sec(t)[4][0]*1.02,sec(t)[4][1],1.2) for t in T[1:]],.10,5,1)) for s_ in(1,-1)]; [o.append(tube('br' if 0 else DK,[(s_*sec(t)[6][0],sec(t)[6][1],sec(t)[6][2]+.03) for t in T],.07,5,1)) for s_ in(1,-1)]
    # main cabin, upper deck, wheelhouse
    o.append(O(CR,lambda k:(k.box(0,1.6,2.1,6.4,21.5,2.55,.15),k.box(0,2.6,4.95,5.0,13.2,2.2,.15),k.box(0,-6.3,4.95,4.6,3.2,2.3,.18)),smooth=0)); o.append(O(RU,lambda k:(k.box(0,1.6,4.62,7.3,22.6,.30,.08),k.box(0,2.6,7.12,5.7,14.0,.24,.06),k.box(0,-6.3,7.22,5.3,4.0,.24,.06)),smooth=0)); o.append(O(RU,lambda k:[k.box(s_*3.22,1.6,2.55,.05,21.2,.34,0) for s_ in(1,-1)],smooth=0)); o.append(O('deck',lambda k:k.box(0,1.6,4.925,7.1,22.3,.03,0),smooth=0))
    o.append(O('win',lambda k:([k.box(s_*3.21,-7.9+i*1.46,3.12,.05,1.05,.95,0) for s_ in(1,-1) for i in range(14)],[k.box(s_*2.51,-2.9+i*1.56,5.75,.05,1.1,.80,0) for s_ in(1,-1) for i in range(8)],[k.box(-1.55+i*1.03,-7.91,5.95,.86,.05,.95,0) for i in range(4)],[k.box(s_*2.31,-6.9+i*1.2,5.95,.05,.95,.95,0) for s_ in(1,-1) for i in range(2)],[k.box(-2.1+i*1.4,-9.16,3.12,1.0,.05,.95,0) for i in range(4)]),smooth=0)); o.append(O('lit',lambda k:[k.box(s_*3.45,-8.4+i*2.9,4.55,.18,.30,.07,0) for s_ in(1,-1) for i in range(8)],smooth=0))
    o.append(O(DK,lambda k:([k.box(s_*3.215,x,2.2,.06,.95,2.05,0) for s_ in(1,-1) for x in(-8.9+.0,)],k.box(0,12.37,2.2,1.6,.06,2.1,0)),smooth=0)); k=K('s'); k.set(mat='sg'); [k.poly([(s_*2.545,2.6-s_*-1*2.9*-1,6.62+.0),(s_*2.545,2.6+s_*2.9*1,6.62),(s_*2.545,2.6+s_*2.9*1,7.08),(s_*2.545,2.6-s_*2.9,7.08)],uv=[(0,0),(1,0),(1,1),(0,1)],toward=(s_*99,2.6,6.8)) for s_ in()]; 
    # funnel, mast, radar, lifeboats, rails, benches
    q=O(RU,lambda k:k.lathe([(1.0,0),(1.0,1.0),(.98,1.6)],0,0,0,20)); q2=O(HO,lambda k:k.lathe([(.985,1.6),(.975,2.1)],0,0,0,20)); q3=O(DK,lambda k:k.lathe([(.975,2.1),(1.02,2.14),(1.02,2.65),(.86,2.67),(.84,2.1),(0,2.05)],0,0,0,20)); M=T_(0,5.6,7.30)@Rx(-8)@Matrix.Diagonal((.85,1.25,1,1)); [move(x,M) for x in(q,q2,q3)]; o+=[q,q2,q3]
    o.append(O('st',lambda k:(k.cyl((0,-5.4,7.4),(0,-5.2,11.2),.10,.05,seg=8),k.cyl((-1.1,-5.3,9.6),(1.1,-5.3,9.6),.05,seg=6),k.box(0,-5.45,10.2,1.5,.16,.18,.04),k.cyl((0,-15.7,3.2),(0,-15.9,5.4),.05,seg=6)),smooth=40)); o.append(ball('lit',(0,-5.2,11.3),.16,8,6)); [o.append(ball('lit',(s_*1.1,-5.3,9.75),.12,7,5)) for s_ in(1,-1)]; o.append(tube('st',[(0,-5.3,11.0),(0,3.2,8.0),(0,9.4,7.4)],.025,4,3)); o.append(tube('st',[(0,-5.3,11.0),(0,-11,6.6),(0,-15.8,5.3)],.025,4,3))
    for i,m in enumerate((RU,HO,CR,BL,RU,HO,CR,BL,RU,HO)): u=(i+.7)/10; P=Vector((0,-5.3,11.0)).lerp(Vector((0,-15.8,5.3)),u); P.z-=1.6*u*(1-u)*.9; o.append(O(m,lambda k:[k.poly([(P.x,P.y-.28,P.z),(P.x,P.y+.28,P.z),(P.x,P.y,P.z-.62)],toward=(s_*99,P.y,P.z)) for s_ in(1,-1)],smooth=0))
    for s_ in(1,-1):
        for y in(-1.2,3.4):
            o.append(loft(HO,[(-1.55,5.95,.06,.10),(-1.2,5.72,.42,.34),(0,5.62,.58,.42),(1.2,5.72,.42,.34),(1.55,5.95,.06,.10)],side=s_*3.35,n=10,sub=1)); move(o[-1],T_(0,y,0)); o.append(O(CR,lambda k:k.box(s_*3.35,y,5.90,.9,2.4,.18,.06),smooth=0)); o.append(O('st',lambda k:[k.beam((s_*3.0,y+d,4.95),(s_*3.0,y+d,6.5),.10,.10) for d in(-1.0,1.0)]+[k.beam((s_*3.0,y+d,6.5),(s_*3.45,y+d,6.7),.10,.10) for d in(-1.0,1.0)],smooth=0))
        for z0,x0,ys in((4.95,3.50,(-9.4,12.6)),): n=16; Y=[ys[0]+(ys[1]-ys[0])*i/n for i in range(n+1)]; o.append(O('st',lambda k:([k.cyl((s_*x0,y,z0),(s_*x0,y,z0+1.0),.035,seg=4,caps=False) for y in Y],[k.cyl((s_*x0,ys[0],z0+h),(s_*x0,ys[1],z0+h),.03,seg=4,caps=False) for h in(.5,1.0)]),smooth=0))
        o.append(O(DK,lambda k:[k.lathe([(.26,-.10),(.40,-.12),(.44,0),(.40,.12),(.26,.10),(.24,0),(.26,-.10)],s_*4.32,-8+i*3.9,.95,10,'x') for i in range(6)]))
    o.append(O('st',lambda k:[k.cyl((-3.5+7*i/8,y,4.95),(-3.5+7*i/8,y,5.95),.035,seg=4,caps=False) for i in range(9) for y in(-9.4,12.6)]+[k.cyl((-3.5,y,5.95),(3.5,y,5.95),.03,seg=4,caps=False) for y in(-9.4,12.6)],smooth=0)); o.append(O('deck',lambda k:[(k.box(x,y,5.32,1.6,.42,.07,0),k.box(x,y+.22,5.38,1.6,.06,.45,0),k.box(x,y,4.95,1.3,.10,.38,0)) for x in(-1.6,1.6) for y in(10.2,11.4)],smooth=0)); o.append(O(DK,lambda k:([k.cyl((s_*1.4,-12.6,2.4),(s_*1.4,-12.6,3.2),.18,seg=8) for s_ in(1,-1)],k.box(0,-12.3,2.3,1.2,.9,.6,.08))))
    # stand
    o.append(O('wd',lambda k:k.box(0,0,-3.6,5.2,24,.8,.16),smooth=0)); o.append(O('br',lambda k:([(k.cyl((0,y,-2.9),(0,y,-1.2),.24,seg=10),k.lathe([(.75,-2.80),(.70,-2.62),(.30,-2.5)],0,y,0,14)) for y in(-6.5,7.5)],k.box(0,0,-2.86,0,0,0,0) if 0 else k.box(2.64,0,-3.42,.04,5.0,.44,0))))
    print('NOTE ferry',sum(tris(q) for q in o)); finish(id,o,scale=1/15,size=2048,shelf=1024,q=62,tris_max=13000,view=(-1.45,-1.0,.45),ao_dist=.7,ao=.55,cs=6)
def pc(f,edit=None,**kw):
    """Prism Court: the names of its finishes are the names of ours"""
    def g(id):
        A=load(SRC+f+'.glb'); flatten(A); print('NOTE',f,sum(tris(o) for o in A),collections.Counter(o.data.materials[0].name.split('.')[0] for o in A)); k10=kw.get('u',1)
        s=M_('p_ivory'); t=s.n('RGBToBW',{0:s.pic(RT+'concrete.webp',3/k10)}).outputs[0]; v=s.noise(5/k10,8,rough=.75); c=s.mix(s.ramp(v,.50,.56),(.84,.78,.66),(.70,.62,.50)); s.put(s.mix(s.math('MULTIPLY',s.edge(.004*k10),.5),c,(.92,.88,.80)),s.ramp(v,.3,.7,.26,.44),0); metal('p_gold',(.88,.58,.22),.24,.25,26/k10,dark=.12); metal('p_steel',(.74,.78,.82),.22,.25,26/k10); paint('p_ink',(.030,.042,.065),.32,.5,(.42,.36,.24),.003*k10,.15,20/k10,metal=.55,undermetal=1)
        s=M_('p_orange'); n=s.noise(9/k10,5); s.put(s.mix(s.math('MULTIPLY',s.edge(.004*k10),.7),s.mix(s.ramp(n,.3,.7),(.62,.045,.012),(.86,.10,.025)),(.86,.56,.24)),.22,.0); s=M_('p_blue'); s.put((.012,.22,.33),.25,0); glow('p_cyan',(.34,1,1),1); glow('p_fire',(1,.28,.05),1); glow('p_white',(1,.95,.75),1); glow('p_amber',(1,.55,.14),1); s=M_('p_vault'); t=s.pic(RT+'concrete.webp',.8/k10); s.put(s.mix(1,s.mix(1,t,(2.1,1.85,1.45),'MULTIPLY'),s.ramp(s.noise(1.6/k10,7,rough=.7),.35,.7,.75,1.1),'MULTIPLY'),.85,0,bump=s.noise(16/k10,6),h=.004*k10); s=M_('p_glass'); s.put((.10,.42,.52),.04,.1,emit=(.05,.35,.42),k=.3)
        [weld(o,1e-5) for o in A]
        for o in A: n=o.data.materials[0].name.split('.')[0]; o.data.materials.clear(); o.data.materials.append(bpy.data.materials['p_'+n]); shadeauto(o,38)
        A=(edit(A) or A) if edit else A; q=dict(kw); q.pop('u',None); finish(id,A,**q)
    return g
def mtl(o): return o.data.materials[0].name
def prism_(A):
    # the seed crystal shows because its glass bubble is cut away in front; a stand holds the whole thing up
    keep=[]
    for o in A:
        if mtl(o)=='p_glass': bpy.data.objects.remove(o); continue
        keep.append(o)
    A=keep; t=sum(tris(o) for o in A)
    for o in A: 
        n=tris(o); fewer(o,min(1,9000/t))
    c=O('p_glass',lambda k:k.lathe([(.108,.02),(.122,.045),(.125,.07),(.115,.10),(.09,.125)],0,0,0,24,'y')); [bpy.data.objects.remove(c)]
    [move(o,Rx(-14)@Rz(180)) for o in A]; bpy.context.view_layer.update(); P=np.vstack([np.array([tuple(<email>) for v in o.data.vertices]) for o in A]); lo,hi=P.min(0),P.max(0); print('NOTE prism',np.round(lo,3),np.round(hi,3)); [move(o,T_(-float(lo[0]+hi[0])/2,.10-float(lo[1]+hi[1])/2,.262-float(lo[2]))) for o in A]; wood('wd',(.6,.4,.28),4,.4,gain=1.5)
    A.append(O('wd',lambda k:k.lathe([(0,0),(.15,0),(.152,.012),(.145,.026),(.05,.034),(0,.034)],0,.10,0,32))); A.append(O('p_gold',lambda k:k.lathe([(.05,.034),(.046,.042),(.018,.055),(.014,.09),(.014,.17),(.020,.19),(.014,.21),(.013,.23),(0,.24)],0,.10,0,16))); A.append(tube('p_gold',[(0,.10,.20),(0,.10,.225),(0,.075,.262)],[.013,.014,.016],10,3)); [A.append(tube('p_gold',[(0,.10,.215),(s_*.07,.09,.215),(s_*.125,.05,.27),(s_*.135,.02,.335)],[.012,.010,.009,.006],8,4)) for s_ in(1,-1)]; return A
def keeper(A):
    t=sum(tris(o) for o in A); [fewer(o,min(1,9000/t)) for o in A]; [move(o,T_(0,0,1.42)) for o in A]; A.append(O('p_ink',lambda k:k.lathe([(0,0),(.46,0),(.47,.03),(.43,.07),(.16,.10),(.075,.16),(.055,.30),(.05,.62),(.075,.68),(.05,.74),(.045,.80),(.03,.86),(0,.87)],0,.02,0,32))); A.append(O('p_gold',lambda k:(k.lathe([(.468,.028),(.482,.036),(.470,.046)],0,.02,0,36),k.lathe([(.072,.66),(.088,.68),(.072,.70)],0,.02,0,20),k.lathe([(.16,.098),(.175,.104),(.150,.112)],0,.02,0,24)))); return A
def gate(A): t=sum(tris(o) for o in A); print('NOTE gate',t); [fewer(o,min(1,11500/t)) for o in A]; return A
def rost(A): return A
if __name__=='__main__': run({'tidemark-suit-orange':suit(0),'tidemark-suit-blue':suit(1),'tidemark-market-stall':stall,'tidemark-chorus':chorus,'tidemark-drone':drone,'tidemark-supply-case':case,'tidemark-ferry':ferry,
 'prism-hand-prism':pc('pc_prism',prism_,u=.25,size=1024,shelf=512,q=76,tris_max=11000,view=(-.75,-1.5,.35),ao_dist=.05,ao=.5,cs=8),'prism-keeper':pc('pc_keeper',keeper,size=1024,shelf=512,q=74,tris_max=11000,view=(-.6,-1.5,.2),ao_dist=.15,ao=.55,cs=8),'prism-sunstone-gate':pc('pc_gate',gate,u=2,size=2048,shelf=768,q=68,tris_max=12500,view=(-.45,-1.5,.2),ao_dist=.5,ao=.55,cs=6),'prism-rostrum':pc('pc_rostrum',rost,u=2,size=2048,shelf=512,q=72,view=(-.7,-1.5,.15),ao_dist=.5,ao=.55,cs=6)})
