# castle aisle, batch 1: coopered and boarded things
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kk import *
def barrel(id):
    c=C('barrel',3); h,r=.95,.34; pr=[(r*(.80+.20*math.sin(math.pi*(.06+.88*t))),h*t) for t in [i/9 for i in range(10)]]
    c.staves(pr,18,'oak',inside=None); q=r*.80+.02
    for z,up in ((.035,-1),(h-.035,1)): c.head(pr[0][0]-.012,z,5,'oak',up=up)
    for (R0,a,b) in ((pr[0][0],0,.035),(pr[-1][0],h,h-.035)):     # the rim the staves make round each head
        c.tex('oak',(.8,.8,.8)); sg=1 if a>b else -1; c.rev([(R0,a),(R0-.012,a),(R0-.014,b)] if sg>0 else [(R0-.014,b),(R0-.012,a),(R0,a)],seg=36)
    w=lambda z:r*(.80+.20*math.sin(math.pi*(.06+.88*z/h)))
    for z,b in ((.055,.05),(.27,.045),(h-.27,.045),(h-.055,.05)): c.hoop(w(z-b/2)+.0005,w(z+b/2)+.0005,z,b,rivet=.5+z)
    c.tex('oak',(.55,.5,.45)); a=-1.9; z=h*.5; c.cyl((math.cos(a)*(r-.01),math.sin(a)*(r-.01),z),(math.cos(a)*(r+.016),math.sin(a)*(r+.016),z),.026,.022,seg=14)
    small(id,c.done(),size=1024,shelf=384,view=(-.8,-1.5,.75))
def cask(id):
    c=C('cask',5); L,r=1.0,.36
    with c.at(0,L/2,r+.2,rx=90):
        pr=[(r*(.80+.20*math.sin(math.pi*(.06+.88*t))),L*t) for t in [i/9 for i in range(10)]]; c.staves(pr,18,'oak')
        w=lambda z:r*(.80+.20*math.sin(math.pi*(.06+.88*z/L)))
        for z,up in ((.035,-1),(L-.035,1)): c.head(pr[0][0]-.012,z,5,'oak',up=up)
        for (R0,a,b) in ((pr[0][0],0,.035),(pr[-1][0],L,L-.035)): c.tex('oak',(.8,.8,.8)); c.rev([(R0,a),(R0-.012,a),(R0-.014,b)] if a>b else [(R0-.014,b),(R0-.012,a),(R0,a)],seg=36)
        for z,b in ((.055,.05),(.28,.045),(L-.28,.045),(L-.055,.05)): c.hoop(w(z-b/2)+.0005,w(z+b/2)+.0005,z,b,rivet=2.2+z)
        c.tex('oak',(.55,.5,.45)); c.cyl((0,r-.01,L/2),(0,r+.02,L/2),.03,.026,seg=14)
    for y in (-.3,.3):
        c.slab(0,y,0,.92,.13,.19,'timber',ch=.008)
        for sx in (1,-1): c.board((sx*.197,y,.221),(sx*.345,y,.369),.12,.10,'timber',(-sx,0,1),ch=.008)
    y=-L/2; c.tex('oak',(.62,.55,.45)); c.lathe([(0,-.13),(.013,-.13),(.016,-.10),(.016,-.055),(.026,-.05),(.022,.03)],0,y+.03,r+.2-.24,14,'y')      # the tap and its key
    c.lathe([(0,-.05),(.011,-.05),(.011,.03),(.016,.034),(.016,.045),(0,.045)],0,y-.055,r+.2-.24,12,'z'); c.board((-.035,y-.055,r+.2-.24+.055),(.035,y-.055,r+.2-.24+.055),.010,.022,'oak',ch=.003)
    small(id,c.done(),size=1024,shelf=384,view=(-1.0,-1.4,.55))
def tub(id,water=True,r=.42,h=.5):
    c=C('tub',7); pr=[(r*.9+(r*.1)*t,h*t) for t in (0,.35,.7,1)]; c.staves(pr,20,'oak',inside=.028); c.head(r*.9-.03,.05,5,up=1); c.head(r*.9-.03,.022,5,up=-1)
    for z in (.09,h-.10): q=r*(.9+.1*(z-.02)/h); c.hoop(q+.0005,q+.0045,z,.042)
    for a in (0,math.pi):       # two staves stand up as handles
        x=math.cos(a)*(r-.014); c.board((x,0,h-.03),(x*1.03,0,h+.10),.13,.028,'oak',(math.cos(a),0,0),tint=(1.0,1,1)); c.tex('soot',(.02,.015,.01)); c.cyl((x*1.022-.018,0,h+.055),(x*1.022+.018,0,h+.055),.017,seg=12)
    if water: c.tex('water',(.05,.075,.08)); c.lathe([(r-.036,h-.10),(0,h-.10)],seg=28)
    small(id,c.done(),size=1024,shelf=384,view=(-.8,-1.4,1.0))
def salting(id):
    c=C('salt',9); r,h=.36,.55; pr=[(r*.92+(r*.08)*t,h*t) for t in (0,.35,.7,1)]; c.staves(pr,18,'oak',inside=.028); c.head(r*.92-.03,.022,5,up=-1)
    for z in (.09,h-.10): q=r*(.92+.08*(z-.02)/h); c.hoop(q+.0005,q+.0035,z,.042)
    f=lambda a,t:1; c.rev([(r-.03,h-.12),(r*.55,h-.10),(0,h-.09)],0,0,0,22,None,'plain',col=(.80,.78,.74),smooth=True)      # salt
    for i,(x,y,rz,s) in enumerate(((-.12,.06,20,1),(.10,.10,-35,.9),(.02,-.13,80,1.05))):      # cuts of pork half under it
        with c.at(x,y,h-.085,rz=rz): c.ball(0,0,0,.11*s,1.25,.75,.40,20,10,'meat',(.34,.075,.05),lump=.28,seed=i*3); c.ball(0,.006,.016,.112*s,1.14,.62,.32,20,10,'wax',(.70,.55,.42),lump=.28,seed=i*3)
    for i in range(16): a=i*2.4; q=(r-.06)*math.sqrt((i+.5)/16); c.ball(math.cos(a)*q,math.sin(a)*q,h-.085,.014,1,1,.7,6,4,'plain',(.86,.84,.80))
    small(id,c.done(),size=1024,shelf=384,view=(-.8,-1.4,1.1))
def measure(id):
    c=C('measure',11); r,h=.20,.24; pr=[(r*.97,0),(r,h*.5),(r,h)]; c.staves(pr,14,'oak',inside=.014); c.head(r-.02,.012,3,up=-1)
    for z in (.035,h-.03): c.hoop(r*.985+.0005,r+.001,z,.03,th=.003)
    c.rev([(r-.016,h-.045),(r*.6,h-.018),(0,h+.004)],0,0,0,28,wob(.05,2),'grain',col=(.62,.42,.17)); R=random.Random(2)
    for i in range(70):       # loose grains on top so it reads as grain
        a=R.random()*math.tau; q=math.sqrt(R.random())*(r-.03); z=h+.004-.049*(q/r)**1.4; d=Vector((R.uniform(-1,1),R.uniform(-1,1),.15)).normalized()*.0045; p=Vector((math.cos(a)*q,math.sin(a)*q,z+.002)); s=.8+R.random()*.4; c.pipe([p-d,p,p+d],[.0004,.0021,.0004],5,'plain',(.66*s,.45*s,.19*s),caps=False)
    small(id,c.done(),view=(-.7,-1.3,1.2))
def pails(id):
    c=C('pails',13)
    for sx in (1,-1):
        with c.at(sx*.45,0,0,rz=12*sx):
            r,h=.16,.30; pr=[(r*.82+r*.18*t,h*t) for t in (0,.5,1)]; c.staves(pr,14,'oak',inside=.016,tint=(1.1,1.08,1.02)); c.head(r*.82-.016,.012,3,up=-1)
            for z in (.06,h-.05): q=r*(.82+.18*(z-.014)/h); c.hoop(q+.0005,q+.003,z,.028,th=.003,seg=28)
            c.tex('plain',(.80,.76,.66)); c.lathe([(r-.022,h-.055),(0,h-.055)],seg=24)      # milk
            P=[(math.cos(t)*(r-.004),0,h-.03+math.sin(t)*.17) for t in [i/12*math.pi for i in range(13)]]; c.ropes(P,.009)
            for s2 in (1,-1): c.ball(s2*(r-.004),0,h-.035,.016,seg=8,rings=5,mat='rope',col=(.46,.34,.18))
        z0=.30-.03+.17; top=1.02; c.pipe([(sx*.45,0,z0-.012),(sx*.45,0,z0+.02),(sx*.452,0,(z0+top)/2),(sx*.455,0,top)],.0075,7,'rope',(.5,.38,.2)); c.pipe([(sx*.45+math.cos(a)*.02,0,z0+math.sin(a)*.02) for a in [i/10*math.tau for i in range(11)]],.006,6,'iron')
    # the yoke: a carved beam that dips round the neck
    n=20; P=[]; Rr=[]
    for i in range(n+1): x=-0.56+1.12*i/n; q=abs(x)/.56; P.append((x,.065*max(0,1-(x/.13)**2),1.05-.04*q*q+.02*max(0,1-(x/.17)**2))); Rr.append(.030 if q>.55 else .030+.022*(1-q/.55))
    c.pipe(P,Rr,14,'timber',(1.15,1.1,1.05),flat=1.0)
    for sx in (1,-1): c.pipe([(sx*.455+math.cos(a)*.0,math.cos(a)*.035,1.02+math.sin(a)*.040) for a in [i/12*math.tau for i in range(13)]],.0075,6,'rope',(.45,.33,.17))
    for y in (.0,): c.slab(0,.16,0,.05,.05,1.0,'timber'); c.slab(0,.16,0,.42,.10,.035,'timber'); c.board((0,.16,.03),(0,-.13,.018),.09,.034,'timber'); c.board((0,.185,1.0),(0,.03,1.015),.05,.03,'timber')     # a plain post holds it up for the shelf
    small(id,c.done(),size=1024,shelf=320,view=(-.6,-1.5,.5))
def basket(id):
    c=C('basket',15); r,h=.24,.26; w=lambda a,t:1+.006*math.cos(a*24); pr=[(.0,.006),(r*.70,.004),(r*.74,.02)]+[(r*(.74+.26*(t**.8)),h*t) for t in (.15,.35,.55,.75,.92,1)]; TILE['wicker']=.15
    c.rev(pr,0,0,0,36,None,'wicker'); c.rev([(r*.985-.012,h),(r*.9-.012,h*.6),(r*.76-.012,h*.12),(0,.03)],0,0,0,30,None,'wicker',col=(.6,.6,.6))
    # rolled rim and two handles, really twisted
    def twist(P,q,k=2,turns=16,col=(.50,.35,.19)):
        P=[Vector(p) for p in P]; n=len(P); T=[(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized() for i in range(n)]
        for j in range(k):
            Q=[]
            for i in range(n): x=T[i].cross(Vector((0,0,1))); x=x.normalized() if x.length>.05 else Vector((1,0,0)); y=T[i].cross(x); a=i/(n-1)*turns*math.tau+j*math.tau/k; Q.append(P[i]+(x*math.cos(a)+y*math.sin(a))*q*.62)
            c.pipe(Q,q*.66,5,'plain',tuple(v*(1+.12*(j-.5)) for v in col),caps=False)
    n=54; twist([(math.cos(i/n*math.tau)*r*.99,math.sin(i/n*math.tau)*r*.99,h+.004) for i in range(n+1)],.011,2,12)
    for sx in (1,-1): twist([(sx*r*.985,math.cos(t)*.065,h+math.sin(t)*.075) for t in [i/12*math.pi for i in range(13)]],.009,2,3)
    R=random.Random(5)       # filled with greens and a few onions
    for i in range(7): a=i*2.4; q=.05+.10*math.sqrt(i/7); c.ball(math.cos(a)*q,math.sin(a)*q,h-.02,.042,1,1,.85,12,7,'plain',(.60,.36,.15),lump=.12,seed=i); X,Y=math.cos(a)*q,math.sin(a)*q; c.pipe([(X,Y,h+.012),(X+.004,Y,h+.034),(X+.010,Y+.004,h+.05)],[.009,.004,.0015],6,'plain',(.62,.48,.26))
    for i in range(15):
        a=R.random()*math.tau; q=.09+.09*R.random(); X,Y=math.cos(a)*q,math.sin(a)*q; L=.11+.05*R.random(); ang=a+R.uniform(-.8,.8); W=.045+.02*R.random(); g=.8+.4*R.random()
        c.grid(lambda u,v:(X+math.cos(ang)*L*v-math.sin(ang)*(u-.5)*W*math.sin(math.pi*min(1,v*.95+.08)),Y+math.sin(ang)*L*v+math.cos(ang)*(u-.5)*W*math.sin(math.pi*min(1,v*.95+.08)),h-.01+.075*math.sin(v*2.3)+.012*abs(u-.5)*2+.004*math.sin(v*14+u*6)),4,6,'greens',(.10*g,.24*g,.05*g))
    small(id,c.done(),shelf=256,size=768,view=(-.7,-1.3,1.05))
def winnow(id):
    c=C('winnow',17); TILE['wicker']=.17; r=.42; w=lambda a,t:1+.03*math.cos(a*2)
    pr=[(0,.012),(r*.35,.008),(r*.7,.022),(r*.92,.07),(r,.13)]; c.rev(pr,0,0,0,44,w,'wicker'); c.rev([(r-.010,.13),(r*.92-.010,.074),(r*.7-.008,.032),(r*.35,.02),(0,.022)],0,0,0,40,w,'wicker',col=(.95,.95,.95))
    n=66
    for j in range(2): c.pipe([(math.cos(a)*(r*(1+.03*math.cos(a*2))-.004)+math.cos(a)*.007*math.cos(a*16+j*math.pi),math.sin(a)*(r*(1+.03*math.cos(a*2))-.004)+math.sin(a)*.007*math.cos(a*16+j*math.pi),.133+.007*math.sin(a*16+j*math.pi)) for a in [i/n*math.tau for i in range(n+1)]],.0085,5,'plain',(.46,.32,.17),caps=False)
    c.rev([(r*.62,.026),(r*.35,.05),(0,.07)],.05,.03,0,28,wob(.25,3),'grain',col=(.60,.41,.17)); R=random.Random(8)
    for i in range(70):
        a=R.random()*math.tau; q=r*.78*math.sqrt(R.random()); z=.036+max(0,.05*(1-q/(r*.6))) if q<r*.6 else .040+.05*max(0,(q/r-.7)); p=Vector((math.cos(a)*q+.03,math.sin(a)*q+.02,z+.003)); d=Vector((R.uniform(-1,1),R.uniform(-1,1),.1)).normalized(); s=.8+.4*R.random()
        if i%4: c.pipe([p-d*.005,p,p+d*.005],[.0005,.0023,.0005],5,'plain',(.66*s,.45*s,.19*s),caps=False)
        else: d*=.02+.02*R.random(); c.pipe([p-d+Vector((0,0,.006)),p+d+Vector((0,0,.010))],.0012,4,'plain',(.75,.58,.28),caps=False)      # chaff
    small(id,c.done(),shelf=256,size=768,view=(-.5,-1.2,1.3))
def stool(id):
    c=C('stool',19); h=.44; r=.175; c.head(r-.004,h,1,'oak',up=1,gap=0); c.tex('oak',(.9,.88,.85)); c.lathe([(0,h-.045),(r-.012,h-.045),(r-.002,h-.036),(r,h-.012),(r-.004,h)],seg=36)
    for k in range(3):
        a=k/3*math.tau+.5; A=Vector((.17*math.cos(a),.17*math.sin(a),0)); B=Vector((.085*math.cos(a),.085*math.sin(a),h-.03)); c.pipe([A,A.lerp(B,.3),A.lerp(B,.8),B],[.015,.021,.019,.016],10,'timber',(1.0,.95,.9)); 
        T=Vector((.085*math.cos(a),.085*math.sin(a),h)); c.tex('timber',(.55,.5,.45)); c.cyl(T-Vector((0,0,.01)),T+Vector((0,0,.0012)),.016,seg=12)
    small(id,c.done(),view=(-.8,-1.4,.9))
if __name__=='__main__': run({'kingdom-barrel':barrel,'kingdom-ale-cask':cask,'kingdom-wash-tub':tub,'kingdom-salting-tub':salting,'kingdom-grain-measure':measure,'kingdom-milk-pails':pails,'kingdom-basket':basket,'kingdom-winnowing-basket':winnow,'kingdom-stool':stool})
