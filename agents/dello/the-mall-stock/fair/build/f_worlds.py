# Wasteland Commons, Frontier Empires, Fable's wreck, Parkworks' coaster, lamp and people
from f_mats import *
from f_rides1 import loft
import f_fable as FB
from f_park import surfaces,srgb,whole,load,SRC,PAINT
def hazard(name='haz'): s=M_(name); x=s.n('SeparateXYZ',{0:s.pos()}).outputs; q=s.math('GREATER_THAN',s.math('FRACT',s.math('MULTIPLY',s.math('ADD',s.math('ADD',x[0],x[1]),x[2]),3.2)),.5); n=s.noise(3,6,rough=.7); c=s.mix(q,(.62,.36,.04),(.03,.03,.032)); return s.put(s.mix(s.ramp(n,.56,.68,0,.8),c,(.20,.10,.05)),.55,0)
def saltpan():
    s=M_('g_salt'); v=s.n('TexVoronoi',{'Vector':s.pos(),'Scale':.55},feature='DISTANCE_TO_EDGE').outputs[0]; n=s.noise(1.4,7,rough=.7); j=s.ramp(s.math('ADD',v,s.math('MULTIPLY',s.noise(5,4),.05)),.028,.07); c=s.mix(1,s.mix(s.ramp(n,.35,.65),(.46,.43,.32),(.62,.60,.50)),s.ramp(j,0,1,.55,1),'MULTIPLY'); s.put(c,.93,0,bump=j,h=.02)
def commons(id):
    """radio tower, gate, cistern, grow beds and suit bay standing together, 1:25"""
    r=random.Random(5); saltpan(); wood('w_frame',(.8,.6,.45),1.0,.5,gain=1.4); RS=rusty('rs',(.30,.33,.33),.62,.55,.7); RB=rusty('rb',(.10,.25,.28),.50,.55,.8); FB.slabmat('conc'); PL=rusty('plate',(.38,.37,.33),.42,.5,.6); FB.tin('tinr',(.42,.40,.36),'y',.22,.6,'x'); cloth('shade',(.52,.27,.13),scale=.6,h=3); cloth('shade2',(.16,.30,.30),scale=.6,h=3); hazard(); glow('lamp',(1,.66,.26),1); glow('cyan',(.30,.85,.78),1); plain('dark',(.02,.022,.025),.8); plain('soil',(.085,.055,.035),.95); FB.planks('bed',(.36,.25,.15),'z','x',.14,.4,(.45,.38,.28)); plain('leaf',(.12,.30,.07),.8); plain('leaf2',(.28,.42,.10),.8); plain('tom',(.65,.08,.03),.4); metal('mt',(.5,.5,.48),.4,.4,8,dark=.3); M_('wat').put((.03,.16,.20),.05,0); o=[]
    o.append(O('g_salt',lambda k:k.box(0,0,-.4,23,16,.4,.08),smooth=0)); o.append(O('w_frame',lambda k:([k.box(s_*11.65,0,-.55,.3,16.6,.62,.05) for s_ in(1,-1)],[k.box(0,s_*8.15,-.55,22.99,.3,.62,.05) for s_ in(1,-1)]),smooth=0))
    # suit bay
    X,Y=5.6,2.6; o.append(O('conc',lambda k:k.box(X,Y-.6,-.02,9,9.2,.20,.04),smooth=0)); o.append(O(PL,lambda k:([k.box(X+s_*3.85,Y,.18,.3,7.6,4.7,.03) for s_ in(1,-1)],k.box(X,Y+3.75,.18,7.8,.25,4.7,.03),[k.box(X+s_*2.95,Y-3.75,.18,1.6,.28,4.7,.03) for s_ in(1,-1)],k.box(X,Y-3.75,3.9,4.4,.28,1.0,.03)),smooth=0)); o.append(O(RS,lambda k:([k.box(X+s_*4.03,Y-3.6+i*1.8,.18,.14,.22,4.8,0) for s_ in(1,-1) for i in range(5)],[k.box(X+s_*2.10,Y-3.95,.18,.16,.22,3.8,0) for s_ in(1,-1)],k.box(X,Y-3.95,3.86,4.36,.22,.18,0)),smooth=0))
    P=[(-4.5,4.9),(-2.2,5.6),(0,5.85),(2.2,5.6),(4.5,4.9)]; o.append(O('tinr',lambda k:[(k.poly([(X+a[0],Y-4.4,a[1]),(X+b[0],Y-4.4,b[1]),(X+b[0],Y+4.2,b[1]),(X+a[0],Y+4.2,a[1])],toward=(X,Y,99)),k.poly([(X+a[0],Y-4.4,a[1]-.1),(X+b[0],Y-4.4,b[1]-.1),(X+b[0],Y+4.2,b[1]-.1),(X+a[0],Y+4.2,a[1]-.1)],toward=(X,Y,-99)),k.poly([(X+a[0],Y-4.4,a[1]-.1),(X+b[0],Y-4.4,b[1]-.1),(X+b[0],Y-4.4,b[1]),(X+a[0],Y-4.4,a[1])],toward=(X,-99,4))) for a,b in zip(P,P[1:])],smooth=0)); o.append(O(PL,lambda k:k.poly([(X+a,Y-3.7,b-.1) for a,b in P]+[(X+3.8,Y-3.7,4.8),(X-3.8,Y-3.7,4.8)],toward=(X,-99,4)),smooth=0)); o.append(O('dark',lambda k:k.poly([(X-2.2,Y+3.55,.2),(X+2.2,Y+3.55,.2),(X+2.2,Y+3.55,3.9),(X-2.2,Y+3.55,3.9)],toward=(X,-99,2)),smooth=0)); o.append(O('haz',lambda k:(k.box(X,Y-4.10,3.55,4.0,.10,.34,0),[k.box(X+s_*1.6,Y-4.6,.18,.12,1.6,.03,0) for s_ in(1,-1)]),smooth=0)); o.append(O('lamp',lambda k:[k.box(X+a,Y-4.16,4.35,.5,.16,.16,.03) for a in(-1.2,1.2)],smooth=0))
    # the suit standing in the bay
    o.append(O(RB,lambda k:(k.box(X,Y-1.5,1.75,1.35,.95,1.15,.12),[k.box(X+s_*.98,Y-1.55,2.05,.50,.62,.70,.10) for s_ in(1,-1)],[k.box(X+s_*1.08,Y-1.7,.95,.42,.50,1.0,.08) for s_ in(1,-1)],[k.box(X+s_*.42,Y-1.5,.55,.46,.56,1.15,.08) for s_ in(1,-1)],[k.box(X+s_*.44,Y-1.7,.18,.56,1.0,.36,.08) for s_ in(1,-1)],k.box(X,Y-1.6,2.9,.62,.6,.42,.10)),smooth=0)); o.append(O('cyan',lambda k:(k.box(X,Y-1.92,3.03,.42,.06,.14,0),k.box(X,Y-2.0,2.3,.30,.06,.30,0)),smooth=0)); o.append(O(RS,lambda k:([k.box(X+s_*1.75,Y-1.2,.18,.18,.18,3.6,0) for s_ in(1,-1)],k.box(X,Y-1.2,3.7,3.7,.24,.2,0)),smooth=0))
    # radio tower
    tx,ty=-8.6,4.4; o.append(O('conc',lambda k:k.box(tx,ty,-.02,4.4,4.4,.32,.05),smooth=0)); w=lambda z:1.55-.105*z; H=12; q=[]
    for z0 in range(0,12,2):
        z1=z0+2
        for i in range(4):
            c0=[(1,1),(-1,1),(-1,-1),(1,-1)]; a,b=c0[i],c0[(i+1)%4]; A0,A1=(tx+a[0]*w(z0),ty+a[1]*w(z0),z0+.3),(tx+a[0]*w(z1),ty+a[1]*w(z1),z1+.3); B0,B1=(tx+b[0]*w(z0),ty+b[1]*w(z0),z0+.3),(tx+b[0]*w(z1),ty+b[1]*w(z1),z1+.3); q.append((A0,A1,.11)); q.append((A1,B1,.06)); q.append((A0,B1,.045) if z0//2%2 else (B0,A1,.045))
    o.append(O(RS,lambda k:[k.cyl(a,b,R,seg=5,caps=False) for a,b,R in q])); o.append(O(RS,lambda k:(k.cyl((tx,ty,12.2),(tx,ty,16.6),.10,.04,seg=6),k.box(tx,ty,12.2,1.5,1.5,.10,0),[k.box(tx,ty+s_*.62,13.2+j*.9,.07,.9,.05,0) for s_ in(1,-1) for j in range(3)]),smooth=30)); o.append(O('mt',lambda k:[k.lathe([(0,.0),(.45,.10),(.85,.36),(.88,.36),(.46,.04),(0,-.06)],0,0,0,16) for _ in(0,)],smooth=50)); move(o[-1],T_(tx+.5,ty-1.0,10.2)@Rx(72)); o.append(O('mt',lambda k:k.lathe([(0,.0),(.3,.07),(.58,.25),(.6,.25),(.3,.03),(0,-.05)],0,0,0,14),smooth=50)); move(o[-1],T_(tx-1.1,ty-.4,8.3)@Rz(-70)@Rx(70)); o.append(ball('lamp',(tx,ty,16.7),.16,8,6)); [o.append(tube('mt',[(tx+a*.2,ty+b*.2,12.3),(tx+a*3.4*(.8 if a<0 else 1),ty+b*2.6,.0)],.018,4,1)) for a in(1,-1) for b in(1,-1)]
    # gate with a sheet-iron leaf half open
    gx,gy=-3.6,-4.6; o.append(O('conc',lambda k:([k.box(gx+s_*2.6,gy,-.05,1.2,1.2,3.9,.08) for s_ in(1,-1)],[k.box(gx+s_*2.6,gy,3.85,1.4,1.4,.22,.05) for s_ in(1,-1)],[k.box(gx+s_*(4.3 if s_<0 else 4.2),gy,-.05,2.2,.4,1.9,.05) for s_ in(1,-1)]),smooth=0)); o.append(O(RS,lambda k:(k.box(gx,gy,4.05,6.6,.32,.55,.03),k.box(gx,gy-.05,4.6,4.0,.10,.75,.02)),smooth=0)); o.append(O('lamp',lambda k:[k.box(gx+(i-3)*.48,gy-.12,4.86,(.30,.30,.30,.10,.30,.30,.30)[i],.05,.24,0) for i in(0,1,2,4,5,6)],smooth=0))
    lf=[O(PL,lambda k:k.box(-1.0,0,.12,2.0,.10,2.8,.02),smooth=0),O(RS,lambda k:([k.box(-1.0,-.08,z,2.0,.08,.16,0) for z in(.35,1.45,2.6)],k.beam((-.1,-.08,.4),(-1.9,-.08,2.6),.08,.12)),smooth=0),O('haz',lambda k:k.box(-1.0,-.07,1.0,1.9,.03,.30,0),smooth=0)]; [move(q_,T_(gx+2.0,gy,0)@Rz(12)) for q_ in lf]; o+=lf; lf=[O(PL,lambda k:k.box(1.0,0,.12,2.0,.10,2.8,.02),smooth=0),O(RS,lambda k:([k.box(1.0,-.08,z,2.0,.08,.16,0) for z in(.35,1.45,2.6)],k.beam((.1,-.08,.4),(1.9,-.08,2.6),.08,.12)),smooth=0)]; [move(q_,T_(gx-2.0,gy,0)@Rz(-62)) for q_ in lf]; o+=lf
    # cistern with ladder and tap
    cx,cy=-3.2,4.9; o.append(O('conc',lambda k:k.lathe([(1.9,-.02),(1.9,.24),(0,.26)],cx,cy,0,20),smooth=0)); o.append(O(RB,lambda k:k.lathe([(1.55,.24),(1.55,1.1),(1.60,1.14),(1.55,1.18),(1.55,2.2),(1.60,2.24),(1.55,2.28),(1.52,3.4),(.9,3.9),(.34,4.05),(.34,4.25),(0,4.28)],cx,cy,0,24),smooth=30)); o.append(O(RS,lambda k:([k.cyl((cx+s_*.2,cy-1.72,.2),(cx+s_*.2,cy-1.66,3.6),.03,seg=5) for s_ in(1,-1)],[k.cyl((cx-.2,cy-1.70,.5+.33*i),(cx+.2,cy-1.70,.5+.33*i),.022,seg=4) for i in range(10)],k.cyl((cx+1.1,cy-1.1,.75),(cx+1.45,cy-1.55,.75),.07,seg=6)))); o.append(O(RS,lambda k:k.lathe([(.38,0),(.42,.05),(.40,.52),(.36,.50),(.34,.42)],cx+1.55,cy-1.7,0,12),smooth=30)); o.append(O('wat',lambda k:k.lathe([(.37,.42),(0,.42)],cx+1.55,cy-1.7,0,12)))
    # grow beds under a shade cloth
    for bi,bx in enumerate((-9.0,-6.6)):
        by=-4.4; o.append(O('bed',lambda k:([k.box(bx+s_*.92,by,-.02,.10,4.0,.62,.02) for s_ in(1,-1)],[k.box(bx,by+s_*1.96,-.02,1.9,.10,.62,.02) for s_ in(1,-1)]),smooth=0)); o.append(O('soil',lambda k:k.box(bx,by,.0,1.8,3.9,.50,0),smooth=0))
        def plants(k,m):
            for i in range(9):
                for j in range(3):
                    if (i*3+j+bi)%2!=m: continue
                    c=Vector((bx-.58+j*.58,by-1.7+i*.42,.48)); H_=r.uniform(.35,.7) if bi else r.uniform(.22,.38)
                    for a in range(5): t=a/5*math.tau+r.random(); d=Vector((math.cos(t),math.sin(t),0)); sd=Vector((-d.y,d.x,0))*.09; m_=c+d*.17+Vector((0,0,H_*.8)); e=c+d*.34+Vector((0,0,H_*.7)); k.poly([c,m_-sd,e,m_+sd],toward=c+Vector((0,0,9))); k.poly([c,m_-sd,e,m_+sd],toward=c-Vector((0,0,9)))
        o.append(O('leaf',lambda k:plants(k,0),smooth=0)); o.append(O('leaf2',lambda k:plants(k,1),smooth=0))
        if bi: [o.append(ball('tom',(bx+r.uniform(-.7,.7),by+r.uniform(-1.7,1.7),r.uniform(.75,1.0)),.075,6,5)) for _ in range(12)]
    o.append(O('bed',lambda k:[k.box(x,y,0,.13,.13,h,0) for x in(-10.4,-5.3) for y,h in((-6.9,2.2),(-1.9,2.9))],smooth=0))
    for m,x0,x1 in(('shade',-10.5,-7.9),('shade2',-7.9,-5.2)):
        G=7; V_=[];F=[]
        for i in range(G+1):
            for j in range(G+1): u,v=i/G,j/G; V_.append((x0+(x1-x0)*u,-7.0+5.2*v,2.2+.7*v-.42*math.sin(math.pi*u)*(1-.3*v)-.2*math.sin(math.pi*v)))
        for i in range(G):
            for j in range(G): a=i*(G+1)+j; F.append((a,a+G+1,a+G+2,a+1))
        me=bpy.data.meshes.new('sh'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials[m]); [setattr(p,'use_smooth',True) for p in me.polygons]; q=bpy.data.objects.new('sh',me); bpy.context.scene.collection.objects.link(q); d=q.modifiers.new('s','SOLIDIFY'); d.thickness=.03; act(q); bpy.ops.object.modifier_apply(modifier='s'); o.append(q)
    # small life: crates, drums, a bench, lamp posts
    FB.props(); [FB.crate(o,x,y,0,s_,a) for x,y,s_,a in((1.0,-2.4,.8,12),(1.9,-2.6,.8,-8),(1.4,-2.45,.8,30))]; move(o[-2:],T_(0,0,.8)); [FB.barrel(o,x,y,0,a) for x,y,a in((.2,-1.2,0),(9.6,-3.2,20),(10.2,-2.7,50))]; o.append(O(RS,lambda k:[(k.cyl((x,y,0),(x,y,3.2),.06,seg=6),k.box(x,y-.25,3.15,.10,.6,.08,0)) for x,y in((-1.0,-1.4),(3.2,-5.8))])); [o.append(ball('lamp',(x,y-.5,3.10),(.15,.15,.10),8,6)) for x,y in((-1.0,-1.4),(3.2,-5.8))]
    print('NOTE commons',sum(tris(q) for q in o)); finish(id,o,scale=1/25,size=2048,shelf=1024,q=62,tris_max=13000,view=(-.55,-1.5,.75),ao_dist=1.0,ao=.6,cs=6)
def robot(id):
    """the helpful maintenance robot, 2.4 m"""
    TE=paint('sh',(.085,.24,.225),.45,.8,(.36,.36,.34),.010,.18,5,dirt=.45,undermetal=1); TE2=paint('sh2',(.55,.50,.38),.5,.8,(.34,.33,.30),.010,.15,5,dirt=.45,undermetal=1); RS=rusty('rs',(.20,.21,.21),.45,.5,1.6); ST=metal('st',(.55,.56,.56),.28,.35,14,dark=.3); RB=paint('rb',(.022,.022,.024),.8,0,dirt=.35,scale=12); hazard(); glow('eye',(.38,1,.88),1); M_('gl').put((.02,.06,.06),.05,0); metal('br',(.7,.45,.17),.35,.4,20,dark=.3); o=[]
    s=M_('num'); s.put((.62,.56,.42),.6,0)
    # torso: a barrel of plates
    o.append(loft(TE,[(0,1.02,.27,.20),(0,1.10,.34,.25),(0,1.34,.43,.31),(0,1.60,.46,.33),(0,1.78,.40,.30),(0,1.86,.28,.22)],n=4,sub=1)) if 0 else o.append(O(TE,lambda k:(k.box(0,0,1.14,.86,.58,.60,.10),k.box(0,.02,1.72,.70,.50,.14,.05)),smooth=30)); o.append(O(TE2,lambda k:(k.box(0,-.27,1.24,.60,.12,.38,.045),k.box(0,.30,1.16,.62,.22,.54,.06)),smooth=30)); o.append(O(RS,lambda k:(k.box(0,0,.98,.52,.40,.17,.03),k.box(0,-.345,1.30,.24,.03,.24,.01),[k.box(sx*.26,-.335,z,.03,.03,.03,.005) for sx in(1,-1) for z in(1.28,1.55)]),smooth=0)); o.append(O('eye',lambda k:k.lathe([(0,-.372),(.055,-.366)],0,0,1.42,16,'y'))); o.append(O('br',lambda k:k.lathe([(.055,-.362),(.075,-.376),(.085,-.362)],0,0,1.42,18,'y'))); o.append(O('haz',lambda k:k.box(0,-.302,1.155,.70,.012,.06,0),smooth=0))
    o.append(O(RS,lambda k:[k.box(-.20+.10*i,.415,1.24,.05,.02,.34,0) for i in range(5)],smooth=0)); o.append(O(ST,lambda k:[k.cyl((s_*.18,.43,1.66),(s_*.18,.43,1.98),.045,.04,seg=10) for s_ in(1,-1)]))
    # head
    o.append(O(RB,lambda k:[k.lathe([(.12,1.84+.03*i),(.135,1.855+.03*i),(.12,1.87+.03*i)],seg=14) for i in range(3)])); o.append(O(TE2,lambda k:(k.box(0,0,1.93,.50,.42,.36,.09),k.box(0,-.02,2.24,.38,.32,.07,.03)),smooth=30)); o.append(O('gl',lambda k:k.box(0,-.205,2.02,.38,.04,.17,.02),smooth=0)); [o.append(O('eye',lambda k:k.lathe([(0,-.236),(.040,-.232),(.044,-.224)],s_*.095,0,2.105,14,'y'))) for s_ in(1,-1)]; o.append(O('br',lambda k:[k.lathe([(.044,-.222),(.056,-.236),(.062,-.222)],s_*.095,0,2.105,16,'y') for s_ in(1,-1)])); o.append(O(ST,lambda k:([k.lathe([(0,.25),(.075,.25),(.085,.262),(.085,.285),(.05,.30),(0,.30)],0,0,2.10,14,'x')],[k.lathe([(0,-.25),(.075,-.25),(.085,-.262),(.085,-.285),(.05,-.30),(0,-.30)],0,0,2.10,14,'x')],k.cyl((0.12,.06,2.30),(.12,.06,2.52),.010,seg=6),k.cyl((-.10,.08,2.30),(-.10,.08,2.40),.018,seg=8)))); o.append(ball('eye',(.12,.06,2.535),.026,10,7)); o.append(O(RS,lambda k:[k.box(-.09+.045*i,-.215,1.955,.02,.02,.045,0) for i in range(5)],smooth=0))
    for s_ in(1,-1):
        # shoulder, arm, hand
        o.append(O(TE,lambda k:k.box(s_*.60,0,1.50,.30,.40,.30,.08),smooth=30)); o.append(O('haz',lambda k:k.box(s_*.60,-.203,1.56,.24,.012,.07,0),smooth=0)); o.append(O(ST,lambda k:k.cyl((s_*.40,0,1.62),(s_*.50,0,1.62),.10,seg=16))); E=Vector((s_*.70,-.06,1.10)); H=Vector((s_*.66,-.36,.86)); o.append(tube(RS,[(s_*.62,0,1.52),tuple(E)],.066,10,1)); o.append(O(ST,lambda k:k.cyl((E.x-.095,E.y,E.z),(E.x+.095,E.y,E.z),.092,seg=16))); o.append(O('br',lambda k:k.cyl((E.x-.102,E.y,E.z),(E.x+.102,E.y,E.z),.040,seg=10)))
        q=O(TE2,lambda k:(k.box(0,0,-.40,.17,.17,.32,.035),k.box(0,0,-.10,.13,.13,.08,.02)),smooth=30); d=(H-E).normalized(); M=T_(*E)@d.to_track_quat('-Z','Y').to_matrix().to_4x4(); move(q,M); o.append(q); q=O(ST,lambda k:([k.cyl((x*.055,.10,-.06),(x*.055,.105,-.34),.014,seg=6) for x in(1,-1)],k.lathe([(0,-.40),(.075,-.41),(.075,-.45),(0,-.46)],seg=14))); move(q,M); o.append(q)
        q=O(RB,lambda k:[(k.box(x,y,-.56,.042,.050,.12,.012),k.box(x*.86,y*.80,-.655,.036,.042,.11,.012)) for x,y in((-.055,-.045),(0,-.055),(.055,-.045),(0,.06))],smooth=0); move(q,M); o.append(q)
        # leg
        hx=s_*.20; o.append(O(ST,lambda k:k.cyl((hx-.10,0,1.0),(hx+.10,0,1.0),.105,seg=16))); o.append(tube(RS,[(hx,0,1.0),(hx+s_*.02,-.05,.58)],.070,10,1)); o.append(O(TE,lambda k:k.box(hx+s_*.012,-.05,.64,.20,.22,.27,.045),smooth=30)); o.append(O(ST,lambda k:k.cyl((hx+s_*.02-.115,-.05,.555),(hx+s_*.02+.115,-.05,.555),.088,seg=16))); o.append(O(TE2,lambda k:(k.box(hx+s_*.03,.0,.18,.24,.26,.32,.05),k.box(hx+s_*.03,-.135,.42,.16,.05,.16,.02)),smooth=30)); o.append(O(ST,lambda k:[k.cyl((hx+s_*.03+x*.07,.15,.50),(hx+s_*.03+x*.07,.15,.16),.018,seg=8) for x in(1,-1)])); o.append(O(RB,lambda k:k.box(hx+s_*.035,-.05,0,.32,.54,.07,.02),smooth=0)); o.append(O(TE,lambda k:k.prism([(-.24,.07),(.27,.07),(.27,.10),(.12,.20),(-.16,.20),(-.24,.14)],-.14,.14,.025),smooth=20)); move(o[-1],T_(hx+s_*.035,-.05,0)@Rz(-90)); o.append(O('haz',lambda k:k.box(hx+s_*.035,-.318,.075,.27,.012,.045,0),smooth=0))
    o.append(tube(RB,[(-.28,.30,1.62),(-.40,.40,1.50),(-.46,.30,1.24),(-.30,.30,1.14)],.022,7,4)); o.append(tube('br',[(.27,.42,1.30),(.37,.44,1.42),(.40,.30,1.62),(.36,.12,1.78)],.014,6,4))
    print('NOTE robot',sum(tris(q) for q in o)); finish(id,o,size=2048,shelf=768,q=72,tris_max=8000,view=(-.7,-1.5,.25),ao_dist=.2,ao=.6,cs=8)
def modelcore(id):
    """Frontier Empires: a model core, 1:10, its three rings on their own axles"""
    A=(.20,.55,.75); s=M_('str'); st=paint('str',(.10,.12,.14),.34,.35,(.35,.36,.38),.004,.15,30,metal=.8,undermetal=1); dk=paint('dk',(.03,.038,.045),.28,.3,(.25,.26,.28),.004,.1,30,metal=.85,undermetal=1); ac=metal('ac',(.34,.62,.74),.28,.25,40); glow('em',(.30,.80,1),1); br=metal('br',(.75,.5,.2),.3,.3,40); wood('wd',(.75,.5,.35),3,.4,gain=1.6); k10=.1; o=[]; L=lambda m,p,n=32,**k:O(m,lambda q:q.lathe(p,seg=n),**k)
    o.append(L(st,[(3.7,0),(3.66,.10),(3.42,.66),(3.30,.72),(0,.72)],48)); o.append(L(dk,[(3.05,.70),(3.0,.80),(2.72,1.38),(2.60,1.44),(0,1.44)],36)); o.append(L(st,[(2.15,1.40),(2.12,1.55),(1.90,2.9),(1.95,3.0),(1.93,3.12),(1.78,3.2),(1.58,5.4),(1.50,5.55),(1.20,5.58),(1.10,5.30),(0,5.25)],32)); o.append(L('em',[(2.02,2.10),(2.055,2.13),(2.045,2.19),(2.0,2.2)],36)); q=ball('em',(0,0,5.9),(1.0,1.0,1.24),18,12); o.append(q)
    o.append(L(ac,[(3.50,.40),(3.56,.42),(3.54,.50),(3.46,.52)],48))
    # the cage that holds the core
    for i in range(6):
        a=i*60; M=Rz(a); q=[O(st,lambda k:k.prism([(1.75,1.40),(2.75,1.40),(2.60,2.0),(2.30,3.1),(1.95,3.3),(1.78,3.3)],-.27,.27,.05),smooth=0),O(ac,lambda k:k.prism([(2.80,1.55),(2.88,1.58),(2.68,2.35),(2.52,2.75),(2.44,2.72)],-.30,.30,.03),smooth=0),O(dk,lambda k:[k.box(2.32,s_*.30,1.6+j*.30,.5,.05,.12,0) for s_ in(1,-1) for j in range(4)],smooth=0),tube(ac,[(1.45,0,5.5),(1.28,0,6.1),(.92,0,6.85),(.35,0,7.25)],.06,6,3)]; [move(x,M) for x in q]; o+=q
    o.append(L(ac,[(0,7.45),(.16,7.40),(.42,7.28),(.40,7.20),(0,7.16)],18))
    for i in range(8):
        M=Rz(i*45+22.5); q=[O(dk,lambda k:(k.box(4.3,0,0,1.05,.72,.30,.05),k.box(4.3,0,.30,.7,.5,.10,.03)),smooth=0),O(st,lambda k:k.cyl((4.3,0,.38),(4.3,0,1.85),.22,.15,seg=10)),O(br,lambda k:k.lathe([(.17,1.78),(.21,1.82),(.21,1.90),(.15,1.92)],4.3,0,0,12)),ball('em',(4.3,0,2.02),.21,10,7),tube(dk,[(2.95,0,.62),(3.45,0,.80),(3.9,0,.34)],.075,6,3)]; [move(x,M) for x in q]; o+=q
    o.append(O(br,lambda k:[k.cyl((3.36*math.cos(a),3.36*math.sin(a),.66),(3.36*math.cos(a),3.36*math.sin(a),.76),.055,seg=6) for a in[i/24*math.tau for i in range(24)]])); o.append(O(ac,lambda k:[k.box(0,-2.95-.22*j,.74-.24*j if j<3 else 0,1.2,.34,.06,.01) for j in range(3)],smooth=0)); o.append(O('dk' if 0 else dk,lambda k:(k.box(0,-2.62,1.40-.6,.86,.10,.60,.02),),smooth=0)); o.append(L('wd',[(5.1,-.42),(5.25,-.40),(5.25,-.16),(5.1,-.02),(0,-.0)],56))
    b=join(o,'base'); P=[b]
    for i,(R,t,z,ti,m) in enumerate(((2.0,.09,4.45,.28,ac),(2.55,.085,5.25,-.45,'em'),(1.75,.075,6.4,.75,ac))):
        q=[O(m,lambda k:[k.poly([((R+t*math.cos(b_))*math.cos(a_),(R+t*math.cos(b_))*math.sin(a_),t*1.5*math.sin(b_)) for a_,b_ in((u0,v0),(u1,v0),(u1,v1),(u0,v1))],away=(R*math.cos((u0+u1)/2),R*math.sin((u0+u1)/2),0),smooth=True) for u0,u1 in[(j/52*math.tau,(j+1)/52*math.tau) for j in range(52)] for v0,v1 in[(v/6*math.tau,(v+1)/6*math.tau) for v in range(6)]]),O(br,lambda k:[k.box((R+.02)*math.cos(a),(R+.02)*math.sin(a),-.16,.20,.20,.32,.03) for a in[j/(3+i)*math.tau for j in range(3+i)]],smooth=0)]
        w=join(q,'ring_%d'%(i+1)); w.data.transform(Matrix.Rotation(ti,4,'X')); w.location=(0,0,z); P.append(w)
    bpy.context.view_layer.update(); print('NOTE core',[tris(q) for q in P])
    for q in P: q.data.transform(Matrix.Scale(.1,4)); q.location*=.1
    bpy.context.view_layer.update(); finish(id,P,size=1024,shelf=768,q=74,tris_max=13000,parts=True,view=(-.7,-1.5,.5),ao_dist=.12,ao=.55,cs=8)
def wreck(id):
    """the car you repair: rust, two wheels gone, broken windscreen"""
    s=M_('body'); n=s.noise(1.8,8,rough=.72); f=s.noise(9,6,rough=.7); t=s.pic(KT+'rusty_metal_04.webp',.9); z=s.n('SeparateXYZ',{0:s.pos()}).outputs[2]; k=s.math('ADD',s.ramp(n,.40,.62),s.ramp(z,.62,.34,0,.55)); k=s.math('ADD',s.math('MULTIPLY',k,s.ramp(f,.25,.6,.7,1.2)),s.math('MULTIPLY',s.edge(.02),.5)); q=s.ramp(k,.45,.62); s.put(s.mix(q,s.mix(1,(.26,.085,.055),s.ramp(f,.3,.7,.75,1.15),'MULTIPLY'),s.mix(1,t,(1.1,.9,.8),'MULTIPLY')),s.ramp(q,0,1,.48,.92),0,bump=q,h=-.004)
    RS=rusty('rs',(.16,.15,.14),.85,.7,1.2); s=M_('gl'); v=s.n('TexVoronoi',{'Vector':s.pos(),'Scale':7},feature='DISTANCE_TO_EDGE').outputs[0]; s.put(s.mix(s.ramp(v,.002,.011,.55,0),s.mix(s.ramp(s.noise(3,6),.4,.7,0,.75),(.035,.055,.06),(.22,.18,.13)),(.62,.68,.68)),s.ramp(s.noise(5,5),.3,.7,.08,.5),0); plain('dark',(.012,.012,.013),.95); s=M_('rub'); s.put(s.mix(s.ramp(s.noise(6,6,rough=.7),.4,.7,0,.7),(.02,.02,.021),(.15,.12,.085)),.92,0); M_('lampw').put((.62,.58,.46),.15,0); M_('lampr').put((.35,.02,.015),.2,0); cloth('seat',(.20,.13,.09),scale=2.4,h=2); FB.planks('brick',(.30,.11,.07),'x','z',.2,.5,(.40,.28,.22)); FB.planks('pl',(.34,.25,.16),'y','x',.2,.5,(.45,.38,.30)); r=random.Random(6); o=[]
    # body: half-width sections front to back; -Y is the nose
    S_=[(-1.80,.42,.66,.66,.70),(-1.72,.36,.80,.74,.80),(-1.2,.32,.86,.83,.88),(-.52,.30,.90,.86,.93),(.0,.30,.92,.86,.95),(.75,.30,.90,.86,.95),(1.30,.32,.86,.84,.92),(1.68,.38,.80,.80,.86),(1.79,.46,.72,.72,.80)]     # y, belly z, half width, half width at top, deck z
    def shell(k):
        def ring(q): y,b,w,wt,h=q; return [(0,y,b),(w*.86,y,b),(w,y,b+.10),(w*1.0,y,(b+h)/2+.06),(wt,y,h-.05),(wt*.90,y,h),(0,y,h+.025)]
        P=[]; 
        for a,b in zip(S_,S_[1:]):
            for j in range(3): t=j/3; P.append(tuple(a[i]+(b[i]-a[i])*t for i in range(5)))
        P.append(S_[-1]); 
        for a,b in zip(P,P[1:]):
            ra,rb=ring(a),ring(b); ym=(a[0]+b[0])/2
            for i in range(len(ra)-1):
                if min(abs(ym+1.15),abs(ym-1.15))<.42 and i in(0,1,2): continue        # wheel arches
                if min(abs(ym+1.15),abs(ym-1.15))<.24 and i==3: pass
                if i==5 and -.62<ym<.95: continue                                    # open cabin
                for s_ in(1,-1): k.poly([(s_*p[0],p[1],p[2]) for p in(ra[i],rb[i],rb[i+1],ra[i+1])],away=(0,ym,.6),smooth=True)
        for q in(P[0],P[-1]): R=ring(q); k.poly([(-p[0],p[1],p[2]) for p in R[::-1]][:-1]+[p for p in R],toward=(0,q[0]*99,.6))
    b=O('body',shell,smooth=38); d=b.modifiers.new('s','SOLIDIFY'); d.thickness=.03; act(b); bpy.ops.object.modifier_apply(modifier='s'); 
    for v in b.data.vertices:      # dents: a hard one on the left wing, a soft roof
        p=v.co; 
        for c,R,D in(((.82,-1.35,.72),.34,(-.13,.05,-.05)),((-.86,.45,.62),.40,(.09,0,0)),((.2,-1.1,.92),.4,(0,0,-.05))): w=max(0,1-(p-Vector(c)).length/R); v.co=v.co+Vector(D)*w*w*(3-2*w)
    o.append(b)
    # cabin: pillars and roof
    F0,F1,R1,R0=(-.62,.95),(-.08,1.34),(.72,1.33),(1.12,.95)       # (y,z)
    for s_ in(1,-1):
        for (y0,z0),(y1,z1),w0,w1 in((F0,F1,.80,.64),(R0,R1,.79,.62)): o.append(tube('body',[(s_*w0,y0,z0-.02),(s_*(w0+w1)/2*1.02,(y0+y1)/2,(z0+z1)/2+.02),(s_*w1,y1,z1)],.034,6,2))
        o.append(tube('body',[(s_*.80,.36,.93),(s_*.65,.34,1.36)],.030,6,1)); o.append(tube('body',[(s_*.64,-.08,1.325),(s_*.655,.3,1.335),(s_*.62,.72,1.315)],.032,6,2))
        # doors: seams and handles
        o.append(O('dark',lambda k:[k.box(s_*.905,y,.42,.012,.014,.46,0) for y in(-.60,.36,.92)],smooth=0)); o.append(O(RS,lambda k:[k.box(s_*.925,y,.80,.02,.14,.025,.004) for y in(.20,.80)],smooth=0))
        # sills, arches
        for y0 in(-1.15,1.15): o.append(tube('body',[(s_*.895*(1 if y0<0 else .985),y0+.44*math.cos(t),.36+.42*math.sin(t)) for t in[math.radians(a) for a in range(0,181,20)]],.026,5,1)); o.append(O('dark',lambda k:[k.poly([(s_*.55,y0+.43*math.cos(t),.34+.41*math.sin(t)),(s_*.55,y0+.43*math.cos(t+.35),.34+.41*math.sin(t+.35)),(s_*.88,y0+.43*math.cos(t+.35),.34+.41*math.sin(t+.35)),(s_*.88,y0+.43*math.cos(t),.34+.41*math.sin(t))],toward=(s_*.7,y0,.3)) for t in[i*.349 for i in range(9)]]+[k.poly([(s_*.55,y0+.43*math.cos(t),.34+.41*math.sin(t)) for t in[i*.349 for i in range(10)]],toward=(s_*9,y0,.4))],smooth=0))
    ro=O('body',lambda k:[k.poly([(x0,y0,z(x0,y0)),(x1,y0,z(x1,y0)),(x1,y1,z(x1,y1)),(x0,y1,z(x0,y1))],toward=(0,.3,99),smooth=True) for x0,x1 in[(-.63+.21*i,-.42+.21*i) for i in range(6)] for y0,y1 in[(-.08+.16*j,.08+.16*j) for j in range(5)] for z in(lambda x,y:1.40-.10*(x/.63)**2-.10*((y-.3)/.45)**2*.6-.045*math.exp(-((x-.15)**2+(y-.2)**2)/.05),)]); d=ro.modifiers.new('s','SOLIDIFY'); d.thickness=.03; act(ro); bpy.ops.object.modifier_apply(modifier='s'); o.append(ro)
    # glass: cracked windscreen with a corner gone, back and side windows partly there
    o.append(O('gl',lambda k:([k.poly([(-.77,-.605,.965),(.35,-.605,.965),(.18,-.42,1.10),(.42,-.28,1.20),(.60,-.10,1.325),(-.62,-.10,1.325)],toward=(0,s_*-99,1+s_*9)) for s_ in(1,-1)],[k.poly([(-.76,1.10,.965),(.76,1.10,.965),(.60,.735,1.315),(-.60,.735,1.315)],toward=(0,s_*99,1+s_*9)) for s_ in(1,-1)],[k.poly([(-.80,.40,.95),(-.80,1.02,.95),(-.635,.74,1.30),(-.655,.40,1.33)],toward=(s_*99,.6,1)) for s_ in(1,-1)],[k.poly([(.80,.40,.95),(.80,.75,.95),(.74,.60,1.08),(.76,.40,1.03)],toward=(s_*99,.6,1)) for s_ in(1,-1)]),smooth=0))
    o.append(O('dark',lambda k:k.box(0,.25,.40,1.56,1.7,.04,0),smooth=0)); o.append(O('seat',lambda k:([k.box(s_*.36,.05,.50,.52,.50,.20,.05) for s_ in(1,-1)],[k.box(s_*.36,.33,.62,.50,.14,.56,.05) for s_ in(1,-1)],k.box(0,.82,.52,1.3,.46,.20,.05)),smooth=30)); o.append(O('dark',lambda k:k.box(0,-.46,.70,1.5,.22,.24,.04),smooth=0)); o.append(tube('dark',[(-.36+.16*math.cos(a),-.27-.04*math.sin(a),.90+.15*math.sin(a)) for a in[i/14*math.tau for i in range(14)]],.014,5,1,closed=True))
    # nose and tail
    o.append(O('dark',lambda k:(k.box(0,-1.795,.50,.86,.03,.17,.01),),smooth=0)); o.append(O(RS,lambda k:([k.box(0,-1.815,.52+.045*i,.84,.02,.014,0) for i in range(4)],k.box(0,1.86,.40,1.66,.12,.15,.04)),smooth=0)); q=O(RS,lambda k:k.box(0,0,0,1.70,.12,.15,.04),smooth=0); move(q,T_(.02,-1.90,.33)@Ry(-5)); o.append(q); [o.append(O(RS,lambda k:k.lathe([(.085,-.01),(.115,-.025),(.115,.03)],s_*.60,-1.80,.60,14,'y'))) for s_ in(1,-1)]; o.append(O('lampw',lambda k:k.lathe([(0,-.028),(.05,-.022),(.088,-.005)],-.60,-1.80,.60,14,'y'))); o.append(O('dark',lambda k:k.lathe([(0,.02),(.088,-.0)],.60,-1.80,.60,14,'y'))); o.append(O('lampr',lambda k:[k.box(s_*.62,1.80,.62,.26,.05,.12,.02) for s_ in(1,-1)],smooth=0))
    # bonnet, ajar
    # wheels: two at the back; the front stands on bricks and planks
    for s_,y,fl in((1,1.15,0),(-1,1.15,1)): w=[O('rub',lambda k:k.lathe([(.22,-.10),(.33,-.115),(.365,-.08),(.37,0),(.365,.08),(.33,.115),(.22,.10)],0,0,0,22,'x')),O(RS,lambda k:(k.lathe([(.225,.10),(.215,.06),(.12,.03),(.10,.08),(0,.09)],0,0,0,18,'x'),k.lathe([(.225,-.10),(.215,-.06),(0,-.05)],0,0,0,18,'x')))]; [move(q,T_(s_*.80,y,.355 if not fl else .33)@(Rz(180) if s_<0 else Rz(0))) for q in w]; o+=w
    o.append(O(RS,lambda k:[(k.lathe([(0,-.05),(.13,-.05),(.13,.0),(.05,.02),(.05,.06),(0,.06)],s_*.74,-1.15,.36,14,'x')) for s_ in(1,-1)])); o.append(O('brick',lambda k:[k.box(s_*.60+(.02 if j%2 else -.02),-1.02+.02*j,j*.095,.24 if j%2 else .40,.40 if j%2 else .22,.09,.008) for s_ in(1,-1) for j in range(3)],smooth=0)); 
    M=T_(0,0,.012)@Ry(2.2); [move(q,M) for q in o if q.data.materials[0].name!='brick']
    # weeds growing through
    plain('weed',(.17,.20,.065),.9); FB_=[(.95,-1.5),(-.9,-1.35),(-.98,.2),(.98,.4),(-.6,1.9),(.4,-2.0),(.7,1.75),(1.0,-.6)]; k=K('w'); k.set(mat='weed'); FB.tufts(k,FB_,r,.34); o.append(k.build(smooth=False))
    print('NOTE wreck',sum(tris(q) for q in o)); finish(id,o,size=2048,shelf=1024,q=66,tris_max=12000,view=(-.95,-1.5,.55),ao_dist=.35,ao=.6,cs=6)
def folk(id):
    """the park's guests and its janitor as painted wooden pegs"""
    wood('peg',(1.25,.98,.66),9,.45,gain=1.7); r=random.Random(3); C=dict(red=(.50,.035,.03),blue=(.05,.14,.36),teal=(.03,.25,.25),yellow=(.74,.42,.05),green=(.05,.26,.09),cream=(.78,.68,.48),navy=(.025,.035,.08),pink=(.72,.24,.28),black=(.025,.022,.022),brown=(.16,.07,.03),grey=(.42,.42,.40),orange=(.76,.22,.03),white=(.82,.80,.74),ginger=(.52,.16,.03),blond=(.70,.45,.14)); [painted_wood(k,v,9,wear=.7,r=.0012) for k,v in C.items()]; [painted_wood('sk%d'%i,c,9,.45,wear=.3,r=.0012,show=.12) for i,c in enumerate(((.72,.44,.28),(.40,.20,.10),(.17,.075,.035),(.62,.36,.20)))]; plain('eye',(.015,.012,.012),.25); o=[]; L=lambda m,p,x,y,n=18,**k:O(m,lambda q:q.lathe(p,x,y,0,n),**k)
    F_=[('red','navy','brown','sk0','cap','yellow'),('teal','cream','black','sk2','bun',None),('yellow','blue','ginger','sk0','pig',None),('blue','brown','grey','sk3','bald',None),('green','navy','black','sk1','curly',None),('pink','teal','blond','sk0','long',None),('cream','green','brown','sk1','hat','red'),('red','grey','black','sk2','short',None),('orange','navy','white','sk3','janitor','white')]
    for i,(top,bot,hair,sk,kind,xt) in enumerate(F_):
        x=(i%5-2)*.078+(.039 if i>4 else 0); y=(-.045 if i<5 else .045); h=(1,.96,.74,1,1.03,.95,.80,1,1.05)[i]; z=lambda v:v*h
        o.append(L(bot,[(0,0),(.0245,0),(.026,.002),(.026,z(.030)),(.0235,z(.045))],x,y)); o.append(L(top,[(.0236,z(.045)),(.0268,z(.047)),(.0262,z(.060)),(.0215,z(.080)),(.013,z(.090)),(.0095,z(.092)),(0,z(.092))],x,y)); c=(x,y,z(.092)+.019); o.append(ball(sk,c,(.0205,.0205,.0215),18,12)); [o.append(ball('eye',(x+s_*.0072,y-.0193,c[2]+.002),(.0021,.0014,.0029),7,5)) for s_ in(1,-1)]; o.append(ball(sk,(x,y-.0205,c[2]-.0035),.0024,6,5)); [o.append(tube(top,[(x+s_*.0195,y,z(.078)),(x+s_*.0285,y-.004,z(.062)),(x+s_*.0265,y-.013,z(.050))],[.0065,.0062,.0052],8,2)) for s_ in(1,-1)]; [o.append(ball(sk,(x+s_*.0262,y-.0155,z(.048)),.0055,8,6)) for s_ in(1,-1)]
        def cap(m,front=.15,lo=-.2,R=1.06):
            q=ball(m,c,(.0205*R,.0205*R,.0215*R),18,12); bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if (f.calc_center_median().z-c[2])/.0215<(lo if f.calc_center_median().y>c[1]-.004 else front+.35)],context='FACES'); bm.to_mesh(q.data); bm.free(); d=q.modifiers.new('s','SOLIDIFY'); d.thickness=.0012; act(q); bpy.ops.object.modifier_apply(modifier='s'); o.append(q)
        if kind!='bald': cap(hair,lo=-.45 if kind in('long','curly') else -.15)
        if kind=='bald': cap(hair,front=9,lo=-.2,R=1.03); bm=0; o.append(tube(hair,[(x-.0085,y-.0205,c[2]-.0065),(x,y-.0222,c[2]-.0055),(x+.0085,y-.0205,c[2]-.0065)],[.0008,.0022,.0008],6,2))
        if kind=='bun': o.append(ball(hair,(x,y+.004,c[2]+.024),.0095,10,7))
        if kind=='pig': [(o.append(ball(hair,(x+s_*.0225,y+.004,c[2]+.004),(.0065,.0065,.010),8,6)),o.append(ball('red',(x+s_*.0205,y+.004,c[2]+.011),.0032,7,5))) for s_ in(1,-1)]
        if kind=='curly': [o.append(ball(hair,(c[0]+.019*math.cos(a)*math.cos(b),c[1]+.004+.019*math.sin(a)*math.cos(b),c[2]+.006+.019*math.sin(b)),.0068,7,5)) for a,b in[(math.radians(q),math.radians(w)) for q,w in((0,10),(45,15),(90,10),(135,15),(180,10),(-35,42),(20,48),(75,45),(130,48),(190,45),(-90,62),(90,78))]]
        if kind=='long': o.append(tube(hair,[(x,y+.012,c[2]+.010),(x,y+.020,c[2]-.008),(x,y+.018,c[2]-.030)],[.014,.0135,.007],10,3))
        if kind in('cap','janitor'): o.append(L(xt,[(.0222,c[2]+.005),(.0226,c[2]+.007),(.0205,c[2]+.018),(.011,c[2]+.0255),(0,c[2]+.027)],x,y)); q=O(xt,lambda k:k.lathe([(0,0),(.0165,0),(.0168,.0009),(.016,.0018),(0,.0018)],0,0,0,16)); move(q,T_(x,y-.018,c[2]+.006)@Rx(8)@Matrix.Diagonal((1,.8,1,1))); o.append(q)
        if kind=='hat': o.append(L(xt,[(0,c[2]+.010),(.034,c[2]+.0085),(.0345,c[2]+.010),(.0205,c[2]+.012),(.0185,c[2]+.024),(.009,c[2]+.027),(0,c[2]+.0265)],x,y,20)); o.append(L('cream',[(.0212,c[2]+.0118),(.0216,c[2]+.013),(.0208,c[2]+.0165),(.0200,c[2]+.017)],x,y,20))
        if kind=='janitor':
            o.append(L('yellow',[(.0252,z(.066)),(.0258,z(.0665)),(.0250,z(.0705)),(.0240,z(.0705))],x,y)); o.append(L('white',[(.0270,z(.054)),(.0274,z(.0545)),(.0270,z(.0585)),(.0262,z(.0585))],x,y)); B=Vector((x+.034,y-.018,0)); o.append(tube('peg',[B+Vector((.010,-.006,.016)),B+Vector((-.004,.003,.105))],.0018,7,1)); o.append(O('blond',lambda k:k.prism([(-.016,0),(.016,0),(.009,.018),(-.009,.018)],-.005,.005,.001),smooth=0)); move(o[-1],T_(*(B+Vector((.0115,-.007,.0))))); o.append(O('red',lambda k:k.box(0,0,0,.021,.012,.0025,.0005),smooth=0)); move(o[-1],T_(*(B+Vector((.0113,-.0068,.0125)))))
        if kind=='pig': o.append(tube('peg',[(x+.0262,y-.0175,.034),(x+.0262,y-.0185,.150)],.0007,5,1)); o.append(ball('red',(x+.0262,y-.0185,.166),(.0135,.0135,.0165),14,10))
        if kind=='hat': q=O('peg',lambda k:k.lathe([(0,-.016),(.0062,0)],0,0,0,10)); move(q,T_(x-.0265,y-.0205,z(.056)+.012)); o.append(q); o.append(ball('pink',(x-.0265,y-.0205,z(.056)+.0155),.0075,10,7))
    print('NOTE folk',sum(tris(q) for q in o)); finish(id,o,size=1024,shelf=512,q=74,tris_max=7500,view=(-.45,-1.5,.55),ao_dist=.02,ao=.6,cs=8)
def lamp(id):
    k=whole('createParkLamp',lambda o:[q for q in o if 'pool' not in q.name],size=1024,shelf=512,view=(-.9,-1.5,.2)); k(id)
def coaster(id):
    """Meteor Chase: the park's own circuit, rebuilt with real rails, ties, bents and a chain lift. Three's (x,y,z) is our (x,-z,y)"""
    wt=lambda n:paint('w_'+n,tuple(min(1,q*1.12) for q in srgb(PAINT[n])),.40,.55,(.30,.27,.23),.010,.12,5,dirt=.38); TE,RED,YEL,CRM,BLU=[wt('paint'+n) for n in('Teal','Red','Yellow','Cream','Blue')]; DK=paint('w_steelDark',(.035,.043,.047),.42,.5,(.30,.29,.27),.008,.2,7,metal=.35,dirt=.25,undermetal=1); GV=metal('gv',(.46,.48,.48),.40,.35,9,dark=.2); RAIL=metal('rail',(.62,.63,.62),.28,.35,9,dark=.12); RB=paint('rub',(.018,.018,.019),.85,0,dirt=.3); glow('w_lamp',(1,.78,.42),1); s=M_('conc'); t=s.pic(RT+'concrete.webp',.33); s.put(s.mix(1,s.mix(1,t,(2.0,1.88,1.68),'MULTIPLY'),s.ramp(s.noise(1.2,6,rough=.7),.35,.7,.72,1.08),'MULTIPLY'),.88,0); image('sgn',TMP+'/sg_meteor.png',.45)
    LAY=[(-4.6,1.55,5.05),(0,1.55,5.15),(4.55,1.62,5.0),(6.55,3.15,2.4),(6.85,5.95,-.6),(5.35,8.55,-3.4),(2.35,9.15,-4.85),(-1.0,5.6,-4.55),(-3.4,2.05,-2.95),(-4.2,3.6,-.4),(-2.6,4.85,1.85),(.65,2.95,3.0),(3.4,2.6,1.4),(2.0,2.2,-1.4),(-1.2,2.0,-1.85),(-3.6,1.9,.6),(-5.65,1.7,3.0)]; P=[Vector((x,-z,y)) for x,y,z in LAY]; n=len(P)
    def cat(u):
        u=(u%1)*n; i=int(u); t=u-i; a,b,c,d=(P[(i+j)%n] for j in(-1,0,1,2)); return .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
    D=[cat(i/2400) for i in range(2401)]; L=[0]; [L.append(L[-1]+(b-a).length) for a,b in zip(D,D[1:])]; T=L[-1]; import bisect
    def at(q): 
        q=(q%1)*T; i=min(2399,max(0,bisect.bisect_left(L,q)-1)); f=(q-L[i])/max(1e-9,L[i+1]-L[i]); return D[i].lerp(D[i+1],f)
    def frame(q):
        p=at(q); f=(at(q+.004)-at(q-.004)).normalized(); r_=f.cross(Vector((0,0,1))).normalized(); u=r_.cross(f); h=lambda v:math.atan2(v.y,v.x); a=(at(q+.018)-at(q+.010)).normalized(); b=(at(q-.010)-at(q-.018)).normalized(); d=h(a)-h(b); d=math.atan2(math.sin(d),math.cos(d)); bk=max(-.75,min(.75,-d*1.5)); R=Matrix.Rotation(bk,3,f); return p,f,R@r_,R@u
    o=[]; NS=132; F=[frame(i/NS) for i in range(NS)]; print('NOTE track',round(T,1))
    for s_ in(1,-1): o.append(tube(RAIL,[p+r_*s_*.43 for p,f,r_,u in F],.055,5,1,closed=True))
    o.append(tube(TE,[p-u*.50 for p,f,r_,u in F],.14,7,1,closed=True)); q=K('tie'); q.set(mat=DK); NT=70
    for i in range(NT):
        p,f,r_,u=frame((i+.5)/NT); M=Matrix((r_,f,u)).transposed().to_4x4(); M.translation=p
        with K._P(q,q.stack[-1]@M):
            q.prism([(-.52,-.06),(.52,-.06),(.52,-.13),(.16,-.42),(-.16,-.42),(-.52,-.13)],-.045,.045,0)
    o.append(q.build(smooth=False))
    # bents: two raked legs wherever the track stands clear of itself
    q=[]; feet=[]; m=0
    for i in range(26):
        p,f,r_,u=frame((i+.35)/26); top=p-u*.60
        if p.z<1.75 and -5<p.x<4.6 and p.y<-3: continue
        h=Vector((r_.x,r_.y,0)); h=h.normalized() if h.length>.2 else Vector((1,0,0)); sp=.35+top.z*.17; legs=[top+h*s_*sp for s_ in(1,-1)]; bad=False
        for lg in legs:
            for j in range(120):
                a=at(j/120)
                if a.z<p.z-.8:
                    t=(top.z-a.z)/max(.1,top.z); c=top.lerp(Vector((lg.x,lg.y,0)),t); bad|=(Vector((c.x-a.x,c.y-a.y))).length<.85
        if bad: legs=[top]
        if bad and any((Vector((top.x-a.x,top.y-a.y))).length<.9 and a.z<p.z-.8 for a in[at(j/120) for j in range(120)]): continue
        for lg in legs: b=Vector((lg.x,lg.y,.22)); q.append((top,b,.085 if p.z<5 else .115)); feet.append(b)
        if len(legs)==2 and top.z>2.4: 
            for t in((.45,.78) if top.z>5 else (.6,)): q.append((top.lerp(Vector((legs[0].x,legs[0].y,.22)),t),top.lerp(Vector((legs[1].x,legs[1].y,.22)),t),.045))
        m+=1
    o.append(O(DK,lambda k:[k.cyl(a,b,R,seg=8 if R>.05 else 5,caps=False) for a,b,R in q])); o.append(O('conc',lambda k:[k.box(b.x,b.y,0,.62,.62,.24,.03) for b in feet],smooth=0)); o.append(O(GV,lambda k:[k.box(b.x,b.y,.24,.34,.34,.03,0) for b in feet],smooth=0)); print('NOTE bents',m,len(feet))
    # lift chain, catwalk with a handrail up the hill, drive house at the top
    CH=[frame(.175+.14*i/20) for i in range(21)]; o.append(tube(GV,[p-u*.02 for p,f,r_,u in CH],.035,5,1)); w=K('cat'); w.set(mat=GV); PT=[]
    for i in range(27):       # stair treads beside the lift, level whatever the track does, each on a bracket from the spine
        p,f,r_,u=frame(.180+.128*i/26); h=Vector((f.y,-f.x,0)).normalized(); fl=Vector((f.x,f.y,0)).normalized(); c=p+h*.98+Vector((0,0,-.22)); q=[c+h*a_+fl*b_ for a_,b_ in((-.26,-.13),(.26,-.13),(.26,.13),(-.26,.13))]; w.poly(q,toward=c+Vector((0,0,9))); w.poly(q,toward=c-Vector((0,0,9))); w.cyl(p-u*.45,c+h*.24,.026,seg=4,caps=False); PT.append(c+h*.27)
        if i%2==0: w.cyl(PT[-1],PT[-1]+Vector((0,0,1.0)),.018,seg=4,caps=False)
    for z in(.5,1.0):
        for a_,b_ in zip(PT[::2],PT[2::2]): w.cyl(a_+Vector((0,0,z)),b_+Vector((0,0,z)),.018,seg=4,caps=False)
    o.append(w.build(smooth=False)); p,f,r_,u=frame(.328); hx=p-r_*1.25; o.append(O(TE,lambda k:k.box(hx.x,hx.y,p.z-.35,1.3,1.1,.85,.06),smooth=0)); o.append(O(DK,lambda k:(k.box(hx.x,hx.y,p.z+.50,1.5,1.3,.10,.02),k.box(hx.x,hx.y,p.z-.47,1.7,1.5,.12,.02)),smooth=0)); o.append(ball('w_lamp',(hx.x,hx.y,p.z+.70),.13,10,7)); o.append(O(DK,lambda k:[k.cyl((hx.x+a*.6,hx.y+b*.5,p.z-.4),(hx.x+a*1.0,hx.y+b*.8,.2),.075,seg=7,caps=False) for a in(1,-1) for b in(1,-1)])); o.append(O('conc',lambda k:[k.box(hx.x+a*1.0,hx.y+b*.8,0,.5,.5,.24,.03) for a in(1,-1) for b in(1,-1)],smooth=0))
    # station: two platforms, striped roof, gates, sign
    X=-.4; o.append(O('conc',lambda k:(k.box(X,-1.0-4.1,0,9.2,4.3,.20,.05),k.box(X,-3.75,.2,6.6,1.1,1.22,.04),k.box(X,-6.45,.2,6.6,1.1,1.22,.04)),smooth=0)); o.append(O(DK,lambda k:([k.box(X,y,1.42,6.9,1.35,.14,.03) for y in(-3.75,-6.45)],[k.box(x,y,1.56,.13,.13,2.86,.02) for x in(-3.5,-1.1,1.3,3.7) for y in(-3.30,-6.90)],k.box(X,-5.1,4.40,7.5,.12,.20,.02),[k.box(X,y,4.36,7.5,.12,.18,.02) for y in(-3.30,-6.90)],[k.box(x,-5.1,4.34,.12,3.9,.16,.02) for x in(-3.5,-1.1,1.3,3.7)]),smooth=0)); o.append(O(YEL,lambda k:[k.box(X,y,1.56,6.9,.13,.05,.01) for y in(-4.36,-5.84)],smooth=0))
    for i in range(10): o.append(O(CRM if i%2 else TE,lambda k:k.prism([(-7.25,4.56),(-5.1,4.98),(-2.95,4.56),(-2.95,4.50),(-5.1,4.92),(-7.25,4.50)],X-3.75+i*.75,X-3.0+i*.75,0),smooth=0)); move(o[-1],Matrix(((0,1,0,0),(1,0,0,0),(0,0,1,0),(0,0,0,1))))
    for q_ in o[-10:]: bm=bmesh.new(); bm.from_mesh(q_.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(q_.data); bm.free()
    o.append(O(YEL,lambda k:[k.box(x+s_*.38,-5.92,1.72,.66,.05,.85,.012) for x in(-2.6,0,2.6) for s_ in(1,-1)],smooth=0)); o.append(O(DK,lambda k:([k.box(x+s_*.78,-5.92,1.56,.08,.08,1.15,.01) for x in(-2.6,0,2.6) for s_ in(1,-1)],k.box(X,-7.16,4.60,4.0,.10,.86,.02)),smooth=0)); o.append(decal_('sgn',X,-7.215,5.03,3.8,.72)); o.append(O('w_lamp',lambda k:[k.box(X-1.8+i*.4,-7.23,z,.06,.03,.06,0) for i in range(10) for z in(4.62,5.40)],smooth=0))
    o.append(O(CRM,lambda k:k.box(-3.3,-6.45,1.56,.9,.6,.95,.04),smooth=0)); o.append(O(DK,lambda k:k.prism([(-6.80,2.50),(-6.15,2.50),(-6.15,2.62),(-6.72,2.56)],-3.72,-2.88,0),smooth=0)); q=o[-1]; move(q,Matrix(((0,1,0,0),(1,0,0,0),(0,0,1,0),(0,0,0,1)))); bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(q.data); bm.free(); [o.append(ball(m,(-3.55+.22*i,-6.66,2.60),(.045,.045,.03),8,5)) for i,m in enumerate((RED,'w_lamp',YEL))]
    o.append(O('conc',lambda k:[k.box(2.3,-7.15-.30*j,0,1.4,.34,1.30-.26*j-.0,.01) for j in range(5)],smooth=0)); o.append(O(GV,lambda k:[(k.cyl((2.3+s_*.7,-7.05,2.35),(2.3+s_*.7,-8.5,1.05),.022,seg=5),[k.cyl((2.3+s_*.7,-7.10-.68*j,1.2-.58*j),(2.3+s_*.7,-7.10-.68*j,2.30-.61*j),.020,seg=5) for j in range(3)]) for s_ in(1,-1)]))
    base_=join(o,'base'); A=[base_]
    for ci,sh in enumerate((RED,BLU)):
        c=[loft(sh,[(-1.05,.34,.50,.26),(-.6,.38,.56,.30),(.5,.40,.57,.31),(.95,.40,.50,.28),(1.25,.38,.34,.22),(1.52,.34,.12,.10)] if ci==0 else [(-1.05,.34,.50,.26),(-.6,.38,.56,.30),(.5,.40,.57,.31),(1.0,.38,.52,.28),(1.10,.38,.46,.24)],n=14,sub=2)]
        bm=bmesh.new(); bm.from_mesh(c[0].data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().z>.52 and -.85<f.calc_center_median().y<.98 and abs(f.calc_center_median().x)<.50],context='FACES'); bm.to_mesh(c[0].data); bm.free(); d=c[0].modifiers.new('s','SOLIDIFY'); d.thickness=.03; act(c[0]); bpy.ops.object.modifier_apply(modifier='s')
        c.append(O(DK,lambda k:(k.box(0,0,-.04,.94,2.05,.16,.03),k.box(0,0,.18,.94,1.75,.05,0)),smooth=0)); c.append(O(CRM,lambda k:[k.box(s_*.575,0,.44,.02,1.7,.06,0) for s_ in(1,-1)],smooth=0))
        for y in(-.42,.46):
            for s_ in(1,-1): c.append(O(DK,lambda k:(k.box(s_*.24,y,.36,.40,.44,.14,.04),k.box(s_*.24,y+.24,.42,.40,.12,.66,.04),k.box(s_*.24,y+.24,1.10,.22,.10,.14,.03)),smooth=30)); c.append(tube(YEL,[(s_*.24-.13,y+.20,1.06),(s_*.24-.13,y-.06,1.06),(s_*.24-.09,y-.16,.74),(s_*.24+.09,y-.16,.74),(s_*.24+.13,y-.06,1.06),(s_*.24+.13,y+.20,1.06)],.028,6,2))
        c.append(O(RB,lambda k:[(k.cyl((s_*.38,y,.02),(s_*.48,y,.02),.12,seg=12),k.cyl((s_*.44,y,-.20),(s_*.52,y,-.20),.08,seg=10)) for s_ in(1,-1) for y in(-.75,.75)])); c.append(O(GV,lambda k:[k.box(s_*.53,0,-.22,.05,1.7,.26,.01) for s_ in(1,-1)],smooth=0)); (c.append(ball('w_lamp',(0,-1.50,.36),.055,8,6)) if ci==0 else 0); c.append(tube(GV,[(0,1.02,.02),(0,1.30,.02)],.04,6,1))
        w=join(c,'car_%d'%(ci+1)); p,f,r_,u=frame(.045-ci*2.6/T); M=Matrix((r_,-f,u)).transposed().to_4x4(); w.data.transform(M@T_(0,0,.14)); w.location=p; A.append(w)
    bpy.context.view_layer.update(); print('NOTE coaster',[tris(q) for q in A]); finish(id,A,size=2048,shelf=1024,q=56,oq=45,tris_max=15000,parts=True,view=(.55,-1.5,.45),ao_dist=.5,ao=.55,boost={'sgn':2.6,'conc':.5},cs=6)
def decal_(mat,x,y,z,w,h): k=K('d'); k.set(mat=mat); k.poly([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],uv=[(0,0),(1,0),(1,1),(0,1)],toward=(x,-999,z)); return k.build(smooth=False)
if __name__=='__main__': run({'commons-settlement':commons,'commons-robot':robot,'frontier-model-core':modelcore,'fable-wrecked-car':wreck,'parkworks-little-folk':folk,'parkworks-park-lamp':lamp,'parkworks-coaster':coaster})
