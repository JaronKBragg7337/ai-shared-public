# quick pictures of whatever is in the scene. look.shots([(name, from, at, lens)...])
import bpy, math
from mathutils import Vector
COL={'skin':(.62,.20,.05,.45,.0),'steel':(.42,.42,.43,.38,1),'dark':(.10,.10,.11,.45,1),'chrome':(.80,.80,.82,.12,1),'rubber':(.02,.02,.022,.6,0),'inner':(.50,.52,.44,.5,0),'brass':(.70,.48,.20,.3,1),'paint':(.62,.20,.05,.45,0),'glow':(1,.45,.08,.5,0),'glow2':(.8,.95,1,.5,0),'glass':(.02,.03,.04,.05,0),'decal':(.8,.8,.8,.5,0),'cloth':(.20,.10,.05,.9,0),'wood':(.30,.17,.08,.6,0)}
def mats(tex=None):
    for m in bpy.data.materials:
        if m.name not in COL: continue
        m.use_nodes=True; b=m.node_tree.nodes.get('Principled BSDF'); c=COL[m.name]; b.inputs['Base Color'].default_value=(*c[:3],1); b.inputs['Roughness'].default_value=c[3]; b.inputs['Metallic'].default_value=c[4]
        if m.name.startswith('glow'): b.inputs['Emission Color'].default_value=(*c[:3],1); b.inputs['Emission Strength'].default_value=8
def setup(w=1400,h=800,spp=40,ground=True):
    s=bpy.context.scene; s.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); [setattr(d,'use',d.type=='OPTIX') for d in p.devices]; s.cycles.device='GPU'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.denoiser='OPTIX'; s.render.resolution_x=w; s.render.resolution_y=h
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; w_=bpy.data.worlds.new('w'); s.world=w_; w_.use_nodes=True; nt=w_.node_tree; bg=nt.nodes['Background']; g=nt.nodes.new('ShaderNodeTexGradient'); tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,math.radians(90),0); r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.10,.105,.11,1); r.color_ramp.elements[1].color=(.85,.9,1,1)
    nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],g.inputs[0]); nt.links.new(g.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.55
    def area(loc,to,size,e,col=(1,1,1)):
        l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=e; l.color=col; o=bpy.data.objects.new('a',l); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((9,-10,11),(0,0,3),6,2600,(1,.96,.9)); area((-11,-4,7),(0,0,3),7,1100,(.85,.92,1)); area((2,12,9),(0,0,3),7,1700)
    if ground:
        bpy.ops.mesh.primitive_plane_add(size=200); o=bpy.context.object; m=bpy.data.materials.new('floor'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.18,.18,.18,1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.6; o.data.materials.append(m)
def shots(L,out):
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=90
    for n,f,t,l in L: o.location=f; o.rotation_euler=(Vector(t)-Vector(f)).to_track_quat('-Z','Y').to_euler(); c.lens=l; s.render.filepath=out+n+'.jpg'; bpy.ops.render.render(write_still=True)
def texmats(who,lv,O='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/tex/'):
    TX={'steel':'metal','dark':'metal','chrome':'metal','brass':'metal','inner':'inner','paint':'inner','cloth':'cloth','wood':'wood'}; COL.update(dark=(.22,.22,.24,.55,1),steel=(.46,.46,.47,.45,1),chrome=(.85,.85,.87,.14,1),cloth=(1,1,1,.7,0),wood=(1,1,1,.6,0),inner=(.75,.77,.72,.5,0),paint=(1,1,1,.5,0),brass=(.75,.52,.22,.35,1),rubber=(.03,.03,.032,.6,0))
    for m in bpy.data.materials:
        if m.name not in COL and m.name!='screen': continue
        nt=m.node_tree; b=nt.nodes.get('Principled BSDF'); c=COL.get(m.name,(0,0,0,.3,0)); 
        def tex(f,cs): n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(O+f,check_existing=True); n.image.colorspace_settings.name=cs; return n
        def mul(a,bb): q=nt.nodes.new('ShaderNodeMix'); q.data_type='RGBA'; q.blend_type='MULTIPLY'; q.inputs[0].default_value=1; nt.links.new(a,q.inputs[6]); (nt.links.new(bb,q.inputs[7]) if hasattr(bb,'links') else setattr(q.inputs[7],'default_value',bb)); return q.outputs[2]
        if m.name=='skin':
            a=tex(who+'_a%s.png'%lv,'sRGB'); o=tex(who+'_o%s.png'%lv,'Non-Color'); n=tex(who+'_n.png','Non-Color')
        elif m.name in TX: t=TX[m.name]; a=tex(t+'_a.jpg','sRGB'); o=tex(t+'_o.jpg','Non-Color'); n=tex(t+'_n.jpg','Non-Color')
        elif m.name=='decal': a=tex('decals.png','sRGB'); nt.links.new(a.outputs[0],b.inputs['Base Color']); nt.links.new(a.outputs[1],b.inputs['Alpha']); b.inputs['Roughness'].default_value=.55; continue
        elif m.name=='screen': a=tex('screens.jpg','sRGB'); nt.links.new(a.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=3; b.inputs['Base Color'].default_value=(0,0,0,1); continue
        else: continue
        vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Color'; k=mul(a.outputs[0],vc.outputs[0]); k=mul(k,(*c[:3],1)) if m.name!='skin' else k; nt.links.new(k,b.inputs['Base Color']); sp=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(o.outputs[0],sp.inputs[0])
        if m.name=='skin': nt.links.new(sp.outputs[1],b.inputs['Roughness']); nt.links.new(sp.outputs[2],b.inputs['Metallic'])
        else: q=nt.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=c[3]*1.35; nt.links.new(sp.outputs[1],q.inputs[0]); nt.links.new(q.outputs[0],b.inputs['Roughness']); b.inputs['Metallic'].default_value=c[4]
        nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(n.outputs[0],nm.inputs['Color']); nt.links.new(nm.outputs[0],b.inputs['Normal'])
