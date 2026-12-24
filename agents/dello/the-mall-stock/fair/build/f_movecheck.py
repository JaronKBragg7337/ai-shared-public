# pictures of the ride files with their parts moved, posed only with the numbers in moving.json
from f_mats import *
import json as js, shelf
J=js.load(open('C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/fair/stock/moving.json',encoding='utf8')); C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))   # web to Blender
def load(id): return {o.name.split('.')[0]:o for o in shelf.load(shelf.SITE+'assets/ride/%s.glb'%id)}
def put(o,M): o.parent=None; o.matrix_world=C@<email>()     # M is the web matrix
def pt(p,col=(1,0,1),r=.09):
    k=K('dot'); k.set(col,.5); k.lathe([(0,-r),(r*.7,-r*.7),(r,0),(r*.7,r*.7),(0,r)],seg=8); o=k.build(); o.matrix_world=Matrix.Translation(C@Vector((*p,1)).to_3d()) if 0 else Matrix.Translation((p[0],-p[2],p[1])); return o
def T3(p): return Matrix.Translation(Vector(p))
def seat(o,s,M): p=(M@Vector((*s['at'],1))).to_3d(); d=(M.to_3x3()@Vector(s['look'])); return p,d
def shot(name,obs,view,eye=None):
    shelf.picture(shelf.TMP+'/mv_%s.webp'%name,obs,view)
def ride(id,p,d,name,far=200,lens=20):
    """what a rider sees: camera at the seat, looking along look"""
    s=bpy.context.scene; c=bpy.data.cameras.new('e'); c.lens=lens; c.clip_start=.03; c.clip_end=far; o=bpy.data.objects.new('e',c); s.collection.objects.link(o); w=lambda v:Vector((v[0],-v[2],v[1])); o.location=w(p); o.rotation_euler=(w(d)).to_track_quat('-Z','Y').to_euler(); s.camera=o; gpu(); wd=s.world; wd.use_nodes=True; b=next((q for q in wd.node_tree.nodes if q.type=='BACKGROUND'),None)
    if b: b.inputs[0].default_value=(.6,.72,.9,1); b.inputs[1].default_value=.8
    s.render.resolution_x=s.render.resolution_y=480; s.cycles.samples=24; s.render.filepath=shelf.TMP+'/mv_%s.png'%name; s.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
def wheel(id):
    D=load(id); m=J[id]; a=math.radians(17); hub=Vector(m['axis']['at']); put(D['turn'],T3(hub)@Matrix.Rotation(a,4,'Z')); obs=list(D.values()); base=D['car']; Ms=[]
    for i,(g,r) in enumerate(m['pins']['list']):
        o=D['car' if i%4==0 else 'car%d'%(i%4)]; o=o if i<4 else o.copy()
        if i>3: bpy.context.scene.collection.objects.link(o); obs.append(o)
        t=math.radians(g)+a; M=T3(hub+Vector((math.cos(t),math.sin(t),0))*r); put(o,M); Ms.append(M)
    shot('wheel_a',obs,(-.5,-1.6,.25)); shot('wheel_b',obs,(-1.5,-.5,.1))
def carousel(id):
    D=load(id); m=J[id]; R=Matrix.Rotation(math.radians(40),4,'Y'); u=m['up']; put(D['turn'],R); put(D['horseA'],T3((0,u['horseA']['to'],0))@R); put(D['horseB'],T3((0,u['horseB']['from'],0))@R); obs=list(D.values()); shot('car_a',obs,(-.5,-1.6,.12)); put(D['horseA'],T3((0,u['horseA']['from'],0))@R); put(D['horseB'],T3((0,u['horseB']['to'],0))@R); shot('car_b',obs,(-1.2,-1.2,.12)); M=R; p,d=seat(None,m['seat'],M); ride(id,p,d,'car_eye')
def tower(id):
    D=load(id); m=J[id]; M=T3((0,m['axis']['at'][1]+m['up']['car']['to'],0)); put(D['car'],M); shot('tow_a',list(D.values()),(-.7,-1.5,.2)); p,d=seat(None,m['seat'],M); ride(id,p,d,'tow_eye')
def pirate(id):
    D=load(id); m=J[id]; M=T3(m['axis']['at'])@Matrix.Rotation(math.radians(37),4,'Z'); put(D['swing'],M); shot('ship_a',list(D.values()),(-.4,-1.6,.2)); p,d=seat(None,m['seat'],M); ride(id,p,d,'ship_eye')
def coaster(id):
    D=load(id); m=J[id]; P=[Vector(p) for p in m['path']['points']]; U=[Vector(p) for p in m['path']['up']]; n=len(P); obs=list(D.values())
    def M(i): f=(P[(i+1)%n]-P[i-1]).normalized(); u=(U[i]-f*U[i].dot(f)).normalized(); s=f.cross(u); A=Matrix((f,u,s)).transposed().to_4x4(); return T3(P[i])@A
    put(D['car'],M(66))
    for i in (8,30,48,57,82,100,125): o=D['car'].copy(); bpy.context.scene.collection.objects.link(o); obs.append(o); put(o,M(i))
    shot('coa_a',obs,(-.5,-1.6,.5)); shot('coa_b',obs,(1.4,1.0,.4)); p,d=seat(None,m['seat'],M(50)); ride(id,p,d,'coa_eye')
if __name__=='__main__': run({'parkworks-sky-wheel':wheel,'parkworks-carousel':carousel,'parkworks-drop-tower':tower,'parkworks-pirate-ship':pirate,'parkworks-coaster':coaster})
