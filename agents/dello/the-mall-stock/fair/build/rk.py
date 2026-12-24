# The Road: shape kit. Blender space: +X along the road, +Z up, metres. Faces carry a material name, texture coordinates in metres,
# and a colour whose 4th number packs the finish: 0-0.49 = bare metal (roughness = a*2), 0.5-1 = paint/other (roughness = (a-0.5)*2).
import bpy, bmesh, math, os
from mathutils import Vector, Matrix
TILE={'bark':1.1,'plank':2.4,'iron':2.0,'concrete':3.0,'precast':2.4,'rust':1.5,'brick':1.4,'oak':1.2,'parquet':1.6,'roughwood':1.3,'block':1.6,'gravel':2,'asphalt':2.5}
def fin(rough=.6,metal=0): return (min(rough,.98)*.5 if metal else .5+min(rough,1)*.5)
class K:
    def __init__(s,name): s.name=name; s.v=[]; s.f=[]; s.stack=[Matrix.Identity(4)]; s.mat='vc'; s.c=(.5,.5,.5,1)
    def set(s,color=(.5,.5,.5),rough=.6,metal=0,mat='vc'): s.mat=mat; s.c=(*color,fin(rough,metal)); return s
    def tex(s,mat,tint=(1,1,1)): s.mat=mat; s.c=(*tint,1); return s
    class _P:
        def __init__(s,k,m): s.k=k; s.m=m
        def __enter__(s): s.k.stack.append(s.k.stack[-1]@s.m); return s.k
        def __exit__(s,*a): s.k.stack.pop()
    def at(s,x=0,y=0,z=0,rz=0,ry=0,rx=0,sc=1): return K._P(s,Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Scale(sc,4))
    def poly(s,pts,uv=None,away=None,toward=None,smooth=False):
        pts=[Vector(p) for p in pts]
        if away is not None or toward is not None:
            n=Vector((0,0,0))
            for i in range(1,len(pts)-1): n+=(pts[i]-pts[0]).cross(pts[i+1]-pts[0])
            c=sum(pts,Vector())/len(pts); w=(c-Vector(away)) if away is not None else (Vector(toward)-c)
            if n.dot(w)<0: pts.reverse(); uv=uv[::-1] if uv else None
        M=s.stack[-1]; i0=len(s.v); s.v+=[tuple(M@p) for p in pts]; s.f.append((list(range(i0,i0+len(pts))),s.mat,s.c,uv,smooth))
    def box(s,x,y,z,sx,sy,sz,b=0.0,skip=''):
        """centre x,y; z = bottom; b = chamfer"""
        hx,hy=sx/2,sy/2; c=Vector((x,y,z+sz/2)); b=min(b,hx*.45,hy*.45,sz*.45)
        if b<=0:
            X=(x-hx,x+hx); Y=(y-hy,y+hy); Z=(z,z+sz)
            F={'-x':[(X[0],Y[0],Z[0]),(X[0],Y[1],Z[0]),(X[0],Y[1],Z[1]),(X[0],Y[0],Z[1])],'+x':[(X[1],Y[0],Z[0]),(X[1],Y[1],Z[0]),(X[1],Y[1],Z[1]),(X[1],Y[0],Z[1])],
               '-y':[(X[0],Y[0],Z[0]),(X[1],Y[0],Z[0]),(X[1],Y[0],Z[1]),(X[0],Y[0],Z[1])],'+y':[(X[0],Y[1],Z[0]),(X[1],Y[1],Z[0]),(X[1],Y[1],Z[1]),(X[0],Y[1],Z[1])],
               '-z':[(X[0],Y[0],Z[0]),(X[1],Y[0],Z[0]),(X[1],Y[1],Z[0]),(X[0],Y[1],Z[0])],'+z':[(X[0],Y[0],Z[1]),(X[1],Y[0],Z[1]),(X[1],Y[1],Z[1]),(X[0],Y[1],Z[1])]}
            for k,p in F.items():
                if k not in skip.split(','): s.poly(p,away=c)
            return
        H=(hx,hy,sz/2)
        def P(sg,ax): # vertex on the face 'ax' at corner sg
            return c+Vector([sg[i]*(H[i] if i==ax else H[i]-b) for i in range(3)])
        for ax in range(3):
            o=[i for i in range(3) if i!=ax]
            for d in (-1,1):
                q=[]
                for a_,b_ in ((-1,-1),(1,-1),(1,1),(-1,1)): sg=[0,0,0]; sg[ax]=d; sg[o[0]]=a_; sg[o[1]]=b_; q.append(P(sg,ax))
                s.poly(q,away=c)
        for ax in range(3):
            o=[i for i in range(3) if i!=ax]
            for a_ in (-1,1):
                for b_ in (-1,1):
                    e=[]
                    for d,fx in ((-1,o[0]),(1,o[0]),(1,o[1]),(-1,o[1])): sg=[0,0,0]; sg[ax]=d; sg[o[0]]=a_; sg[o[1]]=b_; e.append(P(sg,fx))
                    s.poly(e,away=c)
        for a_ in (-1,1):
            for b_ in (-1,1):
                for d in (-1,1): s.poly([P((a_,b_,d),i) for i in range(3)],away=c)
    def beam(s,a,b,w,h,up=(0,0,1),caps=True):
        a=Vector(a); b=Vector(b); d=(b-a); L=d.length; d/=L; sd=d.cross(Vector(up)); sd=(d.cross(Vector((1,0,0))) if sd.length<1e-5 else sd).normalized(); u=sd.cross(d); t=TILE.get(s.mat,1); c=(a+b)/2
        C=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]; off=(a.x*.37+a.y*.61+a.z*.83)
        for i in range(4):
            (p,q),(r,v)=C[i],C[(i+1)%4]; e=(w if i%2==0 else h)/t; o=off+i*.31
            s.poly([a+sd*p+u*q,a+sd*r+u*v,b+sd*r+u*v,b+sd*p+u*q],uv=[(o,0),(o+e,0),(o+e,L/t),(o,L/t)],away=c)
        if caps:
            for e_ in (a,b): s.poly([e_+sd*p+u*q for p,q in C],away=c)
    def cyl(s,a,b,r0,r1=None,seg=16,caps=True,smooth=True,capmat=None):
        r1=r0 if r1 is None else r1; a=Vector(a); b=Vector(b); d=b-a; L=max(d.length,1e-6); d/=L; x=d.cross(Vector((0,0,1))); x=(Vector((1,0,0)) if x.length<1e-5 else x).normalized(); y=d.cross(x); t=TILE.get(s.mat,1); c=(a+b)/2; R=max(r0,r1)
        ra=[a+(x*math.cos(i/seg*math.tau)+y*math.sin(i/seg*math.tau))*r0 for i in range(seg+1)]; rb=[b+(x*math.cos(i/seg*math.tau)+y*math.sin(i/seg*math.tau))*r1 for i in range(seg+1)]
        for i in range(seg):
            u0=i/seg*math.tau*R/t; u1=(i+1)/seg*math.tau*R/t; s.poly([ra[i],ra[i+1],rb[i+1],rb[i]],uv=[(u0,0),(u1,0),(u1,L/t),(u0,L/t)],away=c,smooth=smooth)
        if caps:
            m0,c0=s.mat,s.c
            if capmat: s.tex(capmat)
            uv=[(.5+.5*math.cos(i/seg*math.tau),.5+.5*math.sin(i/seg*math.tau)) for i in range(seg)] if capmat else None
            if r0>1e-6: s.poly(ra[:-1],uv=uv,away=c)
            if r1>1e-6: s.poly(rb[:-1],uv=uv,away=c)
            s.mat,s.c=m0,c0
    def tube(s,pts,r,seg=8):
        for a,b in zip(pts,pts[1:]): s.cyl(a,b,r,r,seg,caps=True)
    def lathe(s,prof,x=0,y=0,z=0,seg=20,axis='z',smooth=True):
        """prof [(radius, along)]; axis z, y or x"""
        Q={'z':lambda r,a,h:(x+r*math.cos(a),y+r*math.sin(a),z+h),'y':lambda r,a,h:(x+r*math.cos(a),y+h,z+r*math.sin(a)),'x':lambda r,a,h:(x+h,y+r*math.cos(a),z+r*math.sin(a))}[axis]; t=TILE.get(s.mat,1); L=0
        for (r0,h0),(r1,h1) in zip(prof,prof[1:]):
            dl=math.hypot(r1-r0,h1-h0)
            for i in range(seg):
                a0,a1=i/seg*math.tau,(i+1)/seg*math.tau; P=[Q(r0,a0,h0),Q(r0,a1,h0),Q(r1,a1,h1),Q(r1,a0,h1)]; am=(a0+a1)/2; R=max(r0,r1); uv=[(a0*R/t,L/t),(a1*R/t,L/t),(a1*R/t,(L+dl)/t),(a0*R/t,(L+dl)/t)]
                c=sum((Vector(p) for p in P),Vector())/4; nr,nh=(h1-h0),-(r1-r0); w=Vector(Q(max((r0+r1)/2,1e-4)+nr,am,(h0+h1)/2+nh))-Vector(Q(max((r0+r1)/2,1e-4),am,(h0+h1)/2))
                if r0<1e-6: P=P[1:]; uv=uv[1:]
                elif r1<1e-6: P=P[:3]; uv=uv[:3]
                s.poly(P,uv=uv,toward=c+w,smooth=smooth)
            L+=dl
    def prism(s,prof,y0,y1,b=0.0,smooth=False):
        """a side profile [(x,z)...] pushed across from y0 to y1, with a small chamfer round both faces"""
        n=len(prof); cx=sum(p[0] for p in prof)/n; cz=sum(p[1] for p in prof)/n; c=Vector((cx,(y0+y1)/2,cz))
        def inset(p):
            d=Vector((cx-p[0],cz-p[1])); L=max(d.length,1e-6); return (p[0]+d.x/L*b*1.3,p[1]+d.y/L*b*1.3)
        ar=sum(prof[i][0]*prof[(i+1)%n][1]-prof[(i+1)%n][0]*prof[i][1] for i in range(n)); sg=1 if ar>0 else -1; L=0; t=TILE.get(s.mat,1)
        for i in range(n):
            p,q=prof[i],prof[(i+1)%n]; e=math.hypot(q[0]-p[0],q[1]-p[1]); nrm=Vector(((q[1]-p[1])*sg,0,-(q[0]-p[0])*sg)); m=Vector(((p[0]+q[0])/2,(y0+y1)/2,(p[1]+q[1])/2))
            s.poly([(p[0],y0+b,p[1]),(q[0],y0+b,q[1]),(q[0],y1-b,q[1]),(p[0],y1-b,p[1])],toward=m+nrm,smooth=smooth,uv=[(L/t,y0/t),((L+e)/t,y0/t),((L+e)/t,y1/t),(L/t,y1/t)]); L+=e
            if b>0:
                pi,qi=inset(p),inset(q)
                for y,ys in ((y0,-1),(y1,1)):
                    yo=y+b*(-ys); mm=Vector(((p[0]+q[0])/2,y,(p[1]+q[1])/2)); s.poly([(p[0],yo,p[1]),(q[0],yo,q[1]),(qi[0],y,qi[1]),(pi[0],y,pi[1])],toward=mm+nrm.normalized()+Vector((0,ys,0)))
        P=[inset(p) if b>0 else p for p in prof]
        for y,ys in ((y0,-1),(y1,1)): s.poly([(p[0],y,p[1]) for p in P],toward=Vector((cx,y+ys*10,cz)))
    # ---- things every machine shares
    def tire(s,x,y,z,r,w,rim=(.75,.76,.78),hub=(.6,.6,.62),lug=0,seg=24,side=1,rimr=.56):
        s.set((.028,.028,.03),.92); h=w/2; s.lathe([(r*rimr,-h*.86),(r*.80,-h),(r*.95,-h*.90),(r,-h*.62),(r,h*.62),(r*.95,h*.90),(r*.80,h),(r*rimr,h*.86)],x,y,z,seg,'y')
        s.set(rim,.42,1); s.lathe([(r*rimr,-h*.86),(r*rimr*.92,-h*.80),(r*rimr*.80,h*.10*side),(r*.20,h*.30*side),(r*.18,h*.62*side),(0,h*.66*side)],x,y,z,seg,'y') if side>0 else s.lathe([(0,-h*.66),(r*.18,-h*.62),(r*.20,-h*.30),(r*rimr*.80,-h*.10),(r*rimr*.92,h*.80),(r*rimr,h*.86)],x,y,z,seg,'y')
        s.set((.35,.35,.36),.5,1)
        for i in range(8): a=i/8*math.tau; yy=y+side*h*.36; s.cyl((x+math.cos(a)*r*.32,yy-.02,z+math.sin(a)*r*.32),(x+math.cos(a)*r*.32,yy+.035,z+math.sin(a)*r*.32),.022,seg=5)
        if lug:
            s.set((.032,.031,.03),.95)
            for i in range(lug):
                a=i/lug*math.tau
                for sg in (-1,1):
                    aa=a+(.5/lug*math.tau if sg>0 else 0); m=Matrix.Translation((x,y,z))@Matrix.Rotation(-aa,4,'Y')@Matrix.Translation((r*1.0,sg*h*.42,0))@Matrix.Rotation(math.radians(sg*32),4,'X'); s.stack.append(s.stack[-1]@m); s.box(0,0,-.05,.09,h*1.0,.10); s.stack.pop()
    def rail(s,pts,h=1.07,r=.021,col=(.86,.62,.05),posts=1.6):
        s.set(col,.45); 
        for a,b in zip(pts,pts[1:]):
            A,B=Vector(a),Vector(b); n=max(1,round((B-A).length/posts))
            for z in (h,h*.52): s.cyl(A+Vector((0,0,z)),B+Vector((0,0,z)),r,seg=6,caps=False)
            for i in range(n+1): p=A.lerp(B,i/n); s.cyl(p,p+Vector((0,0,h)),r,seg=6,caps=False)
    def build(s,smooth=True,merge=True):
        me=bpy.data.meshes.new(s.name); me.from_pydata(s.v,[],[f[0] for f in s.f]); mats=[]; 
        for f in s.f:
            if f[1] not in mats: mats.append(f[1])
        for m in mats: me.materials.append(bpy.data.materials.get(m) or bpy.data.materials.new(m))
        me.update(); uvl=me.uv_layers.new(name='uv'); ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER')
        for p,(_,m,c,uv,sm) in zip(me.polygons,s.f):
            p.material_index=mats.index(m); p.use_smooth=sm; t=TILE.get(m,1.0)
            if uv is None:
                n=p.normal
                if abs(n.z)>.7: tx,ty=Vector((1,0,0)),Vector((0,1,0))
                else: tx=Vector((0,0,1)).cross(n).normalized(); ty=n.cross(tx)
                for li in p.loop_indices: co=me.vertices[me.loops[li].vertex_index].co; uvl.data[li].uv=(co.dot(tx)/t,co.dot(ty)/t); ca.data[li].color=c
            else:
                for li,q in zip(p.loop_indices,uv): uvl.data[li].uv=q; ca.data[li].color=c
        ob=bpy.data.objects.new(s.name,me); bpy.context.scene.collection.objects.link(ob)
        if merge:
            bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-4); bm.to_mesh(me); bm.free()
        me.color_attributes.active_color=me.color_attributes['c']; return ob
def act(ob):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        if o: o.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active=ob
def ao_points(obs,dist=1.2,samples=48,strength=.75):
    """crease shading baked into the colours (rgb only; the finish number stays)"""
    import numpy as np
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=samples
    if not sc.world: sc.world=bpy.data.worlds.new('w')
    sc.world.light_settings.distance=dist
    for ob in obs:
        me=ob.data; a=me.color_attributes.new('ao','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=a; act(ob); sc.render.bake.target='VERTEX_COLORS'
        bpy.ops.object.bake(type='AO',target='VERTEX_COLORS'); n=len(me.loops); A=np.empty(n*4,np.float32); me.color_attributes['ao'].data.foreach_get('color',A); C=np.empty(n*4,np.float32); me.color_attributes['c'].data.foreach_get('color',C)
        A=A.reshape(n,4); C=C.reshape(n,4); C[:,:3]*=(1-strength+strength*np.clip(A[:,:1],0,1)); me.color_attributes['c'].data.foreach_set('color',C.ravel()); me.color_attributes.remove(me.color_attributes['ao']); me.color_attributes.active_color=me.color_attributes['c']
def gpu():
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices()
    for d in p.devices: d.use=d.type in('OPTIX',)
    bpy.context.scene.render.engine='CYCLES'; bpy.context.scene.cycles.device='GPU'
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.world=bpy.data.worlds.new('w')
def export(path,obs,draco=True,anim=False,**kw):
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
    a=dict(filepath=path,export_format='GLB',use_selection=True,export_yup=True,export_extras=True,export_apply=False,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=anim,export_cameras=False,export_lights=False); a.update(kw)
    if draco: a.update(export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=14,export_draco_normal_quantization=9,export_draco_texcoord_quantization=13,export_draco_color_quantization=9)
    bpy.ops.export_scene.gltf(**a); print('WROTE',path,os.path.getsize(path)//1024,'KB')
