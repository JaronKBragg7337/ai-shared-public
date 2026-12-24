# things with cut-out leaves: they share one picture sheet instead of being baked piece by piece
from f_mats import *
from shelf import _py
import struct
def sheetpics(tag,code,*a): _py(code,TMP,tag,*a)
def emit(id,J,tag,shelf=768,view=(-.9,-1.5,.4),cut=.42,emis=2.0,q=70,keepnormals=True,samples=96):
    """J: one object whose uv already points into the sheet TMP/<tag>_c.png (with alpha), _orm.png, _e.png"""
    scn=bpy.context.scene; gpu(); J.name=id; me=J.data
    for a in list(me.color_attributes): me.color_attributes.remove(a)
    co=np.array([v.co for v in me.vertices]); lo,hi=co.min(0),co.max(0); me.transform(Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))); dims=[round(float(x),3) for x in hi-lo]
    _py("import sys; from PIL import Image\nt,s,q=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])\nfor k in ('c','orm','e'):\n    im=Image.open(t+'_'+k+'.png'); im.resize((s,s) if k=='c' else (s//2,s//2),Image.LANCZOS).save(t+'_'+k+'_s.webp',quality=q,method=6)\n    if k!='c': im.convert('RGB').save(t+'_'+k+'.jpg',quality=88)",TMP+'/'+tag,shelf,q)
    def mat(small):
        m=bpy.data.materials.new(id+('_s' if small else '')); m.use_nodes=True; m.use_backface_culling=False; nt=m.node_tree; b=nt.nodes['Principled BSDF']
        def T(k,cs): t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(TMP+'/%s_%s'%(tag,k)+('_s.webp' if small else '.png' if k=='c' else '.jpg')); t.image.colorspace_settings.name=cs; return t
        c=T('c','sRGB'); nt.links.new(c.outputs[0],b.inputs['Base Color']); g=nt.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=cut; nt.links.new(c.outputs[1],g.inputs[0]); nt.links.new(g.outputs[0],b.inputs['Alpha']); s=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(T('orm','Non-Color').outputs[0],s.inputs[0]); nt.links.new(s.outputs[1],b.inputs['Roughness']); nt.links.new(s.outputs[2],b.inputs['Metallic']); nt.links.new(T('e','sRGB').outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1; return m,c,g
    big,sm_=mat(False),mat(True); me.materials.clear(); me.materials.append(big[0]); [setattr(p,'material_index',0) for p in me.polygons]
    def mask(path):
        b=open(path,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n])
        for m in j['materials']: m['alphaMode']='MASK'; m['alphaCutoff']=cut; m['doubleSided']=True
        s=json.dumps(j,separators=(',',':')).encode(); s+=b' '*((4-len(s)%4)%4); rest=b[20+n:]; open(path,'wb').write(b[:8]+struct.pack('<I',12+8+len(s)+len(rest))+struct.pack('<I',len(s))+b'JSON'+s+rest)
    def put(path,m,draco,fmt):
        me.materials[0]=m
        bpy.context.view_layer.update()
        for o in bpy.context.view_layer.objects:
            if o: o.select_set(False)
        J.select_set(True); bpy.context.view_layer.objects.active=J
        kw=dict(filepath=path,export_format='GLB',use_selection=True,export_yup=True,export_materials='EXPORT',export_image_format=fmt,export_animations=False,export_cameras=False,export_lights=False,export_vertex_color='NONE',export_extras=False)
        if draco: kw.update(export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=12,export_draco_normal_quantization=7,export_draco_texcoord_quantization=11)
        bpy.ops.export_scene.gltf(**kw); mask(path)
    put(SITE+'get/%s.glb'%id,big[0],False,'AUTO'); put(SITE+'assets/shelf/%s.glb'%id,sm_[0],True,'WEBP'); me.materials[0]=big[0]; m,c,g=big; nt=m.node_tree; b=nt.nodes['Principled BSDF']; nt.links.new(c.outputs[1],b.inputs['Alpha'])
    if 0: bpy.ops.wm.usd_export(filepath=SITE+'get/%s.usdz'%id,selected_objects_only=True,export_materials=True,generate_preview_surface=True,generate_materialx_network=False,export_textures_mode='NEW',overwrite_textures=True,export_animation=False,convert_orientation=True,export_global_up_selection='Y',export_global_forward_selection='NEGATIVE_Z',root_prim_path='/root',export_lights=False,export_cameras=False)
    nt.links.new(g.outputs[0],b.inputs['Alpha']); b.inputs['Emission Strength'].default_value=emis; scn.cycles.transparent_max_bounces=128; picture(SITE+'assets/thumb/%s.webp'%id,[J],view,samples=samples)
    kb=lambda p:round(os.path.getsize(p)/1024); md=dict(id=id,size=dims,tris=tris(J),shelf_kb=kb(SITE+'assets/shelf/%s.glb'%id),get_kb=kb(SITE+'get/%s.glb'%id),usdz_kb=None,parts=None); json.dump(md,open(META+id+'.json','w')); print('SHELF',json.dumps(md))
# a sheet: SW = {name:(colour srgb, rough, metal, glow)} as 32 little squares along the bottom, leaf picture above
SHEET="""
import sys,json; from PIL import Image,ImageFilter,ImageEnhance; import numpy as np
T,tag,leaf,bark,sw,gain=sys.argv[1:]; N=1024; H=832; sw=json.loads(sw); gain=float(gain)
L=Image.open(leaf).convert('RGBA').resize((N,H),Image.LANCZOS); a=np.asarray(L).astype(float); al=a[...,3:]/255
# spread the leaf colour outward so the cut edges stay green
rgb=a[...,:3]*al; w=al.copy()
from PIL import Image as I
def blur(x,r):
    k=255. if x.shape[2]==1 else 1.
    return np.dstack([np.asarray(I.fromarray(np.clip(x[...,i]*k,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float)/k for i in range(x.shape[2])])
acc,aw=rgb.copy(),w.copy()
for r in (2,6,18,50): b=blur(rgb,r); bw=blur(w,r); m=np.clip(1-aw,0,1); acc+=m*b/np.maximum(bw,1e-4)*(bw>1e-3); aw=np.clip(aw+m*(bw>1e-3),0,1)
C=np.zeros((N,N,4),np.uint8); sat=(acc.max(2)-acc.min(2))/np.maximum(acc.max(2),1); gg=np.where(acc.min(2)>120,.93,gain*1.35)[...,None]; C[:H,:,:3]=np.clip(acc*gg,0,255); C[:H,:,3]=np.clip(al[...,0]*255*1.15,0,255); C[H:,:,3]=255; C[H:,:,:3]=60
O=np.zeros((N,N,3),np.uint8); O[...,0]=255; O[...,1]=225; E=np.zeros((N,N,3),np.uint8)
B=np.asarray(Image.open(bark).convert('RGB').resize((192,192),Image.LANCZOS)); C[H:,:192,:3]=B[:N-H]
for i,(k,v) in enumerate(sw.items()):
    x=192+(i%13)*64; y=H+(i//13)*64; c,r,m,g=v; C[y:y+64,x:x+64,:3]=c; O[y:y+64,x:x+64,1]=int(r*255); O[y:y+64,x:x+64,2]=int(m*255); E[y:y+64,x:x+64]=[int(q*g) for q in c]
Image.fromarray(C).save(T+'/'+tag+'_c.png'); Image.fromarray(O).save(T+'/'+tag+'_orm.png'); Image.fromarray(E).save(T+'/'+tag+'_e.png')
"""
def swuv(SW,k): i=list(SW).index(k); return ((192+(i%13)*64+32)/1024,1-(832+(i//13)*64+32)/1024)
def leafuv(u,v): return (u,1-(1-v)*832/1024)     # a leaf picture's own uv -> the sheet
