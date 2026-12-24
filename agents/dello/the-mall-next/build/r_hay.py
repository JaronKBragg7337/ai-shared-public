# The hay wagon again: the wagon is baked on its own, and every bale on it is our real straw bale. In one picture for the whole wagon the bales got so few dots that they looked like yellow cushions.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from w_common import *
import random
exec(open(os.path.dirname(os.path.abspath(__file__))+'/w_cars.py',encoding='utf8').read().split('def turkey_car')[0].split('from w_common import *',1)[1].split('def semi')[0].split('def road_vehicle')[0])
ID='summit-hay-wagon'
def paint_fix_(o): pass
def main():
    A=load(S+'models.glb'); top=[o for o in bpy.context.scene.objects if o.name.split('.')[0]=='tractor_wagon'][0]; top=[c for c in top.children if c.name.split('.')[0]=='wagon'][0]; obs=family(top)
    for o in A:
        if o not in obs: bpy.data.objects.remove(o)
    wh=[[o] for o in obs if o.name.startswith('wheel_')]; flatten(obs); bpy.context.view_layer.update()
    P=np.array([tuple(<email>) for o in obs for v in o.data.vertices]); LO,HI=P.min(0),P.max(0); print('WHOLE',LO,HI)
    bales=[]
    for o in obs:
        names=[(m.name.split('.')[0] if m else '') for m in o.data.materials]; straw={i for i,n in enumerate(names) if n.startswith('straw') or n=='twine'}
        if not straw: continue
        print('MATS',o.name,names)
        bm=bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world); q=bm.copy(); bmesh.ops.delete(q,geom=[f for f in q.faces if q and names[f.material_index] not in('straw','straw_end')],context='FACES'); bmesh.ops.remove_doubles(q,verts=q.verts,dist=.0005); seen=set()
        for v in q.verts:
            if v in seen: continue
            st=[v]; seen.add(v); g=[]
            while st:
                a=st.pop(); g.append(tuple(a.co))
                for e in a.link_edges:
                    b=e.other_vert(a)
                    if b not in seen: seen.add(b); st.append(b)
            bales.append(np.array(g))
        q.free(); bm.free(); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in straw],context='FACES'); bm.to_mesh(o.data); bm.free()
    big=[]
    for g in bales:
        d=np.sort(g.max(0)-g.min(0))
        if d[2]>.6 and d[0]>.2: big.append(g)
    print('ISLANDS',len(bales),'BIG',len(big)); L=[]
    for g in big:
        c=(g.max(0)+g.min(0))/2; xy=g[:,:2]-g[:,:2].mean(0); 
        # the turn that makes the smallest box around it
        best=min((np.prod(np.ptp(<email>([[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]]),axis=0)),t) for t in np.radians(np.arange(-45,45,1.)))[1]; R=np.array([[math.cos(best),-math.sin(best)],[math.sin(best),math.cos(best)]]); w=np.ptp(xy@R,axis=0); h=np.ptp(g[:,2]); t=best
        if w[1]>w[0]: t+=math.pi/2; w=w[::-1]
        L.append((c,w,h,t)); print('BALE',np.round(c,2),np.round(w,2),round(float(h),2),round(math.degrees(t)))
    return obs,wh,LO,HI,L
if __name__=='__main__' and '--look' in sys.argv: main()
def build():
    obs,wh,LO,HI,L=main(); bpy.context.view_layer.update(); P=np.array([tuple(<email>) for o in obs for v in o.data.vertices]); lo,hi=P.min(0),P.max(0)
    oa=np.array([-(LO[0]+HI[0])/2,-(LO[1]+HI[1])/2,-LO[2]]); ob=np.array([-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]]); mv=oa-ob
    try: paint_fix(obs)
    except NameError: print('no paint_fix')
    view=(-1.3,-1.2,.55); md=finish(ID,car_parts(obs,wh),size=1024,parts=True,tris_max=14000,view=view,ao_dist=.5,thumb=False,usdz=False)
    dims=[round(float(v),3) for v in HI-LO]
    for sub,draco,fmt in(('assets/shelf/',True,'WEBP'),('get/',False,'AUTO')):
        bpy.ops.wm.read_factory_settings(use_empty=True); w=load(SITE+sub+ID+'.glb'); b=load(SITE+sub+'holiday-hay-bale.glb'); join_=join(b,'bale0'); bpy.context.view_layer.update(); B0=join_
        for o in w: o.location=o.location+Vector(mv)
        R=random.Random(5); cp=[]
        for c,wd,h,t in L:
            q=B0.copy(); q.data=B0.data.copy(); bpy.context.scene.collection.objects.link(q); sx,sy,sz=wd[0]/.952*1.02,wd[1]/.489*1.02,h/.389*1.02; q.data.transform(Matrix.Translation(Vector(c+oa)-Vector((0,0,h/2)))@Matrix.Rotation(t+(math.pi if R.random()<.5 else 0),4,'Z')@Matrix.Diagonal((sx*(-1 if R.random()<.5 else 1),sy,sz,1))); 
            if q.data and (np.linalg.det(np.eye(3)) and False): pass
            cp.append(q)
        # a bale that was mirrored has its faces inside out: turn them round again
        for q in cp:
            bm=bmesh.new(); bm.from_mesh(q.data); v=bm.calc_volume(signed=True)
            if v<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
            bm.to_mesh(q.data); bm.free()
        bpy.data.objects.remove(B0); body=next(o for o in w if o.name.startswith('body'))
        for o in bpy.context.view_layer.objects: o.select_set(False)
        for q in cp: q.select_set(True)
        body.select_set(True); bpy.context.view_layer.objects.active=body
        BL=body.location.copy(); bpy.ops.object.join(); out=[o for o in bpy.context.scene.objects if o.type=='MESH']; print('JOINED',[ (o.name,len(o.data.materials),tris(o)) for o in out])
        kw=dict(filepath=SITE+sub+ID+'.glb',export_format='GLB',use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_image_format=fmt,export_animations=False,export_cameras=False,export_lights=False,export_vertex_color='NONE',export_extras=False,export_copyright='')
        if draco: kw.update(export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=13,export_draco_normal_quantization=8,export_draco_texcoord_quantization=12)
        for o in out: o.select_set(True)
        bpy.ops.export_scene.gltf(**kw)
    bpy.context.scene.world=bpy.data.worlds.new('w'); gpu(); picture(SITE+'assets/thumb/%s.webp'%ID,out,view)
    kb=lambda p:round(os.path.getsize(p)/1024); md=dict(id=ID,size=dims,tris=sum(tris(o) for o in out),shelf_kb=kb(SITE+'assets/shelf/%s.glb'%ID),get_kb=kb(SITE+'get/%s.glb'%ID),usdz_kb=None,parts=[o.name for o in out]); json.dump(md,open(META+ID+'.json','w')); print('SHELF',json.dumps(md))
if __name__=='__main__' and '--make' in sys.argv: build()
