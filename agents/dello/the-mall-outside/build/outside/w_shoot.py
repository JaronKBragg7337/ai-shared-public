# run by mall_windows.py: photograph every room in four layers from the street, lay the pictures out on one sheet, write the light shapes
EYE_Y=-3.2; EYE_Z=1.6; ZR=((.40,2.30),(.40,2.45),(.10,2.95),(.10,2.95)); DOTS=[float(v) for v in os.environ.get('WIN_DOTS','190,170,130,110').split(',')]; TMPW=os.environ['WIN_TMP']; os.makedirs(TMPW,exist_ok=True)
for o,_,_,w in OB:
    if w=='geo': o.hide_render=True; o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4)
# ---- which light shapes can anybody see through the glass?
V=[];F=[]
for o,_,_,w in OB:
    if w=='geo': b=len(V); V+=[tuple(v.co) for v in o.data.vertices]; F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
T=BVHTree.FromPolygons(V,F,epsilon=0.); EYES={}
for n,x0,L,k in SHOPS: EYES[k]=[Vector((x0+L*u,Y0+y,z)) for y in(-.8,-1.7,-3.5,-7,-13) for u in(-.6,-.15,.12,.32,.5,.68,.88,1.15,1.6) for z in((1.62,) if y<-1 else (1.5,1.9))]
def seen(c,n,i):
    x0,L=SHOPS[i][1],SHOPS[i][2]
    for e in EYES[i]:
        d=e-c; l=d.length
        if d.dot(n)<=.01*l: continue
        t=(Y0-c.y)/d.y; X=c.x+d.x*t; Z=c.z+d.z*t
        if not(x0+.33<X<x0+L-.33 and .42<Z<2.78): continue
        if T.ray_cast(c+n*.002+d/l*.003,d/l,l*t)[0] is None: return True
    return False
n0=n1=0; BOX={}
for o,i,l,w in OB:
    if w!='geo': continue
    me=o.data; x0,L=SHOPS[i][1],SHOPS[i][2]; hide=[]
    for p in me.polygons:
        c=p.center.copy(); ok=p.area>.8 or seen(c,p.normal,i) or (p.area>.0006 and any(seen(c.lerp(me.vertices[v].co,.8),p.normal,i) for v in p.vertices)); n0+=1; n1+=ok
        if not ok: hide.append(p.index); continue
        for v in p.vertices: q=me.vertices[v].co; t=-EYE_Y/(q.y-Y0-EYE_Y); a=x0+L/2+(q.x-x0-L/2)*t; z=EYE_Z+(q.z-EYE_Z)*t; b=BOX.setdefault((i,l),[9e9,9e9,-9e9,-9e9]); b[0]=min(b[0],a); b[1]=min(b[1],z); b[2]=max(b[2],a); b[3]=max(b[3],z)
    bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[q] for q in hide],context='FACES'); bm.to_mesh(me); bm.free()
print('SEEN',n1,'of',n0,'faces',round(time.time()-T0,1),'s',flush=True)
# ---- the photographs. the picture plane is the glass itself, so a dot on the picture is a spot on the window
import gc; sc.render.engine='CYCLES'; sc.cycles.samples=40 if FAST else 220; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPTIX' if FAST else 'OPENIMAGEDENOISE'; sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.image_settings.color_depth='16'; sc.view_settings.exposure=float(os.environ.get('WIN_EXP','0.0')); sc.cycles.max_bounces=8; sc.cycles.sample_clamp_indirect=4
RC=[]
for n,x0,L,k in SHOPS:
    for l in range(4):
        b=BOX.get((k,l))
        if not b: continue
        a0,a1=max(x0+.30,b[0]-.02),min(x0+L-.30,b[2]+.02); z0,z1=max(ZR[l][0],b[1]-.02),min(ZR[l][1],b[3]+.02); w=a1-a0; h=z1-z0; px=max(8,round(w*DOTS[l]*(.5 if FAST else 1))); py=max(8,round(h*DOTS[l]*(.5 if FAST else 1)))
        c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); o.location=(x0+L/2,Y0+EYE_Y,EYE_Z); o.rotation_euler=(math.radians(90),0,0); sc.collection.objects.link(o); c.sensor_fit='HORIZONTAL'; c.sensor_width=36; c.lens=36*-EYE_Y/w; c.shift_x=((a0+a1)/2-x0-L/2)/w; c.shift_y=((z0+z1)/2-EYE_Z)/w; c.clip_start=.05; sc.camera=o; sc.render.resolution_x=px; sc.render.resolution_y=py; sc.render.resolution_percentage=100; sc.render.pixel_aspect_y=(w/px)/(h/py) if False else 1
        for q,i,l_,wh in OB:
            if wh=='pic': q.visible_camera=(i==k and l_==l)
        sc.render.filepath=TMPW+'/s_%d_%d.png'%(k,l); bpy.ops.render.render(write_still=True); RC.append(dict(shop=k,lay=l,box=[a0,z0,a1,z1],px=[px,py],f='s_%d_%d.png'%(k,l)))
    print('PHOTO',n,round(time.time()-T0,1),'s',flush=True)
json.dump(dict(rects=RC,eye=[[x0+L/2,Y0+EYE_Y,EYE_Z] for _,x0,L,_ in SHOPS],glass=Y0),open(TMPW+'/shots.json','w'))
import subprocess; print(subprocess.run(['python',HERE+'/outside/w_sheet.py',TMPW,OUT],capture_output=True,text=True))
# ---- the light shapes: every point carries the number of its photograph
for o in bpy.context.view_layer.objects: o.select_set(False)
G_=[]
for o,i,l,w in OB:
    if w!='geo' or not len(o.data.polygons): continue
    m=o.data; [m.uv_layers.remove(q) for q in list(m.uv_layers)]; [m.color_attributes.remove(q) for q in list(m.color_attributes)]; u=m.uv_layers.new(name='uv'); u.data.foreach_set('uv',np.tile(np.array([i*4+l,0.],np.float32),len(m.loops))); m.materials.clear(); m.materials.append(bpy.data.materials.get('rooms') or bpy.data.materials.new('rooms')); m.polygons.foreach_set('material_index',np.zeros(len(m.polygons),np.int32)); o.hide_render=False; G_.append(o); o.select_set(True)
bpy.context.view_layer.objects.active=G_[0]; bpy.ops.object.join(); g=G_[0]; g.name=g.data.name='rooms'; bm=bmesh.new(); bm.from_mesh(g.data); uvl=bm.loops.layers.uv.active; bmesh.ops.triangulate(bm,faces=bm.faces); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-4); bm.to_mesh(g.data); bm.free()
pan=PANES.build(); [pan.data.color_attributes.remove(q) for q in list(pan.data.color_attributes)]; pan.name=pan.data.name='panes'; print('ROOMS',sum(len(p.vertices)-2 for p in g.data.polygons),'triangles')
export(OUT+'windows.glb',[g,pan],export_normals=False,export_vertex_color='NONE',export_draco_texcoord_quantization=12,export_draco_position_quantization=15); print('WIN done',round(time.time()-T0,1),'s')
