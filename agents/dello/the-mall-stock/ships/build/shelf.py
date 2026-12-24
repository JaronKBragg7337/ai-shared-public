# The Mall: one model in, four files out. Every asset ends up as ONE material with one set of pictures, so it is a single drawing piece in the mall and opens cleanly anywhere.
#   from shelf import *; reset(); obs=[...]; finish('white-oak-chair',obs, tris=6000)
# writes  site/mall/assets/shelf/<id>.glb  small and squeezed, what the mall itself shows
#         site/mall/get/<id>.glb           what a visitor downloads (plain glTF 2.0, JPG pictures inside)
#         site/mall/get/<id>.usdz          iPhone "see it in your room"
#         site/mall/assets/thumb/<id>.webp a picture of it        build/meta/<id>.json  size, triangles, bytes
import sys,os,math,json,subprocess; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import bpy,bmesh,numpy as np; from mathutils import Vector,Matrix; from rk import *
SITE=os.path.dirname(HERE)+'/site/mall/'; META=HERE+'/meta/'; TMP=os.environ.get('MALL_TMP') or HERE+'/tmp'; [os.makedirs(p,exist_ok=True) for p in (META,TMP,SITE+'assets/shelf',SITE+'assets/thumb',SITE+'get')]
TEXDIR='C:/Users/lilli/AI-Shared/agents/dello/the-road/site/road/assets/tex/'
ROUGH={'bark':.95,'plank':.8,'iron':.42,'concrete':.82,'precast':.9,'rust':.8,'brick':.92,'oak':.62,'parquet':.38,'roughwood':.9,'block':.95,'logend':.8}
GLOW={'glow':(1,.80,.52,3),'lamp':(1,.95,.82,1.2),'amber':(1,.42,.04,.9),'red':(.9,.05,.03,.5),'green':(.1,1,.35,2)}
def rk_materials(boost={'oak':(1.62,1.58,1.5)}):
    """give the shape kit's named materials (rk.py) real shaders: colour from the 'c' colours, finish from its 4th number, pictures by name"""
    for m in bpy.data.materials:
        n=m.name.split('.')[0]
        if m.get('done') or not(n=='vc' or n=='glass' or n in ROUGH or n in GLOW): continue
        m['done']=1; m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF') or nt.nodes.new('ShaderNodeBsdfPrincipled')
        if n in GLOW: r,g,bl,k=GLOW[n]; b.inputs['Base Color'].default_value=(r,g,bl,1); b.inputs['Emission Color'].default_value=(r,g,bl,1); b.inputs['Emission Strength'].default_value=min(k,1); b.inputs['Roughness'].default_value=.4; continue
        if n=='glass': b.inputs['Base Color'].default_value=(.10,.13,.14,1); b.inputs['Roughness'].default_value=.06; continue
        v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'
        if n=='vc':
            nt.links.new(v.outputs[0],b.inputs['Base Color']); M=lambda op,a,q:(lambda x:(setattr(x,'operation',op),[(nt.links.new(s,x.inputs[i]) if hasattr(s,'links') else setattr(x.inputs[i],'default_value',s)) for i,s in enumerate((a,q))],x.outputs[0])[-1])(nt.nodes.new('ShaderNodeMath'))
            al=v.outputs[1]; met=M('LESS_THAN',al,.4975); ro=M('ADD',M('MULTIPLY',met,M('MULTIPLY',al,2)),M('MULTIPLY',M('SUBTRACT',1,met),M('MULTIPLY',M('SUBTRACT',al,.5),2))); nt.links.new(met,b.inputs['Metallic']); nt.links.new(ro,b.inputs['Roughness'])
        else:
            t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(TEXDIR+n+'.webp',check_existing=True); x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.clamp_result=False; x.inputs[0].default_value=1; nt.links.new(t.outputs[0],x.inputs[6]); bo=boost.get(n)
            if bo: y=nt.nodes.new('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.clamp_result=False; y.inputs[0].default_value=1; nt.links.new(v.outputs[0],y.inputs[6]); y.inputs[7].default_value=(*bo,1); nt.links.new(y.outputs[2],x.inputs[7])
            else: nt.links.new(v.outputs[0],x.inputs[7])
            nt.links.new(x.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=ROUGH[n]; b.inputs['Metallic'].default_value=.45 if n=='iron' else 0
def tris(o): return sum(len(p.vertices)-2 for p in o.data.polygons)
def _py(code,*a): subprocess.run(['python','-c',code,*map(str,a)],check=True)
def _boost(me,boost,names):
    """boost={'object name':3}: that object's share of the picture is 3 times finer (small writing); .3 for plain one-colour bits.
    0 = a one-colour thing made of many tiny shapes (letters): only its first face gets a place in the picture, all the others read their colour from there"""
    if not boost: return None
    bpy.ops.object.mode_set(mode='OBJECT'); n=len(me.polygons); idx=np.empty(n,np.int32); me.attributes['part'].data.foreach_get('value',idx); tot=np.empty(n,np.int32); me.polygons.foreach_get('loop_total',tot); val=np.array([boost.get(q.split('.')[0],boost.get(q,1)) for q in names],np.float32); f=val[idx]; first=np.zeros(n,bool)
    for i in np.unique(idx): first[np.argmax(idx==i)]=True
    flat=(f==0)&~first; sw=(f==0)&first; f=np.where(f==0,2,f); L=me.uv_layers.active.data; uv=np.empty(len(me.loops)*2,np.float32); L.foreach_get('uv',uv)
    q=uv.reshape(-1,2).astype(np.float64); st=np.concatenate([[0],np.cumsum(tot)[:-1]]); nx=np.arange(len(q))+1; nx[st+tot-1]=st; ar=np.abs(np.add.reduceat(q[:,0]*q[nx,1]-q[nx,0]*q[:,1],st))/2; U=float((ar*f*f)[~flat].sum()); f=np.where(sw,np.clip(.011*math.sqrt(U)/np.sqrt(np.maximum(ar,1e-14)),2,4000),f).astype(np.float32)   # the colour patch of the letters always gets a dozen dots of picture
    uv*=np.repeat(np.repeat(f,tot),2); L.foreach_set('uv',uv)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.context.tool_settings.mesh_select_mode=(False,False,True); bm=bmesh.from_edit_mesh(me); bm.faces.ensure_lookup_table()
    for q in bm.faces: q.select_set(False)
    for q in bm.faces: 
        if not flat[q.index]: q.select_set(True)
    bmesh.update_edit_mesh(me); bpy.ops.uv.select_all(action='SELECT'); return (flat,idx,tot,first)
def _flat(me,w):
    """after packing: the flat things take the middle of their first face's place"""
    if not w or not w[0].any(): return
    flat,idx,tot,first=w; L=me.uv_layers.active.data; uv=np.empty(len(me.loops)*2,np.float32); L.foreach_get('uv',uv); uv=uv.reshape(-1,2); st=np.concatenate([[0],np.cumsum(tot)[:-1]]); mid={int(idx[k]):uv[st[k]:st[k]+tot[k]].mean(0) for k in np.nonzero(first)[0]}
    for k in np.nonzero(flat)[0]: uv[st[k]:st[k]+tot[k]]=mid[int(idx[k])]
    L.foreach_set('uv',uv.ravel())
def _fx(me,names,fixed):
    """faces of the things named in fixed keep the places they were given in the picture: leave them out of the selection"""
    if not fixed: return
    bpy.ops.object.mode_set(mode='OBJECT'); n=len(me.polygons); idx=np.empty(n,np.int32); me.attributes['part'].data.foreach_get('value',idx); bad=np.isin(idx,[i for i,q in enumerate(names) if q.split('.')[0] in fixed]); bpy.ops.object.mode_set(mode='EDIT'); bpy.context.tool_settings.mesh_select_mode=(False,False,True); bm=bmesh.from_edit_mesh(me); bm.faces.ensure_lookup_table(); [f.select_set(False) for f in bm.faces if bad[f.index]]; bmesh.update_edit_mesh(me)
def _room(me,names,fixed,room):
    if not fixed: return
    n=len(me.polygons); idx=np.empty(n,np.int32); me.attributes['part'].data.foreach_get('value',idx); tot=np.empty(n,np.int32); me.polygons.foreach_get('loop_total',tot); bad=np.repeat(np.isin(idx,[i for i,q in enumerate(names) if q.split('.')[0] in fixed]),tot); A=np.empty(len(me.loops)*2,np.float32); B=A.copy(); me.uv_layers['atlas'].data.foreach_get('uv',A); me.uv_layers['uv'].data.foreach_get('uv',B); A=A.reshape(-1,2); B=B.reshape(-1,2); A[~bad]=A[~bad]*room[2]+np.array(room[:2]); A[bad]=B[bad]; me.uv_layers['atlas'].data.foreach_set('uv',A.ravel())
def finish(id,obs,size=1024,shelf=512,tris_max=None,ao=.55,ao_dist=.35,normal=False,parts=False,ground=True,centre=True,thumb=True,view=(-.9,-1.5,.75),usdz=True,uv_angle=66,alpha=False,boost=None,bits=13,zoom=1,look=None,emit=4,fixed=(),room=(0,0,1),webq=82,ormq=2,gutter=6):
    """obs: mesh objects with Principled materials. parts=True keeps each object as its own named node (wheels that turn): its origin is kept."""
    scn=bpy.context.scene; gpu(); obs=[o for o in obs if o.type=='MESH' and len(o.data.polygons)]; bpy.context.view_layer.update()
    if not scn.world: scn.world=bpy.data.worlds.new('w')
    names=[o.name for o in obs]; orig=[o.matrix_world.copy() for o in obs]; cp=[]
    for i,o in enumerate(obs):
        for md in list(o.modifiers):
            if md.type!='ARMATURE':
                act(o)
                try: bpy.ops.object.modifier_apply(modifier=md.name)
                except Exception as e: o.modifiers.remove(md)
        c=o.copy(); c.data=o.data.copy(); c.parent=None; scn.collection.objects.link(c); c.matrix_world=Matrix.Identity(4); c.data.transform(orig[i]); 
        if orig[i].determinant()<0: c.data.flip_normals()
        a=c.data.attributes.new('part','INT','FACE'); a.data.foreach_set('value',np.full(len(c.data.polygons),i,np.int32)); cp.append(c)
        if 'c' not in c.data.color_attributes: z=c.data.color_attributes.new('c','FLOAT_COLOR','CORNER'); z.data.foreach_set('color',np.ones(len(c.data.loops)*4,np.float32))
        for ca in [q for q in c.data.color_attributes if q.name!='c']: c.data.color_attributes.remove(ca)
        if not c.data.uv_layers: c.data.uv_layers.new(name='uv')
        while len(c.data.uv_layers)>1: 
            keep=next((u for u in c.data.uv_layers if u.active_render),c.data.uv_layers[0]).name; c.data.uv_layers.remove(next(u for u in c.data.uv_layers if u.name!=keep))
        c.data.uv_layers[0].name='uv'
    for o in list(scn.objects):
        if o not in cp: o.hide_render=True
    act(cp[0]); [c.select_set(True) for c in cp]
    if len(cp)>1: bpy.ops.object.join()
    J=bpy.context.view_layer.objects.active; J.name=id; me=J.data
    if tris_max and tris(J)>tris_max: act(J); d=J.modifiers.new('d','DECIMATE'); d.ratio=tris_max/tris(J); bpy.ops.object.modifier_apply(modifier='d'); me=J.data
    co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); lo,hi=co.min(0),co.max(0); off=Vector((-(lo[0]+hi[0])/2 if centre else 0,-(lo[1]+hi[1])/2 if centre else 0,-lo[2] if ground else 0)); me.transform(Matrix.Translation(off)); dims=[round(float(v),3) for v in hi-lo]
    at=me.uv_layers.new(name='atlas'); me.uv_layers.active=at; act(J); _slots=[q_.material for q_ in J.material_slots]; [setattr(q_,'material',None) for q_ in J.material_slots]; None  # Blender shapes the whole map to fit any wide picture it finds (a name plate, a sign), which smears everything else
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); _fx(me,names,fixed); bpy.ops.uv.smart_project(angle_limit=math.radians(uv_angle),island_margin=0); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); _w=_boost(me,boost,names); _fx(me,names,fixed); bpy.ops.uv.pack_islands(margin=3.0/size/room[2],rotate=True); bpy.ops.object.mode_set(mode='OBJECT'); [setattr(q_,'material',m_) for q_,m_ in zip(J.material_slots,_slots)]; _flat(me,_w); _room(me,names,fixed,room)
    im=bpy.data.images.new('bk',size,size,alpha=False,float_buffer=True); mats=[m for m in me.materials if m]
    for m in mats:
        m.use_nodes=True; nt=m.node_tree; [setattr(q,'uv_map','uv') for q in nt.nodes if q.type in('UVMAP','NORMAL_MAP') and q.uv_map]  # nodes that name the old uv layer (glb files with a texture transform, e.g. Kenney) must follow the rename
        n=nt.nodes.new('ShaderNodeTexImage'); n.name='BK'; n.image=im; [setattr(q,'select',False) for q in nt.nodes]; n.select=True; nt.nodes.active=n
    px=lambda:np.array(im.pixels[:],np.float32).reshape(size,size,4)[...,:3].copy()
    def prin(m): return next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    def pas(sock,mul=None,default=(0,0,0)):
        """read one input of every material straight out, no lights involved"""
        undo=[]
        for m in mats:
            nt=m.node_tree; b=prin(m); out=next((n for n in nt.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output),None) or nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); old=out.inputs[0].links[0].from_socket if out.inputs[0].links else None
            if b is None: e.inputs[0].default_value=(*default,1)
            else:
                s=b.inputs[sock]
                if s.links: nt.links.new(s.links[0].from_socket,e.inputs[0])
                else: v=s.default_value; e.inputs[0].default_value=tuple(v) if hasattr(v,'__len__') else (v,v,v,1)
                if mul:
                    q=b.inputs[mul]
                    if q.links: nt.links.new(q.links[0].from_socket,e.inputs[1])
                    else: e.inputs[1].default_value=q.default_value
            nt.links.new(e.outputs[0],out.inputs[0]); undo.append((nt,out,old,e))
        scn.cycles.samples=emit; act(J); bpy.ops.object.bake(type='EMIT',margin=gutter,use_clear=True); r=px()
        for nt,out,old,e in undo:
            if old: nt.links.new(old,out.inputs[0])
            nt.nodes.remove(e)
        return r
    col=pas('Base Color'); ro=pas('Roughness')[...,:1]; mt=pas('Metallic')[...,:1]; em=pas('Emission Color','Emission Strength'); has_em=float(em.max())>.02
    al=pas('Alpha')[...,:1] if alpha else None
    scn.cycles.samples=48; scn.world.light_settings.distance=ao_dist; act(J); bpy.ops.object.bake(type='AO',margin=gutter,use_clear=True); A=np.clip(px()[...,:1],0,1)
    nm=None
    if normal: scn.cycles.samples=8; bpy.ops.object.bake(type='NORMAL',normal_space='TANGENT',margin=6,use_clear=True); nm=px()
    col=np.clip(col*(1-ao+ao*A),0,1); sr=np.where(col<=.0031308,col*12.92,1.055*np.power(np.maximum(col,1e-8),1/2.4)-.055); orm=np.concatenate([A,np.clip(ro,.04,1),np.clip(mt,0,1)],2); esr=np.power(np.clip(em,0,1),1/2.2)
    pic={}
    def save(a,k):
        f=TMP+'/%s_%s.png'%(id,k); u=(np.clip(a,0,1)*255+.5).astype(np.uint8)[::-1]; np.save(f+'.npy',u); _py("import numpy as np,sys; from PIL import Image; a=np.load(sys.argv[1]); im=Image.fromarray(a); im.save(sys.argv[2]); a.shape[2]==3 and im.save(sys.argv[2][:-3]+'jpg',quality=90); im.resize((int(sys.argv[3]),)*2,Image.LANCZOS).save(sys.argv[2][:-4]+'_s.webp',quality=int(sys.argv[4]),method=6)",f+'.npy',f,shelf//ormq if k=='orm' and shelf>=512 else shelf,webq); os.remove(f+'.npy'); pic[k]=f
    save(np.concatenate([sr,al],2) if alpha else sr,'c'); save(orm,'orm'); nm is not None and save(nm,'n'); has_em and save(esr,'e')
    # one clean material
    me.uv_layers.remove(me.uv_layers['uv']); [me.color_attributes.remove(a) for a in list(me.color_attributes)]; idx=np.empty(len(me.polygons),np.int32); me.attributes['part'].data.foreach_get('value',idx); me.attributes.remove(me.attributes['part']); me.materials.clear()
    def mat(small):
        m=bpy.data.materials.new(id+('_s' if small else '')); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; pth=lambda k:(pic[k][:-4]+'_s.webp') if small else (pic[k] if (k=='c' and alpha) else pic[k][:-3]+'jpg')
        def T(k,cs): t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(pth(k)); t.image.colorspace_settings.name=cs; return t
        c=T('c','sRGB'); nt.links.new(c.outputs[0],b.inputs['Base Color']); s=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(T('orm','Non-Color').outputs[0],s.inputs[0]); nt.links.new(s.outputs[1],b.inputs['Roughness']); nt.links.new(s.outputs[2],b.inputs['Metallic'])
        if alpha: nt.links.new(c.outputs[1],b.inputs['Alpha'])
        if nm is not None: nn=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(T('n','Non-Color').outputs[0],nn.inputs[1]); nt.links.new(nn.outputs[0],b.inputs['Normal'])
        if has_em: nt.links.new(T('e','sRGB').outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1
        return m
    big,sm_=mat(False),mat(True); me.materials.append(big)
    for p in me.polygons: p.material_index=0
    out=[J]
    if parts and len(names)>1:
        out=[]
        for o in obs: o.name='src_'+o.name     # free the names, or the parts come out as body.001
        for i,n in enumerate(names):
            if not (idx==i).any(): continue
            q=J.copy(); q.data=me.copy(); scn.collection.objects.link(q); bm=bmesh.new(); bm.from_mesh(q.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[f for f in bm.faces if idx[f.index]!=i],context='FACES'); bm.to_mesh(q.data); bm.free(); o0=orig[i].to_translation()+off; q.data.transform(Matrix.Translation(-o0)); q.location=o0; q.name=n+'__'; out.append(q)
        bpy.data.objects.remove(J)
        for q in out: q.name=q.name.replace('__','').split('.')[0]
    def put(path,m,draco,fmt):
        for q in out: q.data.materials[0]=m
        kw=dict(filepath=path,export_format='GLB',use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_image_format=fmt,export_animations=False,export_cameras=False,export_lights=False,export_vertex_color='NONE',export_extras=False,export_copyright='')
        if fmt=='JPEG': kw['export_jpeg_quality']=88
        if draco: kw.update(export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=bits,export_draco_normal_quantization=8,export_draco_texcoord_quantization=12)
        for o in bpy.context.view_layer.objects: o.select_set(False)
        for q in out: q.select_set(True)
        bpy.context.view_layer.objects.active=out[0]; bpy.ops.export_scene.gltf(**kw)
    put(SITE+'get/%s.glb'%id,big,False,'AUTO'); put(SITE+'assets/shelf/%s.glb'%id,sm_,True,'WEBP')
    for q in out: q.data.materials[0]=big
    if usdz:
        try: bpy.ops.wm.usd_export(filepath=SITE+'get/%s.usdz'%id,selected_objects_only=True,export_materials=True,generate_preview_surface=True,generate_materialx_network=False,export_textures_mode='NEW',overwrite_textures=True,export_animation=False,convert_orientation=True,export_global_up_selection='Y',export_global_forward_selection='NEGATIVE_Z',root_prim_path='/root',export_lights=False,export_cameras=False)
        except TypeError as e: print('USDZ options',str(e)[:300]); bpy.ops.wm.usd_export(filepath=SITE+'get/%s.usdz'%id,selected_objects_only=True)
        except Exception as e: print('USDZ',str(e)[:200])
    if thumb: picture(SITE+'assets/thumb/%s.webp'%id,out,view,zoom=zoom,look=look)
    kb=lambda p:round(os.path.getsize(p)/1024) if os.path.exists(p) else None
    md=dict(id=id,size=[dims[0],dims[1],dims[2]],tris=sum(tris(q) for q in out),shelf_kb=kb(SITE+'assets/shelf/%s.glb'%id),get_kb=kb(SITE+'get/%s.glb'%id),usdz_kb=kb(SITE+'get/%s.usdz'%id),parts=[q.name for q in out] if parts else None); json.dump(md,open(META+id+'.json','w')); print('SHELF',json.dumps(md))
    for q in out: q.hide_render=True; q.name='x_'+q.name
    return md
def picture(path,obs,view=(-.9,-1.5,.75),res=640,samples=64,zoom=1,look=None):
    """a warm studio picture of the thing on its own"""
    scn=bpy.context.scene; vis={o:o.hide_render for o in scn.objects}; [setattr(o,'hide_render',o not in obs) for o in scn.objects]; bpy.context.view_layer.update(); P=np.array([tuple(o.matrix_world@Vector(c)) for o in obs for c in o.bound_box]); lo,hi=P.min(0),P.max(0); c=Vector((lo+hi)/2); R=float(np.linalg.norm(hi-lo))/2; mk=[]
    pl=K('floor_'); pl.set((.80,.74,.66),.75); s=R*14; pl.poly([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],toward=(0,0,9)); f=pl.build(); f.location=(c.x,c.y,float(lo[2])-.0005); fm=f.data.materials[0]=bpy.data.materials.new('floor_'); fm.use_nodes=True; fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.72,.64,.54,1); fm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.7; mk.append(f)
    for d,e,sz,cl in (((-1.2,-1.4,1.9),60,1.6,(1,.93,.84)),((1.9,-.5,1.0),20,2.2,(.84,.92,1)),((.3,1.8,1.6),45,1.2,(1,.88,.72))): l=bpy.data.lights.new('l','AREA'); l.energy=e*R*R; l.size=sz*R; l.color=cl; o=bpy.data.objects.new('l',l); o.location=c+Vector(d)*R*1.5; o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler(); scn.collection.objects.link(o); mk.append(o)
    w=scn.world; w.use_nodes=True; bg=next((n for n in w.node_tree.nodes if n.type=='BACKGROUND'),None) or w.node_tree.nodes.new('ShaderNodeBackground'); wo=next((n for n in w.node_tree.nodes if n.type=='OUTPUT_WORLD'),None) or w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bg.outputs[0],wo.inputs[0]); bg.inputs[0].default_value=(.92,.86,.78,1); bg.inputs[1].default_value=.55
    cd=bpy.data.cameras.new('c'); cd.lens=60; co=bpy.data.objects.new('c',cd); v=Vector(view).normalized(); c2=Vector([float(lo[i]+(hi[i]-lo[i])*look[i]) for i in range(3)]) if look else c; co.location=c2+v*R*3.75/zoom; co.rotation_euler=(c2-co.location).to_track_quat('-Z','Y').to_euler(); cd.clip_end=R*60; cd.clip_start=R*.01; scn.collection.objects.link(co); mk.append(co); scn.camera=co
    scn.render.resolution_x=scn.render.resolution_y=res; scn.cycles.samples=samples; scn.cycles.use_denoising=True; scn.view_settings.view_transform='AgX'; scn.view_settings.exposure=.95; t=TMP+'/'+os.path.basename(path)+'.png'; scn.render.filepath=t; scn.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
    _py("import sys; from PIL import Image; Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2],quality=84,method=6)",t,path); os.remove(t); [bpy.data.objects.remove(o) for o in mk]
    for o,h in vis.items(): o.hide_render=h
def load(path):
    """bring in a glb/gltf and hand back its mesh objects"""
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=path); bpy.context.view_layer.update(); r=[o for o in bpy.data.objects if o not in b and o.type=='MESH']
    for o in r:
        q=o.data.color_attributes
        if 'c' not in q and len(q): q[0].name='c'
    return r
