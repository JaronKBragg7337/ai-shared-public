# The Road's white oaks: standing, young, sawn, and what is left on the ground
from m_cards import *
from m_road import rd,P_
from mathutils import noise as mn
TW=TEXDIR+'twigs.webp'; OL=TEXDIR+'oakleaf.webp'
R1={'twigs':(TW,None,(0,.5,.5,1),(1.15,1.05,1.0)),'oakleaf':(OL,None,(.5,.5,1,1),(1.1,1.05,1.0))}
def ground(r,h=.30,rise=.30,seg=40,base=True):
    """a round oak board with a low mound of leaf litter, for a model tree"""
    k=K('ground'); 
    if base: k.tex('oak',(1.05,.95,.80)); k.lathe([(0,-h-.25),(r-.1,-h-.25),(r,-h-.15),(r,-h+.02),(r-.1,-h+.12),(r*.93,-h+.12)],seg=seg,smooth=False)
    k.tex('leaves',(1.0,.72,.45)); P=[(r*.93,-h+.12),(r*.80,-h+.12+rise*.35),(r*.5,-h+.12+rise*.7),(r*.2,-h+.12+rise),(0,-h+.12+rise*1.05)]; k.lathe(P,seg=seg); return k.build()
def tree(node,scale,base=0,**kw):
    def f(id):
        o=rd(node,f='trees')[0]; cards={}
        for n in ('twigs','oakleaf'):
            if any(m and m.name.startswith(n) for m in o.data.materials): q=split_mat(o,[n]); q.name=n; cards[n]=[q]
        S_=[o]+([ground(base)] if base else []); rk_materials(boost={'oak':(1.62,1.58,1.5),'leaves':(1.5,1.5,1.5)}); finish_cards(id,S_,cards,R1,scale=scale,**kw)
    return f
def log(id,bare=False,r0=.33,r1=.295,L=3.2,seg=40,rings=22,scar=5):
    R=random.Random(scar); k=K('log'); knots=[(R.uniform(.3,L-.3),R.uniform(0,6.28),R.uniform(.05,.085)) for _ in range(4 if not bare else 5)]
    def P(i,j,s=1):
        a=i/seg*math.tau; y=-L/2+L*j/rings; r=r0+(r1-r0)*j/rings; r*=1+.030*math.sin(a*2+1.1)+.018*math.sin(a*3+y*.6)
        r+=(0 if bare else .010*(1 if i%2 else -1)*(.6+.8*abs(mn.noise((i*.9,y*2.2,3)))))+.012*mn.noise((math.cos(a)*1.4,math.sin(a)*1.4,y*.9))
        for ky,ka,kr in knots:
            d=math.hypot((y+L/2-ky),((a-ka+math.pi)%math.tau-math.pi)*r); r+=.030*math.exp(-(d/kr)**2)
        cx=.018*math.sin(y*1.1); return (cx+r*s*math.cos(a),y,r*s*math.sin(a))
    if bare: k.tex('oak',(1.12,.94,.70))
    else: k.tex('bark',(1.08,1.0,.92))
    n=round(math.tau*r0/1.1*1.0) or 1
    for j in range(rings):
        for i in range(seg):
            y0,y1=L*j/rings/1.1,L*(j+1)/rings/1.1; T=(lambda i,y:(i/seg*2,y)) if not bare else (lambda i,y:(i/seg*1.7,y*.9)); k.poly([P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)],uv=[T(i,y0),T(i+1,y0),T(i+1,y1),T(i,y1)],away=(0,-L/2+L*(j+.5)/rings,0),smooth=True)
    for s,j in ((-1,0),(1,rings)):
        y=s*L/2; k.tex('logend',(1.12,.98,.78)); pts=[P(i,j,1.0) for i in range(seg)]; c=(0,y,0); k.poly([(p[0],y,p[2]) for p in pts],uv=[(.5+(.495 if not bare else .45)*math.cos(i/seg*math.tau),.5+(.495 if not bare else .45)*math.sin(i/seg*math.tau)) for i in range(seg)],toward=(0,s*9,0))
    # the mill's paint dot and a stamped tag on the butt end
    k.set((.06,.18,.55),.6); k.lathe([(.055,0),(0,-.0015)],.09,-L/2-.0012,.08,14,'y'); k.set((.80,.78,.70),.4); k.box(-.10,-L/2-.002,-.12,.07,.003,.045)
    o=k.build(); rk_materials(boost={'oak':(1.62,1.58,1.5)}); finish(id,[o],size=1024,shelf=512,view=(-1.3,-1.1,.55),ao_dist=.2,tris_max=3000)
def stump(id):
    R=random.Random(8); k=K('stump'); seg=48; H=.36; prof=[(.62,-.02),(.56,.03),(.49,.09),(.44,.16),(.41,.25),(.395,H)]
    root=lambda a: .55+.45*max(0,math.sin(a*2.5+.7))**2
    def P(i,j,s=1):
        a=i/seg*math.tau; r,z=prof[j]; f=max(0,1-z/.20); r=.395+(r-.395)*root(a)*1.5+ (0.010*(1 if i%2 else -1)); r*=1+.03*math.sin(2*a+.4); return (r*s*math.cos(a),r*s*math.sin(a),z)
    k.tex('bark',(1.05,1.0,.92))
    for j in range(len(prof)-1):
        for i in range(seg): z0,z1=prof[j][1]/1.1,prof[j+1][1]/1.1; k.poly([P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)],uv=[(i/seg*2.3,z0),((i+1)/seg*2.3,z0),((i+1)/seg*2.3,z1),(i/seg*2.3,z1)],away=(0,0,prof[j][1]),smooth=True)
    J=len(prof)-1; T=[P(i,J) for i in range(seg)]
    # the felling cuts: a flat back cut, a step of torn hinge wood, the lower notch in front
    hy=-.13; up=lambda p:(p[0],p[1],H if p[1]>=hy else H-.055)
    uv=lambda p:(.5+p[0]/.84,.5+p[1]/.84); back=[p for p in T if p[1]>=hy]; front=[p for p in T if p[1]<hy]; xs=sorted([p[0] for p in back if p[1]<hy+.06]); xl,xr=xs[0],xs[-1]
    k.tex('logend',(1.12,.98,.78)); back.sort(key=lambda p:math.atan2(p[1]-.05,p[0])); front.sort(key=lambda p:math.atan2(p[1]+.2,p[0]))
    k.poly([(p[0],p[1],H) for p in T],uv=[uv(p) for p in T],toward=(0,0,9))
    k.tex('roughwood',(1.7,1.35,.9)); n=22
    for i in range(n): x=-.33+.66*i/(n-1); h=R.uniform(.015,.075); w=.030; k.poly([(x-w/2,hy-.012,H),(x+w/2,hy-.012,H),(x+R.uniform(-.01,.01),hy,H+h)],toward=(x,-9,H)); k.poly([(x-w/2,hy+.014,H),(x+w/2,hy+.014,H),(x+R.uniform(-.01,.01),hy,H+h)],toward=(x,9,H)); k.box(x,hy,H-.002,w,.026,R.uniform(.004,.02))
    m=bpy.data.materials.new('wedge'); flat('wedge',(.95,.33,.02),.45); k.mat='wedge'; k.c=(1,1,1,1); k.poly([(-.05,.10,H+.002),(.05,.10,H+.002),(.05,.27,H+.030),(-.05,.27,H+.030)],toward=(0,0,9)); [k.poly([(s*.05,.10,H+.002),(s*.05,.27,H+.002),(s*.05,.27,H+.030)],toward=(s*9,.2,H)) for s in (-1,1)]; k.poly([(-.05,.27,H),(.05,.27,H),(.05,.27,H+.030),(-.05,.27,H+.030)],toward=(0,9,H))
    k.tex('leaves',(1.0,.72,.45)); k.lathe([(.98,0),(.90,.018),(.70,.045),(.45,.07)],seg=36)
    o=k.build(); rk_materials(boost={'leaves':(1.5,1.5,1.5)}); finish(id,[o],size=1024,shelf=512,view=(-.9,-1.4,.95),ao_dist=.15)
def brush(id):
    a=rd('brush','stump',f='trees')
    b=next(o for o in a if o.name.startswith('brush')); [bpy.data.objects.remove(o) for o in a if o!=b]
    import w_common; q=split_mat(b,['twigs']); 
    # more limbs than the game's pile, so it stands up to a close look
    k=K('limbs'); R=random.Random(12); k.tex('bark',(1.0,.96,.9))
    for i in range(24):
        a_=R.uniform(0,6.28); el=R.uniform(.02,.4); L=R.uniform(1.4,3.0); r=R.uniform(.03,.075); p=Vector((R.uniform(-1.2,1.2),R.uniform(-.8,.8),R.uniform(.05,.55))); d=Vector((math.cos(a_)*math.cos(el),math.sin(a_)*math.cos(el),math.sin(el)*(.6))); p-=d*L*.4; p.z=max(p.z,r)
        for s in range(5): e=p+d*L/5; r2=r*.86; k.cyl(p,e,r,r2,8,caps=(s==0 or s==4),capmat='logend'); p=e; r=r2; d=(d+Vector((R.gauss(0,.10),R.gauss(0,.10),R.gauss(0,.05)))).normalized(); 
        if p.z<.03: p.z=.03
    c=K('tw'); 
    from mathutils import Matrix as Mx
    for i in range(16):
        p=Vector((R.uniform(-1.3,1.3),R.uniform(-.9,.9),R.uniform(.15,.6))); a_=R.uniform(0,6.28); d=Vector((math.cos(a_),math.sin(a_),R.uniform(.1,.8))).normalized(); s_=d.cross(Vector((0,0,1))).normalized()*R.uniform(.6,.9); L=R.uniform(1.3,1.9); c.mat='twigs' if i%3 else 'oakleaf'; c.c=(1,1,1,1); 
        if i%3==0: s_*=.6; L*=.55
        c.poly([p-s_,p+s_,p+s_+d*L,p-s_+d*L],uv=[(0,0),(1,0),(1,1),(0,1)])
    co=c.build(merge=False)
    bake_in([b,q]); lo_=min(v.co.z for v in b.data.vertices); [o.data.transform(Matrix.Translation((0,0,-max(lo_,-.4)))) for o in (b,q)]
    for o in (q,co):
        for v in o.data.vertices: v.co.z=max(v.co.z,.02)
    lf=split_mat(co,['oakleaf']); kb=k.build()
    for o in (b,kb):
        for v in o.data.vertices: v.co.z=max(v.co.z,.0)
    sol=[b,kb]; rk_materials(); finish_cards(id,sol,{'twigs':[q,co],'oakleaf':[lf]},R1,view=(-1.0,-1.4,.6),tris_solid=2300)
if __name__=='__main__': run({'road-white-oak':tree('tree1',1/12,3.6,view=(-.9,-1.5,.35)),'road-white-oak-open':tree('tree0',1/12,3.6,view=(-.9,-1.5,.35)),'road-oak-sapling':tree('sapling',1,view=(-.9,-1.5,.35)),
 'road-saw-log':log,'road-saw-log-bare':lambda id:log(id,True,.315,.285,scar=9),'road-stump':stump,'road-brush-pile':brush})
