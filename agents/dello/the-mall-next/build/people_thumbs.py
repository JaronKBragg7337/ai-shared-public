# studio pictures of the Casting shop's people, from their own download files:  blender -b --python people_thumbs.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from shelf import *
for n in 'feller operator trucker sawyer grader joiner maker seller clerk shopper guest elder buyer'.split():
    reset(); gpu(); before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=SITE+'get/person-%s.glb'%n); scn=bpy.context.scene; new=[o for o in bpy.data.objects if o not in before]; arm=next(o for o in new if o.type=='ARMATURE'); body=next(o for o in new if o.type=='MESH' and any(m.type=='ARMATURE' for m in o.modifiers))
    act_=next(a for a in bpy.data.actions if 'stand' in a.name); arm.animation_data_create(); [setattr(t,'mute',True) for t in arm.animation_data.nla_tracks]; arm.animation_data.action=act_
    try: arm.animation_data.action_slot=act_.slots[0]
    except Exception as e: print('slot',e)
    scn.frame_set(int(act_.frame_range[0]+(act_.frame_range[1]-act_.frame_range[0])*.12)); bpy.context.view_layer.update(); ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=bpy.data.meshes.new_from_object(ev); o=bpy.data.objects.new('posed',me); scn.collection.objects.link(o); o.matrix_world=body.matrix_world.copy(); [bpy.data.objects.remove(q) for q in new]
    bpy.context.view_layer.update(); P=[<email> for v in o.data.vertices]; print('THUMB',n,'size',[round(max(p[i] for p in P)-min(p[i] for p in P),2) for i in range(3)],'low',round(min(p.z for p in P),4)); picture(SITE+'assets/thumb/person-%s.webp'%n,[o],view=(-.30,-1.5,.52),samples=48)
