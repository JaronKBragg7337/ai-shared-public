# castle aisle, batch 6: the treasury's silver, the wheat, and the things the game builds in code (raw files from g6.sh)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kp import *; from c2_furniture import iron_chest; import bmesh; from mathutils import Quaternion,Euler; from mathutils.bvhtree import BVHTree
RAW=TMP+'/raw/'; SIL=(.93,.92,.88); CR,CT=.0155,.0026
def coin(c,x,y,z,rx=0,ry=0,rz=0,seg=12,side=True):
    """one silver penny, its cross or its star up"""
    M=Matrix.Translation((x,y,z))@Euler((rx,ry,rz)).to_matrix().to_4x4(); f=c.R.random()<.5; t=c.R.uniform(.8,1.12); P=lambda r,a,h:M@Vector((math.cos(a)*r,math.sin(a)*r,h)); A=[i/seg*math.tau for i in range(seg)]
    for h,s in (((CT/2),1),(-CT/2,-1)):
        if s<0 and side is not True: continue
        c.tex('coin',tuple(v*t for v in SIL)); c.poly([P(CR,a,h) for a in A[::s]],uv=[((.25 if f==(s>0) else .75)+.235*math.cos(a),.5+.47*math.sin(a)) for a in A[::s]])
    c.tex('pewter',tuple(v*t*.8 for v in SIL)); [c.poly([P(CR,a,-CT/2),P(CR,b,-CT/2),P(CR,b,CT/2),P(CR,a,CT/2)]) for a,b in zip(A,A[1:]+A[:1])]
def stack(c,x,y,z,n=10,seg=11):
    for k in range(n): coin(c,x+c.R.uniform(-.0011,.0011),y+c.R.uniform(-.0011,.0011),z+CT*(k+.5),0,0,c.R.random()*6,seg,side='top' if k<n-1 else 'top')
def moneybag(c,x,y,s=1,rz=0,seed=1):
    with c.at(x,y,0,rz=rz):
        h,r=.30*s,.105*s
        def f(a,t): k=max(0,1-abs(t-.74)/.24); return (1+.05*NZ.noise(Vector((math.cos(a)*1.4+seed,math.sin(a)*1.4,t*3)))+.10*k*math.sin(a*8+seed)+.045*k*math.sin(a*15+seed*2)+.03*NZ.noise(Vector((math.cos(a)*5,math.sin(a)*5,t*6+seed))),0)
        c.rev([(0,0),(r*.8,0),(r*1.02,h*.06),(r*1.1,h*.2),(r*1.04,h*.36),(r*.86,h*.52),(r*.56,h*.65),(r*.30,h*.74),(r*.27,h*.77),(r*.36,h*.81),(r*.52,h*.90),(r*.56,h),(r*.44,h*.97),(r*.22,h*.80),(0,h*.78)],0,0,0,30,f,'leather',col=(1.25,1.1,.92))
        for k in range(2): c.pipe([(math.cos(a)*r*.31,math.sin(a)*r*.31,h*(.75+.022*k)) for a in [i/14*math.tau for i in range(15)]],.0042*s,5,'rope',(.45,.33,.17),caps=False)
        for sg in (1,-1): c.pipe([(sg*.01,-r*.30,h*.76),(sg*.03,-r*.55,h*.70),(sg*.045,-r*.86,h*.52),(sg*.05,-r*1.05,h*.36)],.0038*s,5,'rope',(.45,.33,.17))
def silver_chest(id):
    c=C('coins',61); w,d,h=.90,.46,.46; iron_chest(c,w,d,h,shut=False)
    # the lid thrown back against its hinges
    with c.at(0,d/2+.012,h+.006,rx=-104):
        with c.at(0,-d/2-.012,0):
            c.planks(0,0,0,w+.024,d+.024,.052,3,'dwood','x',ch=.007,gap=.002)
            for k in (-.62,.62): x=k*w/2; c.strap((x,-d/2-.012,.053),(x,d/2+.012,.053),.045,(0,0,1),nails=4,r=.006); c.strap((x,-d/2,-.001),(x,d/2,-.001),.030,(0,0,-1),nails=4,r=.005)
            c.board((0,-d/2-.014,.045),(0,-d/2-.0135,-.055),.034,.006,'iron',(0,-1,0),ch=.002)
    hw,hd=w/2-.032,d/2-.032; bump=lambda x,y:.5*math.sin(x*9+1.3)*math.cos(y*12+2.6)+.35*math.sin(x*21+y*17+1.3); H=lambda x,y:h-.135+.115*max(1-(x/hw)**2,0)*max(1-(y/hd)**2,0)+.016*bump(x,y)
    c.grid(lambda u,v:((u*2-1)*hw,(v*2-1)*hd,H((u*2-1)*hw,(v*2-1)*hd)),22,12,'pile',(1,1,1),size=(hw*2,hd*2)); R=c.R
    for i in range(120): x,y=R.uniform(-1,1)*(hw-.02),R.uniform(-1,1)*(hd-.02); coin(c,x,y,H(x,y)+.004+R.random()*.005,R.uniform(-.55,.55),R.uniform(-.55,.55),R.random()*6,10,side='top')
    for x,y,n in ((-.33,-.36,10),(-.285,-.375,10),(-.31,-.325,8),(-.24,-.35,6),(-.262,-.41,3)): stack(c,x,y,0,n)
    for i in range(16): a=R.random()*6.3; q=R.random()**.6*.15; coin(c,-.14+math.cos(a)*q*1.3,-.36+math.sin(a)*q*.6,CT/2+.0004*i%.002,0,0,R.random()*6,10,side='top')
    moneybag(c,.25,-.37,1.0,rz=-15,seed=2); moneybag(c,.44,-.40,.86,rz=25,seed=5)
    finish(id,c.done(),size=1024,shelf=512,ao_dist=.2,view=(-.75,-1.4,.95))
def counting_table(id):
    c=C('count',63); l,d,h=1.25,.78,.78; table(c,l,d,h); X,Y=l/2+.004,d/2+.004; sq=.125; R=c.R
    def cl(u,v): x=(u-.5)*(l+.44); y=(v-.5)*(d+.44); ax=max(0,abs(x)-X); ay=max(0,abs(y)-Y); sx=1 if x>0 else -1; sy=1 if y>0 else -1; q=max(ax,ay); fo=.012*math.sin((y if ax>ay else x)*16)*min(1,q/.12); return (sx*min(abs(x),X)+(sx*(.004+.03*ax+fo) if ax>0 else 0),sy*min(abs(y),Y)+(sy*(.004+.03*ay+fo) if ay>0 else 0),h+.0035-q)
    c.tex('chequer'); n,m=34,24; W,D=l+.44,d+.44
    for i in range(n):
        for j in range(m):
            q=[(i/n,j/m),((i+1)/n,j/m),((i+1)/n,(j+1)/m),(i/n,(j+1)/m)]; c.poly([cl(*a) for a in q],uv=[((a[0]-.5)*W+.4625,(a[1]-.5)*D+.3025) for a in q],smooth=True)
    z=h+.004; done_=0
    for r in range(4):
        for k in range(6):
            if (r,k) in ((3,5),(3,4),(3,3),(2,5)): continue
            stack(c,-.40+k*sq+R.uniform(-.012,.012),-.24+r*sq+R.uniform(-.012,.012),z,10 if R.random()<.8 else R.randint(4,8),9)
    for i in range(14): a=R.random()*6.3; q=R.random()**.5*.10; coin(c,.40+math.cos(a)*q,-.16+math.sin(a)*q*.9,z+CT/2+.0004*(i%4),0,0,R.random()*6,10,side='top')
    c.grid(lambda u,v:(.33+(u-.5)*.21+(v-.5)*.05,.20+(v-.5)*.27-(u-.5)*.05,z+.001+.022*max(0,v-.80)**1.2*5+.010*max(0,.12-v)*5),6,12,'writing',(1,1,1),size=(1,1)); c.pipe([(-.10,.30,z+.006),(.12,.33,z+.006)],.006,5,'timber',(1.2,1.0,.8))      # the reckoning, and a tally stick
    for i in range(8): c.board((-.06+i*.018,.302+i*.0025,z+.0125),(-.0585+i*.018,.302+i*.0025,z+.0125),.012,.002,'soot',tint=(.03,.02,.01),ch=.0002)
    finish(id,c.done(),size=1024,shelf=512,ao_dist=.25,view=(-.75,-1.4,.95))
def wheat(ripe):
    def f(id):
        c=C('wheat',65+ripe); R=c.R; S=1.0; H=1.12 if ripe else .80; top=lambda x,y:.11+.012*NZ.noise(Vector((x*5,y*5,2)))+.008*math.sin(x*math.tau/.166)
        c.grid(lambda u,v:((u-.5)*S,(v-.5)*S,top((u-.5)*S,(v-.5)*S)),16,12,'soil',(.95,.82,.66),size=(S,S))
        for a,b in (((-.5,-.5),(.5,-.5)),((.5,-.5),(.5,.5)),((.5,.5),(-.5,.5)),((-.5,.5),(-.5,-.5))):
            def g(u,v): x=a[0]+(b[0]-a[0])*u; y=a[1]+(b[1]-a[1])*u; k=1-.03*(1-v)-.008*NZ.noise(Vector((x*9,y*9,v*4))); return (x*k,y*k,top(x,y)*v)
            c.grid(g,14,3,'soil',lambda u,v:(.62+.33*v,.50+.32*v,.40+.26*v),size=(S,.12))
        n=0
        for r in range(6):
            for k in range(24):
                x=-.45+r*.18+R.uniform(-.028,.028); y=-.47+k*.0405+R.uniform(-.014,.014); h=H*R.uniform(.88,1.05); a=R.random()*6.3; le=R.uniform(.02,.075); z=top(x,y)-.01; s=R.uniform(.82,1.14); g_=R.random()
                st=(.66*s,.47*s,.17*s) if ripe else (.17*s,.30*s,.065*s); er=(.76*s,.52*s,.17*s) if ripe else (.30*s,.42*s,.13*s); lf=(.60*s,.44*s,.17*s) if ripe else (.10*s,.24*s,.045*s)
                P=[Vector((x,y,z)),Vector((x+math.cos(a)*le*.3,y+math.sin(a)*le*.3,z+h*.55)),Vector((x+math.cos(a)*le,y+math.sin(a)*le,z+h))]; c.pipe(P,[.0026,.0023,.0017],3,'plain',st,caps=False)
                d=(P[2]-P[1]).normalized(); hang=(.9 if ripe else .18)*R.uniform(.4,1.1); d2=(d+Vector((math.cos(a),math.sin(a),-.5))*hang).normalized(); L=R.uniform(.075,.10) if ripe else R.uniform(.06,.08); e0,e1,e2=P[2],P[2]+(d+d2).normalized()*L*.45,P[2]+(d+d2).normalized()*L*.45+d2*L*.55
                c.pipe([e0,e0.lerp(e1,.55),e1.lerp(e2,.35),e2],[.0022,.0064,.0058,.0012],4,'grain',er,caps=False)
                for q in range(2):       # long narrow leaves
                    b=a+R.uniform(1.2,5); t=R.uniform(.25,.75); p=P[0].lerp(P[2],t); w=R.uniform(.0045,.0065); ln=R.uniform(.16,.28); o=Vector((math.cos(b),math.sin(b),0)); sd=Vector((-o.y,o.x,0))*w; A=p+o*ln*.45+Vector((0,0,ln*(.30 if not ripe else .12))); B=p+o*ln*(.9 if not ripe else .7)+Vector((0,0,-ln*(.05 if not ripe else .45))); c.tex('plain',lf); c.poly([p-sd*.6,p+sd*.6,A+sd,A-sd],smooth=True); c.poly([A-sd,A+sd,B],smooth=True)
                n+=1
        finish(id,c.done(),size=1024,shelf=320,ao_dist=.25,view=(-.8,-1.5,.55))
    return f
if __name__=='__main__': run({'kingdom-coin-heap':silver_chest,'kingdom-counting-table':counting_table,'kingdom-wheat-patch':wheat(1),'kingdom-green-wheat':wheat(0)})
