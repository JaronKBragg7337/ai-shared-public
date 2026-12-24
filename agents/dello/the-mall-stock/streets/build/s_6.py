import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; import random
from s_4 import mats
# ---- vehicles: a lofted car body (stations along the car, one cross-section each), front to -Y
def pch(xs,ys):
    xs=np.array(xs,float); ys=np.array(ys,float); d=np.diff(ys)/np.diff(xs); m=np.zeros(len(xs)); m[0],m[-1]=d[0],d[-1]
    for i in range(1,len(xs)-1): m[i]=0 if d[i-1]*d[i]<=0 else 2*d[i-1]*d[i]/(d[i-1]+d[i])
    def f(x):
        i=min(len(xs)-2,max(0,int(np.searchsorted(xs,x)-1))); h=xs[i+1]-xs[i]; t=min(1,max(0,(x-xs[i])/h)); return float((2*t**3-3*t*t+1)*ys[i]+(t**3-2*t*t+t)*h*m[i]+(-2*t**3+3*t*t)*ys[i+1]+(t**3-t*t)*h*m[i+1])
    return f
class Car:
    def __init__(s,L,W,zs,belt,width,cow,hd0,hd1,rb,zr,gwb,gwt,crown=.03):
        """belt/width: [(s,value)]; windshield foot cow -> top hd0; back window top hd1 -> foot rb; zr roof height keys"""
        s.L,s.W=L,W; s.zs=pch(*zip(*zs)); s.b=pch(*zip(*belt)); s.w=pch(*zip(*width)); s.cow,s.h0,s.h1,s.rb=cow,hd0,hd1,rb; s.zr_=pch(*zip(*zr)); s.gwb,s.gwt,s.cr=gwb,gwt,crown
    def roof(s,q):
        if q<=s.cow or q>=s.rb: return s.b(q)
        if q<s.h0: t=(q-s.cow)/(s.h0-s.cow); return s.b(s.cow)+(s.zr_(s.h0)-s.b(s.cow))*(t+.10*math.sin(math.pi*t))
        if q>s.h1: t=(q-s.h1)/(s.rb-s.h1); return s.zr_(s.h1)+(s.b(s.rb)-s.zr_(s.h1))*(t-.10*math.sin(math.pi*t))
        return s.zr_(q)
    def ring(s,q):
        """right half, bottom middle up to top middle"""
        w=s.W/2*s.w(q); z0,zb,zr=s.zs(q),s.b(q),s.roof(q); h=zr-zb; H=zb-z0; R=[(0,z0),(w*.80,z0),(w*.955,z0+.03),(w*.99,z0+H*.22),(w,z0+H*.45),(w*.995,z0+H*.66),(w*.975,z0+H*.86),(w*.94,zb-.012)]
        k=min(1,max(0,h/.30)); gb=s.gwb*s.W/2; gt=s.gwt*s.W/2; e=lambda x:zb+s.cr*(1-(x/max(w,.01))**2)*min(1,w/(s.W/2))
        a=[(min(gb,w*.90),0),(min(gb,w*.88)*(1-k)*.98+k*(gb*.45+gt*.55+.012),.52),(min(gb*.92,w*.82)*(1-k)+k*gt,.90),(min(gb*.84,w*.74)*(1-k)+k*(gt-.085),.985),(min(gb*.45,w*.4)*(1-k)+k*gt*.5,1.0),(0,1.0)]
        for i,(x,t) in enumerate(a): zf=e(x); zg=zb+h*t+(.012 if i==4 else .018 if i==5 else 0)*k; R.append((x,zf*(1-k)+zg*k if h>.002 else zf))
        return R
    def pt(s,q,r):
        R=s.ring(q); i=min(len(R)-2,int(r)); f=r-i; return Vector((R[i][0]*(1-f)+R[i+1][0]*f,q-s.L/2,R[i][1]*(1-f)+R[i+1][1]*f))
    def body(s,windows,wheels,wr,n=44,arch=.055):
        """windows: [(s0,s1)] side glass; wheels [(s)]"""
        ks={0,s.L,s.cow,s.h0,s.h1,s.rb,.03,.10,s.L-.03,s.L-.10}; [ks.update(w) for w in windows]; S=sorted(ks); T=list(S)
        for a,b in zip(S,S[1:]):
            m=max(0,int((b-a)/(s.L/n))); T+=[a+(b-a)*(i+1)/(m+1) for i in range(m)]
        T=sorted(set(round(t,4) for t in T)); V=[]; F_=[]; M=[]; R=[s.ring(t) for t in T]; nr=len(R[0]); N_=2*nr-2
        for t,r in zip(T,R): V+=[(x,t-s.L/2,z) for x,z in r]+[(-x,t-s.L/2,z) for x,z in r[-2:0:-1]]
        for i in range(len(T)-1):
            a,b=T[i],T[i+1]; mid=(a+b)/2
            for j in range(N_):
                F_.append((i*N_+j,i*N_+(j+1)%N_,(i+1)*N_+(j+1)%N_,(i+1)*N_+j)); jj=j if j<nr-1 else N_-1-j; m=0
                if jj in (8,9) and any(p<=a+1e-3 and b<=q+1e-3 for p,q in windows): m=1
                if jj in (11,12) and (s.cow<=a+1e-3 and b<=s.h0+1e-3 or s.h1<=a+1e-3 and b<=s.rb+1e-3): m=1
                if jj in (0,1): m=2
                M.append(m)
        F_.append(tuple(range(N_))); F_.append(tuple((len(T)-1)*N_+j for j in range(N_))[::-1]); M+=[0,0]
        me=bpy.data.meshes.new('body'); me.from_pydata(V,[],F_); [me.materials.append(M_(m)) for m in ('carp','carg','und')]; bm=bmesh.new(); bm.from_mesh(me)
        for f,m in zip(bm.faces,M): f.material_index=m; f.smooth=True
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('body',me); bpy.context.scene.collection.objects.link(o); me.uv_layers.new(name='uv')
        for q in wheels:
            for sd in (-1,1):
                c=K('cut'); c.tex('und'); c.cyl((sd*(s.W/2-.34),q-s.L/2,wr),(sd*(s.W/2+.3),q-s.L/2,wr),wr+arch,seg=32,smooth=False); co=c.build(); act(o); m=o.modifiers.new('b','BOOLEAN'); m.object=co; m.operation='DIFFERENCE'; m.solver='EXACT'; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(co)
        # soft edges where the surface turns sharply
        act(o); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(34)); return o
    def strip(s,k,pts,w=.007,up=.0015):
        """a thin line lying on the body: pts=[(s,ring)]"""
        for sd in (-1,1):
            P=[]
            for q,r in pts:
                p=s.pt(q,r); d1=s.pt(q+.01,r)-s.pt(q-.01,r); d2=s.pt(q,min(r+.1,12.9))-s.pt(q,max(0,r-.1)); n=d1.cross(d2).normalized(); n=n if n.x>0 or (abs(n.x)<.3 and n.z>0) else -n; P.append((p+n*up,n))
            for (a,na),(b,nb) in zip(P,P[1:]):
                d=(b-a).normalized(); e=d.cross(na).normalized()*w/2; f=lambda v:Vector((v.x*sd,v.y,v.z)); k.poly([f(a-e),f(a+e),f(b+e),f(b-e)],toward=f(a+na*3))
    def seams(s,k,doors,r0=2.6,r1=8.0):
        k.tex('seam')
        for q in doors: s.strip(k,[(q,r0+(r1-r0)*i/10) for i in range(11)])
def wheel(nm,r,w,rim='alloy'):
    k=K(nm); h=w/2; k.tex('tyr'); k.lathe([(r*.66,-h*.9),(r*.80,-h),(r*.95,-h*.92),(r,-h*.70),(r,h*.70),(r*.95,h*.92),(r*.80,h),(r*.66,h*.9)],0,0,0,32,'x'); k.tex('seam'); [k.lathe([(r+.0006,q*h-.006),(r+.0006,q*h+.006)],0,0,0,32,'x') for q in (-.35,0,.35)]
    for s in (1,):   # outside = +x; the other side is a turned copy
        k.tex('alu'); k.lathe([(r*.66,h*.9),(r*.63,h*.86),(r*.60,h*.40),(r*.60,-h*.9)],0,0,0,32,'x'); k.lathe([(r*.66,h*.9),(r*.655,h*.98),(r*.62,h*.9)],0,0,0,32,'x'); k.tex('seam'); k.lathe([(r*.60,h*.1),(0,h*.1)],0,0,0,24,'x'); k.tex('alu')
        if rim=='alloy':
            for i in range(10): a=i/10*math.tau+(.12 if i%2 else -.12); b=round(i/2)*2/10*math.tau if False else a; k.beam((h*.80,math.cos(a)*r*.12,math.sin(a)*r*.12),(h*.66,math.cos(a)*r*.62,math.sin(a)*r*.62),.012,r*.085,(1,0,0))
            k.lathe([(r*.17,h*.5),(r*.17,h*.86),(r*.13,h*.92),(0,h*.93)],0,0,0,18,'x')
        elif rim=='cap': k.lathe([(r*.60,h*.55),(r*.50,h*.72),(r*.40,h*.60),(r*.30,h*.78),(r*.12,h*.95),(0,h*.98)],0,0,0,28,'x'); k.tex('seam'); [k.box(h*.70,math.cos(a)*r*.45,math.sin(a)*r*.45-.012,.012,.022,.024) for a in [i/12*math.tau for i in range(12)]]
        else: k.lathe([(r*.60,h*.20),(r*.48,h*.45),(r*.30,h*.30),(r*.26,h*.75),(r*.20,h*.95),(0,h*.98)],0,0,0,26,'x'); k.tex('seam'); [k.lathe([(r*.075,h*.40),(0,h*.41)],0,math.cos(a)*r*.42,math.sin(a)*r*.42,8,'x') for a in [i/8*math.tau for i in range(8)]]; k.tex('alu'); [k.lathe([(r*.035,h*.3),(r*.035,h*.62),(0,h*.64)],0,math.cos(a)*r*.23,math.sin(a)*r*.23,6,'x') for a in [i/8*math.tau for i in range(8)]]
    return k.build()
def wheels(ax,x,r,w,rim,L,dual=()):
    o=[]; 
    for i,q in enumerate(ax):
        for sd in (-1,1):
            j=wheel('wheel_%s%s'%('fr'[i] if len(ax)==2 else ('f','3','r')[i],'l' if sd>0 else 'r'),r,w,rim); 
            if sd<0: j.data.transform(Matrix.Rotation(math.pi,4,'Z'))
            j.location=(sd*x,q-L/2,r); o.append(j)
    return o
def cmats(c,rough=.16): paint('carp',c,rough,wear=0,dirt=.03,spots=0); glassy('carg',(.022,.028,.032),.04); plain('und',(.018,.018,.019),.85); plain('seam',(.008,.008,.009),.6); plain('tyr',(.022,.022,.023),.9,0,.3,40); metal('alu',(.62,.63,.65),.26,.1); metal('chrome',(.78,.78,.80),.12,.06); plain('trim',(.028,.028,.030),.55); light('hl',(.92,.95,1),.8); light('tl',(.75,.02,.015),.55); light('ind',(1,.40,.04),.5); plain('refl',(.55,.03,.02),.2)
def plate_(L,txt,y,z,back=False): f=words('pl'+txt,[(txt,.56,.62,(20,44,96),'arialbd.ttf'),('HEARTBEAT CITY',.14,.17,(150,40,30),'arialbd.ttf')],400,190,(240,240,234)); return plane('plate%d'%back,pic('p'+txt,f,.4),0,y,z,.31,.148,180 if back else 0)
def mirrors(k,c,q,r=8.0,out=.10,big=1):
    p=c.pt(q,r)
    for s in (-1,1): k.tex('trim'); k.beam((s*(p.x-.01),p.y,p.z+.03),(s*(p.x+out*.6),p.y-.01,p.z+.055),.05,.025); k.tex('carp'); k.box(s*(p.x+out),p.y,p.z+.025,.17*big,.085,.115*big,b=.028); k.tex('chrome'); k.box(s*(p.x+out),p.y+.044,p.z+.036,.15*big,.003,.092*big)
def lamp(k,c,x0,z0,drop,qe,qi,rib=True):
    """head lamps that follow the round of the nose: housing, clear lens, amber corner"""
    def xat(q,z):
        P=[c.pt(q,3+i*.1) for i in range(41)]; return max((p.x for p in P if abs(p.z-z)<.05),default=max(p.x for p in P))
    zt=lambda q:c.b(max(q,.0))-drop; Q=[0,.012,.03,.055,.085,.12,.16,.20,.25,.30,.36]; Q=[q for q in Q if q<=qe]; F=[(x0,0.)]+[(xat(q,(z0+zt(q))/2),q) for q in Q]
    F=[(x0+(F[1][0]-x0)*t,0.) for t in (0,.33,.66)]+F[1:]
    def strip(m,a,b,off,i0,i1):
        k.tex(m)
        for sd in (-1,1):
            P=[]
            for i in range(i0,i1+1):
                u=F[max(0,i-1)]; v=F[min(len(F)-1,i+1)]; d=Vector((v[0]-u[0],v[1]-u[1])).normalized(); n=Vector((d.y,-d.x)); x,q=F[i]; zl,zh=z0+a,zt(q)-b; P.append(((sd*(x+n.x*off),q+n.y*off-c.L/2),(sd*(x-n.x*.03),q-n.y*.03-c.L/2),zl,zh,Vector((sd*n.x,n.y,0))))
            for A,B_ in zip(P,P[1:]):
                f=lambda p,j,z:(p[j][0],p[j][1],z); w=A[4]*9
                k.poly([f(A,0,A[2]),f(B_,0,B_[2]),f(B_,0,B_[3]),f(A,0,A[3])],toward=tuple(Vector(f(A,0,A[2]))+w),smooth=True); k.poly([f(A,0,A[3]),f(B_,0,B_[3]),f(B_,1,B_[3]),f(A,1,A[3])],toward=(0,0,9)); k.poly([f(A,0,A[2]),f(B_,0,B_[2]),f(B_,1,B_[2]),f(A,1,A[2])],toward=(0,0,-9))
            for e in (P[0],P[-1]): k.poly([(*e[0],e[2]),(*e[0],e[3]),(*e[1],e[3]),(*e[1],e[2])],toward=(sd*(0 if e is P[0] else 9),0 if e is P[0] else 9,.5))
    n=len(F)-1; m=max(i for i in range(len(F)) if F[i][1]<=qi); strip('trim',0,0,.006,0,n); strip('hl',.014,.012,.012,1 if n>6 else 0,m); strip('ind',.014,.012,.012,m,n-1) if m<n-1 else None
def sedan(id):
    cmats((.055,.115,.21)); L=4.78; c=Car(L,1.84,[(0,.30),(.35,.20),(4.2,.21),(4.78,.34)],[(0,.62),(.10,.70),(.5,.78),(1.35,.895),(2.6,.93),(3.9,.965),(4.55,.955),(4.72,.90),(4.78,.80)],[(0,.74),(.05,.84),(.16,.925),(.55,.985),(1.2,1),(3.6,1),(4.35,.975),(4.62,.92),(4.74,.84),(4.78,.76)],1.42,2.16,3.42,4.18,[(1.4,1.36),(2.16,1.405),(2.7,1.425),(3.42,1.375),(4.2,1.3)],.86,.665)
    wb=[.93,3.74]; o=c.body([(1.98,2.72),(2.79,3.55),(3.60,3.82)],wb,.335); k=K('bits'); c.seams(k,[1.52,2.755,3.70]); k.tex('seam'); c.strip(k,[(1.52,2.6),(2.0,2.55),(3.35,2.55)]); c.strip(k,[(1.42-.02-t*.08,8.4-.0*t) for t in (0,)]+[(.25,7.8)],.006) if False else None
    k.tex('trim'); c.strip(k,[(1.75+i*.2,8.02) for i in range(11)],.022,.003); k.tex('chrome'); c.strip(k,[(1.75+i*.2,7.8) for i in range(11)],.010,.004)
    for q in (2.52,3.42): p=c.pt(q,6.1); k.tex('carp'); [k.box(s*(p.x+.012),p.y,p.z,.022,.19,.028,b=.008) for s in (-1,1)]
    y=-L/2; k.tex('trim'); k.box(0,y+.055,.33,1.10,.13,.12,b=.02); k.box(0,y+.045,.52,.86,.11,.135,b=.02); k.tex('chrome'); [k.box(0,y-.011,.535+i*.028,.80,.012,.008) for i in range(4)]; k.lathe([(.045,0),(.045,-.01),(.03,-.014),(0,-.015)],0,y-.013,.587,18,'y')
    for s in (-1,1):
        s==1 and lamp(k,c,.455,.500,.022,.25,.12)
        with k.at(s*.61,-y-.085,.70,rz=-s*22): k.tex('tl'); k.box(0,.02,0,.40,.09,.125,b=.02); k.tex('hl'); k.box(-s*.12,.063,.035,.09,.008,.05,b=.004)
        k.tex('trim'); k.lathe([(.045,0),(.045,-.012),(0,-.012)],s*.62,y+.115,.37,14,'y'); k.tex('hl'); k.lathe([(.034,-.014),(0,-.018)],s*.62,y+.115,.37,14,'y'); k.tex('chrome'); k.cyl((s*.52,-y-.12,.30),(s*.52,-y+.005,.30),.036,seg=14); k.tex('und'); k.cyl((s*.52,-y+.004,.30),(s*.52,-y+.007,.30),.029,seg=14)
    k.tex('trim'); k.box(0,-y-.06,.35,1.30,.13,.13,b=.02); mirrors(k,c,1.93); k.tex('carp'); k.box(0,-y-.42,.985,.0,.0,.0) if False else None
    k.tex('trim'); [k.beam((s*.10-.25,c.pt(1.45,9).y,.925),(s*.10+.35,c.pt(1.66,9).y-.02,1.04),.012,.016) for s in (-1,1)]
    finish(id,[o,k.build(),plate_(L,'HB 2027',y-.013,.415),plate_(L,'HB 2027',-y+.007,.74 if False else .56,True),*wheels(wb,.80,.335,.215,'alloy',L)],size=1024,shelf=512,parts=True,view=(-1.3,-1.4,.55),tris_max=None)
def suv(id):
    cmats((.13,.17,.135)); L=4.94; c=Car(L,1.96,[(0,.40),(.35,.28),(4.4,.29),(4.94,.44)],[(0,.74),(.07,.86),(.35,.96),(1.35,1.055),(2.6,1.08),(4.2,1.11),(4.80,1.10),(4.94,1.02)],[(0,.78),(.05,.88),(.15,.945),(.45,.99),(1.2,1),(4.0,1),(4.6,.975),(4.83,.93),(4.94,.86)],1.42,2.05,4.50,4.84,[(1.4,1.7),(2.05,1.77),(2.8,1.81),(4.0,1.79),(4.50,1.745),(4.9,1.7)],.885,.735)
    wb=[.98,3.90]; o=c.body([(1.92,2.72),(2.80,3.62),(3.72,4.42)],wb,.385,arch=.06); k=K('bits'); c.seams(k,[1.56,2.76,3.67]); c.strip(k,[(1.56,2.6),(2.0,2.55),(3.40,2.55)])
    k.tex('trim'); c.strip(k,[(1.70+i*.25,8.02) for i in range(12)],.026,.003); c.strip(k,[(1.45+i*.2,3.1) for i in range(10)],.11,.010)
    for q in (.98,3.90):   # dark arch lips
        n=18
        for sd in (-1,1):
            for i in range(n):
                a,b=[math.radians(-12+204*(i+j)/n) for j in (0,1)]; X=.985; P=lambda t,r,x:(sd*x,q-L/2+math.cos(t)*r,.385+math.sin(t)*r); k.poly([P(a,.44,X+.004),P(b,.44,X+.004),P(b,.505,X-.012),P(a,.505,X-.012)],toward=(sd*9,q-L/2,.4)); k.poly([P(a,.44,X+.004),P(b,.44,X+.004),P(b,.44,X-.10),P(a,.44,X-.10)],toward=(sd*.9,q-L/2,.385))
    for q in (2.50,3.44): p=c.pt(q,6.1); k.tex('carp'); [k.box(s*(p.x+.012),p.y,p.z,.022,.20,.03,b=.008) for s in (-1,1)]
    y=-L/2; k.tex('trim'); k.box(0,y+.04,.42,1.50,.14,.17,b=.03); k.box(0,y+.04,.66,.92,.11,.19,b=.02); k.tex('alu'); k.box(0,y+.02,.36,.80,.14,.07,b=.02); k.tex('chrome'); [k.box(-.36+i*.12,y-.018,.675,.022,.014,.16,b=.004) for i in range(7)]
    for s in (-1,1):
        s==1 and lamp(k,c,.50,.605,.022,.20,.085)
        k.tex('trim'); k.box(s*.80,-y-.07,.72,.12,.13,.40,b=.02); k.tex('tl'); k.box(s*.80,-y-.045,.74,.095,.10,.24,b=.014); k.tex('hl'); k.box(s*.80,-y-.045,.995,.095,.10,.10,b=.014)
        k.tex('trim'); k.cyl((s*.69,c.pt(2.30,1).y,1.845),(s*.69,c.pt(4.25,1).y,1.835),.016,seg=8); [k.box(s*.69,c.pt(q,1).y,1.78,.03,.06,.06,b=.008) for q in (2.32,3.25,4.22)]
    k.box(0,-y-.03,.46,1.46,.14,.18,b=.03); k.box(0,4.61-L/2,1.716,1.27,.36,.034,b=.012); mirrors(k,c,1.90,big=1.15); k.tex('trim'); k.beam((.0,-y-.03,1.12),(-.28,-y-.085,1.30),.014,.016); [k.beam((s*.12-.30,c.pt(1.45,9).y,1.09),(s*.12+.30,c.pt(1.62,9).y-.02,1.235),.014,.018) for s in (-1,1)]
    finish(id,[o,k.build(),plate_(L,'LOOP 1',y-.034,.505),plate_(L,'LOOP 1',-y+.007,.80,True),*wheels(wb,.845,.385,.245,'alloy',L)],size=1024,shelf=512,parts=True,view=(-1.3,-1.4,.5))
def oldcar(id):
    # Ashgrove's parked car: a square family saloon with chrome bumpers
    cmats((.40,.085,.045),.24); L=4.62; c=Car(L,1.76,[(0,.34),(.3,.26),(4.3,.27),(4.62,.36)],[(0,.80),(.05,.83),(.4,.85),(1.30,.90),(2.6,.92),(3.75,.93),(4.45,.90),(4.58,.88),(4.62,.86)],[(0,.93),(.04,.955),(.2,.985),(1.2,1),(3.6,1),(4.4,.985),(4.57,.96),(4.62,.94)],1.40,1.92,3.18,3.62,[(1.4,1.36),(1.92,1.40),(2.5,1.415),(3.18,1.39),(3.7,1.3)],.89,.735,.022)
    wb=[.86,3.52]; o=c.body([(1.74,2.45),(2.52,3.16),(3.20,3.42)],wb,.315,arch=.05); k=K('bits'); c.seams(k,[1.46,2.485,3.32]); c.strip(k,[(1.46,2.6),(2.0,2.55),(3.10,2.55)])
    k.tex('chrome'); c.strip(k,[(.24+i*.22,4.7) for i in range(20)],.028,.006); c.strip(k,[(1.62+i*.2,8.05) for i in range(10)],.018,.004); k.tex('seam'); c.strip(k,[(.24+i*.22,4.7) for i in range(20)],.010,.008)
    for q in (2.30,3.02): p=c.pt(q,6.3); k.tex('chrome'); [k.box(s*(p.x+.012),p.y,p.z,.02,.13,.024,b=.004) for s in (-1,1)]
    y=-L/2
    for e in (-1,1): Y=e*(L/2+.045); k.tex('chrome'); k.box(0,Y,.40,1.74,.09,.12,b=.018); [k.box(s*.86,Y-e*.12,.40,.05,.26,.12,b=.016) for s in (-1,1)]; k.tex('trim'); k.box(0,Y+e*.045,.44,1.70,.02,.035,b=.004); [k.box(s*.42,Y+e*.05,.36,.045,.045,.19,b=.010) for s in (-1,1)]
    k.tex('trim'); k.box(0,y-.002,.575,1.60,.03,.205,b=.006); k.tex('chrome'); [k.box(0,y-.020,.59+i*.026,.78,.008,.007) for i in range(7)]; [k.box(q,y-.022,.58,.012,.010,.19) for q in (-.39,0,.39)]
    for s in (-1,1):
        for q in (.50,.68): k.tex('chrome'); k.box(s*q,y-.020,.60,.168,.012,.150,b=.004); k.tex('hl'); k.box(s*q,y-.027,.612,.145,.008,.126,b=.004)
        k.tex('ind'); k.box(s*.80,y-.012,.60,.045,.05,.15,b=.006); k.tex('tl'); k.box(s*.64,-y+.004,.60,.42,.03,.17,b=.006); k.tex('hl'); k.box(s*.49,-y+.018,.615,.09,.012,.06,b=.003); k.tex('ind'); k.box(s*.79,-y+.018,.615,.10,.012,.14,b=.003); k.tex('chrome'); k.box(s*.64,-y+.012,.685,.42,.03,.006)
        p=c.pt(1.78,8.0); k.box(s*(p.x+.075),p.y,p.z+.02,.13,.045,.09,b=.012); k.beam((s*p.x,p.y,p.z),(s*(p.x+.06),p.y,p.z+.04),.02,.014)
    k.cyl((.45,-y-.02,.30),(.45,-y+.07,.29),.024,seg=12); k.tex('trim'); [k.beam((s*.14-.20,c.pt(1.43,9).y,.93),(s*.14+.28,c.pt(1.60,9).y-.02,1.06),.010,.014) for s in (-1,1)]
    finish(id,[o,k.build(),plate_(L,'ASHGROVE',y-.125,.462),plate_(L,'ASHGROVE',-y+.006,.70,True),*wheels(wb,.76,.315,.185,'cap',L)],size=1024,shelf=512,parts=True,view=(-1.3,-1.4,.5))
def arches(o,ax,L,W,r,arch=.09,depth=.5):
    for q in ax:
        for sd in (-1,1): c=K('cut'); c.tex('und'); c.cyl((sd*(W/2-depth),q-L/2,r),(sd*(W/2+.3),q-L/2,r),r+arch,seg=30,smooth=False); co=c.build(); act(o); m=o.modifiers.new('b','BOOLEAN'); m.object=co; m.operation='DIFFERENCE'; m.solver='EXACT'; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(co)
    return o
def bus(id):
    cmats((.80,.79,.75),.22); L,W=12.0,2.55; r=.50; ax=[2.10,8.55]; o=rbox('body','carp',0,0,.30,W,L,2.78,.16,4); act(o); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40)); arches(o,ax,L,W,r); k=K('bits'); x=W/2; y=-L/2
    G=lambda q0,q1,z0,z1,s,m='carg',t=.012:(k.tex(m),k.box(s*(x+.001),(q0+q1)/2-L/2,z0,t,q1-q0,z1-z0,b=.004))
    for s in (-1,1):   # the front looks to -Y, so the kerb (door) side is the bus's right = -X
        G(.42,11.45,1.22,2.60,s,'trim',.006); q=.50
        doors=[(.55,1.50),(5.35,6.65)] if s<0 else []; marks=[.50,1.62,2.95,4.28,5.25,6.75,8.08,9.41,10.4,11.38] if s<0 else [.50,1.62,2.95,4.28,5.61,6.94,8.27,9.60,10.5,11.38]
        for a,b in zip(marks,marks[1:]):
            if any(a<=d0+.2 and b>=d1-.2 for d0,d1 in doors): continue
            G(a+.03,b-.03,1.28,2.54,s); k.tex('trim'); k.box(s*(x+.010),(a+b)/2-L/2,2.14,.004,b-a-.06,.018)
        for d0,d1 in doors:
            k.tex('trim'); k.box(s*(x+.002),(d0+d1)/2-L/2,.36,.018,d1-d0,2.24,b=.006); m=(d0+d1)/2
            for a,b in ((d0+.04,m-.012),(m+.012,d1-.04)): G(a+.03,b-.03,.52,2.48,s,'carg',.030); k.tex('alu'); k.cyl((s*(x+.03),(a+b)/2-L/2+(.16 if b<m+.01 else -.16),1.0),(s*(x+.03),(a+b)/2-L/2+(.16 if b<m+.01 else -.16),1.7),.014,seg=8)
        k.tex('strp'); k.box(s*(x+.002),0,1.02,.010,L-.40,.10); k.tex('strp2'); k.box(s*(x+.002),0,.94,.010,L-.40,.05); k.tex('seam'); [k.box(s*(x+.0005),q-L/2,.36,.004,.008,.56) for q in (3.3,4.5,7.2,9.9,11.0)]; k.box(s*(x+.0005),0,.36,.004,L-.3,.008) if False else None; k.tex('ind'); [k.box(s*(x+.004),q-L/2,.80,.014,.10,.04,b=.004) for q in (3.9,7.0,10.6)]
        # mirrors on arms
        k.tex('trim'); k.tube([(s*(x-.12),y+.03,2.72),(s*(x+.10),y-.22,2.66),(s*(x+.10),y-.25,2.45)],.018,8); k.box(s*(x+.10),y-.25,2.02,.24,.09,.44,b=.03); k.tex('chrome'); k.box(s*(x+.10),y-.203,2.05,.20,.004,.38)
    k.tex('trim'); k.box(0,y+.0,1.16,W-.20,.02,1.44,b=.008); k.tex('carg'); [k.box(s*.575,y-.008,1.22,1.12,.02,1.30,b=.008) for s in (-1,1)]; k.tex('trim'); k.box(0,y-.002,2.60,W-.36,.03,.40,b=.01); [(k.beam((s*.10,y-.022,1.24),(s*.62,y-.022,1.95),.014,.02,(0,1,0))) for s in (-1,1)]
    k.tex('trim'); k.box(0,y-.03,.34,W-.10,.14,.26,b=.04); k.box(0,-y+.03,.34,W-.10,.14,.26,b=.04); k.tex('seam'); [k.box(0,y-.004,.86+i*.05,.9,.012,.018) for i in range(3)]
    for s in (-1,1): k.tex('chrome'); k.box(s*.95,y-.006,.68,.44,.02,.20,b=.008); k.tex('hl'); [k.lathe([(.072,-.018),(.03,-.024),(0,-.025)],s*(.86+i*.17),y,.78,20,'y') for i in (0,1)]; k.tex('ind'); k.box(s*1.14,y-.012,.90,.09,.02,.06,b=.004); k.tex('tl'); [k.lathe([(.075,.012),(.03,.018),(0,.019)],s*1.08,-y,z,18,'y') for z in (.86,1.06)]; k.tex('ind'); k.lathe([(.075,.012),(.03,.018),(0,.019)],s*1.08,-y,1.26,18,'y'); k.tex('hl'); k.lathe([(.06,.012),(0,.016)],s*1.08,-y,.68,16,'y')
    k.tex('trim'); k.box(0,-y+.002,1.62,1.7,.02,.80,b=.01); k.tex('carg'); k.box(0,-y+.010,1.66,1.62,.012,.72,b=.006); k.tex('trim'); k.box(0,-y+.002,.72,1.55,.02,.62,b=.01); k.tex('seam'); [k.box(0,-y+.012,.76+i*.06,1.45,.008,.026) for i in range(9)]
    k.tex('carp'); k.box(0,-1.2,3.06,1.9,2.6,.20,b=.06); k.box(0,3.3,3.06,1.9,2.2,.20,b=.06); k.tex('trim'); [k.box(0,-1.2+q*.5,3.255,1.4,.24,.010) for q in (-1.5,-.5,.5,1.5)]; k.tex('carp'); [k.box(0,q,3.06,.66,.66,.06,b=.02) for q in (-4.1,1.2)]
    paint('strp',(.030,.095,.24),.25,wear=0,spots=0); paint('strp2',(.70,.35,.04),.25,wear=0,spots=0)
    d=words('dest',[('1  DOWNTOWN LOOP',.52,.72,(255,168,40),'consolab.ttf')],1400,200,(10,9,8),extra="") ; n=words('num',[('LOOP 1',.5,.8,(255,168,40),'consolab.ttf')],500,170,(10,9,8)); lg=words('lg',[('HEARTBEAT CITY TRANSIT',.5,.72,(24,60,130),'arialbd.ttf')],1600,130,(233,231,226)); P=[plane('d',pic('dest',d,.3,em=.9),0,y-.0185,2.80,2.0,.28),plane('nb',pic('num',n,.3,em=.9),0,-y+.0125,2.66,.62,.21,180),plane('ns',pic('num',n,.3,em=.9),-x-.0105,-L/2+2.28,2.40,.80,.24,-90)]
    P+=[plane('l%d'%s,pic('lg',lg,.25),s*(x+.0012),-L/2+(4.0 if s>0 else 3.95),2.82,2.3,.187,s*90) for s in (-1,1)]
    finish(id,[o,k.build(),*P,*wheels(ax,W/2-.17,r,.30,'truck',L)],size=2048,shelf=768,parts=True,view=(-1.35,-1.4,.42),ao_dist=.6)
def fire(id):
    cmats((.44,.022,.014),.18); mats(); L,W=7.4,2.42; r=.50; ax=[1.72,5.72]; y=-L/2; X=W/2; k=K('bits')
    cab=rbox('cab','carp',0,y+1.32,.62,W,2.60,2.02,.14,4); box=rbox('boxx','carp',0,y+5.05,.62,W,4.70,1.98,.03,2); low=rbox('low','trim',0,y+3.7,.42,W-.24,L-.30,.26,.03,2)
    for o in (cab,box): act(o); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40))
    for b in (cab,box,low):   # one at a time: cutting all three as one lost the whole cab
        for q in ax:
            for sd in (-1,1): c=K('cut'); c.tex('und'); c.cyl((sd*(X-.5),q-L/2,r),(sd*(X+.3),q-L/2,r),r+.09,seg=30,smooth=False); co=c.build(); act(b); m=b.modifiers.new('b','BOOLEAN'); m.object=co; m.operation='DIFFERENCE'; m.solver='EXACT'; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(co)
    b=join([cab,box,low],'body')
    G=lambda q0,q1,z0,z1,s,m='carg',t=.014:(k.tex(m),k.box(s*(X+.001),(q0+q1)/2-L/2,z0,t,q1-q0,z1-z0,b=.006))
    for s in (-1,1):
        G(.24,.99,1.60,2.36,s,'trim',.008); G(.28,.95,1.64,2.32,s); G(1.36,2.18,1.60,2.36,s,'trim',.008); G(1.40,2.14,1.64,2.32,s); k.tex('seam')
        for q in (.18,1.06,1.30,2.26): k.box(s*(X+.0005),q-L/2,.80 if q in (.18,2.26) else 1.16,.004,.010,1.60 if q in (.18,2.26) else 1.25)
        k.tex('chrome'); [k.box(s*(X+.018),q-L/2,1.40,.024,.16,.035,b=.006) for q in (.88,1.50)]; [(k.cyl((s*(X+.055),q-L/2,1.0),(s*(X+.055),q-L/2,2.25),.016,seg=8),[k.cyl((s*X,q-L/2,z),(s*(X+.055),q-L/2,z),.010,seg=6) for z in (1.05,2.2)]) for q in (1.18,2.36)]; k.box(s*(X+.02),.62-L/2,.62,.16,.72,.05,b=.01); k.tex('seam'); k.box(s*(X+.02),.62-L/2,.671,.13,.66,.002)
        # white and gold stripe
        k.tex('strp'); k.box(s*(X+.001),0,1.20,.008,L-.16,.13); k.tex('gold'); [k.box(s*(X+.0016),0,z,.008,L-.16,.014) for z in (1.185,1.335)]
        # pump panel with dials and outlets
        k.tex('alu'); k.box(s*(X+.004),2.92-L/2,.72,.018,.86,1.72,b=.006); k.tex('chrome')
        for i in range(2):
            for j in range(3): cy=2.72+j*.20-L/2; cz=2.20-i*.21; k.tex('chrome'); k.lathe([(.075,0),(.075,s*.02),(.062,s*.024)],s*(X+.012),cy,cz,20,'x'); k.tex('dial'); k.lathe([(.064,s*.021),(0,s*.021)],s*(X+.012),cy,cz,18,'x'); k.tex('tl'); a=.6+i*1.3+j; k.beam((s*(X+.0345),cy,cz),(s*(X+.0345),cy+math.cos(a)*.045,cz+math.sin(a)*.045),.007,.003,(1,0,0))
        for cy,cz,rr in ((2.68,.95,.085),(3.12,.95,.085),(2.68,1.55 if False else 1.62,.055),(2.92,1.62,.055),(3.14,1.62,.055)): k.tex('brass'); Y=cy-L/2; k.lathe([(rr,0),(rr,s*.06),(rr*1.18,s*.065),(rr*1.18,s*.11),(rr*.6,s*.125),(0,s*.125)],s*(X+.01),Y,cz,16,'x'); [k.box(s*(X+.10),Y+math.cos(t)*rr*1.22,cz+math.sin(t)*rr*1.22-.012,.03,.026,.026) for t in (.8,2.35,3.95,5.5)]
        k.tex('chrome'); [k.cyl((s*(X+.01),2.66+i*.13-L/2,1.82),(s*(X+.06),2.66+i*.13-L/2,1.84),.008,seg=6) for i in range(5)]; k.tex('tl'); [k.lathe([(0,-.014),(.013,0),(0,.014)],s*(X+.068),2.66+i*.13-L/2,1.845,8,'x') for i in range(5)]
        # roller shutters
        for q0,q1,z0 in ((3.44,4.94,.74),(4.99,6.44,1.38),(6.50,7.30,.74)):
            k.tex('alu'); k.box(s*(X+.002),(q0+q1)/2-L/2,z0,.016,q1-q0,2.50-z0,b=.005); k.tex('shut'); k.box(s*(X+.006),(q0+q1)/2-L/2,z0+.04,.014,q1-q0-.08,2.42-z0); k.tex('chrome'); k.box(s*(X+.018),(q0+q1)/2-L/2,z0+.06,.018,(q1-q0)*.5,.03,b=.005)
        k.tex('chrome'); n=16   # bright arch rims
        for q in ax:
            for i in range(n):
                a,b_=[math.radians(-8+196*(i+j)/n) for j in (0,1)]; P=lambda t,rr,x:(s*x,q-L/2+math.cos(t)*rr,r+math.sin(t)*rr); k.poly([P(a,.585,X+.012),P(b_,.585,X+.012),P(b_,.635,X+.012),P(a,.635,X+.012)],toward=(s*9,q-L/2,r)); k.poly([P(a,.635,X+.012),P(b_,.635,X+.012),P(b_,.635,X),P(a,.635,X)],away=(s*X,q-L/2,r))
        k.tex('tl'); [k.box(s*(X+.004),q-L/2,2.52 if q>3 else 2.46,.022,.22,.08,b=.01) for q in (.60,3.70,7.05)]
        k.tex('trim'); k.tube([(s*(X-.05),y+.12,2.36),(s*(X+.16),y-.05,2.36),(s*(X+.16),y-.07,2.20)],.016,8); k.box(s*(X+.16),y-.07,1.80,.20,.08,.40,b=.025); k.tex('chrome'); k.box(s*(X+.16),y-.028,1.83,.17,.004,.34)
    # face
    k.tex('trim'); k.box(0,y+.018,1.52,W-.26,.03,.92,b=.01); k.tex('carg'); [k.box(s*.535,y+.006,1.57,1.04,.02,.82,b=.01) for s in (-1,1)]; k.tex('trim'); [k.beam((s*.16,y-.010,1.58),(s*.70,y-.010,2.10),.012,.018,(0,1,0)) for s in (-1,1)]
    k.tex('chrome'); k.box(0,y-.12,.50,W+.06,.32,.27,b=.04); k.box(0,y+.006,.86,1.16,.03,.50,b=.012); k.tex('seam'); [k.box(0,y-.012,.90+i*.055,1.06,.008,.028) for i in range(8)]; k.tex('brass'); k.lathe([(.13,-.29),(.13,-.31),(.09,-.34),(0,-.35)],0,y+.0,.64,20,'y'); k.lathe([(.10,0),(.045,.05),(.035,.16),(0,.18)],-.78,y-.33,.86,18,'y')
    for s in (-1,1): k.tex('chrome'); k.box(s*.88,y-.002,.84,.50,.03,.25,b=.012); k.tex('hl'); [k.lathe([(.088,-.018),(.04,-.026),(0,-.028)],s*(.77+i*.21),y,.965,20,'y') for i in (0,1)]; k.tex('ind'); k.box(s*.88,y-.008,1.12,.42,.03,.07,b=.01); k.tex('tl'); k.box(s*.88,y-.006,1.24,.30,.03,.09,b=.012)
    # roof: light bar, ladder on both rails, rolled hose, siren
    k.tex('chrome'); k.box(0,y+.70,2.62,1.70,.34,.05,b=.01); k.tex('tl'); [k.box(s*.55,y+.70,2.67,.56,.30,.15,b=.05) for s in (-1,1)]; k.tex('hl'); k.box(0,y+.70,2.67,.46,.28,.12,b=.04); k.tex('trim'); k.box(0,y+1.7,2.60,1.0,.7,.12,b=.03)
    k.tex('alu'); 
    for s in (-1,1): k.box(s*.98,y+5.05,2.60,.05,4.6,.16,b=.01)
    for lx in (-.42,.42):
        for s in (-1,1): k.box(lx+s*.20,y+4.55,2.88 if lx<0 else 2.80,.045,5.3,.085,b=.008)
        for i in range(17): k.cyl((lx-.19,y+2.05+i*.31,2.92 if lx<0 else 2.84),(lx+.19,y+2.05+i*.31,2.92 if lx<0 else 2.84),.016,seg=6)
    [k.box(0,y+q,2.60,1.7,.09,.20,b=.01) for q in (3.1,6.6)]; k.tex('hose'); [k.lathe([(.05,-.08),(.17,-.08),(.17,.08),(.05,.08)],0,y+5.0+i*.40,2.77,20,'x') for i in range(3)]
    # tail: steps, lights, hose bed
    e=-y; k.tex('chrome'); k.box(0,e+.10,.48,W,.32,.06,b=.01); k.tex('seam'); k.box(0,e+.10,.541,W-.10,.28,.002); k.tex('alu'); k.box(0,e+.004,.72,1.36,.016,1.76,b=.006); k.tex('shut'); k.box(0,e+.010,.76,1.26,.012,1.60); k.tex('chrome'); k.box(0,e+.022,.80,.6,.016,.03,b=.004); [k.cyl((s*.80,e+.05,.80),(s*.80,e+.05,2.2),.016,seg=8) for s in (-1,1)]
    for s in (-1,1):
        for z,m in ((.80,'hl'),(1.0,'ind'),(1.20,'tl'),(2.25,'tl')): k.tex(m); k.box(s*1.02,e+.008,z,.20,.03,.15,b=.012)
        k.tex('strp'); [k.beam((s*.72,e+.006,1.50+i*.22),(s*1.18,e+.006,1.30+i*.22),.004,.09,(0,1,0)) for i in range(3)]
    paint('strp',(.80,.78,.70),.25,wear=0,spots=0); metal('gold',(.80,.56,.20),.25); plain('dial',(.86,.85,.80),.4); plain('hose',(.62,.52,.30),.9,0,.2,30); n=N(M_('shut')); w=n.t.nodes.new('ShaderNodeSeparateXYZ'); n.t.links.new(n.pos(),w.inputs[0]); q=n.math('FRACT',n.math('MULTIPLY',w.outputs[2],1/.042)); n.bs('Base Color',n.ramp(q,(0,(.20,.20,.21)),(.12,(.50,.51,.53)),(.8,(.66,.67,.69)),(1,(.30,.30,.31)))); n.bs('Metallic',.85); n.bs('Roughness',.34)
    a=words('afd',[('ASHGROVE FIRE',.5,.8,(236,190,92),'georgiab.ttf')],1100,130,(178,40,32)); u=words('u1',[('1',.52,.95,(236,190,92),'georgiab.ttf')],160,160,(178,40,32)); P=[plane('a%d'%s,pic('afd',a,.25),s*(X+.0015),-L/2+1.25 if False else -L/2+4.2,2.565,1.5,.0001,s*90) for s in ()]; P+=[plane('u%d'%s,pic('u1',u,.25),s*(X+.0016),-L/2+1.72,1.47 if False else 1.455,.20,.20,s*90) for s in (-1,1)]+[plane('fr',pic('afd',a,.25),0,y-.0008,2.505,1.30,.154)]
    finish(id,[b,k.build(),*P,*wheels(ax,X-.17,r,.30,'truck',L)],size=2048,shelf=768,parts=True,view=(-1.35,-1.4,.45),ao_dist=.5)
IT={'city-sedan':sedan,'city-suv':suv,'ashgrove-family-car':oldcar,'city-bus':bus,'ashgrove-fire-engine':fire}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_6.jpg')
