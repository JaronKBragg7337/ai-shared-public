# materials for looking and for baking, shared by view.py and bake.py
import bpy,json,os,math; from mathutils import Vector; HERE=os.path.dirname(os.path.abspath(__file__)); TX=HERE+'/../../site/lab/the-defender-3d/a/house/'; MEAN=json.load(open(HERE+'/../out/mean.json')); MEAN.update(sign=[.42,.40,.34],leaf=[.10,.13,.045],view=[0,0,0])
SUNA=Vector((-.55,-.50,.67)).normalized(); SUNB=Vector((-.90,-.30,.36)).normalized(); HAS=[f[:-5] for f in os.listdir(TX) if f.endswith('.webp')]
def gpu():
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices()
    for d in p.devices: d.use=d.type=='OPTIX'
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='GPU'
class Lights:
    def __init__(s,sc):
        w=sc.world or bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); s.bg=nt.nodes.new('ShaderNodeBackground'); o=nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(s.bg.outputs[0],o.inputs[0]); s.bg.inputs[0].default_value=(1,1,1,1); s.sun={}; s.glow=[]; s.lay=[]
        for n,d in(('a',SUNA),('b',SUNB)): l=bpy.data.lights.new('sun'+n,'SUN'); l.energy=math.pi; l.angle=.012; q=bpy.data.objects.new('sun'+n,l); q.rotation_euler=d.to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(q); s.sun[n]=q
        s.lamps=[o for o in sc.objects if o.type=='LIGHT' and o.name.startswith('lamp')]; s.w0=[l.data.energy for l in s.lamps]
    def set(s,sky=0,a=0,b=0,lamp=0,skyc=(1,1,1),ac=(1,1,1),bc=(1,1,1),lc=(1,1,1)):
        s.bg.inputs[0].default_value=(*skyc,1); s.bg.inputs[1].default_value=sky
        for n,v,c in(('a',a,ac),('b',b,bc)): s.sun[n].hide_render=v==0; s.sun[n].data.energy=math.pi*v; s.sun[n].data.color=c
        for l,w in zip(s.lamps,s.w0): l.hide_render=lamp==0; l.data.energy=w*max(lamp,1e-6); l.data.color=lc
        for e in s.glow: e.inputs[1].default_value=lamp*4
        for m in bpy.data.materials:   # a white globe lets its own lamp out, but by daylight it is milk glass and casts a shadow
            if m.name.split('.')[0]=='glow' and m.node_tree:
                for q in m.node_tree.nodes:
                    if q.type=='BSDF_TRANSPARENT': q.inputs[0].default_value=(1,1,1,1) if lamp else (.22,.22,.22,1)
        for e,m in s.lay: e.inputs[1].default_value=sky*.55+a*.55+b*.22
def setup(L,look=False):
    """look: with pictures and shine. Otherwise plain average colours, for baking"""
    for m in bpy.data.materials:
        n=m.name.split('.')[0]; m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; K=nt.links.new; out=N('ShaderNodeOutputMaterial'); vc=N('ShaderNodeVertexColor'); vc.layer_name='c'
        if n in('glass','glow') and not(look and n=='glow'): t=N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.93,.95,.94,1) if n=='glass' else (1,1,1,1); K(t.outputs[0],out.inputs[0]); continue
        if n=='glow': e=N('ShaderNodeEmission'); K(vc.outputs[0],e.inputs[0]); L.glow.append(e); K(e.outputs[0],out.inputs[0]); continue
        if n in('lay','view'):
            e=N('ShaderNodeEmission'); K(vc.outputs[0],e.inputs[0]); 
            if n=='lay': L.lay.append((e,1))
            else:
                g=N('ShaderNodeNewGeometry'); mx=N('ShaderNodeMixShader'); t=N('ShaderNodeBsdfTransparent'); lp=N('ShaderNodeLightPath'); 
                if look: im=N('ShaderNodeTexImage'); im.image=bpy.data.images.load(TX+'signs.webp',check_existing=True); K(im.outputs[0],e.inputs[0]); e.inputs[1].default_value=1.4; K(lp.outputs['Is Camera Ray'],mx.inputs[0]); K(t.outputs[0],mx.inputs[1]); K(e.outputs[0],mx.inputs[2]); K(mx.outputs[0],out.inputs[0]); continue
                K(t.outputs[0],out.inputs[0]); continue
            K(e.outputs[0],out.inputs[0]); continue
        b=N('ShaderNodeBsdfPrincipled'); mul=N('ShaderNodeMix'); mul.data_type='RGBA'; mul.blend_type='MULTIPLY'; mul.inputs[0].default_value=1; K(vc.outputs[0],mul.inputs[6]); tx='signs' if n=='sign' else n
        if look and tx in HAS:
            im=N('ShaderNodeTexImage'); im.image=bpy.data.images.load(TX+tx+'.webp',check_existing=True); K(im.outputs[0],mul.inputs[7])
            if tx+'_n' in HAS: i2=N('ShaderNodeTexImage'); i2.image=bpy.data.images.load(TX+tx+'_n.webp',check_existing=True); i2.image.colorspace_settings.name='Non-Color'; nm=N('ShaderNodeNormalMap'); nm.uv_map='uv'; nm.inputs[0].default_value=.6; K(i2.outputs[0],nm.inputs[1]); K(nm.outputs[0],b.inputs['Normal'])
        else: mul.inputs[7].default_value=(*MEAN.get(n,(1,1,1)),1)
        K(mul.outputs[2],b.inputs['Base Color'])
        if n=='leaf': a_=N('ShaderNodeTexImage'); a_.image=bpy.data.images.load(TX+'leaf.webp',check_existing=True); K(a_.outputs[1],b.inputs['Alpha'])
        if look:
            lt=N('ShaderNodeMath'); lt.operation='LESS_THAN'; lt.inputs[1].default_value=.4975; K(vc.outputs[1],lt.inputs[0]); K(lt.outputs[0],b.inputs['Metallic']); d=N('ShaderNodeMath'); d.operation='MULTIPLY'; d.inputs[1].default_value=2; K(vc.outputs[1],d.inputs[0]); f=N('ShaderNodeMath'); f.operation='FRACT'; K(d.outputs[0],f.inputs[0]); K(f.outputs[0],b.inputs['Roughness'])
        else: b.inputs['Roughness'].default_value=.9; b.inputs['Specular IOR Level'].default_value=0
        K(b.outputs[0],out.inputs[0])
