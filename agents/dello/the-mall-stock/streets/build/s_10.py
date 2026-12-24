import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; import random
from s_4 import mats,OAK
# ---- Town Square: bandstand, fountain, the street pieces, the cafe counter, the first home, the target, and what visitors carry
def tmats(): mats(); wood('plk',(.34,.20,.10),.5,'x',.6,1,.35); wood('plkz',(.34,.20,.10),.5,'z',.6,1,.3); paint('grn',(.030,.060,.048),.42,wear=.4,dirt=.2,spots=.01); paint('crm',(.74,.70,.60),.5,(.45,.33,.2),.35,0,.12,0); light('warm',(1,.80,.46),1.0); paint('irn',(.030,.034,.038),.45,(.25,.15,.08),.5,.4); stone('lime',(.52,.50,.45),.88,.25); stone('limd',(.36,.35,.32),.92,.3)
def bandstand(id):
    # an eight-sided wooden stage with a purple roof and the eight coloured note bars
    tmats(); k=K('b'); R=3.05; H=.55; n=8; A=[(i+.5)/n*math.tau-math.pi/2 for i in range(n)]; P=lambda i,r,z: Vector((math.cos(A[i%n])*r,math.sin(A[i%n])*r,z))
    # stone foot, boards, steps in front
    k.tex('limd'); k.poly([P(i,R-.03,.05) for i in range(n)],toward=(0,0,9)); [k.poly([P(i,R+.02,0),P(i+1,R+.02,0),P(i+1,R+.02,.10),P(i,R+.02,.10)],away=(0,0,0)) for i in range(n)]
    k.tex('crm'); [k.poly([P(i,R-.05,.08),P(i+1,R-.05,.08),P(i+1,R-.05,H-.05),P(i,R-.05,H-.05)],away=(0,0,.2)) for i in range(n)]
    k.tex('grn')
    for i in range(n):
        a,b=P(i,R-.03,0),P(i+1,R-.03,0); m=(a+b)/2; [k.beam(a.lerp(b,t)+Vector((0,0,.09)),a.lerp(b,t)+Vector((0,0,H-.05)),.05,.03,m) for t in (.02,.25,.5,.75,.98)]
    # deck boards cut to the eight sides
    k.tex('plk'); ry=(R+.08)*math.cos(math.pi/n); y=-ry; wd=.142
    def half(yy): # half width of the octagon at yy
        r=(R+.08); a=abs(yy); f=r*math.cos(math.pi/n); s=r*math.sin(math.pi/n); return f if a<=s else f-(a-s)
    while y<ry-.02: y1=min(ry,y+wd-.008); w0,w1=half(y),half(y1); z=H; q=[(-w0,y,z),(w0,y,z),(w1,y1,z),(-w1,y1,z)]; k.poly(q,toward=(0,0,99)); k.poly([(-w0,y,z-.035),(w0,y,z-.035),(w0,y,z),(-w0,y,z)],toward=(0,-99,z)); y+=wd
    k.tex('crm'); [k.beam(P(i,R+.065,H-.045),P(i+1,R+.065,H-.045),.035,.085) for i in range(n)]
    for i in range(3): k.tex('plk'); k.box(0,-ry-.14-i*.27,H-.165*(i+1)-.0-.035+.0,1.7,.30,.035,b=.006); k.tex('crm'); k.box(0,-ry-.05-i*.27,0,1.64,.03,H-.165*(i+1)-.03); [k.box(s*.82,-ry-.14-i*.27,0,.04,.28,H-.165*(i+1)-.035) for s in (-1,1)]
    # posts, rails with balusters, curved brackets
    rp=R-.20; zt=2.95; pts=[P(i,rp,0) for i in range(n)]
    for i,p in enumerate(pts):
        k.tex('crm'); k.box(p.x,p.y,H,.17,.17,.12,b=.01); k.cyl((p.x,p.y,H+.12),(p.x,p.y,zt-.10),.058,.050,seg=12); k.lathe([(.058,H+1.0),(.075,H+1.02),(.075,H+1.06),(.055,H+1.08)],p.x,p.y,0,12); k.box(p.x,p.y,zt-.12,.15,.15,.12,b=.01)
    for i in range(n):
        a,b=pts[i],pts[(i+1)%n]; d=(b-a).normalized(); L=(b-a).length; up=Vector((0,0,1)); k.tex('crm'); k.beam(a+up*(zt+.05),b+up*(zt+.05),.11,.17); 
        for s,o in ((1,a),(-1,b)): k.tex('grn'); q=[o+d*s*(.05+.40*(1-math.cos(t*math.pi/2)))+up*(zt-.42+.40*math.sin(t*math.pi/2)) for t in (0,.25,.5,.75,1)]; [k.beam(u,v,.028,.05,d.cross(up)) for u,v in zip(q,q[1:])]; c=o+d*s*.17+up*(zt-.15); k.tube([c+d*s*(math.cos(t)*.075)+up*(math.sin(t)*.075) for t in [j/7*math.tau for j in range(8)]],.010,4)
        # small lamps under the beam
        k.tex('warm'); [k.lathe([(.0,-.045),(.022,-.03),(.026,-.01),(.014,.006)],*(a.lerp(b,t)+up*(zt-.045)),7) for t in (.2,.4,.6,.8)]
        if i!=n-1:   # the front side stays open
            k.tex('crm'); k.beam(a+up*(H+.86),b+up*(H+.86),.075,.05); k.beam(a+up*(H+.12),b+up*(H+.12),.05,.05); k.tex('grn'); m=11; [k.beam(a.lerp(b,(j+1)/(m+1))+up*(H+.14),a.lerp(b,(j+1)/(m+1))+up*(H+.84),.022,.022,caps=False) for j in range(m)]
    # roof: purple shingles, gold finial
    re=R+.42; ze=zt+.02; za=4.15; ap=.42; zc=za-.0; rows=9; k.tex('shg')
    prof=[(re+(ap-re)*t, ze+(za-ze)*(t**1.18)) for t in [j/rows for j in range(rows+1)]]
    for j in range(rows):
        (r0,z0),(r1,z1)=prof[j],prof[j+1]
        for i in range(n): k.poly([P(i,r0+.02,z0-.0),P(i+1,r0+.02,z0-.0),P(i+1,r1,z1),P(i,r1,z1)],toward=P(i,99,99)); k.poly([P(i,r0+.02,z0-.022),P(i+1,r0+.02,z0-.022),P(i+1,r0+.02,z0),P(i,r0+.02,z0)],toward=P(i,99,z0)) 
    k.tex('crm'); [k.poly([P(i,re,ze-.02),P(i+1,re,ze-.02),P(i+1,.2,ze+.42),P(i,.2,ze+.42)],toward=(0,0,-99)) for i in range(n)]; [k.beam(P(i,re+.005,ze-.03),P(i+1,re+.005,ze-.03),.03,.12) for i in range(n)]; k.tex('shg2'); [[k.beam(P(i,a[0]+.02,a[1]+.012),P(i,b[0]+.02,b[1]+.012),.07,.03) for a,b in zip(prof[::3],prof[3::3])] for i in range(n)]
    k.tex('crm'); k.lathe([(ap*.98,za-.02),(ap*.9,za+.02),(ap*.70,za+.05),(ap*.70,za+.32),(ap*.95,za+.36),(ap*.90,za+.40),(ap*.55,za+.62),(.05,za+.74)],0,0,0,16); k.tex('brass'); k.lathe([(.03,za+.72),(.055,za+.78),(.085,za+.86),(.055,za+.94),(.018,za+.98),(.012,za+1.20),(0,za+1.23)],0,0,0,12)
    # sign and the note bars, played by walking up to them
    f=words('band',[('THE BANDSTAND',.5,.56,(238,224,190),'georgiab.ttf')],1100,150,(52,38,62),extra="d.rounded_rectangle((8,8,w-9,h-9),22,outline=(206,170,96),width=5)"); fr=(pts[n-1]+pts[0])/2; s=plane('sg',pic('band',f,.5),0,-rp*math.cos(math.pi/n)-.066,zt+.055,1.65,.225); k.tex('grn'); k.box(0,-rp*math.cos(math.pi/n)-.045,zt-.075,1.72,.035,.26,b=.008)
    BC=(0xe4572e,0xf3a712,0xf7d046,0x76b041,0x17bebb,0x3d8bfd,0x7768ae,0xd76fa3); lin=lambda h:tuple(((v/255+.055)/1.055)**2.4 for v in ((h>>16)&255,(h>>8)&255,h&255)); yb=.9
    k.tex('plk'); [k.beam((-1.62,yb+s*.33,H+.80),(1.62,yb+s*.22,H+.80),.05,.07) for s in (-1,1)]; k.tex('plkz'); [k.box(q,yb+s*.27,H,.07,.07,.78,b=.006) for q in (-1.5,1.5) for s in (-1,1)]; k.tex('plk'); [k.box(q,yb,H+.25,.05,.52,.06,b=.005) for q in (-1.5,1.5)]; k.box(0,yb,H+.27,2.95,.05,.05)
    for i in range(8): k.set(lin(BC[i]),.35); k.box(-1.47+i*.42,yb,H+.85,.33,.86-i*.055,.035,b=.010); k.set((.6,.6,.6),.3,1); [k.lathe([(.012,.035),(.010,.043),(0,.045)],-1.47+i*.42,yb+s*(.27-i*.012),H+.85,8) for s in (-1,1)]; k.cyl((-1.47+i*.42,yb,H+.80),(-1.47+i*.42,yb,H+.80-.34+i*.028),.030,seg=9)
    paint('shg',(.080,.050,.105),.7,(.16,.12,.18),.3,0,.35,0); n_=N(M_('shg')); p=n_.pos(); a=n_.noise(p,2,4); b=n_.noise(p,26,3); isl=n_.island(); c=n_.mix((.085,.050,.11),(.15,.10,.18),b); n_.bs('Base Color',n_.mix(c,n_.ramp(a,(.3,.7),(.7,1.1)),1,'MULTIPLY')); n_.bs('Roughness',.8); paint('shg2',(.06,.036,.08),.6,wear=.2,spots=0)
    finish(id,[k.build(),s],size=2048,shelf=768,view=(-.75,-1.5,.38),ao_dist=.6,tris_max=11800)
def fountain(id):
    tmats(); k=K('f'); k.tex('lime'); S=40
    k.lathe([(2.45,0),(2.45,.06),(2.38,.08),(2.34,.14),(2.30,.42),(2.36,.46),(2.42,.50),(2.42,.56),(2.38,.585),(2.10,.585),(2.06,.56),(2.06,.36)],0,0,0,S); k.tex('limd'); [k.beam((math.cos(a)*2.335,math.sin(a)*2.335,.13),(math.cos(a)*2.32,math.sin(a)*2.32,.45),.16,.05,(math.cos(a),math.sin(a),0)) for a in [i/12*math.tau for i in range(12)]]
    k.tex('lime'); k.lathe([(.52,.36),(.50,.46),(.40,.50),(.30,.60),(.235,.80),(.215,1.20),(.26,1.42),(.34,1.50),(.30,1.54)],0,0,0,24); k.lathe([(.30,1.54),(.62,1.66),(.86,1.82),(.93,1.94),(.96,1.95),(.96,1.99),(.90,2.0),(.86,1.96),(.86,1.94)],0,0,0,32); k.lathe([(.13,1.92),(.11,2.05),(.075,2.18),(.10,2.34),(.13,2.37)],0,0,0,18); k.lathe([(.13,2.37),(.27,2.44),(.36,2.54),(.37,2.57),(.33,2.57),(.32,2.545)],0,0,0,24)
    k.tex('brass'); k.lathe([(.05,2.54),(.03,2.60),(.05,2.64),(.025,2.68),(.012,2.70)],0,0,0,12)
    k.tex('wat'); k.lathe([(2.06,.50),(1.4,.505),(.7,.50),(.45,.505)],0,0,0,S); k.lathe([(.86,1.965),(.4,1.97),(.10,1.965)],0,0,0,32); k.lathe([(.325,2.55),(.02,2.555)],0,0,0,20)
    # water: the plume, thin sheets over the bowls
    k.tex('spr'); r=random.Random(4)
    def arc(a,r0,z0,r1,z1,h,w,tw=.0):
        q=[]; 
        for j in range(9): t=j/8; rr=r0+(r1-r0)*t; z=z0+(z1-z0)*t+4*h*t*(1-t); q.append(Vector((math.cos(a+tw*t)*rr,math.sin(a+tw*t)*rr,z)))
        k.tube([tuple(p) for p in q],w,5)
    [arc(i/10*math.tau,.012,2.68,.24,2.555,.16,.008) for i in range(10)]; [arc(i/16*math.tau+.1,.36,2.56,.60,1.965,.05,.010+.004*(i%3)) for i in range(16)]; [arc(i/24*math.tau,.955,1.985,1.32,.50,.06,.013+.006*(i%3)) for i in range(24)]
    k.set((.90,.94,.95),.5); [k.lathe([(.04+.03*(i%3),.508),(.02,.522),(0,.525)],math.cos(i/24*math.tau)*1.33,math.sin(i/24*math.tau)*1.33,0,8) for i in range(24)]; k.set((.70,.50,.18),.3,1)
    for i in range(26): a=r.uniform(0,math.tau); R=r.uniform(1.45,2.0); k.poly([(math.cos(a)*R+math.cos(t)*.022,math.sin(a)*R+math.sin(t)*.022,.5115) for t in [j/7*math.tau for j in range(7)]],toward=(0,0,99))
    n=N(M_('wat')); p=n.pos(); a=n.noise(p,3.2,3,.5,1.5); b=n.noise(p,11,3,.5,1); n.bs('Base Color',n.mix(n.ramp(a,(.35,(.045,.17,.22)),(.65,(.10,.32,.37))),(.62,.80,.82),n.ramp(b,(.56,0),(.72,.75)))); n.bs('Roughness',.08); plain('spr',(.72,.86,.90),.10,0,.1,30)
    finish(id,[k.build()],size=2048,shelf=640,view=(-.7,-1.5,.45),ao_dist=.5,tris_max=11500)
def lamp(id):
    tmats(); k=K('l'); k.tex('irn'); k.lathe([(0,0),(.19,0),(.19,.03),(.15,.05),(.14,.16),(.10,.20),(.085,.42),(.070,.46)],0,0,0,16); k.cyl((0,0,.44),(0,0,2.98),.055,.042,seg=14); k.lathe([(.055,1.0),(.068,1.02),(.068,1.05),(.052,1.07)],0,0,0,16); k.lathe([(.045,2.92),(.075,2.96),(.10,3.02),(.10,3.04)],0,0,0,16)
    k.box(0,0,3.30,.52,.52,.05,b=.012); k.box(0,0,3.35,.40,.40,.045,b=.015); k.box(0,0,3.395,.22,.22,.04,b=.012); k.box(0,0,3.03,.34,.34,.025,b=.006); [k.box(sx*.155,sy*.155,3.05,.016,.016,.26) for sx in (-1,1) for sy in (-1,1)]; k.tex('warm'); k.lathe([(0,3.055),(.06,3.06),(.115,3.12),(.13,3.18),(.105,3.25),(.05,3.295),(0,3.30)],0,0,0,16); k.tex('brass'); k.lathe([(.014,3.43),(.022,3.45),(0,3.48)],0,0,0,8)
    f=words('tsq',[('TOWN SQUARE',.5,.50,(236,214,160),'georgiab.ttf')],520,130,(30,46,40),extra="d.rectangle((6,6,w-7,h-7),outline=(196,160,90),width=4)"); m=pic('tsq',f,.5); k.tex('irn'); k.box(.43,0,2.44,.62,.022,.17,b=.004); k.cyl((0,0,2.64),(.78,0,2.64),.011,seg=8); k.tube([(.02,0,2.40),(.10,0,2.52),(.10,0,2.60),(.05,0,2.64)],.006,6); [k.cyl((.43+s*.24,0,2.60),(.43+s*.24,0,2.64),.005,seg=5) for s in (-1,1)]
    finish(id,[k.build(),plane('a',m,.43,-.0125,2.525,.58,.145),plane('b',m,.43,.0125,2.525,.58,.145,180)],size=1024,shelf=512,view=(-.6,-1.6,.1))
def planter(id):
    tmats(); k=K('p'); k.tex('lime'); W=.74; k.box(0,0,0,W-.06,W-.06,.05); k.box(0,0,.05,W-.02,W-.02,.33,b=.02); [k.box(0,s*(W/2-.03),.36,W+.03,.09,.075,b=.018) for s in (-1,1)]; [k.box(s*(W/2-.03),0,.36,.09,W-.13,.075,b=.018) for s in (-1,1)]; k.tex('limd'); [k.box(0,s*(W/2-.008),.10,.46,.02,.20,b=.01) for s in (-1,1)]; [k.box(s*(W/2-.008),0,.10,.02,.46,.20,b=.01) for s in (-1,1)]; k.set((.05,.030,.018),.95); k.box(0,0,.36,W-.14,W-.14,.035)
    from s_8 import leaf,shade; r=random.Random(3)
    pic('cards',DW+'src/leaf_1.png',.7,alpha=True)
    for i in range(120):   # a round clipped bush: small sprigs lying on a dome, some standing out
        u=(i+.5)/120; th=math.acos(1-1.62*u); a=i*2.39996; d=Vector((math.sin(th)*math.cos(a),math.sin(th)*math.sin(a),math.cos(th))); p=Vector((0,0,.71))+Vector((d.x,d.y,d.z*.92))*.335*r.uniform(.90,1.06); w=(d+Vector((r.uniform(-.55,.55),r.uniform(-.55,.55),r.uniform(-.1,.5)))).normalized(); sx=w.cross(Vector((.3,.2,1))).normalized(); sy=w.cross(sx); q=r.uniform(0,6.28); X=(sx*math.cos(q)+sy*math.sin(q)); Y=w.cross(X); h=r.uniform(.115,.155); k.tex('cards'); k.poly([p-X*h-Y*h,p+X*h-Y*h,p+X*h+Y*h,p-X*h+Y*h],[(0,0),(1,0),(1,1),(0,1)],toward=p+w*9)
    k.set((.012,.032,.010),.95); k.lathe([(.05,.42),(.20,.50),(.265,.66),(.22,.84),(.12,.94),(0,.97)],0,0,0,12)
    for i in range(16): u=(i+.5)/16; th=math.acos(1-1.2*u); a=i*2.4+.3; d=Vector((math.sin(th)*math.cos(a),math.sin(th)*math.sin(a),math.cos(th))); p=Vector((0,0,.71))+d*.40; s=d.cross(Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0))).normalized(); t=d.cross(s); k.set(((.82,.74,.68),(.75,.20,.26),(.82,.52,.14))[i%3],.6); [k.poly([p,p+(s*math.cos(q-.5)+t*math.sin(q-.5))*.030+d*.008,p+(s*math.cos(q)+t*math.sin(q))*.043+d*.004,p+(s*math.cos(q+.5)+t*math.sin(q+.5))*.030+d*.008],toward=p+d*9) for q in [j/5*math.tau for j in range(5)]]; k.set((.80,.55,.08),.6); k.poly([p+d*.012+(s*math.cos(q)+t*math.sin(q))*.011 for q in [j/6*math.tau for j in range(6)]],toward=p+d*9)
    finish(id,[k.build()],size=1024,shelf=512,view=(-.8,-1.5,.6),alpha=True,shared='cards',ao=.4)
def fence(id):
    tmats(); k=K('f'); L=3.0; r=random.Random(2); k.tex('plkz')
    for i in range(3): x=-L/2+.07+i*(L/2-.07); k.box(x,0,0,.125,.125,1.02,b=.010); k.poly([(x-.0625,-.0625,1.02),(x+.0625,-.0625,1.02),(x,0,1.075)],toward=(x,-9,9)); k.poly([(x-.0625,.0625,1.02),(x+.0625,.0625,1.02),(x,0,1.075)],toward=(x,9,9)); k.poly([(x-.0625,-.0625,1.02),(x-.0625,.0625,1.02),(x,0,1.075)],toward=(x-9,0,9)); k.poly([(x+.0625,-.0625,1.02),(x+.0625,.0625,1.02),(x,0,1.075)],toward=(x+9,0,9))
    k.tex('plk')
    for z in (.28,.56,.84): [k.beam((-L/2+.02+i*(L/2-.02)+.0,-.0775,z+r.uniform(-.008,.008)),(-L/2+.02+(i+1)*(L/2-.02)-.006,-.0775,z+r.uniform(-.008,.008)),.032,.125) for i in range(2)]
    k.tex('steel'); [k.lathe([(.010,0),(.009,-.004),(0,-.006)],-L/2+.07+i*(L/2-.07)+q,-.0935,z+w,7,'y') for i in range(3) for z in (.28,.56,.84) for w in (-.03,.03) for q in ((.02,) if i==0 else (-.02,) if i==2 else (-.035,.035))]
    finish(id,[k.build()],size=1024,shelf=448,view=(-.7,-1.6,.4))
def cafe(id):
    # the cafe's counter: panelled wood, stone top, its red sign, and what a counter needs
    tmats(); k=K('c'); W,D=2.6,.80; k.tex('wal_x'); k.box(0,0,.09,W,D-.06,.93); k.tex('blk'); k.box(0,.03,0,W-.10,D-.20,.10); k.tex('wal_z')
    for i in range(27): k.box(-W/2+.06+i*(W-.12)/26,-D/2+.025,.17,.052,.020,.78,b=.006)
    k.tex('wal_x'); k.box(0,-D/2+.018,.09,W+.01,.04,.085,b=.006); k.box(0,-D/2+.018,.945,W+.01,.04,.07,b=.006); k.tex('counter'); k.box(0,-.01,1.02,W+.18,D+.12,.05,b=.012); k.tex('brass'); k.cyl((-W/2-.02,-D/2-.10,.22),(W/2+.02,-D/2-.10,.22),.021,seg=12); [k.tube([(q,-D/2+.02,.19),(q,-D/2-.06,.19),(q,-D/2-.10,.215)],.011,6) for q in (-1.15,-.38,.38,1.15)]; [k.lathe([(.021,0),(.030,s*.012),(.018,s*.03),(0,s*.034)],s*(W/2+.02),-D/2-.10,.22,12,'x') for s in (-1,1)]
    T=1.07; k.tex('wal_z'); [k.box(q,.30,T,.055,.055,.98,b=.006) for q in (-.82,.82)]; k.tex('rds'); k.box(0,.30,T+.62,1.82,.05,.42,b=.015); f=words('cafe',[('CAFE',.40,.52,(250,236,206),'georgiab.ttf'),('COFFEE  ·  TEA  ·  PIE',.80,.17,(250,220,170),'georgia.ttf')],1200,270,(150,52,40),extra="d.rounded_rectangle((10,10,w-11,h-11),26,outline=(250,220,170),width=5)"); o=[plane('cs',pic('cafe',f,.5),0,.2735,T+.83,1.74,.385)]; k.tex('brass'); [ (k.tube([(q,.30,T+1.04),(q,.20,T+1.14),(q,.06,T+1.15),(q,.0,T+1.10)],.008,6),k.lathe([(.012,.10),(.03,.09),(.075,.02),(.078,0),(.070,.004)],q,-.0,T+1.005,14)) for q in (-.55,.55)]; k.tex('warm'); [k.lathe([(0,-.015),(.025,0),(.022,.03),(0,.045)],q,.0,T+1.015,9) for q in (-.55,.55)]
    # cake stand with a pie under a dome of ribs, cups, a till bell, napkins, a menu
    k.set((.80,.78,.72),.2); k.lathe([(0,0),(.09,0),(.08,.012),(.022,.03),(.022,.09),(.05,.10),(.165,.108),(.170,.12),(0,.12)],-.95,-.08,T,24); k.set((.50,.24,.07),.7); k.lathe([(.11,.12),(.145,.155),(.152,.165),(.140,.170)],-.95,-.08,T,24); k.set((.44,.05,.035),.35); k.lathe([(.140,.166),(0,.170)],-.95,-.08,T,20); k.set((.62,.34,.11),.7); [k.beam((-.95+s*.045-.0,-.08-.13+abs(s)*.01,T+.172),(-.95+s*.045,-.08+.13-abs(s)*.01,T+.172),.018,.008) for s in (-2,-1,0,1,2)]; [k.beam((-.95-.13+abs(s)*.01,-.08+s*.045,T+.177),(-.95+.13-abs(s)*.01,-.08+s*.045,T+.177),.018,.008) for s in (-2,-1,0,1,2)]
    for i,(x,y) in enumerate(((-.45,-.16),(-.30,-.05),(-.38,.10),(-.23,.12))): k.set(((.82,.80,.74),(.16,.26,.24))[i%2],.18); k.lathe([(.03,0),(.042,.03),(.044,.075),(.040,.075),(.038,.05)],x,y,T,14); k.set((.10,.045,.02),.2); k.lathe([(.040,.062),(0,.063)],x,y,T,12); k.set(((.82,.80,.74),(.16,.26,.24))[i%2],.18); k.tube([(x+.040,y,T+.060),(x+.066,y,T+.055),(x+.064,y,T+.030),(x+.040,y,T+.022)],.006,5)
    k.tex('steel'); k.lathe([(.095,0),(.095,.02),(.085,.03),(.085,.24),(.07,.27),(.04,.29),(.018,.30),(.018,.32),(0,.325)],.18,.10,T,22); k.tube([(.265,.10,T+.07),(.32,.10,T+.10),(.32,.10,T+.20),(.265,.10,T+.23)],.010,6); k.tex('blk'); k.cyl((.18,-.0,T+.06),(.18,-.035,T+.06),.013,seg=8)
    k.tex('brass'); k.lathe([(.045,0),(.045,.008),(.040,.012),(.035,.035),(.012,.048),(.006,.05),(.006,.062),(.012,.066),(0,.070)],.55,-.22,T,16); k.tex('wal_x'); k.box(.95,-.05,T,.36,.22,.05,b=.008); 
    for i in range(3): X=.84+i*.11; k.set((.56,.28,.09),.6); k.lathe([(.030,.05),(.046,.075),(.042,.098),(.022,.112),(0,.114)],X,-.05,T,12); k.set((.80,.70,.60),.5); k.lathe([(.034,.104),(.018,.1155),(0,.117)],X,-.05,T,10)
    m=words('menu',[('TODAY',.14,.13,(60,36,24),'georgiab.ttf'),('Coffee',.36,.11,(60,36,24),'georgia.ttf'),('Mint tea',.54,.11,(60,36,24),'georgia.ttf'),('Cherry pie',.72,.11,(60,36,24),'georgia.ttf')],300,400,(246,236,212)); o.append(plane('mn',pic('menu',m,.7),.42,.06,T+.105,.15,.20,-10,-14)); paint('rds',(.30,.060,.036),.45,wear=.3,spots=0)
    finish(id,[k.build(),*o],size=2048,shelf=640,view=(-.6,-1.6,.45),tris_max=9000)
def home(id):
    # the visitor's first home on the square, as a model
    tmats(); k=K('h'); W,D,H=3.0,2.8,2.15; wood('sid',(.20,.125,.075),.55,'x',.7,1,.35); paint('frm',(.024,.030,.032),.5,wear=.3,spots=0); glassy('gls',(.10,.20,.23),.05); light('gin',(1,.74,.40),.35); stone('slb',(.30,.30,.28),.95)
    k.tex('slb'); k.box(0,0,0,W+.28,D+.28,.24,b=.02); k.tex('sid'); n=15
    for i in range(n): z=.24+i*H/n; [k.box(0,s*D/2,z,W,.05,H/n-.012,b=.006) for s in (-1,1)]; [k.box(s*W/2,0,z,.05,D,H/n-.012,b=.006) for s in (-1,1)]
    k.tex('frm'); k.box(0,0,.24,W-.02,D-.02,H); [k.box(sx*W/2,sy*D/2,.24,.10,.10,H,b=.01) for sx in (-1,1) for sy in (-1,1)]; k.box(0,0,H+.24,W+.40,D+.40,.10,b=.02); k.box(0,0,H+.34,W+.30,D+.30,.07,b=.02); y=-D/2-.03
    k.box(-.72,y-.01,.70,1.24,.06,1.36,b=.01); k.box(.75,y-.01,.24,1.0,.06,1.98,b=.01); k.tex('gin'); k.box(-.72,y-.035,.76,1.12,.03,1.24); k.tex('frm'); k.box(-.72,y-.052,.76,.04,.02,1.24); k.box(-.72,y-.052,1.36,1.12,.02,.04); k.box(-.72,y-.10,.64,1.30,.18,.05,b=.008)
    k.tex('plkz'); [k.box(.75-.33+i*.165,y-.04,.27,.155,.04,1.88,b=.006) for i in range(5)]; k.tex('gin'); k.box(.75,y-.064,1.42,.36,.012,.44); k.tex('brass'); k.lathe([(.03,-.02),(.035,-.05),(0,-.065)],1.05,y-.05,1.15,10,'y'); k.tex('frm'); k.box(0,-D/2-.40,2.16,2.75,.80,.08,b=.015); [k.beam((q,-D/2-.05,1.80),(q,-D/2-.62,2.17),.05,.05) for q in (-1.25,1.25)]; k.tex('slb'); k.box(.75,-D/2-.34,0,1.2,.45,.13,b=.02)
    for s in (-1,1): k.tex('frm'); k.box(s*(W/2+.03),0,.62,.06,1.42,1.30,b=.01); k.tex('gls'); k.box(s*(W/2+.055),0,.68,.03,1.30,1.18); k.tex('frm'); k.box(s*(W/2+.07),0,.68,.02,.04,1.18)
    k.tex('warm'); k.lathe([(.05,-.02),(.07,-.08),(.05,-.13),(0,-.14)],-0.0,-D/2-.02,1.75,10,'y'); k.tex('lime'); [k.box(q,-D/2-.48,0,.42,.36,.30,b=.02) for q in (-1.05,)]; from s_8 import leaf,shade; r=random.Random(1)
    for i in range(34): a=i*2.4; k.set(shade((.08,.21,.05),r,.4),.6); leaf(k,(-1.05+math.cos(a)*.06*(i%3),-D/2-.48+math.sin(a)*.05*(i%3),.29),(math.cos(a),math.sin(a),1.0+.5*(i%2)),r.uniform(.22,.34),.10)
    k.tex('frm'); k.box(.6,.5,H+.40,.7,.5,.30,b=.03); k.cyl((-.8,.7,H+.40),(-.8,.7,H+.95),.07,seg=10); k.lathe([(.11,H+.95),(.10,H+1.0),(0,H+1.06)],-.8,.7,0,10)
    display(id,[k.build()],'First Home, Town Square',5,'grass',m=.09,size=1024,shelf=512)
def target(id):
    tmats(); k=K('t'); z=1.55; k.tex('irn'); [k.beam((0,0,.03),(math.cos(a)*.42,math.sin(a)*.42,.03),.06,.05) for a in (.5,2.64,4.71)]; k.lathe([(.07,.0),(.07,.09),(.045,.12)],0,0,0,14); k.tex('plkz'); k.box(0,.03,.08,.075,.075,z+.10,b=.008); k.tex('plk'); R=.55
    k.lathe([(0,.075),(R*.96,.075),(R,.06),(R,-.045),(R*.985,-.055)],0,-.04,z,36,'y'); P=lambda r0,r1,y0,y1:k.lathe([(r0,y0),(r1,y1)],0,-.04,z,36,'y')
    for m,r0,r1 in (((.70,.40,.04),R*.985,R*.80),((.80,.78,.72),R*.80,R*.62),((.70,.40,.04),R*.62,R*.44),((.80,.78,.72),R*.44,R*.26),((.60,.07,.04),R*.26,0)): k.set(m,.5); P(r0,r1,-.055,-.055)
    k.tex('irn'); k.lathe([(R*.985,-.05),(R*1.012,-.05),(R*1.012,.05),(R*.985,.05)],0,-.04,z,36,'y'); r=random.Random(6)
    for i,c in enumerate(((.05,.55,.20),(.05,.30,.70),(.75,.12,.45),(.05,.55,.20),(.85,.55,.05))):   # paint hits
        a=r.uniform(0,6.28); d=r.uniform(.10,.42); x,zz=math.cos(a)*d,z+math.sin(a)*d; k.set(c,.2); n=18; k.poly([(x+math.cos(t/n*math.tau)*q,-.0965-.0004*i,zz+math.sin(t/n*math.tau)*q) for t in range(n) for q in ((.075 if t%2 else .042)*r.uniform(.75,1.2),)],toward=(0,-9,z)) if False else [k.poly([(x,-.0968-.0004*i,zz),(x+math.cos((t-.5)/n*math.tau)*.045,-.0966-.0004*i,zz+math.sin((t-.5)/n*math.tau)*.045),(x+math.cos(t/n*math.tau)*(.095 if t%3==0 else .062)*r.uniform(.8,1.2),-.0962-.0004*i,zz+math.sin(t/n*math.tau)*(.095 if t%3==0 else .062)),(x+math.cos((t+.5)/n*math.tau)*.045,-.0966-.0004*i,zz+math.sin((t+.5)/n*math.tau)*.045)],toward=(0,-9,z)) for t in range(n)]; k.poly([(x-.010,-.0970-.0004*i,zz-.03),(x+.010,-.0970-.0004*i,zz-.03),(x+.005,-.0970-.0004*i,zz-.16),(x-.005,-.0970-.0004*i,zz-.16)],toward=(0,-9,z))
    finish(id,[k.build()],size=512,shelf=384,view=(-.55,-1.6,.25))
def cup(id):
    tmats(); k=K('c'); k.set((.86,.83,.76),.55); k.lathe([(0,.004),(.028,.004),(.029,0),(.0305,0),(.0395,.108)],0,0,0,28); k.set((.40,.21,.09),.85); k.lathe([(.0325,.022),(.0338,.022),(.0385,.076),(.0375,.076)],0,0,0,28); k.set((.045,.026,.018),.4); k.lathe([(.0395,.106),(.0415,.106),(.0418,.112),(.0395,.114),(.0385,.124),(.036,.125),(.034,.119),(0,.119)],0,0,0,28); k.set((.012,.008,.006),.6); k.poly([(-.007,-.026,.1195),(.007,-.026,.1195),(.006,-.022,.1195),(-.006,-.022,.1195)],toward=(0,0,9))
    k.set((.86,.70,.42),.6); h=[(0,-.012),(-.012,.002),(-.010,.010),(-.005,.012),(0,.007),(.005,.012),(.010,.010),(.012,.002)]; k.poly([(x,-math.sqrt(.0365**2-x*x)-.0004+(-.0005-z*.0),.049+z) for x,z in h],toward=(0,-9,.05)); finish(id,[k.build()],size=512,shelf=256)
def rball(id):
    tmats(); k=K('b'); R=.11; n=10; sg=24; P=lambda i,j:Vector((math.sin(math.pi*i/n)*math.cos(j/sg*math.tau),math.sin(math.pi*i/n)*math.sin(j/sg*math.tau),math.cos(math.pi*i/n)))*R; ro=Matrix.Rotation(.5,3,'X')@Matrix.Rotation(.4,3,'Y')
    for i in range(n):
        for j in range(sg): q=[P(i,j),P(i,j+1),P(i+1,j+1),P(i+1,j)]; q=q[1:] if i==0 else q[:3] if i==n-1 else q; k.set((.84,.82,.76) if i in(4,5) else (.62,.045,.06),.38); k.poly([ro@p+Vector((0,0,R)) for p in q],away=(0,0,R),smooth=True)
    finish(id,[k.build()],size=512,shelf=256)
def balloon(id):
    tmats(); k=K('b'); z=1.15; k.set((.055,.36,.68),.16); k.lathe([(.012,-.200),(.030,-.185),(.070,-.140),(.115,-.070),(.140,.0),(.143,.055),(.125,.115),(.085,.160),(.040,.182),(0,.187)],0,0,z,26); k.lathe([(.022,-.222),(.010,-.206),(.013,-.198)],0,0,z,12); k.set((.80,.78,.72),.7); k.tube([(0,0,z-.20),(.012,.004,z-.36),(-.014,-.006,z-.56),(.012,.006,z-.78),(-.004,.0,z-.96),(0,0,.05)],.0022,4); k.set((.70,.40,.05),.35); k.lathe([(0,0),(.042,0),(.046,.010),(.044,.040),(.030,.052),(0,.054)],0,0,0,20); k.set((.055,.36,.68),.4); k.lathe([(.0465,.016),(.0465,.030)],0,0,0,20)
    finish(id,[k.build()],size=512,shelf=256,view=(-.6,-1.6,.15))
def blaster(id):
    # a toy that shoots soft paint: dark body, green hopper full of paint balls; it rests on a little stand
    tmats(); k=K('g'); G=(.030,.036,.046); A=(.045,.52,.18); Z=.19
    k.set(G,.45); k.box(0,.0,Z,.062,.26,.075,b=.014); k.box(0,-.02,Z-.028,.046,.17,.036,b=.010); k.cyl((0,-.12,Z+.040),(0,-.40,Z+.040),.0175,seg=16); k.lathe([(.024,-.385),(.027,-.392),(.027,-.425),(.018,-.428),(.0135,-.428),(.0135,-.40)],0,0,Z+.040,16,'y'); k.set(A,.35); [k.lathe([(.0185,q),(.0215,q-.004),(.0215,q-.022),(.0185,q-.026)],0,0,Z+.040,16,'y') for q in (-.17,-.23,-.29)]; k.box(0,.012,Z+.075,.038,.10,.012,b=.004)
    k.lathe([(.016,Z+.080),(.016,Z+.108),(.030,Z+.118),(.052,Z+.142),(.057,Z+.168),(.052,Z+.194),(.034,Z+.212),(.034,Z+.220),(.0,Z+.223)],0,.02,0,20); k.set((.85,.72,.10),.3)
    k.set(G,.6); k.prism([(-.018,0),(.018,0),(.018,.001),(-.018,.001)],0,.001) if False else None; k.beam((0,.085,Z+.005),(0,.125,Z-.115),.036,.046); k.set(A,.4); [k.beam((0,.0665+q*.0125,Z-.018-q*.038),(0,.0605+q*.0125,Z-.018-q*.038),.030,.006) for q in range(3)]; k.set(G,.45); k.tube([(0,.055,Z-.022),(0,.030,Z-.052),(0,.055,Z-.075),(0,.088,Z-.062)],.005,6); k.set(A,.35); k.tube([(0,.050,Z-.020),(0,.040,Z-.038),(0,.050,Z-.054)],.006,6); k.set(G,.5); k.beam((0,.12,Z+.045),(0,.235,Z+.030),.030,.042); k.box(0,.245,Z-.030,.036,.026,.105,b=.008)
    k.tex('wal_x'); k.box(0,-.06,0,.13,.36,.018,b=.005); k.tex('brass'); [k.cyl((0,y,.016),(0,y,z),.005,seg=8) for y,z in ((-.18,Z+.015),(.02,Z-.030))]; k.tube([(-.022,-.18,Z+.040),(-.018,-.18,Z+.022),(0,-.18,Z+.015),(.018,-.18,Z+.022),(.022,-.18,Z+.040)],.004,5)
    r=random.Random(2)
    for i,c in enumerate(((.05,.30,.70),(.75,.12,.35),(.85,.55,.05),(.05,.52,.18),(.45,.12,.55))): k.set(c,.15); k.lathe([(0,0)]+[(.0105*math.sin(t*math.pi/5),.0105-.0105*math.cos(t*math.pi/5)) for t in range(1,5)]+[(0,.021)],-.045+(i%2)*.022,-.20+i*.021,.018,9)
    finish(id,[k.build()],size=512,shelf=320,view=(-1.5,-.7,.5))
IT={'town-bandstand':bandstand,'town-fountain':fountain,'town-streetlight':lamp,'town-planter':planter,'town-fence':fence,'town-cafe-counter':cafe,'town-first-home-model':home,'town-paint-target':target,'to-go-coffee-cup':cup,'town-red-ball':rball,'town-blue-balloon':balloon,'town-paint-blaster':blaster}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_10.jpg')
