# castle aisle, batch 4: the seven people of the Kingdom, dressed and with their skin, hair and cloth baked into one picture each
import sys,os,inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kk import *
import shelf,bmesh
from tailor import *; from tailor import _join
PP='C:/Users/lilli/Projects/heartbeat-observatory/lab/kingdom/assets/people/'
KIT={'wool':(TX+'rough_linen.webp',.95,0),'linen':(TX+'rough_linen.webp',.9,0),'velvet':(TX+'velour_velvet.webp',.82,0),'fur':(TX+'curly_teddy_natural.webp',1,0),'leather':(TX+'brown_leather.webp',.58,0),'mail':(TX+'mail_diff.jpg',.42,.85),'gold':(None,.3,1),'steel':(None,.34,1),'parchment':(None,.9,0),'wax':(None,.5,0)}
def base(n): return n.split('.')[0]
def paper(m,img,rough,metal,dye=(1,1,1),vc=True):
    """a material: picture x the figure's own colours x a dye"""
    m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); out=nt.nodes.new('ShaderNodeOutputMaterial'); b=nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(b.outputs[0],out.inputs[0]); s=None
    def mul(a,bb):
        x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.clamp_result=False; x.inputs[0].default_value=1; nt.links.new(a,x.inputs[6])
        if hasattr(bb,'links'): nt.links.new(bb,x.inputs[7])
        else: x.inputs[7].default_value=(*bb,1)
        return x.outputs[2]
    if img: t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img,check_existing=True); s=t.outputs[0]
    if vc: v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'; s=mul(s,v.outputs[0]) if s else v.outputs[0]
    if s is None: b.inputs['Base Color'].default_value=(*dye,1)
    else: nt.links.new(mul(s,dye),b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; m['done']=1; m['kk']=1; return m
def grown(who,frame=0):
    """the figure standing in his own pose, one object per material"""
    reset(); bpy.ops.import_scene.gltf(filepath=PP+who+'.glb'); rig=next(o for o in bpy.data.objects if o.type=='ARMATURE'); near=next(o for o in bpy.data.objects if o.type=='MESH' and '_near' in o.name)
    info={k:(list(rig[k]) if hasattr(rig[k],'to_list') else rig[k]) for k in rig.keys()}; bpy.context.scene.frame_set(frame); return rig,near,info
def settle(near):
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(near.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg); me.transform(near.matrix_world); o=bpy.data.objects.new('body',me); bpy.context.scene.collection.objects.link(o)
    for q in list(bpy.data.objects):
        if q.name!=o.name: bpy.data.objects.remove(q)
    bpy.context.view_layer.update(); act(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT')
    P=[q for q in bpy.context.scene.objects if q.type=='MESH' and len(q.data.polygons)]
    for q in P:
        k=q.data.polygons[0].material_index; m=q.data.materials[k]; q.name=base(m.name); q.data.materials.clear(); q.data.materials.append(m)
        for p in q.data.polygons: p.material_index=0
        if q.data.color_attributes: q.data.color_attributes[0].name='c'
    return {q.name.split('.')[0]:q for q in P}
def eyes_pic(iris):
    """the source iris is red: give it a natural colour"""
    from hashlib import md5; f=MADE+'eyes_%s.png'%md5(str(iris).encode()).hexdigest()[:6]
    if not os.path.exists(f):
        import subprocess; subprocess.run(['python','-c',"import sys,numpy as np; from PIL import Image; a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float); c=np.array(eval(sys.argv[3])); s=np.clip((a[...,0]-1.9*a[...,1]-12)/30,0,1)[...,None]; L=a[...,:1]*.9+18; o=a*(1-s)+L*c*s; Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(sys.argv[2])",PP+'eyes.webp',f,str(iris)],check=True)
    return f
def alpha_of(img,blur=0,gain=1):
    im=bpy.data.images.load(img,check_existing=True); w,h=im.size; a=np.array(im.pixels[:],np.float32).reshape(h,w,4)[...,3]
    for _ in range(blur): a=(a+np.roll(a,1,0)+np.roll(a,-1,0)+np.roll(a,1,1)+np.roll(a,-1,1))/5
    return np.clip(a*gain,0,1)
def cut(o,A,thr=.45,sub=1):
    """turn see-through hair cards into real edges: every triangle is trimmed along the line where the hair stops"""
    me=o.data; me.calc_loop_triangles(); uvl=me.uv_layers[0].data; ca=me.color_attributes['c'] if 'c' in me.color_attributes else None; h,w=A.shape; out=[]
    def al(uv): x=uv[0]%1*w-.5; y=uv[1]%1*h-.5; i,j=int(math.floor(x)),int(math.floor(y)); fx,fy=x-i,y-j; g=lambda a,b:A[min(max(b,0),h-1),min(max(a,0),w-1)]; return g(i,j)*(1-fx)*(1-fy)+g(i+1,j)*fx*(1-fy)+g(i,j+1)*(1-fx)*fy+g(i+1,j+1)*fx*fy
    def corner(l): lp=me.loops[l]; p=me.vertices[lp.vertex_index].co; u=uvl[l].uv; c=(ca.data[l].color if ca.domain=='CORNER' else ca.data[lp.vertex_index].color) if ca else (1,1,1,1); return np.array([*p,*u,*c[:3]])
    for t in me.loop_triangles:
        T=[[corner(l) for l in t.loops]]
        for _ in range(sub): T=[q for a,b,c in T for ab,bc,cc in [((a+b)/2,(b+c)/2,(c+a)/2)] for q in ([a,ab,cc],[ab,b,bc],[cc,bc,c],[ab,bc,cc])]
        F=[[(v,al(v[3:5])-thr) for v in q] for q in T]
        if all(d>0 for q in F for _,d in q): out.append([corner(l) for l in t.loops]); continue
        for q in F:
            r=[]
            for i in range(3):
                (a,da),(b,db)=q[i],q[(i+1)%3]
                if da>0: r.append(a)
                if (da>0)!=(db>0): r.append(a+(b-a)*(da/(da-db)))
            if len(r)>2: out.append(r)
    k=bpy.data.meshes.new(o.name+'_cut'); V=[v[:3] for r in out for v in r]; n=0; Fc=[]
    for r in out: Fc.append(list(range(n,n+len(r)))); n+=len(r)
    k.from_pydata(V,[],Fc); u=k.uv_layers.new(name='UVMap'); c=k.color_attributes.new('c','FLOAT_COLOR','CORNER'); q=np.array([v for r in out for v in r],np.float32); u.data.foreach_set('uv',q[:,3:5].ravel()); c.data.foreach_set('color',np.concatenate([q[:,5:8],np.ones((len(q),1),np.float32)],1).ravel()); k.materials.append(me.materials[0]); o.data=k
    bm=bmesh.new(); bm.from_mesh(k); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00004); bm.to_mesh(k); bm.free(); [setattr(p,'use_smooth',True) for p in k.polygons]; print('CUT',o.name,len(out)); return o
def zone(o,f):
    a=o.data.attributes.new('zone','INT','FACE'); u=o.data.uv_layers[0].data
    a.data.foreach_set('value',np.array([f(p,u) if callable(f) else f for p in o.data.polygons],np.int32))
BOOST={0:1,1:1.35,2:3.0,3:1.7,4:3.2,5:3.0,6:1.7,7:1.5}; KEEP=(1,2,3,4,5)
def _copy(me):
    z=np.empty(len(me.polygons),np.int32); me.attributes['zone'].data.foreach_get('value',z); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',lt); lz=np.repeat(z,lt); a=np.empty(len(me.loops)*2,np.float32); b=a.copy(); me.uv_layers['uv'].data.foreach_get('uv',a); me.uv_layers['atlas'].data.foreach_get('uv',b); a,b=a.reshape(-1,2),b.reshape(-1,2); k=np.isin(lz,KEEP); b[k]=a[k]+lz[k][:,None]*3; me.uv_layers['atlas'].data.foreach_set('uv',b.ravel())
def _boost(me):
    z=np.empty(len(me.polygons),np.int32); me.attributes['zone'].data.foreach_get('value',z); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',lt); lz=np.repeat(z,lt); b=np.empty(len(me.loops)*2,np.float32); me.uv_layers['atlas'].data.foreach_get('uv',b); b=b.reshape(-1,2); b*=np.array([BOOST[i] for i in range(8)],np.float32)[lz][:,None]; me.uv_layers['atlas'].data.foreach_set('uv',b.ravel())
def own_finish():
    s=inspect.getsource(shelf.finish); a="bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale();"; assert a in s; E="bpy.ops.object.mode_set(mode='%s');"; s=s.replace(a,E%'OBJECT'+" _copy(me);"+E%'EDIT'+" bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale();"+E%'OBJECT'+" _boost(me);"+E%'EDIT'+" bpy.ops.uv.select_all(action='SELECT');").replace('def finish(','def finish_fig('); shelf.__dict__.update(_copy=_copy,_boost=_boost); exec(s,shelf.__dict__); return shelf.__dict__['finish_fig']
finish_fig=own_finish()
def shots(path,obs,views):
    """quick pictures of the raw figure: views = (look-at z, distance, height of the camera, angle, lens)"""
    scn=bpy.context.scene; shelf.gpu(); scn.cycles.samples=24; w=scn.world or bpy.data.worlds.new('w'); scn.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.60,.58,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
    l=bpy.data.lights.new('s','SUN'); l.energy=2.4; l.angle=.3; so=bpy.data.objects.new('s',l); so.rotation_euler=(math.radians(50),0,math.radians(-35)); scn.collection.objects.link(so); cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); scn.collection.objects.link(co); scn.camera=co; scn.render.resolution_x=scn.render.resolution_y=560; scn.render.resolution_percentage=100; scn.render.image_settings.file_format='JPEG'; scn.view_settings.view_transform='AgX'
    for i,(z,d,h,a,le) in enumerate(views): p=Vector((math.sin(math.radians(a))*d,-math.cos(math.radians(a))*d,h)); co.location=p; co.rotation_euler=(Vector((0,0,z))-p).to_track_quat('-Z','Y').to_euler(); cam.lens=le; scn.render.filepath=path%i; bpy.ops.render.render(write_still=True)
WHO={ # name: iris, wool dye, hair colour change
 'king':dict(iris=(.55,.62,.66),brow_cut=(3,3.2,.22)),'chancellor':dict(iris=(.50,.55,.58),browcol=(.16,.14,.125),kind=.002),'marshal':dict(iris=(.62,.44,.26)),'clerk':dict(iris=(.50,.60,.52)),'miller':dict(iris=(.55,.62,.66)),'goodwife':dict(iris=(.56,.42,.26),kind=.006,browcol=(.10,.062,.04),wool=(1.36,)*3),'labourer':dict(iris=(.60,.44,.27))}
def dress(who):
    d=WHO[who]; rig,near,info=grown(who); print('INFO',who,{k:str(v)[:160] for k,v in info.items()}); P=settle(near); print('PARTS',{k:len(o.data.polygons) for k,o in P.items()}); tint=[float(v) for v in info['hair_tint']][:3] if info.get('hair_tint') is not None else [1,1,1]
    for k,o in P.items():
        m=o.data.materials[0]
        if k.startswith('skin'): paper(m,PP+k+'.webp',.6,0)
        elif k=='eyes': paper(m,eyes_pic(d['iris']),.12,0)
        elif k=='brows': info['brow_cut']=d.get('brow_cut',(1,1.7,.3)); paper(m,None,.85,0,d.get('browcol',(.055,.034,.022)),vc=False)
        elif k.startswith('hair'): paper(m,PP+k+'.webp',.74,0,tint)
        else: f,r,me=KIT[k]; paper(m,f,r,me,tuple(v*(1+.9*me) for v in (d.get('wool',(1,1,1)) if k=='wool' else (1,1,1))))
    # the tailor's work
    if who=='king':       # his cape is its own garment
        act(P['velvet']); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0001); bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT'); Q=[q for q in bpy.context.selected_objects if q.type=='MESH']; Q=[q for q in bpy.context.scene.objects if q.name.split('.')[0]=='velvet']
        blue=[q for q in Q if (lambda m:m[2]>m[0])(np.median(np.array([x.color[:3] for x in q.data.color_attributes['c'].data]),0))]; red=[q for q in Q if q not in blue]; j=lambda q:q[0] if len(q)==1 else _join(q); P['cape']=j(blue); P['velvet']=j(red); P['cape'].name='cape'; P['velvet'].name='velvet'; print('-- cape',len(P['cape'].data.polygons),'robe',len(P['velvet'].data.polygons))
    sk=next(o for k,o in P.items() if k.startswith('skin')); CL=[k for k in P if k in('wool','linen','velvet','cape','fur','mail','leather')]; b=tree([sk])
    for k in CL:
        if k in('wool','velvet','cape','mail','linen') and len(P[k].data.polygons)>600: weld(P[k]); lighten(P[k],.62)
    if who=='marshal': halves(P['wool'])
    top=[k for k in ('wool','velvet','linen') if k in P]; bl=belt(P,[P[k] for k in top if k!='linen' or who not in('goodwife','miller')]+([P['linen']] if who in('goodwife','miller') else []))
    fc=collar(P,None) if 'fur' in P else []; CL=[k for k in CL if k in P]; LY=pieces([P[k] for k in CL]); hi=sum(v.co.z for v in P['eyes'].data.vertices)/len(P['eyes'].data.vertices)+.02; who=='chancellor' and round_cap(P['wool'],hi+.02,out=[o for k,o in P.items() if k.startswith(('skin','hair'))]); P['brows'].data.transform(Matrix.Identity(4)); soften_brows(P['brows'],sk,d.get('kind',.004))
    for k in CL: hem(P[k],b,layers=LY,**{'fur':dict(r=.0065,rounds=14,fringe=.4,clear=.006,step=1,lift=.007,over=('velvet','cape','wool'),turn=.024,reach=.012),'mail':dict(r=.0030,rounds=16,least=40,high=hi,bind=(P['leather'].data.materials[0],(.42,.34,.30)) if 'leather' in P else None),'linen':dict(r=.0026,rounds=26,back=-.12,step=2,least=40,high=hi,reach=.010),'leather':dict(r=.0022,rounds=8),'cape':dict(r=.0034,rounds=14,over=('velvet',),lift=.009)}.get(k,dict(r=.0030,rounds=12,over=('mail',) if who=='marshal' else ())))
    for q in (bl or [])+fc:
        k='belt' if 'belt' not in P else 'belt%d'%len(P); q.name=k; P[k]=q; [q.data.uv_layers.remove(a) for a in list(q.data.uv_layers)[1:]]
    undress(sk,[P[k] for k in CL]); lighten(sk,.70); who in('marshal','goodwife','labourer') and under(sk,hi-.16,P['mail'] if 'mail' in P else P['linen'])
    if who=='king': P['gold']=crown(P['gold'],P['gold'].data.materials[0]); paper(P['gold'].data.materials[0],None,.26,1)
    return P,info
def peep(who):
    P,info=dress(who); hz=max((<email>).z for o in P.values() for v in o.data.vertices); e=P['eyes'].data.vertices; ez=sum(v.co.z for v in e)/len(e); print('TALL',hz,'eyes',ez)
    for k,o in P.items():
        if k=='brows': cut(o,alpha_of(PP+'brows_%s.webp'%info['brows'],*info['brow_cut'][:2]),info['brow_cut'][2],1)
        elif k.startswith('hair'): cut(o,alpha_of(PP+k+'.webp',1),.4,1)
    shots(TMP+'/look/raw_%s_%%d.jpg'%who,list(P.values()),[(.90,3.3,1.2,-20,55),(ez-.03,1.0,ez,-18,70),(1.12,1.6,1.25,-25,70)])
def fig(who):
    def f(id):
        P,info=dress(who); obs=[]
        for k,o in P.items():
            if k=='brows': cut(o,alpha_of(PP+'brows_%s.webp'%info['brows'],*info['brow_cut'][:2]),info['brow_cut'][2],1); zone(o,5)
            elif k.startswith('hair'): cut(o,alpha_of(PP+k+'.webp',1),.4,1); zone(o,3)
            elif k.startswith('skin'): zone(o,lambda p,u: 2 if sum(u[l].uv[0] for l in p.loop_indices)/len(p.loop_indices)>.63 and .13<sum(u[l].uv[1] for l in p.loop_indices)/len(p.loop_indices)<.83 else 1)
            elif k=='eyes': zone(o,4)
            elif k in('gold','steel','mail'): zone(o,6 if k!='mail' else 0)
            else: zone(o,0)
            obs.append(o)
        finish_fig(id,obs,size=1536,shelf=640,uv_angle=52,ao=.6,ao_dist=.14,view=(-.55,-1.6,.18))
    return f
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    if a and a[0]=='peep': [peep(w) for w in (a[1:] or WHO)]
    else: run({'kingdom-'+n:fig(w) for n,w in (('king','king'),('chancellor','chancellor'),('marshal','marshal'),('royal-clerk','clerk'),('miller','miller'),('goodwife','goodwife'),('labourer','labourer'))})
