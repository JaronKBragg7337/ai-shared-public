# The food court: things to eat, real sizes. Everything shaped and coloured here by code.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from r_lib import *
rnd=random.Random(7); U=rnd.uniform; X,Y,Z=Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))
def mats():
    M('bread',.58,var=.10,vs=95,bump=.30,bs=420,bd=.0005); M('crumb',.92,var=.10,vs=260,bump=.5,bs=700,bd=.0006); M('fried',.55,var=.16,vs=210,bump=.35,bs=600,bd=.0004); M('meat',.42,var=.42,vs=330,bump=.9,bs=420,bd=.0014); M('sausage',.26,var=.10,vs=120); M('melt',.30,var=.05,vs=110); M('wet',.14,var=.12,vs=130); M('cream',.38,var=.03,vs=60); M('icing',.20,var=.02,vs=60); M('leaf',.48,var=.22,vs=150,bump=.3,bs=200,bd=.0005); M('ceramic',.12); M('paper',.85,var=.03,vs=200); M('rice',.55,var=.05,vs=300,bump=1,bs=330,bd=.0012); M('nori',.55,var=.35,vs=260,bump=.4,bs=300,bd=.0005); M('sugar',.35); M('glassy',.05); M('wood_',.55,var=.18,vs=40,stretch=(1.2,8,8)); M('cheese',.30,var=.10,vs=120,var2=(hx('#cf7a22'),.56,.74,62),bump=.25,bs=160,bd=.0008); M('crust',.60,var=.12,vs=160,var2=(hx('#8a4312'),.52,.74,48),bump=.35,bs=420,bd=.0006); M('shell',.55,var=.10,vs=300,var2=(hx('#b8641c'),.50,.72,55),bump=.3,bs=500,bd=.0004); M('broth',.10,var=.10,vs=60,var2=(hx('#f2b04c'),.52,.66,55)); M('salmon',.16,img=ART+'salmon.png'); M('tuna',.16,img=ART+'tuna.png'); M('latte',.30,img=ART+'latte.png'); M('lemon',.09,var=.03,vs=30,var2=(hx('#fbe47a'),.30,.85,16)); M('pepper',.34,var=.22,vs=260,bump=.35,bs=380,bd=.0006)
def plate(k,r,col='#f3ede0',band='#3a7f80',c=(0,0,0),sx=1,seg=44):
    k.stack.append(Matrix.Translation(c)@Matrix.Diagonal((sx,1,1,1))); k.m('ceramic',col); k.turn([(0,.0030),(r*.52,.0030),(r*.62,.0050),(r*.92,.0135),(r*.97,.0152),(r,.0162),(r*1.004,.0150),(r*.96,.0118),(r*.66,.0020),(r*.60,.0),(r*.50,0),(r*.48,.0015),(0,.0015)],seg=seg,look=lambda i,j:('ceramic',hx(band if i==3 else col))); k.stack.pop()
def bits(k,n,size,place,mat,col,jitter=.3):
    for _ in range(n):
        p,nn=place(); s=size*U(1-jitter,1+jitter); R=Matrix.Rotation(U(0,T),4,'Z')@Matrix.Rotation(U(-.7,.7),4,'X')@Matrix.Rotation(U(-.7,.7),4,'Y'); c=col() if callable(col) else col; k.m(mat,c); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(s*U(.8,1.3),s,s*U(.6,1)),verts=bm.verts); bm.transform(Matrix.Translation(Vector(p)+nn*s*.25)@R); k.add(bm)
def leafy(k,c,r,n,amp,z,col,seg=58,mat='leaf'):
    """a ruffled lettuce ring"""
    G=[]; 
    for q,(f,h) in enumerate(((.55,0),(.85,.0005),(1.0,.0),(1.10,-.001))):
        G.append([Vector(c)+Vector((math.cos(a)*r*(f+(.05*math.sin(a*5+1)+.03*math.sin(a*11)) *(q/3)),math.sin(a)*r*(f+(.05*math.sin(a*5+1)+.03*math.sin(a*11))*(q/3)),z+h+amp*(q/3)**1.5*math.sin(a*n+math.sin(a*3)*1.5))) for a in [i/seg*T for i in range(seg)]])
    G2=[[p-Vector((0,0,.0012)) for p in g] for g in G[::-1]]; k.m(mat,col); k.grid(G+G2,cu=True,cv=True)
V3=[(-.8,-1.5,.95),(1.4,-.6,.6),(.1,-.7,1.6)]
def food(id,view=(-.8,-1.4,.95),zoom=1.12,**kw):
    k=dict(size=1024,shelf=512,normal=True,ao_dist=.022,views=V3,thumb=th(view,zoom)); k.update(kw); return item(id,**k)
@food('coney-dog',(-1.1,-1.2,1.0))
def a():
    mats(); L=.150; n=22; k=S('bun'); G=[]
    for i in range(n+1):
        t=i/n; x=(t-.5)*L; e=(1-abs(2*t-1)**5)**.5 if 0<t<1 else .12; e=max(e,.25); w=.0310*e; h=.046*(.55+.45*e); R=[]
        for u,v in ((-.36,.90),(-.62,.99),(-.90,.84),(-1.04,.52),(-.98,.20),(-.70,.02),(-.25,0),(.25,0),(.70,.02),(.98,.20),(1.04,.52),(.90,.84),(.62,.99),(.36,.90),(.34,.70),(.0,.60),(-.34,.70)): R.append(Vector((x,u*w,.0045+v*h)))
        G.append(R)
    k.m('bread','#d9963f'); k.grid(G,cv=True,cap=(True,True),look=lambda i,j:('crumb',hx('#f3dcae')) if j>=13 or j==0 and 0 else ('bread',hx('#d9963f'))); b=jig(k.build(sharp=60),.0016,45,1); paint(b,lambda p,n,c:mix(hx('#f1cf93'),mix(hx('#c67a2c'),hx('#a55a1c'),ss(.3,1,n.z)),ss(.010,.040,p.z)) if c[2]<.3 else mix(c,hx('#e8b877'),ss(.038,.046,p.z)),['bread'])
    k=S('dog'); k.m('sausage','#9a3b1f'); k.pipe([Vector((x,.0014*math.sin(x*40),.0375+.05*x*x*4)) for x in [-.084,-.0825,-.078,-.05,-.02,.02,.05,.078,.0825,.084]],[.003,.0085,.0118,.0128,.0128,.0128,.0128,.0118,.0085,.003],14)
    sa=S('sauce'); G=[]; m=26
    for i in range(m+1):
        t=i/m; x=lerp(-.066,.066,t); w=.0245*(1-abs(2*t-1)**4)**.5+.002; G.append([Vector((x,u*w*(1+.10*math.sin(i*1.7+u*2)),.0425+h-.0055*abs(u)**3)) for u,h in ((-1,-.001),(-.82,.0052),(-.45,.0095),(0,.0112),(.45,.0095),(.82,.0052),(1,-.001),(.5,-.006),(-.5,-.006))])
    sa.m('meat','#7a2f12'); sa.grid(G,cv=True,cap=(True,True)); s=jig(sa.build(sharp=80),.0042,150,3); jig(s,.0022,420,5)
    k.m('icing','#f2b705'); zz=[Vector((lerp(-.062,.062,i/15),(.0088 if i%2 else -.0088),.0552)) for i in range(16)]; k.pipe(zz,.0021,6,sub=3)
    def pl(): x=U(-.060,.060); y=U(-.0165,.0165); return (x,y,.0542-abs(y)*.34),Vector((0,0,1))
    bits(k,84,.0043,pl,'sugar',lambda:mix(hx('#fbf6e6'),hx('#e6efc8'),U(0,1)))
    plate(k,.062,sx=1.62); return [join([b,k.build(sharp=50),s],'food')]
@food('cheeseburger',(-.8,-1.45,.50),1.1)
def a():
    mats(); k=S('b'); k.m('bread','#d08a3a'); k.turn([(0,0),(.040,0),(.0475,.002),(.0510,.007),(.0510,.013),(.0485,.0168),(0,.0168)],seg=36,look=lambda i,j:('crumb',hx('#f2d9a6')) if i==5 else ('bread',hx('#cf8a3c')))
    k.turn([(0,.0445),(.0480,.0445),(.0515,.0465),(.0534,.0505),(.0533,.0555),(.0510,.0620),(.0468,.0676),(.0405,.0724),(.0280,.0775),(.0130,.0798),(0,.0802)],seg=44,look=lambda i,j:('crumb',hx('#f2d9a6')) if i==0 else ('bread',hx('#b8661f'))); b=jig(k.build(sharp=50),.0016,40,2); paint(b,lambda p,n,c:mix(mix(hx('#f0c883'),hx('#cf8436'),ss(.045,.053,p.z)),hx('#a8571a'),ss(.055,.074,p.z)) if p.z>.03 else mix(hx('#eac180'),hx('#c98238'),ss(.012,.002,p.z)),['bread'])
    pt=S('p'); pt.m('meat','#4a2412'); pt.turn([(0,.0215),(.046,.0215),(.0520,.0235),(.0540,.0285),(.0525,.0335),(.047,.0355),(0,.0355)],seg=44); p=jig(pt.build(sharp=70),.0022,120,4)
    k=S('t'); leafy(k,(0,0,0),.0525,13,.0040,.0190,'#5e9a2c')
    n=12; H=.0545; G=[]
    def cz(x,y): r=math.hypot(x,y); d=max(0,r-.0555); return .0378-min(.0135,d*.95+d*d*40)
    tp=[[Vector((x*(1-.07*ss(.058,.080,math.hypot(x,y))),y*(1-.07*ss(.058,.080,math.hypot(x,y))),cz(x,y))) for x in [(i/n*2-1)*H for i in range(n+1)]] for y in [(j/n*2-1)*H for j in range(n+1)]]
    M4=Matrix.Rotation(math.radians(38),4,'Z'); k.stack.append(M4); k.m('melt','#f3a712'); k.grid(tp); k.grid([[q-Vector((0,0,.0022))+Vector((q.x,q.y,0))*-.02 for q in r] for r in tp]); ed=[tp[0][i] for i in range(n)]+[tp[i][n] for i in range(n)]+[tp[n][n-i] for i in range(n)]+[tp[n-i][0] for i in range(n)]; k.grid([ed,[q+Vector((q.x*.012,q.y*.012,-.0011)) for q in ed],[q-Vector((0,0,.0022))+Vector((q.x,q.y,0))*-.02 for q in ed]],cv=True); k.stack.pop()
    for x,y in ((-.020,-.016),(.022,-.008),(-.002,.022)): k.m('wet','#c92f1c'); k.turn([(0,.0378),(.0265,.0378),(.0295,.0388),(.0297,.0412),(.0268,.0424),(0,.0424)],(x,y,0),seg=22)
    k.m('leaf','#e9e2f2'); k.pipe([Vector((math.cos(a)*.047,math.sin(a)*.047,.0436)) for a in [i/30*T for i in range(30)]],.0016,5,closed=True)
    dome=lambda r:interp([0,.0130,.0280,.0405,.0468,.0510,.0533],[.0802,.0798,.0775,.0724,.0676,.0620,.0555],r)
    for i in range(52):
        r=.044*math.sqrt((i+.5)/52); a=i*2.39996+U(-.2,.2); z=dome(r); e=.001; sl=(dome(r+e)-dome(r-e))/(2*e); nn=Vector((-sl*math.cos(a),-sl*math.sin(a),1)).normalized(); q=nn.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(U(0,T),4,'Z'); c=Vector((r*math.cos(a),r*math.sin(a),z))+nn*.0006; k.m('sugar',mix(hx('#f8e8c0'),hx('#e9c98a'),U(0,1))); k.ball(c,(.0012,.0020,.0010),5,3,q)
    return [join([b,p,k.build(sharp=55)],'food')]
def boat(k,w0,d0,w1,d1,h,c1,c2,th=.0012,n=9):
    """a folded paper tray"""
    def rg(w,d,z,o=0):
        P=[]; 
        for a,b in (((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))): P+=[Vector((lerp(a[0],b[0],i/n)*(w/2-o),lerp(a[1],b[1],i/n)*(d/2-o),z)) for i in range(n)]
        return P
    k.m('paper',c1); k.grid([rg(w0,d0,0),rg(w1,d1,h),rg(w1,d1,h,th),rg(w0,d0,.0015,th)],cv=True,cap=(True,True),look=lambda i,j:('paper',hx(c1 if (j%2 and i==0) else c2)))
@food('fries',(-.9,-1.4,.75))
def a():
    mats(); k=S('f'); boat(k,.092,.060,.128,.092,.040,'#d23b2a','#fbf3e2'); rnd.seed(12)
    for i in range(54):
        lay=i/54; z=.010+.046*lay**.8; x,y=U(-1,1)*lerp(.040,.030,lay),U(-1,1)*lerp(.026,.018,lay); a=U(0,T) if lay<.45 else rnd.gauss(math.pi/2*0+U(-.6,.6),.3); tl=U(-.25,.35) if lay<.5 else U(-.55,.75); L=U(.050,.088); d=Vector((math.cos(a)*math.cos(tl),math.sin(a)*math.cos(tl)*.8,math.sin(tl))).normalized(); c=Vector((x,y,z)); b=Vector((U(-1,1),U(-1,1),U(-1,1)))*.004; w=U(.0040,.0052); g=mix(hx('#f0bf52'),hx('#d98f2a'),U(0,1)); br=mix(g,hx('#a8611a'),.55); A,B=c-d*L/2,c+d*L/2
        if A.z<.006: B.z+=.006-A.z; A.z=.006
        if B.z<.006: A.z+=.006-B.z; B.z=.006
        for q in (A,B):
            f_=min(1,q.z/.040); mx,my=lerp(.046,.064,f_)-.0085,lerp(.030,.046,f_)-.0085
            if q.z<.050: q.x=max(-mx,min(mx,q.x)); q.y=max(-my,min(my,q.y))
        k.m('fried',g); k.pipe([A,A.lerp(B,.06),(A+B)/2+b,A.lerp(B,.94),B],[w*.82,w*1.25,w*1.3,w*1.25,w*.82],4,look=lambda i,j,g=g,br=br:('fried',br if i in(0,3) else g))
    return [k.build(sharp=45)]
def wedge(k,R,ang,rows,cols,top,mat,look=None): pass
@food('pizza-slice',(-.55,-1.1,1.15),1.18)
def a():
    mats(); R=.172; an=math.radians(46); n,m=26,20; rnd.seed(3); k=S('z')
    def P(u,v,z): r=R*u; a=(v-.5)*an; return Vector((math.sin(a)*r,-.095+.0+math.cos(a)*r-.0,z))
    def h(u,v):
        e=ss(.855,.90,u)*(1-ss(.985,1.0,u)*.55); w=noise.noise(Vector((u*9,v*7,1)))*.0016+noise.noise(Vector((u*22,v*16,4)))*.0009; return .0072+w*(1-e)+e*(.0125+.0025*noise.noise(Vector((v*9,2,7))))-.0025*ss(.08,0,u)
    U_=[.02+.98*(i/n) for i in range(n+1)]; tp=[[P(u,v,h(u,v)+.006) for v in [j/m for j in range(m+1)]] for u in U_]
    k.grid(tp,look=lambda i,j:('crust',hx('#e0a254')) if U_[i]>.875 else ('cheese',hx('#f7cf73')))
    bt=[[P(u,v,.0062+.004*ss(.93,1,u)) for v in [j/m for j in range(0,m+1,4)]] for u in U_[::3]+([U_[-1]] if n%3 else [])]; k.m('crust','#d29a50'); k.grid(bt)
    for v,s in ((0,-1),(1,1)): k.grid([[P(u,v,lerp(.0062,h(u,v)+.006,q)) for q in (0,.45,.62,1)] for u in U_],look=lambda i,j:('crumb',hx('#efd19a')) if j==0 or U_[i]>.87 else ('wet',hx('#b5321a')) if j==1 else ('melt',hx('#f3c868')))
    k.m('crust','#c98540'); k.grid([[P(1,v,lerp(.0102,h(1,v)+.006,q)) for q in (0,.5,1)] for v in [j/m for j in range(m+1)]]); b=k.build(sharp=62)
    def rim(p,nn,c):
        r=math.hypot(p.x,p.y+.095)/R; w=noise.noise(Vector((p.x*60,p.y*60,1)))*.022; q=math.exp(-((r-.868-w)/.020)**2); return mix(mix(c,hx('#a92c12'),.9*q),hx('#efb052'),.35*ss(.3,.0,r))
    paint(b,rim,['cheese','crust'])
    k=S('t')
    for u,v,r in ((.70,.27,.0165),(.71,.76,.0165),(.47,.50,.0160),(.27,.46,.0125)):
        c0=P(u,v,h(u,v)+.0066); k.m('pepper','#b3301b'); k.stack.append(Matrix.Translation(c0)@Matrix.Rotation(U(-.06,.06),4,'X')); k.turn([(0,.0012),(r*.55,.0012),(r*.82,.0018),(r*.95,.0036),(r*1.02,.0038),(r*1.03,.0022),(r*.9,-.0006)],seg=22,look=lambda i,j:('pepper',hx('#c23a20' if i<2 else '#8f2110'))); k.stack.pop()
    for u,v,a in ((.60,.53,.5),(.36,.62,2.4),(.80,.52,4.0)):   # basil
        c0=P(u,v,h(u,v)+.0088); d=Vector((math.cos(a),math.sin(a),0)); s=Vector((-d.y,d.x,0)); G=[]; L=.024
        for t in [i/7 for i in range(8)]: w=.0075*math.sin(math.pi*t**.8)+.0002; q=c0+d*(t-.5)*L+Z*(.0035*math.sin(t*math.pi)); G.append([q-s*w+Z*.0022*ss(0,1,w/.0075),q-s*w*.5+Z*.0008,q,q+s*w*.5+Z*.0008,q+s*w+Z*.0022*ss(0,1,w/.0075)])
        k.m('leaf','#3d7a2a'); k.grid(G); k.grid([[p-Z*.0006 for p in r] for r in G])
    plate(k,.112); k2=k.build(sharp=50); return [join([b,k2],'food')]
@food('taco',(-.95,-1.35,.55))
def a():
    mats(); rnd.seed(5); R=.072; k=S('s'); n,m=20,26; rb=.017
    def fold(x,s,o=0):   # s = distance across the round tortilla; fold round a cylinder, then two flat walls leaning out
        q=abs(s); sg=1 if s>=0 else -1; a=q/rb; mx=math.radians(80)
        if a<mx: y,z=math.sin(a)*(rb+o),rb-math.cos(a)*(rb+o)
        else: d=q-mx*rb; y,z=math.sin(mx)*(rb+o)+math.cos(mx)*d,rb-math.cos(mx)*(rb+o)+math.sin(mx)*d
        w=.0010*math.sin(x*160)*ss(.02,.07,q); return Vector((x,sg*(y+w),z))
    def sheet(o): return [[fold(x,(j/m*2-1)*math.sqrt(max(1e-8,R*R-x*x)),o) for j in range(m+1)] for x in [math.sin((i/n-.5)*math.pi)*R*.999 for i in range(n+1)]]
    A,B=sheet(.0),sheet(-.0022); k.m('shell','#efb64c'); k.grid(A); k.grid(B); ed=lambda S_:[S_[i][0] for i in range(n+1)]+[S_[i][m] for i in range(n,-1,-1)]; k.grid([ed(A),ed(B)],cv=True); sh=k.build(sharp=70)
    f=S('m'); f.m('meat','#5e2d14'); f.grid([[Vector((x,u*.0150*w,.017+v*.030*w)) for u,v in ((-1,.55),(-.8,.95),(0,1.1),(.8,.95),(1,.55),(.75,.1),(0,-.35),(-.75,.1))] for x,w in [(lerp(-.058,.058,i/18),(1-abs(i/9-1)**3)**.5+.05) for i in range(19)]],cv=True,cap=(True,True)); me=f.build(sharp=80); act(me); sd=me.modifiers.new('s','SUBSURF'); sd.levels=1; bpy.ops.object.modifier_apply(modifier='s'); jig(me,.0050,130,2); jig(me,.0036,330,6); k=S('t')
    for i in range(42):   # lettuce shreds
        x=U(-.052,.052); hh=.047-.18*abs(x)**1.35*3; p=Vector((x,U(-.011,.011),hh+U(-.004,.006))); d=Vector((U(-1,1),U(-.22,.22),U(-.2,.5))).normalized()*U(.009,.015); k.m('leaf',mix(hx('#7fb53a'),hx('#c6dd7e'),U(0,1))); k.pipe([p-d,p+Vector((0,0,U(.002,.006))),p+d+Vector((0,0,-.003))],[.0024,.0030,.0018],4,ratio=.35,sub=2)
    for i in range(30): x=U(-.050,.050); p=Vector((x,U(-.012,.012),.0545-.18*abs(x)**1.35*3+U(-.002,.004))); d=Vector((U(-1,1),U(-.7,.7),U(-.25,.25))).normalized()*U(.006,.011); k.m('melt',mix(hx('#f5a81c'),hx('#fbd06a'),U(0,1))); k.pipe([p-d,p,p+d-Z*.002],.0013,4)
    def pl(): x=U(-.048,.048); return (x,U(-.011,.011),.0555-.18*abs(x)**1.35*3),Z
    bits(k,16,.0066,pl,'wet',lambda:mix(hx('#d8371f'),hx('#b3241a'),U(0,1))); return [join([sh,me,k.build(sharp=50)],'food')]
@food('ramen-bowl',(-.55,-1.4,1.15),1.1)
def a():
    mats(); rnd.seed(9); k=S('b'); R=.098; look=lambda i,j:('ceramic',hx('#1d2f3f' if i<6 else '#d9562f' if i in(6,7) else '#f1e6cf')); k.turn([(0,.004),(.034,.004),(.036,0),(.042,0),(.043,.007),(.058,.0145),(.0745,.028),(.087,.0465),(.0945,.066),(.0975,.082),(R,.0835),(.0955,.0825),(.087,.054),(.080,.044),(0,.044)],seg=44,look=lambda i,j:('ceramic',hx('#22384a' if i<9 else '#d9562f' if i<11 else '#f1e6cf')))
    zb=.0665; rb=.0915; n=4; k.grid([[Vector((math.cos(a)*rb*q/n,math.sin(a)*rb*q/n,zb)) for a in [i/40*T for i in range(40)]] for q in range(1,n+1)],cv=True,cap=(True,False),look=lambda i,j:('broth',hx('#c67c28')))
    for _ in range(15): a,r=U(0,T),U(.02,.085); k.m('wet','#f0b24a'); k.turn([(U(.002,.005),.0),(0,.0006)],(math.cos(a)*r,math.sin(a)*r,zb+.0002),seg=9)
    for i in range(15):   # noodles
        a0=U(-.5,.7)+math.pi*1.08; r=U(.018,.060); cx,cy=-.018+U(-.008,.008),-.020+U(-.008,.008); k.m('melt',mix(hx('#f6d888'),hx('#eec468'),U(0,1))); k.pipe([Vector((cx+math.cos(a0+t*2.6)*r*(1+.10*math.sin(t*9+i)),cy+math.sin(a0+t*2.6)*r*.85,zb+.001+.010*math.sin(math.pi*t)*U(.5,1)+.0035*math.sin(t*11+i*2))) for t in [q/7 for q in range(8)]],.0024,5,sub=2)
    def egg(c,rz,tilt):
        k.stack.append(Matrix.Translation(c)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(tilt,4,'X')); eg=lambda q,f=1:[Vector((math.cos(a)*.0265*q*(1+.10*math.cos(a)),math.sin(a)*.0205*q,0)) for a in [i/26*T for i in range(26)]]; k.grid([[Vector((p.x,p.y,z)) for p in eg(q)] for q,z in ((1,0),(.97,-.006),(.80,-.0125),(.45,-.017),(.05,-.019))],cv=True,cap=(False,True),look=lambda i,j:('cream',hx('#c99a62'))); k.grid([eg(1),[p+Z*.0008 for p in eg(.96)],[p+Z*.0008 for p in eg(.60)]],cv=True,look=lambda i,j:('cream',hx('#fbf4e6'))); k.grid([[p+Z*(.0009+.0022*(1-(q/.6)**2)) for p in eg(q)] for q in (.60,.45,.25,.02)],cv=True,cap=(False,True),look=lambda i,j:('icing',hx('#f08a14' if i>0 else '#f7b03a'))); k.stack.pop()
    egg((.038,-.036,zb+.012),.5,-.12); egg((.060,.004,zb+.012),1.5,-.16)
    for c,rz in (((-.030,.040,zb+.0065),.3),((.006,.052,zb+.0095),-.2)):   # rolled pork
        k.stack.append(Matrix.Translation(c)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(-.16,4,'X')); rr=[.0005,.006,.011,.0155,.020,.0245,.0285,.0300]; ring_=lambda r,z:[Vector((math.cos(a)*r*(1+.05*math.sin(a*3+1)),math.sin(a)*r*.86*(1+.04*math.sin(a*2)),z)) for a in [i/28*T for i in range(28)]]; pc=['#d9a184','#f3d9c4','#c98465','#f0cfb6','#cf8d6d','#f3dcc8','#8a4524']; k.grid([ring_(r,.0025) for r in rr]+[ring_(.0300,-.0025),ring_(.026,-.003)],cv=True,cap=(True,True),look=lambda i,j:('pepper',hx(pc[min(i,6)]) if (j+i*3)%9 else hx('#b06a4a'))); k.stack.pop()
    for x,rz in ((-.066,.55),(-.050,.32)): k.m('nori','#1c3324'); k.rbox((x,.050+(.066+x)*.6,zb+.024),(.046,.0012,.062),.0004,1,Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(-.30,4,'X'))
    k.stack.append(Matrix.Translation((-.052,-.052,zb+.008))@Matrix.Rotation(.25,4,'X')@Matrix.Rotation(-.15,4,'Y')); nn=30; ng=lambda r,z:[Vector((math.cos(a)*r*(1+.055*math.cos(a*10)),math.sin(a)*r*(1+.055*math.cos(a*10)),z)) for a in [i/nn*T for i in range(nn)]]; k.m('cream','#fdf6ee'); k.grid([ng(.0165,-.003),ng(.0168,.002),ng(.0155,.0028),ng(.0005,.0028)],cv=True,cap=(True,False)); k.m('cream','#ee6f8d'); k.pipe([Vector((math.cos(t)*.0014*t,math.sin(t)*.0014*t,.0030)) for t in [i*.45+.6 for i in range(17)]],.0011,4,ratio=.4,up=(0,0,1)); k.stack.pop()
    for _ in range(20): a,r=U(-1.1,.6),U(.0,.034); q=U(.0030,.0046); k.m('leaf',mix(hx('#5d9a2e'),hx('#b8d67a'),U(0,1))); c=Vector((-.010+math.cos(a)*r,-.014+math.sin(a)*r,zb+.0135+U(0,.004))); k.turn([(q,-.0012),(q,.0012),(q*.62,.0012),(q*.62,-.0012)],c,(U(-.5,.5),U(-.5,.5),1),8,close=True)
    for s in (0,1): k.m('wood_','#7a3420'); k.pipe([Vector((.112,-.052+s*.011,.0885)),Vector((.060,.030+s*.009,.0880)),Vector((.012,.106+s*.006,.0875))],[.0037,.0031,.0019],7)
    return [k.build(sharp=48)]
@food('sushi-set',(-.6,-1.4,.95))
def a():
    mats(); rnd.seed(4); k=S('s'); k.m('wood_','#b98a55'); k.rbox((0,0,.0205),(.230,.128,.013),.003,2); [k.rbox((x,0,.0070),(.014,.110,.014),.002,1) for x in (-.080,.080)]; z=.027
    def nig(c,rz,kind):
        k.stack.append(Matrix.Translation(c)@Matrix.Rotation(rz,4,'Z')); k.m('rice','#fbf8ee'); G=[]; 
        for i in range(9): t=i/8; y=(t-.5)*.050; e=(1-abs(2*t-1)**3.2)**.45 if 0<t<1 else .35; G.append([Vector((u*.0135*e,y,v*.0185*(.55+.45*e))) for u,v in ((-.75,0),(-1,.25),(-.98,.60),(-.60,.93),(0,1),(.60,.93),(.98,.60),(1,.25),(.75,0))])
        k.grid(G,cv=True,cap=(True,True)); G=[]; nn=18
        for i in range(nn+1):
            t=i/nn; y=(t-.5)*.066; dr=.0165*abs(2*t-1)**3.2; w=.0148*(1-.35*abs(2*t-1)**4); hz=.0192-dr; G.append([Vector((u*w,y+.0015*u*0,hz-abs(u)**2.4*.0055+v)) for u,v in ((-1,0),(-.98,.0028),(-.55,.0048),(0,.0054),(.55,.0048),(.98,.0028),(1,0),(.5,.0002),(-.5,.0002))])
        def lk(i,j):
            if kind=='salmon': return ('wet',hx('#fbb98d') if (i+(j if j<4 else 7-j))%4==0 else hx('#f2702f'))
            if kind=='tuna': return ('wet',hx('#c22b35') if (i+j)%5 else hx('#d9525a'))
            return ('melt',hx('#f8c93c') if (i%9) else hx('#e0a024'))
        k.grid(G,cv=True,cap=(True,True),look=lk if kind=='egg' else (lambda i,j:(kind,(1,1,1))),uv=lambda i,j:(i/nn,(j/6 if j<=6 else (9-j)/3)))
        if kind=='egg': k.m('nori','#1c3324'); k.pipe([Vector((u*.0163,0,v)) for u,v in ((-1,.001),(-1.04,.012),(-.95,.0205),(-.5,.0250),(0,.0258),(.5,.0250),(.95,.0205),(1.04,.012),(1,.001))],.0055,4,ratio=.11,up=None,sq=2)
        k.stack.pop()
    nig((-.082,.012,z),.14,'salmon'); nig((-.044,.012,z),.14,'tuna'); nig((-.006,.012,z),.14,'egg')
    for i,(x,y) in enumerate(((.038,.030),(.072,.030),(.038,-.004),(.072,-.004))):
        c=(x,y,z); k.m('nori','#1b3122'); k.turn([(.0125,0),(.0150,.0008),(.0152,.021),(.0143,.0218)],c,seg=22); k.m('rice','#fbf8ee'); k.turn([(.0144,.0214),(.0120,.0228),(.0062,.0222)],c,seg=22); cs=('#f2702f','#7fb53a','#f8c93c') if i%3 else ('#c22b35','#7fb53a','#fbf1dc')
        for q in range(3): a=q*T/3+i; k.m('wet',cs[q]); k.turn([(.0036,.0205),(.0036,.0228),(.0024,.0234),(0,.0236)],(x+math.cos(a)*.0031,y+math.sin(a)*.0031,z),seg=8)
    k.m('leaf','#9cc04a'); k.ball((.088,-.040,z+.005),(.0095,.0085,.0070),12,8)
    for i in range(7): a=i*.9; k.m('wet',mix(hx('#f7b7a6'),hx('#fbd9c6'),(i%3)/2)); c=Vector((.058,-.042,z+.002)); k.pipe([c+Vector((math.cos(a+t)*(.004+.0015*i)*1.1,math.sin(a+t)*(.004+.0012*i),.002+.0065*math.sin(t*1.3))) for t in (0,.6,1.2,1.8,2.3)],.0040,4,ratio=.18,sub=2,up=(0,0,1))
    for s in (0,1): k.m('wood_','#3b2418'); k.pipe([Vector((-.104,-.044-s*.0085,z+.0035)),Vector((.030,-.040-s*.0060,z+.0026))],[.0034,.0018],7)
    o=k.build(sharp=50); jig(o,.0011,300,2,mats=['rice']); return [o]
@food('soft-pretzel',(-.22,-1.0,1.35),1.12)
def a():
    mats(); rnd.seed(2); k=S('p'); h=[(0,-.064,.0135,.0145),(.046,-.055,.0135,.0138),(.078,-.014,.0130,.0125),(.070,.040,.0115,.0112),(.036,.062,.0100,.0100),(.008,.040,.0120,.0090),(-.013,.010,.0165,.0086),(-.031,-.022,.0190,.0082),(-.046,-.049,.0245,.0078),(-.051,-.060,.0225,.0060)]
    L=[(-x,y,z+(.0125 if 4<i<8 else 0)*1.0,r) for i,(x,y,z,r) in enumerate(h)]; seq=L[::-1]+h[1:]; pts=[Vector((x,y,z)) for x,y,z,r in seq]; k.m('bread','#8f4714'); k.pipe(pts,[r for *_,r in seq],12,sub=5,sq=2.1); o=k.build(sharp=80); jig(o,.0016,60,3)
    paint(o,lambda p,n,c:mix(mix(hx('#c98a45'),hx('#96480f'),ss(-.5,.35,n.z)),mix(hx('#6d2f0a'),hx('#edc98d'),ss(.018,.004,math.hypot(p.x/3.0,p.y+.0655)) if n.z>.45 and abs(p.x)<.034 else 0),.35 if not(n.z>.45 and abs(p.x)<.034 and p.y<-.048) else ss(.018,.004,math.hypot(p.x/3.0,p.y+.0655)))); bv=o.data; W=[(v.co.copy(),v.normal.copy()) for v in bv.vertices if v.normal.z>.55]; k=S('salt')
    def pl(): p,nn=rnd.choice(W); return p,nn
    bits(k,78,.0030,pl,'sugar','#fffdf6',.45); return [join([o,k.build(sharp=30)],'food')]
@food('sprinkle-donut',(-.6,-1.3,1.05))
def a():
    mats(); rnd.seed(8); k=S('d'); Rm,rm=.0285,.0185; n,m=44,13
    def P(a,b,o=0): r=Rm+math.cos(b)*(rm+o); return Vector((math.cos(a)*r,math.sin(a)*r,.0165+math.sin(b)*(rm*.90+o)))
    k.grid([[P(i/n*T,j/m*T) for j in range(m)] for i in range(n)],cu=True,cv=True); o=jig(k.build(sharp=80),.0011,55,2); paint(o,lambda p,n_,c:mix(hx('#c67c2e'),hx('#f3d49a'),math.exp(-((p.z-.0155)/.0035)**2)*ss(.02,.04,math.hypot(p.x,p.y)))); k=S('ic'); k.m('icing','#f28bab'); G=[]
    for i in range(64):
        a=i/64*T; e0=.10+.16*math.sin(a*7+1)+.10*math.sin(a*3+.5)-.10*math.sin(a*13); e1=math.pi-.05-.10*math.sin(a*5); r=[P(a,e0-.05,-.0008),P(a,e0,.0014)]+[P(a,lerp(e0,e1,q/7),.0024) for q in range(1,7)]+[P(a,e1,.0014),P(a,e1+.05,-.0008)]; G.append(r)
    k.grid(G,cu=True); cs=['#fff6e6','#48b7a8','#f4c22b','#d8362a','#7a5ac8','#f08a2a','#3f8fd8']
    got=[]
    while len(got)<72:
        a,b=U(0,T),U(.45,2.65); p=P(a,b,.0030)
        if any((p-q).length<.0062 for q in got): continue
        got.append(p); nn=(p-P(a,b,-.004)).normalized(); t=nn.cross(Vector((U(-1,1),U(-1,1),U(-1,1)))).normalized()*.0030; k.m('sugar',rnd.choice(cs)); k.pipe([p-t*1.12,p-t*.8,p+t*.8,p+t*1.12],[.0005,.00105,.00105,.0005],5)
    return [join([o,k.build(sharp=60)],'food')]
@food('cinnamon-roll',(-.5,-1.2,1.15))
def a():
    mats(); rnd.seed(3); k=S('c'); N_=92; turns=2.8; pts=[]
    for i in range(N_+1): t=i/N_; a=t*turns*T; r=.0035+.0163*t*turns; pts.append((Vector((math.cos(a)*r,math.sin(a)*r,0)),a,t))
    G=[]; hh=lambda t:.045-.011*t**2
    for p,a,t in pts:
        o=Vector((math.cos(a),math.sin(a),0)); H=hh(t)+.0012*math.sin(a*3); w=.0083*lerp(1,.25,ss(.93,1,t)); G.append([p+o*(u*w)+Z*(v*H) for u,v in ((-.80,0),(-1,.12),(-1.02,.45),(-.98,.78),(-.66,.95),(0,1.0),(.66,.95),(.98,.78),(1.02,.45),(1,.12),(.80,0))])
    k.m('bread','#d79a4c'); k.grid(G,cv=True,cap=(True,True)); o=jig(k.build(sharp=70),.0014,60,5)
    def col(p,nn,c):
        r=math.hypot(p.x,p.y); a=math.atan2(p.y,p.x)%T; q=min(abs(r-(.0035+.0163*(a/T+n))) for n in range(3)); top=ss(.2,.75,nn.z); outer=ss(.040,.0465,r)*ss(.6,.2,nn.z); g=mix(hx('#f0c886'),hx('#b8691f'),ss(.012,.040,p.z)); crease=mix(hx('#5b2a0e'),hx('#c17a30'),top); return mix(crease,g,max(outer,top*.9 if q<.0062 else top*.45))
    paint(o,col); k=S('i'); k.m('icing','#fdf4e2'); tz=lambda r:hh(min(1,r/.049))+.0016
    def ro(a): a=(a%T)/T; return .0035+.0163*(a+(2 if a<=.78 else 1))+.0070   # where the outside of the roll really is, at this angle
    def zz(x,y): r=math.hypot(x,y); R=ro(math.atan2(y,x)); return tz(min(r,.049))+.0006-max(0,r-(R-.0060))**1.2*4.2
    for i in range(7):   # icing drizzled across, each stripe running over the edge
        y=lerp(-.034,.034,i/6); e=[]
        for sx in (-1,1):
            x=.02
            while math.hypot(x,y)<ro(math.atan2(y,sx*x))-.0002: x+=.0005
            e.append(sx*x)
        n=11; pts=[Vector((x,yy,zz(x,yy))) for q in range(n+1) for x in [lerp(e[0],e[1],q/n)] for yy in [y+.0020*math.sin(x*140+i*2.1)+.10*x*(1 if i%2 else -1)]]
        k.pipe(pts,[.0016]+[.0038+.0006*math.sin(i*1.9+q) for q in range(n-1)]+[.0016],8,sub=2,ratio=.62)
    return [join([o,k.build(sharp=75)],'food')]
if __name__=='__main__' and 'r_food2' not in sys.modules: import r_food2; run()
