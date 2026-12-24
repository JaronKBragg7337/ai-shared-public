# nine ships of The Cosmos as display models on walnut stands, and the courier once at real size
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
def ship(src,k,title,sub,to=11000,posts=(-.22,.24),foot=(.56,.42),lift=.19,view=(-1.15,-1.35,.62),extra=None,size=1024,shelf=512,q=None):
    def f(id):
        A=bring(src); 
        if extra: A+=extra(A)
        A=cull(A,keep=('letters','flank')); A=lean(A,to-900); size_to(A,k); S=stand(A,title,sub,posts=posts,foot=foot,lift=lift)
        finish(id,A+S,size=size,shelf=shelf,ao=.6,ao_dist=.10,view=view,boost={'letters':0,'flank':0,'stand':.45})
    return f
def solid(name,boxes,m):
    k=K(name); k.set((.02,.03,.04),.07,1); [k.prism(p,x0,x1) for p,x0,x1 in boxes]; o=k.build(); o.data.transform(Matrix(((0,1,0,0),(1,0,0,0),(0,0,1,0),(0,0,0,1)))); o.data.flip_normals(); o.data.materials.clear(); o.data.materials.append(m); return o
def meridian(A):
    fy=bounds(A)[0].y; prune(A,lambda a,b,o:max(b[i]-a[i] for i in range(3))<.8 and 5.5<abs(a[0]+b[0])/2<6.5 and (a[1]+b[1])/2-fy<4.8)   # two little boxes that hang in the air beside the nose
    g=mat('pane',(.018,.026,.034),.07,.35); out=[solid('panes',[([(-19.42,7.0),(-12.95,7.0),(-12.95,8.7),(-19.05,8.7)],-4.13,4.13),([(1.5,7.55),(4.1,7.55),(4.1,9.3),(1.5,9.3)],-1.52,2.52)],g)]
    bpy.context.view_layer.update(); T=BVHTree.FromPolygons(*(lambda V,F:(V,F))(*soup(A))); ink=mat('ink',(.018,.024,.030),.55); red=mat('orange',(.56,.125,.026),.5)
    for s in(-1,1):
        x=max(abs((T.ray_cast(Vector((s*30,y,3.95)),Vector((-s,0,0)))[0] or Vector((0,0,0))).x) for y in np.linspace(-6.5,6.5,40))+.03; f='+x' if s>0 else '-x'; y0=1.4 if s<0 else -4.6
        out.append(words('MERIDIAN',1.25,side(s*x,y0,3.95,f),ink,'flank','LEFT'))
        for z0,L in((4.12,2.6),(3.72,1.8)): k=K('flank'); k.set((.56,.125,.026),.5); y1=y0+s*5.9; k.poly([(s*x,y1,z0-.13),(s*x,y1+s*L,z0-.13),(s*x,y1+s*L,z0+.13),(s*x,y1,z0+.13)],toward=(s*99,y1,z0)); o=k.build(); o.data.materials.clear(); o.data.materials.append(red); out.append(o)
    return out
def soup(A):
    V=[];F=[]
    for o in A: b=len(V); V+=[tuple(v.co) for v in o.data.vertices]; F+=[[b+i for i in p.vertices] for p in o.data.polygons]
    return V,F
def real(id):
    A=bring('couriersit'); A=cull(A); A=lean(A,11500); size_to(A,1)
    finish(id,A,size=2048,shelf=1024,ao=.55,ao_dist=1.2,view=(-1.1,-1.4,.5))
if __name__=='__main__': run({
 'cosmos-courier':ship('courier',.1,'WAYFARER','COURIER  1:10'),
 'cosmos-raider':ship('raider',1/16,'SHRIKE','RAIDER  1:16'),
 'cosmos-meridian':ship('meridian',.05,'MERIDIAN','HOME SHIP  1:20',extra=meridian),
 'cosmos-hauler':ship('hauler',.05,'DRAYMAN','HAULER  1:20'),
 'cosmos-lifeboat':ship('lifeboat',.2,'SKIFF','LIFEBOAT  1:5'),
 'cosmos-liner':ship('liner',.02,'ARES','PASSENGER LINER  1:50'),
 'cosmos-kestrel':ship('kestrel',1/28,'KESTREL','DESCENT TRANSPORT  1:28'),
 'cosmos-long-haul':ship('longhaul',.0125,'LONG HAUL','ORE AND WATER TRAIN  1:80',posts=(-.43,.42),foot=(.96,.8)),
 'cosmos-line-marshal':ship('marshal',.05,'LINE MARSHAL','ESCORT  1:20'),
 'cosmos-courier-real':real})
