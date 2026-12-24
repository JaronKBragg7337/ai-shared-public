import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; import random
# ---- Ashgrove: inside the houses, the church, the school and the shops
WAL=(.36,.20,.10); OAK=(.52,.33,.16)
def mats():
    for a in 'xyz': wood('wal_'+a,WAL,.5,a,.42); wood('oak_'+a,OAK,.55,a,.45)
    metal('steel',(.60,.61,.63),.30,.15,'x'); metal('chrome',(.78,.78,.80),.14,.08); metal('brass',(.70,.48,.18),.28,.25); metal('nick',(.52,.50,.47),.35,.2); plain('blk',(.018,.018,.02),.45); plain('wht',(.80,.79,.76),.35,0,.04); plain('porc',(.86,.86,.84),.08,0,.03); glassy('dglass',(.03,.035,.04),.05); terrazzo('counter')
def knob(k,x,y,z,r=.014): k.tex('brass'); k.lathe([(.006,0),(.006,-.014),(r,-.02),(r,-.028),(r*.6,-.033),(0,-.034)],x,y,z,12,'y')
def pull(k,x,y,z,w=.11,m='nick'): k.tex(m); [k.cyl((x+s*w*.42,y,z),(x+s*w*.42,y-.025,z),.005,seg=6) for s in (-1,1)]; k.cyl((x-w/2,y-.027,z),(x+w/2,y-.027,z),.0065,seg=8)
def front(k,x,y,z,w,h,m='wal_x',rail=.055,inn=None,t=.02):
    """a framed door or drawer front, face at y"""
    k.tex(m); k.box(x,y+t/2,z,w,t,h,b=.003)
    if h>.18: a=m[:-1]; k.tex(a+'z'); [k.box(x+s*(w/2-rail/2),y-.006,z,rail,.014,h,b=.004) for s in (-1,1)]; k.tex(a+'x'); [k.box(x,y-.006,z+q,w-2*rail,.014,rail,b=.004) for q in (0,h-rail)]
def bed(id):
    mats(); k=K('bed'); W,L=1.66,2.12; hb=L/2-.03; r=random.Random(4)   # foot faces -Y
    k.tex('wal_z'); [k.box(s*(W/2-.02),hb,0,.09,.075,1.12,b=.012) for s in (-1,1)]; [k.lathe([(.05,0),(.055,.012),(.03,.03),(.042,.06),(.03,.09),(0,.10)],s*(W/2-.02),hb,1.12,14) for s in (-1,1)]
    for i in range(9): k.box(-W/2+.11+i*(W-.22)/8,hb,.42,.165,.03,.56,b=.006)
    k.tex('wal_x'); k.box(0,hb,.96,W-.08,.05,.13,b=.014); k.box(0,hb,.36,W-.08,.05,.10,b=.01); k.box(0,hb,1.085,W-.02,.085,.03,b=.01)
    k.tex('wal_z'); [k.box(s*(W/2-.02),-L/2+.03,0,.09,.075,.56,b=.012) for s in (-1,1)]; k.tex('wal_x'); k.box(0,-L/2+.03,.16,W-.08,.045,.32,b=.01); k.box(0,-L/2+.03,.48,W-.02,.07,.03,b=.01); k.tex('wal_y'); [k.box(s*(W/2-.03),0,.18,.035,L-.1,.17,b=.008) for s in (-1,1)]
    o=[k.build()]; o.append(rbox('matt','sheet',0,.02,.34,W-.10,L-.16,.24,.06,3,.012))
    # quilt: drops over both sides, folded back at the head
    w=W-.04; y0,y1=-L/2+.09,.44; H=.60
    def q(u,v,lift=0,col=0):
        y=y0+(y1-y0)*v; s=(u-.5)*2; tw=w/2; dr=.27; tot=tw+dr; d=abs(s)*tot; rr=.07
        if d<tw-rr: x,z=d,H
        elif d<tw-rr+rr*1.57: a=(d-tw+rr)/rr; x,z=tw-rr+rr*math.sin(a),H-rr+rr*math.cos(a)
        else: x,z=tw+.012*math.sin(y*21+s),H-rr-(d-(tw-rr+rr*1.57))
        n=.012*nz(x*3.2*(1 if s>0 else -1)+9,y*3.2,1)+.007*nz(x*8,y*8,s); sq=.010*abs(math.sin(d/.155*math.pi/2*1)*math.sin((y-y0)/.155*math.pi/2))**.5; e=.045*max(0,1-(y-y0)/.09)**2
        return Vector((math.copysign(x+(n+sq if d>tw else 0),s),y,z+(n+sq if d<=tw else 0)-e+lift))
    o.append(grid('quilt',q,46,30,'quilt')); o.append(grid('fold',lambda u,v:(lambda p:Vector((p.x*1.004,p.y,p.z+.022*math.sin(math.pi*min(1,v*1.0))**.5+.004)))(q(u,.82+.20*v)),46,6,'sheetf'))
    for s in (-1,1): o+=soft('p%d'%s,'pil',s*.39,.72,.68,.70,.46,.19,rx=24,seed=s*3,rz=s*2); 
    o+=soft('p3','thr',.02,.56,.70,.44,.42,.16,rx=38,seed=8,rz=4)
    thr=grid('throw',lambda u,v:(lambda p:Vector((p.x*1.012,p.y,p.z+.012)))(q(u,.04+.24*v)),46,8,'thr'); o.append(thr)
    cloth('sheet',(.80,.78,.73),700); cloth('sheetf',(.84,.82,.77),700); cloth('pil',(.86,.84,.79),700); cloth('thr',(.50,.20,.07),300); n=N(M_('quilt')); x=n.t.nodes.new('ShaderNodeSeparateXYZ'); n.t.links.new(n.pos(),x.inputs[0]); 
    ck=n.t.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value=1/.155; n.t.links.new(n.pos(),ck.inputs[0]); c=n.mix((.115,.17,.20),(.20,.27,.29),ck.outputs[1]); c=n.mix(c,n.ramp(n.noise(n.pos(),500,2),(.35,.85),(.65,1.1)),1,'MULTIPLY'); n.bs('Base Color',c); n.bs('Roughness',.95)
    finish(id,o,size=1024,shelf=512,view=(-1.1,-1.4,.85))
def night(id):
    mats(); k=K('n'); W,D,H=.46,.42,.56; k.tex('wal_z'); [k.beam((sx*(W/2-.03),sy*(D/2-.03),0),(sx*(W/2-.035),sy*(D/2-.035),.17),.03,.03) for sx in (-1,1) for sy in (-1,1)]; [k.box(s*(W/2-.011),0,.16,.022,D,H-.18,b=.003) for s in (-1,1)]; k.box(0,D/2-.01,.16,W-.04,.012,H-.18); k.tex('wal_x'); k.box(0,0,H-.025,W+.03,D+.03,.028,b=.008); k.box(0,0,.16,W-.04,D-.02,.02); k.box(0,0,.355,W-.04,D-.02,.016)
    front(k,0,-D/2+.002,.375,W-.05,.152); knob(k,0,-D/2-.004,.45); r=random.Random(5); 
    for i,(w,d,h) in enumerate(((.22,.16,.03),(.20,.15,.024),(.17,.13,.02))): c=BK[i*3]; k.set(c,.6); k.box(-.05+i*.012,-.03,.18+[0,.03,.054][i],w,d,h,b=.002)
    # lamp: turned brass and a linen shade, lit
    k.tex('brass'); k.lathe([(0,0),(.075,0),(.078,.012),(.06,.022),(.022,.035),(.016,.06),(.034,.10),(.044,.145),(.030,.19),(.014,.215),(.010,.33)],0,.02,H+.003,24); k.tex('shade'); k.lathe([(.155,.24),(.105,.45)],0,.02,H,28); k.lathe([(.103,.45),(.153,.24)],0,.02,H,28); k.tex('brass'); k.lathe([(.156,.236),(.158,.242),(.156,.248)],0,.02,H,28); k.lathe([(.106,.446),(.108,.452),(.104,.455)],0,.02,H,28); k.lathe([(0,.49),(.008,.485),(.006,.45)],0,.02,H,10)
    n=N(M_('shade')); n.bs('Base Color',(.85,.74,.55)); n.bs('Emission Color',n.mix((1,.62,.30),(1,.82,.55),n.noise(n.pos((2,2,40)),6,2))); n.b.inputs['Emission Strength'].default_value=.62; n.bs('Roughness',.9); finish(id,[k.build()],size=512,shelf=384)
def dresser(id):
    mats(); k=K('d'); W,D,H=.98,.48,1.16; k.tex('wal_z'); [k.box(sx*(W/2-.03),sy*(D/2-.03),0,.055,.055,H-.03,b=.006) for sx in (-1,1) for sy in (-1,1)]; [k.box(s*(W/2-.03),0,.09,.02,D-.08,H-.12) for s in (-1,1)]; k.box(0,D/2-.02,.09,W-.08,.012,H-.12); k.tex('wal_x'); k.box(0,0,H-.03,W+.04,D+.04,.034,b=.01); k.box(0,-D/2+.02,.07,W-.10,.02,.05,b=.004); z=.13
    for i,h in enumerate((.30,.27,.24,.17)):
        if i<3: front(k,0,-D/2+.012,z,W-.12,h-.012); [knob(k,s*.24,-D/2+.004,z+h/2-.006,.017) for s in (-1,1)]
        else: [front(k,s*.217,-D/2+.012,z,.424,h-.012,rail=.03) for s in (-1,1)]; [knob(k,s*.217,-D/2+.004,z+h/2-.006,.015) for s in (-1,1)]
        z+=h
    # a mirror tray, a little plant and a framed picture on top
    k.set((.55,.20,.09),.8); k.lathe([(0,0),(.045,0),(.058,.085),(.063,.085),(.063,.098),(.052,.098),(.048,.08),(0,.08)],.33,.02,H+.004,16); r=random.Random(2); k.set((.10,.22,.07),.7)
    for i in range(22):
        a=r.uniform(0,6.28); l=r.uniform(.08,.15); e=r.uniform(.5,1.2); p=Vector((.33,.02,H+.085)); d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))); s=d.cross(Vector((0,0,1))).normalized()*.02; m=p+d*l*.55; t=p+d*l-Vector((0,0,.02)); [k.poly([p,m+s*q,t,m-s*q],toward=m+Vector((0,0,q))) for q in (1,-1)]
    k.tex('wal_x'); 
    with k.at(-.28,.10,H+.004,rx=-10): k.box(0,0,0,.20,.014,.26,b=.004)
    o=k.build(); f=words('frame','',200,260,(214,205,186),extra="d.rectangle((16,16,w-17,h-17),fill=(120,160,190)); d.polygon([(16,190),(80,110),(130,170),(160,130),(w-17,190),(w-17,h-17),(16,h-17)],fill=(66,96,70)); d.ellipse((130,40,160,70),fill=(250,226,150))"); p=plane('pp',pic('pp',f,.3),0,0,0,.17,.23); p.matrix_world=Matrix.Translation((-.28,.10,H+.004))@Matrix.Rotation(math.radians(-10),4,'X')@Matrix.Translation((0,-.0085,.13)); finish(id,[o,p],size=1024,shelf=512)
def sofa(col,col2,legs='wal_z',pil=(.52,.24,.08)):
    def g(id):
        mats(); W,D=2.20,.92; o=[rbox('base','fab',0,.02,.15,W-.10,D-.10,.20,.035,2)]; ar=.17
        for s in (-1,1): o.append(rbox('arm%d'%s,'fab',s*(W/2-ar/2),0,.13,ar,D-.02,.50,.055,3,.010))
        o.append(rbox('back','fab',0,D/2-.10,.13,W-2*ar+.02,.18,.70,.06,3,.008)); cw=(W-2*ar)/3
        for i in range(3): x=-W/2+ar+cw*(i+.5); o.append(rbox('s%d'%i,'fab',x,-.055,.33,cw-.008,D-.25,.155,.05,3,.016)); o.append(rbox('b%d'%i,'fab',x,D/2-.27,.46,cw-.012,.19,.42,.075,3,.026,rx=-9))
        o+=soft('p1','pilw',-W/2+ar+.24,-.02,.66,.46,.44,.17,rx=62,rz=18,seed=2); o+=soft('p2','pilw2',W/2-ar-.23,-.02,.66,.44,.42,.16,rx=62,rz=-16,seed=5)
        k=K('leg'); k.tex(legs); [k.cyl((sx*(W/2-.10),sy*(D/2-.10),.16),(sx*(W/2-.085),sy*(D/2-.085),0),.026,.016,10) for sx in (-1,1) for sy in (-1,1)]; o.append(k.build())
        cloth('fab',col,460,mott=.14); cloth('pilw',pil,380); cloth('pilw2',col2,380,stripe=((.78,.72,.60),'x',.055,.35)); finish(id,o,size=1024,shelf=512,view=(-.8,-1.5,.65))
    return g
def cabs(k,x0,x1,y,n,h=.86,d=.60,m='cabm'):
    """base cabinets between x0 and x1, front at y"""
    w=(x1-x0)/n; k.tex(m); k.box((x0+x1)/2,y+d/2,.10,x1-x0,d,h-.10); k.tex('blk'); k.box((x0+x1)/2,y+d/2+.03,0,x1-x0-.01,d-.07,.10)
    for i in range(n):
        x=x0+w*(i+.5); shaker(k,x,y,.115,w-.006,h-.10-.165); shaker(k,x,y,h-.155,w-.006,.145,.0); pull(k,x,y-.018,h-.082,.12,'brass'); pull(k,x+(w/2-.06)*(1 if i%2==0 else -1)*1,y-.018,.62,.09,'brass') if False else knob(k,x+(w/2-.045)*(1 if i%2==0 else -1),y-.012,h-.22,.013)
def shaker(k,x,y,z,w,h,rail=.06,m='cabm'):
    k.tex(m); k.box(x,y-.007,z,w,.014,h,b=.002)
    if rail: [k.box(x+s*(w/2-rail/2),y-.017,z,rail,.008,h,b=.002) for s in (-1,1)]; [k.box(x,y-.017,z+q,w-2*rail,.008,rail,b=.002) for q in (0,h-rail)]
def rangep(k,x,y,d=.62):
    k.tex('steel'); k.box(x,y+d/2,.09,.755,d,.815,b=.006); k.tex('blk'); k.box(x,y+d/2+.03,0,.70,d-.08,.10); k.tex('steel'); k.box(x,y-.012,.24,.74,.026,.50,b=.006); k.tex('dglass'); k.box(x,y-.028,.33,.56,.008,.26,b=.003); k.tex('chrome'); [k.cyl((x+s*.30,y-.02,.69),(x+s*.30,y-.065,.69),.010,seg=8) for s in (-1,1)]; k.cyl((x-.345,y-.065,.69),(x+.345,y-.065,.69),.013,seg=12); k.tex('steel'); k.box(x,y-.010,.105,.74,.02,.125,b=.006); k.box(x,y-.014,.755,.755,.05,.13,b=.012)
    for i in range(5): k.tex('blk'); k.lathe([(.024,0),(.022,-.024),(.017,-.028),(0,-.028)],x-.28+i*.14,y-.038,.82,16,'y'); k.tex('chrome'); k.box(x-.28+i*.14,y-.068,.826,.004,.003,.016)
    k.tex('blk'); k.box(x,y+d/2,.90,.735,d-.03,.012,b=.004)
    for sx in (-1,1):
        for sy in (-1,1):
            cx,cy=x+sx*.18,y+d/2+sy*.145; k.tex('nick'); k.lathe([(.055,0),(.055,.012),(.03,.016),(0,.016)],cx,cy,.912,16); k.tex('iron2'); [k.box(cx+math.cos(a)*.07,cy+math.sin(a)*.07,.932,.012 if abs(math.cos(a))<.5 else .13,.012 if abs(math.sin(a))<.5 else .13,.010) for a in (0,math.pi/2,math.pi,-math.pi/2)]
        k.tex('iron2'); [k.box(x+sx*.18,y+d/2+q*.27,.916,.33,.012,.026) for q in (-1,1)]; [k.box(x+sx*.18+q*.165,y+d/2,.916,.012,.55,.026) for q in (-1,1)]
def kmats(cab=(.13,.22,.19)): mats(); paint('cabm',cab,.42,(.36,.24,.13),.35,0,.08,0); plain('iron2',(.022,.022,.023),.75); plain('kett',(.45,.06,.03),.18,0,.05)
def tap(k,x,y,z):
    k.tex('brass'); k.lathe([(.028,0),(.028,.01),(.016,.02),(.014,.10)],x,y,z,14); k.tube([(x,y,z+.09)]+[(x,y-.10+.10*math.cos(a),z+.24+.10*math.sin(a)) for a in [i/8*math.pi for i in range(9)]]+[(x,y-.20,z+.17)],.0105,8); [(k.lathe([(.018,0),(.018,.01),(.011,.02),(.011,.045)],x+s*.10,y,z,12),k.cyl((x+s*.10-.035,y,z+.05),(x+s*.10+.035,y,z+.05),.006,seg=6)) for s in (-1,1)]
def kitchen(id):
    kmats(); k=K('kit'); X=-1.95; Y=-.32; d=.62; top=.90
    # left to right: cabinets with sink 1.5, range .76, cabinet .6, fridge .9
    a,b=X,X+1.52; c=b+.77; e=c+.62; cabs(k,a,b,Y,3); cabs(k,c,e,Y,1); rangep(k,(b+c)/2,Y); 
    k.tex('counter'); sx0,sx1=a+.48,a+1.04; sy0,sy1=Y+.13,Y+.49   # worktop with a hole for the sink
    k.box((a-.012+sx0)/2,Y+d/2-.012,.865,sx0-a+.012,d+.024,.036,b=.006); k.box((sx1+b)/2,Y+d/2-.012,.865,b-sx1,d+.024,.036,b=.006); k.box((sx0+sx1)/2,(Y-.024+sy0)/2,.865,sx1-sx0,sy0-Y+.024,.036); k.box((sx0+sx1)/2,(sy1+Y+d)/2,.865,sx1-sx0,Y+d-sy1,.036); k.box((c+e)/2,Y+d/2-.012,.865,e-c,d+.024,.036,b=.006)
    k.tex('steel'); xm,ym=(sx0+sx1)/2,(sy0+sy1)/2; w,h=sx1-sx0,sy1-sy0
    for p,q in (((sx0,sy0),(sx1,sy0)),((sx1,sy0),(sx1,sy1)),((sx1,sy1),(sx0,sy1)),((sx0,sy1),(sx0,sy0))): k.poly([(*p,.905),(*q,.905),(q[0]+(xm-q[0])*.08,q[1]+(ym-q[1])*.08,.72),(p[0]+(xm-p[0])*.08,p[1]+(ym-p[1])*.08,.72)],toward=(xm,ym,.85))
    k.poly([(sx0+w*.04,sy0+h*.04,.72),(sx1-w*.04,sy0+h*.04,.72),(sx1-w*.04,sy1-h*.04,.72),(sx0+w*.04,sy1-h*.04,.72)],toward=(xm,ym,3)); [k.box(xm,q,.898,w+.03,.018,.01) for q in (sy0-.004,sy1+.004)]; [k.box(q,ym,.898,.018,h+.03,.01) for q in (sx0-.004,sx1+.004)]; k.tex('nick'); k.lathe([(.032,0),(.024,.004),(0,.004)],xm,ym,.721,14); tap(k,xm,sy1+.05,.902)
    # tiled wall
    yw=Y+d; H=2.24; k.tex('tile'); k.box((a+e)/2,yw+.012,.90,e-a,.024,.56); k.tex('wall'); k.box((a+e)/2+.46,yw+.045,0,e-a+.94,.04,H)
    # upper cabinets, hood
    for x0,x1,n in ((a,b,3),(c,e,1)):
        k.tex('cabm'); k.box((x0+x1)/2,yw-.17,1.46,x1-x0,.34,.72); w=(x1-x0)/n
        for i in range(n): shaker(k,x0+w*(i+.5),yw-.34,1.463,w-.006,.714); knob(k,x0+w*(i+.5)+(w/2-.04)*(1 if i%2==0 else -1),yw-.352,1.52,.013)
        k.box((x0+x1)/2,yw-.185,2.18,x1-x0+.02,.385,.05,b=.012)
    k.tex('steel'); x=(b+c)/2; 
    with k.at(x,0,0): 
        zz=1.62; k.box(0,yw-.24,zz,.75,.48,.05,b=.006); P=[((-.375,yw-.48),(.375,yw-.48),(.375,yw),(-.375,yw)),((-.14,yw-.27),(.14,yw-.27),(.14,yw),(-.14,yw))]
        for i in range(4): p,q=P[0][i],P[0][(i+1)%4]; r_,s_=P[1][(i+1)%4],P[1][i]; k.poly([(*p,zz+.05),(*q,zz+.05),(*r_,zz+.30),(*s_,zz+.30)],away=(0,yw-.2,zz))
        k.box(0,yw-.135,zz+.30,.28,.27,H-zz-.30)
    k.tex('lampk'); k.box(x,yw-.24,1.612,.3,.05,.012)
    # fridge at the end
    fridgep(k,e+.03+.44,Y-.02,.88,1.82,.70)
    # life: kettle, board, jars, bowl of lemons, towel
    k.tex('kett'); k.lathe([(0,0),(.085,0),(.10,.02),(.095,.08),(.06,.13),(.03,.14),(.03,.15),(0,.155)],x+.18,Y+d/2+.145,.944,24); k.tex('blk'); k.lathe([(.012,0),(.012,.02),(0,.026)],x+.18,Y+d/2+.145,1.097,10); k.tube([(x+.18-.07,Y+d/2+.145,1.05)]+[(x+.18-.075*math.cos(t),Y+d/2+.145,1.08+.10*math.sin(t)) for t in (.3,.9,1.57,2.2,2.8)]+[(x+.18+.07,Y+d/2+.145,1.05)],.008,6); k.tex('kett'); k.cyl((x+.10,Y+d/2+.145,1.0),(x+.04,Y+d/2+.145,1.065),.018,.010,10)
    k.tex('oak_z'); 
    with k.at(a+.16,yw-.05,.902,rx=-9): k.box(0,0,0,.24,.022,.36,b=.008)
    for i,(h,c_) in enumerate(((.20,(.60,.50,.34)),(.16,(.36,.22,.10)),(.13,(.70,.62,.46)))): X_=c+.12+i*.13; k.set(c_,.5); k.lathe([(0,0),(.045,0),(.048,.01),(.048,h-.03),(.04,h-.01)],X_,yw-.12,.902,16); k.tex('oak_x'); k.lathe([(.047,h-.012),(.047,h+.012),(0,h+.014)],X_,yw-.12,.902,16)
    k.set((.32,.42,.46),.3); k.lathe([(0,0),(.05,0),(.055,.01),(.12,.07),(.125,.075),(.115,.075),(.05,.018),(0,.018)],a+1.30,Y+.30,.902,24); k.set((.80,.55,.04),.5); [k.lathe([(0,-.03),(.02,-.022),(.028,0),(.02,.022),(0,.032)],a+1.30+p,Y+.30+q,.902+z,10,'x') for p,q,z in ((-.04,.02,.05),(.035,.03,.055),(0,-.04,.055),(0,.01,.09))]
    light('lampk',(1,.88,.66),1); plain('wall',(.66,.62,.54),.9,0,.04)
    n=N(M_('tile')); t=n.t.nodes.new('ShaderNodeTexBrick'); m=n.t.nodes.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(math.radians(-90),0,0); q=n.t.nodes.new('ShaderNodeTexCoord'); n.t.links.new(q.outputs['Object'],m.inputs[0]); n.t.links.new(m.outputs[0],t.inputs[0])
    for a_,b_ in (('Scale',1),('Brick Width',.15),('Row Height',.075),('Mortar Size',.0028)): t.inputs[a_].default_value=b_
    t.inputs['Color1'].default_value=(.80,.79,.75,1); t.inputs['Color2'].default_value=(.68,.67,.63,1); t.inputs['Mortar'].default_value=(.36,.34,.31,1); n.bs('Base Color',t.outputs[0]); n.bs('Roughness',n.ramp(t.outputs[1],(0,.12),(1,.9))); finish(id,[k.build()],size=2048,shelf=768,view=(-.7,-1.6,.5))
def fridgep(k,x,y,w=.88,h=1.80,d=.70):
    k.tex('fr'); k.box(x,y+d/2+.03,.05,w,d-.06,h-.05,b=.008); k.tex('blk'); k.box(x,y+d/2+.02,0,w-.04,d-.10,.06); z=.62
    k.tex('fr'); [k.box(x+s*(w/4+.0015),y,z+.008,w/2-.006,.06,h-z-.008,b=.014) for s in (-1,1)]; k.box(x,y,.07,w-.004,.06,z-.075,b=.014); k.tex('chrome')
    for s in (-1,1): [k.cyl((x+s*.045,y-.03,q),(x+s*.045,y-.07,q),.009,seg=8) for q in (.80,1.50)]; k.cyl((x+s*.045,y-.07,.76),(x+s*.045,y-.07,1.54),.012,seg=10)
    [k.cyl((x+s*.28,y-.03,.555),(x+s*.28,y-.07,.555),.009,seg=8) for s in (-1,1)]; k.cyl((x-.33,y-.07,.555),(x+.33,y-.07,.555),.012,seg=10); k.tex('dglass'); k.box(x-w/4,y-.032,1.12,.17,.008,.26,b=.003); k.tex('blk'); k.box(x-w/4,y-.036,1.13,.13,.006,.13)
    metal('fr',(.58,.59,.61),.34,.10,'x')
def fridge(id): mats(); k=K('f'); fridgep(k,0,-.35); o=k.build(); f=words('mag','',200,150,(246,240,220),extra="d.line((20,110,60,60,90,95,130,40,180,110),fill=(60,120,70),width=8); d.ellipse((140,14,176,50),fill=(244,190,60)); d.rectangle((70,84,110,124),fill=(190,70,50))"); finish(id,[o,plane('m',pic('m',f,.7),.24,-.3815,1.32,.15,.11,0,0)],size=1024,shelf=512)
def rng(id): kmats(); k=K('r'); rangep(k,0,-.31); k.tex('steel'); k.box(0,.30,.90,.755,.03,.14,b=.008); k.tex('dglass'); k.box(0,.282,.935,.20,.006,.07); k.tex('grnl'); [k.box(-.05+i*.035,.278,.955,.018,.003,.03) for i in range(4)]; light('grnl',(.10,.9,.5),1); finish(id,[k.build()],size=1024,shelf=512)
def toilet(id):
    mats(); o=[]; k=K('t'); k.tex('porc')
    def ring(z,a,b,cy,n=28): return [(a*math.cos(i/n*math.tau)*(1 if math.sin(i/n*math.tau)<0 else .92),cy+b*math.sin(i/n*math.tau)*(1.12 if math.sin(i/n*math.tau)<0 else .8),z) for i in range(n)]
    P=[(0,.125,.20,.03),(.03,.125,.20,.03),(.06,.105,.18,.03),(.20,.10,.17,.02),(.30,.15,.21,-.02),(.375,.185,.255,-.05),(.395,.187,.258,-.05),(.40,.180,.250,-.05),(.40,.135,.195,-.055),(.36,.125,.18,-.055),(.26,.08,.12,-.05),(.22,.03,.05,-.03)]; R=[ring(z,a,b,c) for z,a,b,c in P]
    for A,B,(z0,*_),(z1,*_) in zip(R,R[1:],P,P[1:]):
        for i in range(28): j=(i+1)%28; m=(Vector(A[i])+Vector(B[j]))/2; q=[A[i],A[j],B[j],B[i]]; k.poly(q,smooth=True)
    k.poly(R[-1],toward=(0,-.05,1)); o.append(k.build()); me=o[0].data; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o.append(rbox('neck','porc',0,.22,.18,.20,.22,.20,.05,3)); o.append(rbox('tank','porc',0,.31,.385,.43,.19,.36,.035,3,.006)); o.append(rbox('lid','porc',0,.31,.742,.455,.215,.035,.014,3))
    s=K('seat'); s.tex('seat'); a=ring(.402,.190,.262,-.05); b=ring(.402,.130,.19,-.055); a2=ring(.424,.186,.258,-.05); b2=ring(.424,.134,.194,-.055)
    for i in range(28): j=(i+1)%28; s.poly([a[i],a[j],a2[j],a2[i]],away=(0,-.05,.41),smooth=True); s.poly([a2[i],a2[j],b2[j],b2[i]],toward=(0,-.05,2)); s.poly([b2[i],b2[j],b[j],b[i]],toward=(0,-.05,.41),smooth=True)
    # lid up, leaning on the tank
    with s.at(0,.175,.425,rx=-84): 
        L=[(x,-y+.17 ,0) for x,y,z in ring(0,.186,.258,-.05)]; L=[(x,.20-(y-.17)*1 ,0) for x,y,z in L]; ym=min(p[1] for p in L); L=[(x,y-ym,0) for x,y,_ in L]; s.poly([(x,-y,-.012) for x,y,_ in L],toward=(0,-.2,-9)); s.poly([(x,-y,.012) for x,y,_ in L],toward=(0,-.2,9)); [s.poly([(L[i][0],-L[i][1],-.012),(L[(i+1)%28][0],-L[(i+1)%28][1],-.012),(L[(i+1)%28][0],-L[(i+1)%28][1],.012),(L[i][0],-L[i][1],.012)],away=(0,-.2,0),smooth=True) for i in range(28)]
    s.tex('water'); s.poly([(x*.86,y*.86-.005,.30) for x,y,z in ring(0,.115,.165,-.05)],toward=(0,0,3)); s.tex('chrome'); s.lathe([(.016,0),(.016,-.012),(.01,-.016),(0,-.016)],-.15,.212,.66,12,'y'); s.beam((-.15,.194,.66),(-.085,.19,.652),.008,.014); [s.lathe([(.014,0),(.014,.012),(.008,.018),(0,.018)],q*.07,.16,.402,10) for q in (-1,1)]; s.tube([(-.15,.38,.42),(-.18,.38,.30),(-.18,.40,.16),(-.18,.42,.14)],.006,6)
    plain('seat',(.80,.79,.76),.22,0,.03); glassy('water',(.40,.55,.58),.03); o.append(s.build()); finish(id,o,size=1024,shelf=384,view=(-.9,-1.4,.8))
def tub(id):
    mats(); k=K('tub'); L,W,H=1.68,.76,.56; n=48; k.tex('enam')   # a freestanding roll-top bath on feet, with the town's tall shower pipe
    def ring(z,a,b,p=2.6): return [(math.copysign(abs(math.cos(t))**(2/p),math.cos(t))*a,math.copysign(abs(math.sin(t))**(2/p),math.sin(t))*b,z) for t in [i/n*math.tau for i in range(n)]]
    P=[(.135,.60,.20),(.14,.66,.25),(.22,.74,.305),(.40,.79,.345),(.53,.81,.36),(.535,.835,.385),(.555,.845,.395),(.575,.835,.385),(.575,.80,.35),(.55,.775,.335),(.40,.745,.31),(.25,.69,.265),(.20,.60,.20),(.195,.3,.08)]
    R=[ring(z,a,b) for z,a,b in P]
    for q,(A,B) in enumerate(zip(R,R[1:])):
        k.tex('enamo' if q<6 else 'porc')
        for i in range(n): j=(i+1)%n; k.poly([A[i],A[j],B[j],B[i]],smooth=True)
    k.tex('enamo'); k.poly(R[0][::-1]); k.tex('porc'); k.poly(R[-1]); 
    k.tex('brass'); 
    for sx in (-1,1):
        for sy in (-1,1): x,y=sx*.52,sy*.22; k.tube([(x,y,.19),(x*1.06,y*1.25,.15),(x*1.05,y*1.32,.08),(x*1.08,y*1.42,.03)],.022,8); k.lathe([(0,0),(.03,.004),(.034,.022),(.02,.045),(0,.05)],x*1.08,y*1.42,0,12)
    X=.93; [k.cyl((X,s*.08,0),(X,s*.08,.62),.012,seg=10) for s in (-1,1)]; k.cyl((X,-.12,.62),(X,.12,.62),.017,seg=10); [(k.lathe([(.02,0),(.03,.01),(.03,.02),(.01,.035)],X,s*.13,.62,10),k.box(X,s*.13,.655,.08,.012,.012,b=.004)) for s in (-1,1)]; k.tube([(X,0,.62),(X-.03,0,.68),(X-.10,0,.70),(X-.16,0,.67)],.015,8)
    k.tube([(X,0,.62),(X,0,1.95)]+[(X-.18+.18*math.cos(a),0,1.95+.18*math.sin(a)) for a in (.4,.8,1.2,1.57)]+[(X-.42,0,2.13),(X-.45,0,2.09)],.010,8); k.lathe([(.012,0),(.02,-.02),(.10,-.045),(.10,-.052),(0,-.052)],X-.45,0,2.10,22)
    # curtain ring and a curtain drawn back
    zc=2.0; pr=[(.66*math.cos(t)*1.0+.05,.34*math.sin(t),zc) for t in [i/28*math.tau for i in range(29)]]; k.tube(pr,.008,6); [k.cyl((s,0,zc),(s,0,zc),.001) for s in ()]
    k.tex('wal_x'); k.box(-.18,0,.578,.22,.86,.022,b=.006); k.set((.80,.55,.52),.5); k.box(-.20,-.12,.60,.085,.055,.028,b=.010); k.tex('towl'); k.box(-.18,.20,.60,.17,.24,.045,b=.014); k.box(-.18,.20,.645,.165,.235,.04,b=.014)
    b=k.build(); bm=bmesh.new(); bm.from_mesh(b.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bm.to_mesh(b.data); bm.free()
    def cur(u,v): t=math.radians(8+u*118); a=u*math.tau*11; rr=1+.055*math.sin(a)*(1-.35*v); return Vector((.66*math.cos(t)*rr+.05,.34*math.sin(t)*rr*1.0,zc-.02-v*1.55))
    c=grid('cur',cur,110,8,'curt'); so=c.modifiers.new('s','SOLIDIFY'); so.thickness=.004; cloth('curt',(.78,.76,.70),500,stripe=((.18,.30,.36),'z',.26,.16)); cloth('towl',(.24,.38,.42),700); paint('enamo',(.045,.10,.13),.25,wear=.2,spots=0); finish(id,[b,c],size=1024,shelf=512,view=(-.9,-1.4,.55))
def vanity(id):
    mats(); paint('cabm',(.20,.27,.30),.42,(.36,.24,.13),.3,0,.08,0); k=K('v'); W,D=.86,.50; y=-D/2; k.tex('cabm'); k.box(0,0,.12,W,D,.70); [k.box(sx*(W/2-.03),sy*(D/2-.03),0,.05,.05,.14,b=.006) for sx in (-1,1) for sy in (-1,1)]; [shaker(k,s*(W/4),y,.14,W/2-.02,.50) for s in (-1,1)]; [knob(k,s*.035,y-.014,.52) for s in (-1,1)]; [shaker(k,s*W/4,y,.655,W/2-.02,.15,0) for s in (-1,1)]; [pull(k,s*W/4,y-.014,.73,.10,'brass') for s in (-1,1)]
    k.tex('counter'); k.box(0,-.005,.82,W+.03,D+.03,.03,b=.008); k.box(0,D/2+.0,.85,W+.03,.018,.10,b=.004); k.tex('porc'); k.lathe([(.12,0),(.19,.03),(.205,.10),(.21,.112),(.20,.116),(.185,.10),(.12,.035),(0,.028)],0,-.02,.85,36); k.tex('nick'); k.lathe([(.022,0),(.016,.004),(0,.004)],0,-.02,.879,12); k.tex('brass'); k.lathe([(.024,0),(.024,.01),(.014,.02),(.013,.19)],0,.195,.85,14); k.tube([(0,.195,1.035),(0,.15,1.055),(0,.08,1.05),(0,.065,1.02)],.011,8); k.cyl((.03,.195,.98),(.075,.195,1.0),.006,seg=8)
    k.tex('wall'); k.box(0,D/2+.035,0,1.16,.03,2.12,b=.004); k.tex('wal_x'); k.box(0,D/2+.03,2.10,1.18,.05,.03,b=.006); plain('wall',(.62,.56,.45),.85,0,.05); k.tex('wal_z'); mz=1.13; mh=.86; mw=.70; [k.box(s*(mw/2-.02),D/2-.0,mz,.045,.035,mh,b=.008) for s in (-1,1)]; k.tex('wal_x'); [k.box(0,D/2-.0,mz+q,mw-.045,.035,.045,b=.008) for q in (0,mh-.045)]; k.tex('mirr'); k.box(0,D/2-.004,mz+.04,mw-.08,.012,mh-.08); k.tex('wal_x'); k.box(0,D/2+.012,mz,mw-.05,.012,mh)
    k.tex('brass'); [k.lathe([(.03,0),(.03,-.012),(.01,-.02)],s*.44,D/2+.005,1.72,12,'y') for s in (-1,1)]; [k.tube([(s*.44,D/2,1.72),(s*.44,D/2-.09,1.72),(s*.44,D/2-.09,1.75)],.008,8) for s in (-1,1)]; k.tex('bulb'); [k.lathe([(0,0),(.035,.008),(.055,.05),(.05,.10),(.03,.125)],s*.44,D/2-.09,1.75,16) for s in (-1,1)]
    k.set((.62,.30,.22),.4); k.lathe([(0,0),(.033,0),(.036,.09),(.030,.09),(.028,.01)],.31,.10,.85,14); k.set((.20,.45,.50),.5); k.cyl((.315,.10,.865),(.335,.115,1.02),.005,seg=6); k.set((.75,.72,.62),.5); k.cyl((.30,.095,.865),(.275,.09,1.02),.005,seg=6); k.set((.36,.50,.42),.2); k.lathe([(0,0),(.03,0),(.032,.01),(.032,.10),(.012,.12),(.010,.15),(.016,.155),(0,.16)],-.32,.10,.85,14)
    light('bulb',(1,.88,.68),1); nn=N(M_('mirr')); x=nn.t.nodes.new('ShaderNodeSeparateXYZ'); nn.t.links.new(nn.pos(),x.inputs[0]); nn.bs('Base Color',nn.ramp(nn.math('ADD',nn.math('MULTIPLY',x.outputs[2],.55),nn.math('MULTIPLY',x.outputs[0],.3)),(.5,(.62,.68,.70)),(1.2,(.86,.90,.91)))); nn.bs('Metallic',1.0); nn.bs('Roughness',.04); finish(id,[k.build()],size=1024,shelf=512,view=(-.7,-1.5,.35))
def chairp(k,m='oak'):
    """dining chair, front -Y"""
    W,D=.43,.42; k.tex(m+'_z'); [k.beam((s*(W/2-.02),-D/2+.02,0),(s*(W/2-.025),-D/2+.025,.45),.034,.034,(0,1,0)) for s in (-1,1)]; [(k.beam((s*(W/2-.02),D/2+.03,0),(s*(W/2-.022),D/2-.02,.46),.034,.036,(0,1,0)),k.beam((s*(W/2-.022),D/2-.02,.45),(s*(W/2-.03),D/2+.055,.96),.032,.034,(0,1,0))) for s in (-1,1)]
    k.tex(m+'_x'); k.box(0,-D/2+.03,.385,W-.06,.02,.055,b=.004); k.box(0,D/2-.02,.385,W-.06,.02,.055,b=.004); k.tex(m+'_y'); [k.box(s*(W/2-.028),0,.385,.02,D-.06,.055,b=.004) for s in (-1,1)]; [k.cyl((s*(W/2-.022),-D/2+.02,.20),(s*(W/2-.022),D/2+.01,.20),.010,seg=8) for s in (-1,1)]
    k.tex(m+'_x'); k.box(0,-.005,.44,W+.01,D+.01,.026,b=.010)
    for i,z in enumerate((.60,.73,.86)):
        y=D/2-.02+(z-.45)*.147; k.box(0,y,z,W-.07,.018,.055 if i<2 else .085,b=.006)
def dining(id):
    mats(); k=K('din'); L,D=1.62,.92; k.tex('oak_x'); [k.box(0,-D/2+D/5*(i+.5),.725,L,D/5-.002,.032,b=.005) for i in range(5)]; k.box(0,-D/2+.10,.635,L-.26,.022,.09,b=.004); k.box(0,D/2-.10,.635,L-.26,.022,.09,b=.004); k.tex('oak_y'); [k.box(s*(L/2-.12),0,.635,.022,D-.22,.09,b=.004) for s in (-1,1)]; k.tex('oak_z'); [k.beam((sx*(L/2-.115),sy*(D/2-.095),.73),(sx*(L/2-.10),sy*(D/2-.08),0),.066,.066,(0,1,0)) for sx in (-1,1) for sy in (-1,1)]
    for x,s,q in ((-.38,-1,3),(.40,-1,-5),(-.40,1,-2),(.36,1,4)):
        with k.at(x,s*(D/2+.10),0,rz=(0 if s>0 else 180)+q): 
            with k.at(rz=0): chairp(k)
    for x,s in ((-.38,-1),(.40,-1),(-.40,1),(.36,1)): k.tex('mat_'); k.lathe([(0,0),(.17,0),(.17,.004),(0,.004)],x,s*.27,.757,28); k.tex('porc'); k.lathe([(0,.004),(.07,.004),(.118,.016),(.12,.020),(.07,.010),(0,.010)],x,s*.27,.757,28); k.tex('nick'); k.box(x-.145*(-s),s*.27,.761,.012,.17,.002); k.box(x+.145*(-s),s*.27,.761,.014,.18,.002)
    k.set((.30,.42,.40),.35); k.lathe([(0,0),(.05,0),(.07,.05),(.06,.12),(.03,.16),(.035,.19),(.028,.19),(.022,.16)],0,0,.757,20); r=random.Random(7)
    for i in range(15):
        a=r.uniform(0,6.28); q=r.uniform(.03,.13); h=r.uniform(.14,.26); p=(math.cos(a)*q,math.sin(a)*q,.95+h); k.set((.10,.20,.06),.7); k.cyl((0,0,.93),p,.0028,seg=4,caps=False); k.set(r.choice([(.85,.80,.70),(.82,.50,.08),(.75,.24,.18)]),.6); k.lathe([(0,-.012),(.022,-.004),(.026,.006),(.012,.014),(0,.015)],*p,8)
    cloth('mat_',(.46,.36,.22),220); finish(id,[k.build()],size=2048,shelf=512,view=(-.9,-1.4,.75))
def bookcase(id):
    mats(); k=K('bc'); W,D,H=1.10,.32,1.95; r=random.Random(12); k.tex('wal_z'); [k.box(s*(W/2-.012),0,.06,.024,D,H-.08,b=.003) for s in (-1,1)]; [k.box(s*(W/2-.02),-D/2+.0,.06,.045,.018,H-.10,b=.004) for s in (-1,1)]; k.box(0,D/2-.008,.06,W-.03,.012,H-.08); k.tex('wal_x'); k.box(0,-.005,H-.035,W+.07,D+.05,.035,b=.012); k.box(0,0,H-.075,W+.035,D+.02,.04,b=.012); k.box(0,-.002,0,W+.03,D+.02,.09,b=.010); Z=[.09,.47,.83,1.17,1.50]
    for z in Z: k.box(0,.0,z,W-.05,D-.03,.022,b=.002)
    for i,z in enumerate(Z):
        h=(Z[i+1] if i<4 else H-.08)-z-.022; a,b=-W/2+.04,W/2-.04
        if i==2: books(k,a,a+.52,-D/2+.045,z+.022,h-.03,r); k.set((.44,.17,.08),.7); k.lathe([(0,0),(.05,0),(.075,.06),(.06,.13),(.035,.16),(.045,.18),(.036,.18),(.026,.16)],.22,.0,z+.022,18); k.set((.72,.66,.52),.6); [k.box(.40,0,z+.022+j*.028,.20-j*.02,.15,.026,b=.002) for j in range(3)]
        elif i==4: books(k,a+.30,b,-D/2+.045,z+.022,h-.03,r); k.tex('brass'); k.lathe([(0,0),(.055,0),(.055,.01),(.012,.02),(.010,.05)],a+.14,0,z+.022,18); k.set((.10,.22,.34),.4); k.lathe([(0,-.075)]+[(.075*math.sin(t),-.075*math.cos(t)) for t in [j/10*math.pi for j in range(1,10)]]+[(0,.075)],a+.14,0,z+.15,18)
        else: books(k,a,b,-D/2+.045,z+.022,h-.03,r)
    finish(id,[k.build()],size=1024,shelf=512)
def stack(id):
    mats(); k=K('ls'); W,D,H=2.0,.56,2.12; r=random.Random(33); k.tex('oak_z'); [k.box(s*(W/2-.02),0,0,.04,D,H,b=.006) for s in (-1,1)]; k.box(0,0,.08,W-.05,.014,H-.10); k.box(0,0,.02,.03,D-.06,H-.06); k.tex('oak_x'); k.box(0,0,H,W+.05,D+.05,.04,b=.012); k.box(0,0,0,W-.04,D-.06,.09); Z=[.09,.43,.77,1.11,1.45,1.79]
    for z in Z: k.box(0,0,z,W-.06,D-.03,.022,b=.002)
    for i,z in enumerate(Z):
        h=(Z[i+1] if i<5 else H)-z-.022
        for sx in (-1,1):
            a=.03 if sx>0 else -W/2+.05; b=W/2-.05 if sx>0 else -.03; books(k,a,b-r.choice((0,0,.12)),-D/2+.035,z+.022,h-.045,r,d=.21)
            with k.at(rz=180): books(k,a,b-r.choice((0,0,.10)),-D/2+.035,z+.022,h-.045,r,d=.21) if i%1==0 else None
    k.tex('brass'); [k.box(s*(W/2+.003),0,1.42,.008,.20,.12,b=.002) for s in (-1,1)]
    o=k.build(); f=words('lib1',[('HISTORY',.33,.24,(40,30,20),'georgiab.ttf'),('900 - 999',.70,.20,(40,30,20),'georgia.ttf')],400,240,(238,228,200)); finish(id,[o,plane('a',pic('l1',f,.7),W/2+.0085,0,1.48,.17,.095,90),plane('b',pic('l1',f,.7),-W/2-.0085,0,1.48,.17,.095,-90)],size=1024,shelf=512,tris_max=12000)
def washer(id):
    mats(); k=K('w'); W,D,H=.62,.60,.86; o=[rbox('body','wht',0,0,.03,W,D,H-.03,.018,3)]; y=-D/2; k.tex('blk'); [k.lathe([(.022,0),(.022,.03)],sx*.25,sy*.24,0,10) for sx in (-1,1) for sy in (-1,1)]
    k.tex('chrome'); k.lathe([(.225,.004),(.225,-.02),(.205,-.034),(.170,-.030),(.165,-.012)],0,y,.42,44,'y'); k.tex('dglass'); k.lathe([(.168,-.018),(.14,-.034),(.08,-.046),(0,-.050)],0,y,.42,36,'y'); k.tex('gsk'); k.lathe([(.238,.002),(.238,-.004),(.222,-.006)],0,y,.42,44,'y'); k.tex('chrome'); k.box(.213,y-.040,.38,.030,.016,.08,b=.006)
    k.tex('pan'); k.box(0,y-.002,.725,W-.02,.012,.125,b=.004); k.tex('wht'); k.box(-.205,y-.010,.74,.17,.012,.095,b=.004); k.tex('gsk'); k.box(-.205,y-.018,.755,.10,.006,.014,b=.003); k.tex('chrome'); k.lathe([(.040,0),(.040,-.022),(.034,-.030),(0,-.030)],.03,y-.008,.788,28,'y'); k.tex('gsk'); k.box(.03,y-.040,.80,.004,.003,.022); k.tex('grnl'); k.box(.17,y-.0095,.785,.09,.004,.032); k.tex('chrome'); [k.lathe([(.010,0),(.010,-.008),(0,-.009)],.13+i*.027,y-.008,.752,10,'y') for i in range(5)]
    o.append(k.build()); f=words('wsh',[('0:42',.5,.7,(120,250,200),'consolab.ttf')],220,80,(6,20,18)); o.append(plane('t',pic('wt',f,.2,em=.9),.17,y-.0125,.801,.082,.028)); plain('gsk',(.03,.03,.032),.8); plain('pan',(.70,.70,.69),.3,0,.03); light('grnl',(.02,.08,.07),0)
    o+=[rbox('fold1','tw1',.09,.02,H+.0,.30,.24,.045,.018,3,.004),rbox('fold2','tw2',.09,.02,H+.045,.29,.23,.04,.018,3,.004)]; cloth('tw1',(.20,.34,.42),700); cloth('tw2',(.72,.62,.48),700); k=K('bx'); k.set((.10,.32,.44),.35); k.lathe([(0,0),(.05,0),(.055,.01),(.055,.15),(.035,.17),(.035,.20),(0,.205)],-.18,.05,H,18); o.append(k.build()); finish(id,o,size=1024,shelf=512)
def pew(id):
    mats(); k=K('pew'); L=2.40; k.tex('oak_z')   # shaped ends with a carved trefoil, long curved seat
    E=[(-.24,0),(.24,0),(.24,.08),(.20,.10),(.215,.50),(.255,.86),(.27,.93),(.24,.98),(.18,.97),(.15,.90),(.10,.62),(.03,.555),(-.16,.55),(-.23,.52),(-.235,.45),(-.20,.40),(-.19,.10),(-.24,.08)]
    with k.at(rz=90):
        for s in (-1,1): k.prism(E,s*(L/2)-.024,s*(L/2)+.024,b=.007)
        k.tex('oak_x'); k.prism([(-.21,.425),(-.19,.41),(.15,.40),(.17,.435),(0,.43),(-.17,.452),(-.205,.45)],-L/2+.02,L/2-.02,b=0); k.prism([(.135,.43),(.155,.43),(.235,.90),(.215,.905)],-L/2+.02,L/2-.02); k.prism([(.185,.885),(.265,.885),(.27,.915),(.19,.92)],-L/2+.02,L/2-.02,b=.004); k.prism([(-.14,.26),(-.12,.26),(-.12,.41),(-.14,.41)],-L/2+.02,L/2-.02)
        k.prism([(.24,.60),(.36,.60),(.36,.615),(.24,.615)],-L/2+.06,L/2-.06); k.prism([(.35,.60),(.36,.60),(.36,.65),(.35,.65)],-L/2+.06,L/2-.06)
    for s in (-1,1):
        x=s*(L/2+.024); k.tex('wal_x'); [k.lathe([(.034,0),(.034,s*.006),(.022,s*.010),(0,s*.004)],x,.03+a,.72+b if False else .30+b,16,'x') for a,b in ((-.045,0),(.045,0),(0,.07))]
    k.set((.22,.03,.03),.7); [k.box(x,.30,.617,.13,.035,.19,b=.003) for x in (-.8,-.62,.15,.75)]; k.set((.05,.09,.20),.7); [k.box(x,.30,.617,.12,.030,.17,b=.003) for x in (-.40,.40)]
    k.tex('cush'); 
    o=[k.build(),rbox('cush','cush',0,-.02,.452,L-.10,.36,.045,.02,3,.004)]; cloth('cush',(.26,.035,.04),420); finish(id,o,size=1024,shelf=512,view=(-.9,-1.4,.6))
def lectern(id):
    mats(); k=K('pul'); k.tex('oak_z'); W=1.10; F=[(-.55,.10),(-.30,-.22),(.30,-.22),(.55,.10),(.55,.28),(-.55,.28)]
    for (a,b),(c,d) in zip(F[:3],F[1:4]):
        m=((a+c)/2,(b+d)/2); L=math.hypot(c-a,d-b); g=math.degrees(math.atan2(d-b,c-a))
        with k.at(*m,.10,rz=g): k.tex('oak_z'); k.box(0,.02,0,L,.03,.92); [k.box(s*(L/2-.03),0,0,.06,.04,.92,b=.006) for s in (-1,1)]; k.tex('oak_x'); [k.box(0,0,z,L-.12,.04,h,b=.006) for z,h in ((0,.10),(.48,.05),(.84,.08))]; k.tex('wal_z'); k.box(0,-.004,.56,L-.20,.03,.25,b=.010); k.box(0,-.004,.13,L-.20,.03,.32,b=.010)
    k.tex('oak_x')
    for z,h,e in ((0,.10,.05),(1.0,.05,.05)): k.poly([(a*(1+e*2),b*(1+e*2)-.02,z) for a,b in F],toward=(0,0,-9)); k.poly([(a*(1+e*2),b*(1+e*2)-.02,z+h) for a,b in F],toward=(0,0,9)); [k.poly([(p[0]*(1+e*2),p[1]*(1+e*2)-.02,z),(q[0]*(1+e*2),q[1]*(1+e*2)-.02,z),(q[0]*(1+e*2),q[1]*(1+e*2)-.02,z+h),(p[0]*(1+e*2),p[1]*(1+e*2)-.02,z+h)],away=(0,.03,z)) for p,q in zip(F,F[1:]+F[:1])]
    with k.at(0,.03,1.05,rx=0): 
        with k.at(0,0,.03,rx=-20): k.tex('oak_x'); k.box(0,0,.03,.62,.44,.03,b=.008); k.box(0,.215,.06,.62,.02,.03,b=.004); k.set((.24,.04,.03),.6); k.box(0,0,.062,.46,.32,.02,b=.003); k.set((.82,.77,.64),.9); [k.box(s*.112,0,.08,.215,.30,.022,b=.006) for s in (-1,1)]; k.set((.55,.03,.03),.6); k.box(.02,.05,.1025,.012,.34,.002)
        k.tex('oak_z'); k.box(0,.12,0,.5,.12,.14); k.box(0,-.05,0,.5,.2,.05)
    finish(id,[k.build()],size=1024,shelf=512)
def sdesk(id):
    mats(); k=K('sd'); r=random.Random(3); k.tex('oak_x'); [k.box(0,-.20+.15*i+.05,.70,1.10,.148,.028,b=.005) for i in range(3)]; k.tex('stl'); 
    for s in (-1,1): x=s*.48; k.tube([(x,-.12,.69),(x,-.17,.02),(x,.34,.02),(x,.24,.69)],.016,8); k.box(x,.08,0,.05,.60,.018,b=.005)
    k.cyl((-.48,.29,.34),(.48,.29,.34),.014,seg=8); k.tex('stl'); k.box(0,.06,.60,.98,.36,.008); k.box(0,.24,.60,.98,.008,.09); [k.box(s*.49,.06,.60,.008,.36,.09) for s in (-1,1)]
    # two chairs behind
    for sx in (-1,1):
        with k.at(sx*.27,-.52,0,rz=180+sx*6): 
            k.tex('stl'); [k.tube([(s*.17,-.16,0),(s*.165,-.13,.42),(s*.165,.10,.42),(s*.16,.17,.80)],.011,6) for s in (-1,1)]; [k.tube([(s*.165,.08,.42),(s*.17,.18,0)],.011,6) for s in (-1,1)]; k.tex('oak_x'); k.box(0,-.02,.428,.38,.34,.018,b=.007); 
            with k.at(0,.145,.62,rx=-10): k.box(0,0,0,.36,.014,.17,b=.006)
    c=[(.60,.10,.07),(.08,.24,.42)]
    for i,x in enumerate((-.27,.27)): k.set(c[i],.6); k.box(x,.02,.729,.24,.17,.018,b=.003); k.set((.86,.84,.78),.9); k.box(x+.20*(1 if i==0 else -1)*.0+(.0),-.0,.748 if i else .748,.18,.13,.003); k.set((.85,.60,.08),.5); k.cyl((x-.07,-.02,.755),(x+.06,.03,.755),.0045,seg=6); k.set((.85,.45,.42),.7); k.cyl((x+.06,.03,.755),(x+.068,.033,.755),.0045,seg=6)
    plain('stl',(.16,.17,.18),.45,.6); finish(id,[k.build()],size=1024,shelf=512,view=(-.9,1.4,.8) if False else (-.9,-1.4,.8))
def chalk(id):
    mats(); k=K('cb'); W,H=2.30,1.15; z=.78; k.tex('oak_z'); [k.box(s*(W/2+.04),0,.0,.07,.05,z+H+.06,b=.008) for s in (-1,1)]; [k.beam((s*(W/2+.04),-.30,.035),(s*(W/2+.04),.30,.035),.07,.07) for s in (-1,1)]; [k.beam((s*(W/2+.04),q*.26,.06),(s*(W/2+.04),0,.42),.035,.035,(1,0,0)) for s in (-1,1) for q in (-1,1)]; k.tex('oak_x'); k.box(0,0,z-.05,W+.02,.045,.055,b=.006); k.box(0,0,z+H-.005,W+.02,.045,.055,b=.006); k.box(0,-.05,z-.03,W,.09,.016,b=.004); k.box(0,-.092,z-.03,W,.010,.032,b=.003); k.box(0,0,.20,W+.02,.035,.05,b=.006); k.box(0,.018,z,W+.01,.012,H)
    k.set((.86,.85,.80),.9); [k.cyl((x,-.055,z-.007),(x+.07,-.05,z-.007),.0055,seg=6) for x in (-.6,-.45,.2)]; k.set((.80,.55,.12),.9); k.cyl((-.3,-.05,z-.007),(-.23,-.058,z-.007),.0055,seg=6); k.set((.20,.12,.07),.8); k.box(.75,-.052,z-.012,.13,.05,.018,b=.004); k.set((.36,.36,.38),.95); k.box(.75,-.052,z+.004,.13,.05,.02,b=.006); o=k.build()
    f=words('chalk',[('Ashgrove School',.12,.10,(232,234,226),'segoesc.ttf'),('every step is worth learning',.30,.06,(210,216,206),'segoesc.ttf')],1600,800,(28,52,42),extra="""
import random,math; r=random.Random(2); from PIL import ImageFilter
for i in range(60): x=r.randint(-200,w); y=r.randint(0,h); d.line((x,y,x+r.randint(150,500),y+r.randint(-30,30)),fill=(36+r.randint(0,8),62+r.randint(0,8),51+r.randint(0,8)),width=r.randint(10,40))
im=im.filter(ImageFilter.GaussianBlur(12)); d=ImageDraw.Draw(im)
c=(226,228,220); d.polygon([(250,620),(450,620),(450,420)],outline=c); d.line([(250,620),(450,620),(450,420),(250,620)],fill=c,width=5); d.rectangle((430,600,450,620),outline=c,width=4)
fo=ImageFont.truetype(F+'segoesc.ttf',44); [d.text(p,t,font=fo,fill=c) for t,p in (('3',(465,490)),('4',(340,630)),('5',(310,470)),('3² + 4² = 5²',(560,470)),('9 + 16 = 25',(560,550)))]
y=(240,214,140); X=1280; Y=540; d.ellipse((X-46,Y-46,X+46,Y+46),outline=y,width=6)
for R,q,s in ((95,.6,9),(150,2.2,13),(215,4.3,18)): d.ellipse((X-R,Y-R*.45,X+R,Y+R*.45),outline=c,width=3); a,b=X+R*math.cos(q),Y+R*.45*math.sin(q); d.ellipse((a-s,b-s,a+s,b+s),fill=(170,200,220),outline=c)
"""); p=plane('ch',pic('ch',f,.92),0,-.0005,z+H/2,W,H); p.location.y=.0105; finish(id,[o,p],size=1024,shelf=640,view=(-.5,-1.6,.3))
def shopshelf(id):
    mats(); k=K('ss'); W,D,H=2.0,.62,1.70; r=random.Random(21); k.tex('enm'); k.box(0,0,0,W+.04,D,.13,b=.006); [k.box(s*W/2,0,.10,.035,.05,H-.10,b=.005) for s in (-1,1)]; k.box(0,0,.12,W-.03,.02,H-.14); k.box(0,0,H-.02,W+.04,.10,.05,b=.01); Z=[.13,.52,.90,1.27]
    for i,z in enumerate(Z):
        d=[.29,.25,.23,.21][i]
        for s in (-1,1):
            k.tex('enm'); k.box(0,s*(d/2+.01),z-.004 if i else z-.01,W-.05,d,.018); k.tex('strip'); k.box(0,s*(d+.012),z-.022,W-.05,.006,.042,b=.001)
            with k.at(rz=0 if s<0 else 180):
                x=-W/2+.05
                while x<W/2-.10:
                    q=r.choice(('box','can','jar','box2','bot')); n=r.randint(2,4); c=r.choice(((.62,.08,.05),(.08,.22,.45),(.80,.52,.06),(.10,.34,.20),(.70,.66,.56),(.45,.12,.28),(.80,.30,.08))); y=-d+.055; zz=z+.014
                    for _ in range(n):
                        if q=='box': w,h=.115,.20
                        elif q=='box2': w,h=.09,.145
                        elif q=='can': w,h=.082,.115
                        elif q=='jar': w,h=.085,.13
                        else: w,h=.08,.24
                        if x+w>W/2-.05: x+=w; break
                        h=min(h,(Z[i+1]-z-.06) if i<3 else .30); X=x+w/2
                        lz=lambda pr,sg=9: k.lathe(pr,X,y,zz,sg); lab=(.88,.85,.76)
                        if q[:3]=='box': k.set(c,.55); k.box(X,y,zz,w-.008,.07,h); k.set(lab,.6); k.poly([(X-w*.31,y-.0358,zz+h*.30),(X+w*.31,y-.0358,zz+h*.30),(X+w*.31,y-.0358,zz+h*.62),(X-w*.31,y-.0358,zz+h*.62)],toward=(X,y-9,zz)); k.set(tuple(v*.4 for v in c),.6); k.poly([(X-w*.35,y-.0358,zz+h*.76),(X+w*.35,y-.0358,zz+h*.76),(X+w*.35,y-.0358,zz+h*.84),(X-w*.35,y-.0358,zz+h*.84)],toward=(X,y-9,zz))
                        elif q=='can': k.set(c,.45); lz([(.036,0),(.036,h*.35)]); lz([(.036,h*.62),(.036,h)]); k.set(lab,.5); lz([(.036,h*.35),(.036,h*.62)]); k.set((.60,.60,.62),.35,1); lz([(.036,h),(.031,h-.003),(0,h-.003)])
                        elif q=='jar': k.set(tuple(v*.8 for v in c),.15); lz([(.037,0),(.037,h*.22)]); lz([(.037,h*.55),(.037,h*.72),(.030,h*.80)]); k.set((.70,.60,.35),.4,1); lz([(.034,h*.80),(.034,h),(0,h)]); k.set(lab,.6); lz([(.0372,h*.22),(.0372,h*.55)])
                        else: k.set(tuple(v*.5+.02 for v in c),.12); lz([(.034,0),(.034,h*.18)]); lz([(.034,h*.44),(.034,h*.58),(.013,h*.76),(.013,h*.94)]); k.set((.75,.72,.60),.5); lz([(.015,h*.93),(.015,h),(0,h)],7); k.set(lab,.6); lz([(.0342,h*.18),(.0342,h*.44)])
                        x+=w
                    x+=.012
    paint('enm',(.60,.57,.48),.4,wear=.5,dirt=.08); 
    n=N(M_('strip')); x_=n.t.nodes.new('ShaderNodeSeparateXYZ'); n.t.links.new(n.pos(),x_.inputs[0]); f=n.math('LESS_THAN',n.math('FRACT',n.math('ADD',n.math('DIVIDE',x_.outputs[0],.17),50)),.36); n.bs('Base Color',n.mix((.42,.05,.04),(.86,.84,.76),f)); n.bs('Roughness',.4); finish(id,[k.build()],size=1024,shelf=512,tris_max=9000)
IT={'ashgrove-bed':bed,'nightstand-lamp':night,'chest-of-drawers':dresser,'ashgrove-sofa':sofa((.24,.25,.20),(.62,.50,.32)),'kitchen-set':kitchen,'kitchen-fridge':fridge,'kitchen-range':rng,'bath-toilet':toilet,'roll-top-bath':tub,'bathroom-vanity':vanity,'ashgrove-dining-set':dining,'ashgrove-bookcase':bookcase,'library-stack':stack,'laundry-washer':washer,'church-pew':pew,'church-lectern':lectern,'school-desk':sdesk,'classroom-chalkboard':chalk,'shop-shelf-gondola':shopshelf}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_4.jpg')
