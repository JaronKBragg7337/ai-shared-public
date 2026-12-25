# Canal Street: the building of it. blender -b --python street.py -- [fast]   writes out/canal.blend + street.json
# Plan axes: x east, y north, z up, metres (plan.json). The sidewalk is at z = -0.96, the road 15 cm lower, her room at 2.7.
import sys,os,json,math,random,time; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import bpy,bmesh,numpy as np; import rk; from rk import *
T0=time.time(); OUT=HERE+'/../../site/lab/the-defender-3d/a/canal/'; W_=HERE+'/../out/'; TX=HERE+'/../tex/'; ART=json.load(open(TX+'art.json')); SHELF=HERE+'/../../../the-mall/site/mall/assets/shelf/'
TILE.update(grass=2.2,brick=1.15,ashlar=1.9,asphalt=3.2,walk=3.4,floor=1.9,paper=.62)
G0=-.96; RD=-1.11; reset(); sc=bpy.context.scene; rng=random.Random(11); NODES=['','door_shop','door_street','door_room','cal_shop','cal_room','lamp_tag','glasses_case','south']; HINGE={}
class KT(K):
    """the shape kit, plus: every face remembers which moving piece it belongs to"""
    def __init__(s,n): super().__init__(n); s.tag=0; s.tags=[]
    def poly(s,*a,**k): super().poly(*a,**k); s.tags.append(s.tag)
    def build(s): 
        o=super().build(merge=False); a=o.data.attributes.new('tag','INT','FACE'); a.data.foreach_set('value',s.tags); return o
P={n:KT(n) for n in('canal','town','room','shop','back')}; B=P['canal']; LAMPS=[]; EXTRA={n:[] for n in P}; SOLID=[]; FLOOR=[]; SPOT={}
class use:
    def __init__(s,n): s.n=n
    def __enter__(s): global B; s.o=B; q=P[s.n]; s.st=q.stack; q.stack=list(B.stack); B=q; return q
    def __exit__(s,*a): global B; B.stack=s.st; B=s.o
class node:
    def __init__(s,n): s.i=NODES.index(n)
    def __enter__(s): s.o=B.tag; s.b=B; B.tag=s.i
    def __exit__(s,*a): s.b.tag=s.o
P3=lambda x,y,z=0:B.stack[-1]@Vector((x,y,z)); r3=lambda v:round(float(v),3)
def solid(x0,x1,y0,y1): SOLID.append([r3(min(x0,x1)),r3(max(x0,x1)),r3(min(y0,y1)),r3(max(y0,y1))])
def solidL(x0,x1,y0,y1): a,b=P3(x0,y0),P3(x1,y1); solid(a.x,b.x,a.y,b.y)
def vc(c,r=.6,m=0): B.set(c,r,m)
def uvart(n,fx,fy): x,y,w,h=ART['R'][n]; W,H=ART['size']; return ((x+.5+fx*(w-1))/W,1-(y+.5+(1-fy)*(h-1))/H)
def art(n,q,mat='art',tint=(1,1,1),part=(0,0,1,1),toward=None):
    """a picture on four corners: bottom left, bottom right, top right, top left, as you look at it"""
    B.tex(mat,tint); a,b,c,d=part; B.poly(q,uv=[uvart(n,a,b),uvart(n,c,b),uvart(n,c,d),uvart(n,a,d)],toward=toward)
def quad(x0,x1,z0,z1,y=0): return [(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)]
def wall(a,b,z0,z1,paint,toward,holes=()):
    a,b=Vector((*a,0)),Vector((*b,0)); L=(b-a).length; d=(b-a)/L; xs=sorted({0,L,*[h for q in holes for h in q[:2]]}); zs=sorted({z0,z1,*[h for q in holes for h in q[2:4]]}); paint()
    for c,e in zip(zs,zs[1:]):
        run=None
        for i,j in list(zip(xs,xs[1:]))+[(None,None)]:      # join pieces in a row, so there are fewer of them
            solid_=i is not None and not any(q[0]<(i+j)/2<q[1] and q[2]<(c+e)/2<q[3] for q in holes)
            if solid_: run=(run[0],j) if run else (i,j)
            elif run: p,q=a+d*run[0],a+d*run[1]; B.poly([(p.x,p.y,c),(q.x,q.y,c),(q.x,q.y,e),(p.x,p.y,e)],toward=(*toward,(c+e)/2)); run=None
def mold(prof,x0,x1,caps=True):
    """a profile [(out,z)...] from bottom to top, run along x; out = how far it stands from the wall toward the street"""
    for (o0,z0),(o1,z1) in zip(prof,prof[1:]): m=Vector(((x0+x1)/2,-(o0+o1)/2,(z0+z1)/2)); nn=Vector((0,-(z1-z0),-(o1-o0))); B.poly([(x0,-o0,z0),(x1,-o0,z0),(x1,-o1,z1),(x0,-o1,z1)],toward=m+nn.normalized())
    if caps:
        for x,s in((x0,-1),(x1,1)): B.poly([(x,-o,z) for o,z in prof]+[(x,0,prof[-1][1]),(x,0,prof[0][1])],toward=(x+s*9,-.05,prof[0][1]))
# ------------------------------------------------------------------ colours of the street
RED=(1.02,.62,.52); DRED=(.82,.47,.41); TAN=(1.25,1.02,.78); BROWN=(.74,.55,.45); CREAMB=(1.55,1.42,1.18); GREYB=(.92,.90,.86); LIME=(1.0,.99,.96); PALE=(1.12,1.10,1.05)
STONE=(.56,.51,.42); DSTONE=(.42,.38,.31); WHITE=(.72,.69,.62); GREEN=(.040,.095,.070); NAVY=(.045,.065,.105); OX=(.20,.045,.035); BLACK=(.022,.023,.025); BRONZE=(.12,.085,.05); CREAM=(.70,.62,.47); IRON=(.035,.042,.040)
def window(x,z,w,h,frame=WHITE,lintel='stone',sillc=STONE,pic=None,brick=RED,mat='brick',deep=.13):
    """a sash window in a wall opening; pic = dim1..3 or lit1..3"""
    y=deep; c=(x+w/2,-9,z+h/2); B.tex(mat,tuple(v*.62 for v in brick)); B.poly([(x,0,z),(x,y,z),(x,y,z+h),(x,0,z+h)],toward=(x+w/2,y/2,z+h/2)); B.poly([(x+w,0,z),(x+w,y,z),(x+w,y,z+h),(x+w,0,z+h)],toward=(x+w/2,y/2,z+h/2)); B.poly([(x,0,z+h),(x+w,0,z+h),(x+w,y,z+h),(x,y,z+h)],toward=(x+w/2,y/2,z))
    f=.055; vc(frame,.55); X0,X1,Z0,Z1=x,x+w,z,z+h; i=(X0+f,X1-f,Z0+f*1.2,Z1-f); yy=y-.045
    for q in(((X0,Z0),(X1,Z0),(i[1],i[2]),(i[0],i[2])),((X1,Z0),(X1,Z1),(i[1],i[3]),(i[1],i[2])),((X1,Z1),(X0,Z1),(i[0],i[3]),(i[1],i[3])),((X0,Z1),(X0,Z0),(i[0],i[2]),(i[0],i[3]))): B.poly([(a,yy,b) for a,b in q],toward=c)
    zm=(z+h/2); 
    for a,b,p,q in(((i[0],i[2]),(i[1],i[2]),y,1),((i[1],i[2]),(i[1],i[3]),y,1),((i[0],i[2]),(i[0],i[3]),y,1)): B.poly([(a[0],yy,a[1]),(b[0],yy,b[1]),(b[0],p,b[1]),(a[0],p,a[1])],toward=((i[0]+i[1])/2,yy,zm))
    B.box((X0+X1)/2,y-.028,zm-.022,w-2*f,.05,.044,0,'+y,-x,+x'); pic=pic or rng.choice(['dim1','dim2','dim3','dim2','dim1']); m='lit' if pic.startswith('lit') else 'pane'; art(pic,quad(i[0],i[1],i[2],zm,y-.012),m,part=(0,0,1,.5),toward=c); art(pic,quad(i[0],i[1],zm,i[3],y),m,part=(0,.5,1,1),toward=c)
    vc(sillc,.85); B.box(x+w/2,-.035,z-.11,w+.24,.16,.11,.012,'+y')
    if lintel=='stone': B.box(x+w/2,-.012,z+h,w+.36,.06,.24,.01,'+y')
    elif lintel=='arch':
        n=7; R=w*.75; a0=math.asin((w/2+.12)/R); cz=z+h-R*math.cos(math.asin(w/2/R)); P_=[(x+w/2+R*math.sin(t),cz+R*math.cos(t)) for t in np.linspace(-a0,a0,n+1)]; Q=[(x+w/2+(R+.26)*math.sin(t),cz+(R+.26)*math.cos(t)) for t in np.linspace(-a0,a0,n+1)]
        for k in range(n): o=-.03 if k!=n//2 else -.06; vc([STONE,DSTONE][k%2] if k!=n//2 else STONE,.85); B.poly([(P_[k][0],o,P_[k][1]),(P_[k+1][0],o,P_[k+1][1]),(Q[k+1][0],o,Q[k+1][1]),(Q[k][0],o,Q[k][1])],toward=c); B.poly([(Q[k][0],o,Q[k][1]),(Q[k+1][0],o,Q[k+1][1]),(Q[k+1][0],0,Q[k+1][1]),(Q[k][0],0,Q[k][1])],toward=(x+w/2,-.1,z+h+9)); B.poly([(P_[k][0],o,P_[k][1]),(P_[k+1][0],o,P_[k+1][1]),(P_[k+1][0],0,P_[k+1][1]),(P_[k][0],0,P_[k][1])],toward=(x+w/2,-.1,z-9))
    elif lintel=='hood': mold([(0,z+h+.02),(.05,z+h+.05),(.05,z+h+.20),(.13,z+h+.27),(.13,z+h+.32),(0,z+h+.36)],x-.16,x+w+.16)
def cornice(w,z,kind,col):
    vc(col,.75)
    if kind=='tin':
        mold([(0,z),(.06,z+.02),(.06,z+.12),(.10,z+.16),(.10,z+.50),(.16,z+.56),(.40,z+.62),(.44,z+.66),(.44,z+.76),(.50,z+.84),(.50,z+.88),(.02,z+.94)],0,w); n=max(3,round(w/.62)); 
        for i in range(n+1): x=.16+(w-.32)*i/n; B.box(x,-.25,z+.22,.13,.30,.38,.02,'+y,+z')
        for i in range(n): x=.16+(w-.32)*(i+.5)/n; vc(tuple(v*.86 for v in col),.8); B.poly(quad(x-.16,x+.16,z+.22,z+.44,-.103),toward=(x,-9,z))
    elif kind=='stone': mold([(0,z),(.05,z),(.05,z+.16),(.12,z+.24),(.24,z+.30),(.24,z+.40),(.0,z+.46)],0,w); 
    elif kind=='brick':
        pass
def upper(w,z0,z1,n,tint,mat='brick',ww=1.02,wh=1.85,floors=1,lintel='stone',frame=WHITE,lits={},corn='tin',ccol=STONE,sill=STONE,skip={},pil=False,first=0,par=.55):
    """the floors above the shops: n windows a floor, then the cornice. lits {(floor,i):'lit1'}. skip: openings somebody else fills"""
    fh=(z1-z0)/floors; H=[]; Wn=[]
    for f in range(floors):
        for i in range(n):
            x=w*(i+.5)/n-ww/2; z=z0+f*fh+first+(fh-wh)*.44
            if (f,i) in skip:
                if skip[(f,i)]: H.append(skip[(f,i)])
            else: H.append((x,x+ww,z,z+wh)); Wn.append((x,z,(f,i)))
    top=z1+par; wall((0,0),(w,0),z0,top,lambda:B.tex(mat,tint),(w/2,-9),H)
    for x,z,k in Wn: window(x,z,ww,wh,frame,lintel,sill,lits.get(k),tint,mat)
    if pil:
        for x in(.22,w-.22): B.tex(mat,tuple(v*1.06 for v in tint)); B.box(x,-.05,z0,.44,.10,top-z0-.3,0,'+y,-z')
    if corn: cornice(w,top-(.5 if corn=='tin' else .3),corn,ccol)
    return top
def bulk(x0,x1,z0,z1,y,col,n=None):
    n=n or max(1,round((x1-x0)/.8)); vc(col,.5); c=(x1-x0)/n; T=((x0+x1)/2,-9,(z0+z1)/2); m=.075
    for i in range(n):
        a,b=x0+i*c,x0+(i+1)*c; R=[(a,z0),(b,z0),(b,z1),(a,z1)]; I=[(a+m,z0+m),(b-m,z0+m),(b-m,z1-m),(a+m,z1-m)]
        for k in range(4): j=(k+1)%4; B.poly([(R[k][0],y,R[k][1]),(R[j][0],y,R[j][1]),(I[j][0],y,I[j][1]),(I[k][0],y,I[k][1])],toward=T)
        J=[(I[0][0]+.02,I[0][1]+.02),(I[1][0]-.02,I[1][1]+.02),(I[2][0]-.02,I[2][1]-.02),(I[3][0]+.02,I[3][1]-.02)]
        for k in range(4): j=(k+1)%4; vc(tuple(v*(1.3,.7,.5,.7)[k] for v in col),.5); B.poly([(I[k][0],y,I[k][1]),(I[j][0],y,I[j][1]),(J[j][0],y,J[j][1]),(J[k][0],y,J[k][1])],toward=T)
        vc(col,.5); B.poly([(p[0],y,p[1]) for p in J],toward=T)
def shopglass(x0,x1,z0,z1,y,col,pic=None,mull=0,mat='pane'):
    """a big window with a painted frame; pic is what stands behind it"""
    f=.06; vc(col,.45); T=((x0+x1)/2,-9,(z0+z1)/2)
    for a,b,c,d in((x0,x1,z0,z0+f),(x0,x1,z1-f,z1),(x0,x0+f,z0+f,z1-f),(x1-f,x1,z0+f,z1-f)): B.box((a+b)/2,y-.01,c,b-a,.07,d-c,0,'+y')
    for i in range(mull): x=x0+(x1-x0)*(i+1)/(mull+1); B.box(x,y-.01,z0+f,.05,.06,z1-z0-2*f,0,'+y,+z,-z')
    if pic: art(pic,quad(x0+f,x1-f,z0+f,z1-f,y+.01),mat,toward=T)
    else: vc((.8,.86,.86),.05); B.mat='glass'; B.poly(quad(x0+f,x1-f,z0+f,z1-f,y+.01),toward=T)
def shopfront(w,sign,pic,col,door=.5,pier=.42,ptint=RED,pmat='brick',awn=None,h=3.95,dcol=None,closed=True,sh=.60,sgw=None):
    """one closed shop: bulkhead, two windows, a recessed door, transom, sign board, small cornice"""
    B.tex(pmat,ptint)
    for x in(pier/2,w-pier/2): B.box(x,.0+.10,0,pier,.36,h,0,'+y,-z,+z')
    a,b=pier,w-pier; dw=1.08; dx=a+(b-a)*door-dw/2; dep=.95; zt0,zt1=2.62,3.06; dcol=dcol or col
    segs=[(a,dx),(dx+dw,b)]; segs=[s for s in segs if s[1]-s[0]>.4]
    for k,(p,q) in enumerate(segs):
        bulk(p,q,.12,.58,.02,col); vc(DSTONE,.9); B.box((p+q)/2,.04,0,q-p,.12,.12,0,'+y,-z'); vc(col,.5); B.box((p+q)/2,.0,.58,q-p,.14,.05,.01,'+y'); shopglass(p,q,.63,zt0-.06,.03,col,pic,1 if q-p>2.9 else 0)
        s=1 if k==0 and dx>a+.4 else -1; xr=q if s>0 else p; vc(col,.5); B.poly([(xr,.02,0),(xr,dep,0),(xr,dep,zt0),(xr,.02,zt0)],toward=(xr+s*9,.4,1)); art(pic,[(xr+s*.004,.10,.68),(xr+s*.004,dep-.10,.68),(xr+s*.004,dep-.10,zt0-.12),(xr+s*.004,.10,zt0-.12)],'pane',part=(.7,0,1,1) if s>0 else (0,0,.3,1),toward=(xr+s*9,.4,1))
    vc(DSTONE,.8); B.poly([(dx,.02,.015),(dx+dw,.02,.015),(dx+dw,dep,.03),(dx,dep,.03)],toward=(dx,0,99)); vc(CREAM,.8); B.poly([(dx,.02,zt0),(dx+dw,.02,zt0),(dx+dw,dep,zt0),(dx,dep,zt0)],toward=(dx,0,-99)); door_leaf(dx+.06,dx+dw-.06,.03,2.30,dep-.03,dcol,'dim1',closed); vc(col,.5); B.poly(quad(dx,dx+.06,0,zt0,dep-.02),toward=(dx,-9,1)); B.poly(quad(dx+dw-.06,dx+dw,0,zt0,dep-.02),toward=(dx,-9,1)); art('dim1',quad(dx+.06,dx+dw-.06,2.34,zt0,dep-.02),'pane',toward=(dx,-9,2))
    n=max(3,round((b-a)/.62)); shopglass(a,b,zt0-.02,zt1,.03,col,'dim1',n-1); y=-.03; vc(tuple(v*.9 for v in col),.5); B.box(w/2,.02,zt1,b-a+.1,.16,.05,.01,'+y'); zb=zt1+.06; vc(col,.5); B.box(w/2,.04,zb,b-a,.10,sh+.1,0,'+y'); sw=sgw or min(b-a-.2,ART['R'][sign][2]/ART['R'][sign][3]*sh); art(sign,quad(w/2-sw/2,w/2+sw/2,zb+.05,zb+.05+sh,-.016),toward=(w/2,-9,zb)); vc(col,.5); mold([(0,zb+sh+.1),(.08,zb+sh+.12),(.10,zb+sh+.18),(.26,zb+sh+.26),(.26,zb+sh+.31),(.0,zb+sh+.36)],.0,w)
    if h>zb+sh+.4: B.tex(pmat,ptint); B.poly(quad(pier,w-pier,zb+sh+.3,h,0),toward=(w/2,-9,3))
    if awn:
        c0,c1=awn; n=max(4,round((b-a)/.42)); za,out,zd=3.02,1.25,2.28
        for i in range(n):
            p,q=a+(b-a)*i/n,a+(b-a)*(i+1)/n; vc(c0 if i%2 else c1,.95); B.poly([(p,-.04,za),(q,-.04,za),(q,-out,zd),(p,-out,zd)],toward=(p,-9,99)); B.poly([(p,-.04,za-.012),(q,-.04,za-.012),(q,-out,zd-.012),(p,-out,zd-.012)],toward=(p,9,-99)); B.poly([(p,-out,zd),(q,-out,zd),(q,-out-.01,zd-.24),((p+q)/2,-out-.01,zd-.28),(p,-out-.01,zd-.24)],toward=(p,-99,zd))
        for x in(a,b): vc(c1,.95); B.poly([(x,-.04,za),(x,-out,zd),(x,-out,zd-.1),(x,-.04,zd-.1)],toward=(x+(9 if x==b else -9),-.5,zd))
def door_leaf(x0,x1,z0,z1,y,col,pic='dim1',closed=False,glass='pane',th=.045):
    """a wood door with one tall light of glass, facing -y"""
    w=x1-x0; f=.13; g0,g1=z0+.80,z1-.16; T=((x0+x1)/2,-9,1); vc(col,.42)
    for s,yy in((-1,y-th/2),(1,y+th/2)):
        t=((x0+x1)/2,s*99,1)
        for a,b,c,d in((x0,x1,z0,z0+.24),(x0,x0+f,z0+.24,z1),(x1-f,x1,z0+.24,z1),(x0+f,x1-f,g1,z1),(x0+f,x1-f,g0-.13,g0)): B.poly(quad(a,b,c,d,yy),toward=t)
        vc(tuple(v*.78 for v in col),.42); B.poly(quad(x0+f,x1-f,z0+.24,g0-.13,yy-s*.012),toward=t); vc(col,.42)
    for a in(x0,x1): B.poly([(a,y-th/2,z0),(a,y+th/2,z0),(a,y+th/2,z1),(a,y-th/2,z1)],toward=(a+(9 if a==x1 else -9),y,1))
    B.poly([(x0,y-th/2,z1),(x1,y-th/2,z1),(x1,y+th/2,z1),(x0,y+th/2,z1)],toward=(x0,y,99))
    if glass in('pane','lit'): art(pic,quad(x0+f,x1-f,g0,g1,y-.004),glass,toward=T)
    else: B.set((.8,.86,.86),.05); B.mat='glass'; B.poly(quad(x0+f,x1-f,g0,g1,y),toward=T)
    if closed: art('closed',quad((x0+x1)/2-.15,(x0+x1)/2+.15,g1-.42,g1-.26,y-th/2-.004),toward=T)
    vc((.52,.36,.14),.32,1)
    for s in(-1,1): B.box(x1-f/2,y+s*(th/2+.004),z0+.92,.05,.012,.26,.004); B.cyl((x1-f/2,y+s*th/2,z0+1.02),(x1-f/2,y+s*(th/2+.055),z0+1.02),.011,seg=6); B.lathe([(.0,.052),(.022,.055),(.027,.068),(.020,.080),(0,.084)] if s>0 else [(0,-.084),(.020,-.080),(.027,-.068),(.022,-.055),(0,-.052)],x1-f/2,y+s*th/2,z0+1.02,10,'y')
    B.poly(quad(x0+.04,x1-.04,z0+.02,z0+.20,y-th/2-.003),toward=T)
# ------------------------------------------------------------------ things we already made, brought in as plain colours
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); CACHE={}
def prop(part,n,x,y,z,rz=0,tris=3000,sc_=1.,tint=None,hue=None):
    """tint: multiply. hue: (colour) replaces strong paint colours (car bodies)"""
    if (n,tris) not in CACHE:
        old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=SHELF+n+'.glb'); bpy.context.view_layer.update(); new=[o for o in bpy.data.objects if o not in old]; M=[o for o in new if o.type=='MESH']; im={}
        for i in bpy.data.images:
            if i.name.startswith(n): k=i.name[len(n)+1:].split('_')[0]; w,h=i.size; im[k]=np.array(i.pixels[:],np.float32).reshape(h,w,-1)[...,:3]
        for o in M: mw=o.matrix_world.copy(); o.parent=None; o.data=o.data.copy(); o.data.transform(mw); o.matrix_world=Matrix.Identity(4)
        for o in new:
            if o not in M: bpy.data.objects.remove(o)
        for o in bpy.context.view_layer.objects: o.select_set(False)
        for o in M: o.select_set(True)
        bpy.context.view_layer.objects.active=M[0]
        if len(M)>1: bpy.ops.object.join()
        o=bpy.context.view_layer.objects.active; me=o.data; t=sum(len(p.vertices)-2 for p in me.polygons)
        CAR=n in('city-sedan','city-suv','ashgrove-family-car')
        if CAR:      # sort the faces into glass, lamps, plates and paint first, and cut the mesh along those lines, so making it simpler can't blur them
            import bmesh; me.materials.clear(); [me.materials.append(bpy.data.materials.get('car%d'%q_) or bpy.data.materials.new('car%d'%q_)) for q_ in range(5)]; ul=me.uv_layers[0].data; sm=lambda a_,q_: a_[int(q_[1]%1*a_.shape[0])%a_.shape[0],int(q_[0]%1*a_.shape[1])%a_.shape[1]]; Y=max(abs(v.co.y) for v in me.vertices); X=max(abs(v.co.x) for v in me.vertices); lng=Y>X; pc=[]
            for p_ in me.polygons:
                u0=sum((ul[l].uv for l in p_.loop_indices),Vector((0,0)))/p_.loop_total; c_=lin(sm(im['c'],u0)); o_=sm(im['orm'],u0); ct=p_.center; en,ac=(abs(ct.y),abs(ct.x)) if lng else (abs(ct.x),abs(ct.y)); k_=0
                if o_[2]<=.5:
                    if o_[1]<.13 and c_.max()<.12: k_=1
                    elif c_.min()>.16 and en>2.2 and ac<.12 and .3<o_[1]<.5: k_=3
                    elif c_.min()>.42 and en>1.9: k_=3 if ac<.34 else 2
                    elif .10<o_[1]<.36 and c_.max()>.03 and (c_.max()-c_.min()>.18*c_.max() or n=='city-suv'): k_=4; pc.append((p_.area,*c_))
                p_.material_index=k_
            pc=np.array(pc); PAINT=[float((pc[:,0]*pc[:,1+q_]).sum()/pc[:,0].sum()) for q_ in range(3)]; print('PROP car',n,'paint',np.round(PAINT,3),np.bincount([p_.material_index for p_ in me.polygons]))
            bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.split_edges(bm,edges=[e_ for e_ in bm.edges if len({f_.material_index for f_ in e_.link_faces})>1]); bm.to_mesh(me); bm.free()
        if t>tris: m=o.modifiers.new('d','DECIMATE'); m.ratio=tris/t; bpy.ops.object.modifier_apply(modifier=m.name); me=o.data
        N=len(me.loops); u=np.empty(N*2,np.float32); me.uv_layers[0].data.foreach_get('uv',u); u=u.reshape(-1,2); C=np.ones((N,4),np.float32)
        def samp(a,q): h,w=a.shape[:2]; return a[np.clip((q[:,1]%1*h).astype(int),0,h-1),np.clip((q[:,0]%1*w).astype(int),0,w-1)]
        q=u.copy()
        for p in me.polygons: r=slice(p.loop_start,p.loop_start+p.loop_total); q[r]=q[r]*.72+q[r].mean(0)*.28
        col=samp(im['c'],q); col=lin(col) if bpy.data.images.get(n+'_c_s') and bpy.data.images[n+'_c_s'].colorspace_settings.name!='Non-Color' and True else col
        orm=samp(im['orm'],q) if 'orm' in im else np.full((N,3),.6); met=orm[:,2]>.5; C[:,:3]=col; C[:,3]=np.where(met,np.minimum(orm[:,1],.98)*.5,.5+np.minimum(orm[:,1],1)*.5)
        for l in list(me.uv_layers)[1:]: me.uv_layers.remove(l)
        if CAR:      # one answer for each kind of part, so nothing smears or breaks up where they meet
            for p_ in me.polygons:
                r=slice(p_.loop_start,p_.loop_start+p_.loop_total); k_=p_.material_index
                if k_==1: C[r]=(.017,.021,.024,.525)
                elif k_==2: C[r]=(.30,.315,.33,.54)
                elif k_==3: C[r]=(.50,.50,.47,.72)
                elif k_==4: C[r]=(*PAINT,.60)
                else: u0=u[r].mean(0)[None]; o_=samp(im['orm'],u0)[0]; C[r,:3]=lin(samp(im['c'],u0))[0]; C[r,3]=min(o_[1],.98)*.5 if o_[2]>.5 else .5+min(o_[1],1)*.5
        me.uv_layers[0].name='uv'; [me.color_attributes.remove(a) for a in list(me.color_attributes)]; a=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); a.data.foreach_set('color',C.ravel()); me.color_attributes.active_color=a; mt=bpy.data.materials.get('vc') or bpy.data.materials.new('vc'); me.materials.clear(); me.materials.append(mt); [setattr(p,'material_index',0) for p in me.polygons]; g=me.attributes.new('tag','INT','FACE'); print('PROP',n,t,'->',len(me.polygons),{k:v.shape for k,v in im.items()}); CACHE[(n,tris)]=me; bpy.data.objects.remove(o)
    me=CACHE[(n,tris)].copy(); N=len(me.loops); C=np.empty(N*4,np.float32); me.color_attributes['c'].data.foreach_get('color',C); C=C.reshape(-1,4)
    if hue is not None and n in('city-sedan','city-suv','ashgrove-family-car'): C[np.abs(C[:,3]-.60)<.002,:3]=hue
    elif hue is not None: c=C[:,:3]; mx=c.max(1); mn=c.min(1); sat=(mx-mn)/np.maximum(mx,1e-4); k=np.clip((sat-.18)/.15,0,1)[:,None]*(mx>.02)[:,None]; C[:,:3]=c*(1-k)+np.array(hue)[None]*(mx/np.percentile(mx[k[:,0]>.5],60) if (k>.5).any() else mx)[:,None].clip(.4,1.5)*k
    if tint is not None: C[:,:3]*=np.array(tint)
    me.color_attributes['c'].data.foreach_set('color',C.ravel()); me.transform(Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(sc_,4)); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); EXTRA[part].append(o)
# ------------------------------------------------------------------ lamps
def light(kind,x,y,z,w,r=.10,spot=None): 
    l=bpy.data.lights.new(kind,'POINT'); l.energy=w; l.shadow_soft_size=r; l.color=(1,1,1); o=bpy.data.objects.new(kind,l); o.location=(x,y,z); o['kind']=kind; sc.collection.objects.link(o); LAMPS.append(o)
LH=.90
ball=lambda r,c,t0=.45,n=10: [(r*math.sin(t) if t<3.14 else 0,c+r*math.cos(t)) for t in np.linspace(t0,math.pi,n)]
def crook(x,y,face,which,w=1350,seg=10):
    """an old iron post with a curled arm and a hanging lamp. x,y = right under the lamp; face = which way the arm points (degrees)"""
    a=math.radians(face); px,py=x-1.12*math.cos(a),y-1.12*math.sin(a); g='glowA' if which=='A' else 'glowB'
    with B.at(px,py,G0,face):
        vc(IRON,.42); B.box(0,0,0,.36,.36,.10,.02); B.lathe([(.155,.10),(.155,.16),(.12,.22),(.115,.62),(.135,.66),(.135,.71),(.085,.78),(.074,.95)],0,0,0,seg); B.lathe([(.062,.95),(.044,3.55+LH)],0,0,0,8); B.lathe([(.07,3.28+LH),(.085,3.32+LH),(.085,3.36+LH),(.05,3.40+LH)],0,0,0,seg)
        pts=[(0,0,3.5+LH)]+[(.56-.56*math.cos(t),0,3.72+LH+.56*math.sin(t)) for t in np.linspace(0,math.pi*.95,12)]+[(1.12,0,3.86+LH)]; B.tube(pts,.030,8)
        bz=lambda t,P=((.03,3.36),(.10,3.92),(.52,3.80),(.66,4.262)): tuple(sum(c*p[i] for c,p in zip(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3),P)) for i in(0,1)); B.tube([(bz(t)[0],0,bz(t)[1]+LH) for t in np.linspace(0,1,10)],.014,6); B.lathe([(.0,-.03),(.026,-.012),(.026,.012),(0,.03)],.655,0,4.245+LH,8,'x')
        with B.at(1.12,0,3.62+LH):
            k=22 if which=='A' else 18; HOOD=(.060,.074,.068); vc(HOOD,.36); B.lathe([(.0,.275),(.022,.268),(.030,.25),(.050,.235),(.056,.222),(.056,.200),(.074,.192),(.080,.178),(.120,.155),(.170,.112),(.212,.056),(.240,.004),(.252,-.040)][::-1],0,0,0,k)
            vc((.17,.185,.175),.30,1); B.lathe([(.252,-.034),(.262,-.038),(.264,-.047),(.257,-.054),(.247,-.050)][::-1],0,0,0,k)                       # a rolled edge that catches the light
            vc((.74,.72,.66),.45); B.lathe([(.248,-.046),(.232,.004),(.200,.050),(.150,.092),(.085,.118),(0,.125)][::-1],0,0,0,k)                         # white inside
            vc((.36,.33,.26),.35,1); B.lathe([(.158,-.020),(.172,-.022),(.174,-.040),(.163,-.044)][::-1],0,0,0,k)
            B.set((1,.93,.8),.3,mat=g); B.lathe(ball(.166,-.078,1.24,9 if which=='A' else 7),0,0,0,k)
    light(which,x,y,G0+3.62+LH-.05,w,.10); solid(px-.12,px+.12,py-.12,py+.12); return px,py
# ------------------------------------------------------------------ ground
def slabs(x0,x1,y0,y1,nx,ny,seed=0,z=G0):
    r=random.Random(seed); vc((.20,.186,.165),1); B.poly([(x0,y0,z-.006),(x1,y0,z-.006),(x1,y1,z-.006),(x0,y1,z-.006)],toward=(x0,y0,99)); dx,dy=(x1-x0)/nx,(y1-y0)/ny; e=.005
    for i in range(nx):
        for j in range(ny): k=r.uniform(.86,1.05); w=r.uniform(-.02,.02); B.tex('walk',(k+w,k,k-w)); a,b=x0+i*dx+e,y0+j*dy+e; B.poly([(a,b,z),(a+dx-2*e,b,z),(a+dx-2*e,b+dy-2*e,z),(a,b+dy-2*e,z)],toward=(a,b,99))
def curb(pts,z=G0,h=.15,w=.15):
    """stone edge; the road is on the right as you go along"""
    n=len(pts)
    for i,(p,q) in enumerate(zip(pts,pts[1:])):
        p,q=Vector((*p,0)),Vector((*q,0)); d=(q-p).normalized(); r=Vector((d.y,-d.x,0)); L=(q-p).length; m=max(1,round(L/2.4))
        for k in range(m):
            a,b=p+d*(L*k/m+.004),p+d*(L*(k+1)/m-.004); c=(a+b)/2; vc(tuple(v*random.Random(i*77+k).uniform(.88,1.08) for v in (.40,.37,.32)),.8); u=Vector((0,0,1)); A=lambda o,zz:(a-r*o)+u*zz; D=lambda o,zz:(b-r*o)+u*zz
            B.poly([A(0,z-h),D(0,z-h),D(0,z-.025),A(0,z-.025)],toward=c+r*9); B.poly([A(0,z-.025),D(0,z-.025),D(.025,z+.001),A(.025,z+.001)],toward=c+r*9+u*9); B.poly([A(.025,z+.001),D(.025,z+.001),D(w,z+.001),A(w,z+.001)],toward=c+u*99)
def stripe(x0,x1,y0,y1,c=(.62,.60,.54),z=RD+.006): vc(c,.7); B.poly([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],toward=(x0,y0,99))
def ground():
    B.tex('asphalt',(1,1,1))
    for y0,y1,n in((-31.5,16,8),(16,90,4)):
        for i in range(n):
            a,b=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n; k=.92+.10*((i*7)%3)/2; B.tex('asphalt',(k,k,k)); B.poly([(-75.2,a,RD),(-64.8,a,RD),(-64.8,b,RD),(-75.2,b,RD)],toward=(-70,a,99))
    for y in np.arange(-24,60,5.2): stripe(-70.06,-69.94,y,y+2.2,(.62,.46,.12))
    for i in range(9): stripe(-74.4+i*1.12,-73.9+i*1.12,-30.9,-28.3,(.56,.54,.49))
    slabs(-78.5,-74.85-.15,-24.6,16,3,29,1); slabs(-78.5,-75.15,16,90,2,18,2); slabs(-65+.15,-61.5,-24.6,16,3,29,3); slabs(-64.85,-61.5,16,90,2,18,4)
    for s,xc in((1,-76.8),(-1,-63.2)):       # the two corners
        R=1.8; cx=-75-R if s>0 else -65+R; cy=-31.5+R; arc=[(cx+s*R*math.cos(t),cy+R*math.sin(t)) for t in np.linspace(-math.pi/2,0,7)]
        out=[(-78.5 if s>0 else -61.5,-24.6),(-78.5 if s>0 else -61.5,-31.5)]+arc+[(-75 if s>0 else -65,-24.6)]; B.tex('walk',(.95,.94,.92)); B.poly([(x,y,G0) for x,y in out],toward=(xc,-28,99)); line=[(cx-s*30,-31.5)]+arc+[(-75 if s>0 else -65,90)]
        if s<0: line=line[::-1]; line[0]=(-65,90); line[-1]=(-61.5,-31.5)
        else: line[0]=(-78.5,-31.5)
        curb([(x,y) for x,y in line] if s<0 else [(x,y) for x,y in line])
    vc((.05,.05,.05),.7,1); B.lathe([(.31,.0),(.30,.008),(0,.008)],-71.6,-13.5,RD,18); B.box(-74.72,-24.2,RD-.02,.42,.75,.03); 
def town_ground():
    """Court Street. West of x=-30 all of the ground is ours, east of it it is the courthouse's; node 'south' is a plain stand-in east of -30 for when that is not loaded"""
    def road(x0,x1,n):
        for i in range(n): a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n; k=.92+.10*((i*5)%3)/2; B.tex('asphalt',(k,k,k)); q=-31.5; B.poly([(a,-41.2,RD),(b,-41.2,RD),(b,q,RD),(a,q,RD)],toward=(a,-36,99))
    road(-130,-64.9,6)
    for x in np.arange(-128,-79,5.2): stripe(x,x+2.2,-36.31,-36.19,(.62,.46,.12))
    slabs(-61.5,-30,-31.35,-26,21,4,5); slabs(-130,-78.5,-31.35,-26,14,2,6); slabs(-130,-64,-44.5,-41.15,22,2,7); curb([(-61.5,-31.5),(-30,-31.5)]); curb([(-130,-31.5),(-78.5,-31.5)]); curb([(-64,-41),(-130,-41)])
    road(-64.9,-30,3); [stripe(-64.4,-30,y-.05,y+.05,(.62,.46,.12)) for y in(-36.18,-36.32)]; slabs(-64,-30,-43.4,-41.15,17,1,8); curb([(-30,-41),(-64,-41)]); lawn=lambda a,b:(B.tex('grass',(1,1,1)),B.poly([(a,-75,G0-.01),(b,-75,G0-.01),(b,-43.4,G0-.01),(a,-43.4,G0-.01)],toward=(-9,-42,99))); lawn(-64,-30)
    # under the join with the courthouse's ground at x=-30, so no sky shows through the crack
    vc((.26,.245,.22),.95); [B.poly([(-30.03,a,G0-.008),(-29.95,a,G0-.008),(-29.95,b,G0-.008),(-30.03,b,G0-.008)],toward=(-30,a,99)) for a,b in((-31.35,-26),(-43.4,-41.15))]; vc((.05,.05,.052),.9); B.poly([(-30.03,-41,RD-.008),(-29.95,-41,RD-.008),(-29.95,-31.5,RD-.008),(-30.03,-31.5,RD-.008)],toward=(-30,-36,99))
    with node('south'):
        slabs(-30,-15,-31.35,-26,10,4,9); curb([(-30,-31.5),(-15,-31.5)]); road(-30,-6,2); B.tex('walk',(.9,.9,.88)); B.poly([(-30,-43.4,G0),(-6,-43.4,G0),(-6,-41,G0),(-30,-41,G0)],toward=(-9,-42,99)); vc((.38,.35,.30),.8); B.poly([(-30,-41,G0),(-6,-41,G0),(-6,-41,RD),(-30,-41,RD)],toward=(-9,0,G0)); lawn(-30,-6)
def leaves(n,f,seed):
    r=random.Random(seed)
    for _ in range(n):
        x,y,z=f(r); a=r.uniform(0,math.tau); l=r.uniform(.030,.055); w=l*r.uniform(.45,.7); h=r.uniform(.004,.016); c=r.choice([(.30,.15,.045),(.22,.095,.035),(.36,.22,.06),(.17,.10,.05),(.25,.065,.03)]); k=r.uniform(.7,1.15); vc(tuple(v*k for v in c),.75); u=(math.cos(a),math.sin(a)); v=(-u[1],u[0]); A=(x-u[0]*l,y-u[1]*l,z+h*.4); C_=(x+u[0]*l,y+u[1]*l,z+h); D=(x+v[0]*w,y+v[1]*w,z+.003); E=(x-v[0]*w,y-v[1]*w,z+h*1.3); B.poly([A,D,C_],toward=(x,y,99)); B.poly([A,C_,E],toward=(x,y,99))
# ------------------------------------------------------------------ the shop's own front
def harlow_front():
    w=10; T=(5,-9,1.5); B.tex('brick',DRED)
    B.poly(quad(0,2.0,0,3.95),toward=T) if False else wall((0,0),(2.0,0),0,3.95,lambda:B.tex('brick',DRED),(1,-9),[(.45,1.45,0,2.35)]); door_leaf(.51,1.39,.03,2.28,.10,(.10,.13,.12)); vc((.10,.13,.12),.5); [B.poly(quad(a,b,0,2.35,.09),toward=T) for a,b in((.45,.51),(1.39,1.45))]; vc(STONE,.85); B.box(.95,-.012,2.35,1.36,.06,.24,.01,'+y')
    c=GREEN; 
    for x0,x1 in((2.0,2.3),(9.7,10.0)): vc(c,.45); B.box((x0+x1)/2,.07,0,x1-x0,.24,3.12,.0,'+y,-z'); bulk(x0+.0,x1-.0,.15,1.4,-.052,c,1); bulk(x0,x1,1.45,3.05,-.052,c,1)
    for x0,x1 in((5.2,5.5),(6.5,6.8)): vc(c,.45); B.box((x0+x1)/2,.09,0,x1-x0,.18,3.12,.0,'-z'); 
    for x0,x1 in((2.3,5.2),(6.8,9.7)): vc(DSTONE,.9); B.box((x0+x1)/2,.05,0,x1-x0,.14,.12,0,'+y,-z'); bulk(x0,x1,.12,.56,.02,c,4); vc(c,.45); B.box((x0+x1)/2,.02,.56,x1-x0,.20,.05,.012); shopglass(x0,x1,.62,2.58,.03,c); shopglass(x0,x1,2.60,3.10,.03,c,'dim1',5)
    vc(c,.45); B.box(6.0,.09,2.36,1.0,.10,.26,0); shopglass(5.5,6.5,2.60,3.10,.05,c,'dim1',0); art('hours',quad(5.72,6.28,2.765,2.933,.045),part=(0,.61,1,1),toward=T); vc((.40,.37,.32),.8); B.box(6.0,.10,0,1.0,.36,.025,0,'-z')
    for x0,x1 in((2.45,5.05),(6.95,9.55)): art('harlow2',quad(x0,x1,2.30,2.30+(x1-x0)*46/620,.036),toward=T)
    with use('shop'):
        with node('door_shop'):
            door_leaf(5.52,6.48,.03,2.34,.11,c,glass='glass'); art('closed',quad(5.87,6.13,1.60,1.74,.08),toward=T); art('hours',quad(5.70,5.90,1.18,1.33,.082),toward=T); vc((.52,.36,.14),.3,1); B.box(6.0,.083,.62,.30,.012,.075,.004); vc((.02,.02,.02),.6); B.box(6.0,.076,.64,.22,.004,.030,.001); vc((.52,.36,.14),.3,1); B.box(6.0,.142,1.02,.70,.018,.045,.004); [B.lathe([(0,-.012),(.030,-.010),(.034,0)],5.60,.0875,z,10,'y') for z in(1.36,)]
    vc((.50,.35,.15),.3,1); B.box(6.62,-.004,1.28,.055,.014,.11,.004); vc((.78,.76,.70),.4); B.lathe([(0,-.022),(.011,-.018),(.013,-.010)],6.62,0,1.335,10,'y')
    p=P3(5.52,.11); HINGE['door_shop']=[p.x,p.y,p.z]
    vc(c,.45); B.box(w/2+1,.03,3.12,8.0,.16,.80,.0,'+y'); art('harlow',quad(6-2.72,6+2.72,3.19,3.85,-.056),toward=T); vc(c,.45); mold([(.05,3.92),(.12,3.94),(.14,4.0),(.32,4.10),(.32,4.16),(0,4.22)],2.0,10.0); vc(STONE,.85); B.box(1.0,-.02,3.92,2.0,.08,.24,.01,'+y')
    with B.at(9.35,0,0):            # the hanging coin
        vc(IRON,.4); B.box(0,-.02,3.35,.10,.05,.42,.01); B.tube([(0,0,3.68),(0,-1.12,3.68)],.018,6); B.tube([(0,0,3.42),(0,-.35,3.50),(0,-.72,3.67)],.010,5); [B.tube([(0,y,3.68),(0,y,3.56)],.006,4) for y in(-.42,-.86)]
        vc((.50,.33,.10),.35,1); B.lathe([(.455,-.045),(.47,-.03),(.47,.03),(.455,.045)],0,-.64,3.10,28,'x')
        for s in(-1,1): n=24; pt=[(s*.040,-.64+.455*math.cos(t)*-s,3.10+.455*math.sin(t)) for t in np.arange(n)/n*math.tau]; B.tex('art'); B.poly(pt,uv=[uvart('coin',.5+.485*math.cos(t),.5+.485*math.sin(t)) for t in np.arange(n)/n*math.tau],toward=(s*9,-.64,3.1))
# ------------------------------------------------------------------ the street, building by building
def side_wall(x0,x1,h,tint,mat='brick',n=0,z=0,lits={}):
    """a plain side of a corner building, with a few windows upstairs"""
    H=[]; W=x1-x0
    for i in range(n): x=x0+W*(i+.5)/n-.5; H.append((x-x0,x-x0+1.,4.6,6.4))
    wall((x0,0),(x1,0),z,h,lambda:B.tex(mat,tint),((x0+x1)/2,-9),H)
    for i in range(n): x=x0+W*(i+.5)/n-.5; window(x,4.6,1.,1.8,WHITE,'stone',STONE,lits.get(i),tint,mat)
def block(w,h,tint,mat,n,fl,seed,lits={},corn='stone',ground_='dim1',col=GREEN,base=3.7):
    """a far building: windows are flat pictures"""
    r=random.Random(seed); wall((0,0),(w,0),0,h,lambda:B.tex(mat,tint),(w/2,-9)); T=(w/2,-9,2); fh=(h-base-.6)/fl
    vc(col,.6); B.poly(quad(.4,w-.4,0,base-.5,-.03),toward=T); m=max(2,round(w/2.6))
    for i in range(m): a=.6+(w-1.2)*i/m; b=.6+(w-1.2)*(i+1)/m-.18; art(r.choice(['d_shoe','d_tail','d_hard','d_book','d_drug','d_piano','d_chair','d_barb']),quad(a,b,.6,base-1.1,-.04),'pane',toward=T)
    vc(tuple(v*1.5 for v in col),.6); B.box(w/2,-.06,base-.75,w-.6,.12,.5,0,'+y'); vc(STONE,.85); B.box(w/2,-.05,base-.2,w,.12,.2,0,'+y')
    for f in range(fl):
        for i in range(n):
            x=w*(i+.5)/n; z=base+f*fh+fh*.22; k=lits.get((f,i)) or r.choice(['dim1','dim2','dim3','dim2']); vc(tuple(v*.9 for v in WHITE),.6); B.poly(quad(x-.52,x+.52,z-.02,z+fh*.60,-.012),toward=T); art(k,quad(x-.45,x+.45,z+.05,z+fh*.60-.07,-.02),'lit' if k.startswith('lit') else 'pane',toward=T); vc(STONE,.85); B.box(x,-.04,z-.12,1.3,.10,.10,0,'+y'); B.box(x,-.03,z+fh*.60,1.3,.08,.2,0,'+y')
    cornice(w,h-.5,corn,STONE if mat=='brick' else LIME)
def street():
    ground()
    with B.at(-78.5,-26,G0,90):      # west side, south to north. Harlow Coins is the corner
        harlow_front(); upper(10,3.95,7.5,4,DRED,'brick',1.0,1.80,1,'arch',CREAM,{(0,0):'dim2',(0,1):'dim1',(0,2):'dim3',(0,3):'dim2'},'tin',(.30,.34,.27),pil=True)
        with B.at(10,0,0): shopfront(7.2,'barber','d_barb',(.42,.40,.35),.5,.4,CREAMB); upper(7.2,3.95,7.1,3,CREAMB,'brick',1.0,1.75,1,'hood',GREEN,{(0,1):'lit2'},'tin',(.62,.56,.44)); 
        with B.at(17.2,0,0): shopfront(11.8,'hard','d_hard',OX,.5,.5,RED,awn=None,sh=.72); upper(11.8,3.95,10.6,5,RED,'brick',1.0,1.85,2,'stone',WHITE,{(0,3):'lit3',(1,1):'dim2'},'tin',(.50,.44,.34),pil=True)
        with B.at(29,0,0): shopfront(11.0,'lunch','d_chair',NAVY,.30,.45,TAN,awn=((.58,.52,.40),(.05,.10,.16))); upper(11.0,3.95,7.3,5,TAN,'brick',1.0,1.70,1,'arch',WHITE,{(0,4):'lit1'},'tin',(.24,.30,.34))
        with B.at(17.2-.35,0,0): vc((.7,.7,.68),.4); B.cyl((0,-.10,0),(0,-.10,7.0),.045,seg=6)
    # a barber's pole
    with B.at(-78.5+.12,-15.45,G0+1.35):
        for i in range(8): vc([(.62,.05,.04),(.78,.76,.70),(.05,.09,.25),(.78,.76,.70)][i%4],.35); B.lathe([(.075,i*.09),(.075,i*.09+.09)],0,0,0,12)
        vc((.6,.6,.62),.3,1); B.lathe([(0,-.16),(.06,-.12),(.095,-.03),(.095,0)],0,0,0,12); B.lathe([(.095,.72),(.095,.75),(.07,.82),(0,.86)],0,0,0,12)
    with B.at(-92,-26,G0,0): side_wall(0,13.5,8.0,DRED,'brick',4,lits={1:'lit2'}); vc(STONE,.85); B.box(6.75,-.03,3.92,13.5,.10,.24,0,'+y'); cornice(13.5,7.5,'tin',(.30,.34,.27))
    x=-61.5
    with B.at(x,16,G0,-90):          # east side, north to south
        shopfront(12.4,'music','d_piano',BLACK,.5,.5,GREYB,'ashlar'); upper(12.4,3.95,10.8,5,PALE,'ashlar',1.05,1.95,2,'hood',GREEN,{(0,1):'lit1',(1,3):'lit3'},'stone',STONE)
        with B.at(12.4,0,0):         # Mrs. Whitcomb's: y 3.6 .. -7
            with B.at(0,0,0): shopfront(8.6,'tail','d_tail',(.26,.24,.30),.62,.45,TAN)
            wall((8.6,0),(10.6,0),0,3.95,lambda:B.tex('brick',TAN),(9.6,-9),[(.45,1.55,0,2.62)]); vc(STONE,.85); B.box(9.6,-.10,0,1.4,.30,.02,0)
            vc(WHITE,.5); [B.box(x,-.035,.02,.17,.09,2.62,.008) for x in(8.965,10.235)]; mold([(.0,2.62),(.07,2.63),(.07,2.86),(.10,2.88),(.17,2.93),(.17,2.97),(0,2.99)],8.82,10.38)      # a painted frame with a small shelf over it
            [B.poly([(a,0,0),(a,.26,0),(a,.26,2.62),(a,0,2.62)],toward=(9.6,.1,1)) for a in(9.05,10.15)]; B.poly([(9.05,0,2.62),(10.15,0,2.62),(10.15,.26,2.62),(9.05,.26,2.62)],toward=(9.6,.1,0)); B.box(9.6,.14,2.15,1.1,.09,.07)
            art('n113',quad(9.14,10.06,2.24,2.58,.125),toward=(9.6,-9,2)); vc((.10,.09,.07),.6); B.poly(quad(9.05,10.15,2.22,2.62,.15),toward=(9.6,9,2)); vc(WHITE,.5); B.poly(quad(9.05,10.15,2.22,2.62,.135),toward=(9.6,-9,2))
            vc(IRON,.5); B.box(9.6,-.02,3.30,.12,.04,.16,.006); B.tube([(9.6,-.04,3.38),(9.6,-.20,3.47),(9.6,-.34,3.44),(9.6,-.38,3.36)],.014,8); B.lathe([(.022,3.36),(.045,3.34),(.075,3.29),(.165,3.215),(.17,3.20)][::-1],9.6,-.38,0,18); vc((.75,.72,.64),.6); B.lathe([(.163,3.204),(.07,3.283),(0,3.30)],9.6,-.38,0,18); B.set((1,.86,.64),.3,mat='glowB'); B.lathe(ball(.045,3.245,.4,10),9.6,-.38,0,12); q=P3(9.6,-.38); light('B',q.x,q.y,G0+3.225,120,.03)
            with node('door_street'): door_leaf(9.10,10.10,.03,2.14,.14,(.045,.15,.20),'lit2',glass='lit')
            p=P3(10.10,.14); HINGE['door_street']=[p.x,p.y,p.z]
            hole=(2.85,4.35,4.11,5.91); upper(10.6,3.95,7.5,4,TAN,'brick',1.0,1.80,1,'stone',WHITE,{(0,3):'dim2',(0,2):'dim1'},'tin',(.42,.36,.27),skip={(0,0):None,(0,1):hole})
            vc(STONE,.85); B.box(3.6,-.035,4.0,1.75,.16,.11,.012,'+y'); B.box(3.6,-.012,5.91,1.86,.06,.24,.01,'+y')
        with B.at(23.0,0,0): shopfront(9.0,'shoe','d_shoe',(.14,.085,.045),.5,.45,RED); upper(9.0,3.95,10.4,4,RED,'brick',1.0,1.85,2,'arch',CREAM,{(1,2):'lit2'},'tin',(.33,.29,.22),pil=True)
        with B.at(32.0,0,0): shopfront(10.0,'drug','d_drug',(.52,.50,.44),.86,.45,CREAMB); upper(10.0,3.95,7.4,4,CREAMB,'brick',1.0,1.75,1,'stone',GREEN,{},'tin',(.20,.28,.24))
    # farther up the street, simpler
    y=16
    for i,(w,h,t,m,n,f) in enumerate(((13,8.4,DRED,'brick',5,1),(12,11.2,PALE,'ashlar',5,2),(14,8.0,BROWN,'brick',5,1),(12,10.8,TAN,'brick',5,2),(23,8.2,RED,'brick',7,1))):
        with B.at(-78.5,y,G0,90): block(w,h,t,m,n,f,i+3,{(0,2):'lit1'} if i in(0,3) else {})
        with B.at(-61.5,y+w,G0,-90): block(w,h*.95+.5,[TAN,RED,GREYB,DRED,PALE][i],['brick','brick','brick','brick','ashlar'][i],n,f,i+31,{(0,1):'lit3'} if i==1 else {},col=[OX,GREEN,BLACK,NAVY,OX][i])
        y+=w
    with B.at(-90,90,G0,0): block(40,9.5,DRED,'brick',11,2,77,{(1,4):'lit2'})
    # lamps: 114-C hangs by the shop. The others are far off
    px,py=crook(-76.6,-18.6,180,'A',seg=14); crook(-76.6,11.8,180,'B'); crook(-63.4,24,0,'B'); crook(-76.6,44,180,'B'); crook(-63.4,62,0,'B')
    with node('lamp_tag'):
        with B.at(px,py,G0+1.46,-118): art('tag',quad(-.052,.052,-.18,0,-.085),toward=(0,-9,0)); vc((.60,.44,.08),.7); B.poly(quad(-.052,.052,-.18,0,-.083),toward=(0,9,0)); vc((.4,.4,.4),.4,1); B.tube([(0,-.086,-.015),(-.03,-.085,.03),(-.075,-.03,.045),(-.06,.06,.05),(.06,.06,.05),(.075,-.03,.045),(.03,-.085,.03),(0,-.086,-.015)],.0022,4)
    HINGE['lamp_tag']=[px,py,G0+1.40]; t=math.radians(-118); SPOT['lampTag']=dict(x=px+.75*math.sin(t),y=py-.75*math.cos(t),z=G0,h=math.atan2(math.cos(t),-math.sin(t)),look=[px,py,G0+1.38])
    with B.at(px,py,G0+1.72,-118): vc((.55,.54,.50),.5); B.box(0,-.086,0,.15,.010,.075,.003); art('lampno',quad(-.070,.070,.005,.070,-.0925),toward=(0,-9,0))
    # small things on the pavement
    edge=lambda x0,s,a,b,z:(lambda r:(x0+s*abs(r.gauss(0,.16)),r.uniform(a,b),z)); leaves(170,edge(-74.93,1,-27,-9,RD+.004),1); leaves(120,edge(-74.93,1,-9,14,RD+.004),2); leaves(170,edge(-65.07,-1,-28,14,RD+.004),3); leaves(70,edge(-78.42,1,-24,14,G0+.004),4); leaves(60,edge(-61.58,-1,-24,14,G0+.004),5); leaves(70,lambda r:(r.uniform(-78.2,-75.3),r.uniform(-24,-12),G0+.004),6); leaves(60,lambda r:(r.uniform(-64.7,-61.8),r.uniform(-24,10),G0+.004),7)
    with B.at(-77.55,-16.9,G0):       # a steel cellar hatch in the sidewalk
        vc((.16,.155,.15),.55,1); B.box(0,0,-.004,1.30,1.10,.016,.004)
        for s in(-1,1): vc((.20,.195,.19),.5,1); B.box(s*.31,0,.010,.60,1.02,.010,.003); vc((.10,.10,.10),.5,1); B.box(s*.07,.0,.020,.02,.14,.010,.003); [B.box(s*.31,-.42+i*.12,.0195,.50,.018,.0025) for i in range(8)]
    vc((.13,.125,.12),.45); B.lathe([(.165,0),(.16,.006),(0,.006)],-76.3,-22.9,G0,18); vc((.075,.072,.07),.5); [B.box(-76.3+k*.05,-22.9,G0+.0062,.016,.20-abs(k)*.03,.002) for k in(-2,-1,0,1,2)]
    prop('canal','fire-hydrant',-75.5,-21.9,G0,90,1500); solid(-75.7,-75.3,-22.1,-21.7); prop('canal','street-litter-bin',-75.65,-9.2,G0,0,1400); solid(-75.95,-75.35,-9.5,-8.9)
    for y in(-14.6,-10.4,1.2,5.6): prop('canal','museum-parking-meter',-75.42,y,G0,90,700); solid(-75.5,-75.34,y-.08,y+.08)
    for y in(-19.6,-15.2,-1.5,3.4): prop('canal','museum-parking-meter',-64.58,y,G0,-90,700); solid(-64.66,-64.5,y-.08,y+.08)
    with B.at(-75.62,-16.4,G0,90):    # a blue letter box with a round top
        vc((.028,.06,.16),.42); 
        for a in(-.2,.2):
            for b in(-.2,.2): B.box(a,b,0,.05,.05,.16)
        n=8; prof=[(-.26,.14),(.26,.14),(.26,.98)]+[(.26*math.cos(t),.98+.26*math.sin(t)) for t in np.linspace(0,math.pi,n+1)[1:-1]]+[(-.26,.98)]; B.prism([(z_,x_) for z_,x_ in prof],-.27,.27,.012); vc((.05,.09,.22),.35); B.box(0,-.275,.90,.34,.02,.10,.004); vc((.6,.6,.6),.3,1); B.box(0,-.29,.93,.30,.02,.025,.004); vc((.70,.68,.60),.6); B.poly(quad(-.10,.10,.62,.76,-.2715),toward=(0,-9,.7))
    solid(-75.95,-75.3,-16.72,-16.08)
    # cars at the curb
    for n,x_,y_,rz,h in(('city-suv',-73.95,-11.3,180,(.055,.075,.06)),('city-sedan',-73.95,3.2,180,(.34,.33,.31)),('ashgrove-family-car',-66.05,-17.6,0,(.16,.03,.025)),('city-sedan',-66.05,1.2,0,(.045,.075,.13))): prop('canal',n,x_,y_,RD,rz,9500 if y_==-11.3 else 5200,hue=h); solid(x_-1,x_+1,y_-2.45,y_+2.45)
    with B.at(-73.85,9.6,RD,90): van(); solid(-74.9,-72.8,6.6,12.6)
    # wires over the street, a street sign at the corner
    vc((.02,.02,.022),.8)
    for y,z0,z1,s in((-9,6.6,6.4,.5),(-8.8,6.9,6.7,.55),(6.5,6.2,8.4,.45),(30,6.5,6.5,.5)): p=[(-78.4+17*t,y+.8*t,z0*(1-t)+z1*t-s*4*t*(1-t)) for t in np.linspace(0,1,11)]; B.tube(p,.011,3)
    for z,o in((7.3,0),(7.45,.12)): B.tube([(-78.4+.25+o,-16+ (106)*t,z-.35*abs(math.sin(t*math.pi*7))) for t in np.linspace(0,1,43)],.010,3)
    with B.at(-64.35,-30.6,G0): vc((.30,.32,.32),.45,1); B.cyl((0,0,0),(0,0,3.0),.032,seg=8); 
    with B.at(-64.35,-30.6,G0+2.72): [art('canal',[(-.36,s*.012,0),(.36,s*.012,0),(.36,s*.012,.16),(-.36,s*.012,.16)][::1] if s<0 else [(.36,s*.012,0),(-.36,s*.012,0),(-.36,s*.012,.16),(.36,s*.012,.16)],toward=(0,s*9,0)) for s in(-1,1)]
    with B.at(-64.35,-30.6,G0+2.90,90): [art('court',[(-.36,s*.012,0),(.36,s*.012,0),(.36,s*.012,.16),(-.36,s*.012,.16)] if s<0 else [(.36,s*.012,0),(-.36,s*.012,0),(-.36,s*.012,.16),(.36,s*.012,.16)],toward=(0,s*9,0)) for s in(-1,1)]
    solid(-64.42,-64.28,-30.67,-30.53)
def van():
    """a plain white delivery van, 5.6 m, nose toward +x"""
    W_h=1.0; wht=(.66,.65,.61); prof=[(-2.75,.42),(2.55,.42),(2.72,.55),(2.74,.95),(2.60,1.12),(1.95,1.30),(1.42,2.10),(1.20,2.28),(-2.60,2.34),(-2.75,2.22)]; vc(wht,.35); B.prism(prof,-W_h,W_h,.05,smooth=False)
    gl=(.018,.022,.026); T=lambda s:(0,s*99,1)
    B.set(gl,.06); a,b=Vector((1.90,0,1.36)),Vector((1.46,0,2.03)); n=Vector((.84,0,.55))*.012; B.poly([a+n+Vector((0,-.84,0)),a+n+Vector((0,.84,0)),b+n+Vector((0,.76,0)),b+n+Vector((0,-.76,0))],toward=(99,0,60))
    for s in(-1,1): B.set(gl,.06); B.poly([(1.72,s*1.004,1.36),(.72,s*1.004,1.36),(.72,s*1.004,2.02),(1.34,s*1.004,2.02)],toward=T(s)); vc(tuple(v*.45 for v in wht),.5); [B.poly(quad(x-.006,x+.006,.55,2.15,s*1.003),toward=T(s)) for x in(.62,-.55,1.86)]; vc((.08,.08,.085),.7); B.poly(quad(-2.7,2.6,.46,.62,s*1.004),toward=T(s)); vc((.05,.05,.05),.5); B.box(1.72,s*1.13,1.42,.10,.18,.24,.02); [B.lathe([(.44,s*1.001),(0,s*1.001)] if s<0 else [(0,s*1.001),(.44,s*1.001)],x,0,.40,18,'y') for x in(1.72,-1.72)] 
    for x in(1.72,-1.72):
        for s in(-1,1): B.tire(x,s*.90,.36,.36,.24,(.5,.5,.52),seg=16,side=s)
    B.set((.82,.80,.74),.15); [B.box(2.70,s*.72,.74,.06,.26,.20,.02) for s in(-1,1)]; vc((.05,.05,.055),.6); B.box(2.72,0,.44,.12,1.92,.20,.03); B.box(2.735,0,.72,.03,1.0,.18,.01); B.box(-2.76,0,.42,.10,1.92,.16,.02); B.set((.32,.02,.015),.25); [B.box(-2.75,s*.88,.95,.04,.12,.34,.01) for s in(-1,1)]; vc(tuple(v*.45 for v in wht),.5); B.poly([(-2.753,-.006,.6),(-2.753,.006,.6),(-2.753,.006,2.2),(-2.753,-.006,2.2)],toward=(-99,0,1)); B.set(gl,.06); [B.poly([(-2.755,s*.14,1.45),(-2.755,s*.80,1.45),(-2.755,s*.80,2.0),(-2.755,s*.14,2.0)],toward=(-99,0,1)) for s in(-1,1)]
def sides(w,h,tint,mat='brick',dep=9,z=3.4):
    B.tex(mat,tint)
    for x,s in((0,-1),(w,1)): B.poly([(x,0,z),(x,dep,z),(x,dep,h),(x,0,h)],toward=(x+s*9,dep/2,h/2))
def tree(x,y,z,h,seed):
    r=random.Random(seed); solid(x-.16,x+.16,y-.16,y+.16)
    def grow(p,d,L,R,k):
        q=p+d*L; seg=6 if k==0 else 4 if k<3 else 3; c=.8+.25*r.random(); vc((.115*c,.092*c,.072*c),.95); B.cyl(p,q,R,R*.66,seg,caps=False,smooth=k<2)
        if k>=5 or R<.006: return
        n=2 if k else 3
        for i in range(n+(1 if r.random()<.35 and k<4 else 0)):
            a=r.uniform(0,math.tau) if k else i*2.1+r.random(); t=r.uniform(.32,.62); u=d.cross(Vector((math.cos(a),math.sin(a),.3))).normalized(); e=(d*math.cos(t)+u*math.sin(t)+Vector((0,0,.12))).normalized(); grow(q-d*L*(.0 if i==0 else r.uniform(0,.28)),e,L*r.uniform(.62,.80),R*(.62 if i else .70),k+1)
    grow(Vector((x,y,z)),Vector((r.uniform(-.04,.04),r.uniform(-.04,.04),1)).normalized(),h*.33,.105,0); vc((.055,.045,.036),1); B.poly([(x-.6,y-.6,z+.004),(x+.6,y-.6,z+.004),(x+.6,y+.6,z+.004),(x-.6,y+.6,z+.004)],toward=(x,y,99)); vc(IRON,.6); [B.box(x+a*.6,y+b*.6,z,.05 if a else 1.25,.05 if b else 1.25,.06) for a,b in((1,0),(-1,0),(0,1),(0,-1))]
def town():
    town_ground(); leaves(200,lambda r:(r.uniform(-61,-15.2),-31.55-abs(r.gauss(0,.16)),RD+.004),11); leaves(120,lambda r:(r.uniform(-61,-15.2),r.uniform(-31.2,-29.4),G0+.004),12); leaves(60,lambda r:(r.uniform(-61,-15.2),-26.05-abs(r.gauss(0,.1)),G0+.004),13)
    with B.at(-61.5,-26,G0,0):      # the long side of the corner drug store, then the row
        side_wall(0,12.5,7.95,CREAMB,'brick',4,lits={2:'lit3'}); vc(STONE,.85); B.box(6.25,-.03,3.92,12.5,.10,.24,0,'+y'); cornice(12.5,7.45,'tin',(.20,.28,.24)); 
        for x in(1.2,4.2,): vc((.52,.50,.44),.5); B.box(x+1.1,-.02,.5,2.4,.10,2.3,0,'+y'); art('d_drug',quad(x+.02,x+2.18,.64,2.66,-.075),'pane',toward=(x,-9,1)); vc(STONE,.85); B.box(x+1.1,-.05,.38,2.6,.16,.12,.01,'+y')
        with B.at(12.5,0,0): shopfront(8.0,'books','d_book',GREEN,.5,.42,BROWN); upper(8.0,3.95,10.2,4,BROWN,'brick',1.0,1.8,2,'arch',CREAM,{(0,1):'lit1'},'tin',(.34,.27,.18))
        with B.at(20.5,0,0): shopfront(6.5,'flor','d_tail',(.50,.48,.42),.5,.40,GREYB,awn=((.62,.60,.52),(.11,.19,.10))); upper(6.5,3.95,7.2,3,GREYB,'brick',1.0,1.7,1,'hood',GREEN,{},'tin',(.46,.44,.38))
        with B.at(27.0,0,0): shopfront(10.0,'furn','d_chair',OX,.5,.5,RED); vc(DSTONE,.8); B.box(5.0,.47,0,1.07,.96,.10,.008,'+y,-z'); upper(10.0,3.95,10.8,4,RED,'brick',1.1,1.9,2,'stone',WHITE,{(1,2):'lit2'},'tin',(.42,.37,.28),pil=True)
        with B.at(37.0,0,0): bank()
    with B.at(-118,-26,G0,0): block(12,8.6,BROWN,'brick',4,1,5); 
    with B.at(-106,-26,G0,0): block(14,10.6,GREYB,'brick',5,2,6,{(0,3):'lit2'},col=NAVY)
    x=-64
    for i,(w,h,t,m,n,f) in enumerate(((13,10.8,BROWN,'brick',5,2),(14,8.4,CREAMB,'brick',5,1),(15,11.2,RED,'brick',5,2),(24,8.4,GREYB,'brick',7,1))):
        with B.at(x,-44.5,G0,180): block(w,h,t,m,n,f,i+51,{(0,2):'lit2'} if i==1 else {},col=[OX,GREEN,BLACK,NAVY][i%4])
        x-=w
    with B.at(-130,-26,G0,90): 
        with B.at(-20,0,0): block(20,9.6,TAN,'brick',6,1,71)
    for x_ in(-50,-37.5,-14.4): crook(x_,-30.0,-90,'B',seg=8)
    crook(-96,-30.0,-90,'B',seg=8); crook(-70,-42.6,90,'B',seg=8)
    for i,x_ in enumerate((-56.5,-41,-23)): tree(x_,-30.35,G0,5.6,i+3)
    tree(-52,-47,G0,6.5,13); tree(-38,-50,G0,6.5,14)
    with node('south'): tree(-22,-47,G0,6.5,15)
    prop('town','park-bench-iron',-45.5,-30.5,G0,0,1500); solid(-46.4,-44.6,-30.8,-30.2); prop('town','street-litter-bin',-36,-30.6,G0,0,1000); solid(-36.35,-35.65,-30.95,-30.25)
    for n,x_,rz,h in(('city-sedan',-52.5,90,(.30,.29,.27)),('city-suv',-24.5,90,(.10,.028,.024)),('ashgrove-family-car',-88,-90,(.05,.08,.12))): y_=-32.65 if rz>0 else -39.9; prop('town',n,x_,y_,RD,rz,5600,hue=h); solid(x_-2.45,x_+2.45,y_-1,y_+1)
def bank():
    w=9.5; c=PALE; wall((0,0),(w,0),0,8.6,lambda:B.tex('ashlar',c),(w/2,-9),[(3.95,5.55,.3,3.3)]); T=(w/2,-9,2); vc((.10,.075,.04),.4,1); B.poly(quad(3.95,5.55,.3,3.3,.2),toward=T); B.tex('ashlar',c)
    for a in(3.95,5.55): B.poly([(a,0,.3),(a,.2,.3),(a,.2,3.3),(a,0,3.3)],toward=(w/2,.1,1.5))
    B.poly([(3.95,0,3.3),(5.55,0,3.3),(5.55,.2,3.3),(3.95,.2,3.3)],toward=(w/2,.1,0)); vc((.14,.105,.055),.4,1); [B.box(x,.18,.5,.62,.03,1.9,.01,'+y') for x in(4.36,5.14)]; art('dim1',quad(4.0,5.5,2.55,3.25,.18),'pane',toward=T); vc(DSTONE,.85); B.box(w/2,-.18,0,2.6,.36,.15,.01); B.box(w/2,-.02,.15,2.1,.40,.15,.01)
    for x in(.5,3.2,6.3,9.0): vc(LIME if False else (.60,.55,.46),.8); B.box(x,-.16,0,.74,.40,.5,.02); B.lathe([(.32,.5),(.32,.58),(.27,.64),(.265,2.2),(.225,5.7),(.26,5.76),(.30,5.86),(.30,5.9)],x,-.16,0,14); B.box(x,-.16,5.9,.70,.42,.14,.01)
    vc((.60,.55,.46),.8); B.box(w/2,-.14,6.04,w,.42,.75,.02,'+y'); art('bank',quad(1.6,7.9,6.13,6.13+6.3*70/780,-.368),toward=T); vc((.60,.55,.46),.8); mold([(.35,6.79),(.42,6.84),(.42,6.95),(.60,7.10),(.60,7.22),(0,7.3)],0,w); B.tex('ashlar',c); B.box(w/2,.1,7.3,w,.3,1.3,0,'-z')
    for x in(1.35,6.95): window(x,1.2,1.1,2.1,(.14,.11,.07),None,STONE,'dim2',c,'ashlar',.12) if False else (art('dim2',quad(x,x+1.2,1.2,3.4,-.02),'pane',toward=T),vc((.60,.55,.46),.8),B.box(x+.6,-.05,1.08,1.5,.14,.12,.01,'+y'),B.box(x+.6,-.05,3.4,1.5,.14,.18,.01,'+y'),B.box(x-.06,-.03,1.2,.12,.08,2.2,0,'+y'),B.box(x+1.26,-.03,1.2,.12,.08,2.2,0,'+y'))
# ------------------------------------------------------------------ her stair and her room
WAIN=(.60,.55,.45); WOOD=(.17,.085,.045); OAK=(.34,.19,.095)
def panel_door(x0,x1,z0,z1,y,col,th=.045,knob=None):
    vc(col,.42); w=x1-x0; f=.12; rows=((z0+.20,z0+.86),(z0+1.02,z1-.14))
    for s in(-1,1):
        yy=y+s*th/2; t=((x0+x1)/2,s*99,1); xs=(x0,x0+f,(x0+x1)/2-.05,(x0+x1)/2+.05,x1-f,x1); 
        for a,b in((xs[0],xs[1]),(xs[2],xs[3]),(xs[4],xs[5])): B.poly(quad(a,b,z0,z1,yy),toward=t)
        for a,b in((xs[1],xs[2]),(xs[3],xs[4])):
            for p,q in((z0,rows[0][0]),(rows[0][1],rows[1][0]),(rows[1][1],z1)): B.poly(quad(a,b,p,q,yy),toward=t)
            for p,q in rows:
                i=.03; yi=yy-s*.012; I=[(a+i,p+i),(b-i,p+i),(b-i,q-i),(a+i,q-i)]; O=[(a,p),(b,p),(b,q),(a,q)]
                for k in range(4): j=(k+1)%4; vc(tuple(v*(.75 if k==2 else 1.1 if k==0 else .9) for v in col),.42); B.poly([(O[k][0],yy,O[k][1]),(O[j][0],yy,O[j][1]),(I[j][0],yi,I[j][1]),(I[k][0],yi,I[k][1])],toward=t)
                vc(col,.42); B.poly([(u,yi,v) for u,v in I],toward=t)
    for a in(x0,x1): B.poly([(a,y-th/2,z0),(a,y+th/2,z0),(a,y+th/2,z1),(a,y-th/2,z1)],toward=(a+(9 if a==x1 else -9),y,1))
    vc((.52,.36,.14),.32,1); kx=knob or x1-.06
    for s in(-1,1): B.box(kx,y+s*(th/2+.004),z0+.90,.045,.01,.18,.003); B.lathe([(.0,.050),(.020,.053),(.027,.066),(.020,.078),(0,.082)] if s>0 else [(0,-.082),(.020,-.078),(.027,-.066),(.020,-.053),(0,-.050)],kx,y+s*th/2,z0+1.0,10,'y')
def casing(x0,x1,z0,z1,y,col,w=.10,t=.022,base=True):
    vc(col,.5); B.box(x0-w/2,y-t/2,z0,w,t,z1-z0,0,'+y'); B.box(x1+w/2,y-t/2,z0,w,t,z1-z0,0,'+y'); B.box((x0+x1)/2,y-t/2-.004,z1,x1-x0+2*w+.05,t+.008,w*1.15,0,'+y')
def tall_quad(x0,x1,y,z0,z1): return quad(x0,x1,z0,z1,y)
def room():
    X0,X1,F,C=-61.28,-56.5,2.7,5.3; mid=(-59,0); hw=(2.25,3.75,3.15,4.95); hd=(3.75,4.65,F,F+2.08); pa=lambda:B.tex('paper',(1,1,1)); wa=lambda:vc(WAIN,.55); R0=F+.92
    for a,b,hs in(((X0,-3),(X0,3),[hw]),((X0,3),(X1,3),[]),((X0,-3),(X1,-3),[]),((X1,-3),(X1,3),[hd])):
        wall(a,b,R0,C,pa,mid,hs); wall(a,b,F,R0,wa,mid,hs)
    B.tex('floor'); B.poly([(X0,-3,F),(X1,-3,F),(X1,3,F),(X0,3,F)],uv=[(0,0),(0,2.5),(3.1,2.5),(3.1,0)],toward=(0,0,99)); vc((.78,.75,.68),.9); B.poly([(X0,-3,C),(X1,-3,C),(X1,3,C),(X0,3,C)],toward=(-59,0,-99))
    def trim(x0,x1,z,h,d): B.box((x0+x1)/2,-d/2,z,x1-x0,d,h,0,'+y')
    L=((X0,3,0,X1-X0,()),(X1,3,-90,6,((1.25,2.35),)),(X1,-3,180,X1-X0,()),(X0,-3,90,6,()))        # each wall in its own frame: x along, -y into the room
    for x,y,rz,ln,gap in L:
        with B.at(x,y,F,rz):
            vc(WAIN,.5); P_=[0]+[g for q in gap for g in q]+[ln]
            for a,b in zip(P_[::2],P_[1::2]):
                trim(a,b,0,.15,.02); trim(a,b,.15,.02,.012)
                if rz!=90: trim(a,b,.89,.05,.028)
                n=max(1,round((b-a)/.62)); 
                for i in range(n):
                    p,q=a+(b-a)*i/n+.05,a+(b-a)*(i+1)/n-.05
                    if rz==90 and q>2.1 and p<3.9: continue
                    vc(tuple(v*.86 for v in WAIN),.55); B.poly(quad(p+.03,q-.03,.27,.80,-.003),toward=(p,-9,.5)); vc(WAIN,.5); [B.box((s+t)/2,-.006,u,t-s,.012,v,0,'+y') for s,t,u,v in((p,q,.24,.03),(p,q,.80,.03),(p,p+.03,.27,.53),(q-.03,q,.27,.53))]
            vc((.72,.69,.61),.6); mold([(0,2.46),(.02,2.47),(.03,2.52),(.08,2.57),(.09,2.60)],0,ln,False)
            if rz==90: vc(WAIN,.5); trim(0,2.13,.89,.05,.028); trim(3.87,6,.89,.05,.028)
    # the window: painted wood, two sashes, the lower one closed. No glass is drawn, so the street stays clear
    W=(.74,.71,.64); vc(W,.45)
    for q in([(-61.5,-.75,3.15),(X0,-.75,3.15),(X0,-.75,4.95),(-61.5,-.75,4.95)],[(-61.5,.75,3.15),(X0,.75,3.15),(X0,.75,4.95),(-61.5,.75,4.95)],[(-61.5,-.75,3.15),(X0,-.75,3.15),(X0,.75,3.15),(-61.5,.75,3.15)],[(-61.5,-.75,4.95),(X0,-.75,4.95),(X0,.75,4.95),(-61.5,.75,4.95)]): B.poly(q,toward=(-61.4,0,4.05))
    with B.at(X0,.75,0,90+180+0) if False else B.at(X0,-.75,0,90): 
        casing(0,1.5,3.15,4.95,0,W,.10,.025); vc(W,.45); B.box(.75,-.045,3.115,1.86,.11,.035,.008,''); B.box(.75,-.012,3.02,1.70,.024,.095,.004,'+y')
        for z0,z1,y in((3.15,4.03,.085),(3.985,4.95,.125)):
            s=.045; [B.box(a,y,z0,s,.035,z1-z0,.004) for a in(s/2,1.5-s/2)]; [B.box(.75,y,b,1.5-2*s,.035,s,.004,'-x,+x') for b in(z0,z1-s)]
        vc((.52,.36,.14),.35,1); B.box(.75,.066,4.032,.045,.022,.010,.002)
        # lace at both sides, on a thin brass rod
        B.tube([(-.16,-.085,5.02),(1.66,-.085,5.02)],.009,6); [B.lathe([(0,-.02),(.018,-.008),(.018,.008),(0,.02)],x,-.085,5.02,8,'x') for x in(-.17,1.67)]
        for a,b,sg in((-.14,.19,1),(1.31,1.64,-1)):
            n=24; f=lambda i: math.sin(i/n*math.tau*3.5+.6); pts=[(a+(b-a)*i/n+.008*math.cos(i/n*math.tau*3.5+.6),-.088+.024*f(i)) for i in range(n+1)]
            for i,(p,q) in enumerate(zip(pts,pts[1:])):
                d=.80-.14*(f(i)+f(i+1))/2; vc((d*.86,d*.80,d*.68),.95); hem=3.02; B.poly([(p[0],p[1],hem),(q[0],q[1],hem),(q[0],q[1],5.01),(p[0],p[1],5.01)],toward=(p[0],-9,4),smooth=True); d=.80+.14*(f(i)+f(i+1))/2; vc((d*.86,d*.80,d*.68),.95); B.poly([(p[0],p[1]+.003,hem),(q[0],q[1]+.003,hem),(q[0],q[1]+.003,5.01),(p[0],p[1]+.003,5.01)],toward=(p[0],9,4),smooth=True)
    with B.at(X0,-1.75,F,90):       # the radiator
        vc((.62,.59,.52),.4,0); [B.box(-.36+i*.08,-.13,.08,.055,.14,.58,.02) for i in range(10)]; B.box(0,-.13,.12,.76,.05,.05,.01); B.box(0,-.13,.56,.76,.05,.05,.01); [B.box(x,-.13,0,.04,.12,.09) for x in(-.34,.34)]; vc((.5,.36,.16),.4,1); B.cyl((.42,-.13,0),(.42,-.13,.18),.014,seg=6); B.lathe([(0,.18),(.03,.185),(.03,.215),(0,.22)],.42,-.13,0,10)
    solid(X0,X0+.24,-2.2,-1.3)
    # door to the landing
    with B.at(X1+.15,.75,F,90):
        vc(WAIN,.5); [B.poly([(a,0,0),(a,.15,0),(a,.15,2.08),(a,0,2.08)],toward=(.45,.07,1)) for a in(0,.9)]; B.poly([(0,0,2.08),(.9,0,2.08),(.9,.15,2.08),(0,.15,2.08)],toward=(.45,.07,0)); casing(0,.9,0,2.08,0,WAIN)
        with node('door_room'): panel_door(.02,.88,.012,2.06,.12,(.44,.40,.33),knob=.09)
        p=P3(.88,.12); HINGE['door_room']=[p.x,p.y,p.z]
    with B.at(X1,1.65,F,-90): casing(0,.9,0,2.08,0,WAIN)
    vc(WOOD,.5); B.box(X1+.075,1.2,F-.002,.15,.9,.014)
    # bed, night table, chair, dresser
    with B.at(-58.05,-1.86,F): 
        vc((.115,.058,.032),.4); 
        for x in(-.72,.72): [B.lathe([(.034,0),(.034,.06),(.042,.10),(.042,.52),(.036,.60),(.028,.68),(.036,.78),(.036,h-.12),(.046,h-.10),(.046,h-.08),(.02,h-.06),(.036,h-.02),(0,h+.02)],x,y,0,10) for y,h in((-1.05,1.24),(1.04,.86))]
        for y,z0,z1 in((-1.05,.45,1.02),(1.04,.40,.66)): B.box(0,y,z0,1.40,.03,z1-z0,.006); B.box(0,y,z1,1.40,.05,.05,.012)
        for x in(-.72,.72): B.box(x,0,.27,.035,2.04,.15,.005)
        vc((.66,.62,.54),.95); B.box(0,0,.40,1.40,2.0,.20,.05); 
        def cover():        # the quilt, tucked and a little uneven
            nx,ny=16,14; r=random.Random(5); g={}
            for i in range(nx+1):
                for j in range(ny+1):
                    u=i/nx*2-1; y=-.52+1.55*j/ny; x=u*.90; e=max(0,abs(u)-.80)/.20; z=.625+.012*math.sin(i*1.9+j)*(1-e)+.010*math.sin(j*2.3+i*.7); x=math.copysign(.72*min(1,abs(u)/.80)+.03*e+.012*math.sin(j*1.7)*e,u) if e>0 else x*.72/.72*1.0; z-=.36*e**1.0*(1+.08*math.sin(j*1.1)); y1=y+(.0 if j<ny else .0); g[i,j]=(x,y1,z)
            for i in range(nx):
                for j in range(ny): B.tex('art'); B.poly([g[i,j],g[i+1,j],g[i+1,j+1],g[i,j+1]],uv=[uvart('quilt',(a/nx),(b/ny)) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))],toward=(0,(g[i,j][1]),9) if abs(i/nx*2-1)<.75 else (math.copysign(9,i/nx-.5),g[i,j][1],2),smooth=True)
        cover(); vc((.74,.71,.64),.95); B.box(0,-.50,.60,1.44,.26,.055,.022)
        for x in(-.36,.36):          # pillows
            n=8; g=lambda a,b:(x+.31*a,-.79+.20*b,.665+.085*(max(0,(1-a**4)*(1-b**4)))**.5)
            for i in range(n):
                for j in range(n): q=[(-1+2*a/n,-1+2*b/n) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]; B.poly([g(*k) for k in q],toward=(x,-.79,9),smooth=True)
            vc((.70,.67,.60),.95); B.box(x,-.79,.60,.60,.38,.07,.02,'+z')
    solid(-58.83,-57.27,-3,-.78)
    with B.at(-59.28,-2.72,F):       # night table with the things that matter
        vc(OAK,.42); B.box(0,0,.56,.52,.44,.03,.008); B.box(0,.0,.40,.46,.38,.16,.0,'+z'); vc(tuple(v*1.12 for v in OAK),.4); B.box(0,.196,.42,.40,.014,.12,.004); vc(OAK,.42); [B.box(a*.20,b*.16,0,.035,.035,.40,.004) for a in(-1,1) for b in(-1,1)]; B.box(0,0,.14,.44,.36,.018); vc((.5,.35,.15),.35,1); B.lathe([(.0,.0),(.008,.003),(.008,.014),(.014,.018),(.014,.026),(0,.03)],0,.203,.48,8,'y')
        vc((.26,.38,.40),.18); B.lathe([(.0,.59),(.062,.592),(.066,.605),(.05,.62),(.030,.64),(.055,.70),(.072,.76),(.062,.82),(.030,.87),(.018,.885)],-.10,-.06,0,26); vc((.5,.35,.15),.35,1); B.lathe([(.018,.885),(.010,.90),(.010,.95),(0,.95)],-.10,-.06,0,8); B.set((1,.80,.55),.9,mat='glowR'); B.lathe([(.150,.92),(.088,1.12)],-.10,-.06,0,20); B.lathe([(.086,1.12),(.148,.92)],-.10,-.06,0,20); 
        with B.at(.125,.05,.59): B.set((.80,.90,.92),.05,mat='glass'); B.lathe([(.027,.0),(.033,.115)],0,0,0,16); B.set((.70,.84,.88),.05,mat='glass'); B.lathe([(.0305,.080),(0,.080)],0,0,0,16); vc((.62,.68,.68),.1); B.lathe([(.027,.006),(0,.006)],0,0,0,16); B.lathe([(.027,0),(.0275,.006)],0,0,0,16); B.lathe([(.0322,.114),(.0338,.117),(.0325,.118)],0,0,0,16)
        with B.at(.10,.155,.59,8): vc((.10,.22,.40),.35); B.box(0,0,0,.190,.042,.020,.004); [(vc((.22,.42,.62),.25),B.box(-.0795+i*.0265,0,.020,.0245,.038,.006,.002)) for i in range(7)]
    solid(-59.55,-59.0,-2.96,-2.48); light('R',-59.38,-2.78,F+1.0,4.2,.07); light('R',-59.38,-2.78,F+1.16,2.6,.07)
    prop('room','white-oak-chair',-60.55,.98,F,62,600,tint=(.62,.50,.42)); solid(-60.8,-60.3,.73,1.23)
    with B.at(-60.55,.98,F,62): vc((.24,.075,.062),.95); B.box(0,.0,.475,.40,.40,.05,.02)
    with B.at(-58.75,3.0,F):         # dresser against the north wall; x along, -y into the room
        d=.48; vc((.150,.075,.038),.38); B.box(0,-d/2,.84,1.30,d+.03,.03,.008); B.box(0,-d/2,.09,1.24,d-.02,.75,0,'+y,+z'); [B.box(a*.59,-d/2+b*.2,0,.05,.05,.09) for a in(-1,1) for b in(-1,1)]
        for r_,(z,h) in enumerate(((.12,.24),(.38,.22),(.62,.19))):
            for x in(-.31,.31): vc((.19,.10,.052),.36); B.box(x,-d+.002,z,.58,.018,h,.005,'+y'); vc((.5,.35,.15),.35,1); [B.lathe([(0,-.03),(.013,-.026),(.014,-.016),(.006,-.010),(.006,0)],x+k*.15,-d-.007,z+h/2,8,'y') for k in(-1,1)]
        vc((.150,.075,.038),.38); [B.box(x,-.03,.87,.045,.03,.74,.006) for x in(-.44,.44)]; B.box(0,-.03,1.56,.88,.03,.05,.006); B.box(0,-.03,.90,.84,.03,.05,.004); vc((.40,.42,.42),.05,1); B.poly(quad(-.42,.42,.95,1.56,-.03),toward=(0,-9,1))
        vc((.76,.73,.66),.95); B.lathe([(.205,.8705),(.20,.8715),(.185,.8717),(0,.8717)],-.02,-.24,0,28); 
        with node('glasses_case'):
            with B.at(.02,-.26,.8725,-14): spectacles()
        p=P3(.02,-.26,.8725); HINGE['glasses_case']=[p.x,p.y,p.z]; SPOT['glasses']=dict(x=p.x,y=p.y-.75,z=F,h=math.pi/2,look=[p.x,p.y,p.z+.02])
        with B.at(-.42,-.22,.87,18,0,0): vc((.5,.36,.16),.35,1); B.box(0,0,0,.16,.014,.20,.004); art('pic2',quad(-.066,.066,.014,.186,-.008),toward=(0,-9,.1)); vc((.5,.36,.16),.35,1); B.beam((0,.01,.12),(0,.08,.0),.02,.006)
        with B.at(.46,-.20,.87): vc((.55,.36,.36),.35); B.lathe([(0,0),(.05,.002),(.055,.03),(.035,.07),(.020,.10),(.026,.115),(.022,.115),(.0,.09)],0,0,0,14); [(vc((.13,.20,.08),.8),B.tube([(0,0,.10),(.02*math.cos(a),.02*math.sin(a),.20),(.055*math.cos(a),.055*math.sin(a),.27)],.0025,4),vc((.62,.26,.24) if i%2 else (.70,.60,.42),.9),B.lathe([(0,-.012),(.018,-.006),(.022,.006),(.012,.016),(0,.014)],.057*math.cos(a),.057*math.sin(a),.28,7)) for i,a in enumerate(np.arange(5)*1.26)]
    solid(-59.42,-58.08,2.5,3); B.tex('art'); u=[(-60.2,-.75),(-58.0,-.75),(-58.0,.72),(-60.2,.72)]; B.poly([(x,y,F+.008) for x,y in u],uv=[uvart('rug',a,b) for a,b in((0,0),(1,0),(1,1),(0,1))],toward=(-59,0,99))
    with B.at(-60.35,3,F):
        with node('cal_room'): B.set((.72,.70,.64),.9); [B.mat for _ in(0,)]; B.tex('cal_room'); B.poly(quad(-.15,.15,1.33,1.76,-.006),uv=[(0,0),(1,0),(1,1),(0,1)],toward=(0,-9,1.5))
        vc((.3,.3,.3),.4,1); B.cyl((0,0,1.755),(0,-.014,1.755),.004,seg=5)
        SPOT['roomCalendar']=dict(x=-60.35,y=2.15,z=F,h=math.pi/2,look=[-60.35,2.99,F+1.54])
    with B.at(X1,-.55,F,-90): vc((.5,.36,.16),.35,1); B.box(0,-.012,1.30,.52,.024,.42,.006,'+y'); art('pic1',quad(-.225,.225,1.335,1.685,-.0255),toward=(0,-9,1.5))
    # hall, stair, landing
    HC=1.49; w0=lambda:vc((.76,.73,.65),.7); w1=lambda:vc((.17,.25,.21),.5); H0=G0+1.05
    for a,b,to,hs in(((-61.26,-6.6),(-55.15,-6.6),(-58,-5.9),[]),((-61.26,-5.2),(-56.35,-5.2),(-58,-5.9),[])): wall(a,b,H0,HC,w0,to,hs); wall(a,b,G0,H0,w1,to,hs); vc(WOOD,.45); q=Vector((*to,0)); B.box((a[0]+b[0])/2,a[1]+(.012 if to[1]>a[1] else -.012),H0-.03,b[0]-a[0],.024,.06,.004)
    wall((-61.26,-6.6),(-61.26,-5.2),G0,HC,w0,(-58,-5.9),[(.05,1.15,G0,G0+2.55)]); B.tex('floor',(.62,.60,.58)); B.poly([(-61.4,-6.6,G0+.004),(-55.15,-6.6,G0+.004),(-55.15,-5.2,G0+.004),(-61.4,-5.2,G0+.004)],toward=(-58,-6,99)); vc((.70,.67,.60),.9); B.poly([(-61.26,-6.6,HC),(-55.15,-6.6,HC),(-55.15,-5.2,HC),(-61.26,-5.2,HC)],toward=(-58,-6,-99)); w0(); B.poly([(-56.35,-5.2,HC),(-55.15,-5.2,HC),(-55.15,-5.2,C),(-56.35,-5.2,C)],toward=(-55.7,9,3))
    wall((-55.15,-6.6),(-55.15,2.2),G0,C,w0,(-56,-2)); wall((-56.35,-5.2),(-56.35,2.2),G0,C,w0,(-55.5,-2),[(5.95,6.85,F,F+2.08)]); wall((-56.35,2.2),(-55.15,2.2),F,C,w0,(-55.7,0)); vc((.70,.67,.60),.9); B.poly([(-56.35,-5.2,C),(-55.15,-5.2,C),(-55.15,2.2,C),(-56.35,2.2,C)],toward=(-55.7,-1,-99))
    n=20; ry,rz=.27,3.66/20
    for i in range(n): y=-5.2+i*ry; z=G0+i*rz; vc((.80,.77,.68),.55); B.poly([(-56.35,y,z),(-55.15,y,z),(-55.15,y,z+rz),(-56.35,y,z+rz)],toward=(-55.7,-99,z)); B.tex('floor',(.58,.50,.44)); B.box(-55.75,y+ry/2-.012,z+rz-.03,1.2,ry+.024,.03,.004,'-x,+x'); B.tex('art',(.9,.9,.9)); a,b=-56.05,-55.45; [B.poly(q,uv=[uvart('rug',*k) for k in((.115,.35),(.115,.65),(.185,.65),(.185,.35))],toward=t) for q,t in(([(a,y-.026,z+rz+.004),(b,y-.026,z+rz+.004),(b,y+ry,z+rz+.004),(a,y+ry,z+rz+.004)],(-55.7,y,99)),([(a,y-.004,z),(b,y-.004,z),(b,y-.004,z+rz-.03),(a,y-.004,z+rz-.03)],(-55.7,-99,z)))]; vc((.86,.68,.36),.32); B.box(-55.75,y-.010,z+rz+.002,1.2,.040,.007,0,'-x,+x,-z')
    B.tex('floor'); B.poly([(-56.35,.2,F),(-55.15,.2,F),(-55.15,2.2,F),(-56.35,2.2,F)],toward=(-56,1,99)); vc(OAK,.32); B.tube([(-55.22,-5.5,G0+.90),(-55.22,-5.15,G0+.93),(-55.22,.2,F+.92),(-55.22,1.9,F+.92)],.030,10); vc(BRONZE,.4,1); [B.tube([(-55.15,y,G0+.86+(y+5.2)/5.4*3.66),(-55.21,y,G0+.90+(y+5.2)/5.4*3.66)],.008,4) for y in(-4.6,-2.4,-.3)]
    vc(WOOD,.45); B.box(-56.33,-5.24,G0,.09,.09,1.15,.01); B.lathe([(.0,0),(.04,.01),(.055,.05),(.04,.09),(0,.10)],-56.33,-5.24,G0+1.15,10)
    SL=3.66/5.4; X=(-55.158,-56.342)        # painted boards up to the rail, a dark board along the steps, in step with the stairs
    for x,s_ in zip(X,(-1,1)):
        T=(x+s_*9,-2.5,1)
        def band(y0,y1,z0,z1,d): B.poly([(x+s_*d,y0,z0[0]),(x+s_*d,y1,z0[1]),(x+s_*d,y1,z1[1]),(x+s_*d,y0,z1[0])],toward=T)
        w1(); band(-5.2,.2,(G0,F),(G0+1.05,F+1.05),0); L_=[(.2,2.2)] if s_<0 else [(.2,.66),(1.74,2.2)]; [band(a,b,(F,F),(F+1.05,F+1.05),0) for a,b in L_]
        vc(WOOD,.4); band(-5.2,.2,(G0,F),(G0+.30,F+.30),.006); band(-5.2,.2,(G0+1.02,F+1.02),(G0+1.09,F+1.09),.010); [(band(a,b,(F,F),(F+.16,F+.16),.006),band(a,b,(F+1.02,F+1.02),(F+1.09,F+1.09),.010)) for a,b in L_]
        if s_<0: w1(); band(-6.6,-5.2,(G0,G0),(G0+1.05,G0+1.05),0); vc(WOOD,.4); band(-6.6,-5.2,(G0,G0),(G0+.16,G0+.16),.006); band(-6.6,-5.2,(G0+1.02,G0+1.02),(G0+1.09,G0+1.09),.010)
    with B.at(-55.75,2.2,F,0): w1(); B.poly(quad(-.6,.6,0,1.05,-.008),toward=(0,-9,1)); vc(WOOD,.4); B.poly(quad(-.6,.6,0,.16,-.014),toward=(0,-9,1)); B.poly(quad(-.6,.6,1.02,1.09,-.018),toward=(0,-9,1))
    def framed(p,x,y,z,rz,w=.46,h=.36,col=(.5,.36,.16)):
        with B.at(x,y,z,rz): vc(col,.35,1); B.box(0,-.014,-h/2,w,.028,h,.006,'+y'); vc((.80,.77,.70),.9); B.poly(quad(-w/2+.028,w/2-.028,-h/2+.028,h/2-.028,-.0290),toward=(0,-9,0)); art(p,quad(-w/2+.062,w/2-.062,-h/2+.058,h/2-.058,-.0305),toward=(0,-9,0))
    for p,y,c_ in(('pic2',-4.0,(.5,.36,.16)),('pic3',-2.6,(.10,.06,.035)),('pic4',-1.2,(.5,.36,.16))): framed(p,-55.15,y,G0+(y+5.2)*SL+1.78,-90,.56,.44,c_)
    framed('pic1',-55.75,2.2,F+1.62,0,.62,.48); framed('pic4',-59.2,-5.2,G0+1.62,0,.60,.46,(.10,.06,.035))
    with B.at(-55.15,-6.12,G0+1.50,-90): vc(WOOD,.4); B.box(0,-.010,-.125,.62,.020,.25,.004,'+y'); art('up',quad(-.29,.29,-.11,.11,-.0215),toward=(0,-9,0))
    with B.at(-56.35,1.2,F,90): vc(WHITE,.5); [B.box(x,-.012,0,.10,.024,2.08,0,'+y') for x in(-.50,.50)]; B.box(0,-.016,2.08,1.16,.032,.12,0,'+y')       # a white frame round the way into her room
    for x,y,z in((-58.4,-5.9,HC),(-55.75,-.9,C),(-58.75,.1,C),(-55.75,-5.9,HC)): vc((.5,.36,.16),.35,1); B.lathe([(.075,0),(.075,-.02),(.05,-.035)][::-1],x,y,z,12); B.set((1,.86,.64),.3,mat='glowR'); B.lathe(ball(.115,-.115,.5),x,y,z,20); light('R',x,y,z-.34,(44 if x>-56 else 60) if y<-2 else 86,.10)
    vc((.30,.25,.18),.95); B.box(-60.75,-5.9,G0+.004,.8,.95,.012,.004)
def spectacles():
    """an open, worn case with folded reading glasses in it"""
    vc((.085,.032,.026),.6); B.box(0,0,0,.168,.066,.010,.004)
    for a,b,c,d in((0,-.031,.168,.005),(0,.031,.168,.005),(-.082,0,.005,.058),(.082,0,.005,.058)): B.box(a,b,.008,c,d,.016,.002)
    with B.at(0,.034,.022,0,0,-62): vc((.085,.032,.026),.6); B.box(0,.032,0,.168,.064,.006,.003); vc((.30,.11,.13),.95); B.box(0,.032,-.003,.156,.054,.004,.002)
    vc((.30,.11,.13),.95); B.box(0,0,.009,.156,.054,.004,.002); vc((.055,.040,.030),.25)
    for s in(-1,1):
        P_=[(s*.036+.027*math.cos(t),.020*math.sin(t)*(.9 if math.sin(t)<0 else 1),.022) for t in np.linspace(0,math.tau,17)]; B.tube(P_,.0018,5); B.set((.78,.88,.90),.04,mat='glass'); B.poly([(p[0],p[1],.0222) for p in P_[:-1]],toward=(0,0,9)); vc((.055,.040,.030),.25); B.tube([(s*.063,.006,.022),(s*.066,.008,.017),(-s*.045,.013+s*.004,.0155+s*.001),(-s*.066,-.002+s*.004,.0155+s*.001)],.0016,5)
    B.tube([(-.010,.007,.022),(0,.011,.0225),(.010,.007,.022)],.0018,5)
# ------------------------------------------------------------------ inside Harlow Coins
def shop():
    X0,X1,Y0,Y1,F,C=-86,-78.72,-24,-16,G0,G0+3.55; mid=(-82,-20); hi=lambda:vc((.62,.57,.45),.8); lo=lambda:vc((.055,.115,.085),.5); W0=F+1.05
    fr=[(0.3,3.2,F+.62,F+3.10),(3.52,4.48,F,F+2.36),(3.5,4.5,F+2.60,F+3.10),(4.8,7.7,F+.62,F+3.10)]
    for a,b,hs in(((X0,Y0),(X0,Y1),[]),((X0,Y0),(X1,Y0),[]),((X0,Y1),(X1,Y1),[]),((X1,Y0),(X1,Y1),fr)):
        wall(a,b,W0,C,hi,mid,hs); wall(a,b,F,W0,lo,mid,hs)
    vc((.055,.115,.085),.5)          # the depth of the front wall round the openings
    for a,b,c,d in fr:
        y0,y1=Y0+a,Y0+b; x0=-78.60
        for q in([(x0,y0,c),(X1,y0,c),(X1,y0,d),(x0,y0,d)],[(x0,y1,c),(X1,y1,c),(X1,y1,d),(x0,y1,d)],[(x0,y0,d),(X1,y0,d),(X1,y1,d),(x0,y1,d)],[(x0,y0,c),(X1,y0,c),(X1,y1,c),(x0,y1,c)]): B.poly(q,toward=(-78.66,(y0+y1)/2,(c+d)/2))
    B.tex('floor',(.78,.74,.70)); B.poly([(X0,Y0,F+.004),(-78.5,Y0,F+.004),(-78.5,Y1,F+.004),(X0,Y1,F+.004)],toward=(-82,-20,99))
    nx,ny=12,13                       # pressed tin ceiling
    for i in range(nx):
        for j in range(ny):
            a,b=X0+(X1-X0)*i/nx,X0+(X1-X0)*(i+1)/nx; c,d=Y0+(Y1-Y0)*j/ny,Y0+(Y1-Y0)*(j+1)/ny; e=.07; O=[(a,c,C),(b,c,C),(b,d,C),(a,d,C)]; I=[(a+e,c+e,C+.03),(b-e,c+e,C+.03),(b-e,d-e,C+.03),(a+e,d-e,C+.03)]; vc((.60,.56,.47),.55)
            for k in range(4): q=(k+1)%4; B.poly([O[k],O[q],I[q],I[k]],toward=((a+b)/2,(c+d)/2,-9))
            B.poly(I,toward=(a,c,-9))
    for x,y,rz,ln,cut in((X0,Y1,0,X1-X0,None),(X1,Y0,180,X1-X0,None),(X0,Y0,90,8,(6.35,7.45))):
        with B.at(x,y,F,rz):
            for a,b in([(0,ln)] if not cut else [(0,cut[0]),(cut[1],ln)]): vc((.045,.095,.07),.45); B.box((a+b)/2,-.012,0,b-a,.024,.18,.005,'+y'); B.box((a+b)/2,-.016,1.02,b-a,.032,.06,.006,'+y')
            vc((.60,.56,.47),.6); mold([(0,3.36),(.02,3.37),(.04,3.42),(.12,3.49),(.13,3.55)],0,ln,False)
    G=(.80,.88,.88)
    def counter(x0,x1,y0,y1,face,trays):
        """a glass counter: oak base, glass box on top. face: which way customers stand ('+x' or '+y')"""
        cx,cy,sx,sy=(x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0; vc((.13,.062,.033),.35); B.box(cx,cy,F,sx-.08,sy-.08,.10); B.box(cx,cy,F+.10,sx,sy,.42,.01); 
        n=max(1,round((sy if face=='+x' else sx)/.62))
        for i in range(n):
            if face=='+x':
                with B.at(x1,y0+sy*i/n,F,90): bulk(.03,sy/n-.03,.14,.48,-.004,(.16,.078,.042),1)
            else:
                with B.at(x0+sx*(i+1)/n,y1,F,180): bulk(.03,sx/n-.03,.14,.48,-.004,(.16,.078,.042),1)
        vc((.10,.028,.036),.95); B.box(cx,cy,F+.52,sx-.03,sy-.03,.012,0,'-z'); B.set(G,.05,mat='glass'); zt=F+.98
        B.poly([(x0,y0,zt),(x1,y0,zt),(x1,y1,zt),(x0,y1,zt)],toward=(cx,cy,99)); 
        for q,t in(([(x1,y0,F+.53),(x1,y1,F+.53),(x1,y1,zt),(x1,y0,zt)],(99,cy,0)),([(x0,y0,F+.53),(x1,y0,F+.53),(x1,y0,zt),(x0,y0,zt)],(cx,-99,0)),([(x0,y1,F+.53),(x1,y1,F+.53),(x1,y1,zt),(x0,y1,zt)],(cx,99,0))): B.poly(q,toward=t)
        B.set((.70,.78,.78),.05,mat='glass'); zs=F+.76; B.poly([(x0+.03,y0+.03,zs),(x1-.12,y0+.03,zs),(x1-.12,y1-.03,zs),(x0+.03,y1-.03,zs)],toward=(cx,cy,99)); vc((.52,.36,.15),.28,1)
        for x in(x0,x1):
            for y in(y0,y1): B.box(x,y,F+.52,.018,.018,.47)
        for z in(F+.52,F+.972): [B.box(cx,y,z,sx,.018,.014) for y in(y0,y1)]; [B.box(x,cy,z,.018,sy,.014) for x in(x0,x1)]
        ln,wd=(sy,sx) if face=='+x' else (sx,sy); m=max(1,int(ln/.42)); rr=random.Random(int(cx*7))
        for z in(F+.534,zs+.004):
            for i in range(m):
                u=(i+.5)/m*ln; w=.17; h=.115; v=.0; c=(cx-.02,y0+u) if face=='+x' else (x0+u,cy)
                if z>F+.6: h*=.9
                with B.at(c[0],c[1],z,(90 if face=='+x' else 180)+rr.uniform(-2,2)): vc((.10,.045,.025),.4); B.box(0,0,0,2*w+.02,2*h+.02,.016,.003,'-z'); art('coins',[(-w,-h,.0165),(w,-h,.0165),(w,h,.0165),(-w,h,.0165)],toward=(0,0,9)); vc((.80,.77,.70),.8); B.box(w*.55,-h-.028,0,.07,.035,.004)
        solid(x0,x1,y0,y1)
    counter(-82.75,-82.15,-23.0,-18.3,'+x',1); counter(-81.95,-79.75,-23.95,-23.40,'+y',1)
    vc((.13,.062,.033),.35); B.box(-85.80,-21.3,F,.36,4.2,.92,.01); B.box(-85.78,-21.3,F+.92,.44,4.3,.035,.008); solid(-86,-85.55,-23.5,-19.1)      # cabinets behind, with albums and boards
    with B.at(-86,-21.3-2.1,F,90):
        for z in(1.38,1.80,2.22): vc((.15,.072,.04),.4); B.box(2.1,-.11,z,4.2,.22,.028,.004,'+y')
        for x in(0,1.4,2.8,4.2): B.box(x,-.11,.95,.03,.22,1.62,.004,'+y')
        vc((.15,.072,.04),.4); B.box(2.1,-.13,2.56,4.3,.28,.05,.01,'+y'); r=random.Random(9)
        for k,z in enumerate((1.41,1.83,2.25)):
            x=.05
            while x<4.1:
                if min(abs(x-1.4),abs(x-2.8))<.05: x+=.06; continue
                if r.random()<.14: x+=r.uniform(.1,.3); continue
                w=r.uniform(.028,.055); h=r.uniform(.22,.28); vc(r.choice([(.030,.055,.10),(.11,.024,.022),(.028,.075,.05),(.10,.055,.028),(.030,.030,.034),(.30,.24,.15)]),.6); B.box(x+w/2,-.10,z,w-.003,.17,h,.003,'+y,-z'); x+=w
        for x in(.7,2.1,3.5): art('boards',quad(x-.30,x+.30,1.0,1.32,-.02),toward=(x,-9,1))
    for x,y in((-79.12,-22.2),(-79.12,-17.75)):     # the display windows: a low stage with velvet, easels, boards
        vc((.13,.062,.033),.4); B.box(x+.02,y,F,.74,2.86,.60,.006); vc((.085,.022,.030),.95); B.box(x+.02,y,F+.60,.70,2.82,.012); solid(x-.37,x+.62,y-1.45,y+1.45)
        for k in range(4):
            u=y-1.05+k*.70
            with B.at(x+.10,u,F+.612,90+(k%2*8-4),0,0):
                with B.at(0,0,0,0,0,-14): vc((.12,.055,.03),.4); w,h=(.26,.20) if k%2 else (.24,.18); B.box(0,.014,0,w*2+.03,.02,h*2+.03,.004); art('boards' if k%2 else 'coins',quad(-w,w,.015,h*2+.015,.002),toward=(0,-9,.1))
                vc((.10,.05,.03),.5); B.beam((0,.02,.30),(0,.20,0),.03,.012)
            if k<3: vc((.78,.75,.68),.8); B.box(x+.24,u+.35,F+.612,.05,.09,.05,.004)
    # the empty tray on the counter
    with B.at(-82.45,-20.15,F+.99,90-9):
        vc((.13,.060,.032),.35); [B.box(a,b,0,c,d,.030,.004) for a,b,c,d in((0,-.135,.38,.014),(0,.135,.38,.014),(-.183,0,.014,.256),(.183,0,.014,.256))]; vc((.15,.030,.042),.95); B.box(0,0,.002,.352,.256,.010,0,'-z')
        for i in range(6):
            for j in range(4): x,y=-.145+i*.058,-.093+j*.062; vc((.045,.010,.015),1); B.lathe([(.0225,.0125),(0,.0125)],x,y,0,14); vc((.24,.055,.07),.9); B.lathe([(.0222,.0122),(.0245,.0136),(.0262,.0122)],x,y,0,14)
    SPOT['tray']=dict(x=-81.55,y=-20.15,z=F,h=math.pi,look=[-82.45,-20.15,F+1.0])
    prop('shop','old-cash-register',-82.45,-22.35,F+.985,90,3600); vc((.80,.77,.70),.9); B.box(-82.42,-21.2,F+.985,.21,.30,.004); vc((.10,.10,.11),.35); B.tube([(-82.40,-21.12,F+.995),(-82.46,-21.25,F+.995)],.004,5); vc((.52,.36,.15),.3,1); B.lathe([(0,0),(.045,0),(.045,.006),(.035,.02),(.018,.034),(0,.038)],-82.32,-19.1,F+.985,14); B.lathe([(0,.036),(.008,.036),(.008,.046),(0,.048)],-82.32,-19.1,F+.985,8)
    with B.at(-82.38,-18.75,F+.985): vc((.05,.05,.055),.4); B.lathe([(0,0),(.075,0),(.075,.014),(.02,.02),(.014,.03),(.014,.20)],0,0,0,14); B.tube([(0,0,.20),(.02,.05,.30),(.0,.14,.36)],.009,6); B.lathe([(.045,.30),(.052,.33),(.048,.36),(0,.365)],0,.15,0,14)       # a magnifier lamp
    vc((.040,.060,.050),1); B.box(-82.44,-20.72,F+.985,.30,.26,.006,.002); vc((.05,.05,.055),.3); B.lathe([(.016,0),(.019,.003),(.019,.020),(.016,.024),(.0,.024)],-82.40,-20.66,F+.991,14); vc((.80,.78,.70),.8); B.box(-82.30,-19.62,F+.985,.055,.09,.003); vc((.10,.028,.036),.95); B.box(-80.0,-20.0,F+.006,.85,1.15,.010,.003)
    # the keypad by the door, on the inside of the pier
    ky=-19.35; kz=F+1.40
    with B.at(X1,ky,kz,-90): vc((.70,.68,.62),.45); B.box(0,-.016,-.10,.150,.032,.200,.006,'+y'); art('pad',quad(-.069,.069,-.093,.093,-.0325),toward=(0,-9,0)); vc((.60,.05,.03),.3); B.box(.056,-.033,.083,.008,.004,.008); vc((.55,.53,.48),.5); B.box(0,-.010,.10,.022,.016,C-kz-.1,0,'+y')
    SPOT['keypad']=dict(x=X1-.75,y=ky-.05,z=F,h=0.,look=[X1-.03,ky,kz])
    # coats: four hooks, three jackets, one empty
    hx=(-84.65,-84.05,-83.45,-82.85); hz=F+1.74
    with B.at(0,Y1,0): 
        vc((.16,.078,.042),.4); B.box(-83.75,-.014,hz-.05,2.45,.028,.13,.006,'+y')
        for i,x in enumerate(hx):
            vc((.50,.35,.15),.32,1); B.box(x,-.030,hz-.03,.035,.008,.09,.003); B.tube([(x,-.03,hz-.015),(x,-.075,hz-.022),(x,-.095,hz+.012)],.006,6); B.lathe([(0,-.008),(.009,-.005),(.009,.005),(0,.009)],x,-.096,hz+.016,8); B.tube([(x,-.03,hz+.035),(x,-.10,hz+.065)],.006,6); B.lathe([(0,-.010),(.011,-.005),(.011,.005),(0,.010)],x,-.105,hz+.068,8)
            vc((.80,.77,.68),.8); B.box(x,-.0295,hz+.050,.06,.003,.022)
            if i!=2: hung(x,hz-.02,i)
    ex=hx[2]; SPOT['hook']=dict(x=ex,y=Y1-1.05,z=F,h=math.pi/2,look=[ex,Y1-.06,hz-.05])
    # the back door, shut; the calendar beside it; a safe
    with B.at(X0,-24,F,90):
        casing(6.4,7.4,0,2.12,0,(.045,.095,.07),.10,.03); panel_door(6.4,7.4,.01,2.10,-.004,(.050,.105,.078),.02,knob=6.48); vc((.55,.54,.50),.35,1); B.box(6.9,-.035,1.05,.86,.03,.05,.006); art('closed',quad(6.80,7.00,1.55,1.66,-.02),toward=(6.9,-9,1))
        with node('cal_shop'): B.tex('cal_shop'); B.poly(quad(5.63,5.95,1.33,1.79,-.036),uv=[(0,0),(1,0),(1,1),(0,1)],toward=(6,-9,1.5))
        vc((.3,.3,.3),.4,1); B.cyl((5.79,0,1.785),(5.79,-.045,1.785),.004,seg=5); SPOT['calendar']=dict(x=X0+.95,y=-24+5.79,z=F,h=math.pi,look=[X0+.04,-24+5.79,F+1.56])
    with B.at(-83.9,-23.55,F): vc((.035,.050,.045),.45); B.box(0,0,0,.70,.72,1.05,.02); vc((.05,.07,.062),.4); B.box(0,.372,.06,.60,.03,.93,.01); vc((.50,.35,.15),.3,1); B.lathe([(0,.40),(.045,.40),(.05,.387),(.05,.38)][::-1],-.08,0,.62,18,'y'); [B.cyl((.14,.42,.55),(.14+.09*math.cos(a),.42,.55+.09*math.sin(a)),.007,seg=5) for a in(0,2.1,4.2)]; B.lathe([(0,.44),(.02,.435),(.02,.38)][::-1],.14,0,.55,8,'y')
    solid(-84.25,-83.55,-23.92,-23.1); vc((.42,.30,.19),.9); B.box(-84.0,-23.55,F+1.05,.42,.30,.22,.004)
    # light: three milk glass globes on brass stems
    for y in(-22.2,-19.9,-17.6):
        x=-81.3 if y>-23 else 0; vc((.50,.35,.15),.35,1); B.lathe([(.07,0),(.07,-.02),(.02,-.05),(0,-.05)][::-1],x,y,C+.03,12); B.cyl((x,y,C),(x,y,C-.50),.009,seg=6); B.lathe([(.06,-.50),(.065,-.56),(.0,-.56)][::-1],x,y,C,12); B.set((1,.90,.72),.3,mat='glowS'); B.lathe(ball(.140,-.680,.42,12),x,y,C,22); light('S',x,y,C-.98,104,.13)
    B.tex('art',(.55,.52,.50)); B.poly([(-81.6,-21.0,F+.012),(-79.7,-21.0,F+.012),(-79.7,-19.0,F+.012),(-81.6,-19.0,F+.012)],uv=[uvart('rug',a,b) for a,b in((0,0),(0,1),(1,1),(1,0))],toward=(-80,-20,99))
    with B.at(-81.35,Y1,F): vc((.13,.062,.033),.4); B.box(0,-.012,1.35,1.02,.024,.66,.006,'+y'); art('boards',quad(-.47,.47,1.39,1.97,-.026),toward=(0,-9,1.6))
    with B.at(-80.0,-23.98,F,180): vc((.5,.36,.16),.35,1); B.box(0,-.012,1.45,.66,.024,.52,.006,'+y'); art('pic1',quad(-.29,.29,1.49,1.93,-.026),toward=(0,-9,1.6))
HZ=np.load(TX+'hung.npz')
def hung(x,z,seed):
    """our tan work jacket hanging by its collar: gathered at the top, folds running down, round shop patch on the chest"""
    P_,T_,U=HZ['P'],HZ['t'],HZ['uv']; top=P_[:,1].max(); r=random.Random(seed+4); ph=r.uniform(0,6); X=P_[:,0]; Y=P_[:,1]-top; s=np.clip(-Y/.62,0,1); ax=np.abs(X); g=np.where(ax>.24,.24+(ax-.24)*.42,ax)*(.60+.24*s); XX=np.sign(X)*g; ZZ=Y*1.06-np.clip(ax-.24,0,1)*.42+.06*(1-s)*np.clip(ax/.24,0,1)*0; fold=.020*np.sin(X*46+ph+3*Y)*(.35+.9*s)+.012*np.sin(X*23+ph*2-4*Y); D=-(.050+.060*np.sqrt(np.clip(1-(g/(.30))**2,0,1))+fold*np.clip(1.2-ax*1.5,.3,1))
    V=[(x+float(a),float(b),z+float(c)) for a,b,c in zip(XX,D,ZZ)]; x0,y0,w,h=ART['R']['jacket']; W,H=ART['size']; uv=[((x0+1+u*(w-2))/W,1-(y0+1+v*(h-2))/H) for u,v in U]; B.tex('art',(1.0,.97,.93)); 
    for t in T_: B.poly([V[i] for i in t],uv=[uv[i] for i in t],toward=(x,-99,z-.3),smooth=True)
    vc((.10,.075,.05),.95); B.poly([(x-.07,-.030,z-.09),(x+.07,-.030,z-.09),(x+.155,-.030,z-.60),(x-.155,-.030,z-.60)],toward=(x,-9,z-.3))
    # the patch: laid on the cloth, wearer's left chest (right side as we look)
    cx,cy=.125,top-.235; q=int(np.argmin((X-cx)**2+(P_[:,1]-cy)**2)); c=Vector(V[q]); n=20; B.tex('art'); B.poly([(c.x+.040*math.cos(a),c.y-.010+.0*math.cos(a),c.z+.040*math.sin(a)) for a in np.arange(n)/n*math.tau],uv=[uvart('patch',.5+.485*math.cos(a),.5+.485*math.sin(a)) for a in np.arange(n)/n*math.tau],toward=(c.x,-99,c.z)); vc((.13,.10,.06),.9); B.lathe([(.040,-.004),(.0415,.0),(.040,.012)],c.x,c.y-.006,c.z,20,'y')
# ------------------------------------------------------------------ put it together
A_=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; FAST='fast' in A_
exec(compile(open(HERE+'/behind.py',encoding='utf8').read(),'behind.py','exec'))
street()
with use('town'): town()
with use('back'): behind()
with use('room'): room()
with use('shop'): shop()
SPOT['window']=dict(x=-60.78,y=.46,z=2.7,h=round(math.atan2(-20.5-.46,-77.7+60.78),4),eye=4.3,fov=13,look=[-77.7,-20.5,.55]); SPOT['shopDoor']=dict(x=-77.2,y=-20.0,z=G0,h=math.pi,look=[-78.6,-20,.4]); SPOT['door']=dict(x=-77.7,y=-20.5,z=G0,h=round(math.atan2(.46+20.5,-60.78+77.7),4)); SPOT['streetDoor']=dict(x=-62.6,y=-6.,z=G0,h=0.); SPOT['court']=dict(x=-15,y=-29,z=G0,h=math.pi)
# floors: x0,x1,y0,y1,z at y0,z at y1
FLOOR+=[[-65,-61.26,-31.5,16,G0,G0],[-78.6,-75,-31.5,16,G0,G0],[-75,-65,-41,16,RD,RD],[-130,-75,-41,-31.5,RD,RD],[-65,-6,-41,-31.5,RD,RD],[-61.5,-15,-31.5,-26,G0,G0],[-130,-78.5,-31.5,-26,G0,G0],[-130,-6,-44.5,-41,G0,G0],[-86,-78.5,-24,-16,G0,G0],[-61.5,-55.15,-6.6,-5.2,G0,G0],[-56.35,-55.15,-5.2,.2,G0,2.7],[-56.5,-55.15,.2,2.2,2.7,2.7],[-61.28,-56.35,-3,3,2.7,2.7]]
SOLID+=[[-100,-78.5,-16,90],[-100,-78.5,-26,-24],[-78.72,-78.5,-24,-20.48],[-78.72,-78.5,-19.52,-16],[-100,-86,-24,-16],[-61.5,-61.28,-5.45,16],[-61.5,-49,-26,-6.6],[-61.5,-61.26,-6.6,-6.55],[-61.5,-56.35,-5.2,-3.0],[-56.5,-56.35,-3.0,.75],[-56.5,-56.35,1.65,3],[-55.15,-48,-7,3],[-61.5,-48,3,16],[-56.35,-55.15,2.2,3],[-49,-15,-26,-15],[-130,-78.5,-26,-25.9],[-130,-6,-46,-44.5],[-120,-108,-60,-20]]
MEANS=ART['mean']; MEANS['grass']=json.load(open(TX+'more.json'))['grass']
GLOW={'glowR':((1,1,1),1.6,'R'),'glowS':((1,1,1),2.2,'S'),'lit':((1,1,1),.35,'B')}
objs={}
for n,g in P.items():
    o=g.build(); o.name=n
    if EXTRA[n]: 
        act(o); [e.select_set(True) for e in EXTRA[n]]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1.5e-4)
    if n=='canal':
        near=lambda c:-79.6<c.x<-72.4 and -27.2<c.y<-13.6 and c.z<3.35; F_=[f for f in bm.faces if near(f.calc_center_median()) and max(v.co.y for v in f.verts)<-9]; F_i={f.index for f in F_}; b2=bm.copy(); b2.faces.ensure_lookup_table(); bmesh.ops.delete(b2,geom=[f for f in b2.faces if f.index not in F_i],context='FACES'); bmesh.ops.delete(bm,geom=F_,context='FACES'); me2=o.data.copy(); b2.to_mesh(me2); b2.free(); o2=bpy.data.objects.new('near',me2); sc.collection.objects.link(o2); me2.uv_layers.active=me2.uv_layers['uv']; me2.color_attributes.active_color=me2.color_attributes['c']; objs['near']=o2; print('BUILT near',sum(len(p.vertices)-2 for p in me2.polygons))
    bm.to_mesh(o.data); bm.free(); o.data.color_attributes.active_color=o.data.color_attributes['c']; o.data.uv_layers.active=o.data.uv_layers['uv']; objs[n]=o
    c={}; 
    for p in o.data.polygons: m=o.data.materials[p.material_index].name; c[m]=c.get(m,0)+len(p.vertices)-2
    print('BUILT',n,sum(c.values()),c,round(time.time()-T0,1),'s')
glows=[]
for m in bpy.data.materials:
    n=m.name.split('.')[0]; m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF') or nt.nodes.new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=0; v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'
    if n in('glass','glowA','glowB'): t=nt.nodes.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.90,.92,.92,1); nt.links.new(t.outputs[0],nt.nodes['Material Output'].inputs[0])
    elif n=='ghost': t=nt.nodes.new('ShaderNodeBsdfTransparent'); nt.links.new(t.outputs[0],nt.nodes['Material Output'].inputs[0])
    elif n=='flora':
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(TX+'more.png',check_existing=True); q=nt.nodes.new('ShaderNodeUVMap'); q.uv_map='uv'; nt.links.new(q.outputs[0],t.inputs[0]); b.inputs['Base Color'].default_value=(.16,.13,.10,1); nt.links.new(t.outputs[1],b.inputs['Alpha'])
    elif n in GLOW: e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*GLOW[n][0],1); e.name='E_'+GLOW[n][2]; e.inputs[1].default_value=0; m['strength']=GLOW[n][1]; m['kind']=GLOW[n][2]; nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0])
    elif n in('art','pane','cal_shop','cal_room','more'):
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(TX+('art.png' if n in('art','pane') else n+'.png'),check_existing=True); q=nt.nodes.new('ShaderNodeUVMap'); q.uv_map='uv'; nt.links.new(q.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs['Base Color'])
    elif n in MEANS: x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[6].default_value=(*[min(1,q) for q in MEANS[n]],1); nt.links.new(v.outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],b.inputs['Base Color'])
    else: nt.links.new(v.outputs[0],b.inputs['Base Color'])
W_o=sc.world; W_o.use_nodes=True; nt=W_o.node_tree; bg=next((n for n in nt.nodes if n.type=='BACKGROUND'),None) or nt.nodes.new('ShaderNodeBackground'); wo=next((n for n in nt.nodes if n.type=='OUTPUT_WORLD'),None) or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],wo.inputs[0]); bg.inputs[0].default_value=(1,1,1,1)
az,alt=math.radians(-32),math.radians(17); SUND=Vector((math.cos(az)*math.cos(alt),math.sin(az)*math.cos(alt),math.sin(alt))); sl=bpy.data.lights.new('sun','SUN'); sl.energy=3.14159; sl.angle=.02; so=bpy.data.objects.new('sun',sl); so.rotation_euler=SUND.to_track_quat('Z','Y').to_euler(); so['kind']='sun'; sc.collection.objects.link(so)
json.dump(dict(spots=SPOT,solid=SOLID,floor=[[r3(v) for v in f] for f in FLOOR],hinge={k:[r3(v) for v in h] for k,h in HINGE.items()},nodes=NODES,sun=[r3(v) for v in SUND],lamps=[[o['kind'],*[r3(v) for v in o.location],o.data.energy] for o in LAMPS],mean=MEANS),open(W_+'street.json','w'))
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(W_+'canal.blend')); print('SAVED',round(time.time()-T0,1),'s')
