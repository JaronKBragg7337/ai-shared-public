# The Road: one place at a time. Ground, buildings, fixed machines and clutter, with the lamp, sky and bounce light baked in; the page adds the sun.
#   blender -b --python zone.py -- harvest [fast] [preview]
import sys,os,math,json,random,time; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import bpy,bmesh,numpy as np; from rk import *; from land import *; from mathutils import Vector,Matrix
A=sys.argv[sys.argv.index('--')+1:]; Z=A[0]; FAST='fast' in A; ROOT=os.path.dirname(HERE); OUT=ROOT+'/site/road/assets/world/'; TMP=os.environ['ROAD_TMP']; T0=time.time()
_,xa,xb=next(z for z in ZONES if z[0]==Z); YA,YB=-78.,92.; reset(); gpu(); rng=random.Random(sum(map(ord,Z))); sc=bpy.context.scene
B=K('built'); LAMPS=[]; SOLID=[]; TREES=[]; SPOTS={}; WALL=[]; INSIDE=[]
def lamp(x,y,z,sx,sy,w,c=(1,.86,.68),shape=True,down=True):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=w; l.color=c; o=bpy.data.objects.new('l',l); o.location=(x,y,z-.06); sc.collection.objects.link(o); LAMPS.append(o)
    if shape: B.set((.95,.9,.8),.3,mat='glow'); B.poly([(x-sx/2,y-sy/2,z-.05),(x+sx/2,y-sy/2,z-.05),(x+sx/2,y+sy/2,z-.05),(x-sx/2,y+sy/2,z-.05)],toward=(x,y,z-9)); B.set((.55,.56,.57),.4,1); B.box(x,y,z-.045,sx+.08,sy+.08,.07,skip='-z')
def solid(x,y,sx,sy): SOLID.append([round(x-sx/2,2),round(y-sy/2,2),round(x+sx/2,2),round(y+sy/2,2)])
def sign(x,y,z,w,h,txt,rz=0,post=True,bg='#0b5a2b',fg='#fff',size=None,frame=True):
    """a real sign: the page paints the words"""
    WALL.append(dict(x=x,y=y,z=z,w=w,h=h,t=txt,rz=rz,bg=bg,fg=fg,**({'s':size} if size else {})))
    if frame:
        with B.at(x,y,z,rz): B.set((.45,.46,.47),.4,1); B.box(0,.03,-h/2,w,.03,h)
    if post:
        with B.at(x,y,0,rz): B.set((.42,.43,.44),.45,1); [B.box(s*w*.32,.07,0,.07,.07,z+h*.3) for s in (-1,1)]
def tree(x,y,s=None,k=None): TREES.append([round(x,2),round(y,2),round(float(ground(x,y)),2),round(s or rng.uniform(.78,1.12),2),round(rng.uniform(0,6.28),2),rng.choice([0,0,1,1,2]) if k is None else k])
def forest(x0,y0,x1,y1,n,keep=lambda x,y:True,md=3.4,sap=.22):
    c=0
    for _ in range(n*14):
        if c>=n: break
        x,y=rng.uniform(x0,x1),rng.uniform(y0,y1)
        if not keep(x,y) or abs(y-float(cy(x)))<6.4+float(rout(x)) or any((x-t[0])**2+(y-t[1])**2<md*md for t in TREES[-260:]): continue
        tree(x,y,k=3 if rng.random()<sap else None); c+=1
def fence(pts,h=1.2):
    for a,b in zip(pts,pts[1:]):
        L=math.dist(a,b); n=max(1,round(L/3))
        for i in range(n+1): x=a[0]+(b[0]-a[0])*i/n; y=a[1]+(b[1]-a[1])*i/n; g=float(ground(x,y)); B.tex('roughwood',(.9,.88,.85)); B.cyl((x,y,g-.1),(x,y,g+h),.055,seg=6)
        for z in (.35,.7,1.05): B.set((.35,.35,.36),.5,1); B.beam((*a,float(ground(*a))+z),(*b,float(ground(*b))+z),.008,.008)
def pole(x,y,h=9.5):
    g=float(ground(x,y)); B.tex('roughwood',(.75,.68,.6)); B.cyl((x,y,g-.2),(x,y,g+h),.15,.10,8); B.box(x,y,g+h-.7,.12,2.4,.12); B.set((.35,.2,.1),.3); [B.cyl((x,y+d,g+h-.58),(x,y+d,g+h-.42),.045,seg=6) for d in (-1.1,-.4,.4,1.1)]; B.set((.5,.52,.53),.5,1); B.cyl((x,y-.32,g+h-2.2),(x,y-.32,g+h-1.3),.2,seg=10)
def wires(ps,h=9.5):
    B.set((.03,.03,.03),.7)
    for (x0,y0),(x1,y1) in zip(ps,ps[1:]):
        for d in (-1.1,-.4,.4,1.1):
            z0,z1=float(ground(x0,y0))+h-.42,float(ground(x1,y1))+h-.42; P=[(x0+(x1-x0)*t,y0+d+(y1-y0)*t,z0+(z1-z0)*t-1.1*4*t*(1-t)) for t in np.linspace(0,1,7)]; [B.beam(a,b,.018,.018,caps=False) for a,b in zip(P,P[1:])]
def cone(x,y): B.set((.95,.20,.02),.5); B.box(x,y,0,.36,.36,.03); B.cyl((x,y,.03),(x,y,.72),.14,.03,10); B.set((.9,.9,.9),.4); B.cyl((x,y,.34),(x,y,.48),.095,.07,10,caps=False)
def barrel(x,y,c=(.05,.12,.35)): B.set(c,.4); B.lathe([(0,.0),(.29,.0),(.29,.02),(.285,.30),(.30,.32),(.285,.34),(.285,.58),(.30,.60),(.285,.62),(.29,.88),(.26,.88),(0,.86)],x,y,0,16)
def ext(x,y,z=.9): B.set((.65,.02,.02),.3); B.cyl((x,y,z),(x,y,z+.42),.075,seg=10); B.set((.05,.05,.05),.5); B.cyl((x,y,z+.42),(x,y,z+.50),.03,seg=6)
def steel_shed(x0,y0,x1,y1,h,rise=1.8,bays=6,roof=True,col=(.32,.09,.07),wall=None,open_='',trim=(.75,.75,.73),sky=False):
    """a steel frame shed: posts, rafters, purlins, tin roof; walls where asked: {'n':(z0,z1),...}"""
    ym=(y0+y1)/2; B.set(col,.5)
    for i in range(bays+1):
        x=x0+(x1-x0)*i/bays
        for y in (y0,y1): B.box(x,y,0,.26,.30,h,.0); solid(x,y,.3,.34)
        B.beam((x,y0,h),(x,ym,h+rise),.20,.42); B.beam((x,y1,h),(x,ym,h+rise),.20,.42); B.beam((x,y0+.3,h-.9),(x,y0+2,h+.2),.14,.14); B.beam((x,y1-.3,h-.9),(x,y1-2,h+.2),.14,.14)
    for f in (.08,.3,.55,.8): [B.beam((x0,a+(ym-a)*f,h+rise*f+.27),(x1,a+(ym-a)*f,h+rise*f+.27),.08,.16) for a in (y0,y1)]
    if roof:
        ov=.7; dz=rise/(ym-y0)*ov
        for a,s in ((y0,-1),(y1,1)):
            e=(a+s*ov); B.tex('iron',(1.0,1.02,1.03)); q=[(x0-ov,e,h+.36-dz),(x1+ov,e,h+.36-dz),(x1+ov,ym,h+rise+.36),(x0-ov,ym,h+rise+.36)]; B.poly(q,toward=(0,a*1,999)); B.poly([(p[0],p[1],p[2]-.03) for p in q],toward=(0,ym,-999))
            if sky:
                for i in range(bays): xs=x0+(x1-x0)*(i+.5)/bays; f0,f1=.38,.78; B.set((.8,.86,.9),.2,mat='skylight'); B.poly([(xs-.6,a+(ym-a)*f0,h+rise*f0+.40),(xs+.6,a+(ym-a)*f0,h+rise*f0+.40),(xs+.6,a+(ym-a)*f1,h+rise*f1+.40),(xs-.6,a+(ym-a)*f1,h+rise*f1+.40)],toward=(0,0,999)); B.poly([(xs-.6,a+(ym-a)*f0,h+rise*f0+.32),(xs+.6,a+(ym-a)*f0,h+rise*f0+.32),(xs+.6,a+(ym-a)*f1,h+rise*f1+.32),(xs-.6,a+(ym-a)*f1,h+rise*f1+.32)],toward=(0,0,-999)); lamp(xs,a+(ym-a)*.58,h+rise*.58+.1,1.2,2.4,260,(.82,.91,1),shape=False)
def panel(x0,y0,x1,y1,z0,z1,mat='iron',tint=(.62,.66,.62),holes=(),th=.12,inner=None):
    """a straight wall with openings; holes: (along0, along1, z0, z1)"""
    L=math.dist((x0,y0),(x1,y1)); ux,uy=(x1-x0)/L,(y1-y0)/L; cuts=sorted({0,L,*[h for q in holes for h in q[:2]]}); zs=sorted({z0,z1,*[h for q in holes for h in q[2:4]]})
    for a,b in zip(cuts,cuts[1:]):
        for c,d in zip(zs,zs[1:]):
            m=((a+b)/2,(c+d)/2)
            if any(q[0]<m[0]<q[1] and q[2]<m[1]<q[3] for q in holes): continue
            with B.at(x0+ux*(a+b)/2,y0+uy*(a+b)/2,0,math.degrees(math.atan2(uy,ux))):
                sk=[]; 
                B.tex(mat,tint) if mat in TILE else B.set(tint,.6)
                hx=(b-a)/2; B.poly([(-hx,-th/2,c),(hx,-th/2,c),(hx,-th/2,d),(-hx,-th/2,d)],toward=(0,-9,m[1])); 
                if inner: B.tex(inner[0],inner[1]) if inner[0] in TILE else B.set(inner[1],.7)
                B.poly([(-hx,th/2,c),(hx,th/2,c),(hx,th/2,d),(-hx,th/2,d)],toward=(0,9,m[1])); B.set((.35,.36,.36),.6)
                if d==z1: B.poly([(-hx,-th/2,d),(hx,-th/2,d),(hx,th/2,d),(-hx,th/2,d)],toward=(0,0,99))
    B.set((.22,.23,.24),.5)
    for a,b,c,d in holes:
        with B.at(x0+ux*(a+b)/2,y0+uy*(a+b)/2,0,math.degrees(math.atan2(uy,ux))): w=b-a; [B.box(s*w/2,0,c,.10,th+.06,d-c) for s in (-1,1)]; B.box(0,0,d-.05,w+.1,th+.06,.10); c>.05 and B.box(0,0,c-.05,w+.1,th+.10,.08)
    segs=[(0,L)]
    for a,b,c,d in holes:
        if c<.5: segs=[q for s0,s1 in segs for q in ((s0,min(s1,a)),(max(s0,b),s1)) if q[1]-q[0]>.05]
    if z0<1:
        for a,b in segs: x_a,y_a,x_b,y_b=x0+ux*a,y0+uy*a,x0+ux*b,y0+uy*b; solid((x_a+x_b)/2,(y_a+y_b)/2,abs(x_b-x_a)+.3,abs(y_b-y_a)+.3)
def glass(x0,y0,x1,y1,z0,z1,mull=1.6,fr=(.10,.10,.11)):
    L=math.dist((x0,y0),(x1,y1)); n=max(1,round(L/mull)); B.set((.75,.85,.88),.05,mat='glass'); B.poly([(x0,y0,z0),(x1,y1,z0),(x1,y1,z1),(x0,y0,z1)]); B.set(fr,.4,1)
    for i in range(n+1): t=i/n; B.box(x0+(x1-x0)*t,y0+(y1-y0)*t,z0,.07,.09,z1-z0)
    for z in (z0,z1): B.beam((x0,y0,z),(x1,y1,z),.08,.08)
def slab(x0,y0,x1,y1,mat='concrete',z=.03,tint=(1,1,1),h=.12): B.tex(mat,tint); B.box((x0+x1)/2,(y0+y1)/2,z-h,x1-x0,y1-y0,h,skip='-z')
def lines(x0,y0,x1,y1,w=.1,c=(.80,.58,.03),z=.036):
    B.set(c,.7); d=Vector((x1-x0,y1-y0,0)); n=Vector((-d.y,d.x,0)).normalized()*w/2; a,b=Vector((x0,y0,z)),Vector((x1,y1,z)); B.poly([a-n,b-n,b+n,a+n],toward=(x0,y0,99))
def duct(pts,r=.2): B.set((.60,.62,.64),.32,1); [B.cyl(a,b,r,seg=12,caps=False) for a,b in zip(pts,pts[1:])]; [B.lathe([(0,-r),(r*.7,-r*.7),(r,0),(r*.7,r*.7),(0,r)],*p,seg=10) for p in pts[1:-1]]
def rollers(x0,x1,y,w=.8,z=.8,c=(.10,.22,.12),step=.35):
    B.set(c,.45); [B.box((x0+x1)/2,y+s*w/2,z-.16,abs(x1-x0),.07,.16) for s in (-1,1)]; n=max(1,round(abs(x1-x0)/2.4)); [B.box(x0+(x1-x0)*(i+.5)/n,y+s*w/2,0,.08,.08,z-.16) for i in range(n) for s in (-1,1)]; B.set((.55,.56,.58),.3,1); m=int(abs(x1-x0)/step); [B.cyl((min(x0,x1)+(i+.5)*step,y-w/2,z-.04),(min(x0,x1)+(i+.5)*step,y+w/2,z-.04),.045,seg=8,caps=False) for i in range(m)]; solid((x0+x1)/2,y,abs(x1-x0),w+.1)
def boards(x,y,z,l,w,h,rows=8,cols=8,stick=False,rz=0,tint=(1.02,.88,.64),mat='oak'):
    """a pack of boards; with stickers there is air between the layers"""
    with B.at(x,y,z,rz):
        if stick:      # drawn layers on a plain block; the pack we follow is modelled board by board in the page
            v=h/1.13; k=rng.uniform(.88,1.10); tt=tuple(c*k/d for c,d in zip(tint,(1.02,.88,.64)))
            for s in (-1,1): B.tex('stackside',tt); B.poly([(-l/2,s*w/2,0),(l/2,s*w/2,0),(l/2,s*w/2,h),(-l/2,s*w/2,h)],uv=[(0,0),(l/3,0),(l/3,v),(0,v)],toward=(0,s*99,h/2)); B.tex('stackend',tt); B.poly([(s*l/2,-w/2,0),(s*l/2,w/2,0),(s*l/2,w/2,h),(s*l/2,-w/2,h)],uv=[(0,0),(1,0),(1,v),(0,v)],toward=(s*99,0,h/2))
            B.tex(mat,tuple(c*k for c in tint)); B.poly([(-l/2,-w/2,h),(l/2,-w/2,h),(l/2,w/2,h),(-l/2,w/2,h)],toward=(0,0,99)); return
        t=.027; gap=.022 if stick else .001; n=max(1,int(h/(t+gap)))
        for i in range(n):
            zz=i*(t+gap); k=rng.uniform(.88,1.10); B.tex(mat,tuple(c*k for c in tint)); B.box(rng.uniform(-.02,.02),0,zz,l,w,t)
            if stick and i<n-1: B.tex('roughwood',(1.5,1.3,1)); [B.box(-l/2+.05+j*(l-.1)/4,0,zz+t,.035,w+.02,gap) for j in range(5)]
def logpile(x,y,l,n,r=.24,rows=4,rz=0,bare=False):
    with B.at(x,y,0,rz):
        for k in range(rows):
            for i in range(n-k):
                rr=r*rng.uniform(.8,1.15); yy=(i-(n-k-1)/2)*r*2.02; zz=r+k*r*1.75; dx=rng.uniform(-.25,.25); B.tex('bark',tuple([rng.uniform(.8,1.1)]*3)) if not bare else B.tex('oak',(1,.85,.62)); B.cyl((-l/2+dx,yy,zz),(l/2+dx,yy,zz),rr,rr*.9,11,capmat='logend')
    a=math.radians(rz); w=n*r*2.02; solid(x,y,abs(l*math.cos(a))+abs(w*math.sin(a)),abs(l*math.sin(a))+abs(w*math.cos(a)))
def spot(n,x,y,rz=0): SPOTS[n]=[round(x,2),round(y,2),rz]
exec(open(HERE+'/z_%s.py'%Z).read())
# ------------------------------------------------ the ground: heights, then what lies on it (gravel, mud, snow, woods or grass)
step=2.5; nx=int(round((xb-xa)/step)); ny=int(round((YB-YA)/step)); gx=np.linspace(xa,xb,nx+1); gy=np.linspace(YA,YB,ny+1); GX,GY=np.meshgrid(gx,gy,indexing='ij'); GZ=ground(GX,GY)-.02
vs=[(float(GX[i,j]),float(GY[i,j]),float(GZ[i,j])) for i in range(nx+1) for j in range(ny+1)]; idx=lambda i,j:i*(ny+1)+j; fs=[(idx(i,j),idx(i+1,j),idx(i+1,j+1),idx(i,j+1)) for i in range(nx) for j in range(ny)]
me=bpy.data.meshes.new('ground'); me.from_pydata(vs,[],fs); me.update(); G=bpy.data.objects.new('ground',me); sc.collection.objects.link(G); uvl=me.uv_layers.new(name='uv'); C=np.array([v.co[:2] for v in me.vertices]); lv=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',lv); uv=np.stack([(C[lv,0]-xa)/(xb-xa),(C[lv,1]-YA)/(YB-YA)],1).astype(np.float32); uvl.data.foreach_set('uv',uv.ravel()); [setattr(p,'use_smooth',True) for p in me.polygons]; me.materials.append(bpy.data.materials.new('ground'))
W,H=(1024,1024); px=(np.arange(W)+.5)/W*(xb-xa)+xa; py=(np.arange(H)+.5)/H*(YB-YA)+YA; PX,PY=np.meshgrid(px,py); n1=fbm(PX,PY,9,1); n2=fbm(PX,PY,2.2,5); d=np.abs(PY-cy(PX)); R=np.zeros((H,W)); M=np.zeros((H,W)); S=np.zeros((H,W)); F=np.zeros((H,W))
rect=lambda x0,y0,x1,y1,soft=1.5:1-sm(-soft*.2,soft,np.hypot(np.maximum(np.maximum(x0-PX,PX-x1),0),np.maximum(np.maximum(y0-PY,PY-y1),0))+(n1-.5)*3.2+(n2-.5)*1.4)
def path(pts,w,soft=1.2):
    o=np.zeros((H,W))
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]): dx,dy=x1-x0,y1-y0; t=np.clip(((PX-x0)*dx+(PY-y0)*dy)/(dx*dx+dy*dy+1e-9),0,1); o=np.maximum(o,1-sm(w-soft*.3,w+soft,np.hypot(PX-x0-dx*t,PY-y0-dy*t)+(n1-.5)*2+(n2-.5)))
    return o
GROUND(); shoulder=1-sm(rout(PX)+.7,rout(PX)+2.6,d+(n1-.5)*2.0); R=np.maximum(R,shoulder*.9); S=np.clip(S,0,1)*(1-np.clip(R*1.1,0,1))*(1-np.clip(M*.85,0,1)); np.savez_compressed(TMP+'/splat_%s.npz'%Z,a=np.stack([R,M,S,F],2).astype(np.float32))
from subprocess import run
def web(a,f,q=88): np.save(TMP+'/w_%s.npy'%Z,(np.clip(a,0,1)*255).astype(np.uint8)); run(['python','-c',"import numpy as np,sys; from PIL import Image; a=np.load(sys.argv[1]); Image.fromarray(a).save(sys.argv[2],quality=int(sys.argv[3]),method=5,exact=True)",TMP+'/w_%s.npy'%Z,f,str(q)],check=True)
web(np.stack([R,M,S],2)[::-1],OUT+Z+'_mix.webp',90); web(np.repeat(F[::4,::4,None],3,2)[::-1],OUT+Z+'_wood.webp',80)
# the road itself: two sides, measured out from the middle; the page paints the lines
P=K('road'); xs=np.arange(max(xa,100.),xb+.1,2.0)
for a,b in zip(xs,xs[1:]):
    for s in (-1,1):
        for k in range(3):
            q=[]
            for x,f in ((a,k/3),(b,k/3),(b,(k+1)/3),(a,(k+1)/3)): i,o=float(rin(x)),float(rout(x)); v=(o-i)*f; q.append(((x,float(cy(x))+s*(i+v),float(cz(x))+.045-.03*f),(x,v)))
            P.mat='road4' if 715<a+1<838 else 'road2'; P.c=(1,1,1,1); P.poly([p for p,_ in q],uv=[u for _,u in q],toward=(a,0,999),smooth=True)
EXTRA_ROAD(P) if 'EXTRA_ROAD' in globals() else None
obs=[G]; built=B.build(); obs.append(built)
if P.f: road=P.build(); obs.append(road)
print('BUILT',Z,'tris',{o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in obs},'trees',len(TREES),round(time.time()-T0,1),'s')
# ------------------------------------------------ light. The sky and lamps are baked; the sun's own light is taken out again, because the page's sun does that with moving shadows.
SUN=Vector((-.55,-.66,.50)).normalized()      # from the south-west, low: a late December afternoon
W_=sc.world; W_.use_nodes=True; bg=W_.node_tree.nodes['Background'] if 'Background' in W_.node_tree.nodes else W_.node_tree.nodes.new('ShaderNodeBackground'); wo=next((n for n in W_.node_tree.nodes if n.type=='OUTPUT_WORLD'),None) or W_.node_tree.nodes.new('ShaderNodeOutputWorld'); W_.node_tree.links.new(bg.outputs[0],wo.inputs[0]); bg.inputs[0].default_value=(.50,.66,1.0,1); bg.inputs[1].default_value=.62
sl=bpy.data.lights.new('sun','SUN'); sl.energy=3.6; sl.color=(1,.83,.62); sl.angle=.01; so=bpy.data.objects.new('sun',sl); so.rotation_euler=SUN.to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(so)
MEAN={'bark':(.10,.09,.05),'leaves':(.13,.09,.035),'gravel':(.28,.16,.07),'asphalt':(.10,.10,.09),'iron':(.40,.45,.42),'plank':(.055,.035,.025),'concrete':(.10,.10,.09),'precast':(.31,.24,.17),'rust':(.4,.27,.1),'brick':(.15,.09,.07),'oak':(.27,.20,.13),'parquet':(.30,.16,.07),'roughwood':(.15,.12,.095),'block':(.06,.05,.03),'ground':(.16,.13,.09),'stackside':(.25,.16,.08),'stackend':(.22,.12,.06)}
for m in bpy.data.materials:
    m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF'); n=m.name.split('.')[0]; v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'; b.inputs['Roughness'].default_value=.9
    if n in('glass','skylight'): b.inputs['Alpha'].default_value=.12; continue
    if n in MEAN and n!='ground': x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.clamp_result=False; x.inputs[0].default_value=1; x.inputs[6].default_value=(*MEAN[n],1); nt.links.new(v.outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],b.inputs['Base Color'])
    elif n=='ground': b.inputs['Base Color'].default_value=(*MEAN['ground'],1)
    elif n.startswith('road'): b.inputs['Base Color'].default_value=(.1,.1,.09,1)
    else: nt.links.new(v.outputs[0],b.inputs['Base Color'])
RNG=3.0
def lightmap(ob,size,smart=True,f=1.0):
    me=ob.data; lm=me.uv_layers.new(name='lm'); me.uv_layers.active=lm; act(ob)
    if smart: bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.lightmap_pack(PREF_CONTEXT='ALL_FACES',PREF_PACK_IN_ONE=True,PREF_NEW_UVLAYER=False,PREF_BOX_DIV=24,PREF_MARGIN_DIV=.12) if False else bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0012); bpy.ops.object.mode_set(mode='OBJECT')
    else: u=np.empty(len(me.loops)*2,np.float32); me.uv_layers['uv'].data.foreach_get('uv',u); lm.data.foreach_set('uv',u if ob is G else LMROAD(ob))
    im=bpy.data.images.new('b_'+ob.name,size,size,float_buffer=True); 
    for m in me.materials: n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; n.name='BAKE'; m.node_tree.nodes.active=n
    bk=lambda flt,s:(setattr(sc.cycles,'samples',s),bpy.ops.object.bake(type='DIFFUSE',pass_filter=flt,uv_layer='lm',margin=4,use_clear=True),np.array(im.pixels[:],np.float32).reshape(size,size,4)[...,:3].copy())[-1]
    s=24 if FAST else 160; full=bk({'DIRECT','INDIRECT'},s); hid=[o for o in LAMPS]; st=bg.inputs[1].default_value; bg.inputs[1].default_value=0; [setattr(o,'hide_render',True) for o in hid]; sun=bk({'DIRECT'},s//4); bg.inputs[1].default_value=st; [setattr(o,'hide_render',False) for o in hid]; a=np.maximum(full-sun,0)
    # light denoise: a small edge-keeping average
    p=np.pad(a,((1,1),(1,1),(0,0)),mode='edge'); st_=np.stack([p[1+i:1+i+size,1+j:1+j+size] for i in(-1,0,1) for j in(-1,0,1)]); md=np.median(st_,0); w=np.exp(-((st_-md)**2).sum(-1,keepdims=True)/(.02+.12*md.mean(-1,keepdims=True)**2)); a=(st_*w).sum(0)/w.sum(0)
    e=np.clip(a/RNG,0,1); web((np.sqrt(e))[::-1],OUT+Z+'_'+ob.name+'_lm.webp',88); print('BAKED',ob.name,size,'mean',np.round(a.mean((0,1)),3),'p99',round(float(np.percentile(a,99)),2),round(time.time()-T0,1),'s')
    [m.node_tree.nodes.remove(m.node_tree.nodes['BAKE']) for m in me.materials]
def LMROAD(ob): me=ob.data; lv=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',lv); C=np.array([v.co[:2] for v in me.vertices]); return np.stack([(C[lv,0]-xa)/(xb-xa),(C[lv,1]-YA)/(YB-YA)],1).astype(np.float32).ravel()
q=.5 if FAST else 1
lightmap(G,int(1024*q),False); lightmap(built,int(2048*q))
if P.f: me=road.data; l=me.uv_layers.new(name='lm'); l.data.foreach_set('uv',LMROAD(road))      # the road shares the ground's light picture
for o in obs: o.data.uv_layers.active=o.data.uv_layers['uv']; o.data.uv_layers['uv'].active_render=True
json.dump(dict(x0=xa,x1=xb,y0=YA,y1=YB,trees=TREES,solid=SOLID,signs=WALL,spots=SPOTS,inside=INSIDE,range=RNG),open(OUT+Z+'.json','w'),separators=(',',':'))
export(OUT+Z+'.glb',obs); print('ZONE',Z,'done in',round(time.time()-T0,1),'s; built tris',sum(len(p.vertices)-2 for p in built.data.polygons))
