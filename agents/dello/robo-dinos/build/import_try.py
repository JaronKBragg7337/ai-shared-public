# does the take-home file open in another program? (Blender) counts what arrives
import bpy, sys
for w in ('rex','flyer','trike'):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/site/lab/robo-dino-look/assets/dinos/%s.glb'%w); o=bpy.data.objects; a=[x for x in o if x.type=='ARMATURE']; m=[x for x in o if x.type=='MESH']; print('SAY',w,'bones',len(a[0].data.bones),'pieces',len(m),'moves',len(bpy.data.actions),'pictures',len(bpy.data.images),'size',[round(v,1) for v in a[0].dimensions])
