# raw or finished .glb files side by side, lit, several angles: blender -b --python build/look.py -- out.png cols angles a.glb b.glb   (angles like -35,35,180)
import bpy,sys,math,os,subprocess; from mathutils import Vector
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from rk import gpu
a=sys.argv[sys.argv.index('--')+1:]; out,cols,angs=a[0],int(a[1]),[float(x) for x in a[2].split(',')]; T=os.environ['MALL_TMP']; R=[]
def shot(f,ang,p,el=.45,res=420):
    s=bpy.context.scene; n=[o for o in bpy.data.objects if o.type=='MESH']; bpy.context.view_layer.update(); P=[o.matrix_world@Vector(c) for o in n for c in o.bound_box]; lo=Vector(map(min,zip(*P))); hi=Vector(map(max,zip(*P))); c=(lo+hi)/2; r=(hi-lo).length/2; t=math.radians(ang); d=Vector((math.sin(t),-math.cos(t),el)).normalized()
    cd=bpy.data.cameras.new('c'); cd.lens=60; o=bpy.data.objects.new('c',cd); o.location=c+d*r*2.75; o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler(); cd.clip_end=r*50; cd.clip_start=r*.01; s.collection.objects.link(o); s.camera=o
    for dd,e in (((-1,-1.3,1.6),70),((1.6,-.4,.8),28),((.2,1.5,1.3),45)):
        l=bpy.data.lights.new('l','AREA'); l.energy=e*r*r; l.size=2*r; q=bpy.data.objects.new('l',l); q.location=c+Vector(dd)*r*1.6; q.rotation_euler=(c-q.location).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(q)
    s.render.resolution_x=s.render.resolution_y=res; s.render.filepath=p; bpy.ops.render.render(write_still=True)
    for q in [q for q in bpy.data.objects if q.type!='MESH']: 
        if q.type in('CAMERA','LIGHT'): bpy.data.objects.remove(q)
for i,f in enumerate(a[3:]):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=next((n for n in w.node_tree.nodes if n.type=='BACKGROUND'),None) or w.node_tree.nodes.new('ShaderNodeBackground'); wo=next((n for n in w.node_tree.nodes if n.type=='OUTPUT_WORLD'),None) or w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(b.outputs[0],wo.inputs[0]); b.inputs[0].default_value=(.8,.82,.86,1); b.inputs[1].default_value=.6
    s.render.engine='BLENDER_EEVEE' ; s.view_settings.view_transform='AgX'; s.view_settings.exposure=.1; bpy.ops.import_scene.gltf(filepath=f)
    for j,ang in enumerate(angs): p='%s/look_%d_%d.png'%(T,i,j); shot(f,ang,p); R.append((p,os.path.basename(f)[:-4]+' %g'%ang))
subprocess.run(['python','-c',"""
import sys; from PIL import Image,ImageDraw
out,c,*z=sys.argv[1:]; c=int(c); n=len(z)//2; r=(n+c-1)//c; S=Image.new('RGB',(c*424,r*440),(30,30,30)); D=ImageDraw.Draw(S)
for i in range(n): S.paste(Image.open(z[2*i]).convert('RGB'),(i%c*424,i//c*440)); D.text((i%c*424+6,i//c*440+424),z[2*i+1],fill=(255,230,180))
S.save(out,quality=88)""",out,str(cols),*[x for q in R for x in q]],check=True); print('LOOK',out)
