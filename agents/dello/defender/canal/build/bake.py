# blender -b --python bake.py -- unwrap | bake <part> <layers,> <samples> | probes <samples> | clean
# Makes the light pictures for Canal Street, one kind of light at a time, so the lamp by the shop can go out.
import sys,os,json,math,time; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import bpy,bmesh,numpy as np; import rk; from rk import *
T0=time.time(); W_=HERE+'/../out/'; OUT=HERE+'/../stage/'; TMP=W_+'lm/'; A=sys.argv[sys.argv.index('--')+1:]; J=json.load(open(W_+'street.json'))
SZ={'canal':2048,'near':1536,'town':1536,'room':1536,'shop':1536,'back':1536}; LAY={'canal':('sky','sun','A','B'),'near':('sky','sun','A','B'),'town':('sky','sun','B'),'room':('sky','A','B','R'),'shop':('sky','A','B','S'),'back':('sky','sun','B')}
if 'fast' in A: SZ={k:v//2 for k,v in SZ.items()}
UN={'glass','glowA','glowB','glowR','glowS','lit','flora','ghost','land','vn'}; PACK=.0006
def opn(f): bpy.ops.wm.open_mainfile(filepath=os.path.abspath(W_+f)); gpu()
def weight(part,m,c):
    if part=='canal':
        d=math.hypot(c.x+78.5,c.y+20); w=1.45 if d<8 and c.z<3.2 else 1.15 if d<14 and c.z<4 else 1.
        if c.y>16: w*=.36
        elif c.z>3.4: w*=.72
        return w
    if part=='town': return (.34 if c.x<-79 or c.y<-43 else 1.)*(.62 if c.z>3.2 else 1.)
    if part=='back':      # how near can anyone stand? the places people look from: Canal Street, Court Street, the courthouse windows
        d=min(math.hypot(c.x+70,max(0,abs(c.y+8)-24)),math.hypot(max(0,abs(c.x+35)-60),c.y+36),math.hypot(c.x+13,c.y+12)*.8,math.hypot(c.x-13,c.y+12)*.8); return min(1.5,max(.16,(11/max(d,3))**.85))*(.55 if m=='asphalt' and c.z>3 else 1.)
    if part=='room': return .6 if c.x>-56.4 or c.y<-3.05 else 1.15
    return 1.
def slivers(me,size,part=None,need=2.0):
    need={'canal':2.6,'town':3.0,'near':3.4,'back':2.2}.get(NOW,4.2)
    n=len(me.loops); u=np.empty(n*2,np.float32); L=me.uv_layers['lm'].data; L.foreach_get('uv',u); u=u.reshape(-1,2); lv=np.empty(n,np.int32); me.loops.foreach_get('vertex_index',lv); P=list(range(len(me.polygons))); K_={}; lp=np.empty(n,np.int32)
    def f(a):
        while P[a]!=a: P[a]=P[P[a]]; a=P[a]
        return a
    q=np.round(u*65536).astype(np.int64)
    for p in me.polygons:
        for l in range(p.loop_start,p.loop_start+p.loop_total): lp[l]=p.index; k=(lv[l],q[l,0],q[l,1]); o=K_.setdefault(k,p.index); a,b=f(o),f(p.index); P[a]=b
    r=np.array([f(i) for i in range(len(P))])[lp]; I,inv=np.unique(r,return_inverse=True); lo=np.full((len(I),2),9.); hi=np.full((len(I),2),-9.); np.minimum.at(lo,inv,u); np.maximum.at(hi,inv,u); w=np.maximum(hi-lo,1e-7); real=(hi[:,0]>0)|(hi[:,1]>0)
    g=np.ones(len(I)) if part is None else np.array([weight(part,me.materials[me.polygons[i].material_index].name,me.polygons[i].center) for i in I]); w=w*g[:,None]; s=np.where(real[:,None],np.clip(need/size/w,1,400)*g[:,None],1.); c=(lo+hi)/2; u=c[inv]+(u-c[inv])*s[inv]; L.foreach_set('uv',u.astype(np.float32).ravel()); print('SLIVERS',int((s.max(1)>1.01*g).sum()),'of',len(I))
NOW=''
def unwrap(ob,size):
    global NOW; NOW=ob.name; me=ob.data; me.uv_layers.new(name='lm'); me.uv_layers.active=me.uv_layers['lm']; act(ob); un=[i for i,m in enumerate(me.materials) if m.name.split('.')[0] in UN]; me.uv_layers['lm'].data.foreach_set('uv',np.zeros(len(me.loops)*2,np.float32)); [setattr(p,'select',p.material_index not in un) for p in me.polygons]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type='FACE'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=PACK,rotate=False)
    for i in range(2): bpy.ops.object.mode_set(mode='OBJECT'); slivers(me,size,ob.name if i==0 else None); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=PACK,rotate=True,rotate_method='CARDINAL')
    bpy.ops.object.mode_set(mode='OBJECT'); u=np.empty(len(me.loops)*2,np.float32); me.uv_layers['lm'].data.foreach_get('uv',u); u=u.reshape(-1,2); ar=0.
    for p in me.polygons: q=u[p.loop_start:p.loop_start+p.loop_total]; ar+=abs(float(np.sum(q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1])))/2
    A3=sum(p.area for p in me.polygons if p.material_index not in un); print('UNWRAP',ob.name,'max',u.max().round(3),'used',round(ar,3),'cm per dot',round(100*math.sqrt(A3/max(ar,1e-6))/size,1),round(time.time()-T0,1),'s',flush=True)
def split(ob):
    """one node per moving piece"""
    out=[]; me=ob.data; me.uv_layers.active=me.uv_layers['uv']; u=np.empty(len(me.loops)*2,np.float32); me.uv_layers['uv'].data.foreach_get('uv',u); u=u.reshape(-1,2); bare={i for i,m in enumerate(me.materials) if m.name.split('.')[0] in('vc','glass','glowA','glowB','glowR','glowS','land','vn','lit') and m.name.split('.')[0]!='lit'}
    for p in me.polygons:
        if p.material_index in bare: u[p.loop_start:p.loop_start+p.loop_total]=0
        else: q=u[p.loop_start:p.loop_start+p.loop_total]; q-=np.floor(q.min(0)+1e-4)
    print('UV',ob.name,'range',u.min(0).round(2),u.max(0).round(2))
    KEEP=np.empty(len(me.loops)*2,np.float32); me.uv_layers['uv'].data.foreach_get('uv',KEEP); me.uv_layers['uv'].data.foreach_set('uv',u.ravel()); me.uv_layers['uv'].active_render=True; tags=np.empty(len(me.polygons),np.int32); me.attributes['tag'].data.foreach_get('value',tags)
    for t in sorted(set(tags.tolist())):
        n=ob.name if t==0 else J['nodes'][t]; m=me.copy(); bm=bmesh.new(); bm.from_mesh(m); L=bm.faces.layers.int['tag']; bmesh.ops.delete(bm,geom=[f for f in bm.faces if f[L]!=t],context='FACES'); bm.to_mesh(m); bm.free(); used=sorted({p.material_index for p in m.polygons}); mp={u:i for i,u in enumerate(used)}; idx=[mp[p.material_index] for p in m.polygons]; ms=[m.materials[u] for u in used]; m.materials.clear(); [m.materials.append(x) for x in ms]; m.polygons.foreach_set('material_index',idx); m.attributes.remove(m.attributes['tag']); o=bpy.data.objects.new('x_'+n,m); bpy.context.scene.collection.objects.link(o); h=J['hinge'].get(n)
        if h: m.transform(Matrix.Translation(-Vector(h))); o.location=h
        m.color_attributes.active_color=m.color_attributes['c']; out.append((n,o))
    me.uv_layers['uv'].data.foreach_set('uv',KEEP); return out
def light(which):
    sc=bpy.context.scene; bg=next(n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[1].default_value=1. if which=='sky' else 0.
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.hide_render=o['kind']!=which
    for m in bpy.data.materials:
        if 'kind' in m: next(n for n in m.node_tree.nodes if n.type=='EMISSION').inputs[1].default_value=m['strength'] if m['kind']==which else 0.
def setc(s):
    sc=bpy.context.scene; sc.cycles.samples=s; sc.cycles.max_bounces=6; sc.cycles.diffuse_bounces=4; sc.cycles.transparent_max_bounces=16; sc.cycles.sample_clamp_indirect=4; sc.cycles.use_denoising=False
def bakepart(n,layers,samples):
    size=SZ[n]; ob=bpy.data.objects[n]; me=ob.data; im=bpy.data.images.new('b_'+n,size,size,float_buffer=True)
    for m in me.materials: t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=im; [setattr(q,'select',False) for q in m.node_tree.nodes]; t.select=True; m.node_tree.nodes.active=t
    me.color_attributes.active_color=me.color_attributes['c']
    for w in layers:
        light(w); act(ob); setc(samples); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='lm',margin=6,use_clear=True); a=np.empty(size*size*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(size,size,4)[...,:3]; np.save(TMP+'lm_%s_%s.npy'%(n,w),a.astype(np.float16)); print('BAKED',n,w,size,'mean',a.mean().round(3),'p99',round(float(np.percentile(a,99)),2),round(time.time()-T0,1),'s',flush=True)
    for m in me.materials: [m.node_tree.nodes.remove(t) for t in list(m.node_tree.nodes) if t.type=='TEX_IMAGE' and t.image==im]
    bpy.data.images.remove(im)
def probes(samples):
    sc=bpy.context.scene; G=J['spots']['door']['z']; pts=[(-77.7,-20.5,G+z) for z in(.45,.95,1.35,1.62)]
    for y in range(-30,16,2):
        for x in(-77.6,-76,-73.,-70,-67,-64.2,-62.4): pts.append((x,float(y),G+1.25))
    for x in range(-60,-14,3): pts+=[(float(x),-29.8,G+1.25),(float(x),-27.2,G+1.25)]
    pts+=[(x,y,3.9) for x in(-60.6,-59,-57.2) for y in(-.7,.8,2.0)]+[(-60.9,.1,3.9),(-55.75,1.2,3.9),(-55.75,-1.5,2.6),(-55.75,-3.6,1.2),(-55.75,-5.9,.3),(-58,-5.9,.3),(-60.6,-5.9,.3)]+[(x,y,G+1.3) for x in(-84.6,-83.2,-81.3,-79.6) for y in(-22.6,-20.8,-19,-17.2)]
    v=[];f=[];e=.012; D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    for p in pts:
        for d in D: d=Vector(d); a=Vector((0,0,1)) if abs(d.z)<.5 else Vector((1,0,0)); s=a.cross(d).normalized()*e; t=d.cross(s).normalized()*e; c=Vector(p)+d*.02; i0=len(v); v+=[tuple(c-s-t),tuple(c+s-t),tuple(c+s+t),tuple(c-s+t)]; f.append((i0,i0+1,i0+2,i0+3))
    me=bpy.data.meshes.new('probe'); me.from_pydata(v,[],f); me.update(); ob=bpy.data.objects.new('probe',me); sc.collection.objects.link(ob); m=bpy.data.materials.new('probe'); m.use_nodes=True; me.materials.append(m); ca=me.color_attributes.new('p','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=ca; act(ob); sc.render.bake.target='VERTEX_COLORS'; res=[]
    for w in('sky','sun','A','B','R','S'):
        light(w); setc(samples); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='VERTEX_COLORS'); a=np.empty(len(me.loops)*4,np.float32); me.color_attributes['p'].data.foreach_get('color',a); a=a.reshape(-1,4)[:,:3].mean(1).reshape(len(pts),6,4).mean(2); res.append(a); print('PROBES',w,a.mean().round(3),'door',a[2].round(3).tolist(),round(time.time()-T0,1),'s',flush=True)
    a=np.stack(res,2); json.dump(dict(p=[[round(float(q),2) for q in p] for p in pts],order='sky sun A B R S',v=[[[round(float(x),3) for x in s] for s in p] for p in a]),open(OUT+'light.json','w'),separators=(',',':')); print('light.json',os.path.getsize(OUT+'light.json')//1024,'KB')
    sc.render.bake.target='IMAGE_TEXTURES'; bpy.data.objects.remove(ob)
if A[0]=='unwrap':
    opn('canal.blend')
    for n in SZ: unwrap(bpy.data.objects[n],SZ[n])
    for n in SZ:
        s=split(bpy.data.objects[n]); keep={}
        for k,o in s:
            q=bpy.data.objects.get(k)
            if q: q.name='src_'+k
            o.name=k; keep[k]=q
        export(OUT+n+'.glb',[o for k,o in s])
        for k,o in s: bpy.data.objects.remove(o)
        for k,q in keep.items():
            if q: q.name=k
    bpy.data.objects['canal'].data.uv_layers.active=bpy.data.objects['canal'].data.uv_layers['uv']; bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(W_+'canal_u.blend')); json.dump(J,open(OUT+'canal.json','w'),separators=(',',':'))
elif A[0]=='bake':      # bake canal:sky,sun town:all probes=64 32
    opn('canal_u.blend')
    for j in A[1:-1]:
        if j=='fast': continue
        if j.startswith('probes'): probes(int(j[7:] or 64)); continue
        n,l=j.split(':'); bakepart(n,LAY[n] if l=='all' else l.split(','),int(A[-1]))
