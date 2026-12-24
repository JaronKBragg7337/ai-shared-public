# blender -b --python f_views.py -- [@folder] id[:tx,ty,tz:dx,dy,dz:dist] ...   front, back and one close picture of each finished shelf file, on one sheet per piece
from f_common import *
from shelf import _py
A=sys.argv[sys.argv.index('--')+1:]; D=SITE+'assets/shelf/'
if A[0].startswith('@'): D=A.pop(0)[1:]
def shot(out,obs,at,d,dist,res=560,samples=20,lens=50):
    scn=bpy.context.scene; w=scn.world; w.use_nodes=True; bg=next(q for q in w.node_tree.nodes if q.type=='BACKGROUND'); bg.inputs[0].default_value=(.85,.85,.9,1); bg.inputs[1].default_value=.7; l=bpy.data.lights.new('s','SUN'); l.energy=3; l.angle=.1; q=bpy.data.objects.new('s',l); q.rotation_euler=(math.radians(50),0,math.radians(-35)); scn.collection.objects.link(q); scn.view_settings.exposure=.3
    k=K('fl'); k.set((.42,.38,.34),.8); k.poly([(-90,-90,-.001),(90,-90,-.001),(90,90,-.001),(-90,90,-.001)],toward=(0,0,9)); k.build(); rk_materials()
    c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_start=.001; c.clip_end=500; o=bpy.data.objects.new('c',c); scn.collection.objects.link(o); d=Vector(d).normalized(); o.location=Vector(at)+d*dist; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); scn.camera=o; scn.render.resolution_x=scn.render.resolution_y=res; scn.cycles.samples=samples; scn.render.filepath=out+'.png'; bpy.ops.render.render(write_still=True); _py("import sys;from PIL import Image;Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2],quality=88)",out+'.png',out)
for a in A:
    a,*more=a.split('|'); id,*r=a.split(':'); reset(); gpu(); obs=[o for o in load(D+id+'.glb') if o.type=='MESH']; bpy.context.view_layer.update(); P=[o.matrix_world@Vector(c) for o in obs for c in o.bound_box]; lo=Vector([min(p[i] for p in P) for i in range(3)]); hi=Vector([max(p[i] for p in P) for i in range(3)]); S_=max(hi-lo)
    V=[(-.8,-1.5,.5),(.9,1.5,.5),(1.6,-.5,.25)]; n=[]
    for i,v in enumerate(V): f='%s_v%d'%(id,i); picture(TMP+'/raw_%s.webp'%f,obs,v,560,20); n.append(f)
    if len(r)==3: t=Vector([float(q) for q in r[0].split(',')]); d=[float(q) for q in r[1].split(',')]; dist=float(r[2])
    else: t=(lo+hi)/2; d=(-.35,-1.5,.3); dist=S_*.95
    try: shot(TMP+'/raw_%s_v3.webp'%id,obs,t,d,dist); n.append(id+'_v3')
    except Exception as e: print('NOTE',e)
    for j,q in enumerate(more):
        t,d,dist=q.split(':'); shot(TMP+'/raw_%s_v%d.webp'%(id,4+j),obs,Vector([float(x) for x in t.split(',')]),[float(x) for x in d.split(',')],float(dist)); n.append('%s_v%d'%(id,4+j))
    tile(n,TMP+'/views_%s.jpg'%id,4,480); print('NOTE views',id,[round(q,2) for q in hi-lo],flush=True)
