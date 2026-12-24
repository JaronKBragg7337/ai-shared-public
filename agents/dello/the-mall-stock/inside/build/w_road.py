import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from w_common import *
def road(pre):
    obs=[o for o in load(RD) if o.name==pre or o.name.startswith(pre+'_')]; turn(obs,-90); rk_materials(); return obs
def chair(id): finish(id,road('chair'),size=1024,view=(-1,-1.4,.6))
def carton(id): finish(id,road('carton'),size=512,view=(-1.1,-1.4,.6))
def pallet(id):
    obs=road('pallet'); k=K('boards'); n=0
    for layer in range(4):
        z=.108+layer*.047
        for y in (-.42,0,.42): k.tex('roughwood',(.9,.75,.6)); k.box(0,y,z,1.16,.03,.019)
        for i in range(6):
            x=-.49+i*.196; j=(i*7+layer*3)%5; k.tex('oak',(1.55+j*.07,1.45+j*.06,1.32+j*.05)); k.box(x,(j-2)*.012,z+.019,.18,1.18+((i+layer)%3)*.02,.028,.003)
    obs.append(k.build()); rk_materials(); finish(id,obs,size=1024,view=(-1.1,-1.35,.75))
def cart(id): finish(id,road('cart'),size=512,view=(-1.3,-1.2,.7))
def saw(id):
    obs=road('chainsaw'); k=K('teeth')
    # chain teeth along the bar, a filler cap and a starter cover
    k.set((.30,.30,.31),.35,1)
    top=[(.14+i*.034,.05-i*.00095) for i in range(17)]
    for x,z in top:
        for s in (1,-1): k.box(x,0,z*s-(.008 if s<0 else 0),.020,.016,.008,.002)
    k.cyl((.79,-.008,0),(.79,.008,0),.012,seg=8)
    k.set((.05,.05,.055),.5); k.cyl((-.05,-.10,0),(-.05,-.128,0),.075,seg=20); k.set((.62,.62,.64),.3,1); k.cyl((-.05,-.128,0),(-.05,-.14,0),.022,seg=10); k.set((.05,.05,.055),.5); k.cyl((-.10,0,.12),(-.10,0,.14),.028,seg=12); k.box(.10,0,.12,.03,.24,.02,.006)
    t=k.build(); turn([t],-90); rk_materials(); finish(id,obs+[t],size=512,view=(-1.4,-.7,.7))
def hardhat(id):
    k=K('hat'); c=(.92,.62,.02); k.set(c,.28); fx,fy=.112,.135
    def el(prof,seg=32):
        for (r0,z0),(r1,z1) in zip(prof,prof[1:]):
            for i in range(seg):
                a0,a1=i/seg*math.tau,(i+1)/seg*math.tau; Q=lambda r,a,z:(r*fx*math.cos(a),r*fy*math.sin(a),z); p=[Q(r0,a0,z0),Q(r0,a1,z0),Q(r1,a1,z1),Q(r1,a0,z1)]; p=p[:3] if r1<1e-5 else p; k.poly(p,away=(0,0,-.02),smooth=True)
    el([(1.0,0),(1.0,.035),(.95,.075),(.80,.115),(.52,.142),(.22,.150),(0,.151)]); el([(1.16,-.008),(1.17,.0),(1.0,.008)])
    k.set((.55,.36,.02),.45); el([(1.16,-.008),(1.0,-.004),(.98,.02)])
    k.set(c,.28); n=12; arc=[(fx*.95*math.cos(math.pi+math.pi*i/n),-fy*.92+.075*math.sin(math.pi+math.pi*i/n),.0) for i in range(n+1)]; k.poly(arc,toward=(0,0,9)); k.poly([(x,y,-.008) for x,y,z in arc],toward=(0,0,-9)); [k.poly([(a[0],a[1],-.008),(b[0],b[1],-.008),b,a],away=(0,-fy*.9,-.004)) for a,b in zip(arc,arc[1:])]
    for o_ in (-.028,.028): k.beam((o_,-fy*.70,.112),(o_,fy*.70,.112),.012,.062)
    k.beam((0,-fy*.62,.142),(0,fy*.62,.142),.022,.020)
    for s in (-1,1): k.set((.05,.05,.05),.5); k.box(s*(fx-.001),0,.022,.008,.04,.026)
    o=k.build(); rk_materials(); finish(id,[o],size=512,ao_dist=.1,view=(-.9,-1.4,.55))
def logr(id):
    import random; R=random.Random(4); k=K('log'); seg=28; rad=[.23*(1+R.uniform(-.05,.06)) for i in range(seg)]; rad.append(rad[0])
    L=1.0; P=lambda y,i,s=1: (rad[i]*s*math.cos(i/seg*math.tau),y,.235+rad[i]*s*math.sin(i/seg*math.tau))
    k.tex('bark',(1.25,1.1,.95))
    for i in range(seg):
        u0,u1=i/seg*1.45/1.1,(i+1)/seg*1.45/1.1; k.poly([P(-L/2,i),P(-L/2,i+1),P(L/2,i+1),P(L/2,i)],uv=[(u0,0),(u1,0),(u1,L/1.1),(u0,L/1.1)],away=(0,0,.235),smooth=True)
    for s in (-1,1):
        y=s*L/2
        # bark ring, then the sawn face
        k.tex('bark',(.8,.6,.45))
        for i in range(seg): k.poly([P(y,i),P(y,i+1),P(y+s*.001,i+1,.91),P(y+s*.001,i,.91)],toward=(0,s*9,.2))
        k.tex('logend',(1.05,.9,.7)); pts=[P(y+s*.001,i,.91) for i in range(seg)]; k.poly(pts,uv=[(.5+.49*math.cos(i/seg*math.tau),.5+.49*math.sin(i/seg*math.tau)) for i in range(seg)],toward=(0,s*9,.2))
    o=k.build(); rk_materials(); finish(id,[o],size=1024,view=(-1.2,-1.2,.65))
run({'white-oak-chair':chair,'road-carton':carton,'road-pallet':pallet,'road-hand-cart':cart,'road-chainsaw':saw,'road-hard-hat':hardhat,'road-log-round':logr})
