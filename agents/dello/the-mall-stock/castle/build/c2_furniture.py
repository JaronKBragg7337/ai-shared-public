# castle aisle, batch 2: tables, benches, chests, shelves, doors, racks
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kp import *
F=dict(size=1024,shelf=512)
def bench(l,seed):
    def f(id):
        c=C('bench',seed); h,d=.44,.30; c.board((-l/2,0,h-.024),(l/2,0,h-.024),d,.048,'oak',ch=.008,wob=.003); n=2 if l<2 else 3; X=[(-l/2+.2)+(l-.4)*i/(n-1) for i in range(n)]
        for x in X:       # end boards with a cut-out foot
            w=d/2-.02; pr=[(-w-.012,0),(-w*.42,0),(-w*.30,.055),(0,.085),(w*.30,.055),(w*.42,0),(w+.012,0),(w*.86,h-.046),(-w*.86,h-.046)]
            c.m('oak',(.9,.88,.85),.08)
            with c.at(x,0,0,rz=90): K.prism(c.B,pr,-.021,.021,b=.004)
            for y in (-.05,.05): c.tex('timber',(.5,.45,.4)); c.cyl((x,y,h-.002),(x,y,h+.0012),.011,seg=10)
        c.board((-l/2+.08,0,h*.46),(l/2-.08,0,h*.46),.035,.075,'timber',ch=.004)
        for x in (X[0],X[-1]): sx=-1 if x<0 else 1; c.slab(x+sx*.052,0,h*.46-.055,.016,.03,.11,'oak',tint=(.7,.65,.6),ch=.003)
        small(id,c.done(),size=1024,shelf=384,view=(-1.0,-1.4,.75))
    return f
def table_small(id):
    c=C('t1',22); table(c,1.1,.6,.72); jug(c,-.3,.05,.72,rz=150,glaze=True); cup(c,-.02,-.10,.72); loaf(c,.28,.04,.72,.10,seed=1); small(id,c.done(),size=1024,shelf=384,view=(-.8,-1.4,.75))
def table_kitchen(id):
    c=C('t2',24); l,d,h=2.6,.95,.80; table(c,l,d,h,4)
    with c.at(-.55,-.12,h,rz=12): c.board((-.24,0,.014),(.24,0,.014),.28,.028,'oak',tint=(1.25,1.2,1.1),ch=.005)       # the board, a cabbage half cut, a knife
    c.ball(-.60,-.10,h+.10,.075,1,1,.95,20,10,'greens',(.22,.36,.10),lump=.16,seed=2)
    for k in range(5): a=k*1.26; c.grid(lambda u,v:(-.60+math.cos(a+(u-.5)*1.5*math.sin(v*2.6+.3))*(.076+.012*v)*math.sin(.35+v*1.75),-.10+math.sin(a+(u-.5)*1.5*math.sin(v*2.6+.3))*(.076+.012*v)*math.sin(.35+v*1.75),h+.10-math.cos(.35+v*1.75)*(.078+.010*v)),4,5,'greens',(.13,.27,.06))
    P=lambda q:(-.42+q[0],-.17+q[1],h+.030); c.set((.55,.55,.56),.3,1); c.poly([P((0,0)),P((.02,.125)),P((.006,.165)),P((-.012,.125)),P((-.012,0))],toward=(0,0,9)); c.board((-.422,-.17,h+.034),(-.44,-.28,h+.034),.024,.014,'oak',tint=(.5,.45,.4),ch=.003)
    jar(c,.75,.18,h,.52,26,seed=3); jug(c,.42,.20,h,1.05,rz=200,seed=4); bowl(c,.40,-.18,h,1.4,mat='oak',col=(.95,.9,.8),fill='pottage'); loaf(c,.05,.12,h,.13,seed=2); loaf(c,.90,-.15,h,.12,seed=5)
    for i,(x,y) in enumerate(((-.16,-.2),(-.08,-.27),(-.20,-.30))): c.ball(x,y,h+.034,.036,1,1,.9,14,8,'plain',(.55,.30,.12),lump=.1,seed=i); c.pipe([(x,y,h+.064),(x+.006,y,h+.088)],[.007,.002],6,'plain',(.60,.45,.24))
    small(id,c.done(),size=1024,shelf=384,view=(-.8,-1.4,.85))
def washstand(id):
    c=C('t3',26); table(c,.9,.5,.74); bowl(c,.12,0,.74,2.1,40,fill='water'); jug(c,-.27,.05,.74,1.2,rz=200,mat='pewter',col=(.36,.355,.36),glaze=False)
    w=.24; c.grid(lambda u,v:((.33+(u-.5)*w),(-.258-.006*math.sin(u*9)*(1 if v<.62 else 0) if v<.62 else -.258+(v-.62)/.38*.30),(.40+v/.62*.345+.008*math.sin(u*5) if v<.62 else .7455+.002*math.sin(u*9+v*6))),10,12,'cloth',(.78,.74,.62),size=(w,.7))
    small(id,c.done(),size=1024,shelf=384,view=(-.7,-1.4,.75))
def dresser(id):
    c=C('dr',28); l,d,h=2.2,.6,.78; table(c,l,d,h,3); c.planks(0,.02,.17,l-.50,d-.24,.028,2,'oak','x')      # a low pot board
    jar(c,-.45,.02,.198,.75,24,seed=6); jar(c,.05,.03,.198,.62,24,seed=7); 
    with c.at(.52,.02,.198): c.rev([(0,.004),(.10,.0),(.135,.02),(.15,.10),(.145,.135),(.155,.142),(.150,.146),(.135,.135),(.14,.10),(.12,.02),(0,.014)],0,0,0,28,None,'iron')
    for i,x in enumerate((-.85,-.52,-.19)): 
        for k in range(3 if i<2 else 2): c.rev([(0,.004),(.06,.004),(.075,0),(.125,.016),(.140,.019),(.139,.023),(.12,.021),(.07,.008),(0,.008)],x,.05,h+k*.012,32,None,'pewter',col=(.36,.355,.36))
    jug(c,.18,.08,h,1.15,rz=200,seed=8); cup(c,.42,-.05,h); cup(c,.55,.10,h); cup(c,.66,-.08,h); chamberstick(c,.92,.05,h,.24,seed=1)
    small(id,c.done(),size=1024,shelf=384,tris_max=6000,view=(-.7,-1.5,.6))
def clothtop(c,l,d,h,drop,col=(.80,.76,.66),seed=1):
    """linen thrown over a table: the edge hangs in soft folds, corners fall in a fold"""
    n=lambda a:NZ.noise(Vector((a*3.1+seed,seed*.7,0)))
    def f(u,v):       # u round the edge, v from the middle out and down
        a=u*4; k=int(a)%4; t=a-int(a); hx,hy=l/2+.006,d/2+.006; P=[(-hx,-hy),(hx,-hy),(hx,hy),(-hx,hy)]; p,q=P[k],P[(k+1)%4]; X=p[0]+(q[0]-p[0])*t; Y=p[1]+(q[1]-p[1])*t; N=[(0,-1),(1,0),(0,1),(-1,0)][k]
        if v<=.5: s=min(v/.42,1); return (X*s,Y*s,h+.004-(.004 if v>.45 else 0))
        w=(v-.5)/.5; cn=max(0,1-min(t,1-t)*(l if k%2==0 else d)/.10); s=p[0]*0+(X*3.1+Y*2.7); fo=(.010+.008*math.sin(s*9+seed)+.006*math.sin(s*21))*w; dg=(.7071*(1 if X>0 else -1),.7071*(1 if Y>0 else -1)); nx=N[0]*(1-cn)+dg[0]*cn; ny=N[1]*(1-cn)+dg[1]*cn; o=.004+fo*(1+1.6*cn)+.03*w*cn
        return (X+nx*o,Y+ny*o,h-.004-(drop+.012*n(s))*w)
    c.grid(f,72,9,'cloth',col,size=(2*(l+d),d/2+drop))
def pantry(id):
    c=C('pb',30); l,d,h=1.2,.5,.78; table(c,l,d,h,2,peg=False); clothtop(c,l,d,h,.26); loaf(c,-.33,0,h+.004,.13,seed=1); loaf(c,.02,.07,h+.004,.12,seed=3); loaf(c,-.06,-.14,h+.004,.085,seed=6); chamberstick(c,.42,.02,h+.004,.22,seed=2)
    small(id,c.done(),**F,view=(-.7,-1.4,.75))
def desk(id):
    c=C('desk',32); D=dict(mat='dwood'); w,d=1.1,.64
    for sx in (1,-1): c.planks(sx*(w/2-.014),0,.05,.028,d,.72,3,'dwood','z')
    c.planks(0,d/2-.012,.05,w-.06,.024,.72,5,'dwood','z')
    for sx in (1,-1):
        for sy in (1,-1): c.slab(sx*(w/2-.028),sy*(d/2-.028),0,.07,.07,.79,'dwood',ch=.006)
    for sx in (-1,1):       # two panelled doors in front with iron rings
        W=w/2-.066
        with c.at(sx*(W/2+.0015),-d/2+.018,.08):
            c.slab(0,.006,.05,W-.08,.016,.60,'dwood',tint=(1.25,1.2,1.15)); [c.slab(s*(W/2-.03),0,0,.06,.028,.69,'dwood',ch=.005) for s in (1,-1)]; [c.slab(0,0,z,W-.12,.028,.07,'dwood','x',ch=.005) for z in (0,.62)]
            x=-sx*(W/2-.03); c.nail((x,-.014,.40),(0,-1,0),.014); c.pipe([(x+math.sin(a)*.026,-.020,.378+math.cos(a)*.026) for a in [i/14*math.tau for i in range(15)]],.0035,6,'iron')
    c.slab(0,0,.765,1.2,.72,.035,'dwood',ch=.008)
    A,B=Vector((0,-.34,.835)),Vector((0,.34,1.02)); u=(B-A).cross(Vector((1,0,0))).normalized(); u=-u if u.z<0 else u; sl=(B-A).normalized()
    for sx in (1,-1):
        c.B.tex('dwood',(.95,.95,.95)); x0,x1=sx*.55,sx*.578; P=[(-.335,.80),(.335,.80),(.335,1.005),(-.335,.822)]
        for x,t in ((x0,-1),(x1,1)): c.B.poly([(x,y,z) for y,z in P],uv=[(z,y) for y,z in P],toward=(x+sx*t*9,0,.9))
        for (y0,z0),(y1,z1) in ((P[2],P[3]),(P[1],P[2]),(P[3],P[0])): c.B.poly([(x0,y0,z0),(x1,y0,z0),(x1,y1,z1),(x0,y1,z1)],away=(x0,0,.88))
    c.slab(0,.325,.80,1.10,.025,.205,'dwood'); c.slab(0,-.325,.80,1.10,.022,.03,'dwood')
    c.board(A+u*.0+Vector((-.58,0,0))+sl*.36,A+Vector((.58,0,0))+sl*.36,.72,.028,'dwood',tuple(u),ch=.006); c.board(Vector((-.56,-.330,.858)),Vector((.56,-.330,.858)),.018,.026,'dwood',tuple(u),ch=.004)
    T=lambda x,s,h=0:Vector((x,-.34,.835))+sl*(s)+u*(.0142+h)
    c.grid(lambda a,b:T(-.24+a*.42,.13+b*.42,.0015+.012*max(0,(a-.86)/.14)**2+.007*max(0,(b-.9)/.1)**2),10,8,'writing',(1,1,1),size=(1,1)); c.tex('parch',(.60,.48,.29))
    scroll(c,T(-.44,.16,.024),T(-.44,.62,.024),.022); scroll(c,T(-.385,.20,.018),T(-.392,.60,.018),.017,tie=None)
    p=T(.40,.52); c.rev([(0,0),(.030,0),(.032,.008),(.024,.05),(.018,.062),(.020,.068),(.013,.066),(.012,.03),(0,.03)],p.x,p.y,p.z-.010,20,None,'horn',col=(.32,.23,.13))      # inkhorn and quill
    q0,q1=p+Vector((.004,0,.03)),p+Vector((.09,-.10,.30)); dq=(q1-q0).normalized(); sd=dq.cross(Vector((.4,.6,.2))).normalized(); c.pipe([q0,q0.lerp(q1,.5),q1],[.0022,.0018,.0006],6,'plain',(.85,.80,.68)); c.grid(lambda a,b:q0+dq*(.10+.185*b)+sd*((a-.5)*.045*(math.sin(min(1,b*1.02)*math.pi)**.55)*(1.25 if a<.5 else .7))+Vector((0,0,.004*math.sin(b*3+a*4))),4,9,'plain',(.86,.83,.75))
    small(id,c.done(),size=1024,shelf=448,view=(-.8,-1.4,.85))
def iron_chest(c,w,d,h,lid=.07,straps=(-.62,.62),corners=False,lock=True,shut=True):
    c.planks(0,-d/2+.014,.05,w,.028,h-.05,2,'dwood','x',ch=.004); c.planks(0,d/2-.014,.05,w,.028,h-.05,2,'dwood','x',ch=.004)
    for sx in (1,-1): c.planks(sx*(w/2-.015),0,.05,.028,d-.056,h-.05,2,'dwood','y',ch=.004)
    c.slab(0,0,.045,w-.05,d-.05,.02,'dwood')
    for sx in (1,-1):
        for sy in (1,-1): c.slab(sx*(w/2-.035),sy*(d/2-.02),0,.075,.045,.06,'dwood',tint=(.8,.8,.8),ch=.006)
    if shut: c.planks(0,0,h+.002,w+.024,d+.024,lid-.018,3,'dwood','x',ch=.007,gap=.002)
    for k in straps:
        x=k*w/2; W=.045; shut and c.strap((x,-d/2-.012,h+lid-.016),(x,d/2+.012,h+lid-.016),W,(0,0,1),nails=4,r=.006); shut and c.strap((x,-d/2-.012,h+lid-.014),(x,-d/2-.012,h+.004),W,(0,-1,0),nails=1,r=.006); c.strap((x,-d/2,h-.004),(x,-d/2,.05),W,(0,-1,0),nails=4,r=.006); c.strap((x,d/2,h-.004),(x,d/2,.05),W,(0,1,0),nails=3,r=.006)
        c.tex('iron'); c.cyl((x-W/2,d/2+.014,h),(x+W/2,d/2+.014,h),.009,seg=10)
    if lock:
        y=-d/2; c.board((0,y-.003,h-.15),(0,y-.003,h-.02),.10,.006,'iron',(0,-1,0),ch=.002); [c.nail((sx*.040,y-.006,z),(0,-1,0),.005) for sx in (1,-1) for z in (h-.14,h-.03)]
        c.tex('soot',(.01,.008,.007)); c.cyl((0,y-.0055,h-.085),(0,y-.0068,h-.085),.007,seg=10); c.board((0,y-.0062,h-.112),(0,y-.0062,h-.085),.006,.0015,'soot',(0,-1,0),tint=(.01,.008,.007),ch=0.0001)
        if shut: c.board((0,y-.014,h+.045),(0,y-.0085,h-.055),.034,.006,'iron',(0,-1,0),ch=.002); c.pipe([(math.cos(a)*.010,y-.014,h-.050+math.sin(a)*.010) for a in [i/10*math.tau for i in range(11)]],.003,6,'iron')
def chest(id):
    c=C('chest',34); w,d,h=.90,.46,.46; iron_chest(c,w,d,h)
    for sx in (1,-1): x=sx*(w/2+.001); [c.nail((x,y,.30),(sx,0,0),.012) for y in (-.05,.05)]; c.pipe([(x+sx*.012,-.05,.30),(x+sx*.018,-.045,.255),(x+sx*.02,0,.245),(x+sx*.018,.045,.255),(x+sx*.012,.05,.30)],.006,7,'iron')
    small(id,c.done(),size=1024,shelf=384,view=(-.8,-1.4,.8))
def breadbin(id):
    c=C('bin',36); w,d,h=1.04,.50,.46      # a bread ark: leaning lid, the front boards short so the loaves show
    c.planks(0,-d/2+.014,.08,w,.028,h-.08,2,'oak','x'); c.planks(0,d/2-.014,.08,w,.028,h-.08,2,'oak','x'); c.slab(0,0,.08,w-.05,d-.05,.02,'oak')
    for sx in (1,-1):
        c.planks(sx*(w/2-.014),0,.08,.028,d-.05,h-.08,2,'oak','y')
        for sy in (1,-1): c.slab(sx*(w/2-.02),sy*(d/2-.02),0,.07,.07,h+.0,'timber',ch=.007)
    for i,(x,y,r) in enumerate(((-.33,-.06,.13),(-.07,.05,.135),(.20,-.05,.125),(.40,.06,.10),(-.20,.14,.10),(.07,-.14,.10))): loaf(c,x,y,h-.13+.03*(i%3),r,26,seed=i)
    with c.at(0,d/2+.012,h+.006,rx=62):
        c.planks(0,-d/2-.01,0,w+.05,d+.03,.026,3,'oak','x',ch=.006)
        for x in (-.38,.38): c.slab(x,-d/2-.01,-.03,.05,d-.04,.032,'timber',ch=.005); 
    for x in (-.38,.38): c.tex('iron'); c.cyl((x-.03,d/2+.012,h+.004),(x+.03,d/2+.012,h+.004),.011,seg=10); c.strap((x,d/2+.001,h-.01),(x,d/2+.001,h-.16),.036,(0,1,0),nails=2)
    small(id,c.done(),size=1024,shelf=384,view=(-.75,-1.4,.8))
def shelfcase(c,w,h,d,n,top=True):
    """the game's plank shelves; gives back the heights you can stand things on"""
    for sx in (1,-1): c.slab(sx*(w/2-.018),0,0,.036,d,h,'oak',ch=.005,wob=.001)
    c.planks(0,d/2-.010,.04,w-.070,.018,h-.06,max(3,round(w/.24)),'oak','z',gap=-.001,ch=.002,tint=(.72,.70,.66)); Z=[]
    for k in range(n+1): z=.08+k*(h-.12)/n; c.slab(0,-.010,z,w-.072,d-.022,.032,'oak',ch=.004,wob=.001); Z.append(z+.032); [c.tex('timber',(.5,.45,.4)) or c.cyl((sx*(w/2+.0005),y,z+.016),(sx*(w/2+.0015),y,z+.016),.009,seg=8) for sx in (1,-1) for y in (-.09,.07)]
    return Z
def cupboard(id):
    c=C('cup',38); w,h,d=1.3,1.5,.36; Z=shelfcase(c,w,h,d,3); c.slab(0,0,h-.012,w+.09,d+.05,.035,'oak',ch=.010)
    c.slab(0,-d/2-.004,h-.10,w+.02,.022,.09,'oak',ch=.004)      # cornice board
    bot=Z[1]-.032      # doors on the lowest tier, open shelves above
    for sx in (-1,1):
        W=w/2-.020
        with c.at(sx*(W/2+.0015),-d/2-.008,.06):
            H=bot-.055; c.slab(0,.006,.05,W-.08,.014,H-.10,'oak',tint=(1.12,1.08,1.02)); [c.slab(s*(W/2-.032),0,0,.064,.026,H,'oak',ch=.005) for s in (1,-1)]; [c.slab(0,0,z,W-.128,.026,.065,'oak','x',ch=.005) for z in (0,H-.065)]
            x=-sx*(W/2-.032); c.slab(x,-.020,H*.5-.03,.022,.022,.06,'timber',ch=.006)
            for z in (.055,H-.055): c.strap((sx*(W/2+.004),-.013,z),(sx*(W/2-.20),-.013,z),.026,(0,-1,0),th=.003,nails=3,r=.005)
    R=random.Random(4)
    for z,row in ((Z[1],[('jar',.62),('jug',1.0),('jar',.55),('jug',.85),('jar',.60)]),(Z[2],[('jug',.9),('jar',.52),('jug',1.05),('jar',.58),('jug',.8)])):
        for i,(k,s) in enumerate(row): x=-w/2+.17+i*(w-.34)/4; (jar if k=='jar' else jug)(c,x,-.01+R.uniform(-.02,.02),z,s,14,col=(lambda q:tuple(v*q for v in CLAY))(R.uniform(.8,1.2)),seed=i,**({'rz':R.uniform(180,340),'glaze':i%2==0} if k=='jug' else {}))
    bowl(c,-.35,0,h+.024,1.5,24); jar(c,.35,.0,h+.024,.5,16,seed=3)
    small(id,c.done(),size=1024,shelf=416,view=(-.7,-1.5,.45))
def shelves_bread(id):
    c=C('sb',40); w,h,d=1.8,1.7,.36; Z=shelfcase(c,w,h,d,4); R=random.Random(7)
    for k,z in enumerate(Z[:-1]):
        x=-w/2+.19; i=0
        while x<w/2-.15:
            r=R.uniform(.105,.14); loaf(c,x,-.02+R.uniform(-.02,.02),z,r,14,seed=k*7+i,cross=(i+k)%3!=1,col=(lambda q:(.50*q,.27*q,.10*q))(R.uniform(.8,1.1)))
            if R.random()<.35: loaf(c,x+.02,-.01,z+r*.78,r*.8,14,seed=i+3,cross=True)
            x+=r*2+.045; i+=1
    small(id,c.done(),size=1024,shelf=384,view=(-.7,-1.5,.45))
def shelves_pots(id):
    c=C('sc',42); w,h,d=1.4,1.5,.34; Z=shelfcase(c,w,h,d,3); R=random.Random(9)
    for k,z in enumerate(Z[:-1]):
        for i in range(5):
            x=-w/2+.17+i*(w-.34)/4; q=(i+k*2)%4; tone=(lambda q:tuple(v*q for v in CLAY))(R.uniform(.75,1.2))
            if q==0: jar(c,x,-.02,z,R.uniform(.50,.62),14,col=tone,seed=i+k)
            elif q==1: jug(c,x,-.02,z,R.uniform(.9,1.15),14,col=tone,rz=R.uniform(180,340),seed=i)
            elif q==2: [bowl(c,x,-.02,z+.02*j,1.2,20,mat='clay',col=tone) for j in range(3)]
            else: cup(c,x-.05,.02,z,.95,12); cup(c,x+.05,-.05,z,1,12); cup(c,x+.04,.07,z,.95,12)
    small(id,c.done(),size=1024,shelf=384,view=(-.7,-1.5,.45))
def shelves_rolls(id):
    c=C('sr',44); w,h,d=1.6,1.9,.34; Z=shelfcase(c,w,h,d,4); R=random.Random(11)
    for k,z in enumerate(Z[:-1]):
        x=-w/2+.10
        while x<w/2-.12:
            if R.random()<.5 or k==0 and x<0:       # a pile of three rolls
                r=.034; q=[(0,r),(2.05*r,r),(1.02*r,2.72*r)]
                for i,(a,b) in enumerate(q): c.tex('parch',(lambda q:(.74*q,.62*q,.40*q))(R.uniform(.8,1.05))); X=x+a; c.cyl((X,-d/2+.03+R.uniform(0,.03),z+b),(X,d/2-.05,z+b),r,r,12,caps=False); c.tex('parch',(.30,.24,.14)); y0=-d/2+.034+.02; c.cyl((X,-d/2+.045,z+b),(X,-d/2+.047,z+b),r*.96,seg=12); c.tex('parch',(.74,.62,.40)); c.cyl((X+.004,-d/2+.034,z+b-.004),(X+.004,-d/2+.06,z+b-.004),r*.55,r*.55,10,caps=False); c.set((.34,.03,.03),.7); c.cyl((X,-.02,z+b),(X,-.006,z+b),r*1.05,r*1.05,12,caps=False)
                x+=.17
            else:       # bound books: leather back, ribs, page edges
                n=R.randint(2,4); 
                for i in range(n):
                    t=R.uniform(.045,.08); H=R.uniform(.22,.29); D_=R.uniform(.19,.24); col=R.choice([(1,.9,.85),(.6,.25,.2),(.5,.55,.45),(.9,.7,.5),(1.5,1.3,1.0)]); y0=-d/2+.05
                    c.tex('leather',col); c.rev([(t/2,0),(t/2,H)],x+t/2,y0,z,10,None,'leather',col=col,squash=.35); c.slab(x+t/2,y0+D_/2,z,t,D_,H,'leather',tint=col,ch=.003,var=.02); [c.tex('leather',tuple(v*.8 for v in col)) or c.rev([(t/2,-.004),(t/2+.004,0),(t/2,.004)],x+t/2,y0,z+H*q,10,None,squash=.45) for q in (.2,.5,.8)]
                    x+=t+.004
                x+=.03
    small(id,c.done(),size=1024,shelf=416,view=(-.7,-1.5,.45))
def door(w,hs,apex,cell):
    def f(id):
        c=C('door',46+cell); t=.06; H=lambda x:hs+apex*(1-abs(2*x/w-1)**1.7) if 0<=x<=w else 0; n=5 if not cell else 4; bw=w/n
        for i in range(n):        # upright planks, each cut to the arch
            x0,x1=i*bw+.002,(i+1)*bw-.002; q=1+c.R.uniform(-.13,.13); o=c.R.random()*3; m=5; tp=[(x0+(x1-x0)*j/m,H(x0+(x1-x0)*j/m)) for j in range(m+1)]; u=[(x0,.0),(x1,.0)]+tp[::-1]
            if cell and i in (1,2):       # the hatch goes through the two middle planks
                parts=[[(x0,0),(x1,0),(x1,1.25),(x0,1.25)],[(x0,1.50),(x1,1.50)]+tp[::-1]]
            else: parts=[u]
            for P in parts:
                c.B.tex('oak',(q*.92,q*.92,q*.92))
                for y,sg in ((0,-1),(t,1)): c.B.poly([(x,y+(.0),z) for x,z in P],uv=[(o+x/1.2,o+z/1.2) for x,z in P],toward=(w/2,9*sg,1))
                k=len(P); cx=sum(p[0] for p in P)/k; cz=sum(p[1] for p in P)/k; c.B.tex('oak',(q*.55,q*.55,q*.55))
                for a in range(k): p_,q_=P[a],P[(a+1)%k]; c.B.poly([(p_[0],0,p_[1]),(q_[0],0,q_[1]),(q_[0],t,q_[1]),(p_[0],t,p_[1])],away=(cx,t/2,cz),uv=[(0,p_[1]),(0,q_[1]),(.05,q_[1]),(.05,p_[1])])
        for y in (.0025,t-.0025): [c.B.set((.012,.009,.007),.95) or c.B.poly([(x-.002,y,.0),(x+.002,y,0),(x+.002,y,H(x)-.01),(x-.002,y,H(x)-.01)],toward=(x,9 if y>.03 else -9,1)) for x in [bw*(i+1) for i in range(n-1)] if not(cell and abs(x-w/2)<.01)]
        for z in (.32,hs-.14):       # long strap hinges with a leaf end
            for y,sg in ((0,-1),(t,1)):
                L=w*.84; c.board((.0,y+sg*.004,z),(L,y+sg*.004,z),.055,.008,'iron',(0,sg,0),ch=.002,taper=.55); [c.nail((.06+i*L/5.4,y+sg*.007,z),(0,sg,0),.008) for i in range(5)]
                c.tex('iron'); c.pipe([(L-.01,y+sg*.006,z),(L+.03,y+sg*.006,z+.03),(L+.055,y+sg*.006,z+.028)],[.007,.006,.004],6); c.pipe([(L-.01,y+sg*.006,z),(L+.03,y+sg*.006,z-.03),(L+.055,y+sg*.006,z-.028)],[.007,.006,.004],6)
            c.tex('iron'); c.cyl((-.012,t/2,z-.04),(-.012,t/2,z+.04),.016,seg=12)
        X=w-.13; zz=.98       # ring, plate, keyhole
        for y,sg in ((0,-1),(t,1)):
            c.tex('iron'); c.cyl((X,y,zz),(X,y+sg*.006,zz),.048,.045,seg=20); c.ball(X,y+sg*.012,zz+.012,.013,seg=10,rings=6,mat='iron'); c.pipe([(X+math.sin(a)*.045,y+sg*(.022+.006*math.cos(a)),zz-.030+math.cos(a)*.045) for a in [i/18*math.tau for i in range(19)]],.006,7,'iron')
            c.board((X,y+sg*.002,zz-.17),(X,y+sg*.002,zz-.09),.045,.005,'iron',(0,sg,0),ch=.001); c.set((.01,.008,.007),.9); c.cyl((X,y+sg*.004,zz-.125),(X,y+sg*.0056,zz-.125),.007,seg=8); c.board((X,y+sg*.005,zz-.150),(X,y+sg*.005,zz-.125),.006,.001,'soot',(0,sg,0),tint=(.01,.008,.007),ch=.0001)
        for zr in ((.62,hs*.62+.32) if not cell else (.62,.92)): [c.nail((bw*(i+.5),y,zr),(0,sg,0),.009) for i in range(n) for y,sg in ((0,-1),(t,1))]
        if cell:
            for y,sg in ((0,-1),(t,1)):
                for a,b in (((w/2-.24,1.25),(w/2+.24,1.25)),((w/2-.24,1.50),(w/2+.24,1.50)),((w/2-.225,1.25),(w/2-.225,1.50)),((w/2+.225,1.25),(w/2+.225,1.50))): c.board((a[0],y+sg*.004,a[1]),(b[0],y+sg*.004,b[1]),.04,.008,'iron',(0,sg,0),ch=.002)
            for k in range(5): x=w/2-.16+.08*k; c.tex('iron'); c.cyl((x,t/2,1.24),(x,t/2,1.51),.009,seg=8)
            for y,sg in ((0,-1),): c.board((.14,y-.012,1.72),(w-.04,y-.012,1.72),.05,.014,'iron',(0,-1,0),ch=.003); [c.board((x,y-.012,1.68),(x,y-.012,1.76),.05,.028,'iron',(0,-1,0),ch=.003) for x in (.25,w-.18)]; c.ball(w-.30,-.035,1.72,.013,seg=8,rings=5,mat='iron')
        # a threshold and a plain post either side hold it up so you can walk round it
        z1=hs+.0
        c.slab(w/2,t/2,-.03,w+.40,.30,.03,'timber',ch=.006)
        for x in (-.075,w+.055): c.slab(x,t/2,0,.10,.12,hs+apex+.06,'timber',ch=.010)
        c.slab(w/2-.01,t/2,hs+apex+.06,w+.42,.14,.11,'timber',ch=.012)
        # corner fillets above the arch
        m=10
        for sx in (0,1):
            P=[(-.025 if sx==0 else w+.005,hs+apex+.06),(w/2,hs+apex+.06)]+[(w/2+(sx*2-1)*(w/2)*j/m,H(w/2+(sx*2-1)*(w/2)*j/m)+.012) for j in range(m+1)]+[(-.025 if sx==0 else w+.005,hs)]
            c.B.tex('timber',(.9,.9,.9))
            for y,sg in ((.01,-1),(t-.01,1)): c.B.poly([(x,y,z) for x,z in P],uv=[(z/1.3,x/1.3) for x,z in P],toward=(w/2,9*sg,1))
            for (a0,b0),(a1,b1) in zip(P[2:-1],P[3:-1]): c.B.poly([(a0,.01,b0),(a1,.01,b1),(a1,t-.01,b1),(a0,t-.01,b0)],toward=(w/2,t/2,0))
        small(id,c.done(),size=1024,shelf=416,view=(-.75,-1.5,.35))
    return f
def trough(id):
    c=C('trough',50); l=2.2; r=.27; n=16; m=12
    def sec(k,r_,rag=0): a=math.pi+k/n*math.pi; return (math.cos(a)*r_,math.sin(a)*r_)
    c.tex('bark',(1,1,1)); P=lambda x,k,r_: (x,)+tuple((sec(k,r_*(1+.05*NZ.noise(Vector((x*2,k*.4,1)))))[0],.40+sec(k,r_*(1+.05*NZ.noise(Vector((x*2,k*.4,1)))))[1]))
    X=[-l/2+l*i/m for i in range(m+1)]
    for i in range(m):
        for k in range(n): c.poly([P(X[i],k,r),P(X[i+1],k,r),P(X[i+1],k+1,r),P(X[i],k+1,r)],uv=[(k*.053,X[i]/1.1),(k*.053,X[i+1]/1.1),((k+1)*.053,X[i+1]/1.1),((k+1)*.053,X[i]/1.1)],away=((X[i]+X[i+1])/2,0,.45),smooth=True)
    c.tex('timber',(1.05,1,.95)); hw=.19; e=.13; I=[(-hw,.40),(-hw*.86,.27),(-hw*.5,.205),(0,.195),(hw*.5,.205),(hw*.86,.27),(hw,.40)]
    for (y0,z0),(y1,z1) in zip(I,I[1:]): c.poly([(-l/2+e,y0,z0),(l/2-e,y0,z0),(l/2-e,y1,z1),(-l/2+e,y1,z1)],uv=[(y0,-l/2),(y0,l/2),(y1,l/2),(y1,-l/2)],toward=(0,0,.5),smooth=True)
    for x in (-l/2+e,l/2-e): c.poly([(x,y,z) for y,z in I],toward=(0,0,.4))
    for i in range(m):       # hewn top edge
        for sg in (1,-1): x0,x1=X[i],X[i+1]; yo=lambda x:abs(P(x,0 if sg<0 else n,r)[1])*sg; c.poly([(x0,yo(x0),.40),(x1,yo(x1),.40),(x1,sg*hw,.40),(x0,sg*hw,.40)],uv=[(0,x0/1.3),(0,x1/1.3),(.07,x1/1.3),(.07,x0/1.3)],toward=(0,0,9))
    for sg in (1,-1): c.poly([(sg*l/2,-hw,.40),(sg*l/2,hw,.40),(sg*(l/2-e),hw,.40),(sg*(l/2-e),-hw,.40)],toward=(0,0,9))
    for sg in (1,-1):       # sawn ends with rings
        q=[P(sg*l/2,k,r) for k in range(n+1)]; c.tex('logend',(.78,.80,.80)); c.poly(q,uv=[(.5+y/.60,.52+(z-.40)/.60) for _,y,z in q],toward=(sg*9,0,.3))
    c.tex('water',(.05,.075,.07)); c.poly([(-l/2+e,-hw*.97,.355),(l/2-e,-hw*.97,.355),(l/2-e,hw*.97,.355),(-l/2+e,hw*.97,.355)],toward=(0,0,9))
    for x in (-l/2+.35,l/2-.35):
        c.slab(x,0,0,.16,.66,.10,'timber',ch=.01)
        for sy in (1,-1): c.board((x,sy*.30,.09),(x,sy*.205,.20),.14,.09,'timber',(0,sy,1),ch=.01)
    small(id,c.done(),size=1024,shelf=384,view=(-.8,-1.4,.85))
def sty(id):
    c=C('sty',52); R=c.R; W,D,H=2.0,1.6,.85
    def wall(a,b,h0,h1f=None):       # woven hazel: upright stakes, thin rods in and out
        a,b=Vector(a),Vector(b); L=(b-a).length; d=(b-a)/L; nrm=Vector((d.y,-d.x,0)); n=max(2,round(L/.20)); S=[a+d*(L*i/n) for i in range(n+1)]
        for i,p in enumerate(S): c.pipe([p,p+Vector((0,0,h0+.05))],[.020,.016],7,'timber',(.85,.8,.75))
        rows=int(h0/.034)
        for r in range(rows):
            z=.02+r*.034; P=[]
            for i in range(n+1):
                off=nrm*(.022*(1 if (i+r)%2 else -1)); P.append(S[i]+off+Vector((0,0,z+R.uniform(-.004,.004))))
            v=R.uniform(.7,1.2); c.pipe(P,.0165,5,'timber',(.80*v,.70*v,.58*v),caps=False)
    y0,y1=-D/2,D/2
    wall((-W/2,y1,0),(W/2,y1,0),H); wall((-W/2,y0,0),(-W/2,y1,0),H); wall((W/2,y0,0),(W/2,y1,0),H); wall((-W/2,y0,0),(-.33,y0,0),H); wall((.33,y0,0),(W/2,y0,0),H)
    for x in (-.33,.33): c.slab(x,y0,0,.08,.08,H,'timber',ch=.008)
    c.slab(0,y0,H,W+.1,.09,.09,'timber',ch=.008); c.slab(0,y1,H,W+.1,.09,.09,'timber',ch=.008)
    for sx in (1,-1):       # gable ends
        c.B.tex('timber',(.8,.75,.7)); P=[(y0+.02,H+.02),(y1-.02,H+.02),(0,1.36)]; [c.B.poly([(sx*(W/2)+e,y,z) for y,z in P],uv=[(y,z) for y,z in P],toward=(sx*(W/2)+e*99,0,1)) for e in (.012,-.012)]
        for i in range(9): y=-.60+.15*i; h=1.36-(1.36-H)*abs(y)/.8; h>H+.06 and c.pipe([(sx*(W/2+.012),y,H+.02),(sx*(W/2+.012),y,h-.02)],.014,5,'timber',(.8,.75,.7))
    # thatch: thick, rounded, with a ragged eave and a ridge roll
    for sg in (1,-1):
        def top(u,v): x=-1.18+2.36*u; y=sg*(1.05*v); z=1.55-.80*(v**1.12)+.018*NZ.noise(Vector((x*4,y*4,sg)))-.03*max(0,abs(u-.5)*2-.93)/.07; z+= (-.02+.028*NZ.noise(Vector((x*16,3,sg))) if v>.98 else 0); return (x,y,z)
        c.grid(top,30,9,'straw',(1,1,1),size=(2.36,1.3),flip=sg>0)
        def under(u,v): x,y,z=top(u,v); return (x*.985,y*.965,z-.13)
        c.grid(under,12,4,'straw',(.45,.42,.40),size=(2.36,1.3),flip=sg<0)
        for j in range(30): u0,u1=j/30,(j+1)/30; a,b=top(u0,1),top(u1,1); c.tex('straw',(.62,.60,.56)); q=[a,b,(b[0]*.985,b[1]*.965,b[2]-.12),(a[0]*.985,a[1]*.965,a[2]-.12)]; c.poly(q,uv=[(u0*2.1,0),(u1*2.1,0),(u1*2.1,.10),(u0*2.1,.10)],toward=(0,sg*9,.7))
        for e in (0,1):
            for j in range(9): a,b=top(e,j/9),top(e,(j+1)/9); c.tex('straw',(.62,.60,.56)); c.poly([a,b,(b[0]*.985,b[1]*.965,b[2]-.13),(a[0]*.985,a[1]*.965,a[2]-.13)],uv=[(j*.12,0),(j*.12+.12,0),(j*.12+.12,.1),(j*.12,.1)],toward=(99*(e*2-1),0,1))
    c.pipe([(-1.19+2.38*i/12,0,1.535+.012*math.sin(i*2)) for i in range(13)],.075,9,'straw',(1.05,1.0,.95))
    for i in range(10):       # hazel spars pinning the ridge
        x=-1.05+2.1*i/9; [c.pipe([(x,sg*.02,1.605),(x+.03,sg*.16,1.50)],.007,5,'timber',(.9,.85,.8)) for sg in (1,-1)]
    c.grid(lambda u,v:((u-.5)*1.9,(v-.5)*1.5,.012+.035*NZ.noise(Vector((u*9,v*7,2)))+.02),12,9,'straw',(.80,.76,.70),size=(1.9,1.5))
    finish(id,c.done(),size=2048,shelf=512,tris_max=7500,ao_dist=.6,view=(-.8,-1.5,.6))
def harrow(id):
    c=C('harrow',54); n=4
    with c.at(0,0,0):
        for k in range(n):
            y=-.5+k/(n-1); c.board((-.65,y,.21),(.65,y,.21),.075,.075,'timber',ch=.007,wob=.003)
            for j in range(5):
                x=-.55+.275*j; c.tex('iron'); c.pipe([(x,y,.262),(x,y,.17),(x+.006,y,.05),(x+.018,y,0)],[.012,.013,.010,.003],7,'iron')
                c.tex('iron'); c.cyl((x,y,.247),(x,y,.256),.019,.016,seg=8)
        for x in (-.62,0,.62): c.board((x,-.545,.275),(x,.545,.275),.06,.045,'timber',ch=.006,wob=.002); [c.tex('timber',(.5,.45,.4)) or c.cyl((x,-.5+k/3,.296),(x,-.5+k/3,.303),.012,seg=8) for k in range(4)]
        for s in (-1,1): c.pipe([(s*.62,-.55,.25),(s*.60,-.575,.24),(s*.40,-.66,.13),(s*.10,-.83,.022),(0,-.93,.012)],.011,7,'rope',(.45,.33,.17))
        c.pipe([(math.cos(a)*.032,-.955+math.sin(a)*.032,.010) for a in [i/12*math.tau for i in range(13)]],.007,6,'iron')
    small(id,c.done(),size=1024,shelf=320,view=(-.8,-1.3,1.0))
def woodpile(id):
    c=C('wood',56); l=.55
    for r in range(3):
        for k in range(6-r):
            y=.17*(k-(5-r)/2); z=.085+.148*r; R=.082*c.R.uniform(.90,1.03); x0=c.R.uniform(-.03,.03); sp=c.R.random()<.38; a0=c.R.random()*6; w=lambda a,t:1+.05*NZ.noise(Vector((math.cos(a)*1.5+k*3+r*7,math.sin(a)*1.5,0))); seg=14; o=c.R.random(); b=c.R.uniform(.75,1.15)
            q=[(math.cos(a0+i/seg*math.tau),math.sin(a0+i/seg*math.tau)) for i in range(seg)]
            if sp:       # split logs show clean wood on one side
                q=[p for i,p in enumerate(q) if i<=seg*.62]+[(math.cos(a0+.3)*.12,math.sin(a0+.3)*.12)]
            N=len(q); rad=[R*(w(math.atan2(p[1],p[0]),0)) for p in q]; Q=[(p[0]*rr*(1 if not(sp and i==N-1) else 1),p[1]*rr) for i,(p,rr) in enumerate(zip(q,rad))]
            with c.at(0,y,z,rz=c.R.uniform(-3,3)):
                for i in range(N):
                    j=(i+1)%N; wood=sp and (i>=N-2); c.tex('oak' if wood else 'bark',(1.35,1.25,1.1) if wood else (b*1.05,b*.92,b*.80)); L=.036; t=1.2 if wood else 1.1; c.poly([(x0-l/2,*Q[i]),(x0+l/2,*Q[i]),(x0+l/2,*Q[j]),(x0-l/2,*Q[j])],uv=[(o+i*L/t,o),(o+i*L/t,o+l/t),(o+(i+1)*L/t,o+l/t),(o+(i+1)*L/t,o)],away=(x0,sum(p[0] for p in Q)/N,sum(p[1] for p in Q)/N),smooth=not wood)
                for sg in (1,-1): c.tex('logend',(b*.86,b*.88,b*.86)); c.poly([(x0+sg*l/2,*p) for p in Q],uv=[(.5+p[0]/R*.47,.5+p[1]/R*.47) for p in Q],toward=(sg*9,y,z))
    small(id,c.done(),size=1024,shelf=384,view=(-1.5,-.8,.6))
def spear_at(c,x,y,z,l,lean=0,seg=8):
    with c.at(x,y,z,rx=lean):
        c.pipe([(0,0,0),(0,0,l*.5),(0,0,l)],[.0165,.0165,.0135],seg,'timber',(1.15,1.05,.95)); c.rev([(.017,l-.10),(.0195,l-.02),(.0155,l+.02),(.010,l+.05)],0,0,0,10,None,'steel',col=(.40,.40,.42)); st=(.46,.46,.48)
        for sg in (1,-1):       # leaf blade with a middle ridge
            for sx in (1,-1):
                P=[(0,l+.03),(.008,l+.045),(.030,l+.10),(.026,l+.15),(.012,l+.23),(0,l+.30)]
                for (a,b),(a1,b1) in zip(P,P[1:]): th=lambda b_:.0075*max(0,1-(b_-l-.03)/.28); c.tex('steel',st); q=[(0,sg*th(b),b),(sx*a,0,b),(sx*a1,0,b1),(0,sg*th(b1),b1)]; q=[p for i,p in enumerate(q) if i==0 or (Vector(p)-Vector(q[i-1])).length>1e-5]; len(q)>2 and c.poly(q,toward=(sx*.01,sg*9,b))
        c.rev([(.0,-.002),(.010,0),(.017,.03),(.0165,.06)],0,0,0,8,None,'iron')
def rack(id):
    c=C('rack',58); n=5; w=.22*n+.2
    for z in (.25,1.3): c.slab(0,.05,z,w-.02,.13,.055,'oak',ch=.006); 
    for sx in (1,-1): c.slab(sx*w/2,.05,0,.06,.15,1.42,'timber',ch=.008); c.slab(sx*w/2,.05,0,.08,.42,.06,'timber',ch=.008); c.board((sx*w/2,.21,.05),(sx*w/2,.10,.34),.05,.045,'timber',(1,0,0),ch=.005)
    for k in range(n):
        x=-w/2+.2+.22*k; [c.tex('soot',(.02,.015,.01)) or c.rev([(.026,z+.0560),(0,z+.0562)],x,.02,0,14) for z in (1.3,)]; spear_at(c,x,.02,.31,1.70+.05*(k%3),0)
    small(id,c.done(),size=1024,shelf=384,view=(-.8,-1.5,.35))
def bowrack(id):
    c=C('bowrack',60)
    for sx in (1,-1): c.slab(sx*.52,.05,0,.06,.09,1.62,'timber',ch=.008); c.slab(sx*.52,.05,0,.09,.46,.06,'timber',ch=.008)
    for z in (.60,1.50): c.slab(0,.05,z,1.0,.07,.05,'oak',ch=.006); c.slab(0,.05,.10,1.0,.05,.05,'timber',ch=.006)
    for k in range(4):       # four longbows hung on pegs, unstrung ones look like staves, so these keep their strings
        x=-.36+.24*k; c.tex('timber',(.9,.85,.8)); [c.cyl((x+dx,.02,1.50+.02),(x+dx,-.055,1.535),.010,.009,seg=8) for dx in (-.035,.035)]
        n=16; P=[]; Rr=[]; L=1.50; zc=.98+.01*(k%2)
        for i in range(n+1): t=i/n*2-1; P.append((x+.115*(t*t)-.055,-.032,zc+t*L/2)); Rr.append(.0145*(1-.55*abs(t)**1.8))
        c.pipe(P,Rr,8,'oak',(1.25,1.02,.72) if k%2 else (.95,.75,.55)); c.pipe([P[0],P[-1]],.0022,4,'plain',(.72,.66,.52),caps=False); m=n//2; c.pipe(P[m-1:m+2],.0168,10,'leather',(.8,.7,.65))
        for e in (0,-1): c.ball(*P[e],.0085,seg=8,rings=5,mat='horn',col=(.55,.45,.30))
    x0=.80; c.rev([(0,.004),(.085,.004),(.095,.012),(.105,.30),(.118,.52),(.112,.52),(.098,.30),(.085,.02),(0,.02)],x0,.02,0,24,None,'leather',col=(1.1,1,.95)); [c.rev([(r,z-.012),(r+.005,z),(r,z+.012)],x0,.02,0,24,None,'leather',col=(.55,.5,.5)) for z,r in ((.06,.0975),(.42,.1115))]
    c.pipe([(x0-.112,.02,.46),(x0-.17,.0,.40),(x0-.18,-.02,.22),(x0-.12,-.05,.10)],.010,6,'leather',(.7,.6,.55),flat=.35)
    for k in range(12):
        a=k*2.4; q=.018+.070*math.sqrt(k/12); X,Y=x0+math.cos(a)*q*.7,.02+math.sin(a)*q*.7; X1,Y1=x0+math.cos(a)*q,.02+math.sin(a)*q; z=.74+.03*(k%3); c.tex('oak',(1.3,1.15,.9)); c.pipe([(X,Y,.05),(X1,Y1,z+.03)],.0042,5,'oak',(1.3,1.15,.9))
        for j in range(3): b=j/3*math.tau+k; c.tex('plain',[(.82,.80,.74),(.82,.80,.74),(.50,.07,.05)][j]); d=Vector((math.cos(b),math.sin(b),0)); p=Vector((X1,Y1,0)); c.poly([p+Vector((0,0,z-.13)),p+d*.019+Vector((0,0,z-.10)),p+d*.019+Vector((0,0,z-.005)),p+Vector((0,0,z+.01))])
    small(id,c.done(),size=1024,shelf=384,view=(-.8,-1.5,.45))
if __name__=='__main__': run({'kingdom-bench':bench(1.5,21),'kingdom-long-bench':bench(2.6,23),'kingdom-side-table':table_small,'kingdom-kitchen-table':table_kitchen,'kingdom-washstand':washstand,'kingdom-dresser':dresser,'kingdom-pantry-board':pantry,'kingdom-writing-desk':desk,'kingdom-chest':chest,'kingdom-bread-bin':breadbin,'kingdom-cupboard':cupboard,'kingdom-bread-shelves':shelves_bread,'kingdom-pot-shelves':shelves_pots,'kingdom-scroll-shelves':shelves_rolls,'kingdom-oak-door':door(1.1,1.7,.8,0),'kingdom-cell-door':door(.85,1.75,.44,1),'kingdom-trough':trough,'kingdom-pigsty':sty,'kingdom-harrow':harrow,'kingdom-woodpile':woodpile,'kingdom-spear-rack':rack,'kingdom-bow-rack':bowrack})
