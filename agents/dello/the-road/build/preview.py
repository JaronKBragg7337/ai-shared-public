# quick look pictures (never shipped)
import numpy as np
def pv_mats(tex=None):
    TX=tex or (ROOT+'/site/road/assets/tex/')
    for m in bpy.data.materials:
        m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); b=nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(b.outputs[0],o.inputs[0]); v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'; f=TX+m.name.split('.')[0]+'.webp'
        if os.path.exists(f):
            t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f,check_existing=True); u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='uv'; nt.links.new(u.outputs[0],t.inputs[0]); x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.clamp_result=False; x.inputs[0].default_value=1; nt.links.new(t.outputs[0],x.inputs[6]); nt.links.new(v.outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.6
        else:
            nt.links.new(v.outputs[0],b.inputs['Base Color']); a=nt.nodes.new('ShaderNodeMath'); a.operation='LESS_THAN'; a.inputs[1].default_value=.4999; nt.links.new(v.outputs[1],a.inputs[0]); nt.links.new(a.outputs[0],b.inputs['Metallic']); w=nt.nodes.new('ShaderNodeMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=2; nt.links.new(v.outputs[1],w.inputs[0]); q=nt.nodes.new('ShaderNodeMath'); q.operation='WRAP'; q.inputs[1].default_value=1.0001; q.inputs[2].default_value=0; nt.links.new(w.outputs[0],q.inputs[0]); nt.links.new(q.outputs[0],b.inputs['Roughness'])
def pv_scene(w=900,h=600,samples=24,hdr=None):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.view_settings.view_transform='AgX'; W=sc.world; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground')
    e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(hdr or 'C:/Users/lilli/Projects/hb-render/assets/hdri/qwantani_late_afternoon_puresky_2k.hdr',check_existing=True); nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.0
    out=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],out.inputs[0])
def pv_cam(eye,look,lens=40):
    sc=bpy.context.scene; c=sc.camera
    if not c: c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(c); sc.camera=c
    c.data.lens=lens; c.location=eye; c.rotation_euler=(Vector(look)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
def pv_shot(f): bpy.context.scene.render.filepath=f; bpy.context.scene.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
def sheet(roots,base):
    pv_mats(); pv_scene(640,420,16); bpy.ops.mesh.primitive_plane_add(size=200); fl=bpy.context.object; m=bpy.data.materials.new('pvfloor'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.32,.31,.29,1); fl.data.materials.append(m); fs=[]
    for r in roots:
        F=fam(r); [setattr(o,'hide_render',False) for o in F]; bpy.context.view_layer.update(); P=[o.matrix_world@Vector(c) for o in F for c in o.bound_box]; lo=Vector([min(p[i] for p in P) for i in range(3)]); hi=Vector([max(p[i] for p in P) for i in range(3)]); c=(lo+hi)/2; s=(hi-lo).length; fl.location.z=lo.z; pv_cam(c+Vector((s*.62,-s*.78,s*.36)),c,42); f=base+'_'+r.name+'.png'; pv_shot(f); fs.append(f); [setattr(o,'hide_render',True) for o in F]
    from math import ceil
    n=len(fs); cols=4; ims=[]
    for f in fs: im=bpy.data.images.load(f); a=np.empty(im.size[0]*im.size[1]*4,np.float32); im.pixels.foreach_get(a); ims.append(a.reshape(im.size[1],im.size[0],4))
    H,W=ims[0].shape[:2]; rows=ceil(n/cols); S=np.ones((rows*H,cols*W,4),np.float32)
    for i,a in enumerate(ims): r,c=divmod(i,cols); S[(rows-1-r)*H:(rows-r)*H,c*W:(c+1)*W]=a
    o=bpy.data.images.new('sheet',cols*W,rows*H); o.pixels.foreach_set(S.ravel()); o.filepath_raw=base+'_sheet.png'; o.file_format='PNG'; o.save(); print('SHEET',base+'_sheet.png')
