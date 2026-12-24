# Leaves, twigs, hair and clothes: things that already wear a good picture (often see-through at the edges). finish() would unwrap every leaf on its own and blur them all;
# here every leaf shares one piece of the sheet, and only the solid parts (trunk, stand) are baked. One material, one picture, cut-out edges.
#   finish_cards(id, solid=[...], cards={'twigs':[objs]}, pics={'twigs':(file, rect, tint)}, solid_rect=(0,0,1,.5))
from m_common import *
import tempfile
COMPOSE=r"""
import sys,json,numpy as np; from PIL import Image,ImageFilter
J=json.load(open(sys.argv[1])); S=J['size']; A=np.zeros((S,S,4),np.float32)
if J['solid']:
    b=np.load(J['solid']); x0,y0,x1,y1=[round(v*S) for v in J['rect']]; b=b[::-1]; A[S-y1:S-y0,x0:x1,:3]=b[S-y1:S-y0,x0:x1]; A[S-y1:S-y0,x0:x1,3]=1
for f,al,r,t,crop in J['pics']:
    x0,y0,x1,y1=[round(v*S) for v in r]; im=Image.open(f).convert('RGBA')
    if al: a=Image.open(al).convert('L').resize(im.size); im.putalpha(a)
    if crop: w,h=im.size; im=im.crop((round(crop[0]*w),round((1-crop[3])*h),round(crop[2]*w),round((1-crop[1])*h)))
    q=np.asarray(im,np.float32)/255; a=q[...,3:]; rgb=q[...,:3]
    # spread the colour of the leaf out into the empty part, so the edges do not go dark
    pm=Image.fromarray((np.concatenate([rgb*a,a],2)*255).astype(np.uint8),'RGBA'); fill=rgb*a; got=a.copy()
    for rad in (2,5,12,40,120):
        z=np.asarray(pm.filter(ImageFilter.GaussianBlur(rad)),np.float32)/255; c=z[...,:3]/np.maximum(z[...,3:],1e-3); k=(got<.5)&(z[...,3:]>.004); base=np.where(k,c,0); fill=np.where(got>=.5,fill,np.where(k,c,fill)); got=np.where(k,1,got)
    rgb=np.where(a>.5,rgb,np.where(got>0,fill,rgb.mean((0,1)) if (a>.5).sum()==0 else (rgb*a).sum((0,1))/np.maximum(a.sum(),1)))
    im=Image.fromarray((np.clip(np.concatenate([rgb*np.array(t,np.float32),a],2),0,1)*255).astype(np.uint8),'RGBA')
    c3=im.convert('RGB').resize((x1-x0,y1-y0),Image.LANCZOS); a3=im.getchannel('A').resize((x1-x0,y1-y0),Image.LANCZOS)
    A[S-y1:S-y0,x0:x1,:3]=np.asarray(c3,np.float32)/255; A[S-y1:S-y0,x0:x1,3]=np.asarray(a3,np.float32)/255
im=Image.fromarray((np.clip(A,0,1)*255+.5).astype(np.uint8),'RGBA')
def save(im,f,**k):
    im.save(f,**k)
save(im,J['out']+'.png'); s=J['shelf']; sm=im.resize((s,s),Image.LANCZOS)
al=np.asarray(sm.getchannel('A'),np.float32)/255; big=(np.asarray(im.getchannel('A'))>115).mean(); lo,hi=.2,1.8   # smaller pictures lose thin twigs: raise the edge until the same share is kept
for _ in range(18):
    m=(lo+hi)/2
    if (al*m>.45).mean()<big: lo=m
    else: hi=m
if J['keep']: sm.putalpha(Image.fromarray((np.clip(al*m,0,1)*255).astype(np.uint8)))
save(sm if J['alpha'] else sm.convert('RGB'),J['out']+'_s.webp',quality=J['q'],method=6,exact=True)
if not J['alpha']: im.convert('RGB').save(J['out']+'.jpg',quality=90)
"""
def finish_cards(id,solid=(),cards={},pics={},solid_rect=(0,0,1,.5),size=1024,shelf=512,rough=.85,alpha=True,ao=.5,ao_dist=.3,view=(-.9,-1.5,.75),q=84,keep=True,scale=1,tris_solid=None,uv_angle=66,centre=True,rot=0):
    scn=bpy.context.scene; gpu(); solid=[o for o in solid if o.type=='MESH']
    T=os.environ['MALL_TMP']+'/'; pcs=[]; f=None
    if solid:
        bake_in(clean(solid)); 
        for o in solid:
            if 'c' not in o.data.color_attributes: z=o.data.color_attributes.new('c','FLOAT_COLOR','CORNER'); z.data.foreach_set('color',np.ones(len(o.data.loops)*4,np.float32))
            if not o.data.uv_layers: o.data.uv_layers.new(name='uv')
            o.data.uv_layers[0].name='uv'
        J=join(solid,'solid'); me=J.data
        if tris_solid and tris(J)>tris_solid: act(J); d=J.modifiers.new('d','DECIMATE'); d.ratio=tris_solid/tris(J); bpy.ops.object.modifier_apply(modifier='d'); me=J.data
        at=me.uv_layers.new(name='atlas'); me.uv_layers.active=at; act(J); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(uv_angle),island_margin=0); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=4.0/size,rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
        n=len(me.loops); uv=np.empty(n*2,np.float32); at=me.uv_layers['atlas']; at.data.foreach_get('uv',uv); uv=uv.reshape(n,2); uv-=uv.min(0); uv/=max(uv.max(),1e-6); x0,y0,x1,y1=solid_rect; uv=uv*np.array([x1-x0,y1-y0])+np.array([x0,y0]); at.data.foreach_set('uv',uv.astype(np.float32).ravel())
        im=bpy.data.images.new('bk',size,size,alpha=False,float_buffer=True); mats=[m for m in me.materials if m]
        for m in mats:
            m.use_nodes=True; nt=m.node_tree; [setattr(k,'uv_map','uv') for k in nt.nodes if k.type in('UVMAP','NORMAL_MAP') and k.uv_map]; k=nt.nodes.new('ShaderNodeTexImage'); k.image=im; [setattr(w,'select',False) for w in nt.nodes]; k.select=True; nt.nodes.active=k
        me.uv_layers['uv'].active_render=True; me.uv_layers.active=me.uv_layers['atlas']
        px=lambda:np.array(im.pixels[:],np.float32).reshape(size,size,4)[...,:3].copy()
        for m in mats:
            nt=m.node_tree; b=next((k for k in nt.nodes if k.type=='BSDF_PRINCIPLED'),None); out=next(k for k in nt.nodes if k.type=='OUTPUT_MATERIAL'); e=nt.nodes.new('ShaderNodeEmission'); s=b.inputs['Base Color']
            if s.links: nt.links.new(s.links[0].from_socket,e.inputs[0])
            else: e.inputs[0].default_value=tuple(s.default_value)
            nt.links.new(e.outputs[0],out.inputs[0])
        scn.cycles.samples=max(8,shelf_paint()); act(J); bpy.ops.object.bake(type='EMIT',margin=6,use_clear=True); c=px()
        scn.cycles.samples=48; scn.world.light_settings.distance=ao_dist; bpy.ops.object.bake(type='AO',margin=6,use_clear=True); A=np.clip(px()[...,:1],0,1); c=np.clip(c*(1-ao+ao*A),0,1); c=np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-8),1/2.4)-.055); f=T+id+'_solid.npy'; np.save(f,c.astype(np.float32))
        me.uv_layers.remove(me.uv_layers['uv']); me.uv_layers[0].name='atlas'; [me.color_attributes.remove(a) for a in list(me.color_attributes)]; me.materials.clear(); pcs.append(J)
    P=[]
    for n,obs in cards.items():
        file,al,rect,tint,crop=(list(pics[n])+[None]*5)[:5]; tint=tint or (1,1,1); P.append((file,al,rect,tint,crop)); bake_in(clean(obs)); J=join(obs,'cards_'+n); me=J.data
        while len(me.uv_layers)>1: me.uv_layers.remove(me.uv_layers[-1])
        l=me.uv_layers[0]; l.name='atlas'; m=len(me.loops); uv=np.empty(m*2,np.float32); l.data.foreach_get('uv',uv); uv=uv.reshape(m,2)
        if crop: uv=(uv-np.array(crop[:2]))/(np.array(crop[2:])-np.array(crop[:2]))
        x0,y0,x1,y1=rect; e=1.5/size; uv=np.clip(uv,0,1)*np.array([x1-x0-2*e,y1-y0-2*e])+np.array([x0+e,y0+e]); l.data.foreach_set('uv',uv.astype(np.float32).ravel()); [me.color_attributes.remove(a) for a in list(me.color_attributes)]; me.materials.clear(); pcs.append(J)
    J=dict(size=size,shelf=shelf,solid=f,rect=solid_rect,pics=P,out=T+id+'_a',q=q,alpha=alpha,keep=keep and alpha); json.dump(J,open(T+id+'_a.json','w')); _py2(COMPOSE,T+id+'_a.json')
    def mat(small):
        m=bpy.data.materials.new(id+('_s' if small else '')); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(T+id+('_a_s.webp' if small else '_a.png' if alpha else '_a.jpg')); nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=0; b.inputs['Specular IOR Level'].default_value=.35
        if alpha: g=nt.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.45; nt.links.new(t.outputs[1],g.inputs[0]); nt.links.new(g.outputs[0],b.inputs['Alpha'])
        m.use_backface_culling=False; return m
    big,sm=mat(False),mat(True)
    for o in pcs: o.data.materials.append(big)
    for o in list(scn.objects):
        if o not in pcs: o.hide_render=True
    o=join(pcs,id) if len(pcs)>1 else pcs[0]; o.name=id
    for p in o.data.polygons: p.material_index=0
    while len(o.data.materials)>1: o.data.materials.pop()
    o.data.transform(Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Scale(scale,4)); lo,hi=bounds([o]); o.data.transform(Matrix.Translation((-(lo[0]+hi[0])/2 if centre else 0,-(lo[1]+hi[1])/2 if centre else 0,-lo[2])))
    return ship(id,[o],big,sm,view)
def shelf_paint(): return shelf.PAINT[0]
def _py2(code,*a): subprocess.run(['python','-c',code,*map(str,a)],check=True)
def ship(id,out,big,sm,view,parts=False):
    """the last third of shelf.finish(): write the shelf file, the download, the iPhone file and the picture"""
    lo,hi=bounds(out)
    def put(path,m,draco,fmt):
        for q in out: q.data.materials[0]=m
        kw=dict(filepath=path,export_format='GLB',use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_image_format=fmt,export_animations=False,export_cameras=False,export_lights=False,export_vertex_color='NONE',export_extras=False,export_copyright='')
        if fmt=='JPEG': kw['export_jpeg_quality']=88
        if draco: kw.update(export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=13,export_draco_normal_quantization=8,export_draco_texcoord_quantization=12)
        for o in bpy.context.view_layer.objects: o.select_set(False)
        for q in out: q.select_set(True)
        bpy.context.view_layer.objects.active=out[0]; bpy.ops.export_scene.gltf(**kw)
    put(SITE+'get/%s.glb'%id,big,False,'AUTO'); put(SITE+'assets/shelf/%s.glb'%id,sm,True,'WEBP')
    for q in out: q.data.materials[0]=big
    try: bpy.ops.wm.usd_export(filepath=SITE+'get/%s.usdz'%id,selected_objects_only=True,export_materials=True,generate_preview_surface=True,generate_materialx_network=False,export_textures_mode='NEW',overwrite_textures=True,export_animation=False,convert_orientation=True,export_global_up_selection='Y',export_global_forward_selection='NEGATIVE_Z',root_prim_path='/root',export_lights=False,export_cameras=False)
    except Exception as e: print('USDZ',str(e)[:300])
    picture(SITE+'assets/thumb/%s.webp'%id,out,view); kb=lambda p:round(os.path.getsize(p)/1024) if os.path.exists(p) else None
    md=dict(id=id,size=[round(float(v),3) for v in hi-lo],tris=sum(tris(q) for q in out),shelf_kb=kb(SITE+'assets/shelf/%s.glb'%id),get_kb=kb(SITE+'get/%s.glb'%id),usdz_kb=kb(SITE+'get/%s.usdz'%id),parts=[q.name for q in out] if parts else None); json.dump(md,open(META+id+'.json','w')); print('SHELF',json.dumps(md))
    for q in out: q.hide_render=True; q.name='x_'+q.name
    return md
def puff(o,c,k=.8):
    """light leaves as one round crown instead of a thousand separate cards"""
    me=o.data; c=Vector(c); L=[]
    for l in me.loops: v=(me.vertices[l.vertex_index].co-c).normalized(); L.append((v*k+Vector((0,0,.35))).normalized())
    me.normals_split_custom_set(L)
def split_mat(o,names):
    """cut faces whose material name starts with one of names into their own object"""
    ids=[i for i,m in enumerate(o.data.materials) if m and any(m.name.split('.')[0]==n for n in names)]; q=o.copy(); q.data=o.data.copy(); bpy.context.scene.collection.objects.link(q)
    for ob,inv in ((o,False),(q,True)):
        bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if (f.material_index in ids)!=inv],context='FACES'); bm.to_mesh(ob.data); bm.free()
    return q
