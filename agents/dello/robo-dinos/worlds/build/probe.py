import bpy,sys
print(bpy.app.version_string,sys.version)
for m in ('numpy','OpenImageIO','PIL','scipy','OpenEXR','oidn','draco'):
    try: x=__import__(m); print(m,getattr(x,'__version__','ok'))
    except Exception as e: print(m,'NO',e)
w=bpy.data.worlds.new('w'); w.use_nodes=True; n=w.node_tree.nodes.new('ShaderNodeTexSky'); print([i.identifier for i in n.bl_rna.properties['sky_type'].enum_items],[p.identifier for p in n.bl_rna.properties if not p.is_readonly][-20:])
s=bpy.context.scene; s.render.engine='CYCLES'; print([p.identifier for p in s.cycles.bl_rna.properties if 'denois' in p.identifier or 'guid' in p.identifier or 'volume' in p.identifier or 'light_tree' in p.identifier])
print([p.identifier for p in s.render.bake.bl_rna.properties])
import addon_utils; print([m.__name__ for m in addon_utils.modules()])
print([x for x in dir(bpy.types) if x.startswith('GeometryNode')][:400].__len__())
print([i.identifier for i in bpy.types.ShaderNodeTexNoise.bl_rna.properties['noise_type'].enum_items], [i.identifier for i in bpy.types.ShaderNodeTexVoronoi.bl_rna.properties['feature'].enum_items])
c=bpy.data.cameras.new('c'); c.type='PANO'; print([p.identifier for p in c.bl_rna.properties if 'pano' in p.identifier or 'lat' in p.identifier or 'long' in p.identifier],[p.identifier for p in getattr(c,'cycles',c).bl_rna.properties][:40])
