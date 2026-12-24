from f_park import *
def loft(mat,secs,side=0,n=8,sub=2,name='loft',caps=True,egg=0,obs=None):
    """a smooth closed body through (forward, up, half width, half height) rings; forward is -Y"""
    def cr(a,b,c,d,t): return .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
    m=len(secs); S=[]
    for i in range(m-1):
        q=[secs[max(0,i-1)],secs[i],secs[i+1],secs[min(m-1,i+2)]]
        for s in range(sub): S.append([cr(*(k[j] for k in q),s/sub) for j in range(4)])
    S.append(list(secs[-1])); V_=[];F=[]
    for i,(f,u,w,h) in enumerate(S):
        a,b=S[max(0,i-1)],S[min(len(S)-1,i+1)]; tf,tu=b[0]-a[0],b[1]-a[1]; L=math.hypot(tf,tu) or 1; nf,nu=-tu/L,tf/L
        for k in range(n): c,s=math.cos(k/n*math.tau),math.sin(k/n*math.tau); hh=h*(1+egg*(1 if s<0 else -.35)*abs(s)); V_.append((side+w*c,-(f+nf*hh*s),u+nu*hh*s))
    for i in range(len(S)-1):
        for k in range(n): F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    if caps: F.append(tuple(range(n))[::-1]); F.append(tuple((len(S)-1)*n+k for k in range(n)))
    me=bpy.data.meshes.new(name); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials[mat]); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return o
def horse(coat,mane,sad,trim='h_gold',leather='h_leather',pole='h_brass',ptop=2.6,pbot=-1.05):
    """a carved jumper with tucked front legs, facing -Y, its pole through the saddle"""
    o=[]; L=lambda m,s,**k:o.append(loft(m,s,**k))
    L(coat,[(-.56,.09,.05,.06),(-.50,.09,.13,.155),(-.34,.07,.165,.195),(-.10,.03,.165,.185),(.14,.03,.165,.195),(.32,.09,.145,.20),(.43,.15,.07,.12)],n=10,sub=2)
    L(coat,[(.24,.10,.10,.17),(.37,.28,.085,.155),(.47,.46,.068,.115),(.54,.62,.058,.085),(.575,.70,.03,.04)],n=8)
    L(coat,[(.50,.665,.045,.05),(.57,.655,.066,.088),(.68,.585,.058,.078),(.79,.50,.041,.052),(.87,.435,.041,.047),(.905,.405,.022,.028)],n=8)
    for s in(1,-1):
        k=0 if s>0 else .07
        L(coat,[(.28,-.02,.062,.10),(.42+k,-.12,.050,.066),(.55+k,-.155,.040,.046),(.585+k,-.20,.032,.036),(.53+k,-.33,.025,.028),(.47+k,-.405,.031,.034)],side=s*.095,n=6,sub=1); L('h_hoof',[(.475+k,-.40,.031,.034),(.43+k,-.465,.040,.044)],side=s*.095,n=6,sub=1)
        L(coat,[(-.40,.02,.082,.15),(-.42-k*.4,-.14,.068,.11),(-.44-k,-.25,.046,.066),(-.58-k,-.36,.032,.040),(-.66-k,-.47,.025,.028),(-.72-k,-.52,.031,.033)],side=s*.100,n=6,sub=1); L('h_hoof',[(-.71-k,-.515,.031,.034),(-.775-k,-.555,.040,.044)],side=s*.100,n=6,sub=1)
        e=ball(coat,(0,0,0),(.021,.012,.055),6,4); move(e,T_(s*.040,-.545,.755)@Ry(s*14)@Rx(-12)); o.append(e); o.append(ball('h_eye',(s*.066,-.612,.632),(.013,.021,.018),6,4))
        o.append(tube(leather,[(s*.052,-.80,.475),(s*.10,-.60,.40),(s*.10,-.34,.33),(s*.055,-.13,.31)],.0085,4,1)); o.append(tube(leather,[(s*.054,-.80,.475),(s*.070,-.70,.575),(s*.064,-.555,.70)],.0095,4,1)); o.append(ball(trim,(s*.052,-.805,.475),(.012,.020,.020),6,4))
        o.append(tube(leather,[(s*.165,0,.12),(s*.178,-.005,-.04),(s*.176,-.01,-.14)],.011,4,1)); o.append(O(trim,lambda q:q.lathe([(.026,-.02),(.042,-.02),(.042,.02),(.026,.02),(.026,-.02)],s*.178,-.01,-.18,6,'x')))
        o.append(tube(trim,[(s*.168,-.13,.06),(s*.158,-.27,.045),(s*.115,-.40,.07),(0,-.475,.09)],.013,4,1)); o.append(ball(trim,(s*.150,-.31,.050),(.018,.030,.030),6,4))
    # mane, forelock, tail: locks that lift in the wind
    for i in range(7):
        t=i/6; f=.565-.30*t; u=.745-.42*t; w=.030; l=.115+.05*math.sin(i*1.9); L(mane,[(f+.01,u+.01,.022,.035),(f-.07,u-.005+.02*(i%2),.030,.045),(f-.07-l,u-.075-.03*(i%2),.008,.012)],side=.016*(1 if i%2 else -1),n=5,sub=1)
    L(mane,[(.57,.745,.02,.02),(.635,.70,.024,.022),(.69,.63,.006,.008)],n=5,sub=1)
    L(mane,[(-.545,.17,.035,.035),(-.66,.21,.055,.060),(-.79,.13,.070,.080),(-.88,-.02,.055,.065),(-.93,-.17,.012,.02)],n=6,sub=2)
    # blanket, saddle
    L(sad,[(-.27,.055,.182,.212),(.10,.030,.181,.212)],n=10,sub=1,caps=False)
    for a,b in((-.285,-.262),(.090,.113)): L(trim,[(a,.055 if a<0 else .030,.187,.217),(b,.055 if a<0 else .030,.187,.217)],n=10,sub=1,caps=False)
    L(leather,[(-.215,.270,.075,.025),(-.185,.305,.105,.040),(-.09,.262,.105,.035),(.02,.262,.080,.040),(.065,.305,.032,.030)],n=8,sub=1)
    L(trim,[(-.215,.300,.085,.014),(-.195,.330,.085,.014)],n=6,sub=1)
    o.append(O(pole,lambda q:q.cyl((0,.02,pbot),(0,.02,ptop),.026,seg=7,caps=False)))
    return o
COATS=[('h_ivory','h_mgold','h_red'),('h_grey','h_mwhite','h_teal'),('h_palomino','h_mwhite','h_blue'),('h_black','h_mgold','h_red'),('h_ivory','h_mbrown','h_green'),('h_chestnut','h_mgold','h_teal'),('h_grey','h_mbrown','h_red'),('h_palomino','h_mbrown','h_green')]
def horsemats():
    G=dict(rough=.26,wear=.35,under=(.35,.23,.12),r=.006,tone=.10,scale=12)
    paint('h_ivory',(.84,.75,.58),**G); paint('h_palomino',(.66,.38,.12),**G); paint('h_chestnut',(.26,.075,.025),**G); paint('h_black',(.030,.027,.028),**G); s=M_('h_grey'); d=s.ramp(s.noise(17,1),.50,.62); s.put(s.mix(d,(.34,.36,.40),(.68,.70,.72)),.28,0)
    metal('h_mgold',(.88,.60,.20),.28,.2,30); paint('h_mwhite',(.88,.84,.76),.4,0,scale=30); paint('h_mbrown',(.075,.035,.018),.4,0,scale=30); metal('h_gold',(.90,.63,.24),.22,.15,30); metal('h_brass',(.86,.60,.24),.16,.15,20); plain('h_leather',(.16,.055,.022),.42); plain('h_hoof',(.05,.035,.026),.4); plain('h_eye',(.012,.008,.006),.06)
    for n,c in(('red',(.55,.025,.03)),('teal',(.025,.26,.27)),('blue',(.03,.09,.36)),('green',(.03,.22,.08))): paint('h_'+n,c,.42,0,scale=26)
def deckmat():
    """boards laid like the spokes of a wheel"""
    s=M_('c_deck'); x=s.n('SeparateXYZ',{0:s.pos()}).outputs; an=s.math('ARCTAN2',x[1],x[0]); r=s.n('VectorMath',{0:s.pos((1,1,0))},operation='LENGTH').outputs['Value']; k=s.math('MULTIPLY',an,72/math.tau); f=s.math('FRACT',k); i=s.math('FLOOR',k); d=s.math('ABSOLUTE',s.math('SUBTRACT',f,.5)); gap=s.ramp(s.math('MULTIPLY',s.math('SUBTRACT',.5,d),r),.02,.06); tone=s.n('TexWhiteNoise',{1:i},noise_dimensions='1D').outputs[0]
    g=s.noise(1,5,s.n('CombineXYZ',{0:s.math('MULTIPLY',r,2.2),1:s.math('MULTIPLY',f,9),2:s.math('MULTIPLY',i,3.7)}).outputs[0],.65); c=s.mix(s.ramp(g,.33,.68),(.13,.055,.025),(.36,.185,.085)); c=s.mix(1,c,s.ramp(tone,0,1,.78,1.18),'MULTIPLY'); c=s.mix(1,c,s.ramp(gap,0,1,.22,1),'MULTIPLY'); return s.put(c,s.ramp(g,.3,.7,.42,.30),0)
def carousel(id):
    """the Constellation Carousel at real size: carved horses, a striped top, painted boards and bulbs"""
    horsemats(); R_=PAINT; RED=paint('c_red',(.50,.035,.035),.36,.35,(.45,.32,.2),.01,.1,4,dirt=.12); CRM=paint('c_cream',(.84,.70,.45),.40,.35,(.45,.32,.2),.01,.1,4,dirt=.12); TEA=paint('c_teal',(.03,.22,.24),.38,.35,(.45,.32,.2),.01,.1,4); GO=metal('c_gold',(.88,.60,.22),.26,.25,10,dark=.10); MIR=metal('c_mirror',(.80,.84,.86),.06,.05,4); DK=deckmat(); DRK=paint('c_dark',(.05,.05,.055),.45,.2,(.3,.3,.3),.01,.1,4,metal=.4)
    clo=lambda n,c:(lambda s:s.put(s.mix(1,c,s.ramp(s.noise(3,5),.3,.7,.86,1.08),'MULTIPLY'),.85,0))(M_(n)); clo('c_clred',(.56,.045,.04)); clo('c_clcream',(.86,.74,.52)); glow('c_bulb',(1,.80,.45),1); image('sign_car',TMP+'/sg_carousel.png',.42); C_=M_('c_conc'); t=C_.pic(RT+'concrete.webp',.33); C_.put(C_.mix(1,t,(2,1.88,1.68),'MULTIPLY'),.88,0)
    base=[O('c_conc',lambda k:k.lathe([(0,0),(4.42,0),(4.42,.19),(4.39,.22),(4.12,.22),(4.12,.20),(0,.20)],seg=48)),O(GO,lambda k:k.lathe([(4.10,.22),(4.15,.24),(4.15,.28),(4.10,.29)],seg=48))]; base=join(base,'base')
    o=[]; A=lambda i,n:i/n*math.tau; P=lambda r,a,z:Vector((r*math.cos(a),r*math.sin(a),z))
    o.append(O(DK,lambda k:k.lathe([(0,.43),(3.96,.43)],seg=36))); o.append(O(RED,lambda k:k.lathe([(3.96,.43),(4.03,.43),(4.05,.41),(4.05,.27),(4.0,.25)],seg=48))); o.append(O(GO,lambda k:(k.lathe([(3.94,.432),(3.955,.448),(4.03,.448),(4.052,.43)],seg=48),k.lathe([(4.052,.335),(4.066,.342),(4.052,.350)],seg=48))))
    # the middle: mirrors and painted panels
    N=10
    def drum(k):
        for i in range(N):
            a,b=A(i-.5,N),A(i+.5,N); k.set(mat=TEA if i%2 else RED); k.poly([P(.90,a,.43),P(.90,b,.43),P(.90,b,3.72),P(.90,a,3.72)],away=(0,0,2)); m=A(i,N); t=Vector((-math.sin(m),math.cos(m),0)); n=Vector((math.cos(m),math.sin(m),0)); c=n*(.90*math.cos(math.pi/N)+.004)
            for w,z0,z1,mt,off in((.215,1.12,2.92,GO,.010),(.180,1.155,2.885,MIR,.016)): k.set(mat=mt); k.poly([c+n*off-t*w+Vector((0,0,z0)),c+n*off+t*w+Vector((0,0,z0)),c+n*off+t*w+Vector((0,0,z1-.18)),c+n*off+t*w*.6+Vector((0,0,z1-.04)),c+n*off+Vector((0,0,z1)),c+n*off-t*w*.6+Vector((0,0,z1-.04)),c+n*off-t*w+Vector((0,0,z1-.18))],away=(0,0,2))
    o.append(O(TEA,drum,smooth=0)); o.append(O(GO,lambda k:(k.lathe([(.90,.43),(.99,.43),(.99,.56),(.94,.62),(.90,.64)],seg=N),k.lathe([(.90,3.10),(.94,3.12),(1.04,3.22),(1.04,3.30),(.92,3.34)],seg=N))))
    # sweeps, canopy, boards
    o.append(O(DRK,lambda k:[k.beam(P(.8,A(i+.5,16),3.80),P(4.36,A(i+.5,16),3.98),.06,.09,caps=False) for i in range(16)]))
    prof=[(4.40,4.38),(3.1,4.66),(1.55,5.28),(.34,6.02)]; M=32
    for mt,odd in(('c_clred',0),('c_clcream',1)):
        def top(k):
            for i in range(odd,M,2):
                for (r0,z0),(r1,z1) in zip(prof,prof[1:]): k.poly([P(r0,A(i,M),z0),P(r0,A(i+1,M),z0),P(r1,A(i+1,M),z1),P(r1,A(i,M),z1)],away=(0,0,2))
        o.append(O(mt,top,smooth=30))
        def val(k):
            for i in range(odd,M,2):
                q=[P(4.44,A(i+t,M),3.90-.24*math.sin(t*math.pi)**.7) for t in(0,.12,.3,.5,.7,.88,1)]; k.poly(q,away=(0,0,3.8))
        o.append(O(mt,val,smooth=0))
    o.append(O(GO,lambda k:(k.lathe([(.36,5.98),(.40,6.02),(.30,6.12),(.12,6.20),(.07,6.34),(.15,6.44),(.17,6.54),(.10,6.66),(.03,6.72),(.02,6.95),(0,6.97)],seg=12),k.lathe([(4.46,3.86),(4.50,3.88),(4.50,3.93),(4.46,3.95)],seg=32),k.lathe([(4.55,4.40),(4.60,4.42),(4.60,4.47),(4.50,4.50)],seg=32))))
    k=K('boards'); k.set(mat='sign_car'); n=16
    for i in range(n):
        a,b=A(i-.5,n),A(i+.5,n); j=0 if i%4==1 else 1+(i%3); v0,v1=1-(j+1)/4+.002,1-j/4-.002; k.poly([P(4.47,a,3.93),P(4.47,b,3.93),P(4.57,b,4.42),P(4.57,a,4.42)],uv=[(.004,v0),(.996,v0),(.996,v1),(.004,v1)],away=(0,0,4.0))
    o.append(k.build(smooth=False)); o.append(O(GO,lambda k:[k.beam(P(4.475,A(i+.5,n),3.92),P(4.585,A(i+.5,n),4.44),.075,.05,caps=False) for i in range(n)]))
    def bulbs(k):
        for r,z,m,ph in((4.63,4.445,48,0),(1.06,3.26,20,0),(3.9,3.90,16,.5),(3.1,3.86,16,.5),(2.2,3.80,16,.5)):
            for i in range(m):
                c=P(r,A(i+ph,m),z); s=.034; X=[c+Vector(q)*s for q in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1.2),(0,0,-1.2))]
                for q in range(4): k.poly([X[q],X[(q+1)%4],X[4]],away=c); k.poly([X[q],X[(q+1)%4],X[5]],away=c)
    o.append(O('c_bulb',bulbs)); turn=join(o,'turning')
    # four carved horses, each used three times; they hang on the turning part, every other one high
    zb=1.40; U=[]
    for i,(c,m,s_) in enumerate((('h_ivory','h_mgold','h_red'),('h_palomino','h_mwhite','h_blue'),('h_black','h_mgold','h_teal'),('h_chestnut','h_mwhite','h_green'))):
        h=join(horse(c,m,s_,ptop=3.95-zb,pbot=.30-zb),'horse_%d'%(i+1)); n=tris(h); act(h); d=h.modifiers.new('d','DECIMATE'); d.ratio=min(1,1500/n); bpy.ops.object.modifier_apply(modifier='d'); a=A(i,8); h.data.transform(Rz(math.degrees(a)+180)); h.location=P(3.22,a,zb); U.append(h)
    print('NOTE parts',n,[(q.name,tris(q)) for q in(base,turn,*U)])
    def hang(out):
        N_={q.name:q for q in out}; t=N_['turning']; z0=N_['horse_1'].location.z
        for i in range(12):
            u=i%4; r,a=(3.22,A(i,8)) if i<8 else (1.98,A(i-8+.5,4)+.10); src=N_['horse_%d'%(u+1)]
            if i<4: q=src
            else: q=src.copy(); bpy.context.scene.collection.objects.link(q); q.name='horse_%d'%(i+1); out.append(q); q.rotation_euler=(0,0,a-A(u,8))
            q.location=P(r,a,z0+(.17 if i%2 else -.10)); bpy.context.view_layer.update(); w=q.matrix_world.copy(); q.parent=t; q.matrix_parent_inverse=Matrix.Identity(4); q.matrix_world=w
        bpy.context.view_layer.update(); return out
    finish(id,[base,turn,*U],size=2048,shelf=1024,q=52,oq=42,parts=True,view=(-.95,-1.5,.30),ao_dist=.5,ao=.5,boost={'h_':1.45,'h_eye':2,'sign':1.9,'c_deck':.8},cs=6,after=hang)
def gondola(col,a):
    """an open tub with a bench, a rail and a little roof; origin at its hanging pin"""
    o=[O(col,lambda k:k.lathe([(0,-1.16),(.40,-1.16),(.50,-1.05),(.55,-.72),(.51,-.70),(.47,-.98),(0,-.98)],seg=14)),O('w_brass',lambda k:(k.lathe([(.55,-.735),(.575,-.72),(.565,-.69),(.53,-.70)],seg=14),k.lathe([(.43,-.42),(.46,-.42),(.46,-.39),(.43,-.39),(.43,-.42)],seg=12),*[k.cyl((.445*math.cos(q),.445*math.sin(q),-.71),(.445*math.cos(q),.445*math.sin(q),.02),.016,seg=5,caps=False) for q in(math.pi/4,3*math.pi/4,5*math.pi/4,7*math.pi/4)])),O('w_paintCream',lambda k:(k.lathe([(.515,-1.0),(.545,-.86),(.535,-.85),(.50,-1.0)],seg=14),k.lathe([(.62,-.01),(.64,.01),(.60,.05)],seg=14))),O(col,lambda k:k.lathe([(.62,.0),(.35,.17),(.05,.27),(0,.27)],seg=14)),O('g_seat',lambda k:(k.box(0,.27,-.80,.72,.22,.05),k.box(0,-.27,-.80,.72,.22,.05))),O('w_steelDark',lambda k:(k.cyl((0,-.36,0.02),(0,.36,.02),.035,seg=6),k.lathe([(.05,.25),(.05,.30),(0,.34)],seg=6)))]
    return o
def wheel(id):
    """the Aurora Sky Wheel: the frame, rims and spokes from the game; rounder gondolas; lights round the rim"""
    B=park('createSkyWheel'); wood('g_seat',(1,.75,.5),1.4,.5,gain=1.5); glow('w_lamp',(1,.78,.42),1)
    for q in list(B):
        if '/gondola' in q.name: B.remove(q); bpy.data.objects.remove(q)
    board(B,'sign decal',.4); C_=Vector((0,0,5.45)); parts=[]; R=4.55
    for i in range(8):
        a=i/8*math.tau; g=join(gondola(('w_paintRed','w_paintYellow','w_paintTeal','w_paintCream')[i%4],a),'gondola_%d'%(i+1)); p=C_+Vector((R*math.cos(a),0,R*math.sin(a))); g.location=p; parts.append(g)
    def lights(k):
        for i in range(48):
            for y in(.42,-.42):
                a=(i+.5)/48*math.tau; c=C_+Vector((4.70*math.cos(a),y,4.70*math.sin(a))); s=.045; X=[c+Vector(q)*s for q in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1),(0,0,-1))]
                for q in range(4): k.poly([X[q],X[(q+1)%4],X[4]],away=c); k.poly([X[q],X[(q+1)%4],X[5]],away=c)
    k=K('lt'); k.set(mat='w_lamp'); lights(k); B.append(k.build()); B[-1].name='rotating observation wheel/lights'
    # pins between the two rims
    B.append(O('w_steelDark',lambda k:[k.cyl(C_+Vector((R*math.cos(q/8*math.tau),-.42,R*math.sin(q/8*math.tau))),C_+Vector((R*math.cos(q/8*math.tau),.42,R*math.sin(q/8*math.tau))),.045,seg=6) for q in range(8)])); B[-1].name='rotating observation wheel/pins'
    ro=[q for q in B if q.name.startswith('rotating')]; re_=[q for q in B if q not in ro]; w=group(ro,lambda n:1,'wheel',C_)
    # the deeper gondolas would sweep through the deck: the hub goes up 60 cm and the legs and braces grow with it, so the deck lies on the ground and the lowest car passes 7 cm over it
    UP=.60; bpy.context.view_layer.update()
    for q in re_:
        P=np.array([tuple(<email>) for v in q.data.vertices])
        if P[:,2].max()>1.3 and P[:,1].min()>-2.3 and P[:,1].max()<2.3:
            mi=q.matrix_world.inverted()
            for v,p in zip(q.data.vertices,P):
                if p[2]>.54: v.co=mi@Vector((p[0],p[1],.54+(p[2]-.54)*(5.45+UP-.54)/(5.45-.54)))
            print('NOTE raised',q.name,np.round(P.min(0),2),np.round(P.max(0),2))
    for p in(w,*parts): p.location.z+=UP
    st=join(re_,'base'); bpy.context.view_layer.update(); print('NOTE',tris(w),tris(st),[tris(p) for p in parts][:2]); finish(id,[st,w,*parts],size=2048,shelf=1024,q=58,parts=True,view=(-.8,-1.5,.35),ao_dist=.4,ao=.5,boost=BO,cs=6)
from f_park1 import board
if __name__=='__main__': run({'parkworks-carousel':carousel,'parkworks-sky-wheel':wheel})
