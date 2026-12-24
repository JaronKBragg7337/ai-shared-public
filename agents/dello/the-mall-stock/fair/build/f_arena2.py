# The Arena's plank wall and plank ramp, real size (zones.json: wall 3 x 1 x .4 m, ramp 3.6 x 2 x 1.1 m), paint on them like after a game
from f_mats import *
from mathutils import noise as mn
def plankmat(name,tint,off,rot=(0,0,0),tex='roughwood',scale=1.15,gain=1.5):
    s=M_(name); f=(RT if os.path.exists(RT+tex+'.webp') else KT)+tex+'.webp'; c=s.n('TexCoord').outputs['Object']; m=s.n('Mapping',{0:c,'Location':off,'Scale':(scale,)*3,'Rotation':[math.radians(q) for q in rot]}).outputs[0]
    t=s.n('TexImage',{0:m},projection='BOX',projection_blend=.1); t.image=bpy.data.images.load(f,check_existing=True); q=s.mix(1,t.outputs[0],[v*gain for v in tint],'MULTIPLY'); q=s.mix(s.math('MULTIPLY',s.edge(.006),.35),q,(.62,.47,.30)); d=s.ramp(s.noise(4,6,rough=.7),.5,.8,0,.35); q=s.mix(d,q,(.16,.11,.07)); return s.put(q,.82,0,bump=t.outputs[0],h=.003)
def mats(rot):
    T=((1.0,.80,.55),(1.12,.90,.63),(.90,.70,.47),(1.05,.82,.52)); [plankmat('p%d'%i,t,(i*.37,i*.61,i*.23),rot) for i,t in enumerate(T)]; plankmat('fr',(.82,.62,.42),(.2,.9,.4),rot); metal('nail',(.34,.34,.35),.5,.3,60); paint('orange',(.92,.22,.02),.22,tone=.06); paint('blue',(.02,.16,.70),.22,tone=.06); cloth('grit',(.035,.035,.038),scale=9,gain=.6)
def splat(m,c,r,ax,seed,th=.006,drip=1):
    """a burst of paint lying on a face: ax = (right, up, out) unit vectors"""
    R=random.Random(seed); A,B,N=[Vector(q) for q in ax]; c=Vector(c); n=36; rr=[]
    ph=[R.uniform(0,6.28) for _ in range(4)]
    for i in range(n): a=i/n*math.tau; rr.append(r*(.62+.16*math.sin(a*5+ph[0])+.12*math.sin(a*8+ph[1])+.10*math.sin(a*13+ph[2])+R.uniform(-.05,.05)))
    V_=[c+N*th]; F=[]
    for k,(s,h) in enumerate(((.55,1.0),(.92,.8),(1.0,-.2))):
        for i in range(n): a=i/n*math.tau; V_.append(c+(A*math.cos(a)+B*math.sin(a))*rr[i]*s+N*th*h)
    F=[(0,1+i,1+(i+1)%n) for i in range(n)]
    for k in range(2):
        for i in range(n): a=1+k*n+i; b=1+k*n+(i+1)%n; F.append((a,a+n,b+n,b))
    me=bpy.data.meshes.new('sp'); me.from_pydata([tuple(v) for v in V_],[],F if A.cross(B).dot(N)>0 else [f[::-1] for f in F]); me.uv_layers.new(name='uv'); [setattr(p,'use_smooth',True) for p in me.polygons]; me.materials.append(bpy.data.materials[m]); o=bpy.data.objects.new('sp',me); bpy.context.scene.collection.objects.link(o); out=[o]
    M=Matrix((A,B,N)).transposed().to_4x4()
    def dot(p,sx,sy): q=ball(m,(0,0,0),(sx,sy,th*.9),10,6); q.data.transform(Matrix.Translation(p)@M); out.append(q)
    for i in range(9): a=R.uniform(0,6.28); d=r*R.uniform(1.0,1.9); s=r*R.uniform(.05,.13); p=c+(A*math.cos(a)+B*math.sin(a))*d; dot(p,s,s*R.uniform(.9,1.5))
    if drip:
        for i in range(3): x=R.uniform(-.45,.45)*r; L=r*R.uniform(.9,2.0); dot(c+A*x-B*(r*.4+L*.5),r*.065,L*.55); dot(c+A*x-B*(r*.4+L*1.03),r*.10,r*.13)
    return out
def nails(P,out,r=.009):
    def f(k):
        for p in P:
            q=Vector(p); k.cyl(q-Vector(out)*.004,q+Vector(out)*.0035,r,r*.8,seg=8)
    return O('nail',f,smooth=0)
def wall(id):
    mats((0,0,0)); R=random.Random(4); o=[]; W,H,D=3.0,1.0,.40; n=7; h=(H-.045)/n
    for s in(-1,1):                    # planks on both faces, each a little out of line
        for i in range(n):
            j=R.uniform(-.006,.006); e=R.uniform(-.018,.018); o.append(O('p%d'%((i*3+(s>0))%4),lambda k:k.box(e,s*(D/2-.014)+j*.6,i*h+.003,W-.012-abs(e)*2,.028,h-.006,.004),bev=0,smooth=0))
        P=[(x,s*(D/2+.002),i*h+h*q) for x in(-W/2+.09,-W/6,W/6,W/2-.09) for i in range(n) for q in(.3,.7)]; o.append(nails(P,(0,s,0)))
    o.append(O('fr',lambda k:[k.box(x,0,0,.09,D-.06,H-.05,.004) for x in(-W/2+.075,-W/6,W/6,W/2-.075)],smooth=0)); o.append(O('p1',lambda k:k.box(0,0,H-.042,W+.05,D+.05,.042,.007),smooth=0)); o.append(nails([(x,y,H) for x in(-W/2+.09,-W/6,W/6,W/2-.09) for y in(-.12,.12)],(0,0,1)))
    # the two braces behind it, and a foot for each
    for x in(-W/2+.17,W/2-.17): o.append(O('fr',lambda k:k.beam((x,D/2+.012,.86),(x,D/2+.40,.045),.08,.075,up=(0,-1,0)),smooth=0,bev=.004)); o.append(O('fr',lambda k:k.box(x,D/2+.24,0,.085,.50,.055,.004),smooth=0)); o.append(O('nail',lambda k:k.cyl((x,D/2+.045,.82),(x,D/2+.065,.835),.016,seg=6),smooth=0))
    X=(1,0,0); Z=(0,0,1); F_=(0,-1,0); y=-D/2-.0005
    o+=splat('orange',(-.78,y,.62),.125,(X,Z,F_),3); o+=splat('orange',(.34,y,.36),.085,(X,Z,F_),8); o+=splat('orange',(1.10,y,.74),.10,(X,Z,F_),12); o+=splat('blue',(-.20,y,.80),.075,(X,Z,F_),5); o+=splat('orange',(.70,-.05,H+.0005),.09,(X,(0,1,0),Z),15,drip=0); o+=splat('blue',(.55,D/2+.0005,.58),.11,((-1,0,0),Z,(0,1,0)),21); o+=splat('blue',(-.62,D/2+.0005,.40),.08,((-1,0,0),Z,(0,1,0)),25)
    finish(id,o,size=1024,shelf=512,q=78,view=(-.8,-1.5,.55),ao_dist=.12,ao=.6,cs=8)
def ramp(id):
    mats((0,0,90)); R=random.Random(9); L,W,H=3.6,2.0,1.1; a=math.atan2(H,L); S=math.hypot(L,H); o=[]; M=T_(0,L/2,0)@Rx(-math.degrees(a))         # low end at the front (+y -> -y is up?): rises toward the back
    M=T_(0,-L/2,0)@Rx(math.degrees(a)); n=9; w=W/n
    for i in range(n):                  # the deck: long boards up the slope
        x=-W/2+w*(i+.5); q=O('p%d'%(i*3%4),lambda k:k.box(x,S/2,-.036+R.uniform(-.002,.002),w-.007,S-.004-R.uniform(0,.02),.036,.004),smooth=0); move(q,M); o.append(q)
    q=nails([(-W/2+w*(i+.5)+e,y,0) for i in range(n) for y in(.10,S*.36,S*.66,S-.08) for e in(-.06,.06)],(0,0,1)); move(q,M); o.append(q)
    for j in range(7): y=S*(.13+.125*j); q=O('grit',lambda k:k.box(0,y,.0,W-.16,.055,.006,.002),smooth=0); move(q,M); o.append(q)                # grip strips
    q=O('fr',lambda k:k.box(0,.018,-.040,W,.036,.052,.004),smooth=0); move(q,M); o.append(q)
    plankmat('s0',(1.0,.80,.55),(.1,.3,.5),(0,0,90)); plankmat('s1',(.88,.69,.47),(.7,.2,.9),(0,0,90)); m=.040/math.cos(a)
    for s in(-1,1):                     # both cheeks: boards laid level, cut to the slope
        x0,x1=(s*(W/2-.036),s*(W/2-.006)) if s>0 else (-(W/2-.006),-(W/2-.036)); b=5; hh=(H-m)/b
        for i in range(b):
            z0,z1=i*hh+.002,(i+1)*hh-.004; yf=lambda z:-L/2+(z+m)*L/H; P=[(yf(z0),z0),(L/2-.004,z0),(L/2-.004,z1),(min(yf(z1),L/2-.004),z1)]
            def f(k):
                for X_,away in((x0,-1),(x1,1)): k.poly([(X_,y,z) for y,z in P],toward=(X_+away*9,0,z0))
                for q in range(4): (y0,za),(y1,zb)=P[q],P[(q+1)%4]; k.poly([(x0,y0,za),(x1,y0,za),(x1,y1,zb),(x0,y1,zb)],away=(0 if 1 else 0,sum(p[0] for p in P)/4,sum(p[1] for p in P)/4))
            o.append(O('s%d'%(i%2) if i%2 else 'p%d'%(i%4),f,smooth=0,bev=.003))
        o.append(nails([(s*(W/2-.004),y,z) for y in(L/2-.10,L/2-1.15,L/2-2.2) for z in[hh*(i+q) for i in range(b) for q in(.32,.68)] if z+m+.05<(y+L/2)*H/L],(s,0,0)))
    o.append(O('fr',lambda k:[k.box(x,L/2-.05,0,.09,.09,H-.055,.004) for x in(-W/2+.09,0,W/2-.09)],smooth=0)); o.append(O('p2',lambda k:[k.box(0,L/2-.012,z,W-.02,.024,.16,.003) for z in(.10,.50,.86)],smooth=0)); o.append(nails([(x,L/2+.0,z) for x in(-W/2+.09,0,W/2-.09) for z in(.14,.22,.54,.62,.90,.98)],(0,1,0)))
    o.append(O('fr',lambda k:[(k.beam((x,-L/2+.35,.045),(x,L/2-.1,.045),.06,.09),) for x in(-.45,.45)],smooth=0))
    up=M.to_3x3(); X=(1,0,0); U=tuple(up@Vector((0,1,0))); N=tuple(up@Vector((0,0,1))); P=lambda x,y:tuple(M@Vector((x,y,.0008)))
    o+=splat('blue',P(-.42,1.06),.13,(X,U,N),3); o+=splat('blue',P(.55,2.05),.10,(X,U,N),6); o+=splat('orange',P(.10,2.92),.09,(X,U,N),9); o+=splat('blue',P(.70,.62),.07,(X,U,N),14); o+=splat('blue',(-W/2+.0055,.78,.44),.11,((0,-1,0),(0,0,1),(-1,0,0)),17); o+=splat('orange',(W/2-.0055,1.05,.50),.10,((0,1,0),(0,0,1),(1,0,0)),19)
    finish(id,o,size=1024,shelf=512,q=78,view=(-1.25,-1.25,.62),ao_dist=.2,ao=.6,cs=8)
if __name__=='__main__': run({'arena-low-wall':wall,'arena-ramp':ramp})
