# The Greenhouse: plants built here with the shape kit (ours), plus one Poly Haven plant and one tree from The Road
import sys,os,math,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from h_common import *
import mathutils.geometry, mathutils
ME='garden'; V=Vector; UP=V((0,0,1))
def img(name,a):
    h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,alpha=False); px=np.ones((h,w,4),np.float32); px[...,:3]=np.clip(a,0,1); im.pixels.foreach_set(px.ravel()); im.pack(); return im
def mat(name,a,rough=.55,metal=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(name,a); nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; return m
def noise(h,w,cells,seed):
    r=np.random.default_rng(seed); g=r.random((cells+1,cells+1)); g[-1]=g[0]; g[:,-1]=g[:,0]; y=np.linspace(0,cells,h,endpoint=False); x=np.linspace(0,cells,w,endpoint=False); yi=y.astype(int); xi=x.astype(int); fy=(y-yi)[:,None]; fx=(x-xi)[None,:]
    a=g[yi][:,xi]; b=g[yi][:,xi+1]; c=g[yi+1][:,xi]; d=g[yi+1][:,xi+1]; return (a*(1-fx)+b*fx)*(1-fy)+(c*(1-fx)+d*fx)*fy
def speck(base,amt=.14,seed=1,cells=(5,24,90),n=256):
    v=sum(noise(n,n,c,seed+i)*(1/(i+1)) for i,c in enumerate(cells)); v=(v/v.max()-.6)*2; return np.array(base)[None,None,:]*(1+v[...,None]*amt)
def leafpic(c,vein=(.45,.62,.25),edge=None,veins=7,bands=False,tip=None,seed=3,vstr=.8):
    """u across (midrib at .5), v along from stalk to tip"""
    h,w=256,128; v,u=np.mgrid[0:h,0:w]; u=u/(w-1); v=v/(h-1); a=np.array(c)[None,None,:]*(1+(noise(h,w,6,seed)-.5)[...,None]*.35+(noise(h,w,30,seed+1)-.5)[...,None]*.15)
    d=np.abs(u-.5); mid=np.clip(1-d/.028,0,1)*(1-v*.6)
    if veins:
        ph=(v-d*.9)*veins; s=np.clip(1-np.abs(ph-np.round(ph))/.06,0,1)*np.clip(1-d*1.7,0,1); mid=np.maximum(mid,s*.55)
    if bands:
        ph=v*13+noise(h,w,7,seed+4)*1.6; b=np.clip((np.sin(ph*math.tau)-.1)*1.6,0,1)*(.5+noise(h,w,24,seed+5)); a=a+(np.array((.42,.55,.36))-a)*np.clip(b*.75,0,1)[...,None]
    a=a+(np.array(vein)-a)*(mid*vstr)[...,None]
    if edge: e=np.clip((d-.36)/.05,0,1)[...,None]; a=a*(1-e)+np.array(edge)*e
    if tip: t=np.clip((v-.72)/.28,0,1)[...,None]; a=a*(1-t)+np.array(tip)*t
    return a
def leaf(k,m,p,d,L,W,droop=.2,fold=.18,n=5,shape=None,nrm=None,twist=0,lean=0):
    """one leaf from p along d; droop bends the tip down, fold lifts the edges"""
    p=V(p); d=V(d).normalized(); side=d.cross(UP); side=(V((1,0,0)) if side.length<1e-4 else side).normalized(); up=side.cross(d).normalized()
    if nrm is not None: up=V(nrm); up=(up-d*up.dot(d)).normalized(); side=d.cross(up)
    if twist: q=Matrix.Rotation(twist,3,d); side=q@side; up=q@up
    shape=shape or (lambda t:math.sin(math.pi*min(t*.93+.02,1))**.8)
    rows=[]; q=p.copy(); dd=d.copy()
    for i in range(n+1):
        t=i/n
        if i: q=q+dd*(L/n); dd=(dd+V((0,0,-droop*2.2/n))).normalized()
        u=side.cross(dd).normalized(); wd=0 if i in(0,n) else W/2*shape(t)
        rows.append((q-side*wd+u*wd*fold*2, q.copy(), q+side*wd+u*wd*fold*2, t, wd))
    k.tex(m)
    for (a,b,c,t,w0),(e,f,g,s,w1) in zip(rows,rows[1:]):
        u0=.5-w0/W; u1=.5-w1/W; U0=.5+w0/W; U1=.5+w1/W
        for P,T in (([a,b,f,e],[(u0,t),(.5,t),(.5,s),(u1,s)]),([b,c,g,f],[(.5,t),(U0,t),(U1,s),(.5,s)])):
            Q=[];QT=[]
            for x,y in zip(P,T):
                if not Q or (x-Q[-1]).length>1e-6: Q.append(x); QT.append(y)
            if len(Q)>2 and (Q[0]-Q[-1]).length<1e-6: Q.pop(); QT.pop()
            if len(Q)>2: k.poly(Q,uv=QT,smooth=True)
    return rows[-1][1]
def stem(k,pts,r0,r1,col=(.16,.27,.07),seg=4,rough=.6):
    k.set(col,rough)
    for i,(a,b) in enumerate(zip(pts,pts[1:])): n=len(pts)-1; k.cyl(a,b,r0+(r1-r0)*i/n,r0+(r1-r0)*(i+1)/n,seg,caps=False)
def bez(a,b,c,n): a,b,c=V(a),V(b),V(c); return [a.lerp(b,i/n).lerp(b.lerp(c,i/n),i/n) for i in range(n+1)]
def pot(k,r,h,style='terra',seg=22,soil=True,foot=.72,y=0,x=0):
    """a round pot standing on z=0; returns the soil height"""
    k.tex(style); rb=r*foot
    if style=='terra': pr=[(0,0),(rb,0),(r*.93,h*.80),(r*1.05,h*.81),(r*1.07,h),(r*.93,h),(r*.89,h*.86)]
    else: pr=[(0,0),(rb*.92,0),(rb,h*.04),(r,h*.55),(r,h*.97),(r*.97,h),(r*.91,h),(r*.89,h*.87)]
    k.lathe(pr,x,y,0,seg,smooth=False if seg<10 else True)
    if soil: k.tex('soil'); k.lathe([(r*.9,h*.88),(r*.5,h*.91),(0,h*.92)],x,y,0,seg)
    return h*.9
def base_mats():
    mat('terra',speck((.62,.29,.16),.22,5),.85); mat('cream',speck((.78,.74,.66),.10,9,(3,60,120)),.35); mat('charcoal',speck((.10,.105,.11),.25,11,(4,50,110)),.55); mat('soil',speck((.10,.065,.04),.8,13,(16,40,90)),.98); mat('stone',speck((.56,.53,.48),.22,15,(6,40,100)),.8)
def done(id,k,view=(-.9,-1.5,.7),size=1024,ao=.55,dist=.09,extra=[]):
    o=k.build(); rk_materials(); o.data.update(); n=tris(o); print('TRIS',id,n)
    for q in [o]+extra: pass
    finish(id,[o]+extra,size=size,ao=ao,ao_dist=dist,view=view)

def snake_plant(id):
    r=random.Random(2); base_mats(); mat('s1',leafpic((.07,.17,.08),edge=(.66,.62,.22),veins=0,bands=True),.45); mat('s2',leafpic((.09,.22,.10),edge=(.70,.66,.28),veins=0,bands=True,seed=12),.45)
    k=K(id); z=pot(k,.15,.27,'charcoal')
    for i in range(17):
        a=i*2.4; rr=.012+.085*math.sqrt(i/17); L=(.66-.36*i/17)*r.uniform(.85,1.1); d=V((math.cos(a)*(.05+.22*i/17),math.sin(a)*(.05+.22*i/17),1))
        leaf(k,'s1' if i%3 else 's2',(math.cos(a)*rr,math.sin(a)*rr,z-.02),d,L,.075*r.uniform(.85,1.15),droop=r.uniform(-.02,.04),fold=.28,n=7,shape=lambda t:min(1,.55+t*1.4)*(1 if t<.55 else max(0,1-((t-.55)/.45)**1.7)),nrm=(-math.cos(a),-math.sin(a),.2),twist=r.uniform(-.7,.7))
    done(id,k)
def cutleaf(k,m,p,d,nrm,L,droop=.18,fold=.10):
    """a broad heart-shaped leaf with slits cut in from the edge; nrm is the way its face looks"""
    d=V(d).normalized(); n=V(nrm); n=(n-d*n.dot(d)).normalized(); side=d.cross(n)
    O=[(.16,-.12),(.36,-.08),(.49,.08),(.52,.22),(.13,.29),(.51,.36),(.49,.47),(.12,.48),(.44,.60),(.38,.70),(.10,.66),(.30,.80),(.17,.91)]
    M=[(0,0),(0,.25),(0,.5),(0,.75),(0,1)]; k.tex(m)
    for sg in (-1,1):
        P=[V((0,0,0))]+[V((x*sg,y,0)) for x,y in O]+[V((x,y,0)) for x,y in M[::-1][:-1]]
        for t in mathutils.geometry.tessellate_polygon([P]):
            Q=[P[i] for i in t]; k.poly([V(p)+side*(q.x*L*.95)+d*(q.y*L)+n*(L*(fold*abs(q.x)*2-droop*max(q.y,0)**2)) for q in Q],uv=[(.5+q.x*.9,max(q.y,0)) for q in Q],toward=V(p)+n*99,smooth=True)
def monstera(id):
    r=random.Random(5); base_mats(); mat('m1',leafpic((.03,.19,.05),(.30,.52,.18),veins=6),.5); mat('m2',leafpic((.07,.29,.07),(.40,.62,.22),veins=6,seed=8),.5)
    k=K(id); z=pot(k,.22,.38,'cream'); N=13
    for i in range(N):
        a=i*2.4+.4; f=i/N; rr=.34*(1-f*.7)*r.uniform(.9,1.15); h=z+.18+.55*f+r.uniform(-.03,.05)
        tip=V((math.cos(a)*rr,math.sin(a)*rr,h)); pts=bez((math.cos(a)*.04,math.sin(a)*.04,z),(math.cos(a)*rr*.3,math.sin(a)*rr*.3,h+.10),tip,5); stem(k,pts,.010,.0055)
        L=(.36-.10*f)*r.uniform(.9,1.12); out=V((math.cos(a),math.sin(a),0)); d=out+V((0,0,-.35+.7*f)); cutleaf(k,'m1' if i%3 else 'm2',tip,d,out*.35+V((0,0,1))+V((0,-.35,0)),L)
    done(id,k,view=(-.8,-1.5,1.0))
def fern(id):
    r=random.Random(9); base_mats(); mat('f1',leafpic((.13,.38,.08),(.40,.62,.18),veins=16,vstr=.6),.6); mat('f2',leafpic((.20,.48,.10),(.48,.70,.22),veins=16,vstr=.6,seed=21),.6)
    k=K(id); z=pot(k,.16,.24,'terra')
    saw=lambda t:(.18+.82*math.sin(math.pi*min(t*.9+.06,1))**.7)*(1 if int(round(t*16))%2 else .38)
    N=34
    for i in range(N):
        a=i*2.4; f=i/N; d=V((math.cos(a),math.sin(a),.45+1.7*f+r.uniform(-.15,.25))); L=(.50-.14*f)*r.uniform(.85,1.12)
        leaf(k,'f1' if i%3 else 'f2',(math.cos(a)*.05,math.sin(a)*.05,z),d,L,.115,droop=.62-.3*f,fold=.12,n=16,shape=saw)
    done(id,k,view=(-.9,-1.5,.85),dist=.07)
def fiddle_tree(id):
    r=random.Random(14); base_mats(); mat('b1',leafpic((.04,.20,.04),(.42,.58,.20),veins=6),.5); mat('b2',leafpic((.09,.31,.06),(.50,.66,.26),veins=6,seed=31),.5)
    k=K(id); z=pot(k,.23,.44,'charcoal')
    trunk=bez((0,0,z-.03),(.07,.02,.95),(-.01,-.01,1.62),8); stem(k,trunk,.022,.009,(.20,.13,.08),6,.9)
    N=52
    for i in range(N):
        f=i/N; j=.28+.72*f; x=j*8; q=int(min(x,7)); p=trunk[q].lerp(trunk[q+1],x-q); a=i*2.4; el=-.10+1.25*f**2+r.uniform(-.12,.18)
        out=V((math.cos(a),math.sin(a),0)); o=V((out.x*math.cos(el),out.y*math.cos(el),math.sin(el))); s=p+o*(.08+.09*math.sin(math.pi*min(f+.15,1)))*r.uniform(.7,1.4); stem(k,[p,s],.006,.003,(.17,.22,.07),3)
        L=r.uniform(.23,.30)*(1-.22*f)
        leaf(k,'b1' if i%4 else 'b2',s,o,L,L*.76,droop=.16,fold=.10,n=5,shape=lambda t:math.sin(math.pi*min(t*.94+.02,1))**.6*(.55+.55*t),nrm=out*.8+V((0,-.3,.8)),twist=r.uniform(-.3,.3))
    done(id,k,dist=.1)
def olive_tree(id):
    r=random.Random(23); base_mats(); mat('o1',leafpic((.21,.31,.18),(.55,.62,.42),veins=0),.6); mat('o2',leafpic((.33,.43,.29),(.62,.70,.50),veins=0,seed=41),.65); mat('wood',speck((.27,.20,.14),.6,7,(8,30,90)),.95)
    k=K(id); z=pot(k,.26,.46,'stone')
    def limb(pts,a,b,seg):
        k.tex('wood')
        for i,(p,q) in enumerate(zip(pts,pts[1:])): n=len(pts)-1; k.cyl(p,q,a+(b-a)*i/n,a+(b-a)*(i+1)/n,seg,caps=False)
    T=bez((0,0,z-.03),(-.07,.03,.75),(.03,0,1.02),5); limb(T,.033,.022,7); C=V((0,0,1.42))
    for i in range(7):
        a=i*2.4; end=C+V((math.cos(a)*.33,math.sin(a)*.33,r.uniform(-.14,.30)))
        if i==6: end=C+V((0,0,.36))
        B=bez(T[-1],T[-1]+V((math.cos(a)*.08,math.sin(a)*.08,.25)),end,4); limb(B,.016,.004,4)
        for j in range(3):
            m=B[2+j%2]; e=m+V((r.uniform(-.24,.24),r.uniform(-.24,.24),r.uniform(-.05,.22))); limb([m,e],.006,.002,3); B2=[m,e]
            for s in range(15):
                p=B2[0].lerp(B2[1],.25+.75*r.random()); d=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.4,1)))
                leaf(k,'o1' if r.random()<.6 else 'o2',p,d,r.uniform(.11,.14),.040,droop=.08,fold=.1,n=2,shape=lambda t:1,twist=r.uniform(-1.5,1.5))
        for s in range(6): leaf(k,'o2',B[-1]+V((0,0,-.03*r.random())),V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.2,1))),.12,.038,n=2,shape=lambda t:1,twist=r.uniform(-1.5,1.5))
    done(id,k,dist=.1,ao=.45,view=(-.9,-1.5,.55))
def cacti(id):
    r=random.Random(31); base_mats(); mat('cac',speck((.17,.36,.17),.3,17,(5,20,80)),.65); mat('cac2',speck((.27,.43,.27),.25,19,(5,20,80)),.65); mat('pebble',speck((.66,.55,.40),.55,29,(30,60,100)),.9)
    k=K(id); R=.19; k.tex('terra'); k.lathe([(0,0),(R*.8,0),(R,.085),(R*1.03,.09),(R*1.02,.105),(R*.93,.105),(R*.9,.085)],seg=26); k.tex('pebble'); k.lathe([(R*.92,.086),(R*.5,.095),(0,.098)],seg=26)
    def body(x,y,z,prof,ribs,m,deep,areole=True,axis=None):
        seg=ribs*2
        def P(i,rr,h): a=i/seg*math.tau; q=rr*(1 if i%2==0 else 1-deep); return V((x+math.cos(a)*q,y+math.sin(a)*q,z+h))
        k.tex(m)
        for (r0,h0),(r1,h1) in zip(prof,prof[1:]):
            for i in range(seg):
                Q=[P(i,r0,h0),P(i+1,r0,h0),P(i+1,r1,h1),P(i,r1,h1)]; uv=[(i/seg,h0*4),((i+1)/seg,h0*4),((i+1)/seg,h1*4),(i/seg,h1*4)]
                if r1<1e-6: Q=Q[:3]; uv=uv[:3]
                k.poly(Q,uv=uv,away=(x,y,z+(h0+h1)/2),smooth=False)
        if areole:
            k.set((.92,.86,.66),.9)
            for r0,h0 in prof[1:-1]:
                for i in range(0,seg,2):
                    p=P(i,r0,h0); o=V((p.x-x,p.y-y,0)).normalized(); t=o.cross(UP); c=p+o*.0015
                    k.poly([c-t*.0035,c-UP*.0035,c+t*.0035,c+UP*.0045],away=(x,y,p.z),smooth=False)
    body(-.035,.02,.085,[(.038,0),(.046,.05),(.046,.11),(.046,.17),(.042,.215),(.028,.245),(0,.256)],8,'cac',.22)
    body(.075,-.035,.085,[(.040,0),(.056,.022),(.058,.048),(.047,.072),(.024,.086),(0,.088)],11,'cac2',.14)
    body(-.075,-.085,.085,[(.022,0),(.031,.02),(.029,.045),(.014,.06),(0,.062)],9,'cac',.14)
    # little arm on the tall one, and its flower
    body(.028,.02,.19,[(.018,0),(.022,.02),(.021,.05),(.012,.068),(0,.072)],7,'cac',.2)
    stem(k,[(-.01,.02,.195),(.03,.02,.19)],.014,.018,(.12,.28,.12),7)
    mat('bloom',leafpic((.93,.30,.45),(1,.72,.45),veins=0),.5)
    for i in range(9): a=i/9*math.tau; leaf(k,'bloom',(.075,-.035,.17),(math.cos(a),math.sin(a),.7),.032,.016,droop=.12,n=3)
    for i in range(16):
        a=r.uniform(0,math.tau); q=r.uniform(.08,.15); k.tex('pebble'); c=V((math.cos(a)*q,math.sin(a)*q,.094)); s=r.uniform(.008,.016); k.lathe([(s,-.002),(s*.7,s*.55),(0,s*.75)],c.x,c.y,c.z,6)
    done(id,k,view=(-.6,-1.5,.85),dist=.04)
def succulents(id):
    r=random.Random(37); base_mats(); mat('e1',leafpic((.34,.55,.48),(.55,.72,.62),veins=0,tip=(.80,.34,.40)),.55); mat('e2',leafpic((.45,.58,.34),(.62,.72,.45),veins=0,tip=(.78,.42,.25),seed=51),.55); mat('e3',leafpic((.28,.38,.45),(.50,.60,.66),veins=0,tip=(.55,.36,.55),seed=52),.55)
    k=K(id); z=pot(k,.135,.085,'cream',foot=.82)
    def rose(x,y,R,m,h=0):
        for ring,(n,el,s) in enumerate(((10,.18,1.0),(8,.55,.82),(6,.95,.6),(3,1.3,.38))):
            for i in range(n):
                a=i/n*math.tau+ring*.4; d=V((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)))
                leaf(k,m,(x,y,z+h+ring*.004),d,R*s,R*s*.62,droop=-.10,fold=.35,n=3,shape=lambda t:math.sin(math.pi*min(t*.9+.05,1))**.7*(.6+.5*t))
    rose(-.025,-.025,.078,'e1',.008); rose(.068,.035,.056,'e2'); rose(-.055,.062,.050,'e3'); rose(.045,-.075,.040,'e3')
    done(id,k,view=(-.5,-1.3,1.1),dist=.025,size=1024)
def poinsettia(id):
    r=random.Random(43); base_mats(); mat('pg',leafpic((.04,.19,.06),(.30,.46,.18),veins=6),.55); mat('pr',leafpic((.74,.03,.03),(.93,.22,.16),veins=6,seed=61),.55); mat('foil',speck((.62,.46,.16),.18,33,(6,14,40)),.35,.7)
    k=K(id); z=pot(k,.11,.17,'foil')
    point=lambda t:math.sin(math.pi*min(t*.92+.04,1))**.9*(1.12 if int(round(t*5))==2 else 1)
    for i in range(9):
        a=i*2.4; h=z+.07+.14*r.random(); q=.02+.10*math.sqrt(i/9); c=V((math.cos(a)*q,math.sin(a)*q,h)) if i else V((0,0,z+.26))
        stem(k,bez((c.x*.2,c.y*.2,z),(c.x*.6,c.y*.6,h),c,3),.006,.0035)
        for j in range(3): b=j*2.1+a; leaf(k,'pg',c-V((0,0,.045)),(math.cos(b),math.sin(b),.05),.13,.078,droop=.22,fold=.14,n=5,shape=point)
        if i<7:
            for j in range(7): b=j/7*math.tau+i; s=1 if j%2 else .72; leaf(k,'pr',c+V((0,0,.004*(j%2))),(math.cos(b),math.sin(b),.18+(j%2==0)*.3),.098*s,.047*s,droop=.16,fold=.14,n=5,shape=point)
            k.set((.85,.66,.05),.5)
            for j in range(5): b=j*1.3; p=c+V((math.cos(b)*.010,math.sin(b)*.010,.012)); k.lathe([(0,-.005),(.006,0),(0,.006)],p.x,p.y,p.z,6)
    done(id,k,view=(-.7,-1.4,1.0),dist=.04)
def planter_box(id):
    r=random.Random(53); base_mats(); mat('g1',leafpic((.08,.27,.08),(.35,.55,.2),veins=0),.6); mat('g2',leafpic((.22,.45,.10),(.55,.72,.25),veins=0,seed=71),.6); mat('broad',leafpic((.05,.22,.09),(.35,.55,.25),veins=5,seed=72),.4); mat('lime',leafpic((.45,.58,.10),(.75,.80,.35),veins=5,seed=73),.45); mat('oakw',speck((.50,.33,.18),.3,75,(3,9,70)),.6)
    k=K(id); L,D,H=1.20,.34,.42
    k.tex('charcoal'); k.box(0,0,0,L-.05,D-.05,.05)
    n=9
    for i in range(n):
        x=-L/2+(i+.5)*L/n; k.tex('oakw'); k.box(x,-D/2+.012,.04,L/n-.008,.024,H-.06,0); k.box(x,D/2-.012,.04,L/n-.008,.024,H-.06,0)
    for s in (-1,1): k.tex('oakw'); k.box(s*(L/2-.012),0,.04,.024,D-.05,H-.06,0)
    k.tex('charcoal')
    for s in (-1,1): k.box(0,s*(D/2-.008),H-.025,L+.02,.04,.035,.006); k.box(s*(L/2-.008),0,H-.025,.04,D-.03,.035,.006)
    k.tex('soil'); k.poly([(-L/2,-D/2+.02,H-.04),(L/2,-D/2+.02,H-.04),(L/2,D/2-.02,H-.04),(-L/2,D/2-.02,H-.04)],toward=(0,0,9))
    z=H-.04
    for x in (-.40,.02,.42):                              # tall grassy clumps
        for i in range(20):
            a=r.uniform(0,math.tau); d=V((math.cos(a)*r.uniform(.05,.45),math.sin(a)*r.uniform(.05,.3),1)); leaf(k,'g1' if i%3 else 'g2',(x+r.uniform(-.05,.05),r.uniform(-.04,.04),z),d,r.uniform(.28,.52),.022,droop=r.uniform(.05,.38),fold=.2,n=3,shape=lambda t:1 if t<.5 else max(.15,1-(t-.5)*1.7))
    for x in (-.19,.22):                                  # broad rosettes between them
        for i in range(15):
            a=i*2.4; el=.25+.9*i/15; leaf(k,'broad',(x,0,z),(math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)),.21-.004*i,.095,droop=.25,fold=.18,n=4)
    for i in range(24):                                   # trailing lime leaves over the edge
        x=-.55+1.1*i/23+r.uniform(-.02,.02); s=-1 if i%3 else 1; p=V((x,s*(D/2-.05),z+.02)); e=V((x+r.uniform(-.04,.04),s*(D/2+.035),H-.02-r.uniform(.0,.14))); pts=bez(p,(x,s*(D/2+.05),H+.07),e,3); stem(k,[pts[0],pts[1],pts[3]],.0025,.0015,(.2,.3,.06),3)
        for j,q in enumerate(pts[1:]): leaf(k,'lime',q,((-1)**j*.8,s*.6,-.2),.058,.046,droop=.2,n=3)
    done(id,k,view=(-.7,-1.5,.8),dist=.08)
def terracotta(id):
    base_mats(); k=K(id); R,H=.14,.25
    k.tex('terra'); k.lathe([(0,.022),(R*.66,.022),(R*.93,H*.79+.022),(R*1.06,H*.80+.022),(R*1.09,H+.022),(R*1.06,H+.028),(R*.95,H+.028),(R*.91,H+.02),(R*.63,.045),(0,.045)],seg=32)
    k.lathe([(0,0),(R*.80,0),(R*.93,.028),(R*.86,.030),(R*.78,.012),(0,.012)],seg=32)
    done(id,k,view=(-.6,-1.5,.95),size=512,dist=.06)
def watering_can(id):
    base_mats(); mat('zinc',speck((.50,.53,.54),.22,81,(6,14,50)),.42,.85); mat('brass',speck((.78,.58,.22),.15,83),.35,1)
    k=K(id); k.tex('zinc'); k.lathe([(0,0),(.105,0),(.108,.01),(.104,.02),(.104,.20),(.109,.21),(.104,.22),(.097,.215),(.092,.20),(0,.19)],seg=30)
    k.lathe([(.104,.10),(.108,.108),(.104,.116)],seg=30)
    def pipe(pts,a,b,seg=10):
        k.tex('zinc'); n=len(pts)-1
        for i,(p,q) in enumerate(zip(pts,pts[1:])): k.cyl(p,q,a+(b-a)*i/n,a+(b-a)*(i+1)/n,seg,caps=False)
    pipe([(.09,0,.045),(.17,0,.11),(.265,0,.215),(.315,0,.265)],.028,.011)
    pipe(bez((-.095,0,.20),(-.02,0,.38),(.085,0,.20),10),.0095,.0095,8)
    pipe(bez((-.098,0,.185),(-.215,0,.14),(-.10,0,.045),8),.0095,.0095,8)
    pipe([(.10,0,.19),(.235,0,.185)],.005,.005,6)
    d=V((.05,0,.05)).normalized(); c=V((.315,0,.265)); k.tex('brass'); k.cyl(c-d*.005,c+d*.035,.012,.042,18,caps=False); k.cyl(c+d*.035,c+d*.043,.044,.040,18)
    done(id,k,view=(-.35,-1.5,.65),size=512,dist=.05)
def potted(id):
    f='games/corner-cafe/models/potted_plant_04'; files=ls(f+'/'); [pull(p) for p in files]; obs=load(SRC+next(p for p in files if p.endswith('.gltf'))); print('TRIS',id,sum(tris(o) for o in obs))
    finish(id,obs,size=1024,shelf=384,tris_max=2500,normal=True,view=(-.8,-1.5,.75),ao_dist=.05,ao=.45)
L={'snake-plant':snake_plant,'monstera':monstera,'fern':fern,'fiddle-leaf-tree':fiddle_tree,'olive-tree':olive_tree,'cactus-bowl':cacti,'succulent-bowl':succulents,'poinsettia':poinsettia,'planter-box':planter_box,'terracotta-pot':terracotta,'watering-can':watering_can,'little-potted-plant':potted}
only=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(L)
for id in only: reset(); L[id](id)
