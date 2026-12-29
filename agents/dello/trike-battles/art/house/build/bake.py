# blender -b --factory-startup --python bake.py -- full|lite [spp] : hides faces nobody can see, gives each surface its place on the light sheet, bakes soft dark (ao) and the light of the lamp, stove and lanterns
import sys, os, time, math; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import bpy, numpy as np; from mathutils import Vector; from mathutils.bvhtree import BVHTree
arg=sys.argv[sys.argv.index('--')+1:]; what=arg[0]; spp=int(arg[1]) if len(arg)>1 else 160; t0=time.time(); OUT=HERE+'/../out/'
bpy.ops.wm.read_factory_settings(use_empty=True)
import hk; hk.DET=.5 if what=='lite' else 1.
import levels as LV, flat, plan; from flat import *
S=1024 if what=='lite' else 2048; D=plan.D; G=LV.make(); M=flatten(G); lv=np.array([n[:2] if n[:3] in('h1_','h2_','h3_') else 'all' for n in M.names]); print('SAY triangles',{l:int((lv[M.ob]==l).sum()) for l in('all','h1','h2','h3')},round(time.time()-t0),'s')
# ---- who can be seen, from where people and cameras are ----
def tree(k): return BVHTree.FromPolygons([tuple(p) for p in M.P[k].reshape(-1,3)],[(3*i,3*i+1,3*i+2) for i in range(int(k.sum()))])
rng=np.random.default_rng(1); inside=[(x,y,D+h) for x in(-.6,.1,.75) for y in(.45,1.2,2.0,2.9) for h in(.35,1.,1.7,2.15)]+[(-1.0,1.2,D+.5),(-.9,2.6,D+1.2),(-1.4,2.6,D+1.6)]; ring=[(math.cos(a)*r,1.7+math.sin(a)*r,z) for r,z in((9,.8),(7,3.),(9,6.),(6.5,8.),(8,12.),(4.5,11.5)) for a in np.arange(7)*.8976+.2*r]+[(0,-1.6,6.6),(1.8,-1.5,6.2),(-1.8,-1.5,6.2),(0,4.9,6.4),(1.3,3.75,6.6),(-1.3,3.75,6.6),(0,-.6,6.4),(.0,1.9,9.6),(2.9,2.,5.8),(-2.9,2.,5.8),(0,1.7,14),(0,.3,1.)]; above=[(math.cos(a)*r,1.7+math.sin(a)*r,z) for r,z in((3.4,10.5),(2.,12),(4.6,9)) for a in np.arange(6)*1.047+.3]+[(0,1.7,9.5)]
vis=np.zeros(len(M.P),bool); cen=M.P.mean(1); fn=nrm(np.cross(M.P[:,1]-M.P[:,0],M.P[:,2]-M.P[:,0])); smp=np.stack([cen]+[cen*.2+M.P[:,i]*.8 for i in range(3)]+[cen*.55+M.P[:,i]*.45 for i in range(3)],1)+fn[:,None]*.0025
def test(idx,T,views):
    VW=np.array(views,float); last=0; rc=T.ray_cast
    for i in idx:
        if vis[i]: continue
        n=fn[i]; d=VW[None]-smp[i][:,None]; L=np.sqrt((d*d).sum(2)); c=(d@n)/L; d/=L[...,None]; done=False
        o=[last]+[q for q in range(len(VW)) if q!=last]     # neighbours are mostly seen from the same place: try that one first
        for q in o:
            for k in range(7):
                if c[k,q]<.02: continue
                if rc(smp[i][k],d[k,q],L[k,q]-.02)[0] is None: done=True; last=q; break
            if done: break
        vis[i]=done
L_=lv[M.ob]; roof=np.array([n.endswith('_roof') for n in M.names])[M.ob]; wall=np.array(['_wall_' in n for n in M.names])[M.ob]; com=np.nonzero(L_=='all')[0]
Ta=tree(L_=='all'); test(com,Ta,above+ring+inside); movers=np.array([n in('lid','lever_L','lever_R','lamp','ladder_L','ladder_R','flag','flag2','chest') for n in M.names])[M.ob]; vis[movers]=True
for l in('h1','h2','h3'):
    k=(L_=='all')|(L_==l); ix=np.nonzero(L_==l)[0]; T=tree(k); test(ix,T,ring+inside); T2=tree(k&~roof); test(ix[~roof[ix]],T2,above)
print('SAY hidden and dropped',int((~vis).sum()),'of',len(vis),round(time.time()-t0),'s'); keep(M,vis); L_=lv[M.ob]
k=lightsheet(M,S,2 if S>1024 else 1,2.); print('SAY light sheet: pixels per metre',round(k),'surfaces',len(np.unique(M.isl)),round(time.time()-t0),'s'); save(M,OUT+'geo_%s.npz'%what)
# ---- meshes in Blender ----
at=bpy.data.images.load(os.path.abspath(HERE+'/../tex/col.png')); mt=bpy.data.materials.new('m'); mt.use_nodes=True; nt=mt.node_tree; b=nt.nodes['Principled BSDF']; tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=at; u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='uv0'; nt.links.new(u.outputs[0],tx.inputs[0]); vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='c'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; nt.links.new(tx.outputs[0],mx.inputs[6]); nt.links.new(vc.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=1; b.inputs['Metallic'].default_value=0; b.inputs['Specular IOR Level'].default_value=0
im=bpy.data.images.new('t',S,S,float_buffer=True,alpha=False); im.colorspace_settings.name='Non-Color'; ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=im; nt.nodes.active=ti
OB={}
for oi,n in enumerate(M.names):
    q=np.nonzero(M.ob==oi)[0]
    if not len(q): continue
    me=bpy.data.meshes.new(n); p=M.P[q].reshape(-1,3); me.from_pydata(p.tolist(),[],[(3*i,3*i+1,3*i+2) for i in range(len(q))]); me.materials.append(mt)
    for nm,U in(('uv0',M.U0),('uv1',M.U1)): v=U[q].reshape(-1,2).copy(); v[:,1]=1-v[:,1]; me.uv_layers.new(name=nm).data.foreach_set('uv',v.ravel())
    me.uv_layers.active=me.uv_layers['uv1']; me.uv_layers['uv1'].active_render=True; c=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); c.data.foreach_set('color',np.c_[np.repeat(M.tint[q],3,0),np.ones(len(q)*3)].ravel()); me.polygons.foreach_set('use_smooth',[True]*len(q)); me.normals_split_custom_set(M.N[q].reshape(-1,3).tolist()); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); OB[n]=o
s=bpy.context.scene; s.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); [setattr(d,'use',d.type=='OPTIX') for d in p.devices]; s.cycles.device='GPU'; s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True; s.world.node_tree.nodes['Background'].inputs[1].default_value=0; s.world.light_settings.distance=1.0; s.cycles.max_bounces=5; s.cycles.diffuse_bounces=5; s.render.bake.margin=3 if S>1024 else 2; s.render.bake.margin_type='EXTEND'; s.cycles.sample_clamp_indirect=3
def light(kind,loc,e,col,size=.06,to=None,only=None,spot=100):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col; o=bpy.data.objects.new('l',l); s.collection.objects.link(o); o.location=loc
    if kind=='AREA': l.shape='RECTANGLE'; l.size,l.size_y=size
    else: l.shadow_soft_size=size
    if kind=='SPOT': l.spot_size=math.radians(spot); l.spot_blend=.6
    if to is not None: o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    o['only']=only or ''; return o
W=(1.,.56,.25); LI=[light('POINT',(0,1.70,D+1.985),52,W,.07),light('AREA',(1.22,2.78,D+.445),9,(1.,.33,.08),(.24,.20),(0,2.5,D+.2)),light('SPOT',(-1.63,.70,D+1.20),9,(1.,.66,.36),.04,(-1.55,.76,D+.9),None,130),light('POINT',(-1.20,-.865,D+1.16),3.5,W,.05),
  light('POINT',(.72,-.02,D+1.80),4,W,.05),light('POINT',(-.72,3.42,D+1.80),4,W,.05)]
for x in(-1.9,-.9,0,.9,1.9): LI.append(light('POINT',(x,-.25,D+2.28),1.0,W,.05,only='h2')); LI.append(light('POINT',(x,3.7,D+2.28),1.0,W,.05,only='h2'))
for x in(-2.6,2.6):
    for y in(.4,1.7,3.0): LI.append(light('POINT',(x,y,D+2.2),1.0,W,.05,only='h2'))
for x in(-2.24,2.24):
    for y in(-.02,3.42): LI.append(light('POINT',(x,y,D+1.95),4,W,.05,only='h3'))
LI.append(light('POINT',(0,2.86,9.45),1.5,W,.2,only='h3'))
from mathutils import Matrix
def pix(): a=np.empty(S*S*4,np.float32); im.pixels.foreach_get(a); return a.reshape(S,S,4)[::-1,:,:3].copy()
def bake(kind,n,**k):
    first=True
    for l in('h2','h1','h3'):
        for m,o in OB.items(): i=M.names.index(m); o.hide_render=lv[i] not in('all',l); o.select_set(lv[i]==l or(lv[i]=='all' and l=='h2'))
        for o in LI: o.hide_render=(o['only'] not in('',l)) or kind=='AO'
        bpy.context.view_layer.objects.active=next(o for o in OB.values() if o.select_get()); s.cycles.samples=n; bpy.ops.object.bake(type=kind,use_clear=first,**k); first=False; print('SAY baked',kind,l,round(time.time()-t0),'s')
    a=pix()
    # the chest once more with its lid open, so its inside is not black: every spot keeps the brighter of the two
    h=Vector(M.org[M.names.index('lid')]); OB['lid'].matrix_world=Matrix.Translation(h)@Matrix.Rotation(-math.radians(72),4,'Y')@Matrix.Translation(-h)
    for m,o in OB.items(): i=M.names.index(m); o.hide_render=lv[i] not in('all','h2'); o.select_set(m in('chest','lid'))
    for o in LI: o.hide_render=(o['only'] not in('','h2')) or kind=='AO'
    bpy.context.view_layer.objects.active=OB['lid']; bpy.ops.object.bake(type=kind,use_clear=True,**k); b=pix(); OB['lid'].matrix_world=Matrix.Identity(4); return np.maximum(a,b)
np.save(OUT+'ao_%s.npy'%what,bake('AO',96)[...,0].astype(np.float16)); np.save(OUT+'li_%s.npy'%what,bake('DIFFUSE',spp,pass_filter={'DIRECT','INDIRECT','COLOR'}).astype(np.float16)); print('SAY done',round(time.time()-t0),'s')
