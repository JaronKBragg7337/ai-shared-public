import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from w_common import *
def rd(*pres):
    A=load(RD); obs=[]
    for p in pres: obs+=family(bpy.data.objects[p])
    for o in A:
        if o not in obs: bpy.data.objects.remove(o)
    return obs
def wheels_of(obs,keys): return [[o] for o in obs if any(k in o.name for k in keys)]
def road_vehicle(id,obs,wheels,extra=(),size=1024,view=(-1.3,-1.2,.55),tm=14000,parts=True):
    obs+=list(extra); turn(obs,-90); rk_materials()
    o=car_parts(obs,wheels) if parts else obs
    finish(id,o,size=size,parts=parts,tris_max=tm,view=view,ao_dist=.6)
def semi(id):
    o=rd('truck_semi'); road_vehicle(id,o,wheels_of(o,['_dr','_steer']),size=2048,view=(-1.5,-1.1,.55))
def logtruck(id):
    import random; R=random.Random(9)
    o=rd('truck_log','log_trailer'); tr=bpy.data.objects['log_trailer']; tr.location.x+=-4.35
    k=K('logs'); r=.27
    rows=[(1.46,[-.90,-.33,.25,.84]),(1.95,[-.63,-.05,.52]),(2.43,[-.88,-.34,.22,.80]),(2.90,[-.55,.02,.55])]
    for z,ys in rows:
        for y in ys:
            rr=r*R.uniform(.9,1.08); a=-4.35-1.35-R.uniform(0,.35); b=-4.35-11.75+R.uniform(0,.35)
            k.tex('bark',(1.2,1.05,.9)); k.cyl((a,y,z),(b,y,z),rr,rr*.93,seg=12,caps=False)
            for x,q,s in ((a,rr,1),(b,rr*.93,-1)):
                k.tex('logend',(1.15,1.0,.8)); k.poly([(x,y+q*math.cos(i/12*math.tau),z+q*math.sin(i/12*math.tau)) for i in range(12)],uv=[(.5+.49*math.cos(i/12*math.tau),.5+.49*math.sin(i/12*math.tau)) for i in range(12)],toward=(x+s*9,y,z))
    road_vehicle(id,o,[],extra=[k.build()],size=2048,view=(-1.5,-1.0,.6),parts=False,tm=10500)
def skid(id):
    o=rd('skidder'); road_vehicle(id,o,wheels_of(o,['_wr','_wf']),view=(-1.3,-1.2,.65))
def wload(id):
    o=rd('wloader'); road_vehicle(id,o,wheels_of(o,['wl_wr','wl_wf']))
def fork(id):
    o=rd('forklift'); road_vehicle(id,o,wheels_of(o,['forklift_w']),view=(-1.3,-1.2,.6))
def pick(src):
    def f(id):
        o=rd(src); road_vehicle(id,o,wheels_of(o,[src+'_w']))
    return f
def van(id):
    o=rd('van'); bpy.data.objects['van'].location.x+=0; road_vehicle(id,o,wheels_of(o,['van_w']),view=(-1.4,-1.0,.55))
def paint_fix(obs):
    """glass dark and glossy, lamps lit, paint not so metallic that it bakes black"""
    seen=set()
    for o in obs:
        for m in o.data.materials:
            if not m or m.name in seen or not m.use_nodes: continue
            seen.add(m.name); n=m.name.split('.')[0]; b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
            if not b: continue
            def put(k,v):
                for l in list(b.inputs[k].links): m.node_tree.links.remove(l)
                b.inputs[k].default_value=v
            if n.startswith('glass'): put('Base Color',(.045,.065,.08,1)); put('Metallic',.55); put('Roughness',.06); put('Alpha',1)
            elif n in('paint','pillar','rim_paint'): 
                if b.inputs['Metallic'].default_value>.25 or b.inputs['Metallic'].links: put('Metallic',.2)
                if not b.inputs['Roughness'].links and b.inputs['Roughness'].default_value>.4: put('Roughness',.3)
            elif 'head' in n or n=='lamp_lens' or n=='lamp_cover': put('Base Color',(.85,.88,.9,1)); put('Metallic',.6); put('Roughness',.08); put('Alpha',1)
            elif 'tail' in n or 'brake' in n: put('Base Color',(.55,.015,.01,1)); put('Metallic',.1); put('Roughness',.15)
            print('MAT',n,[tuple(round(v,3) for v in b.inputs['Base Color'].default_value) if not b.inputs['Base Color'].links else 'linked',round(b.inputs['Metallic'].default_value,2),round(b.inputs['Roughness'].default_value,2)])
def turkey_car(root,tail=False):
    def f(id):
        A=load(S+'models.glb')
        def find(path):
            top=[o for o in bpy.context.scene.objects if o.name.split('.')[0]==path[0]][0]
            for p in path[1:]: top=[c for c in top.children if c.name.split('.')[0]==p][0]
            return top
        top=find(root.split('/')); obs=family(top)
        for o in A:
            if o not in obs: bpy.data.objects.remove(o)
        wh=[[o] for o in obs if o.name.startswith('wheel_')]
        paint_fix(obs); flatten(obs)
        finish(id,car_parts(obs,wh),size=1024,parts=True,tris_max=14000,view=(-1.3,-1.2,.55),ao_dist=.5)
    return f
def coupe(id):
    A=load(S+'coupe.glb'); names={}
    def fam(n): return family(bpy.data.objects[n])
    obs=[o for o in A if o.name not in('driver',)]
    groups=[fam('wheel_%s_spin'%k) if bpy.data.objects['wheel_%s_spin'%k].type!='MESH' else [bpy.data.objects['wheel_%s_spin'%k]] for k in ('fl','fr','rl','rr')]
    for g,k in zip(groups,('fl','fr','rl','rr')):
        g+= [c for c in bpy.data.objects['wheel_%s_spin'%k].children_recursive if c.type=='MESH' and c not in g]
    for o in A:
        if o not in obs: bpy.data.objects.remove(o)
    paint_fix(obs); turn(obs,180)
    for o in bpy.data.objects:
        if o.type!='MESH': o.name='e_'+o.name
    finish(id,car_parts(obs,groups),size=2048,parts=True,tris_max=13000,view=(-1.25,-1.3,.5),ao_dist=.4)
run({'summit-semi-tractor':semi,'summit-log-truck':logtruck,'summit-skidder':skid,'summit-wheel-loader':wload,'forklift':fork,
 'summit-pickup-charcoal':pick('pickup'),'summit-pickup-red':pick('pickup2'),'summit-box-trailer':van,'summit-sports-coupe':coupe,
 'summit-farm-pickup':turkey_car('pickup'),'summit-farm-tractor':turkey_car('tractor_wagon/tractor'),'summit-hay-wagon':turkey_car('tractor_wagon/wagon'),'summit-grain-truck':turkey_car('grain_truck')})
