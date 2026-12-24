# Builds the things the outside repeats many times: three spruces, two bare trees, an evergreen bush, four cars (and light versions of them for far away).
#   blender -b --python o_models.py -- <work folder>      writes work/models.blend and ../../site/mall/assets/core/yard.glb
import sys,os,math,random; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,HERE+'/..']
import bpy,numpy as np; from mathutils import Vector,Matrix; from rk import reset,gpu,act,export; from o_carspec import *
WORK=sys.argv[sys.argv.index('--')+1]; TEX=HERE+'/../../site/mall/assets/tex/'; CORE=os.environ.get('YARD_OUT',HERE+'/../../site/mall/assets/core/'); reset(); gpu(); sc=bpy.context.scene
class MB:
    """a mesh with everything set point by point: place, normal, picture place (v down), colour"""
    def __init__(s,name): s.name=name; s.v=[]; s.n=[]; s.u=[]; s.c=[]; s.f=[]
    def pt(s,p,n,u,c=(1,1,1,1)): s.v.append(tuple(p)); s.n.append(tuple(Vector(n).normalized()) if n is not None else None); s.u.append((u[0],1-u[1])); s.c.append(tuple(c) if len(c)==4 else (*c,1)); return len(s.v)-1
    def face(s,*i): s.f.append(i)
    def grid(s,rows):
        """rows of point numbers, joined up"""
        for a,b in zip(rows,rows[1:]):
            for i in range(len(a)-1): s.f.append((a[i],a[i+1],b[i+1],b[i]))
    def build(s,mat,normals=True):
        me=bpy.data.meshes.new(s.name); me.from_pydata(s.v,[],s.f); me.update(); uv=me.uv_layers.new(name='uv'); ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); 
        for l in me.loops: uv.data[l.index].uv=s.u[l.vertex_index]; ca.data[l.index].color=s.c[l.vertex_index]
        for p in me.polygons: p.use_smooth=True
        if normals: me.normals_split_custom_set([s.n[l.vertex_index] for l in me.loops])
        me.materials.append(bpy.data.materials.get(mat) or bpy.data.materials.new(mat)); me.color_attributes.active_color=ca; ob=bpy.data.objects.new(s.name,me); sc.collection.objects.link(ob); return ob
tris=lambda o:sum(len(p.vertices)-2 for p in o.data.polygons)
UP=Vector((0,0,1)); lerp=lambda a,b,t:a+(b-a)*t
# ------------------------------------------------------------ plants. Picture places: bough 0-.5 x .1-.4, bark .5-1 x .5-1, twigs 0-.5 x .5-1
def limb(m,p,q,r0,r1,n,vo=0,ao=(1,1),snowy=1.):
    p,q=Vector(p),Vector(q); d=(q-p).normalized(); x=d.cross(UP); x=(Vector((1,0,0)) if x.length<.05 else x).normalized(); y=x.cross(d); L=(q-p).length; R_=[]
    for e,(o,r) in enumerate(((p,r0),(q,r1))):
        row=[]
        for i in range(n+1): a=i/n*math.tau; w=x*math.cos(a)+y*math.sin(a); row.append(m.pt(o+w*r,w,(.52+.46*i/n,.52+.46*((vo+e*L/2.2)%1. if e==0 else min(1,(vo%1.)+L/2.2))),(ao[e],snowy,1,1)))
        R_.append(row)
    m.grid(R_[::-1])
def spruce(name,h,seed,wh,wide=1.,n0=7,E_=(.02,.52,1.)):
    R=random.Random(seed); m=MB(name); limb(m,(0,0,-.25),(0,0,h*.55),h*.020+.03,h*.011,6,ao=(.45,.35),snowy=0); limb(m,(0,0,h*.55),(0,0,h*.95),h*.011,h*.003,4,ao=(.4,.8),snowy=0)
    for i in range(wh):
        t=i/(wh-1); z=h*lerp(.105,.955,1-(1-t)**1.18); l=(h*.270*wide*(1-t)**.80+h*.050)*(1 if i else .86); nb=max(5,round(lerp(n0,5,t))); ph=R.random()*6
        for j in range(nb):
            a=ph+(j+R.uniform(-.24,.24))/nb*math.tau; L=l*R.uniform(.80,1.16); pit=math.radians(lerp(-10,4,t)+R.uniform(-6,6)); sag=lerp(.30,.34,t); hw=L*.315*(1+.12*t); d=Vector((math.cos(a),math.sin(a),0)); s=Vector((-math.sin(a),math.cos(a),0)); roll=R.uniform(-.22,.22); rows=[]; z0=z+R.uniform(-.03,.03)*h
            for k,e in enumerate(E_):
                o=Vector((0,0,z0))+d*(L*e*math.cos(pit))+UP*(L*e*math.sin(pit)-sag*L*e*e); row=[]
                for v in(-1,0,1):
                    q=o+s*(v*hw)-UP*(abs(v)*hw*(.40+.25*e))+UP*(v*roll*hw); n=(UP*1.0+d*(.42+.5*e)+s*(v*.62)); g=(.36+.64*e**.8)*(.90 if v==0 else 1.)*(.74+.26*t); row.append(m.pt(q,n,(.004+.462*e,.25+.150*v),(g,1,1,1)))
                rows.append(row)
            m.grid(rows[::-1])
    for a in(0,1.57): # the leader
        s=Vector((math.cos(a),math.sin(a),0))*h*.018; m.grid([[m.pt((0,0,h*.90)-s if False else Vector((0,0,h*.90))-s,UP+s,(.30,.18),(1,1,1,1)),m.pt(Vector((0,0,h*.90))+s,UP+s,(.30,.32),(1,1,1,1))],[m.pt(Vector((0,0,h*1.02))-s*.3,UP,(.46,.22),(1,1,1,1)),m.pt(Vector((0,0,h*1.02))+s*.3,UP,(.46,.28),(1,1,1,1))]])
    return m.build('plants')
def tube(m,P,r,n,ao=(1,1),snowy=1.,rough=0.,seed=0):
    """one skin along a bent line: rings share their points, so nothing steps or gapes where the pieces meet"""
    R=random.Random(seed); P=[Vector(p) for p in P]; T=[(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized() for i in range(len(P))]; x=T[0].cross(UP); x=(Vector((1,0,0)) if x.length<.05 else x).normalized(); rows=[]; run=0; lump=[R.uniform(-1,1) for _ in range(n)]
    for i,(p,t) in enumerate(zip(P,T)):
        x=(x-t*x.dot(t)).normalized(); y=x.cross(t); run+=(p-P[i-1]).length if i else 0; v=run/2.2%2; v=v if v<1 else 2-v; k=i/(len(P)-1); g=lerp(ao[0],ao[1],k); row=[]
        for j in range(n+1): a=j/n*math.tau; w=x*math.cos(a)+y*math.sin(a); row.append(m.pt(p+w*r[i]*(1+rough*(lump[j%n]*(1-.5*k)+.5*math.sin(a*3+i*1.3))),w,(.52+.46*j/n,.52+.46*v),(g,snowy,1,1)))
        rows.append(row)
    m.grid(rows[::-1])
def bend(P,r,k=2):
    """a smooth line through the points, k steps between each two"""
    P=[Vector(p) for p in P]; Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; o=[]; q=[]
    for i in range(len(P)-1):
        a,b,c,d=Q[i:i+4]
        for j in range(k): t=j/k; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)); q.append(lerp(r[i],r[i+1],t))
    return o+[P[-1]],q+[r[-1]]
def bare(name,h,seed):
    # the bones are grown exactly as before (the shadows on the snow were taken from them); only the skin is new
    R=random.Random(seed); m=MB(name); ends=[]; ARM=[]
    def grow(p,d,L,r,k):
        seg=(3,2,1,1)[k]; q=p; dd=d; P=[p]; W=[r]
        for i in range(seg):
            dd=(dd+Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-.3,.6)))*(.10 if k==0 else .17)+UP*(.0 if k==0 else .10)).normalized(); nx=q+dd*(L/seg); r1=r*(.86 if k==0 else .74); q,r=nx,r1; P.append(q); W.append(r)
            if k in(1,2) and (i<seg-1 or k==1): 
                for s in range(1 if k==2 else 2 if i==0 else 1): kid(q,dd,L*R.uniform(.50,.72),r*.62,k+1)
        if k==0:
            m0=R.random()*6; c=4; arms=[]
            for j in range(c): a=m0+j/c*math.tau+R.uniform(-.3,.3); el=math.radians(R.uniform(34,60)); o=q-UP*R.uniform(0,.42); w=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el))); LL=h*R.uniform(.34,.46); arms.append((o.z,o,w,LL)); grow(o,w,LL,r*.60,1)
            # the trunk swells into the ground at its foot and, at the top, leans over and becomes its highest arm
            _,o,w,LL=max(arms,key=lambda a:a[0]); up=(q-P[-2]).normalized(); P,W=bend(P,W,3); r0=W[0]; W=[u*(1+.55*max(0,1-max(0,p.z+.02)/.42)**2) for p,u in zip(P,W)]; P=[p for p in P if p.z<o.z-.10]; W=W[:len(P)]; aP,aW=ARM[max(range(len(arms)),key=lambda i:arms[i][0])]; top=[aP[0].lerp(aP[1],.45)+up*.03,aP[1],aP[2]]   # along that arm's own line, and at the end a little thinner than it, so the end is inside the arm
            tube(m,P+[o+up*.02]+top,W+[r*1.02,r*.82,aW[1]*1.05,aW[2]*.84],10,ao=(.86,1),snowy=1.,rough=.055,seed=seed)
        else:
            if k==1: # a collar where it leaves the trunk
                P,W=bend(P,W,2); ARM.append((list(P),list(W))); d0=(P[1]-P[0]).normalized(); P.insert(1,P[0]+d0*.20); W.insert(1,W[0]*1.10); W[0]*=1.5
            tube(m,P,W,(0,6,4,3)[k],ao=(.75,1))
            if k<3: kid(q,dd,L*R.uniform(.55,.75),r*.8,k+1); kid(q,dd,L*R.uniform(.45,.65),r*.7,k+1)
            else: ends.append((q-dd*L*.55,dd))
            if k==2: ends.append((q-dd*L*.35,dd))
    def kid(p,d,L,r,k):
        s=d.cross(Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1)))).normalized(); a=math.radians(R.uniform(26,50)); grow(p,(d*math.cos(a)+s*math.sin(a)).normalized(),L,r,k)
    grow(Vector((0,0,-.2)),UP,h*.30,h*.018+.02,0)
    for p,d in ends:
        L=h*R.uniform(.20,.31); s=d.cross(Vector((R.uniform(-1,1),R.uniform(-1,1),.2))).normalized(); e=(d+UP*.12).normalized(); n=(UP*.8+Vector((p.x,p.y,0)).normalized()*.6); m.grid([[m.pt(p-s*L*.46,n,(.008,.53),(1,1,1,1)),m.pt(p+s*L*.46,n,(.008,.97),(1,1,1,1))],[m.pt(p+e*L-s*L*.46,n,(.48,.53),(1,1,1,1)),m.pt(p+e*L+s*L*.46,n,(.48,.97),(1,1,1,1))]])
    return m.build('plants')
def bush(name,seed,light=False):
    """a low yew, clipped round, the kind that stands along every parking lot: a mound of needles under snow with sprigs sticking out"""
    R=random.Random(seed); m=MB(name); nc,nr=12,5; rad=[[1+R.uniform(-.13,.13) for _ in range(nc)] for _ in range(nr+1)]; rows=[]; st=1
    for i in((0,2,5) if light else range(nr+1)):
        p=math.radians([-14,8,30,52,73,90][i]); r=[]
        for j in range(0,nc+1,st):
            a=j/nc*math.tau; k=rad[i][j%nc] if i<nr else 1.; d=Vector((math.cos(a)*math.cos(p),math.sin(a)*math.cos(p),math.sin(p))); q=Vector((d.x*.74*k,d.y*.74*k,.12+d.z*.66*k)); f=j//st%2; r.append(m.pt(q,d*Vector((1,1,1.35)),(.11+.24*f+.05*math.sin(i*2.3+j%nc),.18+.14*(len(rows)%2)+.02*math.sin(j%nc*1.7)),(.30+.70*min(1,i/3.),1,0,1)))
        rows.append(r)
    m.grid(rows)
    for ring,(n,el,l) in enumerate(((7,14,.42),(6,42,.40),(3,74,.36))):
        for j in range(n):
            a=(j+R.uniform(-.3,.3)+ring*.4)/n*math.tau; L=l*R.uniform(.85,1.25); p=math.radians(el+R.uniform(-9,9))
            if light and (j+ring)%2: continue
            d=Vector((math.cos(a)*math.cos(p),math.sin(a)*math.cos(p),math.sin(p))); s=Vector((-math.sin(a),math.cos(a),0)); o=Vector((d.x*.52,d.y*.52,.12+d.z*.48)); g=[]
            for e in(0.,1.): g.append([m.pt(o+(d+UP*.22*e)*L*e+s*v*L*.40,(UP+d*.9),(.06+.42*e,.25+.150*v),(.75+.25*e,1,0,1)) for v in(-1,1)])
            f=(Vector(m.v[g[0][1]])-Vector(m.v[g[0][0]])).cross(Vector(m.v[g[1][0]])-Vector(m.v[g[0][0]])); m.grid(g if f.dot(UP*.7+Vector((d.x,d.y,0)))>0 else g[::-1])
    return m.build('plants')
# ------------------------------------------------------------ cars
def car(name):
    c=CARS[name]; tx,ty=TILE[name]; A=lambda q,t=(tx,ty):((q[0]+t[0])/2048,(q[1]+t[1])/1024); m=MB('car_'+name); W=c.w; big=c.tail=='truck'
    X=[c.x0,c.x0+.05,c.x0+.16,c.x0+.42]; 
    for xw in(c.xr,c.xf): X+=[xw+c.ra*k for k in(-1.0,-.94,-.72,-.38,0,.38,.72,.94,1.0)]
    X+=[c.xr+c.ra+(c.xf-c.xr-2*c.ra)*t for t in(.33,.67)]+[c.x1-.42,c.x1-.16,c.x1-.05,c.x1,c.cowl,c.back]; X=sorted(X); X=[x for i,x in enumerate(X) if i==0 or x-X[i-1]>.018]; g0,g1=c.back,c.cowl
    def low(x):
        for xw in(c.xr,c.xf):
            if abs(abs(x-xw)-c.ra)<1e-6: return lerpt(c.LOW,x)
        return c.low(x)
    def ring(x):
        w=W*c.plan(x); zl=low(x); zb=c.belt(x); zd=c.deck(x); zm=max(lerp(zl,zb,.52),zl+.02) if zl<zb-.06 else zl+.02; lean=lambda z:(-.10*max(0,(z-.62)/.4) if x>c.x1-.10 else .06*max(0,(z-.75)/.4) if x<c.x0+.10 else 0) if not big else 0
        P=[(w*.925,zl),(w*.985,min(zl+.07,zm-.005)),(w*1.0,zm),(w*.975,max(zb,zm+.012)),(w*.915,max(zd-.012,zb+.02)),(w*.55,zd+.022*(1 if x>g1 or not big else 0)),(0,zd+.034*(1 if x>g1 or not big else 0))]; return [Vector((x+lean(z),y,z)) for y,z in P]
    rings=[ring(x) for x in X]
    for s in(1,-1):
        rows=[]
        for x,r in zip(X,rings): rows.append([m.pt((p.x,p.y*s,p.z),None,A(side_uv(c,p.x,p.z)),(1,1,1,1)) for p in r[:5]])
        m.grid(rows if s>0 else rows[::-1])
        top=[]
        for i,(x,r) in enumerate(zip(X,rings)):
            row=[m.pt((p.x,p.y*s,p.z),None,A(top_uv(c,p.x,p.y)),(1,1,1,1)) for p in r[4:]]
            if i and not(X[i-1]>=g0-1e-6 and x<=g1+1e-6) and not(big and x<=c.back+.02): m.grid([prev,row] if s>0 else [row,prev])
            prev=row
        for xw in(c.xr,c.xf):      # dark inside of the wheel openings
            q=[[],[]]
            for x,r in zip(X,rings):
                if abs(x-xw)<=c.ra+1e-6: q[0].append(m.pt((x,r[0].y*s,r[0].z),(0,0,-1),A(side_uv(c,xw,c.r)),(.25,.25,.25,.0))); q[1].append(m.pt((x,W*.42*s,r[0].z),(0,0,-1),A(side_uv(c,xw,c.r)),(.05,.05,.05,.0)))
            m.grid(q if s>0 else q[::-1])
    for e,uv in((len(X)-1,front_uv),(0,rear_uv)):      # the two ends
        r=rings[e]; sg=1 if e else -1; F=(-1,-.62,0,.62,1); zt=lambda y:lerpt(((0,r[6].z),(r[5].y,r[5].z),(r[4].y,r[4].z)),abs(y)); rows=[]
        for i in range(6):
            q=r[min(i,4)]; bow=(.4,1,1,.7,.25,0)[i]*(.075 if not big else .03); rows.append([m.pt((q.x+sg*bow*(1-abs(f)**1.6),q.y*f,q.z if i<5 else zt(q.y*f)),None,A(uv(c,q.y*f/max(c.plan(q.x),.01)*1.0,q.z if i<5 else zt(q.y*f))),(1,1,1,1)) for f in F])
        m.grid(rows if e else rows[::-1])
    b=[m.pt((x,y,.30 if not big else .46),(0,0,-1),A(side_uv(c,c.xr,c.r)),(.03,.03,.03,0)) for x,y in((c.x0+.1,-W*.88),(c.x0+.1,W*.88),(c.x1-.1,W*.88),(c.x1-.1,-W*.88))]; m.face(*b)
    # the cabin: windshield, roof, back window, and the two sides with their windows
    re=W*c.re; RX=[c.rf]+[lerp(c.rf,c.rr,t) for t in((.35,.7) if c.rf-c.rr>1.6 else (.5,))]+[c.rr]
    base=lambda x,y0,bow:[(x+bow*(1-(y/ y0)**2),y,c.deck(x)+(.0 if y>y0*.9 else .012)) for y in(y0,y0*.55,0)]; roof=lambda x:[(x,re,c.roof(x)-.055),(x,re*.86,c.roof(x)-.010),(x,re*.5,c.roof(x)+.008),(x,0,c.roof(x)+.014)]
    cow=base(c.cowl,W*.905,.10); bk=base(c.back,W*.905,-.05 if not big else 0)
    for s in(1,-1):
        T=lambda L,uv=top_uv:[m.pt((x,y*s,z),None,A(uv(c,x,y) if uv is top_uv else uv(c,y,z)),(1,1,1,1)) for x,y,z in L]; G=lambda rows:m.grid(rows if s<0 else [q[::-1] for q in rows])
        rf=roof(c.rf); cw=[cow[0],lerp3(cow[0],cow[1],.5),cow[1],cow[2]]; G([T(cw),T([lerp3(a,b,.5) for a,b in zip(cw,[(x+.02,y,z) for x,y,z in rf])]),T(rf)])
        G([T(roof(x)) for x in RX]); rr=roof(c.rr); bw=[bk[0],lerp3(bk[0],bk[1],.5),bk[1],bk[2]]; uv=rear_uv if c.tail in('high',) else top_uv; G([T(rr,uv),T(bw,uv)])
        lo=[(c.back,W*.905,c.deck(c.back)-.01)]+[(x,W*.905,c.deck(x)-.01) for x in RX[::-1]]+[(c.cowl,W*.905,c.deck(c.cowl)-.01)]; hi=[(c.back,W*.905,c.deck(c.back)-.01)]+[(x,re,c.roof(x)-.055) for x in RX[::-1]]+[(c.cowl,W*.905,c.deck(c.cowl)-.01)]
        mid=[(a[0],lerp(a[1],b[1],.52)+.012,lerp(a[2],b[2],.5)) for a,b in zip(lo,hi)]; Sd=lambda L:[m.pt((x,y*s,z),None,A(side_uv(c,x,z)),(1,1,1,1)) for x,y,z in L]; q=[Sd(lo),Sd(mid),Sd(hi)]
        for a,b in zip(q,q[1:]):
            for i in range(len(a)-1): f=(a[i],b[i],b[i+1],a[i+1]); m.face(*(f if s<0 else f[::-1]))
        # mirror
        mx=c.wins[0][0]-.02; mz=c.deck(mx)+.07; my=W*.93; col=A(side_uv(c,.1 if name!='pickup' else -.2,c.belt(0)-.12)); hx,hy,hz_=(.085,.118,.078) if not big else (.09,.13,.125); o=Vector((mx+.045,my+.150,mz+.035+(hz_-.078)))
        se=lambda t,e:math.copysign(abs(t)**e,t); rows=[]      # a rounded shell, flat on the side the driver looks into, on a short arm
        for i in range(6):
            f=-math.pi/2+math.pi*i/5; row=[]
            for j in range(11): g_=j/10*math.tau; q=Vector((se(math.cos(f),.55)*se(math.cos(g_),.6),se(math.cos(f),.55)*se(math.sin(g_),.6),se(math.sin(f),.6))); q.x=max(q.x,-.35); row.append(m.pt((o.x+q.x*hx,(o.y+q.y*hy)*s,o.z+q.z*hz_),None,col,(1,1,1,1)))
            rows.append(row)
        m.grid(rows if s>0 else [q[::-1] for q in rows])
        arm=[[m.pt((o.x+dx,yy*s,o.z-hz_*.55+dz),None,A((WHEEL[WHEEL_OF[name]][0]+50,WHEEL[WHEEL_OF[name]][1]+50),TILE[WHEEL_OF[name]]),(.5,.5,.5,1)) for dx,dz in((-.03,-.018),(.04,-.018),(.04,.02),(-.03,.02),(-.03,-.018))] for yy in(my-.03,o.y-.02)]; m.grid(arm if s<0 else [q[::-1] for q in arm])
        # wheels
        wt=TILE[WHEEL_OF[name]]; wx,wy,wr=WHEEL[WHEEL_OF[name]]; N=20
        for xw in(c.xr,c.xf):
            yo=W*.965; yi=yo-c.tw; ri=c.r*.66; P=lambda r,y,n_,col,uvr=None:[m.pt((xw+math.cos(i/N*math.tau)*r,y*s,c.r+math.sin(i/N*math.tau)*r),(math.cos(i/N*math.tau)*n_[0],n_[1]*s,math.sin(i/N*math.tau)*n_[0]),A((wx+math.cos(i/N*math.tau)*(uvr or 0),wy-math.sin(i/N*math.tau)*(uvr or 0)),wt) if uvr else A(side_uv(c,xw,c.r)),col) for i in range(N+1)]
            tyre=(.9,.9,.9,.10); a=P(ri,yo-.012,(.0,1),tyre); b=P(c.r*.95,yo-.004,(.45,1),tyre); d_=P(c.r,yo-.045,(1,.25),tyre); e_=P(c.r,yi,(1,0),tyre); g=lambda q:m.grid(q if s>0 else q[::-1]); g([a,b]); g([b,d_]); g([d_,e_])
            f=P(ri,yo-.012,(-.4,1),(1,1,1,.5),wr); cc=m.pt((xw,(yo-.05)*s,c.r),(0,s,0),A((wx,wy),wt),(1,1,1,.5))
            for i in range(N): m.face(*((cc,f[i+1],f[i]) if s>0 else (cc,f[i],f[i+1])))
    if big:      # an open bed with snow lying in it
        z0,z1=c.deck(-2)-.0,c.deck(-2)-.30; xa,xb=c.x0+.06,c.back-.03; w=W*.80; wo=W*.915; rim=[(c.x0,-wo*.875),(c.x0,wo*.875),(c.back,wo),(c.back,-wo)]; inn=[(xa,-w),(xa,w),(xb,w),(xb,-w)]
        uP=A(top_uv(c,.0,.3)); uB=A(top_uv(c,-2,.5))
        for i in range(4):
            j=(i+1)%4; q=[(*rim[i],z0),(*rim[j],z0),(*inn[j],z0),(*inn[i],z0)]; m.face(*[m.pt(p,(0,0,1),uP) for p in q][::-1]); n=Vector((-(sum(p[0] for p in(inn[i],inn[j]))/2-(xa+xb)/2),-(inn[i][1]+inn[j][1])/2,0)); m.face(*[m.pt(p,n,uB,(.7,.7,.7,1)) for p in((*inn[i],z0),(*inn[j],z0),(*inn[j],z1),(*inn[i],z1))][::-1])
        nx,ny=5,3; rows=[[m.pt((lerp(xa,xb,i/nx),lerp(-w,w,j/ny),z1+.02+.05*math.sin(i*2.1+j*1.7)),(0,0,1),uB,(1,1,1,.75)) for i in range(nx+1)] for j in range(ny+1)]; m.grid(rows)
    # shading direction: smooth over soft edges, sharp over hard ones
    ob=m.build('cars',normals=False); return ob
def lerp3(a,b,t): return tuple(lerp(p,q,t) for p,q in zip(a,b))
def finish_car(ob):
    import bmesh; bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=5e-4); bmesh.ops.dissolve_degenerate(bm,dist=2e-4,edges=bm.edges); bm.to_mesh(ob.data); bm.free(); me=ob.data
    act(ob); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38)); 
    # corner darkness, standing on the ground, kept in the colour; the 4th number says which surface it is
    g=bpy.data.meshes.new('g'); g.from_pydata([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[],[(0,1,2,3)]); go=bpy.data.objects.new('g',g); sc.collection.objects.link(go); others=[o for o in sc.objects if o not in(ob,go)]; [setattr(o,'hide_render',True) for o in others]
    a=me.color_attributes.new('ao','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=a; sc.cycles.samples=96; sc.world.light_settings.distance=1.4; act(ob); sc.render.bake.target='VERTEX_COLORS'; bpy.ops.object.bake(type='AO',target='VERTEX_COLORS'); n=len(me.loops); q=np.empty(n*4,np.float32); me.color_attributes['ao'].data.foreach_get('color',q); C=np.empty(n*4,np.float32); me.color_attributes['c'].data.foreach_get('color',C); q=q.reshape(n,4); C=C.reshape(n,4); C[:,:3]*=np.clip(.22+.78*q[:,:1]*1.12,0,1); me.color_attributes['c'].data.foreach_set('color',C.ravel()); me.color_attributes.remove(me.color_attributes['ao']); me.color_attributes.active_color=me.color_attributes['c']; bpy.data.objects.remove(go); [setattr(o,'hide_render',False) for o in others]; return ob
def light_copy(ob,n):
    o=ob.copy(); o.data=ob.data.copy(); o.name=ob.name+'_far'; sc.collection.objects.link(o); md=o.modifiers.new('d','DECIMATE'); md.ratio=n/tris(ob); act(o); bpy.ops.object.modifier_apply(modifier='d'); return o
P2=(.02,1.); OB=[spruce('spruce_a_far',7.2,3,15,E_=P2),spruce('spruce_b_far',6.2,8,13,1.10,E_=P2),spruce('spruce_c_far',8.6,14,17,.88,E_=P2),spruce('spruce_a',7.2,3,15),spruce('spruce_b',6.2,8,13,1.10),spruce('spruce_c',8.6,14,17,.88),bare('bare_a',7.4,5),bare('bare_b',6.4,12),bush('bush',2),bush('bush_far',2,True)]
for n in ORDER: q=finish_car(car(n)); OB.append(q); OB.append(light_copy(q,230))
print('MODELS',{o.name:tris(o) for o in OB})
bpy.ops.wm.save_as_mainfile(filepath=WORK+'/models.blend',compress=True); export(CORE+'yard.glb',OB)
