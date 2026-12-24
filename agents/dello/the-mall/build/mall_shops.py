# every shop: its front, its floor and walls, its shelves (slots), and who works there. Shop frame: x right, y into the shop, z up; 0,0 = middle of the front.
W2,DP=3.72,11.8       # half width inside, depth
class Shop:
    def __init__(s,n,x,lv): global B; s.o=B; q=G[n]; s.q=q; s.st=q.stack; q.stack=list(B.stack); B=q; q.stack.append(q.stack[-1]@Matrix.Translation((x,R1+.12,lv*UP)))
    def __exit__(s,*a): global B; s.q.stack=s.st; B=s.o
def shell(id,name,k,lv,x,w=8.0,floor=('oak',(1,1,1)),walls=(CREAM,.75),back=None,ceil=WHITE,frame=INK,band=GREEN,sty='letters',open_=3.4,H=4.2,lights=6,front=True,wains=None,watt=62,tone='#fff1d6',lit=(1,.84,.64)):
    """the box of a shop, from the walkway in. Returns the place to stand in it."""
    c=Shop('low' if lv==0 else 'up',x,lv); CUR[0]=id; hw=w/2-.28; HH=5.0 if lv==0 else 4.75
    ZONE.append(dict(id=id,name=name,side=k,floor=lv,x=x,w=w)); p=P3(0,0); ZONE[-1].update(cx=r2(p.x),cy=r2(p.y),z=lv*UP,r=r2(math.radians(rot())),d=DP)
    F=lambda:(B.tex(floor[0],floor[1]) if isinstance(floor[0],str) else B.set(floor[0],floor[1])); WL=lambda:(B.tex(walls[0],walls[1]) if isinstance(walls[0],str) else B.set(walls[0],walls[1])); BK=(lambda:(B.tex(back[0],back[1]) if isinstance(back[0],str) else B.set(back[0],back[1]))) if back else WL
    with use('hall'):      # what you see from the walkway
        if lv==0 or True: B.tex('terrazzo'); Q([(-hw,-.12),(hw,-.12),(hw,.22),(-hw,.22)],0)
        B.set(band,.45) if not isinstance(band[0],str) else B.tex(*band); B.box(0,.10,3.5,2*hw,.34,HH-3.5,0); B.set(frame,.4); B.box(0,.06,3.38,2*hw+.02,.44,.14,.01)
        if front:
            g=(2*hw-open_)/2
            for s in(-1,1):
                B.set((.75,.85,.88),.05,mat='glass'); B.poly([(s*open_/2,.08,.10),(s*hw,.08,.10),(s*hw,.08,3.4),(s*open_/2,.08,3.4)]); B.set(frame,.4); B.box(s*(open_/2+g/2),.08,0,g,.12,.10); [B.box(q,.08,0,.07,.12,3.4) for q in(s*open_/2,s*hw,s*(open_/2+g/2))]; wall_solid((s*open_/2,.08),(s*hw,.08),.16)
            brass(); B.box(0,.05,0,open_,.05,.012)
        sign(0,-.115,3.5+(HH-3.5)*.52,min(2*hw-.8,.95*len(name)*.42+1.0),.66,name,sty,tone=tone); lamp(0,-.35,HH-.02,2*hw*.8,.06,26,shape=False,tilt=(-20,0)); spot(id,0,-2.3,0)
    SK=(lambda:B.set((.045,.036,.030),.6)) if id in('kingdom','arcade','space','track','skate') else (lambda:B.set(tuple(q*.5 for q in STONE),.6))
    F(); Q([(-hw,.22),(hw,.22),(hw,DP),(-hw,DP)],0); B.tex(*ceil) if isinstance(ceil[0],str) else B.set(ceil,.85); Q([(-hw,.27),(hw,.27),(hw,DP),(-hw,DP)],H,False); B.poly([(-hw,.27,3.38),(hw,.27,3.38),(hw,.27,H),(-hw,.27,H)],toward=(0,9,4))
    wz=1.0 if wains else 0
    for s in(-1,1):
        if wains: wall((s*hw,.2),(s*hw,DP),0,wz,(lambda:B.tex(*wains) if isinstance(wains[0],str) else B.set(*wains)),(0,6)); B.set(frame,.5); B.box(s*(hw-.02),(DP+.2)/2,wz,.05,DP-.2,.05)
        wall((s*hw,.2),(s*hw,DP),wz,H,WL,(0,6)); wall_solid((s*(hw+.14),0),(s*(hw+.14),DP),.3,0,5); SK(); B.box(s*(hw-.012),(DP+.2)/2,0,.024,DP-.2,.12)
    if back!=0:
        if wains: wall((-hw,DP),(hw,DP),0,wz,(lambda:B.tex(*wains) if isinstance(wains[0],str) else B.set(*wains)),(0,6))
        wall((-hw,DP),(hw,DP),wz,H,BK,(0,6)); wall_solid((-hw,DP+.1),(hw,DP+.1),.3,0,5); SK(); B.box(0,DP-.012,0,2*hw,.024,.12)
    n=lights//2; nx=max(2,round(w/4))
    for i in range(nx):
        xx=(i-(nx-1)/2)*(w/nx); B.set(INK,.4); B.box(xx,DP/2+.2,H-.05,.05,DP-2.2,.05)
        for j in range(n): y=1.9+(DP-3.4)*j/max(1,n-1); lamp(xx,y,H-.14,.16,.16,watt*2.0,c=lit,shape=False); B.set(INK,.35); B.cyl((xx,y,H-.05),(xx,y+.05,H-.22),.05,seg=10); B.set((1,.93,.8),.3,mat='glow'); B.cyl((xx,y+.05,H-.222),(xx,y+.052,H-.228),.043,seg=10)
    return c
def plinth(x,y,w=.6,d=.6,h=.85,c=WHITE,tag='',t=.9,face=180,sh=True): B.set(c,.5) if not isinstance(c[0],str) else B.tex(*c); B.box(x,y,.05,w,d,h-.05,.012); B.set(INK,.6); B.box(x,y,0,w-.08,d-.08,.05); solid(x,y,w,d,0,h+.3); slot(x,y,h,w,d,t,face,tag,'plinth')
def riser(x,y,w,d,h=.16,c=WHITE,tag='',t=2.6,face=180,rim=True): B.set(c,.5) if not isinstance(c[0],str) else B.tex(*c); B.box(x,y,0,w,d,h,.015); rim and (B.set((1,.9,.72),.4,mat='cove'),B.box(x,y,.015,w+.02,d+.02,.02)); solid(x,y,w,d,0,h+.5); slot(x,y,h,w,d,t,face,tag,'floor')
def table(x,y,w=2.0,d=.9,h=.80,n=3,c='oak',tag='',rows=1,face=180,t=.7):
    oak() if c=='oak' else (B.set(c,.45) if not isinstance(c[0],str) else B.tex(*c)); B.box(x,y,h-.05,w,d,.05,.008); B.set(INK,.5) if c=='oak' else 0; [B.box(x+sx*(w/2-.07),y+sy*(d/2-.07),0,.05,.05,h-.05) for sx in(-1,1) for sy in(-1,1)]; [B.box(x,y+sy*(d/2-.07),h-.12,w-.14,.03,.07) for sy in(-1,1)]; oak(.8) if c=='oak' else 0; B.box(x,y,.20,w-.12,d-.12,.025); solid(x,y,w,d,0,h+.2)
    for r in range(rows):
        for i in range(n): slot(x+(i-(n-1)/2)*w/n,y+(r-(rows-1)/2)*d/rows,h,w/n*.92,d/rows*.92,t,face,tag,'table')
def shelf(side_,y0,y1,zs=(.45,.95,1.45,1.95),n=4,d=.40,tag='',hw=None,c='oak',back=None,backc=None):
    """shelves on the left (-1) or right (1) wall, or the back (0; then y0,y1 are x)"""
    H=W2 if hw is None else hw; L=y1-y0; m=(y0+y1)/2; fr=(lambda:B.at(-H,m,0,90)) if side_==-1 else (lambda:B.at(H,m,0,-90)) if side_==1 else (lambda:B.at(m,DP-.02,0,0))
    # in this little frame: x along the wall, -y out into the room
    with fr():
        s=1
        if backc: B.set(*backc); B.box(0,-s*.01,zs[0]-.12,L,.02,zs[-1]-zs[0]+.75) 
        for z in zs:
            oak() if c=='oak' else (B.set(c,.45) if not isinstance(c[0],str) else B.tex(*c)); B.box(0,-s*d/2,z-.035,L,d,.035,.005)
            B.set((1,.9,.72),.4,mat='cove'); B.box(0,-s*(d-.03),z-.045,L-.06,.015,.008)
            for i in range(n): slot((i-(n-1)/2)*L/n,-s*d/2,z,L/n*.9,d*.95,(zs[1]-zs[0]-.08) if len(zs)>1 else .5,180,tag,'shelf')
        B.set(INK,.45); [B.box(q,-s*d/2,zs[0]-.10,.025,d,zs[-1]-zs[0]+.12) for q in(-L/2,L/2)]; solid(0,-s*d/2,L,d,0,2.2)
def counter(x,y,w=2.2,rz=0,c=GREEN,who=None,h=.98,top='oak',tag='till'):
    """the till: customers on the -y side, the crew behind it"""
    with B.at(x,y,0,rz):
        B.set(c,.45) if not isinstance(c[0],str) else B.tex(*c); B.box(0,0,.08,w,.62,h-.12,0,skip='-y,+z'); panelled(-w/2,w/2,.08,h-.14,-.31,max(2,round(w/.75))); B.poly([(-w/2,-.31,h-.14),(w/2,-.31,h-.14),(w/2,-.31,h-.04),(-w/2,-.31,h-.04)],toward=(0,-9,h)); B.set(INK,.6); B.box(0,.02,0,w-.06,.54,.08); oak() if top=='oak' else B.tex('marble'); B.box(0,0,h-.04,w+.08,.72,.04,.008); brass(); B.box(0,-.312,h-.14,w,.012,.03); solid(0,0,w+.06,.72,0,h+.2); slot(w*.28,.05,h,.5,.5,.5,180,tag,'counter'); slot(-w*.22,-.05,h,w*.4,.4,.5,180,'counter','counter')
        if who: post(who,w*.05,.72,180)
def rug(x,y,w,d,c=(.35,.10,.07)):
    """a woven rug: border, stripe, field, side by side so no black line creeps in between"""
    t=lambda k,n='carpet':B.tex(n,tuple(min(3.2,q*4*k*.62) for q in c)); z=.014; t(.72); [B.poly([(x+a*w/2,y+b*d/2,0),(x+a2*w/2,y+b2*d/2,0),(x+a2*w/2,y+b2*d/2,z),(x+a*w/2,y+b*d/2,z)],away=(x,y,0)) for a,b,a2,b2 in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]; ringq(x,y,z,w,d,w-.26,d-.26); B.tex('carpet',tuple(min(2.4,(q*.35+.34)*4) for q in c)); ringq(x,y,z,w-.26,d-.26,w-.34,d-.34); t(.85); ringq(x,y,z,w-.34,d-.34,w-.44,d-.44); t(1.12,'weave'); Q([(x-w/2+.22,y-d/2+.22),(x+w/2-.22,y-d/2+.22),(x+w/2-.22,y+d/2-.22),(x-w/2+.22,y+d/2-.22)],z)
STEEL=lambda r=.3:B.set((.56,.57,.58),r,1)
def tray_stack(x,y,z,col):
    for k in range(6): B.set(col if k%2 else (.12,.12,.125),.45); B.box(x+.006*((k*7)%3-1),y,z+k*.021,.40,.29,.017,.006)
    STEEL(.25); B.box(x+.40,y-.10,z,.13,.10,.15,.012); B.set((.9,.89,.86),.9); B.box(x+.40,y-.153,z+.035,.09,.012,.08)       # napkins
def kitchen(i,col):
    """the back counter of one stall, each with the machine it needs"""
    STEEL(); B.box(0,11.3,.10,4.2,.8,.82,0,skip='-y'); y=10.9
    for q in range(4):
        x0=-2.1+q*1.05; STEEL(.36); panelled(x0,x0+1.05,.10,.92,y,1,.035,.012); STEEL(.2); B.cyl((x0+.30,y-.03,.80),(x0+.75,y-.03,.80),.011,seg=8); [B.cyl((x0+e,y-.03,.80),(x0+e,y,.80),.008,seg=6,caps=False) for e in(.32,.73)]
    B.set(INK,.7); B.box(0,11.34,0,4.14,.7,.10); B.tex('tiles',(1.0,.98,.93)); B.poly([(-2.1,DP-.008,.92),(2.1,DP-.008,.92),(2.1,DP-.008,1.72),(-2.1,DP-.008,1.72)],toward=(0,0,1.3)); z=.92
    # a shelf of bowls and cups over the counter, under the menu
    if i==0:      # a hot dog roller and a bun warmer
        STEEL(.25); B.box(-.9,11.25,z,1.05,.55,.14,.015); [B.set((.62,.62,.62),.18,1) and B.cyl((-1.38,11.05+k*.058,z+.165),(-.42,11.05+k*.058,z+.165),.021,seg=8) for k in range(7)]; [B.set((.42,.13,.07),.45) and B.cyl((-1.30+a*.31,11.08+k*.058,z+.202),(-1.13+a*.31,11.08+k*.058,z+.202),.017,seg=8) for a in range(3) for k in range(0,6,1) if (a+k)%3]; B.set((.75,.85,.88),.05,mat='glass'); B.poly([(-1.42,10.97,z+.14),(-.38,10.97,z+.14),(-.38,11.12,z+.42),(-1.42,11.12,z+.42)]); STEEL(.25); B.box(.75,11.35,z,.95,.55,.50,.02); B.set((1,.9,.72),.4,mat='cove'); B.box(.75,11.071,z+.40,.75,.006,.05); B.set((.03,.02,.015),.2); B.poly([(.36,11.072,z+.06),(1.14,11.072,z+.06),(1.14,11.072,z+.38),(.36,11.072,z+.38)],toward=(.75,0,1)); [B.set((.74,.45,.19),.7) and B.lathe([(.0,-.07),(.036,-.05),(.042,0),(.036,.05),(0,.07)],.46+k*.115,11.062,z+.11+j*.12,8,'x') for k in range(6) for j in range(2)]
    if i==1:      # a deck oven with two glowing mouths, and boxes waiting
        STEEL(.32); B.box(-.75,11.32,z,1.75,.74,.74,.02)
        for j in(0,1): B.set((.02,.015,.012),.4); B.poly([(-1.5,10.948,z+.09+j*.34),(0.0,10.948,z+.09+j*.34),(0.0,10.948,z+.29+j*.34),(-1.5,10.948,z+.29+j*.34)],toward=(-.75,0,z+.2)); B.set((1,.55,.18),.4,mat='cove'); B.box(-.75,10.945,z+.105+j*.34,1.42,.004,.022); STEEL(.18); B.cyl((-1.4,10.90,z+.325+j*.34),(-.1,10.90,z+.325+j*.34),.013,seg=8)
        B.set(INK,.4); [B.cyl((.05,10.95,z+.16+j*.17),(.05,10.93,z+.16+j*.17),.025,seg=10) for j in range(4)]
        for k in range(9): B.set((.66,.60,.50) if k%2 else (.70,.65,.56),.9); B.box(1.15+.008*((k*5)%3),11.3,z+k*.046,.46,.46,.043,.003)
    if i==2:      # two tall stock pots, a stack of bowls, a bamboo steamer
        for x,r,h in((-1.35,.24,.42),(-.72,.21,.36)): STEEL(.22); B.lathe([(0,0),(r,.0),(r,h),(r+.012,h+.006),(r+.012,h+.02),(r*.6,h+.045),(.03,h+.055),(.03,h+.085),(0,h+.09)],x,11.35,z+.03,22); B.set(INK,.5); B.box(x,11.35,z,2*r+.05,2*r+.05,.03,.005); STEEL(.22); [B.box(x+e*(r+.03),11.35,z+h*.72,.06,.10,.018,.006) for e in(-1,1)]
        for k in range(7): B.set((.80,.79,.75) if k%2 else (.07,.16,.24),.25); B.lathe([(.045,0),(.05,.01),(.095,.055),(.10,.062),(.092,.058)],.15,11.3,z+k*.03,16)
        for k in range(3): B.set((.55,.38,.17),.7); B.lathe([(0,0),(.17,0),(.17,.085),(.155,.085),(0,.080)],.85,11.35,z+k*.088,20); B.set((.36,.23,.09),.7); B.lathe([(.172,.03),(.174,.045),(.172,.06)],.85,11.35,z+k*.088,20)
        B.set((.60,.42,.20),.7); B.lathe([(.17,0),(.13,.05),(.05,.075),(0,.08)],.85,11.35,z+.264,20)
    if i==3:      # soft serve machine, jars of sprinkles, a cake stand
        STEEL(.22); B.box(-1.0,11.36,z,.62,.62,.80,.03); B.set((.85,.80,.78),.3); B.box(-1.0,11.045,z+.52,.56,.02,.22,.008); [B.set((.05,.05,.055),.4) and B.cyl((-1.0+e*.17,11.03,z+.50),(-1.0+e*.17,10.97,z+.47),.022,seg=10) for e in(-1,0,1)]; [STEEL(.2) and B.cyl((-1.0+e*.17,10.99,z+.50),(-1.0+e*.17,10.93,z+.60),.009,seg=6) for e in(-1,0,1)]; STEEL(.3); B.box(-1.0,10.99,z+.02,.50,.14,.02)
        for k,c in enumerate(((.80,.10,.18),(.95,.70,.10),(.20,.55,.75),(.30,.16,.08),(.92,.90,.85))): B.set(c,.8); B.lathe([(0,.004),(.052,.004),(.052,.13+.02*(k%3)),(0,.14+.02*(k%3))],-.15+k*.14,11.35,z,12); STEEL(.25); B.lathe([(.058,.185),(.058,.21),(0,.215)],-.15+k*.14,11.35,z,12); B.set((.75,.85,.88),.05,mat='glass'); B.lathe([(.056,.0),(.056,.186)],-.15+k*.14,11.35,z,12)
        B.set((.86,.85,.82),.3); B.lathe([(0,0),(.09,0),(.02,.03),(.02,.12),(.17,.135),(.17,.15),(0,.15)],1.2,11.3,z,20); B.set((.62,.22,.30),.6); B.lathe([(0,.15),(.135,.15),(.135,.25),(.125,.262),(0,.262)],1.2,11.3,z,20); B.set((.93,.88,.82),.5); B.lathe([(.138,.24),(.13,.27),(0,.272)],1.2,11.3,z,20)
    if i==4:      # espresso machine, grinder, cups upside down on top
        STEEL(.2); B.box(-.85,11.32,z+.07,.92,.52,.36,.03); B.box(-.85,11.10,z,.90,.42,.05,.01); B.set(tuple(q*1.6 for q in col),.35); B.box(-.85,11.052,z+.29,.80,.02,.12,.006)
        for e in(-.22,.22): STEEL(.15); B.cyl((-.85+e,11.02,z+.30),(-.85+e,11.02,z+.24),.034,seg=12); B.set(INK,.4); B.cyl((-.85+e,11.0,z+.245),(-.85+e,10.86,z+.235),.013,.017,8); B.set((.90,.88,.84),.3); B.lathe([(0,0),(.022,0),(.034,.05),(.030,.05),(0,.012)],-.85+e,11.02,z+.05,12)
        for k in range(10): B.set((.90,.88,.84),.3); B.lathe([(.034,0),(.022,.055),(0,.055)],-1.22+(k%5)*.18,11.25+(k//5)*.14,z+.43,10)
        B.set(INK,.4); B.box(.05,11.32,z,.20,.30,.30,.015); B.set((.75,.85,.88),.05,mat='glass'); B.lathe([(.05,.30),(.09,.50),(.09,.52)],.05,11.32,z,14); B.set((.13,.06,.03),.7); B.lathe([(0,.305),(.048,.305),(.082,.46),(0,.47)],.05,11.32,z,14); STEEL(.25); B.lathe([(.092,.52),(.092,.54),(0,.55)],.05,11.32,z,14)
        for k in range(4): B.set((.42,.28,.16) if k%2 else (.52,.40,.27),.9); B.box(.62+k*.24,11.38,z,.18,.12,.30,.02); B.set((.88,.84,.76),.7); B.box(.62+k*.24,11.317,z+.10,.11,.004,.09)
def paint(P,c,k=1,ro=.75):
    """a painted shape on the back wall; k = which coat of paint it is"""
    B.set(c,ro); B.poly([(x,DP-.02-.0025*k,z) for x,z in P],toward=(0,0,2))
def arc(cx,cz,r0,r1,a0,a1,c,k=1,n=28):
    A=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]; [paint([(cx+r0*math.cos(a),cz+r0*math.sin(a)),(cx+r1*math.cos(a),cz+r1*math.sin(a)),(cx+r1*math.cos(b),cz+r1*math.sin(b)),(cx+r0*math.cos(b),cz+r0*math.sin(b))],c,k) for a,b in zip(A,A[1:])]
def neon(pts,c='neon',r=.014):
    B.set((1,.9,.72),.4,mat=c); [B.cyl(a,b,r,seg=6,caps=False) for a,b in zip(pts,pts[1:])]
def shops():
    global B
    k=0
    with side(0):
        # ---- From The Road
        c=shell('road','From The Road',0,0,-8,floor=('oak',(.95,.90,.80)),walls=(CREAM,.8),wains=('plank',(1,.95,.9)),frame=INK,band=('roughwood',(1.15,1.0,.8)),tone='#ffd9a0')
        rug(0,3.4,4.2,2.4,(.10,.14,.09)); riser(0,3.4,1.5,1.5,.18,('roughwood',(1,.9,.75)),'hero',1.5); shelf(-1,4.6,9.8,(.5,1.1,1.7),3,.45); table(2.35,5.6,1.7,1.1,.8,2); plinth(-1.2,6.6,.7,.7,.7,('roughwood',(1,.9,.75))); plinth(.6,7.4,.7,.7,.7,('roughwood',(1,.9,.75))); counter(1.6,9.9,2.2,0,('roughwood',(.9,.75,.6)),'cashier'); [(slot(x,y,0,w,d,t,f,g,'floor'),solid(x,y,*((d,w) if f in(90,-90) else (w,d)),0,1.1)) for x,y,w,d,t,f,g in((2.85,2.2,1.25,1.35,.5,90,'pallet'),(-2.85,3.4,.8,1.35,1.2,-60,'handcart'))]; slot(2.85,2.2,.305,.7,.7,1.3,90,'carton','plinth'); sign(0,DP-.04,2.6,3.6,1.4,'roadmap','poster',180)
        B.tex('bark'); [B.cyl((-3.3+i*.0,1.2+i*.46,0),(-3.3,1.2+i*.46,2.9),.19,.17,12,capmat='logend') for i in range(3)]; solid(-3.3,1.66,.4,1.4); c.__exit__(None)
        # ---- Room & Board
        c=shell('home','Room & Board',0,0,8,floor=('parquet',(1,.95,.88)),walls=((.80,.74,.64),.85),back=((.10,.16,.14),.8),frame=(.45,.30,.16),band=((.80,.74,.64),.6) if False else (.62,.52,.38),tone='#fff3dc',watt=56)
        rug(-1.7,3.6,3.2,2.8,(.42,.34,.24)); rug(1.6,8.6,3.0,3.4,(.16,.20,.22)); [slot(*q) for q in((-2.35,4.6,.015,2.2,1.0,1.2,180,'sofa','floor'),(-.6,2.7,.015,1.0,1.0,1.2,30,'lounge','floor'),(-2.9,2.6,.015,1.0,1.0,1.2,-60,'lounge2','floor'),(1.7,9.9,.015,2.3,2.4,1.6,180,'bed','floor'),(3.2,10.9,.0,.7,.6,.9,180,'nightstand','floor'),(1.9,3.6,0,1.3,1.3,1.0,0,'roundtable','floor'),(1.9,2.55,0,.6,.6,1.1,0,'dchair','floor'),(1.9,4.65,0,.6,.6,1.1,180,'dchair2','floor'))]; [solid(*q,0,1) for q in((-2.35,4.6,2.0,.9),(1.7,9.9,1.8,2.3),(1.9,3.6,1.1,1.1))]; shelf(-1,6.2,10.6,(.75,1.25,1.75),4,.38); table(-.6,7.0,1.6,.8,.78,3,t=1.0); slot(3.05,1.2,0,1.0,.9,1.6,160,'chalk','floor'); solid(3.05,1.2,.9,.7,0,1); slot(1.9,3.6,2.84,.6,.6,1.4,180,'pendant','hang'); c.__exit__(None)
        # ---- The Sample Room: every surface as something you can hold
        c=shell('surfaces','The Sample Room',0,1,-8,floor=('concrete',(1.15,1.1,1.0)),walls=((.70,.66,.58),.9),back=((.13,.105,.085),.9),frame=INK,band=(.13,.105,.085),tone='#f4e6cc',watt=66,lit=(1,.92,.80))
        table(0,3.6,3.0,1.2,.86,4,'oak','swatch',2,180,.5); table(0,6.6,3.0,1.2,.86,4,'oak','swatch',2,180,.5); shelf(-1,1.6,9.6,(.55,1.15,1.75),6,.36,'swatch'); shelf(1,1.6,7.4,(.55,1.15,1.75),4,.36,'swatch'); shelf(0,-3.2,3.2,(1.0,1.6),5,.34,'swatch'); counter(2.5,9.3,1.9,-90,(.13,.105,.085)); c.__exit__(None)
        # ---- Makers' Row: every object here opens the site of whoever made it
        c=shell('makers',"Makers' Row",0,1,8,floor=('plank',(1.9,1.8,1.6)),walls=(CREAM,.8),back=((.42,.12,.05),.8),frame=(.42,.12,.05),band=(.42,.12,.05),tone='#ffe6bd',watt=66)
        [plinth(x,y,.95,.95,.72,CREAM,'maker',1.2,f) for x,y,f in((-2.5,2.6,205),(2.5,2.6,155),(-2.5,5.4,205),(2.5,5.4,155),(-2.5,8.2,205),(2.5,8.2,155))]; riser(0,4.6,1.7,1.7,.2,('oak',(1,1,1)),'makerhero',2.2); [slot(x,DP-.10,1.05,1.5,.1,1.5,180,'makerwall','wall') for x in(-2.4,-.8,.8,2.4)]; table(0,9.4,2.2,.8,.80,3,'oak','makersmall'); c.__exit__(None)
    with side(1):
        # ---- Summit Motors: the whole side, open to the lot behind
        DPsave=DP; c=shell('cars','Summit Motors',1,0,0,w=24,floor=((.36,.36,.355),.22),walls=((.80,.79,.76),.6),back=0,frame=(.30,.31,.32),band=(.045,.05,.055),H=4.6,lights=8,open_=9,watt=95,tone='#ffffff',lit=(1,.93,.84))
        B.set((.05,.05,.055),.5); hw=11.72
        with use('hall'): B.set((.75,.85,.88),.05,mat='glass')
        B.set((.30,.31,.32),.35,1); [B.box(x,DP,0,.16,.2,4.6) for x in(-hw,-7.8,-3.9,3.9,7.8,hw)]; B.box(0,DP,4.3,2*hw,.24,.3); B.set((.75,.85,.88),.05,mat='glass'); [B.poly([(a,DP,.1),(b,DP,.1),(b,DP,4.3),(a,DP,4.3)]) for a,b in((-hw,-7.8),(-7.8,-3.9),(3.9,7.8),(7.8,hw))]; [wall_solid((a,DP),(b,DP),.2) for a,b in((-hw,-3.9),(3.9,hw))]
        B.set((.12,.12,.125),.3); B.cyl((0,5.6,0),(0,5.6,.14),2.75,seg=48); B.set((1,.9,.72),.4,mat='cove'); B.cyl((0,5.6,.02),(0,5.6,.05),2.77,seg=48,caps=False); slot(0,5.6,.14,5.2,2.4,2,0,'turn','floor'); solid(0,5.6,3.6,3.6,0,.8) if False else SPOT.__setitem__('turntable',[r2(P3(0,5.6).x),r2(P3(0,5.6).y),.14,2.75])
        for x,y,f in((-7.6,4.2,205),(-7.4,8.9,205),(7.4,4.2,155),(7.6,8.9,155)): B.set((.42,.42,.41),.15) ; B.box(x,y,0,4.6 if False else 2.9,5.4,.012); slot(x,y,.012,2.4,5.3,2,f,'floor','floor')
        with B.at(-3.4,10.2,0,0): counter(0,0,2.0,180,(.045,.05,.055),None,top='marble')
        post('seller',3.0,3.0,200); sign(0,DP-.14,4.02,5,.44,'The lot is out back','plate',180); c.__exit__(None)
        for x0 in(-8,0,8): 
            with B.at(x0,R1+.12,0): 
                pass
    with side(1,0):
        # upstairs: arcade, toys, greenhouse
        c=shell('arcade','The Arcade',1,1,-8,floor=('funcarpet',(2.1,2.1,2.1)),walls=((.115,.070,.235),.75),ceil=(.035,.028,.06),frame=INK,band=(.05,.035,.09),sty='neon',tone='#ff9f5a',watt=26,lit=(.95,.70,1))
        for z,h,q in((2.16,.13,(.03,.46,.42)),(2.33,.13,(.92,.42,.05)),(2.50,.13,(.80,.07,.34))): B.set(q,.6); [B.poly([(s*(W2-.004),.35,z),(s*(W2-.004),DP-.02,z),(s*(W2-.004),DP-.02,z+h),(s*(W2-.004),.35,z+h)],toward=(0,5,z)) for s in(-1,1)]; B.poly([(-W2,DP-.004-.02,z),(W2,DP-.004-.02,z),(W2,DP-.004-.02,z+h),(-W2,DP-.004-.02,z+h)],toward=(0,5,z))
        [slot(-3.25,1.7+i*1.15,0,.9,.95,1.9,-90,'cab','floor') for i in range(6)]; [slot(3.25,1.7+i*1.15,0,.9,.95,1.9,90,'cab','floor') for i in range(6)]; [solid(s*3.25,1.7+i*1.15,.95,.8) for i in range(6) for s in(-1,1)]; slot(0,5.6,0,1.6,3.0,1.3,0,'arcgame','floor'); neon([(-W2+.05,.6,3.2),(-W2+.05,DP-.3,3.2),(W2-.05,DP-.3,3.2),(W2-.05,.6,3.2)],'neonp'); neon([(-W2+.05,.6,3.05),(-W2+.05,DP-.3,3.05),(W2-.05,DP-.3,3.05),(W2-.05,.6,3.05)],'neona'); counter(0,10.2,2.4,0,(.06,.04,.10)); sign(0,DP-.05,2.45,4.4,1.1,'PLAY','neonwall',180); c.__exit__(None)
        c=shell('toys','The Toy Shelf',1,1,0,floor=('oak',(1.05,1.0,.92)),walls=((.86,.62,.20),.7),back=((.70,.16,.10),.7),frame=(.65,.12,.07),band=(.90,.72,.28),tone='#fff',watt=64)
        shelf(-1,1.6,10.4,(.5,.9,1.3,1.7),6,.38,c=WHITE); shelf(0,-3.2,3.2,(.6,1.0,1.4,1.8),5,.38,c=WHITE); table(.0,3.6,1.8,1.8,.55,3,WHITE,rows=3,t=.4); B.set((.20,.38,.30),.9); B.box(0,3.6,.55,1.7,1.7,.006); rug(.2,7.0,2.6,2.2,(.10,.22,.34)); slot(.2,7.0,.02,2.0,1.6,1.2,180,'toyhero','floor'); counter(2.5,8.4,1.9,-90,(.70,.16,.10)); c.__exit__(None)
        c=shell('garden','The Greenhouse',1,1,8,floor=('brick',(1.1,.95,.85)),walls=((.72,.76,.68),.8),frame=(.88,.88,.84),band=(.12,.25,.15),tone='#f5ffe6',watt=70,lit=(1,.92,.78))
        B.set((.88,.88,.84),.45); [B.beam((x,.4,4.1),(x,DP,4.1),.05,.10) for x in(-2.4,-.8,.8,2.4)]; [B.beam((-W2,y,4.05),(W2,y,4.05),.05,.08) for y in(2,4.5,7,9.5)]
        table(-2.6,3.6,1.2,2.6,.72,1,rows=3,t=1.4); table(2.6,3.6,1.2,2.6,.72,1,rows=3,t=1.4); shelf(0,-3.0,1.2,(.6,1.15,1.7),4,.42); [slot(x,y,0,1.2,1.2,2.6,rng.uniform(0,360),'bigplant','floor') for x,y in((-2.9,6.6),(-2.8,8.6),(0,5.0),(.2,7.6),(2.9,6.4))]; [solid(x,y,.6,.6) for x,y in((-2.9,6.6),(-2.8,8.6),(0,5.0),(.2,7.6),(2.9,6.4))]; counter(2.4,9.2,1.9,0,(.30,.20,.12)); slot(-.5,9.4,0,1.3,.6,1.0,180,'planterbox','floor'); solid(-.5,9.4,1.25,.5,0,.9); post('gardener',-1.4,4.4,70); c.__exit__(None)
    with side(2):
        c=shell('kingdom',"The King's Chest",2,0,-8,floor=('block',(1.0,.93,.82)),walls=('block',(1.5,1.38,1.2)),frame=(.10,.05,.03),band=('plank',(.9,.7,.55)),ceil=('plank',(1.5,1.2,1.0)),sty='gold',tone='#ffcf7a',watt=260,lit=(1,.74,.46))
        B.tex('plank',(.8,.62,.5)); [B.box(0,y,3.85,7.44,.26,.30) for y in(2.2,4.8,7.4,10)]; [B.box(s*3.55,y,0,.26,.26,3.9) for s in(-1,1) for y in(2.2,4.8,7.4,10)]; rug(0,5.6,1.7,8.4,(.17,.014,.014)); riser(0,10.2,2.4,1.9,.32,('block',(1.4,1.3,1.1)),'throne',2.6,180,False); plinth(2.6,1.9,.8,.8,.9,('plank',(1,.8,.62)),'crown'); plinth(2.75,10.5,.55,1.2,.62,('plank',(1,.8,.62)),'yoke'); plinth(2.7,6.65,.7,.7,.62,('plank',(1,.8,.62)),'bucket'); plinth(-2.6,10.4,.95,1.0,.7,('plank',(1,.8,.62)),'cottage'); [(slot(x,y,0,w,d,t,f,g,'floor'),solid(x,y,*((d,w) if f in(90,-90) else (w,d)),0,1.1)) for x,y,w,d,t,f,g in((2.75,4.4,2.6,1.0,1.1,90,'supper'),(2.8,8.3,1.9,.95,.8,90,'chest'),(-2.75,3.1,1.2,2.8,2.0,180,'horse'),(-2.95,7.2,4.0,.95,1.2,-90,'plough'),(-1.62,10.3,.42,.42,2.0,180,'candle'),(1.62,10.3,.42,.42,2.0,180,'candle'))];  slot(-3.60,3.5,1.4,1.4,.1,2.2,-90,'banner','wall'); slot(3.60,3.5,1.4,1.4,.1,2.2,90,'banner2','wall'); c.__exit__(None)
        c=shell('people','Casting',2,0,8,floor=((.80,.79,.77),.5),walls=((.86,.85,.83),.8),frame=INK,band=(.72,.10,.07),tone='#fff',watt=78,lit=(1,.93,.84))
        for i in range(7): riser((-2.9,-2.9,-2.9,0,2.9,2.9,2.9)[i],(2.4,5.0,7.6,6.4,2.4,5.0,7.6)[i],1.3,1.3,.14,(.14,.14,.145),'cast',2.2,(-90,-90,-90,180,90,90,90)[i])
        for x in(-2.4,-.8,.8,2.4): plinth(x,10.4,.01,.01,.01) if False else riser(x,10.5,1.2,1.2,.14,(.14,.14,.145),'cast',2.2,180); 
        [neon([(s*W2*.985,y0,.3),(s*W2*.985,y0,2.6)],'glow',.03) for s in(-1,1) for y0 in(1.2,3.7,6.3,8.9)]; c.__exit__(None)
        c=shell('track','Last Light Garage',2,1,-8,floor=((.30,.30,.295),.35),walls=((.10,.105,.11),.6),back=((.60,.20,.04),.6),ceil=(.10,.10,.105),frame=(.60,.20,.04),band=(.06,.062,.066),tone='#ffb067',watt=80,lit=(1,.9,.78))
        B.set((.85,.85,.82),.7); [B.box(-1.4+i*.4+(j%2)*.2,1.1+j*.2,0,.2,.2,.004) for i in range(8) for j in range(2)]; [paint([(-3.72+i*.31,2.75+j*.31),(-3.72+(i+1)*.31,2.75+j*.31),(-3.72+(i+1)*.31,2.75+(j+1)*.31),(-3.72+i*.31,2.75+(j+1)*.31)],(.88,.86,.80) if (i+j)%2 else (.03,.03,.032)) for i in range(24) for j in range(2)]; paint([(-3.72,2.60),(3.72,2.60),(3.72,2.68),(-3.72,2.68)],(.88,.86,.80)); paint([(-3.72,3.44),(3.72,3.44),(3.72,3.52),(-3.72,3.52)],(.88,.86,.80)); slot(0,5.6,0,2.4,4.8,1.6,160,'garagecar','floor'); solid(0,5.6,2,4.4); shelf(-1,2.4,9.8,(.5,1.05,1.6),4,.45,c=(.16,.165,.17)); [plinth(2.95,y,.75,.75,.6,(.60,.20,.04)) for y in(2.4,4.2)]; [(slot(x,y,0,w,d,t,f,g,'floor'),solid(x,y,*((d,w) if f in(90,-90) else (w,d)),0,1.1)) for x,y,w,d,t,f,g in((2.95,5.95,.8,.8,1.3,90,'tyres'),(2.85,8.1,2.1,1.25,2.5,90,'pitcart'),(2.8,10.5,.5,1.45,1.1,90,'jack'),(1.55,2.5,.42,.42,.8,180,'cone'),(-1.6,8.9,.42,.42,.8,180,'cone'))];  counter(0,10.3,2.6,0,(.16,.165,.17)); c.__exit__(None)
        c=shell('space','Liftoff',2,1,8,floor=((.045,.05,.065),.25),walls=((.025,.03,.055),.6),ceil=(.02,.022,.035),frame=(.62,.64,.68),band=(.03,.035,.06),tone='#cfe4ff',watt=52,lit=(.86,.92,1))
        [neon([(s*W2*.985,.6,z),(s*W2*.985,DP-.2,z)],'neonb',.012) for s in(-1,1) for z in(.18,3.4)]; riser(0,5.4,2.6,2.6,.3,(.62,.64,.68),'hero',2.6); [plinth(-2.9,y,1.3,1.15,.8,(.62,.64,.68),g,1.0) for y,g in((2.6,'model'),(5.0,'model'),(7.4,''))]; [plinth(2.7,y,.75,.75,.9,(.62,.64,.68)) for y in(5.0,7.4)]; [(slot(x,y,0,w,d,t,f,g,'floor'),solid(x,y,*((d,w) if f in(90,-90) else (w,d)),0,1.1)) for x,y,w,d,t,f,g in((2.8,2.6,2.1,1.1,.9,90,'crate'),)];  [plinth(x,10.4,.8,.8,.9,(.62,.64,.68)) for x in(-2.2,0,2.2)]; sign(0,DP-.05,2.7,6.4,2.2,'stars','poster',180); c.__exit__(None)
    with side(3):
        # ---- Triangle: the store everyone wants
        c=shell('triangle','TRIANGLE',3,0,-8,floor=('marble',(1,.96,.88)),walls=(CREAM,.6),back=((.13,.075,.045),.4),frame=BRASS,band=(.13,.075,.045),sty='gold',tone='#ffd98c',watt=70)
        def tri(y,s,z0=0.0,t=.16): P=[(-s,y,z0),(s,y,z0),(0,y,z0+s*1.732)]; B.set((.13,.075,.045),.35); [B.beam(a,b,.30,t) for a,b in zip(P,P[1:]+P[:1])]; brass(.18); [B.beam(tuple(Vector(a)*.955+Vector((0,y,z0+s*.577))*.045),tuple(Vector(b)*.955+Vector((0,y,z0+s*.577))*.045),.33,.03) for a,b in zip(P,P[1:]+P[:1])]; neon([tuple(Vector(p)*.93+Vector((0,y,z0+s*.577))*.07) for p in(P+P[:1])],'glow',.016)
        tri(9.6,2.0,.05); slot(0,9.6,0,3.4,.2,3,180,'demo','portal')
        for x in(-2.4,2.4):
            for y in(2.8,5.6): B.set((.13,.075,.045),.35); B.prism([(x-.42,.0),(x+.42,.0),(x+.30,.92),(x-.30,.92)],y-.36,y+.36,.01); brass(.2); B.box(x,y,.92,.64,.76,.025,.005); solid(x,y,.86,.74,0,1.2); slot(x,y,.945,.5,.5,.5,180,'gun','plinth')
        B.set(CREAM,.4); B.lathe([(.0,.0),(.62,.0),(.50,.12),(.30,.5),(.34,.86),(.62,.94),(.62,.98),(0,.98)],0,4.2,0,3,smooth=False); solid(0,4.2,.9,.9); slot(0,4.2,.98,.6,.6,.5,180,'gunhero','plinth'); shelf(-1,7.6,11,(1.0,1.5),4,.34,c=(.13,.075,.045)); shelf(1,7.6,11,(1.0,1.5),4,.34,c=(.13,.075,.045)); post('keeper_triangle',1.1,6.4,200); c.__exit__(None)
        # ---- Shift
        c=shell('friend','Shift',3,0,8,floor=((.74,.75,.77),.18),walls=((.82,.83,.86),.45),frame=(.70,.71,.74),band=(.80,.81,.85),tone='#20303a',sty='dark',watt=74,lit=(.95,.95,1))
        for x,y,r,h in((0,4.0,.95,.42),(-2.4,3.0,.5,.8),(2.4,3.0,.5,.8),(-2.5,5.8,.5,.95),(2.5,5.8,.5,.95),(-1.4,8.0,.5,.7),(1.4,8.0,.5,.7)): B.set((.86,.87,.90),.25); B.lathe([(0,0),(r*.8,0),(r*.72,h*.5),(r,h-.05),(r,h),(0,h)],x,y,0,32); B.set((1,.9,.72),.4,mat='neonb'); B.lathe([(r*.82,.01),(r*.82,.03)],x,y,0,32); solid(x,y,r*1.6,r*1.6,0,1); slot(x,y,h,r*1.6,r*1.6,.9,180,'friendhero' if r>.9 else 'friend','plinth')
        B.set((.70,.71,.74),.06,1); wall((-W2*.7,DP-.03),(W2*.7,DP-.03),.5,3.3,lambda:B.set((.75,.76,.79),.05,1),(0,5)); counter(-2.0,10.2,1.8,0,(.70,.71,.74),None,top='marble'); post('keeper_shift',1.0,5.6,190); c.__exit__(None)
        c=shell('holiday','Seasons',3,1,-8,floor=('oak',(.92,.86,.78)),walls=((.10,.20,.15),.75),back=((.45,.05,.05),.75),frame=(.80,.62,.33),band=(.45,.05,.05),sty='gold',tone='#ffe3a6',watt=58,lit=(1,.78,.52))
        rug(0,5.4,3.2,3.2,(.21,.018,.016)); slot(0,5.4,.015,1.8,1.8,2.8,0,'tree','floor'); solid(0,5.4,1.0,1.0); table(-2.6,3.4,1.2,2.0,.8,1,rows=3); table(2.6,3.4,1.2,2.0,.8,1,rows=3); shelf(-1,6.4,10.6,(.7,1.25,1.8),4,.4); shelf(1,6.4,10.6,(.7,1.25,1.8),4,.4); counter(0,10.2,2.2,0,(.80,.62,.33)); [(slot(x,y,0,w,d,t,f,g,'floor'),solid(x,y,*((d,w) if f in(90,-90) else (w,d)),0,1.1)) for x,y,w,d,t,f,g in((-1.15,8.2,1.0,.55,.5,165,'hay'),(-.1,8.45,1.0,.55,.5,190,'hay'),(1.15,8.1,1.0,1.0,1.1,200,'turkey'),(-1.5,7.2,.4,1.1,.9,150,'dog'))]; c.__exit__(None)
        c=shell('open','This space is open',3,1,8,floor=('concrete',(1.1,1.08,1.04)),walls=((.84,.83,.80),.9),frame=(.6,.58,.54),band=(.84,.83,.80),sty='dark',tone='#4a4036',watt=44)
        oak(); [B.box(x,6.4,0,.08,.08,.75) for x in(-.9,.9)]; B.box(0,6.4,.75,2.1,.8,.05); [B.beam((x,6.05+q,0),(x,6.7-q,.75),.05,.05) for x in(-.9,.9) for q in(0,)]; slot(0,6.4,.80,1.2,.7,.6,180,'openplans','table'); solid(0,6.4,2.1,.8); sign(0,DP-.05,2.2,5.2,2.2,'open','poster',180); c.__exit__(None)
    with side(4):
        c=shell('skate','Drop In',4,0,-8,floor=('concrete',(1,.98,.95)),walls=('brick',(1.6,1.45,1.35)),frame=INK,band=(.92,.60,.10),sty='dark',tone='#141210',watt=66)
        for i in range(5): slot(-3.62,2.2+i*.95,1.10,.3,.1,.9,-90,'deckwall','hang')
        for i in range(5): slot(3.62,2.2+i*.95,1.10,.3,.1,.9,90,'deckwall','hang')
        table(0,3.2,2.2,.9,.72,1,tag='ride1'); [riser(x,6.0,1.1,1.6,.14,INK,'ride') for x in(-1.8,0,1.8)]; shelf(0,-3.2,3.2,(.7,1.25,1.8),5,.38,c=INK); B.tex('plank',(1.2,1.05,.85)); 
        for i in range(8): a0,a1=[math.radians(90*t/8*.8) for t in(i,i+1)]; R=1.6; f=lambda a:(9.0+R*math.sin(a),R-R*math.cos(a)); (y0,z0),(y1,z1)=f(a0),f(a1); B.poly([(-1.8,y0,z0),(1.2,y0,z0),(1.2,y1,z1),(-1.8,y1,z1)],toward=(0,6,3)) if False else None
        counter(2.4,9.2,1.9,-90,(.92,.60,.10)); c.__exit__(None)
        def repair_stand(x,y):
            # a mechanic's stand: heavy foot, sliding post with its lever, a clamp to hold a frame, and a tray for the bolts
            B.set((.10,.11,.12),.5,1); B.cyl((x,y,0),(x,y,.022),.30,seg=26); B.cyl((x,y,.022),(x,y,.05),.075,.05,seg=16); B.set((.05,.22,.27),.35,.4); B.cyl((x,y,.05),(x,y,.92),.032,seg=14); B.set((.72,.73,.75),.22,1); B.cyl((x,y,.92),(x,y,1.42),.022,seg=14); B.set((.06,.06,.065),.5); B.cyl((x,y,.86),(x,y,.96),.044,seg=14); B.beam((x+.03,y,.91),(x+.12,y,.96),.022,.016); B.cyl((x,y,1.40),(x,y,1.50),.036,seg=12)
            B.set((.72,.73,.75),.22,1); B.cyl((x,y,1.46),(x-.24,y,1.50),.018,seg=12); B.set((.06,.06,.065),.6); B.box(x-.29,y,1.525,.13,.10,.035,.008); B.box(x-.29,y,1.455,.13,.10,.035,.008); B.set((.80,.12,.06),.4); B.cyl((x-.29,y,1.56),(x-.29,y,1.62),.012,seg=8); B.beam((x-.33,y,1.625),(x-.25,y,1.625),.02,.012)
            B.set((.10,.11,.12),.5,1); B.box(x+.16,y,1.02,.24,.30,.012); [B.box(x+.16+dx,y+dy,1.02,sx,sy,.035) for dx,dy,sx,sy in((-.12,0,.008,.30),(.12,0,.008,.30),(0,.15,.24,.008),(0,-.15,.24,.008))]; B.beam((x+.02,y,1.01),(x+.10,y,1.01),.03,.012); B.set((.72,.73,.75),.25,1); [B.cyl((x+.10+i*.035,y-.07+(i%2)*.09,1.034),(x+.10+i*.035,y+.03+(i%2)*.09,1.034),.006,seg=6) for i in range(4)]
        def wall_rack(x,y):
            # two padded arms under the top tube, so the bike on the wall hangs from something
            B.set((.09,.10,.11),.45,1); B.box(x+.008,y+.05,1.80,.016,.40,.15,.004); B.set((.72,.73,.75),.25,1); [B.cyl((x+.016,y+.05+q,1.875),(x+.022,y+.05+q,1.875),.012,seg=8) for q in(-.16,.16)]
            for q,h in((-.08,1.812),(.18,1.896)): B.set((.09,.10,.11),.45,1); B.tube([(x+.01,y+q,h),(x+.245,y+q,h),(x+.262,y+q,h+.018),(x+.262,y+q,h+.055)],.009,8); B.set((.55,.06,.04),.75); B.cyl((x+.11,y+q,h),(x+.235,y+q,h),.015,seg=10)
        c=shell('bikes','Spokes',4,0,0,floor=('oak',(.9,.86,.8)),walls=((.78,.80,.78),.8),back=((.07,.20,.26),.7),frame=(.07,.20,.26),band=(.07,.20,.26),tone='#eaf6ff',watt=66)
        [riser(x,y,.9,2.1,.12,(.9,.9,.88),'ride',1.6,f) for x,y,f in((-2.2,3.4,200),(0,3.4,180),(2.2,3.4,160))]; [slot(s*3.55,y,1.35,.6,1.8,1.2,0,'hangbike','hang') for s in(-1,) for y in(6.0,)]; table(-2.3,8.6,2.0,.9,.92,3,tag='bench'); arc(0,1.05,2.36,2.56,0,180,(.86,.82,.70)); arc(0,1.05,2.10,2.20,0,180,(.10,.42,.48)); [paint([(.34*math.cos(a-.03),1.05+.34*math.sin(a-.03)),(2.10*math.cos(a-.006),1.05+2.10*math.sin(a-.006)),(2.10*math.cos(a+.006),1.05+2.10*math.sin(a+.006)),(.34*math.cos(a+.03),1.05+.34*math.sin(a+.03))],(.10,.42,.48)) for a in[math.radians(7.5+15*i) for i in range(12)]]; arc(0,1.05,0.02,.34,0,180,(.86,.82,.70),1,12); repair_stand(.6,8.0); wall_rack(-3.72,6.0); solid(.6,8.0,.5,.5); post('mechanic',-.4,7.6,120); shelf(0,-3.2,3.2,(1.3,1.8),5,.36); counter(2.6,7.0,1.8,-90,(.07,.20,.26)); c.__exit__(None)
        c=shell('scooters','Glide',4,0,8,floor=((.80,.80,.79),.3),walls=((.86,.87,.87),.7),back=((.10,.42,.34),.6),frame=(.86,.87,.87),band=(.10,.42,.34),tone='#f2fff9',watt=74,lit=(1,.94,.86))
        [riser(x,y,.9,1.7,.14,(.10,.42,.34),'ride',1.6,f) for x,y,f in((-2.4,3.0,200),(0,4.2,180),(2.4,3.0,160),(-2.4,6.4,200),(2.4,6.4,160))]; [neon([(-W2*.98,y,.4),(-W2*.98,y,3.2)],'neong',.014) for y in(1.5,4.2,6.9,9.6)]; [neon([(W2*.98,y,.4),(W2*.98,y,3.2)],'neong',.014) for y in(1.5,4.2,6.9,9.6)]; sw=lambda x,o:1.05+o+1.75*(1/(1+math.exp(-(x-.35)*1.9))); [[paint([(a,sw(a,o)),(b,sw(b,o)),(b,sw(b,o)+h),(a,sw(a,o)+h)],q,1) for a,b in[(-3.72+7.44*i/40,-3.72+7.44*(i+1)/40) for i in range(40)]] for o,h,q in((0,.30,(.90,.93,.90)),(.40,.13,(.05,.24,.20)),(.63,.06,(.90,.93,.90)))]; counter(0,9.8,2.4,0,(.86,.87,.87)); c.__exit__(None)
        # ---- the food court: one long room, open to the walkway
        c=shell('food','Food Court',4,1,0,w=24,floor=('tiles',(1,.97,.9)),walls=(CREAM,.75),back=((.10,.16,.14),.6),frame=(.45,.30,.16),band=(.13,.075,.045),front=False,H=4.2,lights=6,open_=23,watt=60,tone='#ffe0a8',wains=(GREEN,.45))
        cs=[('Coney Counter',(.62,.08,.05)),('Slice',(.86,.44,.08)),('Noodle House',(.05,.16,.22)),('Sweet Spot',(.74,.32,.40)),('Morning Cup',(.28,.17,.10))]
        for i,(n,col) in enumerate(cs):
            with B.at(-9.2+i*4.6,0,0):
                B.set(col,.45); B.box(0,8.7,.10,4.2,.66,.86,0,skip='-y,+z'); panelled(-2.1,2.1,.10,.80,8.37,6); B.poly([(-2.1,8.37,.80),(2.1,8.37,.80),(2.1,8.37,.96),(-2.1,8.37,.96)],toward=(0,0,.9)); B.set(INK,.6); B.box(0,8.74,0,4.14,.56,.10); B.tex('marble'); B.box(0,8.66,.96,4.3,.82,.04,.006); brass(); B.box(0,8.35,.80,4.2,.02,.03); B.set((.75,.85,.88),.05,mat='glass'); B.poly([(-1.9,8.42,1.0),(.4,8.42,1.0),(.4,8.52,1.36),(-1.9,8.52,1.36)]); B.poly([(-1.9,8.52,1.36),(.4,8.52,1.36),(.4,8.86,1.36),(-1.9,8.86,1.36)]); solid(0,8.7,4.3,.8,0,1.2); [slot(-1.6+j*.55,8.70,1.0,.46,.42,.34,180,'eat%d'%i,'counter') for j in range(4)]; slot(1.55,8.66,1.0,.45,.45,.5,180,'till','counter')
                B.set(col,.5); B.box(0,9.2,2.75,4.4,1.2,.78,.02); sign(0,8.59,3.14,3.7,.52,n,'letters',180,tone='#fff4dc'); lamp(0,9.0,2.74,3.6,.3,40); kitchen(i,col); brass(); B.beam((-1.9,8.52,1.365),(.4,8.52,1.365),.014,.014); [B.beam((q,8.42,1.0),(q,8.52,1.36),.014,.014) for q in(-1.9,.4)]; tray_stack(.86,8.74,1.0,col); sign(0,DP-.03,2.15,3.4,.80,'menu%d'%i,'menu',180); solid(0,11.3,4.2,.9)
                if i<4: B.set(CREAM,.7); B.box(2.3,10.1,0,.14,3.2,2.75); solid(2.3,10.1,.2,3.2,0,3)
                if i in(0,): post('cook',-.6,9.6,180)
        for j,(x,y) in enumerate([(-9.4,3.0),(-6.6,4.6),(-3.8,3.0),(-1.2,4.8),(1.6,3.0),(4.4,4.6),(7.0,3.0),(9.6,4.7),(-9.2,6.4),(-3.9,6.2),(1.5,6.3),(7.0,6.3)]):
            with B.at(x,y,0,rng.choice([0,45,20])):
                oak(1.05); B.box(0,0,.71,.85,.85,.04,.008); B.set(INK,.45); B.cyl((0,0,.03),(0,0,.71),.035,seg=10); B.box(0,0,0,.5,.5,.03,.005); solid(0,0,.8,.8,0,.85); slot(0,0,.75,.5,.5,.3,0,'tray','table')
                for i in range(4 if j%2 else 2):
                    with B.at(0,0,0,360/(4 if j%2 else 2)*i): B.set([(.62,.08,.05),(.10,.42,.34),(.86,.44,.08),CREAM][(i+j)%4],.4); B.box(0,-.68,.43,.40,.40,.03,.01); B.poly([(-.19,-.87,.46),(.19,-.87,.46),(.18,-.93,.84),(-.18,-.93,.84)]); B.set((.6,.61,.62),.3,1); [B.beam((sx*.17,-.68+sy*.17,0),(sx*.15,-.68+sy*.15,.43),.02,.02,caps=False) for sx in(-1,1) for sy in(-1,1)]; [B.beam((sx*.17,-.87,.44),(sx*.17,-.925,.82),.018,.018,caps=False) for sx in(-1,1)]; seat(0,-.66,.46,0); solid(0,-.68,.38,.38,0,.5)
        c.__exit__(None)
# ---- outside: the lot, the plazas, the snow
def outside_door(F,hw,nm):
    """one of the three ways in, seen from outside: brick front, stone trim, our name, a canopy with lights"""
    f=F+.45
    B.tex('brick',(1.25,1.1,1.0)); [B.poly([(s*3.3,f,.75),(s*10.7,f,.75),(s*10.7,f,11),(s*3.3,f,11)],toward=(0,F+99,5)) for s in(-1,1)]; B.poly([(-3.3,f,4.42),(3.3,f,4.42),(3.3,f,11),(-3.3,f,11)],toward=(0,F+99,5)); [B.poly([(s*10.7,f,0),(s*10.7,F-.3,0),(s*10.7,F-.3,11),(s*10.7,f,11)],toward=(s*99,F,5)) for s in(-1,1)]; B.poly([(-3.3,F,4.42),(3.3,F,4.42),(3.3,f,4.42),(-3.3,f,4.42)],toward=(0,F,-9)); [B.poly([(s*3.3,F,0),(s*3.3,f,0),(s*3.3,f,4.42),(s*3.3,F,4.42)],toward=(0,F,2)) for s in(-1,1)]
    B.set((.62,.58,.52),.7); [B.box(s*7.0,f+.05,0,7.4,.10,.75,.01) for s in(-1,1)]; [B.box(x,f+.09,0,.46,.18,11.0,.02) for x in(-10.6,-3.62,3.62,10.6)]; B.box(0,f+.06,5.5,20.8,.13,.24,.01); B.box(0,f-.10,11.0,22.1,.72,.34,.03); B.box(0,f-.05,10.62,21.8,.40,.14,.02)
    for x in(-8.7,-5.5,5.5,8.7):      # tall windows above, lamps beside the doors
        B.set((.62,.58,.52),.7); B.box(x,f+.05,6.45,1.5,.12,.14,.01); B.box(x,f+.05,9.3,1.5,.12,.20,.01); B.set((.02,.03,.035),.06); B.poly([(x-.6,f+.012,6.6),(x+.6,f+.012,6.6),(x+.6,f+.012,9.3),(x-.6,f+.012,9.3)],toward=(x,F+99,8)); B.set(GREEN,.4); [B.box(x+q,f+.03,6.6,.05,.05,2.7) for q in(-.6,0,.6)]; [B.box(x,f+.03,z,1.2,.05,.05) for z in(7.45,8.35)]
    for s in(-1,1): B.set(GREEN,.4); B.box(s*5.5,f+.08,2.15,.16,.14,.5,.01); B.set((1,.93,.8),.3,mat='glow'); B.cyl((s*5.5,f+.20,2.28),(s*5.5,f+.20,2.58),.06,seg=10); lamp(s*5.5,f+.5,2.6,.2,.2,60,shape=False)
    B.set(GREEN,.4); B.box(0,F+1.95,3.10,8.4,3.0,.24,0,skip='-z'); B.set(WHITE,.8); B.poly([(-4.2,F+.45,3.10),(4.2,F+.45,3.10),(4.2,F+3.45,3.10),(-4.2,F+3.45,3.10)],toward=(0,F,-9)); brass(); B.box(0,F+3.462,3.12,8.44,.024,.05); [B.box(s*4.212,F+1.95,3.12,.024,3.0,.05) for s in(-1,1)]; [can(x,F+y,3.098,40,.11) for x in(-2.6,0,2.6) for y in(1.3,2.7)]; [column(s*3.7,F+3.0,0,3.1,.14) for s in(-1,1)]
    CUR[0]='hall'; sign(0,f+.07,7.55,5.6,1.0,'THE MALL','gold',0); sign(0,F+3.47,3.22,3.0,.20,nm,'gold',0)
    for s in(-1,1): solid(s*7.0,F+.2,7.4,.6,0,6)
    solid(0,F+8.8,16,.4,0,3); [solid(s*7.2,F+4.6,.4,9.4,0,3) for s in(-1,1)]
RO=random.Random(77)
def conifer(x,y,h,z=-.06,pot=False):
    """a spruce with snow on its branches"""
    if pot: B.set(CREAM,.6); B.box(x,y,z,.62,.62,.52,.03); B.set((.05,.035,.025),.98); B.box(x,y,z+.50,.54,.54,.03,0,skip='-z'); z+=.45
    B.set((.09,.06,.04),.95); B.cyl((x,y,z),(x,y,z+h*.3),h*.022,h*.018,7,caps=False); n=7; seg=9
    for t in range(n):
        zz=z+h*(.13+.80*t/n); R=h*.235*(1-t/n)**.85+h*.02; H=h*.24; ph=RO.random()*6; P=[]
        for i in range(seg*2): a=ph+i/(seg*2)*math.tau; r=R*(1 if i%2==0 else .66)*(1+.16*(RO.random()-.5)); P.append((x+r*math.cos(a),y+r*math.sin(a),zz-(.05*h if i%2==0 else .02*h)))
        top=(x,y,zz+H)
        for i in range(seg*2):
            p,q=Vector(P[i]),Vector(P[(i+1)%(seg*2)]); T=Vector(top); m0,m1=p.lerp(T,.42),q.lerp(T,.42); g=.8+.5*RO.random(); B.set((.70,.73,.78) if (i*7+t*3)%5<2 else (.022*g,.060*g,.036*g),.9); B.poly([p,q,m1,m0],toward=(p+q)/2*2-Vector((x,y,zz-1)))
            sn=t==n-1; B.set((.74,.77,.82) if sn else (.026*g,.066*g,.04*g),.85); B.poly([m0,m1,T],toward=(p+q)/2*2-Vector((x,y,zz-1)))
        B.set((.012,.03,.02),.95); B.poly([tuple(p) for p in P],toward=(x,y,z-99))
def ridge(L,R0_=.0,hh=.22):
    """a bank of cleared snow along a line; it also hides where one ground meets another"""
    B.tex('snow'); N=[]
    for i,p in enumerate(L):
        a,b=Vector(L[max(0,i-1)]),Vector(L[min(len(L)-1,i+1)]); d=(b-a).normalized(); n=Vector((-d.y,d.x)); k=hh*(.7+.7*RO.random())*min(1,i/2,(len(L)-1-i)/2)+.0; p=Vector(p); N.append([(*(p-n*.55),-.065),(*(p-n*.22),k*.8-.06),(*(p+n*.10),k-.06),(*(p+n*.42),k*.45-.06),(*(p+n*.85),-.065)])
    for A_,B_ in zip(N,N[1:]):
        for j in range(4): B.poly([A_[j],B_[j],B_[j+1],A_[j+1]],toward=(*((Vector(A_[j][:2])+Vector(B_[j+1][:2]))/2),99),smooth=True)
def storefront(x0,x1,h,tint,trim,Y,name,k,glass=(.9,.70,.42),sides=(0,0)):
    """a small brick building across Main Street, with a lit window you can see into"""
    L=x1-x0; m=(x0+x1)/2; out=(m,-999,h/2); nw=max(2,round(L/2.0)); fl=int((h-3.9)//2.9); H=[(.35,L-.35,.45,2.75)]
    for f in range(fl):
        for i in range(nw): c=(i+.5)*L/nw; H.append((c-.48,c+.48,4.45+f*2.9,6.2+f*2.9))
    wall((x0,Y),(x1,Y),0,h,lambda:B.tex('brick',tint),(m,-999),H)
    for q in H[1:]:
        a,b=x0+q[0],x0+q[1]; B.set((.62,.58,.52),.7); B.box((a+b)/2,Y-.03,q[2]-.12,1.2,.18,.12,.01); B.box((a+b)/2,Y-.02,q[3],1.2,.12,.22,.01); lit=RO.random()<.35; B.set((.95,.72,.40) if lit else (.025,.032,.04),.5 if lit else .06); B.poly([(a,Y+.14,q[2]),(b,Y+.14,q[2]),(b,Y+.14,q[3]),(a,Y+.14,q[3])],toward=out); [B.poly([(e,Y,q[2]),(e,Y+.14,q[2]),(e,Y+.14,q[3]),(e,Y,q[3])],toward=((a+b)/2,Y,q[2])) for e in(a,b)] if False else None; B.set((.80,.78,.72),.6); [B.box(e,Y+.10,q[2],.06,.06,q[3]-q[2]) for e in(a+.03,b-.03)]; B.box((a+b)/2,Y+.10,(q[2]+q[3])/2,.96,.06,.05); [B.box((a+b)/2,Y+.10,e,.96,.06,.06) for e in(q[2],q[3]-.06)]
        if lit: lamp((a+b)/2,Y-.12,q[3]-.1,.6,.1,7,shape=False,tilt=(60,0))
    a,b=x0+.35,x1-.35; dx=m+(L*.24 if k%2 else -L*.24); B.set(glass,.8); B.poly([(a,Y+1.5,.0),(b,Y+1.5,.0),(b,Y+1.5,2.9),(a,Y+1.5,2.9)],toward=out); B.tex('plank',(2,1.7,1.4)); B.poly([(a,Y,.12),(b,Y,.12),(b,Y+1.5,.12),(a,Y+1.5,.12)],toward=(m,Y,99)); B.set(WHITE,.8); B.poly([(a,Y,2.85),(b,Y,2.85),(b,Y+1.5,2.85),(a,Y+1.5,2.85)],toward=(m,Y,-99)); [B.poly([(e,Y,0),(e,Y+1.5,0),(e,Y+1.5,2.85),(e,Y,2.85)],toward=(m,Y+.7,1.4)) for e in(a,b)]; [lamp(m+q*L*.25,Y+.7,2.8,.5,.3,75,shape=False) for q in(-1,1)]
    for i in range(int(L/1.1)): xx=a+.45+i*1.1; hh=.35+.6*RO.random(); B.set(RO.choice([(.50,.08,.05),(.06,.20,.16),(.70,.45,.10),(.10,.16,.30),(.75,.72,.65)]),.6); B.box(xx,Y+.75,.12,.42,.34,.45,.02); B.set(RO.choice([(.62,.30,.10),(.12,.30,.24),(.78,.70,.55),(.55,.10,.08)]),.6); B.box(xx,Y+.75,.57,.20,.18,hh,.02)
    B.set(trim,.45); B.box(m,Y-.05,2.75,L-.3,.24,.75,.02); B.box(m,Y-.03,.0,L-.6,.14,.45,.01); [B.box(e,Y-.04,.45,.16,.18,2.3) for e in(a+.08,b-.08)]; [B.box(a+(b-a)*t/4,Y,.45,.06,.08,2.3) for t in(1,2,3)]; B.box(dx,Y-.07,.10,.95,.06,2.25,.01); B.set((.02,.03,.035),.06); B.box(dx,Y-.105,.65,.66,.02,1.5); brass(); B.box(dx+.36,Y-.14,1.05,.03,.06,.28)
    CUR[0]='hall'; sign(m,Y-.185,3.12,min(L-1,.36*len(name)+.6),.44,name,'letters',180,tone='#fff0d0')
    for i in range(8):      # a striped awning
        u0,u1=a+(b-a)*i/8,a+(b-a)*(i+1)/8; B.set(trim if i%2 else (.86,.82,.74),.85); B.poly([(u0,Y-.18,2.72),(u1,Y-.18,2.72),(u1,Y-1.15,2.28),(u0,Y-1.15,2.28)],toward=(m,Y-9,99)); B.poly([(u0,Y-1.15,2.28),(u1,Y-1.15,2.28),(u1,Y-1.15,2.10),(u0,Y-1.15,2.10)],toward=out)
    B.set((.62,.58,.52),.7); B.box(m,Y-.10,h-.55,L,.24,.16,.01); B.box(m,Y-.16,h-.15,L+.04,.40,.24,.02); [B.box(x0+.3+q*(L-.6)/max(1,round(L/1.0)),Y-.10,h-.39,.12,.18,.24,.01) for q in range(round(L/1.0)+1)]; B.tex('snow'); B.box(m,Y-.12,h+.09,L+.02,.42,.13,.05)
    B.tex('brick',tint); [B.poly([(e,Y,z),(e,Y+9,z),(e,Y+9,h),(e,Y,h)],toward=(m+(99 if e>m else -99),Y+4,h/2)) for e,z in zip((x0,x1),sides) if z<h]      # only the part of a side wall that shows above the neighbour
def street_lamp(x,y,s):
    B.set((.025,.045,.036),.4); B.lathe([(.17,0),(.17,.12),(.10,.22),(.065,.5),(.05,3.2),(.075,3.26),(.12,3.34),(.14,3.40)],x,y,-.02,12); B.set((1,.93,.8),.3,mat='glow'); B.lathe([(.10,3.40),(.17,3.56),(.17,3.72),(.10,3.88)],x,y,-.02,12); B.set((.025,.045,.036),.4); B.lathe([(.18,3.88),(.10,3.98),(.02,4.10),(0,4.14)],x,y,-.02,12); lamp(x,y,3.35,.3,.3,230,(1,.86,.66),shape=False)
def main_street():
    """what you see through the north doors: a small brick street in winter"""
    B.tex('concrete',(1.15,1.12,1.06)); Q([(-60,45),(60,45),(60,47.4),(-60,47.4)],-.02); B.set((.55,.54,.51),.8); B.box(0,47.48,-.06,120,.16,.045); B.tex('asphalt',(1.1,1.1,1.1)); Q([(-60,47.56),(60,47.56),(60,55.6),(-60,55.6)],-.055); B.set((.55,.54,.51),.8); B.box(0,55.68,-.06,120,.16,.13); B.tex('concrete',(1.15,1.12,1.06)); Q([(-60,55.76),(60,55.76),(60,58.4),(-60,58.4)],.07)
    B.set((.72,.52,.08),.8); [B.box(-57+i*6,51.6,-.055,2.6,.12,.004) for i in range(20)]; B.set((.80,.80,.78),.8); [B.box(-1.75+i*.7,51.6,-.055,.36,7.2,.004) for i in range(6)]
    for x in(-26,-13,13,26): street_lamp(x,46.7,1)
    for x in(-19.5,-6.8,6.8,19.5): street_lamp(x,56.4,1)
    x=-34.
    for k,(L,h,t,tr,n) in enumerate(((8,7.4,(1.5,1.2,1.0),(.10,.16,.22),'Barber'),(7,9.9,(1.0,.85,.8),(.30,.05,.04),'Books'),(9,7.2,(1.7,1.55,1.4),(.05,.14,.10),'Hardware'),(8,10.2,(1.15,.95,.85),(.35,.20,.06),'Bakery'),(9,7.6,(1.35,1.05,.9),(.07,.12,.18),'Piano Lessons'),(7,9.8,(1.65,1.5,1.35),(.33,.06,.05),'Diner'),(8,7.3,(1.05,.9,.82),(.08,.18,.12),'Flowers'),(9,9.9,(1.4,1.2,1.05),(.12,.10,.20),'Shoe Repair'))): storefront(x,x+L,h,t,tr,58.4,n,k); x+=L
    B.set(GREEN,.4); [B.cyl((-7.2+i*1.2,44.6,-.02),(-7.2+i*1.2,44.6,.92),.028,seg=8) for i in range(13)]; [B.beam((-7.2,44.6,z),(7.2,44.6,z),.045,.045) for z in(.45,.92)]; brass(); [B.lathe([(0,.0),(.045,.03),(.045,.06),(0,.10)],-7.2+i*1.2,44.6,.90,8) for i in range(13)]
    [conifer(s*5.4,41.0,1.9,-.02,True) for s in(-1,1)]; [ridge([(s*(8+i*2.6),44.2+.3*math.sin(i*2.1)) for i in range(20)],hh=.42) for s in(-1,1)]
    for x,f in((-10.5,90),(-17.2,90),(11.5,90)): slot(x,48.75,-.055,2.2,5.4,2.0,f,'street','floor')
def the_trail():
    """what you see through the south-west doors: a path into the pines"""
    c=lambda y:(3.4*math.sin((y-45)/10.5)+.02*(y-45),y); W=1.25; ys=[44.9+i*2.0 for i in range(28)]; N=[]
    for y in ys: p=Vector(c(y)); d=(Vector(c(y+.5))-Vector(c(y-.5))).normalized(); N.append((p,Vector((d.y,-d.x))))
    B.tex('concrete',(1.05,.80,.58)); [Q([tuple(p-n*W),tuple(p+n*W),tuple(q+m*W),tuple(q-m*W)],-.04) for(p,n),(q,m) in zip(N,N[1:])]
    [ridge([tuple(p+n*s*(W+.35)) for p,n in(N if s>0 else N)],hh=.30) for s in(-1,1)]; [ridge([(s*(2.4+i*1.7),45.0+.25*math.sin(i*1.7)) for i in range(16)],hh=.40) for s in(-1,1)]
    for s in(-1,1):      # split-rail fence
        F_=[p+n*s*(W+1.35) for p,n in N[:18]]
        for i,p in enumerate(F_): B.tex('roughwood',(1.1,1,.9)); B.box(p.x,p.y,-.06,.13,.13,1.12,.01); B.tex('snow'); B.box(p.x,p.y,1.055,.15,.15,.05,.02)
        B.tex('roughwood',(1.25,1.12,1.0)); [B.beam((a.x,a.y,z+.03*RO.random()),(b.x,b.y,z+.03*RO.random()),.06,.12) for a,b in zip(F_,F_[1:]) for z in(.42,.86)]
    B.tex('bark',(1.3,1.2,1.1)); [B.cyl((s*2.1,44.55,-.05),(s*2.1,44.55,3.5),.17,.14,12,capmat='logend') for s in(-1,1)]; B.cyl((-2.9,44.55,3.35),(2.9,44.55,3.35),.13,.12,12,capmat='logend'); B.tex('snow'); B.box(0,44.55,3.45,5.6,.20,.09,.04); CUR[0]='hall'
    B.tex('plank',(2.0,1.6,1.3)); B.box(0,44.55,2.55,2.7,.07,.56,.01); [B.set(INK,.5) and B.cyl((s*1.1,44.55,3.11),(s*1.1,44.55,3.25),.012,seg=6) for s in(-1,1)]; sign(0,44.508,2.83,2.3,.36,'THE TRAIL','gold',180)
    B.tex('roughwood',(1.2,1.05,.95)); [B.box(0,44.55,z,3.8,.05,.13,.008) for z in(.22,.58,.94)]; [B.box(x,44.51,.14,.12,.04,1.0,.006) for x in(-1.8,0,1.8)]; B.beam((-1.75,44.50,.25),(0,44.50,1.02),.10,.03,up=(0,1,0)); B.beam((1.75,44.50,.25),(0,44.50,1.02),.10,.03,up=(0,1,0))
    for s in(-1,1): [(B.box(s*(2.1+i*1.75),44.55,-.06,.13,.13,1.1,.01),) for i in range(1,4)]; [B.beam((s*2.2,44.55,z),(s*7.35,44.55,z),.06,.12) for z in(.42,.86)]
    for x,y,h in((-5.6,50,5.2),(6.4,48.6,4.4),(8.6,54,6.4),(-3.8,56.5,6.8),(-8.8,55,7.2),(10.5,61,7.6),(2.4,64,6.2),(-6.5,63,7.8),(7.2,69,8.2),(-2.6,72,7.4),(-11.5,49,6.2),(12.8,50.5,6.6),(-14,60,8.4),(15,57,8.0)): conifer(x,y,h)
    for x,y,r in((3.9,47.2,.55),(4.7,47.7,.34),(-4.3,53.2,.6),(6.0,58.5,.7),(-3.5,48.0,.4)):
        n=8; P=[(1+.3*RO.random()) for _ in range(n)]; B.set((.26,.25,.235),.9); K_=[[(x+r*P[i]*k*math.cos(i/n*math.tau),y+r*P[i]*k*math.sin(i/n*math.tau),z*r-.08) for i in range(n)] for k,z in((1,0),(1.02,.35),(.72,.75),(.0,.88))]
        for j in(0,1,2):
            if j==2: B.set((.78,.80,.84),.85)
            for i in range(n): B.poly([K_[j][i],K_[j][(i+1)%n],K_[j+1][(i+1)%n],K_[j+1][i]] if j<2 else [K_[j][i],K_[j][(i+1)%n],K_[3][0]],away=(x,y,0),smooth=True)
def outside():
    global B; B=G['out']
    pent=lambda R:[(R/math.cos(math.radians(36))*math.cos(math.radians(TH(k)+36)),R/math.cos(math.radians(36))*math.sin(math.radians(TH(k)+36))) for k in range(5)]
    for k in range(5):
        with side(k):
            t=T36; B.tex('snow') if k!=1 else B.tex('asphalt'); Q([(-36*t,36),(36*t,36),(78*t,78),(-78*t,78)],-.06)
            if k==1:
                B.set((.82,.82,.80),.8); [B.box(x,46,-.055,.12,7.5,.004) for x in range(-20,21,5)]; [B.box(x,60,-.055,.12,7.5,.004) for x in range(-20,21,5)]
                B.tex('concrete',(1.1,1.08,1.05)); Q([(-14,34),(14,34),(14,37),(-14,37)],0.0); CUR[0]='cars'
                for x,y,f in((-15,46.5,180),(-9,47,180),(-3.2,47,180),(3.2,47,180),(9.4,46.6,180),(15.6,46.6,180)): slot(x,y,-.05,3.4,12,4.4,f,'lot','floor')
                [(slot(x,y,-.05,w,d,h,f,g,'floor'),solid(x,y,w*.8,d*.96,0,2.5)) for x,y,w,d,h,f,g in((-18.9,47.6,1.7,4.3,1.6,90,'cart'),(-18.9,43.6,1.2,2.8,2.0,180,'carthorse'),(19.1,46.6,2.7,6.3,2.9,180,'wagon'),(6.3,43.4,1.3,3.6,2.4,180,'forklift'))]; [solid(s*21,50,.4,34,0,3) for s in(-1,1)]; solid(0,59,42,.4,0,3); solid(-19,36.2,13,.4,0,3); solid(19,36.2,13,.4,0,3); spot('lot',0,39,0)
                for x in(-12,0,12): B.set((.10,.105,.11),.4); B.cyl((x,56,-.05),(x,56,8.2),.09,.07,10); B.box(x,55.5,8.1,.34,1.3,.12,.02); lamp(x,55.0,8.08,.3,.9,420,(1,.88,.70)); B.tex('concrete'); B.cyl((x,56,-.05),(x,56,.7),.28,seg=14)
                B.tex('snow'); 
                for s in(-1,1):
                    for i in range(5): B.lathe([(1.7+.5*rng.random(),0),(1.2,.45),(.5,.8+.3*rng.random()),(0,.95)],s*22.6,38+i*4.4,-.06,9)
        with side(k):          # the outside walls, seen from the lot and through the doors
            if k!=1: B.tex('brick',(1.25,1.1,1.0)); B.poly([(-14,34.4,0),(14,34.4,0),(14,34.4,11),(-14,34.4,11)],toward=(0,99,5))
            else: B.set((.70,.68,.64),.7); B.poly([(-14,34.4,4.6),(14,34.4,4.6),(14,34.4,11),(-14,34.4,11)],toward=(0,99,7)); B.set((.045,.05,.055),.5); B.box(0,34.5,4.7,24,.3,1.3); CUR[0]='cars'; sign(0,34.68,5.35,9,.95,'Summit Motors','letters',0,tone='#ffffff')
            B.set((.62,.58,.52),.7); B.box(0,34.4,10.9,28,.7,.35)
    with side(4):      # the upper row of boards was added later, so it keeps the last numbers
        c_=Shop('low',-8,0); CUR[0]='skate'; [slot(sx*3.62,2.2+i*.95,2.27,.3,.1,.9,sx*90,'deckwall','hang') for sx in(-1,1) for i in range(5)]; c_.__exit__(None)
    with corner(2): main_street()
    with corner(4): the_trail()
