# Rift Clash, second box: the herald, the two camp beasts, the super minions and the wards. Same body plans, colours and heights as the game's own models
from f_rift import *
_loft=loft
def loft(name_,st,**k):     # my slices are written as (y,z,w,h) with the head at -y; the shaper counts forward from back to front
    q=[(-a,*r) for a,*r in st]; return _loft(name_,q if q[0][0]<q[-1][0] else q[::-1],**k)
LB=srgb('8fc8ff'); LR=srgb('ffa0a0')
def disc(f,R,rim,h=9): f.L([(0,0),(R-2,0),(R,h*.3),(R-2,h),(0,h+1)],DARK,.5,seg=30); f.L([(R+.2,h*.28),(R+1.6,h*.4),(R+1.6,h*.7),(R+.2,h*.8)],rim,.35,1,seg=30)
def feather(f,M,L,w,col,th=1.3): f.K(lambda k:k.prism([(-w*.18,0),(w*.18,0),(w*.5,L*.42),(w*.44,L*.78),(w*.08,L),(-w*.34,L*.84),(-w*.5,L*.45)],-th,th,.6),col,.6,M=M)
def aim(a,b,roll=0):
    """a place at a, its long side pointing at b"""
    a,b=Vector(a),Vector(b); return Matrix.Translation(a)@(b-a).to_track_quat('Z','Y').to_matrix().to_4x4()@Rz(roll)
def herald(id):
    vcmats(); f=F(); p=srgb('5f4fb0'); lt=(.34,.29,.72); pale=(.52,.47,.78); n0=0; disc(f,122,GOLD,14); r=random.Random(5)
    for i,(x,y,w,h) in enumerate(((44,-40,70,22),(-40,-44,76,20),(38,46,78,24),(-46,48,70,22),(2,4,90,17))): rock(f.K(lambda k:k.box(x,y,8,w,w*.82,h,6),(.16,.15,.19),.9,smooth=20),5,i+3)
    f.o.append(C(loft('vc',[(-80,128,16,20),(-62,124,38,42),(-28,112,47,48),(16,104,44,43),(52,106,34,36),(78,110,18,20),(90,111,6,7)],n=16,sub=3),p,.5))
    f.o.append(C(loft('vc',[(-52,100,20,12),(-38,92,30,24),(-10,78,33,20),(30,78,26,16),(56,86,12,10)],n=14,sub=2),pale,.55))
    f.T([(0,-58,140),(0,-80,172),(0,-88,204),(0,-94,222)],[36,29,24,20],p,.5,seg=14,sub=3); [f.K(lambda k:k.box(0,0,0,w,4.4,9,1.6),pale,.5,M=T_(0,y,z)@Rx(a)) for y,z,w,a in((-104,148,33,-32),(-109,164,30,-20),(-112.5,180,27,-10),(-114.5,196,23,-4))]
    f.o.append(C(loft('vc',[(-72,232,15,14),(-92,236,25,23),(-116,230,23,19),(-142,220,16,13),(-162,212,10,8),(-170,209,4,4)],n=14,sub=2),p,.45)); f.o.append(C(loft('vc',[(-92,214,16,8),(-122,206,14,7),(-148,199,9,5),(-160,197,4,3)],n=12,sub=2),lt,.5)); f.o.append(C(loft('vc',[(-74,250,8,4),(-96,257,13,5),(-122,248,10,4),(-150,231,6,3),(-164,221,2,2)],n=10,sub=2),GOLD,.3,1))
    f.K(lambda k:[k.lathe([(2.4,0),(0,-9)],x*(12-2.2*i),-(134+i*11),212-i*3.4,5) for x in(1,-1) for i in range(3)],BONE,.4)
    for x in(1,-1):
        f.B((x*20.5,-112,238),(4.4,6,4.8),(.75,.95,1),.2,0,9,6,True); f.B((x*19.5,-111,244),(7,10,3.4),k_(p,.7),.5,0,9,6)
        f.T([(x*(17+18*math.sin(t*1.05)+3*t),-84+26*math.sin(t*1.02+.1)*1.0,250+24*math.cos(t*1.02)-24+6) for t in[i*.62 for i in range(8)]],[10,9.6,9,8.2,7,5.6,3.8,1.2],BONE,.4,seg=9,sub=3)
        f.T([(x*32,-50,114),(x*46,-66,76),(x*42,-58,44),(x*44,-70,28)],[23,17,12,12],p,.5,seg=10,sub=3); f.T([(x*32,46,104),(x*50,32,72),(x*46,58,46),(x*46,48,28)],[27,19,11,11],p,.5,seg=10,sub=3)
        [f.T([(x*(44+q*9),yy-6+abs(q)*2,29),(x*(45+q*12),yy-20,26),(x*(45+q*13),yy-27,19)],[7,5,1],BONE if 0 else (.20,.18,.24),.4,seg=6) for q in(-1,0,1) for yy in(-72,46)]
        [f.K(lambda k:k.box(0,0,0,26,5,14,2),GOLD,.35,1,M=T_(x*46,-82,74)@Rx(-14)) for _ in(0,)]
        # the wings: arm first, then three rows of feathers opening like a banner
        S_,E_,W_=Vector((x*34,-26,146)),Vector((x*86,6,206)),Vector((x*136,-14,266)); f.T([S_,E_,W_],[17,12,7],p,.5,seg=9,sub=3)
        for i in range(9): t=i/8; b=E_.lerp(W_,min(1,.10+t*.95)); a=Vector((x*(.38+.62*t),.12+.10*(1-t),-.90+1.62*t)).normalized(); feather(f,aim(b+Vector((0,3+1.0*i,0)),b+a*10+Vector((0,3+i,0)),0),92+16*t-26*abs(t-.5),21,k_(p,.62) if i%2 else k_(p,.80))
        for i in range(7): t=i/6; b=S_.lerp(E_,.12+t*.95); a=Vector((x*(.10+.26*t),.42,-.88)).normalized(); feather(f,aim(b+Vector((0,6,0)),b+a*10+Vector((0,6,0))),66+8*t,22,k_(p,.70) if i%2 else k_(p,.88))
        for i in range(12): t=i/11; b=(S_.lerp(E_,t*2) if t<.5 else E_.lerp(W_,t*2-1)); a=Vector((x*(.15+.6*t),.05,-.9+1.35*t)).normalized(); feather(f,aim(b+Vector((0,-5,3)),b+a*10+Vector((0,-6,3))),38,15,lt)
        f.B(tuple(W_),(8,8,8),GOLD,.3,1,9,6)
    # collar and the herald's stone
    q=f.T([(43*math.cos(a),29*math.sin(a),0) for a in[i/22*math.tau for i in range(22)]],5.6,GOLD,.3,1,7,1,False,True); move(q,T_(0,-68,152)@Rx(-36)@Matrix.Diagonal((1.0,1.30,1,1))); f.K(lambda k:octa(k,(0,0,0),11,17),(.45,.85,1),.2,glow=True,M=T_(0,-94,126)@Rx(-10)); f.K(lambda k:k.prism([(13.5*math.cos(i*math.pi/3),17*math.sin(i*math.pi/3)+2) for i in range(6)],-2,2,1),GOLD,.3,1,M=T_(0,-89,126)@Rx(-10))
    for i in range(9): t=i/8; y=-62+142*t; z=165-20*t+10*math.cos(t*3)*(1-t)-14*t; f.K(lambda k:k.prism([(-9,0),(10,0),(15,20-9*abs(t-.35)*2)],-2.6,2.6,1),lt,.45,M=T_(0,y,z-8)@Rz(90))
    f.T([(0,80,108),(12,122,92),(40,142,66),(76,132,44),(102,104,40),(110,82,48)],[17,14,11,8.5,6,3],p,.5,seg=10,sub=3); [feather(f,aim((108,86,46),(108+22*math.sin(a),66,50+26*math.cos(a))),36,14,lt if i%2 else k_(p,.8)) for i,a in enumerate((-1.2,-.6,0,.6,1.2))]
    o=scaled(f,.0006); finish(id,o,size=1024,shelf=512,q=74,tris_max=9500,view=(-.65,-1.5,.35),ao_dist=.05,ao=.6,cs=8)
def body(f,p,dk,belly):
    f.o.append(C(loft('vc',[(-46,60,18,20),(-30,58,36,35),(-4,56,43,38),(26,54,41,35),(48,50,26,24),(58,48,9,10)],n=16,sub=3),p,.7)); f.o.append(C(loft('vc',[(-26,40,15,9),(-6,32,29,17),(24,31,26,14),(44,37,12,9)],n=12,sub=2),belly,.75))
    for x in(1,-1):
        f.B((x*24.6,-25.6,47),(18.6,18.6,17.6),p,.7,0,14,9); f.B((x*24.6,29.8,47),(20.6,20.6,18.6),p,.7,0,14,9); f.T([(x*25,-26,46),(x*31,-31,26),(x*29,-31,16)],[18,14,13],p,.7,seg=10,sub=2); f.T([(x*25,30,46),(x*32,29,28),(x*29,30,16)],[20,15,13],p,.7,seg=10,sub=2)
        for y in(-34,27): f.B((x*30,y,13.5),(15,17,7),dk,.7,0,12,7); [f.B((x*30+q*8.5,y-14,12.6),(4.4,6,4.4),(.75,.70,.58),.4,0,7,5) for q in(-1,0,1)]
def blue(id):
    vcmats(); f=F(); p=srgb('3f7fd4'); dk=k_(p,.45); st=(.17,.22,.31); G=(.35,.85,1); disc(f,64,p); body(f,p,dk,(.52,.62,.74)); r=random.Random(2)
    f.o.append(C(loft('vc',[(-30,84,14,14),(-44,86,24,22),(-62,82,25,20),(-78,74,19,14),(-88,70,9,7)],n=14,sub=2),p,.65)); f.B((0,-76,66),(17,12,7),(.52,.62,.74),.7,0,12,7); f.T([(-13,-85,70),(-5,-90,69.5),(5,-90,69.5),(13,-85,70)],1.1,(.02,.04,.09),.5,seg=5); [f.B((x*6,-90.5,77),(2.2,1.6,1.7),(.02,.04,.09),.4,0,6,5) for x in(1,-1)]
    for x in(1,-1):
        f.B((x*15.5,-76,90),(4.6,4,4.6),(.75,.97,1),.2,0,9,7,True); f.B((x*15.5,-73,96),(8,8,3),dk,.6,0,9,6); f.T([(x*13,-83,64),(x*19,-92,68),(x*19,-93,79)],[4.4,3.4,.6],BONE,.35,seg=7,sub=3); f.T([(x*23,-52,94),(x*36,-46,97),(x*42,-38,90)],[5.5,6.5,1.4],p,.65,seg=7,flat=.5)
    def slab(x,y,z,w,d,h,rx,ry,rz,c,s_): q=f.K(lambda k:k.box(0,0,0,w,d,h,min(w,d,h)*.24),k_(st,c),.88,smooth=25); rock(q,1.5,s_); move(q,T_(x,y,z)@Rz(rz)@Ry(ry)@Rx(rx)); return q
    # a back of river stone, with the light growing out between the slabs
    for i,a in enumerate(((0,-28,86,42,24,13,14,0,0),(0,-4,91,48,27,14,2,0,0),(0,22,86,44,26,13,-14,0,0),(0,44,72,30,20,12,-36,0,0),(29,-18,76,28,30,11,8,48,0),(-29,-18,76,28,30,11,8,-48,0),(31,12,75,28,31,11,-8,50,0),(-31,12,75,28,31,11,-8,-50,0),(24,37,66,24,22,10,-24,46,0),(-24,37,66,24,22,10,-24,-46,0),(0,-52,101,26,20,8,24,0,0))): slab(*a,(1,1.2,.85,1.1)[i%4],i)
    for x,y,z,R,h,a,b in((0,-16,102,7.5,26,-8,0),(11,-2,102,6,20,4,18),(-12,4,102,6.5,22,8,-20),(3,18,99,6.5,24,22,4),(-7,33,90,5,17,36,-8),(17,24,92,4.6,15,26,28),(-20,-14,97,4.6,15,-8,-32),(0,-46,108,4,13,-18,0)): f.K(lambda k:octa(k,(x,y,z),R,h,20*x,(-a,b)),G,.2,glow=True)
    for x in(1,-1): f.K(lambda k:octa(k,(x*34,-31,40),4,9,0,(0,x*80)),G,.2,glow=True)
    f.T([(0,52,50),(4,70,44),(14,80,32),(18,84,20)],[11,8,5.5,2],p,.7,seg=8,sub=3); [rock(f.B((x,y,9),(w,w*.8,w*.6),st,.9,0,7,5),1.3,i) for i,(x,y,w) in enumerate(((48,-6,8),(-50,6,9),(-44,20,5),(44,-44,5)))]
    o=scaled(f,.001); finish(id,o,size=1024,shelf=512,q=74,tris_max=8500,view=(-.75,-1.5,.45),ao_dist=.04,ao=.6,cs=8)
def red(id):
    vcmats(); f=F(); p=srgb('d45a3f'); dk=(.14,.045,.03); bark=(.13,.065,.035); G=(1,.36,.05); disc(f,64,p); body(f,p,dk,(.68,.36,.20)); r=random.Random(7)
    f.o.append(C(loft('vc',[(-32,86,15,15),(-46,88,23,22),(-62,84,23,18),(-78,79,16,12),(-88,77,7,6)],n=14,sub=2),p,.65)); f.o.append(C(loft('vc',[(-46,68,19,9),(-68,62,22,9),(-86,61,17,8),(-95,63,7,5)],n=14,sub=2),k_(p,.62),.65))
    f.K(lambda k:[k.lathe([(3.0,0),(0,11 if i%2 else 7)],-17+34*i/7,-(84+7.5*math.sin(math.pi*i/7)),67,6) for i in range(8)],BONE,.35); f.B((0,-66,71),(17,20,4),(.10,.015,.01),.6,0,12,6)
    for x in(1,-1):
        f.B((x*14.5,-75,91),(4.4,4,4),(1,.78,.2),.2,0,9,7,True); f.T([(x*21,-72,99),(x*14,-80,97),(x*6,-84,92)],[3,4.6,3],dk,.6,seg=6); f.T([(x*16,-88,63),(x*24,-97,69),(x*25,-97,84)],[5,4,.7],BONE,.35,seg=7,sub=3); [f.B((x*5,-89,81),(2,1.5,1.6),dk,.4,0,6,5) for _ in(0,)]
        f.T([(x*18,-48,102),(x*36,-46,116),(x*44,-58,132),(x*40,-70,142)],[8,6.5,4.6,.8],bark,.7,seg=8,sub=3); f.T([(x*37,-47,117),(x*52,-42,124)],[4.4,.6],bark,.7,seg=6)
        for y,z in((-20,60),(4,58),(26,52)): f.K(lambda k:[k.poly([(x*q0,y-1.6,z+d0),(x*(q0+.4),y+2.4,z+d0),(x*(q1+.4),y+3+e_,z+d1),(x*q1,y-1+e_,z+d1)],toward=(x*99,y,z)) for (q0,d0),(q1,d1),e_ in(((41.8,14),(44.2,4),4),((44.2,4),(43.4,-8),-2))],G,.4,glow=True)
    # the bramble mane: rows of bent thorns, embers glowing at their roots
    for j in range(7):
        t=j/6; y=-44+88*t; z=[102,99,95,93,88,78,64][j]
        for i in range(5):
            a=(i-2)*.52+(.18 if j%2 else -.05); b=Vector((38*math.sin(a)*(1-.35*abs(t-.4)),y,z-34*(1-math.cos(a)))); d=Vector((math.sin(a)*.95,.42+.25*t,math.cos(a))).normalized(); L=(34 if i==2 else 25)*(1-.35*t)+r.uniform(-4,4); f.T([b-d*7,b+d*L*.5,b+d*L*.85+Vector((0,6,0)),b+d*L+Vector((0,12,1))],[7,4.8,2.6,.4],bark if (i+j)%3 else (.22,.09,.04),.7,seg=6,sub=2)
            if i in(1,3) : f.B(b+d*1.5+Vector((0,-6,0)),(4.2,4.2,3.2),G,.4,0,7,5,True)
    f.T([(0,52,50),(-6,72,52),(-18,86,42),(-26,90,28)],[12,9,7,6],p,.7,seg=8,sub=3); f.B((-27,91,24),(10,10,10),bark,.8,0,9,7); f.K(lambda k:[k.cyl(Vector((-27,91,24))+Vector(d)*7,Vector((-27,91,24))+Vector(d)*18,3.4,.3,seg=6) for d in((1,0,.2),(-1,0,.2),(0,1,.1),(0,-.8,.5),(0,.2,1),(-.6,.6,.5),(.6,.6,.5))],bark,.7,smooth=40)
    o=scaled(f,.001); finish(id,o,size=1024,shelf=512,q=74,tris_max=8500,view=(-.75,-1.5,.45),ao_dist=.04,ao=.6,cs=8)
def supers(id):
    vcmats(); f=F()
    for j,(c,cd,ac) in enumerate(((BL,k_(BL,.5),LB),(RE,k_(RE,.5),LR))):
        n=len(f.o); disc(f,42,c,8)
        for x in(1,-1): f.K(lambda k:k.box(x*13,0,9,19,30,13,3),IRON,.4,1); f.L([(9,20),(10,22),(10,28),(9,30)],(.18,.18,.2),.4,1,at=(x*13,2),seg=12); f.K(lambda k:k.box(x*13,-14,9,17,8,7,2),GOLD,.35,1)
        f.K(lambda k:k.prism([(-24,28),(24,28),(29,44),(28,66),(20,72),(-20,72),(-28,66),(-29,44)],-20,22,3),c,.4,1); f.K(lambda k:k.prism([(-19,34),(19,34),(22,46),(-22,46)],-23.5,-18,1.5),cd,.4,1); f.K(lambda k:k.box(0,1,26,46,40,5,1.6),GOLD,.35,1); [f.B((x*22,-20.5,z),1.9,GOLD,.3,1,6,5) for x in(1,-1) for z in(40,62)]
        # the cannon in its chest
        q=f.L([(0,26),(12,26),(14,20),(12.6,4),(11.4,-22),(14.4,-25),(14.4,-33),(10,-33),(9,-24),(0,-20)],IRON,.35,1,axis='y',seg=20); move(q,T_(0,-14,54)); [move(f.L([(R,y0),(R+1.6,y0+.8),(R+1.6,y0+4),(R,y0+4.8)],GOLD,.3,1,axis='y',seg=20),T_(0,-14,54)) for R,y0 in((12.4,-15),(13.4,3))]; move(f.L([(0,-21),(8.6,-21)],ac,.3,axis='y',seg=16,glow=True),T_(0,-14,54))
        for x in(1,-1): f.B((x*33,2,64),(13,15,12),c,.4,1,14,9); f.L([(12.4,0),(13.6,1.4),(12.4,2.8)],GOLD,.3,1,at=(x*33,2),z=61,seg=16,sy=1.15); f.T([(x*35,1,56),(x*40,-5,42),(x*37,-16,32)],[8.4,7,7.6],cd,.5,1,8,2); f.K(lambda k:k.box(x*36.5,-20,23,15,17,14,3),IRON,.35,1); [f.K(lambda k:k.cyl((x*36.5+q*5,-28,30),(x*36.5+q*5,-36,31),2.2,.3,seg=6),GOLD,.3,1,smooth=40) for q in(-1,0,1)]; f.K(lambda k:k.lathe([(4,0),(3.4,8),(0,20)],x*36,4,74,8),GOLD,.3,1,smooth=40)
        # a lamp for a face in an open helm, and the gold crest
        f.L([(17,70),(19,72),(17,76),(0,77)],cd,.4,1,seg=18); q=f.B((0,-1,89),(14.5,14.5,14.5),ac,.3,0,16,10,True); f.L([(15.5,80),(17,84),(17.4,92),(15,100),(9,106),(0,108)],c,.35,1,seg=18); w=f.o[-1]; bm=bmesh.new(); bm.from_mesh(w.data); bmesh.ops.delete(bm,geom=[g for g in bm.faces if g.calc_center_median().y<-7 and g.calc_center_median().z<99 and abs(g.calc_center_median().x)<13],context='FACES'); bm.to_mesh(w.data); bm.free(); d=w.modifiers.new('s','SOLIDIFY'); d.thickness=1.6; act(w); bpy.ops.object.modifier_apply(modifier='s'); f.K(lambda k:k.box(0,-17.2,80,3.4,3,21,1),c,.35,1)
        f.K(lambda k:k.prism([(-17,100),(-6,103),(15,99),(17,106),(9,117),(0,130),(-7,118),(-14,112)],-2.8,2.8,1.2),GOLD,.3,1,M=Rz(90)); f.S([(0,22.5,66),(0,30,44),(0,34,18)],[(1,0,0)]*3,[36,42,46],cd,1.6)
        [move(q,T_(-49 if j==0 else 49,0,0)) for q in f.o[n:]]
    o=scaled(f,.001); finish(id,o,size=1024,shelf=512,q=74,tris_max=9500,view=(-.6,-1.5,.5),ao_dist=.03,ao=.6,cs=8)
def wards(id):
    vcmats(); f=F(); r=random.Random(3)
    for j,(c,x0) in enumerate(((BL,-46),(srgb('e04aa0'),0),(RE,46))):
        n=len(f.o); disc(f,20,c,6); lite=tuple(min(1,v*1.5+.12) for v in c); f.K(lambda k:k.lathe([(15,6),(13,9),(6,12),(0,12.6)],0,0,0,9),(.12,.09,.07),.95,smooth=20); rock(f.o[-1],1.2,j)
        f.T([(0,0,7),(1.4,-.6,20),(-1.0,.5,34),(0,0,47)],[8.6,7.0,6.2,7.4],(.16,.085,.04),.75,seg=10,sub=3); [f.T([(5.2*math.cos(a),5.2*math.sin(a),12),(12*math.cos(a+.25),12*math.sin(a+.25),8.5),(15.5*math.cos(a+.4),15.5*math.sin(a+.4),6)],[3.2,2.4,.6],(.13,.07,.035),.8,seg=6) for a in(.4,1.9,3.4,5.0)]
        [f.L([(6.9,z),(8.2,z+1),(8.2,z+3),(6.9,z+4)],GOLD,.3,1,seg=16) for z in(23,41)]; f.S([(5.5,-5.5,40),(9,-8.5,31),(7.5,-10,20)],[(.7,.7,0)]*3,[5,6,2],c,.9,3,.8)
        # twigs hold the eye like a hand
        for i in range(5): a=i/5*math.tau+.3; f.T([(5*math.cos(a),5*math.sin(a),45),(17*math.cos(a),17*math.sin(a),53),(19.5*math.cos(a),19.5*math.sin(a),66),(12.5*math.cos(a),12.5*math.sin(a),79 if i%2 else 75)],[3.4,2.6,2.0,.5],(.16,.085,.04),.75,seg=6,sub=3)
        f.B((0,0,63),(14.5,14.5,14.5),lite,.15,0,20,12,True); f.B((0,-9.6,63),(8.6,6.6,8.6),k_(c,.55),.15,0,16,9); f.K(lambda k:k.prism([(0,-6.4),(2.4,0),(0,6.4),(-2.4,0)],-17.2,-14.6,.4) if j!=1 else k.prism([(3.0*math.cos(i/8*math.tau),3.0*math.sin(i/8*math.tau)) for i in range(8)],-17.2,-14.6,.4),(.01,.01,.02),.1,M=T_(0,0,63))
        if j==1: f.T([(21.5*math.cos(i/28*math.tau),21.5*math.sin(i/28*math.tau),63) for i in range(28)],1.3,GOLD,.3,1,6,1,False,True); [f.B((21.5*math.cos(a),21.5*math.sin(a),63),2.6,lite,.3,0,8,6,True) for a in(.6,2.2,3.7,5.3)]
        [move(q,T_(x0,0,0)) for q in f.o[n:]]
    o=scaled(f,.0014); finish(id,o,size=1024,shelf=512,q=74,tris_max=7000,view=(-.5,-1.5,.35),ao_dist=.03,ao=.55,cs=8)
if __name__=='__main__': run({'rift-herald':herald,'rift-blue-beast':blue,'rift-red-beast':red,'rift-super-minions':supers,'rift-wards':wards})
