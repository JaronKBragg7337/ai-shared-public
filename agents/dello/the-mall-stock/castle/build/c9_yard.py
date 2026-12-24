# castle aisle, round 2, second half: the farm cart and the plough
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c9_kit import *
T=(1.0,.97,.93)
def wheel(c,R,n=10,w=.060,deep=.085,tyre=.011,fel=5,nave=(.105,.30)):
    """a cartwright's wheel lying flat round z=0: felloes with joints, tapered spokes, a turned nave with iron hoops, an iron tyre"""
    t=TILE['timber']; r0,r1=R-tyre-deep,R-tyre; seg=fel*8
    for i in range(seg):
        a,b=i/seg*math.tau,(i+1)/seg*math.tau; k=i//8; g=.92+.16*((k*37)%5)/4; e=.55 if i%8==0 else 1; pr=[(r0,-w*.42),(r0+.010,-w/2),(r1,-w/2),(r1,w/2),(r0+.010,w/2),(r0,w*.42)]; L=0
        for (p,h),(q,j) in zip(pr,pr[1:]+pr[:1]):
            if p==r1 and q==r1: L+=abs(j-h); continue
            d=math.hypot(q-p,j-h); s=lambda r,x,z:(math.cos(x)*r,math.sin(x)*r,z); a2=a+.018 if i%8==0 else a; c.tex('timber',tuple(v*g for v in T)); m=((r0+r1)/2); mid=(math.cos((a+b)/2)*m,math.sin((a+b)/2)*m,0)
            c.poly([s(p,a,h),s(p,b,h),s(q,b,j),s(q,a,j)],uv=[(k*.3+L/t,a*R/t),(k*.3+L/t,b*R/t),(k*.3+(L+d)/t,b*R/t),(k*.3+(L+d)/t,a*R/t)],away=mid,smooth=True)
            L+=d
        if i%8==0:       # the joint between two felloes
            for z in (-w/2-.0006,w/2+.0006): c.tex('soot',(.05,.035,.025)); c.poly([s(r0+.008,a-.0035,z),s(r1,a-.003,z),s(r1,a+.003,z),s(r0+.008,a+.0035,z)],toward=(0,0,z*999))
    c.rev([(r1-.002,-w/2-.0015),(R-.002,-w/2-.0015),(R,-w/2+.004),(R,w/2-.004),(R-.002,w/2+.0015),(r1-.002,w/2+.0015)],0,0,0,seg,None,'iron',col=(1.15,1.1,1.05))
    nr,nl=nave
    for i in range(n): a=(i+.5)/n*math.tau; d=lambda r,z=0:(math.cos(a)*r,math.sin(a)*r,z); c.pipe([d(nr*.8,.012),d(nr*1.5,.010),d(R*.55,.004),d(r0+.006,0)],[.030,.029,.022,.024],6,'timber',(1.08,1.04,.98),caps=False,flat=.72)
    c.rev([(.0,-nl*.42),(nr*.52,-nl*.42),(nr*.62,-nl*.40),(nr*.70,-nl*.20),(nr,-nl*.10),(nr*1.02,0),(nr,nl*.10),(nr*.72,nl*.22),(nr*.62,nl*.50),(nr*.54,nl*.52),(0,nl*.52)],0,0,0,18,None,'timber',col=(.88,.82,.76))
    for z,r in ((-nl*.36,.66),(nl*.40,.665),(nl*.13,.94)): c.hoop(nr*r+.002,nr*r+.001,z,.020,seg=18,th=.004,rivet=0)
def bag(c,h,r,seed):
    """a full grain sack, standing: soft bulges, a gathered neck, a tie"""
    def f(a,t): k=max(0,1-abs(t-.80)/.20); return (1+.085*NZ.noise(Vector((math.cos(a)*1.4+seed,math.sin(a)*1.4,t*3)))+.10*k*math.sin(a*7+seed)+.04*math.cos(a*4+seed)*(1-t),.016*math.sin(a*3+seed)*(t>.9))
    c.rev([(0,.0),(r*.78,.0),(r*1.0,h*.07),(r*1.06,h*.22),(r*1.03,h*.40),(r*.94,h*.56),(r*.74,h*.69),(r*.44,h*.79),(r*.25,h*.84),(r*.32,h*.885),(r*.50,h*.98),(r*.34,h*.965),(0,h*.88)],0,0,0,22,f,'hessian',col=(1.0,.98,.95))
    c.pipe([(math.cos(a)*r*.29,math.sin(a)*r*.29,h*.845+.004*math.sin(a*2)) for a in [i/12*math.tau for i in range(13)]],.0095,4,'rope',(.42,.30,.15),caps=False); a=seed*1.3; d=Vector((math.cos(a),math.sin(a),0)); c.pipe([d*r*.30+Vector((0,0,h*.845)),d*r*.62+Vector((0,0,h*.775)),d*r*.95+Vector((0,0,h*.63))],[.007,.0065,.008],4,'rope',(.42,.30,.15))
def cart(id):
    c=C('cart',91); s=C('sacks',92); x0,x1=-2.0,-.15; xm=(x0+x1)/2; wx,R=-1.075,.603; Y=.520; zb=.655
    for sy in (1,-1):
        with c.at(wx,sy*.650,R,rx=-90*sy): wheel(c,R,10,nave=(.105,.25))
        c.pipe([(wx,sy*.765,R),(wx,sy*.58,R)],.030,8,'timber',(.7,.62,.55)); c.pipe([(wx,sy*.752,R+.055),(wx,sy*.752,R-.055)],.006,5,'iron',(1.4,1.35,1.3))
        # one long ash pole each side: under the bed, then forward as a shaft
        P=curve([(x0-.03,sy*.44,zb-.045),(-1.1,sy*.44,zb-.045),(-.15,sy*.44,zb-.035),(.6,sy*.43,.735),(1.4,sy*.415,.845),(2.045,sy*.40,.925)],3); n=len(P); c.pipe(P,[.046-.017*(i/(n-1))**1.5 for i in range(n)],8,'timber',(1.08,1.02,.95),flat=.9)
        for x in (.95,1.62): z=.735+(x-.6)*.142; c.pipe([(x+math.cos(a)*.0,sy*.424+math.cos(a)*.036,z+math.sin(a)*.040) for a in [i/10*math.tau for i in range(11)]],.0055,4,'iron',(1.2,1.15,1.1),caps=False)      # rings the harness hooks on
        c.pipe([(1.62,sy*.418,.840),(1.62,sy*.418,.800)],.005,4,'iron')
    c.slab(wx,0,R-.055,.105,1.16,.115,'timber',ch=.010,tint=(.85,.8,.74))
    for x in (x0+.06,-1.55,-.62,x1-.05): c.slab(x,0,zb-.012,.075,1.02,.042,'timber',ch=.006)
    c.planks(xm,0,zb+.030,x1-x0,2*Y,.028,7,'planks','x',ch=.004,wob=.0015,var=.2)
    zt=1.205
    for sy in (1,-1):
        y=sy*(Y+.022)
        for i in range(6): x=x0+.055+(x1-x0-.11)*i/5; c.board((x,y,zb-.03),(x,y+sy*.035,zt+.02),.044,.040,'timber',(1,0,0),ch=.006,taper=.86)
        c.board((x0-.045,y-sy*.030,zb+.150),(x1+.045,y-sy*.030,zb+.150),.022,.185,'planks',ch=.004); c.board((x0-.045,y-sy*.010,zb+.355),(x1+.045,y-sy*.010,zb+.355),.022,.080,'planks',ch=.004); c.board((x0-.05,y+sy*.034,zt),(x1+.05,y+sy*.034,zt),.052,.045,'timber',ch=.008)
        for i in range(6): x=x0+.055+(x1-x0-.11)*i/5; [c.nail((x,y+sy*.014,z),(0,sy,0),.007) for z in (zb+.10,zb+.355)]
    for x,sx in ((x0,-1),(x1,1)):       # the two ends
        for y in (-.30,0,.30): c.board((x,y,zb-.01),(x+sx*.02,y,zt),.040,.036,'timber',(0,1,0),ch=.005)
        c.board((x+sx*.012,-Y,zb+.150),(x+sx*.012,Y,zb+.150),.022,.185,'planks',(0,0,1),ch=.004); c.board((x+sx*.014,-Y,zb+.355),(x+sx*.014,Y,zb+.355),.022,.080,'planks',ch=.004); c.board((x+sx*.020,-Y-.02,zt-.012),(x+sx*.020,Y+.02,zt-.012),.046,.042,'timber',ch=.007)
    c.pipe(curve([(1.555,-.415,.862),(1.50,-.42,.70),(1.36,-.42,.33),(1.235,-.42,.0)],1),[.024,.026,.026,.030],7,'timber',(1.0,.93,.86)); c.pipe([(1.535,-.455,.845),(1.535,-.375,.845)],.008,5,'iron')      # the prop that holds the shafts up
    R_=random.Random(5)
    for i in range(6):
        ix,iy=i//2,i%2
        with s.at(xm+(ix-1)*.585+R_.uniform(-.02,.02),(iy*2-1)*.252,zb+.057,rz=R_.uniform(0,360),rx=R_.uniform(-3,3),ry=R_.uniform(-3,3)): bag(s,.735+R_.uniform(-.035,.03),.246,i*2+1)
    for i in range(26): x,y=R_.uniform(x0+.05,x1-.05),R_.uniform(-Y+.04,Y-.04); a=R_.uniform(0,6.3); l=R_.uniform(.04,.09); c.pipe([(x,y,zb+.062),(x+math.cos(a)*l,y+math.sin(a)*l,zb+.064)],.0022,3,'plain',(.62,.48,.20),caps=False)
    out(id,[(c.done(),1),(s.done(),1.1)],size=2048,shelf=640,ao_dist=.35,ao=.7,view=(-1.5,-.9,.7))
def plough(id):
    c=C('plough',93); beam=lambda x:.545+.066*(x+.80); H=(1.08,1.02,.95)
    def pole(p,q,w,h,mat='timber',col=H,n=12,seed=0,taper=.9,bow=0):       # a hewn beam: squared, its edges worn round, not quite straight
        p,q=Vector(p),Vector(q); d=(q-p).normalized(); sd=d.cross(Vector((0,0,1))).normalized(); u=sd.cross(d)
        def f(a,t): b=a*math.tau; k=(1+(taper-1)*t)*(1+.035*NZ.noise(Vector((t*9+seed,math.cos(b),math.sin(b))))); cs,sn=math.cos(b),math.sin(b); return p.lerp(q,t)+sd*(w/2*k*math.copysign(abs(cs)**.42,cs)+.006*math.sin(t*5+seed))+u*(h/2*k*math.copysign(abs(sn)**.42,sn)+bow*math.sin(t*math.pi))
        c.grid(f,12,n,mat,col,size=(2*(w+h),(q-p).length)); c.tex(mat,tuple(v*.62 for v in col))
        for t,to in ((0,p-d),(1,q+d)): r=[f(i/12,t) for i in range(12)]; c.poly(r,uv=[(v.y,v.z) for v in r],toward=to)
        return f
    pole((-.86,0,beam(-.86)),(1.93,0,beam(1.93)),.105,.120,seed=1,bow=.012,n=16)
    pole((-.98,.015,.058),(.20,.015,.050),.115,.105,col=(.80,.72,.64),seed=4,n=8,taper=.95)      # the sole that slides along the furrow
    c.board((-.62,.012,.09),(-.70,.0,beam(-.70)-.03),.075,.055,'timber',(1,0,0),ch=.008); c.board((.02,.012,.09),(.10,0,beam(.10)-.03),.085,.055,'timber',(1,0,0),ch=.008)
    c.pipe([(-.70,-.075,beam(-.70)),(-.70,.075,beam(-.70))],.013,7,'oak',(1.1,1,.9)); c.pipe([(.10,-.075,beam(.10)),(.10,.075,beam(.10))],.013,7,'oak',(1.1,1,.9))
    # the mouldboard: one plank, set so it turns the soil over to the side
    def mb(u,v,o=0): x=.16-1.03*u; z=.045+(.43+.05*u)*v; y=-.035-.40*u**1.25-(.075*u)*(v-.3)-.05*math.sin(v*math.pi)*(1-u)*.6; return Vector((x,y+o,z))
    c.grid(lambda u,v:mb(v,u),5,10,'planks',(1.0,.92,.84),size=(.46,1.08)); c.grid(lambda u,v:mb(v,u,.030),5,10,'planks',(.62,.56,.5),size=(.46,1.08),flip=True)
    E=[(0,0),(.25,0),(.5,0),(.75,0),(1,0),(1,.5),(1,1),(.75,1),(.5,1),(.25,1),(0,1),(0,.5),(0,0)]
    for (a,b),(d,e) in zip(E,E[1:]): p,q=mb(a,b),mb(d,e); c.tex('planks',(.95,.87,.78)); c.poly([p,q,q+Vector((0,.030,0)),p+Vector((0,.030,0))],away=mb(.5,.5,.015),uv=[(0,p.x),(0,q.x),(.02,q.x),(.02,p.x)])
    for v in (.20,.55,.86): S=[mb(u,v,-.0035) for u in (.02,.2,.45,.7,.95)]; c.pipe(S,.011,4,'iron',(1.2,1.15,1.1),flat=.35); [c.nail(mb(u,v,-.004),(0,-1,.0),.010,(1.6,1.55,1.5)) for u in (.08,.45,.88)]
    c.pipe([mb(.80,.45,.03),(-.68,-.02,.33)],.017,6,'timber',H)
    # iron: the share on the sole's nose, and the coulter that cuts ahead of it
    c.tex('steel',(.34,.33,.33)); A=dict(t=(.475,.015,.012),l=(.10,-.150,.030),r=(.06,.080,.018),h=(.12,-.02,.125),b=(.02,-.02,.115)); tri=lambda *k:c.poly([A[i] for i in k],away=(.14,-.02,.04)); tri('t','l','h'); tri('t','h','r'); tri('l','b','h'); tri('r','h','b'); tri('t','r','l'); tri('l','r','b'); c.pipe([A['t'],A['l']],.0045,4,'steel',(.62,.61,.60)); c.pipe([(.10,-.02,.115),(.27,-.004,.070),(.46,.014,.022)],[.018,.013,.005],6,'iron',(1.3,1.25,1.2))
    P=[Vector((.300,0,beam(.3)+.19)),Vector((.310,0,beam(.3)+.02)),Vector((.330,0,.36)),Vector((.385,0,.17)),Vector((.450,0,.062))]; W=[.028,.030,.034,.040,.012]
    for (p,a),(q,b) in zip(zip(P,W),zip(P[1:],W[1:])):       # a heavy knife: thick back, thin edge forward
        B0,B1=p+Vector((-a,0,-a*.25)),q+Vector((-b,0,-b*.25)); F0,F1=p+Vector((a,0,a*.25)),q+Vector((b,0,b*.25))
        for sy in (1,-1): c.tex('steel',(.40,.39,.39)); c.poly([B0+Vector((0,sy*.011,0)),B1+Vector((0,sy*.010,0)),F1,F0],toward=(p.x,sy*9,p.z))
        c.poly([B0+Vector((0,.011,0)),B0-Vector((0,.011,0)),B1-Vector((0,.010,0)),B1+Vector((0,.010,0))],toward=(-9,0,p.z))
    zc=beam(.3); c.board((.255,0,zc+.066),(.375,0,zc+.074),.118,.010,'iron',ch=.002); c.board((.255,-.056,zc-.058),(.255,-.056,zc+.07),.030,.006,'iron',(0,-1,0),ch=.001); c.board((.375,-.056,zc-.058),(.375,-.056,zc+.07),.030,.006,'iron',(0,-1,0),ch=.001); c.board((.255,.056,zc-.058),(.255,.056,zc+.07),.030,.006,'iron',(0,1,0),ch=.001); c.board((.375,.056,zc-.058),(.375,.056,zc+.07),.030,.006,'iron',(0,1,0),ch=.001); c.board((.262,.0,zc+.03),(.272,.0,zc+.155),.034,.022,'oak',(0,1,0),taper=1.35,ch=.003)
    # two handles, bent from young ash, with rungs between them
    for sy,y0 in ((1,.075),(-1,-.065)):
        h=curve([(-.52,y0*.9,.10),(-.80,y0*1.15,.300),(-1.20,y0*2.1,.570),(-1.58,y0*3.0,.835),(-1.80,y0*3.55,.985),(-1.955,y0*3.85,1.035)],3); n=len(h); c.pipe(h,[.034-.013*(i/(n-1)) for i in range(n)],8,'timber',(1.12,1.05,.96)); c.ball(*h[-1],.0225,seg=8,rings=6,mat='timber',col=(1.2,1.12,1.02))
    for x,w,z in ((-1.02,.118,.452),(-1.40,.182,.712)): c.pipe([(x,-w-.012,z),(x,w+.030,z)],.0155,7,'timber',H)
    # the little front wheel on its post, set higher or lower with a peg
    x=1.62; c.board((x,0,.115),(x,0,beam(x)+.155),.060,.048,'timber',(1,0,0),ch=.007); [ (c.tex('soot',(.03,.02,.015)),c.cyl((x,-.0246,z),(x,-.0252,z),.009,seg=8)) for z in (beam(x)-.13,beam(x)+.095,beam(x)-.19)]; c.pipe([(x,-.075,beam(x)+.078),(x,.075,beam(x)+.078)],.009,6,'iron')
    with c.at(x,-.062,.132,rx=90): c.rev([(0,-.022),(.100,-.022),(.118,-.018),(.118,.018),(.100,.022),(0,.022)],0,0,0,24,None,'timber',col=(.95,.87,.78)); c.rev([(.117,-.0235),(.1300,-.0235),(.1315,-.020),(.1315,.020),(.1300,.0235),(.117,.0235)],0,0,0,24,None,'iron'); c.rev([(.036,-.040),(.040,-.034),(.040,.034),(.036,.040),(0,.040)],0,0,0,14,None,'timber',col=(.8,.72,.64)); [c.tex('timber',(.6,.5,.42)) or 0 for _ in ()]
    c.pipe([(x,-.112,.132),(x,.036,.132)],.013,7,'iron')
    xe=1.93; ze=beam(xe); c.hoop(.078,.076,0,.03) if 0 else None; c.board((xe-.03,-.052,ze-.062),(xe-.03,-.052,ze+.062),.045,.006,'iron',(0,-1,0),ch=.001); c.board((xe-.03,.052,ze-.062),(xe-.03,.052,ze+.062),.045,.006,'iron',(0,1,0),ch=.001); c.board((xe-.03,-.05,ze+.060),(xe-.03,.05,ze+.060),.045,.006,'iron',(0,0,1),ch=.001)
    c.pipe([(xe-.01,0,ze-.055),(xe+.012,0,ze-.085),(xe-.012,0,ze-.112),(xe-.030,0,ze-.085)],.008,5,'iron'); c.pipe([(xe-.008+math.cos(a)*.0,math.cos(a)*.046,ze-.150+math.sin(a)*.046) for a in [i/18*math.tau for i in range(19)]],.0085,5,'iron',(1.3,1.25,1.2),caps=False)
    # soil still on it
    R_=random.Random(8)
    for i in range(16): u,v=R_.uniform(.05,.9),R_.uniform(0,.16); p=mb(u,v,-.010); c.ball(p.x,p.y,p.z,R_.uniform(.012,.030),1,.55,.7,7,4,'soil',(.75,.68,.6),lump=.5,seed=i)
    out(id,[(c.done(),1)],size=1536,shelf=512,ao_dist=.25,ao=.7,view=(1.2,-1.4,.6))
if __name__=='__main__': run({'kingdom-farm-cart':cart,'kingdom-plough':plough})
