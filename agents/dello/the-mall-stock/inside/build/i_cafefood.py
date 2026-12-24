# Corner Cafe's menu, made properly: the same dishes as the game's (its own are a few balls and discs), with real crusts, crumbs and shine
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from r_food2 import *; from i_common import *
rnd=random.Random(3); U=rnd.uniform
FD=dict(size=1024,shelf=320,normal=True,ao_dist=.03)
def food_(id,view=(-.7,-1.35,1.0),zoom=1.15,**kw): return thing(id,view,zoom,**{**FD,**kw})
WH='#f3efe6'; BD='#b8502f'     # the cafe's china: white with one thin red line
def china(k,r=.135,c=(0,0,0),**kw): plate(k,r,WH,BD,c,**kw)
def wedge_leaf(k,c,L,W,rz,tilt=.2,col='#4d8a2f'):
    k.stack.append(Matrix.Translation(c)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(tilt,4,'X')); k.m('leaf',col); k.grid([[Vector((s*W*math.sin(math.pi*min(1,t*.96+.03))**.8*.5,L*t,.0012*0+.18*L*math.sin(t*2.6)-abs(s)*W*.18)) for s in (-1,-.5,0,.5,1)] for t in [i/8 for i in range(9)]],look=lambda i,j:('leaf',mix(hx(col),hx('#8cbf5a'),.35 if j in(1,2) else 0))); k.stack.pop()
def ringpts(r,z,n): return [Vector((math.cos(a)*r,math.sin(a)*r,z)) for a in [i/n*T for i in range(n)]]
@food_('cafe-chicken-plate',(-.6,-1.35,.95),tris_max=None,shelf=256,normal=False)
def a():
    mats(); rnd.seed(4); M('crisp',.62,var=.34,vs=170,bump=1,bs=340,bd=.0022); k=S('p'); china(k,.138); ob=[k.build(sharp=50)]
    def leg(at,rz,tilt,seed,flip=1):
        s=S('l'); s.m('crisp','#b5651d'); L=.098; pr=[(0,-.004),(.012,-.002),(.024,.006),(.0315,.020),(.0335,.034),(.0305,.050),(.0235,.066),(.0165,.080),(.0125,.092),(.0110,.099),(.0,.100)]
        s.turn(pr,(0,0,0),(1,0,0),26,sub=2); o=jig(s.build(sharp=80),.0062,52,seed,oct=3); jig(o,.0026,210,seed+9); slim(o,850)
        paint(o,lambda p,n,c:mix(mix(hx('#c9782a'),hx('#8a430f'),ss(-.15,.45,noise.noise(p*60+Vector((seed,0,0))))),hx('#e6ad5c'),.55*ss(.1,.5,noise.noise(p*130+Vector((0,seed,3))))))
        b=S('b'); b.m('cream','#f0e6d2'); b.turn([(0,.094),(.0062,.095),(.0058,.112),(.0070,.120),(.0088,.126),(.0078,.133),(.003,.1345),(0,.134)],(0,0,0),(1,0,0),14,sub=2); b=jig(b.build(sharp=70),.0012,90,seed)
        for q in (o,b): q.data.transform(Matrix.Translation(at)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(tilt,4,'Y'))
        return [o,b]
    ob+=leg((-.062,.024,.044),-.28,.05,2)+leg((-.058,-.050,.043),.40,.06,6)
    g=S('g')
    # slaw and pickles on the side
    for i in range(52): a,r=U(0,T),U(0,.024); p=Vector((.078+math.cos(a)*r,.052+math.sin(a)*r,.018+.018*(1-r/.026)*U(.4,1))); d=Vector((U(-1,1),U(-1,1),U(-.5,.5))).normalized()*U(.010,.017); g.m('leaf',mix(hx('#dbe8b0'),hx('#a9c96a'),U(0,1)) if i%4 else hx('#d9782c')); g.pipe([p-d,p+Z*.004,p+d],.0016,4,ratio=.5)
    for i in range(3): g.stack.append(Matrix.Translation((.072+i*.012,-.030-i*.016,.0165+i*.0015))@Matrix.Rotation(-.18,4,'X')); g.turn([(0,0),(.0140,0),(.0152,.0008),(.0152,.0026),(.0140,.0034),(0,.0034)],seg=20,look=lambda i,j:('wet',hx('#6d8b2c' if i in(1,2,3) else '#b9c86a'))); g.stack.pop()
    ob.append(g.build(sharp=50)); return [join(ob,'food')]
@food_('cafe-pancakes',(-.65,-1.4,.80),tris_max=4800)
def a():
    mats(); rnd.seed(8); M('cake',.62,var=.16,vs=120,bump=.35,bs=420,bd=.0006); M('syr',.06,var=.10,vs=60); k=S('p'); china(k,.138); ob=[k.build(sharp=50)]; z=.0125; H=.0165; tops=[]
    for i in range(4):
        r=.0850-U(0,.004); c=(U(-.004,.004),U(-.004,.004),z); s=S('c'); s.m('cake'); s.turn([(0,0),(r*.90,0),(r*.985,.0035),(r*1.0,.0080),(r*.985,.0125),(r*.90,H-.0006),(r*.60,H),(0,H)],c,seg=46); o=jig(s.build(sharp=80),.0022,28,i+2)
        paint(o,lambda p,n,cc,z=z:mix(hx('#f2d597'),mix(hx('#c98236'),hx('#a55c1c'),ss(.0,.5,noise.noise(p*38+Vector((0,0,i))))),ss(.45,.85,abs(n.z)))); ob.append(o); z+=H*.985
    # syrup: a pool on top with tongues that run down the side
    n=60; run=[.35*max(0,math.sin(a*2+.6))**6+.9*max(0,math.sin(a*1.5-1.0))**10+.6*max(0,math.sin(a*2.5+2.4))**12 for a in [i/n*T for i in range(n)]]; s=S('s'); s.m('syr','#8a3f0c'); R=.0835; G=[]
    G.append([Vector((0,0,z+.0036))]*n)
    for f,h in ((.35,.0034),(.62,.0030)): G.append([Vector((math.cos(i/n*T)*R*f*(1+.06*math.sin(i/n*T*3)),math.sin(i/n*T)*R*f*(1+.06*math.sin(i/n*T*3)),z+h)) for i in range(n)])
    def edge(i,q):
        a=i/n*T; w=run[i]; base=.80+.07*math.sin(a*4+1)+.05*math.sin(a*7); rr=lerp(base,1.03,min(1,w*2.2)); d=w*.052
        if q==0: return Vector((math.cos(a)*R*rr*.94,math.sin(a)*R*rr*.94,z+.0024))
        if q==1: return Vector((math.cos(a)*R*rr,math.sin(a)*R*rr,z+.0012-d*.25))
        if q==2: return Vector((math.cos(a)*R*(rr+.012*min(1,w*3)),math.sin(a)*R*(rr+.012*min(1,w*3)),z-.0010-d*.7))
        return Vector((math.cos(a)*R*(rr-.002),math.sin(a)*R*(rr-.002),z-.0022-d))
    G+=[[edge(i,q) for i in range(n)] for q in range(4)]; s.grid(G,cv=True); ob.append(s.build(sharp=80))
    b=S('b'); b.stack.append(Matrix.Translation((.006,-.004,z+.0085))@Matrix.Rotation(.5,4,'Z')@Matrix.Rotation(.07,4,'X')); b.m('icing','#f6df7c'); b.rbox((0,0,0),(.034,.030,.0125),.0035,2); b.stack.pop(); b.m('icing','#f1d05a'); b.turn([(0,z+.0052),(.022,z+.0050),(.0265,z+.0036),(.027,z+.0030)],(.006,-.004,0),seg=22)
    ob.append(b.build(sharp=60)); return [join(ob,'food')]
def bowl(k,r=.098,h=.062,z0=.012,inside=True):
    k.turn([(0,z0+.004),(r*.40,z0+.004),(r*.42,z0),(r*.50,z0),(r*.51,z0+.005),(r*.70,z0+.014),(r*.88,z0+.031),(r*.97,z0+.050),(r*1.0,z0+h),(r*1.006,z0+h+.0012),(r*.985,z0+h+.0018),(r*.955,z0+h-.004),(r*.86,z0+.032),(r*.6,z0+.016),(0,z0+.012)],seg=44,look=lambda i,j:('ceramic',hx(BD if i==8 else WH)))
@food_('cafe-tomato-soup',(-.55,-1.3,1.05),tris_max=4200)
def a():
    mats(); rnd.seed(3); k=S('p'); china(k,.138); bowl(k); zb=.0585; rb=.0905; SO='#c23a1a'; k.m('broth_',SO); M('broth_',.10,var=.10,vs=45); n=5
    k.grid([[Vector((math.cos(a)*rb*q/n,math.sin(a)*rb*q/n,zb+.0012*(q==n))) for a in [i/40*T for i in range(40)]] for q in range(1,n+1)],cv=True,cap=(True,False),look=lambda i,j:('broth_',hx(SO)))
    pts=[Vector((math.cos(t*8.2)*(.012+.040*t),math.sin(t*8.2)*(.012+.040*t),zb+.0004)) for t in [i/44 for i in range(45)]]; k.m('cream','#fbeed8'); k.pipe(pts,[.0006]+[.0030+.0012*math.sin(i*.9) for i in range(43)]+[.0006],5,ratio=.22)
    for i,(a,L) in enumerate(((.4,.034),(2.2,.030),(3.9,.026))): wedge_leaf(k,(.010,.004,zb+.0025),L,L*.62,a,.18,'#3f7d2a')
    for i in range(40): a,r=U(0,T),rb*.92*math.sqrt(U(.05,1)); k.m('sugar','#3a2a18' if i%3 else '#57862f'); k.ball((math.cos(a)*r,math.sin(a)*r,zb+.0006),(.0010,.0013,.0006),5,3)
    # spoon on the rim of the plate, toast leaning on the bowl
    k.m('chrome','#d5d7d9'); k.pipe([(.070,-.104,.0215),(.030,-.114,.0205),(-.010,-.117,.0200),(-.045,-.112,.0190)],[.0036,.0026,.0026,.004],8,sub=4,ratio=.45); k.stack.append(Matrix.Translation((-.064,-.107,.0190))@Matrix.Rotation(.18,4,'Z')); k.turn([(0,-.0045),(.010,-.0038),(.0175,.0002),(.0185,.0016),(.0170,.0008),(.009,-.0026),(0,-.0032)],seg=20); k.stack.pop()
    return [k.build(sharp=50)]
@food_('cafe-pasta',(-.55,-1.3,.95),tris_max=None,size=1024,shelf=256,normal=False)
def a():
    mats(); rnd.seed(11); k=S('p'); china(k,.145); bowl(k,.108,.060); zb=.050
    k.m('melt','#e2b75a'); k.turn([(.094,zb),(.080,zb+.012),(.055,zb+.024),(.028,zb+.030),(0,zb+.031)],seg=30)
    dome=lambda r:zb+.0335*math.sqrt(max(0,1-(r/.099)**2))
    for i in range(27):
        a0=U(0,T); r0=U(.012,.082)*(1 if i%3 else .8); sp=U(1.3,2.7)*rnd.choice((-1,1)); wob=U(1.5,3.2); off=U(-.010,.010); P_=[]
        for t in [q/8 for q in range(9)]:
            r=max(.004,min(.090,r0+.016*math.sin(t*wob*2+i))); a=a0+t*sp; z=dome(r)+.0018+.0036*abs(math.sin(t*5+i*2)); P_.append(Vector((math.cos(a)*r+off,math.sin(a)*r-off,z)))
        k.m('melt',mix(hx('#f4d991'),hx('#e3b55a'),U(0,1))); k.pipe(P_,.0027,4,sub=1)
    ob=[k.build(sharp=50)]
    s=S('s'); s.m('meat','#a3240f'); s.turn([(0,.0),(.044,-.004),(.050,.001),(.046,.008),(.032,.0145),(.014,.0185),(0,.0190)],(0,0,zb+.031),seg=36); o=jig(s.build(sharp=80),.0095,42,3,oct=3); jig(o,.0030,170,7); slim(o,700); paint(o,lambda p,n,c:mix(hx('#b32a12'),hx('#5f1a0c'),ss(.05,.5,noise.noise(p*95)))); ob.append(o)
    g=S('g'); zt=zb+.050
    for i,(a,L) in enumerate(((.7,.036),(2.7,.032),(4.4,.028))): wedge_leaf(g,(0,0,zt+.0005),L,L*.62,a,.10,'#3f7d2a')
    for i in range(46): a,r=U(0,T),.046*math.sqrt(U(0,1)); g.m('cream','#fbf3dc'); p=Vector((math.cos(a)*r,math.sin(a)*r,zb+.0325+.0195*math.sqrt(max(0,1-(r/.052)**2)))); d=Vector((U(-1,1),U(-1,1),U(-.3,.3))).normalized()*.0028; g.pipe([p-d,p+d],.0008,4)
    ob.append(g.build(sharp=60)); return [join(ob,'food')]
@food_('cafe-muffin',(-.7,-1.4,.70),tris_max=None,shelf=256,normal=False)
def a():
    mats(); rnd.seed(2); k=S('p'); china(k,.108); n=72; k.m('paper','#c9764a')
    pr=[(.0,.0125),(.0265,.0125),(.0275,.0135),(.0345,.050),(.0350,.0525),(.0340,.0525),(.030,.045)]; k.grid([[Vector((math.cos(a)*r*(1+(.045 if j%2 else -.02)*(.4+.6*(z-.012)/.04)),math.sin(a)*r*(1+(.045 if j%2 else -.02)*(.4+.6*(z-.012)/.04)),z)) for j,a in enumerate([i/n*T for i in range(n)])] for r,z in pr],cv=True,look=lambda i,j:('paper',hx('#d98a58' if j%2 else '#b8623a'))); ob=[k.build(sharp=25)]
    s=S('t'); s.m('crumb'); s.turn([(.031,.046),(.040,.047),(.0465,.051),(.0480,.0565),(.0455,.0640),(.037,.0735),(.022,.0800),(0,.0820)],seg=52,sub=2); o=jig(s.build(sharp=80),.0085,34,5,oct=3); jig(o,.0030,120,8); slim(o,1100); paint(o,lambda p,n_,c:mix(mix(hx('#d99a4c'),hx('#a85f1f'),ss(.058,.080,p.z)),hx('#f0cd8c'),.65*ss(.12,.42,noise.noise(p*70)))); ob.append(o)
    b=S('b')
    for i in range(15):
        a=i*2.39996; r=.041*math.sqrt((i+.4)/15); z=.0835-.030*(r/.047)**2.4; q=U(.0058,.0078); b.m('wet',mix(hx('#27336e'),hx('#3a2352'),U(0,1))); b.ico((math.cos(a)*r,math.sin(a)*r,z-.002),(q,q,q*.9),1); 
        if i%2: b.m('wet','#5a1b45'); b.turn([(q*1.5,.0),(q*.9,.0009),(0,.0004)],(math.cos(a)*r,math.sin(a)*r,z-.0018),seg=9)
    for i in range(46): a,r=U(0,T),.044*math.sqrt(U(0,1)); z=.0835-.030*(r/.047)**2.4; b.m('sugar','#fbf1d6'); b.ico((math.cos(a)*r,math.sin(a)*r,z+.001),U(.0009,.0017),1)
    ob.append(b.build(sharp=60)); return [join(ob,'food')]
@food_('cafe-cake-slice',(-1.0,-1.25,.75),tris_max=4600)
def a():
    """one slice of the cafe's strawberry chocolate cake"""
    mats(); rnd.seed(9); k=S('p'); china(k,.128); R=.112; an=math.radians(42); y0=-.055; H=.066; z0=.0125; P_=lambda r,v,z:Vector((math.sin((v-.5)*an)*r,y0+math.cos((v-.5)*an)*r,z0+z)); m=10; ob=[k.build(sharp=50)]
    M('choc',.80,var=.22,vs=230,bump=.8,bs=520,bd=.0012); M('gan',.16,var=.05,vs=60); lay=[(0,.017,'choc','#4a2412'),(.017,.0215,'cream','#f7e6d8'),(.0215,.0385,'choc','#4a2412'),(.0385,.043,'cream','#f7e6d8'),(.043,.0590,'choc','#4a2412')]
    s=S('s')
    for a,b,mt,c in lay:
        s.m(mt,c); i_=-.0010 if mt=='cream' else 0; r_=R
        for v,sg in ((0,-1),(1,1)): s.grid([[P_(r,v,z)+Vector((sg*-i_,0,0)) for z in (a,(a+b)/2,b)] for r in [.002+(R-.006)*q/9 for q in range(10)]],look=lambda i,j:(mt,hx(c)))
    s.m('gan','#2c1409'); s.grid([[P_(r,v,z) for r,z in ((R-.005,0),(R,.001),(R+.0015,.02),(R+.0015,.055),(R-.002,.0625),(R*.86,.0655),(R*.5,.0660),(.003,.0655),(.001,.0600))] for v in [q/m for q in range(m+1)]])
    for v,sg in ((0,-1),(1,1)): s.grid([[P_(r,v,z) for z in (.0588,.0625,.0655 if r<R*.9 else .0630)] for r in [.002+(R-.003)*q/9 for q in range(10)]])
    # ganache runs over the outside edge
    for i in range(6): v=.1+.16*i; L=U(.012,.030); s.m('gan','#2c1409'); s.pipe([P_(R*.98,v,.0650),P_(R+.0030,v,.0590),P_(R+.0036,v,.0590-L*.6),P_(R+.0030,v,.0590-L)],[.004,.0046,.0040,.0046],7,sub=3)
    ob.append(s.build(sharp=48,recalc=True)); g=S('g')
    def berry(c,sc,rx,rz,cut=False):
        g.stack.append(Matrix.Translation(c)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(sc,4)); pr=[(0,0),(.0045,.0012),(.0098,.0070),(.0128,.0140),(.0125,.0195),(.0085,.0230),(.003,.0236),(0,.0234)]; g.m('wet','#c2141c'); g.turn(pr,seg=18,sub=2); 
        for i in range(34):
            z=U(.003,.0205); a=i*2.4; r=interp([p[1] for p in pr[:5]],[p[0] for p in pr[:5]],z); g.m('sugar','#f1cf73'); g.ball((math.cos(a)*r,math.sin(a)*r,z),(.0007,.0007,.0011),4,3)
        for i in range(6): wedge_leaf(g,(0,0,.0232),.0095,.0050,i/6*T,.28,'#4d8a2f')
        g.stack.pop()
    berry(P_(R*.70,.5,.0735),1.05,math.radians(62),.5); berry(P_(R*.42,.62,.0725),.86,math.radians(70),2.4)
    for i in range(24): r,v=U(.02,R*.95),U(.06,.94); p=P_(r,v,.0668); d=Vector((U(-1,1),U(-1,1),U(-.2,.4))).normalized()*U(.004,.009); g.m('gan','#4a2310' if i%3 else '#f0dcc2'); g.pipe([p-d,p,p+d+Z*.001],.0012,4,ratio=.5)
    ob.append(g.build(sharp=60)); return [join(ob,'food')]
def cup(k,liq,col,foam=None):
    k.turn([(0,.0030),(.046,.0030),(.050,.0045),(.070,.0115),(.0745,.0135),(.0755,.0142),(.0740,.0140),(.068,.0098),(.052,.0020),(.047,0),(.040,0),(.038,.0016),(0,.0016)],seg=40,look=lambda i,j:('ceramic',hx(BD if i==4 else WH)))
    k.turn([(0,.0075),(.0215,.0075),(.0225,.0045),(.0250,.0045),(.0262,.0085),(.0350,.0260),(.0425,.0470),(.0452,.0615),(.0455,.0640),(.0442,.0650),(.0428,.0635),(.0395,.0500),(.028,.0200),(0,.0140)],seg=38,look=lambda i,j:('ceramic',hx(BD if i==7 else WH)))
    k.m('ceramic',WH); k.pipe([(.0395,0,.0545),(.0520,0,.0585),(.0640,0,.0500),(.0600,0,.0360),(.0470,0,.0270),(.0345,0,.0275)],[.0050,.0044,.0042,.0042,.0044,.0052],9,sub=4,ratio=.72)
    M('liq',.05,var=.08,vs=50); z=.0560; n=4; r=.0412; k.grid([[Vector((math.cos(a)*r*q/n,math.sin(a)*r*q/n,z+(.0010 if q==n else 0))) for a in [i/32*T for i in range(32)]] for q in range(1,n+1)],cv=True,cap=(True,False),look=lambda i,j:('liq',mix(hx(col),hx(liq),.55 if i==2 else 0)))
@food_('cafe-cup-of-tea',(-.55,-1.35,.95),tris_max=3600)
def a():
    mats(); k=S('c'); cup(k,'#e8a24a','#8c3f0c'); 
    k.m('paper','#fbf6ea'); k.pipe([(-.020,-.020,.0562),(-.030,-.0292,.0650),(-.036,-.036,.0610),(-.041,-.050,.0300),(-.047,-.060,.0170)],.0007,4,sub=4); tag=text([('TEA',.5,.42,'#7a3410'),('CORNER CAFE',.16,.78,'#7a3410')],128,128,'tea.png',bg='#f7ecd2',extra="d.rectangle([5,5,w-6,h-6],outline='#b8502f',width=5)"); M('tag',.8,img=tag)
    k.stack.append(Matrix.Translation((-.052,-.063,.0160))@Matrix.Rotation(.5,4,'Z')@Matrix.Rotation(-.06,4,'X')); k.m('paper','#f7ecd2'); k.box(0,0,-.0008,.0205,.0205,.0008); k.m('tag'); k.g+=1; k.face([(-.0102,-.0102,.0003),(.0102,-.0102,.0003),(.0102,.0102,.0003),(-.0102,.0102,.0003)],[(0,0),(1,0),(1,1),(0,1)]); k.stack.pop()
    k.m('wet','#f3d14a'); 
    # lemon
    k.stack.append(Matrix.Translation((.050,.034,.0155))@Matrix.Rotation(.10,4,'Y')); k.turn([(0,0),(.0165,0),(.0180,.0012),(.0180,.0030),(.0165,.0040),(0,.0040)],seg=24,look=lambda i,j:('wet',hx('#e9b81f' if i in(1,2,3) else '#f7e58a'))); k.m('icing','#fbf6df'); [k.pipe([(0,0,.0042),(math.cos(a)*.0150,math.sin(a)*.0150,.0042)],.0006,4) for a in [i/8*T for i in range(8)]]; k.stack.pop()
    return [k.build(sharp=50)]
@food_('cafe-drip-coffee',(-.55,-1.35,.95),tris_max=3200)
def a():
    mats(); k=S('c'); cup(k,'#7a4419','#1c0b04'); k.m('chrome','#d5d7d9'); k.pipe([(.012,-.062,.0165),(-.020,-.061,.0160),(-.046,-.050,.0150)],[.0030,.0020,.0032],8,sub=4,ratio=.5); k.stack.append(Matrix.Translation((-.054,-.046,.0150))@Matrix.Rotation(-.45,4,'Z')); k.turn([(0,-.0022),(.0065,-.0016),(.0098,.0010),(.0090,.0006),(0,-.0012)],seg=16); k.stack.pop()
    for p,r in (((.052,.036,.0175),.2),((.040,.048,.0175),.9)): k.m('sugar','#fbfaf4'); k.rbox(p,(.0125,.0125,.0115),.0012,1,Matrix.Rotation(r,4,'Z'))
    return [k.build(sharp=50)]
@food_('cafe-berry-smoothie',(-.6,-1.45,.5),1.2,tris_max=4400)
def a():
    mats(); rnd.seed(5); k=S('m'); GL='#dfe6e6'; PU='#7a2a66'; k.turn([(0,.004),(.026,.003),(.0335,0),(.0350,.002),(.0360,.010),(.0372,.018),(.0420,.080),(.0465,.138)],seg=40,look=lambda i,j:('glassy',hx(GL) if i<4 else mix(hx('#5c1d50'),hx('#a23f7c'),ss(5,7,i)*.6)))
    k.turn([(.0466,.138),(.0480,.158),(.0482,.1605),(.0470,.1610),(.0452,.150),(.0450,.142)],seg=40,look=lambda i,j:('glassy',hx(GL)))
    k.m('cream',PU); k.turn([(.0452,.1425),(.038,.1455),(.024,.1480),(0,.1490)],seg=36,look=lambda i,j:('cream',hx('#8f3a78')))
    straw(k,(.006,.012,.140),(.030,.030,.225),'#fff8ea','#4f9a44'); 
    for i,(x,y,q,c) in enumerate(((-.016,-.012,.0085,'#27336e'),(-.004,-.022,.0080,'#2b2f66'),(-.020,.008,.0078,'#27336e'))): k.m('wet',c); k.ico((x,y,.1535),(q,q,q*.9),2)
    c=Vector((.014,-.012,.153)); 
    for i in range(24): a=i*2.4; z=1-2*(i+.5)/24; r=math.sqrt(1-z*z); k.m('wet',mix(hx('#b3163c'),hx('#d8325a'),U(0,1))); k.ico(c+Vector((r*math.cos(a)*.0072,r*math.sin(a)*.0072,z*.0085)),.0030,1)
    for a,L in ((.6,.026),(1.5,.030),(2.5,.022)): wedge_leaf(k,(-.004,.010,.1495),L,L*.55,a,.75,'#5a9a3a')
    ob=[k.build(sharp=55)]; return ob
@food_('cafe-pepperoni-pizza',(-.4,-1.2,1.35),tris_max=6000,shelf=384)
def a():
    mats(); rnd.seed(7); R=.150; k=S('p'); k.m('brushed','#a9abad'); k.turn([(0,0),(R*1.02,0),(R*1.10,.003),(R*1.13,.0075),(R*1.12,.0085),(R*1.06,.0040),(0,.0025)],seg=52); ob=[k.build(sharp=50)]
    M('cheese',.32,var=.14,vs=90,bump=.5,bs=260,bd=.0008); z=S('z'); z.turn([(R*.70,.0035),(R*.96,.0040),(R*1.005,.0100),(R*1.0,.0165),(R*.965,.0212),(R*.915,.0200),(R*.880,.0140)],seg=72,sub=2,look=lambda i,j:('bread',hx('#d9963f'))); o=jig(z.build(sharp=80),.0060,26,3,oct=3); paint(o,lambda p,n,c:mix(mix(hx('#efc883'),hx('#c67a2c'),ss(.008,.020,p.z)),hx('#7a3a12'),.8*ss(.18,.42,noise.noise(p*34+Vector((3,1,0)))))); ob.append(o)
    n=30; c=S('c'); f=lambda x,y:.0142+.0026*noise.noise(Vector((x*40,y*40,1)))+.0012*noise.noise(Vector((x*110,y*110,5))); c.grid([[Vector((math.cos(a)*r,math.sin(a)*r,f(math.cos(a)*r,math.sin(a)*r)-.0030*ss(.86,.92,r/R))) for a in [i/64*T for i in range(64)]] for r in [R*.92*math.sqrt(q/10) for q in range(1,11)]],cv=True,cap=(True,False),look=lambda i,j:('cheese',hx('#f3c561'))); o=c.build(sharp=80); paint(o,lambda p,n,cc:mix(mix(hx('#f7d47c'),hx('#e39a34'),ss(.05,.45,noise.noise(p*45))),hx('#b5321a'),max(.85*ss(.855,.90,Vector((p.x,p.y)).length/R),.7*ss(.25,.42,noise.noise(p*28+Vector((9,2,0))))))); ob.append(o); t=S('t')
    for i in range(12):
        a=i*2.39996+.3; r=R*.80*math.sqrt((i+.55)/12); q=U(.0165,.0185); t.stack.append(Matrix.Translation((math.cos(a)*r,math.sin(a)*r,.0165))@Matrix.Rotation(U(-.07,.07),4,'X')@Matrix.Rotation(U(-.07,.07),4,'Y')); t.m('pepper'); M('pepper',.24,var=.30,vs=240); t.turn([(0,.0010),(q*.55,.0010),(q*.82,.0016),(q*.96,.0036),(q*1.02,.0036),(q*1.02,.0014),(q*.9,-.0012)],seg=20,look=lambda i_,j:('pepper',hx('#b8361e' if i_<2 else '#8f2110'))); t.stack.pop()
    for i in range(6): a=i*1.05+.6; r=R*(.30 if i%2 else .62); wedge_leaf(t,(math.cos(a)*r,math.sin(a)*r,.0190),.026,.015,a*2.7,.05,'#3f7d2a')
    ob.append(t.build(sharp=50)); return [join(ob,'food')]
@food_('cafe-lunch-tray',(-.55,-1.35,1.05),1.15,tris_max=6500,shelf=288,normal=False,ao_dist=.04)
def a():
    """the game's own burger, fries and latte, just as they look in the cafe, on its steel tray"""
    ob=[]; k=S('t'); w,d=.42,.30; rr=lambda a,b,z,r=.022:[Vector((sx*(a/2-r)+math.cos(t)*r,sy*(b/2-r)+math.sin(t)*r,z)) for sx,sy,t0 in ((1,1,0),(-1,1,1),(-1,-1,2),(1,-1,3)) for t in [(t0+q/5)*math.pi/2 for q in range(6)]]
    k.m('brushed','#a8abae'); k.grid([rr(w-.04,d-.04,0),rr(w-.030,d-.030,.0005),rr(w-.004,d-.004,.015),rr(w,d,.0165),rr(w,d,.018),rr(w-.006,d-.006,.0175),rr(w-.034,d-.034,.0030),rr(w-.05,d-.05,.0025)],cv=True,cap=(True,True)); ob.append(k.build(sharp=40))
    for n,x,y,rz in (('food_burger',-.105,-.02,0),('food_fries',.105,.055,30),('food_latte',.095,-.075,-40)):
        q=raw(n)
        if n=='food_fries': q=[o for o in q if not((box(o)[1]-box(o)[0])[0]>.2 or rm(o))] if 0 else [o for o in q if (box(o)[1]-box(o)[0])[0]<.2]
        for o in q: slim(o,900)
        ob+=move(q,x,y,.0028,rz)
    ob=[o for o in ob]; j=one(ob); return [j]
@food_('cafe-chocolate-cake',(-.6,-1.35,.85),1.15,tris_max=4600,shelf=320,normal=False)
def a():
    obs=raw('food_cake'); cake=[o for o in obs if T3([o])>5000]; [rm(o) for o in obs if o not in cake]; k=S('p'); mats(); k.m('ceramic',WH); k.turn([(0,0),(.050,0),(.052,.003),(.034,.010),(.020,.020),(.015,.050),(.018,.070),(.032,.080),(.120,.084),(.132,.0880),(.1345,.0905),(.1330,.0915),(.122,.0885),(0,.0885)],seg=44,look=lambda i,j:('ceramic',hx(BD if i==9 else WH))); lo,hi=boxes(cake); move(cake,-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,.0880-lo[2],0); s=k.build(sharp=45); slim(cake[0],3200); return [one([s,*cake])]
if __name__=='__main__': main('cafefood')
