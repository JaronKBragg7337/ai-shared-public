# castle aisle, batch 3: beds, altar, fires, arms, food, lights, sacks and straw
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kp import *; import bmesh
F=dict(size=1024,shelf=512)
RED,GRN,BLU,BRN,LIN=(.42,.035,.045),(.055,.19,.085),(.05,.08,.27),(.30,.16,.10),(.80,.76,.66); GOLD=(.72,.48,.12)
def bedframe(c,w,l,fh,head=.5,mat='dwood',posts=True):
    """head at +y, so you walk up to the foot"""
    for sx in (1,-1):
      if posts:
        c.slab(sx*(w/2-.04),l/2-.045,0,.09,.09,fh+head,mat,ch=.008); c.slab(sx*(w/2-.04),-l/2+.045,0,.09,.09,fh+.14,mat,ch=.008)
        c.rev([(.0,.075),(.030,.066),(.042,.045),(.036,.022),(.020,.010),(.026,0)][::-1] if 0 else [(.026,0),(.020,.010),(.036,.022),(.042,.045),(.030,.066),(0,.075)],sx*(w/2-.04),l/2-.045,fh+head,18,None,mat); c.rev([(.026,0),(.020,.008),(.032,.018),(.036,.036),(.026,.052),(0,.058)],sx*(w/2-.04),-l/2+.045,fh+.14,18,None,mat)
      c.slab(sx*(w/2-.03),0,fh-.18,.045,l-.17,.18,mat,ch=.006)
    c.slab(0,-l/2+.04,fh-.18,w-.17,.045,.18,mat,ch=.006); c.planks(0,l/2-.045,fh-.15,w-.17,.035,head+.08,3,mat,'x'); c.slab(0,l/2-.045,fh+head-.07,w-.10,.065,.075,mat,ch=.010)
def bed(w,l,cover,col,seed,trim):
    def f(id):
        c=C('bed',seed); fh=.42; bedframe(c,w,l,fh); W=w-.10
        pillow(c,0,.03,fh+.06,W,l-.18,.26,'cloth',LIN,n=12,seed=seed,flat=.5)      # the mattress
        g=bedcover(c,-W/2-.005,W/2+.005,-l/2+.10,l/2-.60,fh+.155,.30,cover,col if trim==0 else lambda u,v:((.70,.62,.46) if int(v*30) in (6,8) else (.13,.07,.05) if int(v*30)==7 else col),.055,seed,nu=30,nv=30 if trim else 20,fd=.15); trim or lozenges(c,g,[.10+.10*i for i in range(9)],[.16+.105*j for j in range(8)],.011,.0135,(.62,.42,.12))
        # fur edge turned back over the top of it
        n=30; E=[]; tot=W+.01+.60; 
        for q in range(2): pass
        def fur(u,v): p=Vector(g(u,1)); a=v*math.pi*1.05; r=.045+.006*NZ.noise(Vector((u*22,v*5,seed))); return (p.x*(1+.012*math.sin(a)),p.y+.03-math.cos(a)*.085,p.z+math.sin(a)*r+.004)
        c.grid(fur,n,8,'fur',(1,1,1),size=(tot,.24),flip=False)
        pillow(c,0,l/2-.30,fh+.225,W-.12,.26,.20,'cloth',(.74,.70,.60),n=9,seed=seed+2)
        for k in ((-1,1) if w>1.35 else (0,)): pillow(c,k*W*.23,l/2-.40,fh+.34,.52 if w>1.35 else .62,.36,.17,'cloth',(.86,.82,.72),rz=4*k+2,n=9,seed=seed+4+k)
        small(id,c.done(),**F,view=(-1.0,-1.4,.85))
    return f
def kingbed(id):
    c=C('kbed',5); w,l,fh,Z=1.95,2.1,.46,2.30; bedframe(c,w,l,fh,.62,posts=False); W=w-.10
    pillow(c,0,.03,fh+.07,W,l-.18,.30,'cloth',LIN,n=12,seed=3,flat=.5); g=bedcover(c,-W/2-.005,W/2+.005,-l/2+.10,l/2-.66,fh+.175,.36,'velvet',RED,.06,2,nu=34,nv=22,fd=.16); lozenges(c,g,[.07+.0955*i for i in range(10)],[.15+.11*j for j in range(7)],.011,.016,(.66,.44,.12)); tot=W+.01+.72
    def fur(u,v): p=Vector(g(u,1)); a=v*math.pi*1.05; r=.05+.007*NZ.noise(Vector((u*22,v*5,1))); return (p.x*(1+.012*math.sin(a)),p.y+.03-math.cos(a)*.10,p.z+math.sin(a)*r+.004)
    c.grid(fur,34,8,'fur',(1,1,1),size=(tot,.28))
    n=60; P=[Vector(g(i/n,.0)) for i in range(n+1)]; c.pipe([p+Vector((0,-.004,0)) for p in P],.011,5,'gilt',GOLD,caps=False); P=[Vector(g(0,j/24)) for j in range(25)]; Q=[Vector(g(1,j/24)) for j in range(25)]; [c.pipe(q,.011,5,'gilt',GOLD,caps=False) for q in (P,Q)]
    pillow(c,0,l/2-.30,fh+.26,W-.10,.28,.22,'cloth',(.74,.70,.60),n=9,seed=5)
    for k in (-1,1): pillow(c,k*.44,l/2-.42,fh+.39,.66,.42,.20,'cloth',(.86,.82,.72),rz=4*k,n=10,seed=6+k)
    pillow(c,0,l/2-.62,fh+.36,.46,.34,.16,'velvet',RED,rz=3,n=10,seed=9,piping=GOLD)
    # four turned posts carry the canopy (in the castle it hangs from the ceiling)
    X,Y0,Y1,ox=w/2-.04,-l/2+.045,l/2-.045,.115
    for sx in (1,-1):
        for y in (Y0,Y1):
            c.slab(sx*X,y,0,.085,.085,.60,'dwood',ch=.010); c.rev([(.036,.60),(.044,.615),(.030,.64),(.040,.70),(.042,.78),(.028,.86),(.036,.88),(.026,.90),(.024,1.5),(.030,1.80),(.038,1.83),(.028,1.86),(.034,1.94),(.030,Z)],sx*X,y,0,16,None,'dwood')
    c.slab(0,(Y0+Y1)/2,Z,2*(X+ox)+.12,Y1-Y0+.22,.05,'dwood',ch=.012); c.slab(0,(Y0+Y1)/2,Z+.05,2*(X+ox)+.04,Y1-Y0+.14,.03,'dwood',ch=.012)
    H=.34; per=[(-X-ox-.04,Y1+.09),(-X-ox-.04,Y0-.09),(X+ox+.04,Y0-.09),(X+ox+.04,Y1+.09)]; L=[(Vector(per[i+1])-Vector(per[i])).length for i in range(3)]; T=sum(L)
    def val(u,v):       # the valance: gathered velvet with a scalloped, gold-edged hem
        s=u*T; i=0
        while i<2 and s>L[i]: s-=L[i]; i+=1
        a,b=Vector(per[i]),Vector(per[i+1]); d=(b-a).normalized(); o=Vector((d.y,-d.x)) ; o=-o if o.dot(a+b)<0 else o; p=a+d*min(s,L[i]); cu=.012*math.sin(u*T*24)*(.3+v); hem=.045*abs(math.sin(u*T*math.pi/.30)); return (p.x+o.x*cu,p.y+o.y*cu,Z+.01-(H-.045+hem)*v)
    c.grid(val,132,3,'velvet',RED,size=(T*1.3,H)); c.pipe([Vector(val(i/132,1)) for i in range(133)],.010,4,'gilt',GOLD,caps=False); c.pipe([Vector(val(i/60,.0))+Vector((0,0,-.012)) for i in range(61)],.012,4,'gilt',GOLD,caps=False)
    pleats(c,(-X-ox,Y1+.062,.30),(1,0,0),fh+.3,Z,2*(X+ox),n=13,amp=.022,col=tuple(v*.8 for v in RED),rows=4,per=5)      # the cloth behind the head
    for sx in (1,-1):
        for y,d in ((Y1+.03,-1),(Y0-.03,1)):
            r=pleats(c,(sx*(X+ox-.01),y,.10),(0,d,0),.10,Z,.46,n=5,amp=.036,col=RED,tie=1.05,wt=.30,seed=sx+y,rows=16,per=6,wb=.34); m,hw,A=r
            c.pipe([(m.x+math.cos(a)*(A+.016),m.y+math.sin(a)*(hw+.014),1.05+.012*math.sin(a)) for a in [i/16*math.tau for i in range(17)]],.013,6,'gilt',GOLD); c.rev([(.0,-.20),(.022,-.195),(.018,-.12),(.010,-.10),(.016,-.085),(.010,-.07),(.006,-.02),(.006,.0)],m.x+sx*(A+.03),m.y,1.05,10,None,'gilt',col=GOLD)
    finish(id,c.done(),size=2048,shelf=512,tris_max=11000,ao_dist=.5,view=(-.95,-1.5,.45))
def straw_bits(c,pts,n,L=(.05,.14),col=(.62,.46,.18),up=.3,r=.0016):
    R=c.R
    for i in range(n): p=Vector(pts(R)); d=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(0,up))).normalized()*R.uniform(*L)/2; s=R.uniform(.7,1.25); c.pipe([p-d,p+d+Vector((0,0,.006))],[r,r*.7],3,'plain',tuple(v*s for v in col),caps=False)
def pallet(id):
    c=C('pallet',7); w,l=.80,1.85
    pillow(c,0,0,.085,w,l,.20,'hessian',(1,1,1),n=16,seed=2,flat=.35); bedcover(c,-w/2+.03,w/2-.03,-l/2+.04,l/2-.52,.165,.10,'cloth',lambda u,v:(.62,.54,.40) if int(v*28) in (4,7) else BRN,.035,4,nu=22,nv=28,out=.015); [c.grid(lambda u,v:((u-.5)*(w-.05)*(1.02),l/2-.52-.03+.13*v,.200+.030*math.sin(v*3.1)+.008*NZ.noise(Vector((u*8,v*3,1)))-.05*max(0,abs(u-.5)*2-.85)/.15),16,4,'cloth',(.40,.23,.15),size=(w,.13))]
    pillow(c,0,l/2-.22,.215,w-.12,.24,.17,'hessian',(1.05,1.02,.98),n=10,seed=5)
    for k in range(4): x=-w/2+.02 if k%2 else w/2-.02; c.pipe([(x,-.5+k*.3,.075),(x*1.0,-.42+k*.3,.082)],.004,4,'plain',(.55,.42,.22))
    straw_bits(c,lambda R:(R.choice((-1,1))*(w/2+R.uniform(-.04,.05)),R.uniform(-l/2,l/2),R.uniform(.004,.10)),60); straw_bits(c,lambda R:(R.uniform(-w/2,w/2),l/2+R.uniform(-.04,.04),R.uniform(.004,.10)),25)
    small(id,c.done(),**F,view=(-1.0,-1.3,.85))
def rushmat(id):
    c=C('mat',9); l,w=1.6,1.0
    def f(u,v):
        x,y=(u-.5)*l,(v-.5)*w; z=.010+.008*NZ.noise(Vector((x*2.2,y*2.2,3)))+.006*NZ.noise(Vector((x*6,y*6,1))); q=max(0,(u-.86)/.14); return (x-q*q*.05,y,z+.075*q*q)
    c.grid(f,30,18,'plait',(1,1,1),size=(l,w)); c.grid(lambda u,v:tuple(Vector(f(u,v))-Vector((0,0,.010))),20,12,'plait',(.6,.6,.6),size=(l,w),flip=True)
    P=[f(i/40,0) for i in range(41)]+[f(1,j/26) for j in range(1,27)]+[f(1-i/40,1) for i in range(1,41)]+[f(0,1-j/26) for j in range(1,27)]
    for j in range(2): c.pipe([Vector(p)+Vector((0,0,.004+.005*math.sin(i*1.25+j*math.pi)))+Vector((.005*math.cos(i*1.25+j*math.pi),.005*math.cos(i*1.25+j*math.pi),0)) for i,p in enumerate(P)],.0085,5,'plain',((.40,.33,.13),(.48,.39,.17))[j],caps=False)
    R=c.R
    for i in range(46): sx=R.choice((0,1)); v=R.random(); p=Vector(f(sx,v)); d=(1 if sx else -1); c.pipe([p,p+Vector((d*.03,R.uniform(-.01,.01),.0)),p+Vector((d*R.uniform(.05,.09),R.uniform(-.025,.025),-.004 if not sx else .02))],[.0022,.0018,.0008],3,'plain',tuple(q*R.uniform(.7,1.2) for q in (.48,.40,.16)),caps=False)
    small(id,c.done(),size=1024,shelf=320,view=(-.6,-1.3,1.1))
def altar(id):
    c=C('altar',11); w=1.7
    for r in range(4):       # dressed blocks, two sides and front seen
        z=.10+r*.225; n=4 if r%2 else 3
        for k in range(n):
            x=-w/2+w*(k+.5)/n
            for y in (-.29,.29): c.board((x-w/n/2+.002,y,z+.112),(x+w/n/2-.002,y,z+.112),.22,.221,'stone',(0,0,1),ch=.006,tint=(.60,.55,.46),var=.10)
        for sx in (1,-1): c.board((sx*(w/2-.11),-.178,z+.112),(sx*(w/2-.11),.178,z+.112),.22,.221,'stone',(0,0,1),ch=.006,tint=(.60,.55,.46),var=.10)
    c.slab(0,0,0,w+.12,.92,.10,'stone',ch=.018,tint=(.56,.51,.43)); c.slab(0,0,1.0,w+.10,.90,.075,'stone',ch=.018,tint=(.64,.59,.50))
    # a linen cloth over the top, hanging at the ends, and the embroidered frontal
    def cl(u,v): x=(u-.5)*2; s=x*(w/2+.055+.52); a=w/2+.058; X=max(-a,min(a,s)); d=max(0,abs(s)-a); return (X+(1 if s>0 else -1)*(.004+.014*math.sin(v*17)*min(1,d*3)*(d>0)+.02*d),(v-.5)*.80*(1-.03*d),1.0795+.0012*NZ.noise(Vector((s*5,v*4,1)))-d)
    c.grid(cl,34,10,'cloth',LIN,size=(2.9,.8))
    for sx in (0,1): c.pipe([Vector(cl(sx,j/14)) for j in range(15)],.006,5,'gilt',GOLD); [c.grid(lambda u,v:tuple(Vector(cl(sx+(1-2*sx)*(.035+.012*v),(k+.12+u*.76)/7))+Vector(((.004 if sx else -.004),0,0))),2,1,'plain',RED,size=(.1,.1)) for k in range(7)]
    fz=lambda u,v:((u-.5)*(w+.118),-.408-.010*math.sin(u*31)*(1-v)-.004,.10+.955*v)
    c.tex('estate'); n=40; m=6
    for i in range(n):
        for j in range(m): q=[fz(i/n,j/m),fz((i+1)/n,j/m),fz((i+1)/n,(j+1)/m),fz(i/n,(j+1)/m)]; k=lambda u,v:(.055+(u*4.0%1.0001)*.16 if 0 else .06+.88*u,.03+.92*v*1.0); c.poly(q,uv=[k(i/n,j/m),k((i+1)/n,j/m),k((i+1)/n,(j+1)/m),k(i/n,(j+1)/m)],smooth=True)
    c.pipe([Vector(fz(i/40,1))+Vector((0,-.004,-.004)) for i in range(41)],.010,5,'gilt',GOLD)
    y=.15; c.rev([(0,.0),(.115,.0),(.118,.012),(.095,.022),(.060,.040),(.030,.066),(.022,.090),(.034,.105),(.022,.120),(.018,.16)],0,y,1.08,24,None,'gilt',col=GOLD)      # the cross
    c.board((0,y,1.22),(0,y,1.80),.044,.022,'gilt',(0,1,0),tint=GOLD,var=0,ch=.004); c.board((-.19,y,1.585),(.19,y,1.585),.044,.022,'gilt',(0,1,0),tint=GOLD,var=0,ch=.004)
    for p in ((-.205,y,1.585),(.205,y,1.585),(0,y,1.815)): c.ball(*p,.026,seg=14,rings=8,mat='gilt',col=GOLD)
    c.ball(0,y-.012,1.585,.020,1,.6,1,14,8,'plain',(.35,.01,.015))
    for sx in (1,-1):
        c.rev([(0,.002),(.075,.002),(.082,0),(.084,.008),(.070,.020),(.032,.036),(.016,.052),(.013,.09),(.024,.105),(.014,.12),(.012,.19),(.018,.215),(.044,.232),(.052,.246),(.046,.248),(.022,.238),(0,.238)],sx*.55,.12,1.08,24,None,'gilt',col=GOLD); c.candle(sx*.55,.12,1.318,.023,.28,True,sx+2)
    pillow(c,0,-.20,1.115,.40,.32,.085,'velvet',RED,n=9,seed=3,piping=GOLD,flat=.4)      # the book on its cushion
    with c.at(0,-.20,1.153,rx=6): c.slab(0,0,0,.24,.18,.012,'leather','x',tint=(.9,.4,.35),ch=.003); c.slab(.004,0,.012,.225,.168,.032,'parch','x',tint=(.72,.62,.42),ch=.002); c.slab(0,0,.044,.24,.18,.012,'leather','x',tint=(.9,.4,.35),ch=.003); [c.nail((x,yy,.056),(0,0,1),.008,(1,1,1)) or None for x,yy in ((-.10,-.07),(.10,-.07),(-.10,.07),(.10,.07))]; c.tex('gilt',GOLD); c.cyl((0,0,.055),(0,0,.0605),.022,.018,seg=16)
    finish(id,c.done(),size=1024,shelf=512,ao_dist=.4,view=(-.7,-1.5,.5))
def fire(c,x,y,z,n=5,l=.6,flames=7,h=.42,seed=1):
    """logs leaning together, a bed of coals, and flames that lick up between them"""
    c.coals(x,y,z,.36,44,.046,.05); R=c.R
    for k in range(n):
        a=k/n*math.tau+.4; A=(x+math.cos(a)*.30,y+math.sin(a)*.24,z+.05); B=(x-math.cos(a)*.06,y-math.sin(a)*.05,z+.27+.03*(k%2)); m=(Vector(A)+Vector(B))/2; c.pipe([A,m,B],[.060,.057,.050],10,'bark',(.75,.62,.52)); d=(Vector(A)-Vector(B)).normalized(); p=Vector(A)+d*.0015; q=d.cross(Vector((0,0,1))).normalized(); w=d.cross(q); c.tex('logend',(1.05,.95,.8)); c.poly([p+(q*math.cos(i/10*math.tau)+w*math.sin(i/10*math.tau))*.060 for i in range(10)],uv=[(.5+.47*math.cos(i/10*math.tau),.5+.47*math.sin(i/10*math.tau)) for i in range(10)],toward=p+d)
        c.ball(*(Vector(B)-Vector((0,0,.01))),.052,1,1,.9,8,5,'coal',lump=.3,seed=k)
    for i in range(flames): a=i*2.4; q=.05+.12*math.sqrt(i/flames); c.flame(x+math.cos(a)*q*1.3,y+math.sin(a)*q,z+.07+.05*(i%2),h*(1-.55*i/flames)*R.uniform(.85,1.1),w=.045+.02*(i==0),lean=math.cos(a)*.22)
def fireplace(w,hood,pot):
    def f(id):
        c=C('fp',13+pot); st=(.60,.545,.45); kw=dict(tint=st,var=.13,ch=.010,wob=.002); y0=.35       # y0 = the wall, the room is towards -y
        Y=lambda q:y0-q
        for i in range(5): W=(w+.30)/5; c.slab(-(w+.30)/2+W*(i+.5),Y(.475),0,W-.004,.95,.07,'stone','y',**kw)
        def soot(u,v): q=((u-.5)*2/(.62-.20*v)); k=1-.93*math.exp(-abs(q)**3)*(1-.25*v); return (.62*k+.012,.56*k+.010,.50*k+.009)
        c.grid(lambda u,v:(-w/2+.1+(w-.2)*u,Y(.03),.07+1.55*v),26,22,'blocks',soot,size=(w-.2,1.55))
        for sx in (1,-1):
            x=sx*(w/2-.10); H=[.07,.33,.55,.82,1.06,1.30]
            for a,b in zip(H,H[1:]): c.slab(x,Y(.15),a+.001,.205,.30,b-a-.002,'stone','z',**kw)
            for q,a,b in ((.52,1.30,1.46),(.74,1.46,1.60)):       # corbels, their lower corner rounded off
                pr=[(0,b),(-q,b),(-q,a+.09),(-q+.03,a+.04),(-q+.09,a+.01),(-q+.16,a),(0,a)]; c.m('stone',st,.1)
                with c.at(x,y0,0,rz=90): K.prism(c.B,[(p,z) for p,z in pr],-.1025,.1025,b=.008)
            c.slab(sx*(w/2-.05),Y(.28),1.60,.205,.56,.22,'stone','y',**kw)
        m=5 if w<2.2 else 7       # a flat arch of cut stones over the opening
        for i in range(m):
            W=(w+.10)/m; x0=-(w+.10)/2+W*i; t0,t1=(i/m-.5)*2,((i+1)/m-.5)*2; pr=[(x0+t0*.045+.002,1.60),(x0+W+t1*.045-.002,1.60),(x0+W+t1*-.02-.002,1.83),(x0+t0*-.02+.002,1.83)]
            if i==0: pr[0]=(x0,1.60); pr[3]=(x0,1.83)
            if i==m-1: pr[1]=(x0+W,1.60); pr[2]=(x0+W,1.83)
            c.m('stone',st,.13); K.prism(c.B,pr,Y(.78),Y(.56),b=.008)
        c.slab(0,Y(.42),1.825,w+.16,.80,.055,'stone','x',tint=st,ch=.018)      # a moulded shelf
        A=[(-w/2-.02,.76,1.88),(w/2+.02,.76,1.88),(w/2+.02,0,1.88),(-w/2-.02,0,1.88)]; B=[(-w/4,.32,hood),(w/4,.32,hood),(w/4,0,hood),(-w/4,0,hood)]
        for i,i1 in ((0,1),(1,2),(3,0)):
            a,a1,b1,b=[Vector((q[0],Y(q[1]),q[2])) for q in (A[i],A[i1],B[i1],B[i])]; no=(a1-a).cross(b-a).normalized()
            c.grid(lambda u,v:(a.lerp(a1,u)).lerp(b.lerp(b1,u),v)+no*(.010*NZ.noise(Vector((u*5+i,v*6,1)))*(math.sin(u*math.pi)*math.sin(v*math.pi))**.5),10,8,'lime',(1,1,1),size=((a1-a).length,(b-a).length))
        c.slab(0,Y(.17),hood,w/2+.10,.38,.06,'stone','x',tint=st,ch=.016)
        c.B.tex('blocks',(1,1,1)); c.B.poly([(-w/2-.02,Y(-.001),0),(w/2+.02,Y(-.001),0),(w/2+.02,Y(-.001),1.88),(w/4,Y(-.001),hood),(-w/4,Y(-.001),hood),(-w/2-.02,Y(-.001),1.88)],toward=(0,9,1))      # rough back
        c.B.set((.014,.012,.011),.97); c.B.poly([(-w/2+.2,Y(.74),1.602),(w/2-.2,Y(.74),1.602),(w/2-.2,Y(.03),1.602),(-w/2+.2,Y(.03),1.602)],toward=(0,0,0))
        fire(c,0,Y(.42),.07,5,.6,8 if not pot else 6,.52 if not pot else .30)
        for sx in (1,-1):       # iron fire dogs
            x=sx*.42; c.tex('iron'); c.board((x,Y(.22),.20),(x,Y(.80),.20),.026,.026,'iron',var=.02); c.board((x,Y(.80),.07),(x,Y(.80),.52),.030,.026,'iron',(0,1,0),var=.02); c.ball(x,Y(.80),.545,.032,seg=12,rings=7,mat='iron'); [c.pipe([(x,Y(.80),.17),(x+s*.05,Y(.82),.14),(x+s*.09,Y(.83),.078)],.012,6,'iron') for s in (1,-1)]
        if pot:
            c.tex('iron'); c.cyl((-w/2+.15,Y(.42),1.50),(w/2-.15,Y(.42),1.50),.020,seg=10)
            for k in range(6): z=1.46-.062*k; X=[(math.cos(a)*.016,math.sin(a)*.036) for a in [i/10*math.tau for i in range(11)]]; c.pipe([((p,Y(.42),z+q) if k%2 else (0,Y(.42)+p,z+q)) for p,q in X],.006,5,'iron')
            for a0 in (.0,): zc=.62; c.rev([(r,h) for r,h in ((0,.0),(.10,.006),(.20,.055),(.262,.15),(.275,.24),(.255,.33),(.228,.385),(.232,.405),(.262,.428),(.258,.436),(.222,.418),(.205,.39),(.235,.32),(.20,.30),(0,.30))],0,Y(.42),zc,30,None,'iron',col=(.85,.82,.8))
            c.rev([(.232,.330),(.1,.336),(0,.338)],0,Y(.42),.62,24,None,'bread',col=(.26,.20,.08)); R=random.Random(3); [c.ball(math.cos(i*2.4)*.19*math.sqrt(i/16),Y(.42)+math.sin(i*2.4)*.19*math.sqrt(i/16),.957,.020,1,1,.5,7,4,'plain',R.choice([(.55,.22,.04),(.22,.34,.07),(.62,.52,.30)])) for i in range(16)]
            c.pipe([(math.cos(a)*.245,Y(.42),1.02+math.sin(a)*.115) for a in [i/12*math.pi for i in range(13)]],.009,7,'iron')
            for k in range(3): a=k/3*math.tau+.5; c.pipe([(math.cos(a)*.17,Y(.42)+math.sin(a)*.17,.665),(math.cos(a)*.19,Y(.42)+math.sin(a)*.19,.57)],[.018,.012],7,'iron')
            for i,x in enumerate((-.95,-.80,-.65)):       # a ladle, a flesh hook and a skimmer on the jamb side of the lintel
                x=-w/2+.42+i*.15; c.nail((x,Y(.782),1.74),(0,-1,0),.009); c.pipe([(x,Y(.80),1.745),(x,Y(.80),1.38)],.006,6,'iron'); (c.ball(x,Y(.815),1.355,.040,1,1,.7,12,6,'iron') if i==0 else c.pipe([(x+.03,Y(.80),1.30),(x+.03,Y(.80),1.36),(x,Y(.80),1.385),(x-.03,Y(.80),1.36),(x-.03,Y(.80),1.30)],.005,5,'iron') if i==1 else (c.tex('iron') or c.cyl((x,Y(.795),1.34),(x,Y(.803),1.34),.055,seg=18)))
        finish(id,c.done(),size=2048,shelf=512,tris_max=9000,ao_dist=.6,view=(-.55,-1.5,.18))
    return f
def brazier(id):
    c=C('braz',17); c.rev([(0,.500),(.12,.505),(.20,.525),(.27,.575),(.300,.640),(.306,.690),(.316,.700),(.312,.712),(.292,.704),(.285,.645),(.255,.590),(0,.56)],0,0,0,32,None,'iron')
    for k in range(3):
        a=k/3*math.tau+.52; P=lambda r,z:(math.cos(a)*r,math.sin(a)*r,z); c.pipe([P(.345,.725),P(.325,.69),P(.29,.60),P(.22,.47),P(.20,.34),P(.24,.18),P(.31,.03),P(.335,.012),P(.350,.030)],[.010,.013,.0145,.0145,.0145,.0145,.0145,.012,.009],8,'iron')
        c.nail((math.cos(a)*.302,math.sin(a)*.302,.63),(math.cos(a),math.sin(a),-.2),.012)
    for z,r in ((.26,.222),): c.pipe([(math.cos(i/28*math.tau)*r,math.sin(i/28*math.tau)*r,z) for i in range(29)],.009,6,'iron')
    for i in range(18): a=i/18*math.tau; c.tex('soot',(.01,.008,.007)); 
    c.coals(0,0,.655,.285,58,.052,.050); 
    for i in range(6): a=i*2.4; q=.13*math.sqrt(i/6); c.flame(math.cos(a)*q,math.sin(a)*q,.715,(.20,.15,.13,.11,.12,.09)[i],w=.030,lean=math.cos(a)*.2)
    small(id,c.done(),size=768,shelf=320,view=(-.8,-1.4,.7))
def chain(id):
    c=C('chain',19)
    for r in range(5):       # a piece of the cell wall to hang it on
        z=r*.27; 
        if r%2: c.slab(-.13,.09,z,.258,.18,.268,'stone','x',tint=(.42,.385,.335),ch=.014,wob=.003); c.slab(.13,.09,z,.258,.18,.268,'stone','x',tint=(.42,.385,.335),ch=.014,wob=.003)
        else: c.slab(0,.09,z,.52,.18,.268,'stone','x',tint=(.42,.385,.335),ch=.014,wob=.003)
    z=1.14; c.tex('iron'); c.board((0,-.003,z-.07),(0,-.003,z+.07),.11,.008,'iron',(0,-1,0),ch=.002); [c.nail((x,-.007,zz),(0,-1,0),.010) for x in (-.038,.038) for zz in (z-.05,z+.05)]; c.pipe([(0,-.004,z+.025),(0,-.035,z+.022),(0,-.045,z),(0,-.035,z-.022),(0,-.004,z-.025)],.010,8,'iron')
    c.pipe([(math.cos(a)*.052,-.040-.008*math.sin(a),z-.045+math.sin(a)*.052) for a in [i/18*math.tau for i in range(19)]],.0085,7,'iron'); z-=.10
    for k in range(9):
        X=[(math.cos(a)*.019,math.sin(a)*.043) for a in [i/12*math.tau+.26 for i in range(13)]]; zc=z-.036-.066*k; c.pipe([((p,-.045,zc+q) if k%2 else (0,-.045+p,zc+q)) for p,q in X],.0072,6,'iron')
    zc=z-.036-.066*9+.008; c.pipe([(math.cos(a)*.056,-.045,zc-.050+math.sin(a)*.056) for a in [i/20*math.tau*.92+2.05 for i in range(21)]],.0115,8,'iron',flat=1.5); c.tex('iron'); c.cyl((-.030,-.045,zc-.105),(-.030,-.045,zc-.075),.017,seg=10); c.cyl((-.058,-.045,zc-.090),(-.001,-.045,zc-.090),.008,seg=8)      # the shackle and its pin
    small(id,c.done(),size=768,shelf=320,view=(-.7,-1.4,.3))
def helm(id):
    c=C('helm',21); st=(.44,.44,.46); f=lambda a,t:1
    with c.at(0,0,0):
        o=1.14; c.rev([(r,z) for r,z in ((.165,.020),(.170,.017),(.172,.021),(.150,.040),(.118,.062),(.108,.074),(.1085,.10),(.106,.14),(.097,.175),(.080,.204),(.055,.224),(.028,.234),(0,.237))],0,0,0,44,None,'steel',col=st,squash=o); c.rev([(0,.229),(.05,.217),(.090,.172),(.100,.12),(.1005,.066)],0,0,0,32,None,'leather',col=(.8,.7,.6),squash=o); c.rev([(.1005,.066),(.116,.054),(.148,.032),(.165,.017),(.165,.020)],0,0,0,44,None,'steel',col=(.30,.30,.32),squash=o)
        c.rev([(.1075,.070),(.1105,.071),(.1112,.094),(.1085,.096)],0,0,0,44,None,'steel',col=(.34,.34,.36),squash=o); [c.ball(math.cos(a)*.1115,math.sin(a)*.1115*o,.083,.0052,seg=8,rings=5,mat='steel',col=(.6,.55,.42)) for a in [i/14*math.tau for i in range(14)]]
        cr=[(.1085,.10),(.106,.14),(.097,.175),(.080,.204),(.055,.224),(.028,.234),(0,.237)]; c.pipe([(0,-(r+.0015)*o,z+.0005) for r,z in cr]+[(0,(r+.0015)*o,z+.0005) for r,z in cr[::-1][1:]],.0058,6,'steel',(.34,.34,.36),flat=1.5); c.ball(0,0,.242,.012,seg=12,rings=7,mat='steel',col=(.6,.55,.42)); c.pipe([(math.cos(i/44*math.tau)*.1695,math.sin(i/44*math.tau)*.1695*o,.0195) for i in range(45)],.0042,6,'steel',(.36,.36,.38),caps=False)
        for sx in (1,-1): c.pipe([(sx*.100,-.02,.075),(sx*.104,-.025,.045),(sx*.112,-.05,.006),(sx*.09,-.12,.0035),(sx*.055,-.215,.0035)],.0085,6,'leather',(.8,.65,.55),flat=.28)
        c.pipe([(.062+math.cos(a)*.013,-.20+math.sin(a)*.016,.006) for a in [i/12*math.tau for i in range(13)]],.0022,6,'gilt',GOLD)
    small(id,c.done(),size=768,shelf=320,view=(-.8,-1.4,.55))
def shield(id):
    c=C('shield',23); W,H=.56,.86; bow=lambda x:-.075+.95*x*x; n=16; m=20       # front to -y
    half=lambda v:W/2*(1 if v<.40 else math.cos(((v-.40)/.60)**1.25*math.pi/2)**.72)      # v from top to point
    def P(u,v,off=0): hw=max(half(v),.0005); x=(u*2-1)*hw; return (x,bow(x)+off,.10+H*(1-v))
    c.tex('arms')
    for j in range(m):
        for i in range(n):
            q=[(i/n,(j+1)/m),((i+1)/n,(j+1)/m),((i+1)/n,j/m),(i/n,j/m)]; pts=[P(*a) for a in q]; uv=[(.5+p[0]/W*.86,.94-(1-(p[2]-.10)/H)*.86) for p in pts]; k=[a for a in range(4) if (Vector(pts[a])-Vector(pts[a-1])).length>1e-4]
            len(k)>2 and c.poly([pts[a] for a in k],uv=[uv[a] for a in k],smooth=True)
    for i in range(6):       # planked back
        for j in range(m):
            q=[(i/6,j/m),((i+1)/6,j/m),((i+1)/6,(j+1)/m),(i/6,(j+1)/m)]; pts=[P(a,b,.013) for a,b in q]; k=[a for a in range(4) if (Vector(pts[a])-Vector(pts[a-1])).length>1e-4]; t=.85+.3*((i*7)%5)/5; c.tex('oak',(t,t,t)); len(k)>2 and c.poly([pts[a] for a in k],uv=[((pts[a][0]+i*.37)/1.2,pts[a][2]/1.2) for a in k],smooth=True)
    E=[P(0,v/24,.0065) for v in range(25)]+[P(1,1-v/24,.0065) for v in range(1,25)]+[P(1-u/16,0,.0065) for u in range(1,17)]; c.pipe(E,.0105,8,'leather',(1.0,.85,.7),caps=False); [c.nail(Vector(E[k])+Vector((0,-.0085,0)),(0,-1,0),.0055,(2,1.9,1.7)) for k in range(1,len(E)-1,3)]
    for x,a in ((-.09,.62),(.09,.62)): c.pipe([(x,bow(x)+.014,.10+a+.055),(x,bow(x)+.050,.10+a+.03),(x,bow(x)+.055,.10+a-.02),(x,bow(x)+.014,.10+a-.06)],.013,6,'leather',(.9,.75,.6),flat=.3); [c.nail((x,bow(x)+.014,.10+z),(0,1,0),.008) for z in (a+.055,a-.06)]
    # a small oak stand
    c.slab(0,.045,0,.36,.24,.028,'oak',ch=.006); [c.slab(sx*.062,-.025,.02,.030,.13,.115,'oak','z',ch=.005) for sx in (1,-1)]; c.board((0,.12,.02),(0,.036,.52),.045,.022,'oak',(0,1,0),ch=.004)
    small(id,c.done(),size=1024,shelf=384,view=(-.55,-1.5,.35))
def spear(id):
    c=C('spear',25); c.slab(0,0,0,.24,.24,.05,'oak',ch=.010); c.slab(0,0,.05,.13,.13,.045,'timber',ch=.010); spear_at(c,0,0,.06,2.15,0,12); small(id,c.done(),size=512,shelf=256,view=(-.8,-1.5,.2))
from c2_furniture import spear_at
def sack(c,h=.62,r=.23,seed=1,tie=True):
    def f(a,t):
        n=1+.05*NZ.noise(Vector((math.cos(a)*1.4+seed,math.sin(a)*1.4,t*3)))+.03*NZ.noise(Vector((math.cos(a)*4+seed,math.sin(a)*4,t*7))); k=max(0,1-abs(t-.80)/.22); n*=1+.13*k*math.sin(a*9+seed+t*3)*.8+.05*k*math.sin(a*17+seed); sq=1+.05*math.cos(a*4+.6)*(1-t); return (n*sq,.012*math.sin(a*3+seed)*(t>.9))
    pr=[(0,.0),(r*.72,.0),(r*.94,h*.045),(r*1.05,h*.15),(r*1.07,h*.28),(r*1.03,h*.42),(r*.95,h*.55),(r*.80,h*.67),(r*.56,h*.765),(r*.34,h*.825),(r*.25,h*.855),(r*.30,h*.885),(r*.44,h*.94),(r*.50,h*1.0),(r*.40,h*.985),(r*.22,h*.90),(0,h*.87)]
    c.rev(pr,0,0,0,40,f,'hessian',col=(1,1,1))
    if tie:
        for k in range(3): c.pipe([(math.cos(a)*r*.285,math.sin(a)*r*.285,h*(.846+.010*k)+.004*math.sin(a*2+k)) for a in [i/16*math.tau for i in range(17)]],.0052,5,'rope',(.42,.30,.15),caps=False)
        for sg in (1,-1): c.pipe([(sg*.01,-r*.29,h*.856),(sg*.03,-r*.40,h*.84),(sg*.045,-r*.62,h*.77),(sg*.05,-r*.82,h*.69)],[.005,.005,.0045,.006],5,'rope',(.42,.30,.15))
        c.ball(0,-r*.30,h*.856,.012,seg=8,rings=5,mat='rope',col=(.42,.30,.15))
def sack_up(id): c=C('sack',27); sack(c); small(id,c.done(),size=768,shelf=320,view=(-.7,-1.4,.6))
def sack_down(id):
    c=C('sackl',29)
    with c.at(0,.38,.155,rx=90,rz=0): sack(c,.80,.20,5)
    obs=c.done()
    for o in obs:       # it settles: flat below, and wider where the grain runs to the side
        for v in o.data.vertices: z=v.co.z; v.co.z=max(z*.86 if z>0 else 0,.0) if z>0 else 0; v.co.x*=1+.18*max(0,.16-z)/.16
    small(id,obs,size=768,shelf=320,view=(-1.0,-1.3,.8))
def ears(c,p,d,L=.085,r=.0062,col=(.72,.50,.18)):
    p=Vector(p); d=Vector(d).normalized(); c.pipe([p,p+d*L*.3,p+d*L*.72,p+d*L],[.0022,r,r*.85,.0014],4,'grain',col,caps=False)
def sheaf(id):
    c=C('sheaf',31); h=1.0; R=c.R; bun=lambda t:.17-.085*math.sin(min(t/.55,1)*math.pi/2)**2 if t<.55 else .085+.115*((t-.55)/.45)**1.1
    pr=[(0,0)]+[(bun(t)*1.0,h*t) for t in (0,.12,.25,.38,.48,.56,.64,.72,.80,.88)]+[(.12,h*.93),(0,h*.94)]; c.rev(pr,0,0,0,26,lambda a,t:1+.05*math.sin(a*13)+.05*NZ.noise(Vector((math.cos(a)*3,math.sin(a)*3,t*3))),'straw',col=(1.05,1,.9))
    for i in range(70):       # the straws themselves on the outside, ears on top
        a=i*2.399; q=R.uniform(.96,1.06); s=R.uniform(.75,1.15); col=(.66*s,.47*s,.18*s); P=[(math.cos(a+.05*t)*bun(t)*q,math.sin(a+.05*t)*bun(t)*q,h*t) for t in (0,.3,.55,.78,1.0*R.uniform(.90,1.0))]; c.pipe(P,[.0038,.0036,.0034,.0032,.0026],3,'plain',col,caps=False); d=Vector(P[-1])-Vector(P[-2]); d.z*=.75; ears(c,P[-1],d,R.uniform(.075,.10),col=(.74*s,.52*s,.19*s))
    for i in range(34): a=i*2.399; q=.13*math.sqrt(i/34); p=(math.cos(a)*q,math.sin(a)*q,h*R.uniform(.90,.96)); d=(math.cos(a)*q*1.5,math.sin(a)*q*1.5,.35); s=R.uniform(.8,1.1); c.pipe([p,Vector(p)+Vector(d)*.22],.002,3,'plain',(.66*s,.47*s,.18*s),caps=False); ears(c,Vector(p)+Vector(d)*.22,d,.09,.0068,(.74*s,.52*s,.19*s))
    for j in range(2): c.pipe([(math.cos(a)*(.095+.006*math.cos(a*9+j*math.pi)),math.sin(a)*(.095+.006*math.cos(a*9+j*math.pi)),.545+.007*math.sin(a*9+j*math.pi)) for a in [i/28*math.tau for i in range(29)]],.0075,4,'plain',(.50,.36,.14),caps=False)
    c.pipe([(.0,-.100,.545),(.02,-.118,.55),(.05,-.125,.57),(.075,-.13,.555)],[.009,.008,.006,.003],5,'plain',(.55,.40,.16))
    small(id,c.done(),size=768,shelf=320,view=(-.7,-1.4,.45))
def haycock(id):
    c=C('hay',33); r,h=1.18,1.93; R=c.R; prof=lambda t:r*(1-t**2.1)**.62*(.93+.10*math.sin(t*2.6)); pr=[(r*.90,0)]+[(prof(t),h*t) for t in (.04,.12,.22,.33,.45,.57,.68,.78,.87,.94)]+[(0,h)]
    f=lambda a,t:1+.09*NZ.noise(Vector((math.cos(a)*2.2,math.sin(a)*2.2,t*4)))+.04*NZ.noise(Vector((math.cos(a)*7,math.sin(a)*7,t*13))); col=(.80,.78,.62); c.rev(pr,0,0,0,40,f,'straw',col=col)
    for i in range(520):       # loose stalks, all combed downhill
        a=R.random()*math.tau; t=R.random()**1.15*.97; q=prof(t)*f(a,.1+.85*t); p=Vector((math.cos(a)*q,math.sin(a)*q,h*t)); t2=max(0,t-.07-.05*R.random()); a2=a+R.uniform(-.13,.13); q2=prof(t2)*f(a2,.1+.85*t2)+R.uniform(.015,.075); p2=Vector((math.cos(a2)*q2,math.sin(a2)*q2,h*t2)); m=(p+p2)/2+Vector((math.cos(a),math.sin(a),0))*.03; s=R.uniform(.6,1.25); g=R.random(); C_=((.58*s,.47*s,.20*s) if g<.75 else (.38*s,.42*s,.15*s)); w=R.uniform(.008,.016); sd=Vector((-math.sin(a),math.cos(a),0))*w; c.tex('plain',C_); c.poly([p-sd*.5,p+sd*.5,m+sd,m-sd],smooth=True); c.poly([m-sd,m+sd,p2],smooth=True)
    straw_bits(c,lambda R:(lambda a,q:(math.cos(a)*q,math.sin(a)*q,.006))(R.random()*6.3,R.uniform(1.05,1.4)),60,(.12,.3),(.60,.48,.20),.05,.003)
    small(id,c.done(),size=1024,shelf=384,tris_max=5200,ao_dist=.5,view=(-.8,-1.5,.5))
def ham(id):
    c=C('ham',35); f=lambda a,t:(1+.13*math.cos(a+.6)*(1-t)+.06*NZ.noise(Vector((math.cos(a)*1.8,math.sin(a)*1.8,t*3)))+.018*NZ.noise(Vector((math.cos(a)*6,math.sin(a)*6,t*16))),0)
    pr=[(0,0),(.045,.004),(.082,.022),(.110,.060),(.121,.110),(.118,.165),(.103,.225),(.079,.285),(.053,.335),(.036,.375),(.030,.405),(.033,.425),(.034,.438),(.027,.448),(.014,.450)]
    c.rev(pr,0,0,0,32,f,'meat',col=(.27,.085,.036),squash=.76)
    c.rev([(.0165,.440),(.014,.462),(.0155,.480),(.021,.490),(.021,.500),(.013,.508),(0,.508)],0,0,0,16,None,'wax',col=(.72,.62,.44))      # the end of the bone
    c.rev([(0,-.003),(.050,-.001),(.078,.012),(.086,.026)],.004,0,0,28,f,'wax',col=(.72,.52,.34),squash=.76); c.rev([(0,-.0045),(.030,-.0035),(.048,-.0005)],-.010,.004,0,22,None,'meat',col=(.42,.07,.05),squash=.8); c.ball(.018,-.012,-.001,.015,1,1,.5,12,6,'wax',(.82,.76,.62))
    # a net of string and the loop it hangs by
    for z,r_ in ((.10,.1225),(.20,.1125),(.29,.079),(.36,.043)): P=[(math.cos(a)*r_*(1+.12*math.cos(a+.6)*(1-z/.48)),math.sin(a)*r_*.74*(1+.12*math.cos(a+.6)*(1-z/.48)),z+.006*math.sin(a*4)) for a in [i/20*math.tau for i in range(21)]]; c.pipe(P,.0028,5,'rope',(.55,.43,.25),caps=False)
    for k in range(4): a=k/4*math.tau+.4; c.pipe([(math.cos(a)*q*(1+.12*math.cos(a+.6)*(1-z/.48)),math.sin(a)*q*.74*(1+.12*math.cos(a+.6)*(1-z/.48)),z) for q,z in ((.074,.012),(.1225,.10),(.1125,.20),(.079,.29),(.043,.36),(.032,.408))],.0028,5,'rope',(.55,.43,.25),caps=False)
    for k in range(3): c.pipe([(math.cos(a)*.0335,math.sin(a)*.0265,.402+.006*k) for a in [i/12*math.tau for i in range(13)]],.0036,5,'rope',(.50,.38,.2),caps=False)
    c.pipe([(-.02,0,.425),(-.024,0,.50),(-.026,0,.57),(-.015,0,.625),(.0,0,.638),(.015,0,.625),(.026,0,.57),(.024,0,.50),(.02,0,.425)],.0042,6,'rope',(.50,.38,.2))
    obs=c.done()
    for o in obs:
        for v in o.data.vertices: v.co.x+=.034*math.sin(min(1,v.co.z/.47)*math.pi)-(.0)
    small(id,obs,size=768,shelf=256,view=(-.8,-1.4,.3))
def f_loaf(id):
    """a round loaf: slashed in a cross, the cuts opened in the oven, flour left on the crust"""
    r=.135; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); sm=lambda e0,e1,v:(lambda t:t*t*(3-2*t))(max(0,min(1,(v-e0)/(e1-e0)))); ca,sa=math.cos(.5),math.sin(.5); G={}
    for v in bm.verts:
        d=v.co.normalized(); w=1+.035*NZ.noise(d*1.3)+.012*NZ.noise(d*4); x,y=d.x*r*w,d.y*r*w; z=.034+(d.z*.074 if d.z>0 else d.z*.040)*(1+.05*NZ.noise(d*2+Vector((5,1,2)))); X,Y=x*ca+y*sa,-x*sa+y*ca; k=lip=0
        if d.z>0:
            for p,q in ((X,Y),(Y,X)):
                q+=.004*math.sin(p*38); wd=.0135*max(0,1-(abs(p)/(r*.70))**2.4)
                if wd>1e-4: a=abs(q)/wd; k=max(k,1-sm(.35,1.0,a)); lip=max(lip,sm(.7,1.05,a)*(1-sm(1.1,2.1,a))*min(1,wd/.006))
        z+=-.0065*k+.0042*lip*(1-k); n=NZ.noise(Vector((x*60,y*60,z*60))); z=max(z+.0011*n*(1-k)+.0022*NZ.noise(Vector((x*24,y*24,1)))*(1-k),.0005 if d.z<-.55 else 0); v.co=(x,y,z); G[v.index]=(k,lip)
    me=bpy.data.meshes.new('loaf'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('loaf',me); bpy.context.scene.collection.objects.link(o); a=me.color_attributes.new('c','FLOAT_COLOR','POINT')
    for v in me.vertices:
        x,y,z=v.co; k,lip=G[v.index]; t=max(0,min(1,z/.105)); n1=NZ.noise(Vector((x*22,y*22,z*22)))+.5*NZ.noise(Vector((x*75,y*75,z*75))); c=[a_*(1-t)+b_*t for a_,b_ in zip((.46,.235,.085),(.27,.115,.036))]; c=[q*(1+.22*n1) for q in c]
        f=sm(-.10,.55,n1)*sm(.40,.85,t)*.62*(1-lip*.75); c=[p*(1-f)+q*f for p,q in zip(c,(.70,.60,.46))]; c=[p*(1-lip*.45)+q*lip*.45 for p,q in zip(c,(.17,.065,.020))]; crumb=(.70,.47,.235); c=[p*(1-k)+q*(1+.12*n1)*k for p,q in zip(c,crumb)]; a.data[v.index].color=(*[max(.01,q) for q in c],1)
    act(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=.17; bpy.ops.object.modifier_apply(modifier='d'); me=o.data; me.uv_layers.new(name='uv'); [setattr(p,'use_smooth',True) for p in me.polygons]; m=bpy.data.materials.new('crust'); m.use_nodes=True; m['kk']=1; m['done']=1; nt=m.node_tree; b=nt.nodes['Principled BSDF']; v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'; nt.links.new(v.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.82; me.materials.append(m); small(id,[o],size=768,shelf=320,view=(-.7,-1.4,1.0),ao_dist=.03)
def f_cheese(id): c=C('l',1); cheese(c,0,0,.018,rz=-112); c.head(.205,.018,3,up=1); c.tex('oak',(.9,.9,.9)); c.lathe([(0,0),(.200,0),(.205,.004),(.205,.018)],seg=36); wedge(c,.055,-.175,.018,.12,.095,rz=-60); small(id,c.done(),view=(-.4,-1.4,1.0))
def f_bowl(id):
    c=C('l',1); bowl(c,0,0,0,1.25,40,'oak',(.95,.9,.82),'pottage'); P=[(-.035,.02,.052),(.02,-.015,.066),(.08,-.05,.088),(.15,-.09,.118)]; c.pipe(P,[.006,.0055,.0055,.0075],8,'oak',(1.3,1.2,1.05)); c.ball(-.052,.031,.050,.024,1.25,.9,.45,14,7,'oak',(1.3,1.2,1.05)); small(id,c.done(),view=(-.6,-1.3,1.1))
def f_cup(id): c=C('l',1); cup(c,0,0,0,1,40); c.rev([(.0425,.0960),(.0455,.0985),(.0465,.101),(.0455,.1035),(.0430,.1060)],0,0,0,40,None,'pewter',col=(.5,.49,.48)); c.tex('plain',(.16,.012,.02)); c.lathe([(.0405,.112),(0,.112)],seg=30); small(id,c.done(),view=(-.6,-1.4,.7))
def f_jug(id): c=C('l',1); jug(c,0,0,0,1,40,rz=-20,seed=3); small(id,c.done(),view=(-.3,-1.5,.45))
def f_jar(id): c=C('l',1); jar(c,0,0,0,.70,40,seed=3,lid=True); small(id,c.done(),view=(-.6,-1.4,.5))
def candle_(id): c=C('l',1); chamberstick(c,0,0,0,.24,True,1); c.pipe(curve([(.060,0,.012),(.086,0,.012),(.104,0,.026),(.103,0,.046),(.085,0,.056),(.068,0,.044),(.063,0,.020)],3),.0042,6,'iron'); small(id,c.done(),view=(-.4,-1.5,.5))
def lamp(id):
    c=C('lamp',37); X=.24; cv=[Vector((0,0,.02))]+curve([(0,0,1.30),(.02,0,1.40),(.07,0,1.47),(.14,0,1.485),(.21,0,1.45),(X,0,1.385),(X+.008,0,1.355),(X+.028,0,1.352),(X+.034,0,1.372)],3); c.pipe(cv,[.012 if i<8 else max(.004,.012-.00042*(i-8)) for i in range(len(cv))],9,'iron')
    for k in range(3): a=k/3*math.tau+.4; ft=curve([(0,0,.13),(math.cos(a)*.08,math.sin(a)*.08,.10),(math.cos(a)*.16,math.sin(a)*.16,.026),(math.cos(a)*.20,math.sin(a)*.20,.010),(math.cos(a)*.22,math.sin(a)*.22,.024)],3); c.pipe(ft,[.011-.0003*i for i in range(len(ft))],7,'iron')
    c.rev([(.016,.62),(.024,.64),(.016,.66)],0,0,0,12,None,'iron'); c.rev([(.016,.13),(.022,.15),(.014,.17)],0,0,0,12,None,'iron')
    z=1.00; c.rev([(0,-.080),(.010,-.076),(.014,-.062),(.010,-.052),(.030,-.044),(.066,-.022),(.088,.010),(.094,.022),(.090,.024),(.082,.010),(.060,-.014),(0,-.030)],X,0,z,30,None,'gilt',col=GOLD); c.tex('plain',(.45,.28,.05)); c.lathe([(.079,.005),(0,.005)],X,0,z,28); c.flame(X,0,z+.008,.075,.017)
    for k in range(3):
        a=k/3*math.tau; A=Vector((X+math.cos(a)*.090,math.sin(a)*.090,z+.022)); B=Vector((X,0,1.325)); n=11
        for i in range(n): p,q=A.lerp(B,i/n),A.lerp(B,(i+1.25)/n); d=(q-p); sd=d.cross(Vector((0,0,1))).normalized() if i%2 else d.cross(d.cross(Vector((0,0,1)))).normalized(); m=(p+q)/2; c.pipe([p,m+sd*.0055,q,m-sd*.0055,p],.0015,4,'gilt',GOLD,caps=False)
    c.pipe([(X+math.cos(a)*.010,0,1.338+math.sin(a)*.014) for a in [i/10*math.tau for i in range(11)]],.0025,5,'gilt',GOLD)
    small(id,c.done(),size=768,shelf=320,view=(-.6,-1.5,.25))
def torch(id):
    c=C('torch',39); c.board((0,.004,0),(0,.004,.34),.055,.008,'iron',(0,-1,0),ch=.002); [c.nail((0,0,z),(0,-1,0),.011) for z in (.03,.31)]
    c.pipe([(0,0,.10),(0,-.10,.085),(0,-.20,.12),(0,-.255,.155)],.0115,8,'iron'); T=lambda t:Vector((0,-.235-.10*t,.02+.62*t)); d=(T(1)-T(0)).normalized(); x=Vector((1,0,0)); y=d.cross(x)
    for t in (.22,.42): c.pipe([T(t)+(x*math.cos(a)+y*math.sin(a))*.030 for a in [i/18*math.tau for i in range(19)]],.0075,6,'iron')
    c.pipe([(0,0,.27),(0,-.12,.262),(0,-.215,.276)],.009,7,'iron')
    c.pipe([T(0),T(.3),T(.7),T(.78)],[.017,.022,.027,.026],10,'timber',(1.1,.95,.8)); c.pipe([T(.66),T(.69),T(.76),T(.88),T(.97),T(1.0)],[.026,.036,.043,.046,.038,.012],14,'hessian',(.45,.36,.25))
    for k in range(5): t=.70+.055*k; c.pipe([T(t+.012*math.sin(a))+(x*math.cos(a)+y*math.sin(a))*(.042+.004*math.sin(k*.8)) for a in [i/14*math.tau for i in range(15)]],.0042,5,'rope',(.24,.17,.10),caps=False)
    p=T(.97); c.ball(p.x,p.y,p.z,.036,1,1,.6,10,6,'coal',lump=.4,seed=2); [c.flame(p.x+dx,p.y+dy,p.z-.012,h_,w_,lean=l_) for dx,dy,h_,w_,l_ in ((0,0,.21,.046,.05),(.022,.012,.14,.030,.28),(-.024,.004,.15,.030,-.26),(.004,-.024,.12,.028,.1))]
    small(id,c.done(),view=(-.9,-1.2,.35))
def lectern(id):
    c=C('lect',41); c.slab(0,0,0,.42,.36,.045,'dwood',ch=.010); c.slab(0,0,.045,.32,.26,.035,'dwood',ch=.010); c.rev([(.095,.08),(.098,.095),(.070,.115),(.050,.14),(.060,.165),(.040,.19),(.034,.24),(.046,.36),(.050,.46),(.040,.60),(.032,.74),(.030,.88),(.044,.905),(.034,.93),(.050,.96),(.062,.99),(.060,1.01)],0,0,0,26,None,'dwood')
    A,B=Vector((0,-.20,1.03)),Vector((0,.20,1.27)); s=(B-A).normalized(); u=Vector((0,-s.z,s.y)); c.board((0,-.10,1.0),(0,.12,1.13),.06,.07,'dwood',tuple(u),ch=.006)
    M=(A+B)/2; [c.board(A+s*(i+.5)*.155+Vector((-.27,0,0)),A+s*(i+.5)*.155+Vector((.27,0,0)),.153,.024,'dwood',tuple(u),ch=.005) for i in range(3)]; c.board(A+u*.022+s*.012+Vector((-.27,0,0)),A+u*.022+s*.012+Vector((.27,0,0)),.022,.045,'dwood',tuple(u),ch=.006)
    # an open book, its pages rising in the middle
    o=A+u*.013+s*.055; T=lambda x,t,h:o+Vector((x,0,0))+s*t+u*h; c.board(T(-.225,.14,.004),T(.225,.14,.004),.30,.008,'leather',tuple(u),tint=(.8,.35,.3),ch=.003,var=0)
    for sg in (1,-1):
        h=lambda q:.012+.030*math.sin(min(1,q*1.15)*math.pi*.92)**.8*(1-.35*q)+.004
        c.grid(lambda a,b:T(sg*(.004+a*.205),.005+b*.27,h(a)),10,3,'writing',(1,1,1),size=(1,1),flip=sg<0); c.tex('parch',(.66,.55,.36))
        for t,no in ((.005,-1),(.275,1)): [c.poly([T(sg*(.004+i/10*.205),t,.008),T(sg*(.004+(i+1)/10*.205),t,.008),T(sg*(.004+(i+1)/10*.205),t,h((i+1)/10)),T(sg*(.004+i/10*.205),t,h(i/10))],toward=o+s*(t+no*9)) for i in range(10)]
        c.poly([T(sg*.209,.005,.008),T(sg*.209,.275,.008),T(sg*.209,.275,h(1)),T(sg*.209,.005,h(1))],toward=o+Vector((sg*9,0,0)))
    c.pipe([T(.006,.27,.018),T(.008,.12,.018),T(.012,-.02,.018),T(.016,-.055,-.012),T(.014,-.075,-.075)],.006,5,'velvet',RED,flat=.35)
    small(id,c.done(),size=1024,shelf=384,view=(-.6,-1.4,.75))
def kneeler(id):
    c=C('kneel',43); c.slab(0,0,.155,.80,.32,.035,'dwood','x',ch=.008)
    for sx in (1,-1):
        c.m('dwood',(1,1,1),.05)
        with c.at(sx*.35,0,0,rz=90): K.prism(c.B,[(-.15,0),(-.06,0),(-.045,.05),(0,.07),(.045,.05),(.06,0),(.15,0),(.135,.157),(-.135,.157)],-.020,.020,b=.004)
    c.board((-.34,0,.10),(.34,0,.10),.028,.06,'dwood',ch=.004); pillow(c,0,0,.207,.68,.30,.15,'velvet',RED,n=14,seed=2,flat=.86,piping=GOLD)
    for sx in (1,-1):
        for sy in (1,-1): c.rev([(0,-.062),(.013,-.060),(.011,-.022),(.006,-.014),(.010,-.006),(.006,.002),(0,.004)],sx*.352,sy*.160,.208,10,None,'gilt',col=GOLD)
    small(id,c.done(),size=768,shelf=320,view=(-.8,-1.4,.8))
def scythe_(c):       # blade out to +x
    c.pipe([(.02,0,0),(.0,0,.30),(-.03,0,.75),(.0,0,1.20),(.06,0,1.72)],[.019,.019,.018,.017,.015],10,'timber',(1.2,1.05,.9))
    for z,d in ((.86,-.17),(1.36,.0)): X=-.025 if z<1 else .012; c.pipe([(X,0,z),(X-.02 if z<1 else X-.02,-.12,z+.01),(X-.02,-.15,z+.06)] if z<1 else [(X,0,z),(X+.0,-.11,z+.0),(X,-.13,z+.05)],[.012,.012,.013],8,'timber',(1.0,.9,.8)); c.pipe([(X+math.cos(a)*.021,math.sin(a)*.021,z) for a in [i/10*math.tau for i in range(11)]],.006,5,'iron')
    n=14
    for i in range(n):
        f=lambda t:(Vector((.02+.80*t,0,.035+.10*math.sin(t*2.3)-.01*t)),.060*(1-t**2.2)+.002); (a,wa),(b,wb)=f(i/n),f((i+1)/n); c.tex('steel',(.40,.40,.42)); c.poly([a+Vector((0,-.003,0)),b+Vector((0,-.003,0)),b+Vector((0,0,-wb)),a+Vector((0,0,-wa))],toward=(0.4,-9,0),smooth=True); c.poly([a+Vector((0,.003,0)),b+Vector((0,.003,0)),b+Vector((0,0,-wb)),a+Vector((0,0,-wa))],toward=(.4,9,0),smooth=True)
    c.pipe([(.02+.80*i/n,0,.037+.10*math.sin(i/n*2.3)-.01*i/n) for i in range(n+1)],[.0055*(1-.6*i/n) for i in range(n+1)],6,'steel',(.30,.30,.32)); c.pipe([(.02+math.cos(a)*.022,math.sin(a)*.022,.05) for a in [i/10*math.tau for i in range(11)]],.008,5,'iron')
def tools(id):
    c=C('tools',45); W=2.2
    for sx in (1,-1): c.slab(sx*W/2,.10,0,.07,.07,1.12,'timber',ch=.008); c.slab(sx*W/2,.0,0,.08,.70,.06,'timber',ch=.008); c.board((sx*W/2,.33,.05),(sx*W/2,.13,.42),.05,.045,'timber',(1,0,0),ch=.005)
    c.slab(0,.10,1.04,W+.16,.06,.09,'oak',ch=.008); c.slab(0,.02,.0,W-.08,.10,.05,'timber',ch=.008); H=(1.15,1.05,.9)
    L=lambda x,rx=-9,y=-.095,rz=0:c.at(x,y,.035,rx=rx,rz=rz)
    with L(-.92):       # hay rake, teeth toward you
        c.pipe([(0,0,0),(0,0,.9),(0,0,1.72)],[.017,.0165,.014],9,'timber',H); c.board((-.31,0,1.72),(.31,0,1.72),.036,.032,'oak',tint=(.9,.88,.85),ch=.006); [c.pipe([(-.27+.09*k,0,1.72),(-.27+.09*k,-.10,1.70)],[.0075,.005],6,'oak',(1.2,1.1,.95)) for k in range(7)]; [c.pipe([(0,0,1.45),(sx*.14,0,1.712)],.007,6,'timber',H) for sx in (1,-1)]
    with L(-.50): c.pipe([(0,0,0),(0,0,1.0),(0,0,1.42)],[.018,.017,.016],9,'timber',H); [c.pipe([(0,0,1.38),(sx*.045,-.004,1.47),(sx*.075,-.012,1.60),(sx*.085,-.035,1.86)],[.014,.013,.0115,.004],8,'timber',H) for sx in (1,-1)]; c.pipe([(math.cos(a)*.021,math.sin(a)*.021,1.38) for a in [i/10*math.tau for i in range(11)]],.006,5,'iron')      # a fork grown from one branch
    with L(-.12):       # spade: wood, shod with iron
        c.board((0,0,.05),(0,0,.32),.19,.024,'oak',(0,1,0),tint=(.95,.9,.85),ch=.008); c.pipe([(0,0,.26),(0,0,.40),(0,0,1.14)],[.030,.019,.0165],10,'timber',H); c.pipe([(-.065,0,1.15),(.065,0,1.15)],.016,9,'timber',H)
        for sg in (1,-1):
            pr=[(-.100,.17),(-.080,.17),(-.078,.09),(.078,.09),(.080,.17),(.100,.17),(.100,.04),(.075,.008),(0,-.004),(-.075,.008),(-.100,.04)]; q=[(x,sg*.0145,z) for x,z in pr]; c.tex('iron',(1.5,1.5,1.5)); c.poly([q[i] for i in (0,1,2,9,10)],toward=(0,sg*9,.1)); c.poly([q[i] for i in (2,3,7,8,9)],toward=(0,sg*9,.1)); c.poly([q[i] for i in (3,4,5,6,7)],toward=(0,sg*9,.1))
        E=[(-.100,.17),(-.100,.04),(-.075,.008),(0,-.004),(.075,.008),(.100,.04),(.100,.17)]; [c.poly([(a[0],-.0145,a[1]),(b[0],-.0145,b[1]),(b[0],.0145,b[1]),(a[0],.0145,a[1])],away=(0,0,.1)) for a,b in zip(E,E[1:])]
    with L(.26): c.pipe([(0,0,0),(0,0,.7),(0,0,1.36)],[.018,.017,.015],9,'timber',H); c.pipe([(0,0,1.355),(0,-.02,1.42),(.03,-.035,1.43),(.055,-.045,1.36),(.052,-.045,1.30)],.0065,6,'leather',(.8,.65,.5)); c.pipe([(.052,-.045,1.32),(.06,-.05,1.05),(.07,-.055,.62)],[.014,.021,.023],9,'oak',(1.0,.92,.8)); c.pipe([(math.cos(a)*.017,math.sin(a)*.017,1.33) for a in [i/10*math.tau for i in range(11)]],.005,5,'leather',(.6,.5,.4))
    with L(.62,-7): scythe_(c)
    c.tex('timber',(.9,.8,.7)); c.cyl((.98,.07,1.085),(.98,-.03,1.10),.012,.010,seg=8)       # the sickle hangs on a peg
    n=16; P=[]; 
    for i in range(n+1): t=i/n; a=math.pi*(1.02-1.12*t); P.append((.80+.0+math.cos(a)*.17+.0,-.02,.84+math.sin(a)*.17))
    with c.at(.18,0,0):
        c.pipe([(.63,-.02,.72),(.632,-.02,.80)],[.016,.013],9,'timber',H); c.pipe([(.63,-.02,.69),(.63,-.02,.72)],[.017,.016],9,'timber',H); c.pipe([(.632,-.02,.80),P[0]],[.006,.006],6,'iron')
        for i in range(n):
            a,b=Vector(P[i]),Vector(P[i+1]); o=Vector((.80,-.02,.84)); wa,wb=.030*(1-(i/n)**3)+.002,.030*(1-((i+1)/n)**3)+.002; A,B=a+(o-a).normalized()*wa,b+(o-b).normalized()*wb; c.tex('steel',(.40,.40,.42)); c.poly([a+Vector((0,-.002,0)),b+Vector((0,-.002,0)),B,A],toward=(.8,-9,.84),smooth=True); c.poly([a+Vector((0,.002,0)),b+Vector((0,.002,0)),B,A],toward=(.8,9,.84),smooth=True)
        c.pipe(P,.0035,5,'steel',(.3,.3,.32))
    finish(id,c.done(),size=1024,shelf=384,ao_dist=.2,view=(-.55,-1.5,.35))
if __name__=='__main__': run({'kingdom-altar':altar,'kingdom-kings-bed':kingbed,'kingdom-chamber-bed':bed(1.5,2.03,'velvet',GRN,3,0),'kingdom-marshals-bed':bed(1.2,1.98,'cloth',BRN,8,1),'kingdom-straw-bed':pallet,'kingdom-rush-mat':rushmat,'kingdom-hall-fireplace':fireplace(1.9,3.0,0),'kingdom-kitchen-fireplace':fireplace(2.6,3.2,1),'kingdom-brazier':brazier,'kingdom-wall-chain':chain,'kingdom-helm':helm,'kingdom-shield':shield,'kingdom-spear':spear,'kingdom-grain-sack':sack_up,'kingdom-grain-sack-lying':sack_down,'kingdom-sheaf':sheaf,'kingdom-haycock':haycock,'kingdom-ham':ham,'kingdom-loaf':f_loaf,'kingdom-cheese':f_cheese,'kingdom-pottage':f_bowl,'kingdom-pewter-cup':f_cup,'kingdom-clay-jug':f_jug,'kingdom-clay-jar':f_jar,'kingdom-candle':candle_,'kingdom-lamp':lamp,'kingdom-torch':torch,'kingdom-lectern':lectern,'kingdom-kneeler':kneeler,'kingdom-field-tools':tools})
