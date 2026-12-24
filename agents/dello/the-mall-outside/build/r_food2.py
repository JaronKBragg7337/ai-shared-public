# The food court, second half: sweet things, drinks, popcorn, fruit, and the tray. Runs through r_food.py.
from r_food import *
def swirl(k,c,r0,h,turns,mat,cols,seg=16,steps=64,lobes=6,top=.0):
    """a piped swirl (soft serve, whipped cream): a star-shaped rope winding up to a point"""
    pts=[]; R=[]
    for i in range(steps+1): t=i/steps; q=t**.92; e=ss(-.02,.10,t); rr=r0*(1-q)**.80*lerp(.55,1,e); a=t*turns*T; pts.append(Vector(c)+Vector((math.cos(a)*rr*.62,math.sin(a)*rr*.62,h*q*.90+top-r0*.18*(1-e)))); R.append(max(.0012,r0*.50*(1-q*.78)*lerp(.35,1,e)*(1 if t<.93 else lerp(1,.25,(t-.93)/.07))))
    G=[]
    for i,p in enumerate(pts):
        d=(pts[min(i+1,steps)]-pts[max(i-1,0)]).normalized(); u=(Z-d*Z.dot(d)).normalized(); w=d.cross(u); G.append([p+(w*math.cos(b)+u*math.sin(b)*.82)*R[i]*(1+.10*math.cos(b*lobes+i*.10)) for b in [j/seg*T for j in range(seg)]])
    k.m(mat); k.grid(G,cv=True,cap=(True,True),look=lambda i,j:(mat,cols(i,j,seg)))
def straw(k,a,b,c1,c2,r=.0032,seg=12,n=26):
    a,b=Vector(a),Vector(b); d=(b-a).normalized(); u=(Z-d*Z.dot(d)).normalized(); w=d.cross(u); tw=(b-a).length/.030*T/2; k.grid([[a.lerp(b,i/n)+(w*math.cos(q)+u*math.sin(q))*r for q in [(j/seg)*T+i/n*tw for j in range(seg)]] for i in range(n+1)],cv=True,look=lambda i,j:('sugar',hx(c1 if (j//3)%2 else c2))); k.m('sugar',c1); k.turn([(r,0),(r*.80,0),(r*.80,-.012),(0,-.012)],b,d,seg)
def cherry(k,c,r=.0088):
    k.m('wet','#a80f1c'); k.turn([(0,-r*.95),(r*.6,-r*.80),(r*.98,-r*.1),(r*.86,r*.55),(r*.40,r*.86),(0,r*.70)],c,(0,0,1),16,sub=2); k.m('leaf','#5d7a2a'); c=Vector(c); k.pipe([c+Z*r*.70,c+Vector((.002,0,r*1.6)),c+Vector((.008,.002,r*2.9)),c+Vector((.010,.003,r*3.05))],[.0007,.0006,.0007,.0011],5,sub=3)
@food('soft-serve-cone',(-.6,-1.45,.42),1.22)
def a():
    mats(); M('wafer',.72,var=.12,vs=200,bump=.3,bs=500,bd=.0004); k=S('c'); W='#dca560'; D='#b97a35'; seg=36; k.turn([(0,.0015),(.0185,.0015),(.0190,0),(.0215,0),(.0222,.0015),(.0236,.030),(.0238,.0305)],seg=seg,look=lambda i,j:('wafer',hx(W)))
    for z0,z1,r0,r1 in ((.004,.0275,.0222,.0236),):   # grid of raised ribs on the lower cup
        for i in range(18): a=i/18*T; k.m('wafer','#e6b472'); k.pipe([Vector((math.cos(a)*r0,math.sin(a)*r0,z0-.003)),Vector((math.cos(a)*r1,math.sin(a)*r1,z1+.003))],.0011,4,caps=False)
        for z in (.009,.016,.023): r=lerp(r0,r1,(z-z0)/(z1-z0)); k.m('wafer','#e6b472'); k.pipe([Vector((math.cos(a)*r,math.sin(a)*r,z)) for a in [i/24*T for i in range(24)]],.0011,4,closed=True)
    k.m('wafer',W); k.turn([(.0238,.0305),(.0290,.0335),(.0302,.0350),(.0318,.0560),(.0330,.0575),(.0330,.0600),(.0308,.0600),(.0300,.050),(0,.050)],seg=seg,look=lambda i,j:('wafer',mix(hx(W),hx(D),.35*(j%3==0)))) 
    k.m('cream','#f7b3bd'); k.turn([(.0295,.050),(.0300,.0585),(.0270,.075),(.0205,.098),(.0120,.122),(.003,.145)],seg=20); swirl(k,(0,0,.0625),.0385,.098,4.6,'cream',lambda i,j,s:hx('#f58fa8') if j%s<s//2 else hx('#fff3df'),seg=16,steps=84,lobes=6); o=k.build(sharp=70); return [o]
@food('milkshake',(-.6,-1.45,.42),1.22)
def a():
    mats(); rnd.seed(6); k=S('m'); GL='#e3edec'; PK='#f2a0b4'
    k.turn([(0,.004),(.022,.003),(.0335,0),(.0350,.002),(.0345,.006),(.022,.012),(.0135,.019),(.0130,.024),(.0200,.031),(.0275,.040),(.0310,.060),(.0350,.110),(.0385,.150),(.0395,.158)],seg=40,look=lambda i,j:('glassy',hx(GL if i<9 else PK)))
    k.m('glassy',GL); k.turn([(.0396,.158),(.0415,.168),(.0418,.1705),(.0408,.1712),(.0400,.1690),(.0385,.160),(0,.160)],seg=40,look=lambda i,j:('glassy',hx(GL if i<5 else PK)))
    for i in range(10): a=i/10*T; k.m('glassy','#f6b9c8'); k.pipe([Vector((math.cos(a)*r,math.sin(a)*r,z)) for r,z in ((.0276,.041),(.0312,.060),(.0352,.110),(.0384,.148))],[.0010,.0022,.0026,.0008],5,sub=2)
    swirl(k,(0,0,.1655),.0335,.046,3.0,'cream',lambda i,j,s:hx('#fffaf0'),seg=14,steps=46,lobes=5); cherry(k,(0,0,.2115)); straw(k,(.010,.012,.150),(.034,.026,.252),'#fff8ea','#d8362a')
    cs=['#48b7a8','#f4c22b','#d8362a','#7a5ac8']
    for _ in range(26): a,r=U(0,T),U(.008,.031); k.m('sugar',rnd.choice(cs)); p=Vector((math.cos(a)*r,math.sin(a)*r,.164+.046*(1-r/.0375)**1.1+.0135)); d=Vector((U(-1,1),U(-1,1),U(-.4,.4))).normalized()*.0024; k.pipe([p-d,p+d],.0009,4)
    return [k.build(sharp=55)]
@food('latte',(-.55,-1.35,.95))
def a():
    mats(); k=S('l'); C='#f6efe0'; H=.102; k.turn([(0,.004),(.0270,.004),(.0270,0),(.0288,0),(.0290,.001),(.0410,H-.004),(.0428,H-.0035),(.0436,H-.0012),(.0428,H+.0010),(.0412,H),(.0395,H-.012),(0,H-.012)],seg=48,look=lambda i,j:('paper',hx(C)))
    rz=lambda z:lerp(.0290,.0410,(z-.001)/(H-.005)); k.m('paper','#a9713f'); k.turn([(rz(.030)+.0002,.030),(rz(.030)+.0016,.0302),(rz(.074)+.0016,.0738),(rz(.074)+.0002,.074)],seg=48)
    M('ink',.7)
    for a0 in (-math.pi/2,math.pi/2):   # the triangle on the sleeve
        P=lambda x,z:Vector((math.cos(a0+x/.036)*(rz(z)+.0020),math.sin(a0+x/.036)*(rz(z)+.0020),z)); t=[(0,.0660),(-.0135,.0405),(.0135,.0405)]; q=[(0,.0592),(-.0076,.0445),(.0076,.0445)]; k.m('ink','#f6efe0')
        for i in range(3):
            A,B,c,d=t[i],t[(i+1)%3],q[(i+1)%3],q[i]; [k.poly([P(lerp(A[0],B[0],s/5),lerp(A[1],B[1],s/5)),P(lerp(A[0],B[0],(s+1)/5),lerp(A[1],B[1],(s+1)/5)),P(lerp(d[0],c[0],(s+1)/5),lerp(d[1],c[1],(s+1)/5)),P(lerp(d[0],c[0],s/5),lerp(d[1],c[1],s/5))],away=(0,0,.05)) for s in range(5)]
    n=14; R=.0396; G=[[Vector((x,y,H-.0115+.0012*ss(.9,1.0,math.hypot(x,y)/R))) for x,y in [((i/n*2-1),(j/n*2-1)) for i in range(n+1)] for x,y in [(x*math.sqrt(1-y*y/2)*R,y*math.sqrt(1-x*x/2)*R)]] for j in range(n+1)]
    k.m('latte'); k.grid(G,uv=lambda j,i:(i/n,j/n)); return [k.build(sharp=50)]
@food('lemonade',(-.6,-1.45,.55),1.22)
def a():
    mats(); rnd.seed(4); k=S('l'); GL='#eef4ee'; LM='#f8d94c'; H=.128; k.turn([(0,.003),(.026,.003),(.0285,0),(.0300,.002),(.0302,.008),(.0325,.030),(.0372,.108)],seg=44,look=lambda i,j:('glassy',hx('#f3eebc')) if i<4 else ('lemon',hx('#f6cf38')))
    k.turn([(.0372,.108),(.0384,H-.002),(.0392,H),(.0384,H+.0012),(.0374,H-.001),(.0362,.110),(0,.1075)],seg=44,look=lambda i,j:('glassy',hx(GL)) if i<5 else ('lemon',hx('#f6cf38')))
    for z in (.022,.028): k.m('glassy','#fbf0a8'); r=lerp(.0302,.0325,(z-.008)/.022); k.pipe([Vector((math.cos(a)*r,math.sin(a)*r,z)) for a in [i/40*T for i in range(40)]],.0011,5,closed=True)
    for x,y,z,a in ((-.012,-.014,.1085,.4),(.013,.006,.1100,1.1),(-.006,.017,.1090,.1),(.012,-.019,.1070,2)): k.m('glassy','#f7f8ea'); k.rbox((x,y,z),(.019,.018,.016),.0032,2,Matrix.Rotation(a,4,'Z')@Matrix.Rotation(U(-.35,.35),4,'X')@Matrix.Rotation(U(-.35,.35),4,'Y'))
    # lemon wheel on the rim
    k.stack.append(Matrix.Translation((-.030,-.022,H+.0075))@Matrix.Rotation(math.radians(35),4,'Z')@Matrix.Rotation(math.radians(86),4,'X')); r=.0215; k.turn([(0,-.0022),(r*.88,-.0022),(r*.98,-.0016),(r,0),(r*.98,.0016),(r*.88,.0022),(0,.0022)],seg=32,look=lambda i,j:('wet',hx('#fbf3cf')) if i in(0,5) else ('fried',hx('#f4c71e')))
    for s in (-1,1):
        for i in range(9): a=(i+.5)/9*T; w=T/9*.42; k.m('wet','#f9dc55'); k.poly([Vector((math.cos(a)*r*.12,math.sin(a)*r*.12,s*.0026)),Vector((math.cos(a-w)*r*.70,math.sin(a-w)*r*.70,s*.0026)),Vector((math.cos(a-w*.8)*r*.83,math.sin(a-w*.8)*r*.83,s*.0026)),Vector((math.cos(a+w*.8)*r*.83,math.sin(a+w*.8)*r*.83,s*.0026)),Vector((math.cos(a+w)*r*.70,math.sin(a+w)*r*.70,s*.0026))],toward=(0,0,s*9))
    k.stack.pop(); straw(k,(.006,.012,.090),(.026,.030,.208),'#fffaf0','#3f9a7c')
    for a,l,t in ((.3,.026,.55),(1.5,.024,.7),(2.7,.022,.5),(4.2,.020,.8)):   # mint
        c0=Vector((.018,-.012,.117)); d=Vector((math.cos(a)*math.cos(t),math.sin(a)*math.cos(t),math.sin(t))); s=d.cross(Z).normalized(); u=s.cross(d); G=[]
        for q in [i/7 for i in range(8)]: w=l*.30*math.sin(math.pi*min(.985,q**.75+.015)); p=c0+d*q*l-Z*(.006*q*q); G.append([p-s*w+u*.0012,p-s*w*.5-u*.0004,p-u*.0010,p+s*w*.5-u*.0004,p+s*w+u*.0012])
        k.m('leaf','#3f9a3a'); k.grid(G+[[p-u*.0006 for p in r] for r in G[::-1]],cu=True)
    return [k.build(sharp=48)]
def rect(w,d,n,r=.007):
    """n points evenly round a rounded rectangle"""
    c=[]; [c.extend([(sx*(w-r)+math.cos(a)*r,sy*(d-r)+math.sin(a)*r) for a in [a0+q/4*math.pi/2 for q in range(5)]]) for sx,sy,a0 in ((1,1,0),(-1,1,math.pi/2),(-1,-1,math.pi),(1,-1,3*math.pi/2))]; c.append(c[0]); L=[0]
    for a,b in zip(c,c[1:]): L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    o=[]
    for i in range(n): s=(i+.5)/n*L[-1]; q=next(j for j in range(len(L)-1) if L[j+1]>=s); t=(s-L[q])/max(1e-9,L[q+1]-L[q]); o.append((lerp(c[q][0],c[q+1][0],t),lerp(c[q][1],c[q+1][1],t)))
    return o
@food('popcorn',(-.55,-1.45,.45),1.15)
def a():
    mats(); rnd.seed(11); k=S('b'); n=48; H=.150; rg=lambda w,d,z,o=0,zz=0:[Vector((x,y,z+(zz if i%2 else 0))) for i,(x,y) in enumerate(rect(w-o,d-o,n))]
    sh=[(.041,.027,0),(.0425,.0285,.004),(.0455,.0315,.05),(.0485,.0345,.10),(.0510,.0365,H-.006)]; st=lambda i,j:('paper',hx('#d8362a' if (j//2)%2 else '#fdf6e8')); k.grid([rg(*s) for s in sh]+[rg(.0515,.0370,H,0,.005),rg(.0505,.0360,H,0,.005),rg(.047,.033,H-.03)],cv=True,cap=(True,False),look=st); b=k.build(sharp=40); obs=[b]
    M('ink',.7); k=S('t'); q=Vector((0,0,.082)); yy=lambda x,z:-(lerp(.0315,.0345,(z-.05)/.05)+.0016)*1.0; k.m('ink','#fdf6e8'); k.turn([(0,.0012),(.0245,.0012),(.0250,0)],(0,yy(0,.082)+.0002,.080),(0,-1,.06),30); k.m('ink','#d8362a'); tr=lambda r:[Vector((r*math.cos(a),yy(0,.08)-.0017+.06*0,.078+r*math.sin(a))) for a in (math.pi/2,math.pi/2+T/3,math.pi/2+2*T/3)]; A,B=tr(.0185),tr(.0100); [k.poly([A[i],A[(i+1)%3],B[(i+1)%3],B[i]],toward=(0,-9,.08)) for i in range(3)]; obs.append(k.build())
    pos=[(x+U(-.003,.003),y+U(-.003,.003),H-.004+U(-.002,.004)) for x in (-.038,-.0225,-.0075,.0075,.0225,.038) for y in (-.022,-.004,.017)]+[(x+U(-.003,.003),y+U(-.003,.003),H+.012+U(-.002,.003)) for x,y in ((-.027,-.010),(-.010,-.013),(.009,-.012),(.026,-.009),(-.018,.009),(.001,.007),(.019,.010))]+[(-.008,-.002,H+.026),(.010,.001,H+.025)]+[(.066,-.030,.009),(.078,-.012,.0085)]
    for q,(x,y,z) in enumerate(pos):
        kk=S('p%d'%q); kk.m('cream','#fdf3d6'); r=U(.0095,.0125); kk.ico((x,y,z),(r,r*.92,r*.82),3); o=kk.build(sharp=80); jig(o,r*1.05,1/(r*1.0),q,oct=1); c0=Vector((x,y,z)); a=Vector((U(-1,1),U(-1,1),U(-.6,.6))).normalized(); m_=max((v.co-c0).length for v in o.data.vertices); paint(o,lambda p,nn,c,c0=c0,a=a,r=r:mix(mix(hx('#f0c766'),hx('#fffaea'),ss(.55*r,1.25*r,(p-c0).length)),hx('#c9822a'),.85*ss(.80,.97,(p-c0).normalized().dot(a)))); d=o.modifiers.new('d','DECIMATE'); d.ratio=.34; act(o); bpy.ops.object.modifier_apply(modifier='d'); obs.append(o)
    return [join(obs,'food')]
@food('apple',(-.7,-1.4,.55))
def a():
    mats(); M('skin',.20,var=.05,vs=70); k=S('a'); k.m('skin','#b3201c'); pp=[]
    for i in range(21):
        t=lerp(.03,math.pi-.03,i/20); r=.0408*math.sin(t)**.86*(1-.10*math.cos(t)); z=.0345-.0345*math.cos(t)*(1-.06*math.cos(t)); z+=.0055*math.exp(-(r/.0085)**2) if t<1.5 else -.0135*math.exp(-(r/.0105)**2); pp.append((r,z))
    n=64; k.grid([[Vector((math.cos(a)*r*(1+.014*math.cos(a*5)*ss(.035,.0,z)+.007*math.cos(a*3+1)*ss(.03,.07,z)),math.sin(a)*r*(1+.014*math.cos(a*5)*ss(.035,.0,z)+.007*math.cos(a*3+1)*ss(.03,.07,z)),z+.0014*math.cos(a*5)*ss(.020,.0,z)*ss(.004,.02,r))) for a in [i/n*T for i in range(n)]] for r,z in pp],cv=True); o=k.build(sharp=80); jig(o,.0012,30,3)
    def col(p,nn,c):
        a=math.atan2(p.y,p.x); r=math.hypot(p.x,p.y); s=noise.noise(Vector((math.cos(a)*3,math.sin(a)*3,p.z*18)))*.5+noise.noise(Vector((math.cos(a)*24,math.sin(a)*24,p.z*9)))*.38; top=ss(.050,.062,p.z)
        g=ss(.022,.006,r)*top+.5*ss(.020,.006,r)*ss(.03,.0,p.z); b=ss(.05,1.0,s+.50*math.cos(a+2.9)+.10*top); return mix(mix(hx('#a8141c'),hx('#e8a437'),b*.62),hx('#a9b23c'),g)
    paint(o,col); k=S('s'); k.m('wood_','#5a3c20'); k.pipe([(0,0,.057),(.0012,.0005,.067),(.0050,.0015,.0785),(.0062,.0018,.0800)],[.0012,.0012,.0017,.0021],7,sub=3); G=[]; c0=Vector((.0022,.0006,.0705)); d=Vector((.86,-.38,.32)).normalized(); s=d.cross(Z).normalized(); u=s.cross(d)
    for q in [i/9 for i in range(10)]: w=.0098*math.sin(math.pi*min(.99,q**.82+.01)); p=c0+d*q*.036-Z*.008*q*q; G.append([p-s*w+u*.0028*(w/.0098),p-s*w*.5+u*.0008,p,p+s*w*.5+u*.0008,p+s*w+u*.0028*(w/.0098)])
    k.m('leaf','#4e8a2c'); k.grid(G+[[p-u*.0006 for p in r] for r in G[::-1]],cu=True); return [join([o,k.build(sharp=60)],'food')]
@food('cherry-pie',(-1.15,-1.25,.85),1.1)
def a():
    mats(); rnd.seed(5); R=.118; an=math.radians(50); H=.036; y0=-.062; P=lambda r,v,z:Vector((math.sin((v-.5)*an)*r,y0+math.cos((v-.5)*an)*r,z+.0048)); k=S('p'); m=14
    k.m('fried','#d79a50'); sl=[(.0,0),(R*.80,0),(R*.96,.024),(R*1.02,.030),(R*1.05,.034),(R*1.04,.041),(R*.985,.0435),(R*.945,.040),(R*.93,.031),(R*.90,.024),(R*.765,.0045),(.004,.0045)]
    k.grid([[P(r,v,z+(.0022*math.sin(v*an*24) if 3<=i<=7 else 0)) for i,(r,z) in enumerate(sl)] for v in [j/28 for j in range(29)]],cu=False,cv=True,cap=(True,True),look=lambda i,j:('fried',hx('#e0a75c') if j>=8 or j==11 else hx('#c98238')))
    f=S('f'); f.grid([[P(r,v,z) for r,z in ((.006,.004),(R*.76,.0045),(R*.91,.026),(R*.925,.0315),(R*.6,.0325),(R*.3,.0320),(.006,.0310))] for v in [.02+.96*j/12 for j in range(13)]],cv=True,cap=(True,True),look=lambda i,j:('wet',hx('#8f0f1c')))
    for v in (.035,.965):
        for r,z in ((.026,.018),(.045,.011),(.047,.026),(.066,.018),(.083,.011),(.085,.026),(.100,.024),(.064,.0285)): f.m('wet',mix(hx('#a81222'),hx('#6e0716'),U(0,1))); q=U(.0068,.0082); f.ico(P(r,v,z),(q,q,q*.92),2)
    for r,v in ((.040,.5),(.062,.32),(.064,.68),(.085,.18),(.088,.42),(.084,.62),(.090,.84),(.028,.45)): f.m('wet','#a81222'); f.ico(P(r,v,.0295),(.0085,.0085,.0075),2)
    a_=f.build(sharp=70); l=S('l')
    def strip(p,q,z,w=.0068):
        G=[]; p,q=Vector(p),Vector(q); d=(q-p).normalized(); s=Vector((-d.y,d.x,0)); n=10
        for i in range(n+1): t=i/n; c=p.lerp(q,t); r=(c-Vector((0,y0,0))).length; zz=z+.0016*math.sin(t*math.pi*5)-(.0*r); G.append([Vector((c.x,c.y,.0048+zz))+s*(u*w)+Z*v for u,v in ((-1,0),(-.92,.0030),(-.4,.0046),(.4,.0046),(.92,.0030),(1,0))])
        l.grid(G,cv=True,cap=(True,True))
    l.m('fried','#cf8f42'); e=lambda r,v:P(r,v,0)
    for r in (.036,.062,.088): strip(e(r/math.cos(an*.44)*.98,.03),e(r/math.cos(an*.44)*.98,.97),.0345)
    for v0,v1,r0 in ((.5,.5,.012),(.20,.24,.046),(.80,.76,.046)): strip(e(r0,v0),e(R*.95,v1),.0372)
    b=jig(k.build(sharp=62),.0012,120,2); c=jig(l.build(sharp=70),.0008,150,3); fz=lambda p,nn,c_:mix(c_,hx('#9c5118'),.75*ss(-.1,.45,noise.noise(p*70))*ss(.0,.5,nn.z)); paint(b,fz,['fried']); paint(c,fz,['fried']); k=S('s')
    def pl(): v,r=U(.08,.92),U(.02,.112); return P(r,v,.0405 if r<.11 else .043),Z
    bits(k,34,.0013,pl,'sugar','#fffaf0'); plate(k,.092,band='#c8322a'); return [join([a_,b,c,k.build(sharp=50)],'food')]
@food('food-tray',(-.55,-1.3,1.1),normal=False,ao_dist=.03)
def a():
    M('plastic',.42,var=.10,vs=700); M('liner',.85,img=ART+'liner.png'); k=S('t'); n=48; rr=lambda w,d,z,r=.045:[Vector((x,y,z)) for x,y in [(math.copysign(1,math.cos(a))*(w/2-r)+math.cos(a)*r,math.copysign(1,math.sin(a))*(d/2-r)+math.sin(a)*r) for a in [(i+.5)/n*T for i in range(n)]]]; W,D=.430,.320
    k.m('plastic','#9c4a26'); k.grid([rr(W-.060,D-.060,0),rr(W-.050,D-.050,.001),rr(W-.016,D-.016,.0165),rr(W-.002,D-.002,.0205),rr(W,D,.0225),rr(W-.004,D-.004,.0245),rr(W-.018,D-.018,.0215),rr(W-.046,D-.046,.0060),rr(W-.056,D-.056,.0036)],cv=True,cap=(True,False)); k.grid([rr(W-.056,D-.056,.0036),rr(.05,.03,.0036,.01)],cv=True,cap=(False,True))
    w,d=.330,.225; k.stack.append(Matrix.Rotation(math.radians(-3),4,'Z')); k.m('liner'); a,b=12,8; k.grid([[Vector(((i/a-.5)*w,(j/b-.5)*d,.0044+.0010*max(0,noise.noise(Vector((i*.6,j*.6,2)))))) for i in range(a+1)] for j in range(b+1)],uv=lambda j,i:(i/a,j/b)); k.stack.pop(); return [k.build(sharp=50)]
