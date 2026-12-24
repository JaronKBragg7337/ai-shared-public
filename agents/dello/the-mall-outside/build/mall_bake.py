B=G['hall']; CUR[0]='hall'
with corner(2): post('guard',2.1,27.2,40)
with side(3,UP): post('cleaner',-1.5,19.6,90)
# finish: build the meshes, bake three lights apart (sky, sun, lamps), write everything
objs={}; 
for n,g in G.items(): objs[n]=g.build(); objs[n].name=n
stand_ins()
print('BUILT',{n:sum(len(p.vertices)-2 for p in o.data.polygons) for n,o in objs.items()},'slots',len(SLOT),'seats',len(SEAT),'solids',len(SOLID),'signs',len(SIGN),'lamps',len(LAMPS),round(time.time()-T0,1),'s')
json.dump(dict(slots=SLOT,seats=SEAT,posts=POST,signs=SIGN,spots=SPOT,doors=DOOR,zones=ZONE,esc=WALKZ,edges=EDGE,solid=SOLID,runs=RUN,bays=BAY,frames=FRAME,ware=ware_info(),walk=walks(),raise_=RAISE),open(OUT+'mall.json','w'),separators=(',',':'))
MEAN={'terrazzo':(.62,.57,.49),'oak':(.27,.20,.13),'parquet':(.30,.16,.07),'plank':(.055,.035,.025),'concrete':(.30,.29,.27),'brick':(.15,.09,.07),'block':(.20,.18,.15),'roughwood':(.15,.12,.095),'marble':(.62,.60,.57),'tiles':(.55,.52,.46),'carpet':(.25,.25,.25),'funcarpet':(.033,.020,.052),'weave':(.25,.25,.25),'bark':(.10,.09,.05),'logend':(.25,.17,.09),'asphalt':(.07,.07,.07),'snow':(.78,.80,.84),'iron':(.4,.45,.42),'plaster':(.8,.76,.68),'sealed':(.42,.39,.345),'wfloor':(.36,.345,.32),'wbox':(.42,.30,.19),'byard':(.34,.34,.35)}
GLOW={'glow':((1,.84,.64),5),'cove':((1,.80,.56),4),'neonp':((1,.18,.75),9),'neona':((1,.45,.10),9),'neonb':((.35,.65,1),7),'neong':((.25,1,.70),7)}
glows=[]
for m in bpy.data.materials:
    n=m.name.split('.')[0]; m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF') or nt.nodes.new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value=.9; v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'
    if n in('glass','roofglass','glassfloor'):
        t=nt.nodes.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.90,.93,.93,1); nt.links.new(t.outputs[0],nt.nodes['Material Output'].inputs[0])
    elif n in GLOW: e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*GLOW[n][0],1); e.inputs[1].default_value=GLOW[n][1]; nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0]); glows.append((e,GLOW[n][1]))
    elif cast_material(m,n,nt,b): pass
    elif n in MEAN: x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[6].default_value=(*MEAN[n],1); nt.links.new(v.outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],b.inputs['Base Color'])
    else: nt.links.new(v.outputs[0],b.inputs['Base Color'])
W_=sc.world; W_.use_nodes=True; nt=W_.node_tree; bg=next((n for n in nt.nodes if n.type=='BACKGROUND'),None) or nt.nodes.new('ShaderNodeBackground'); wo=next((n for n in nt.nodes if n.type=='OUTPUT_WORLD'),None) or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],wo.inputs[0]); bg.inputs[0].default_value=(1,1,1,1)
SUND=Vector((-.36,-.60,.72)).normalized(); sl=bpy.data.lights.new('sun','SUN'); sl.energy=3.14159; sl.angle=.012; so=bpy.data.objects.new('sun',sl); so.rotation_euler=SUND.to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(so)
def light(which):
    bg.inputs[1].default_value=1.0 if which=='sky' else 0; so.hide_render=which!='sun'; [setattr(o,'hide_render',which!='lamp') for o in LAMPS]
    for e,s in glows: e.inputs[1].default_value=s if which=='lamp' else 0
def py(code,*a): import subprocess; subprocess.run(['python','-c',code,*map(str,a)],check=True)
def slivers(me,size,wt=None,need=float(os.environ.get('SLIVER','1.3' if FAST else '2.0'))):
    """thin and tiny pieces would fall between the dots of the light picture and stay black: give each at least a few dots"""
    n=len(me.loops); u=np.empty(n*2,np.float32); L=me.uv_layers['lm'].data; L.foreach_get('uv',u); u=u.reshape(-1,2); lv=np.empty(n,np.int32); me.loops.foreach_get('vertex_index',lv); P=list(range(len(me.polygons))); K={}; lp=np.empty(n,np.int32)
    def f(a):
        while P[a]!=a: P[a]=P[P[a]]; a=P[a]
        return a
    q=np.round(u*65536).astype(np.int64)
    for p in me.polygons:
        for l in range(p.loop_start,p.loop_start+p.loop_total): lp[l]=p.index; k=(lv[l],q[l,0],q[l,1]); o=K.setdefault(k,p.index); a,b=f(o),f(p.index); P[a]=b
    r=np.array([f(i) for i in range(len(P))])[lp]; I,inv=np.unique(r,return_inverse=True); lo=np.full((len(I),2),9.); hi=np.full((len(I),2),-9.); np.minimum.at(lo,inv,u); np.maximum.at(hi,inv,u); w=np.maximum(hi-lo,1e-7); real=(hi[:,0]>0)|(hi[:,1]>0); 
    g=np.ones(len(I)) if wt is None else np.array([wt(me.materials[me.polygons[i].material_index].name.split('.')[0],me.polygons[i].center) for i in I]); G2=np.repeat(g[:,None],2,1); G2[(g>2)[:,None]&(w>=w.max(1,keepdims=True))]=1.      # a long thin piece only gets wider
    w=w*G2; s=np.where(real[:,None],np.clip(need/size/w,1,400)*G2,1.); c=(lo+hi)/2; u=c[inv]+(u-c[inv])*s[inv]; L.foreach_set('uv',u.astype(np.float32).ravel()); print('SLIVERS',int((s.max(1)>1.01*g).sum()),'of',len(I))
def up_weight(n,c):
    """the thin white beams under the Greenhouse roof get more dots, or they look blotchy"""
    z=next(z for z in ZONE if z['id']=='garden'); x,y=c[0]-z['cx'],c[1]-z['cy']; a,b=math.cos(z['r']),math.sin(z['r'])
    return 9. if UP+3.95<c[2]<UP+4.19 and n=='vc' and abs(x*a+y*b)<3.8 and 0<y*a-x*b<12 else 1.
WEIGHT={'up':up_weight,'out':weight,'ware':ware_weight,'back':back_weight}; PACK=.0006; UNLIT={'glass','roofglass','glassfloor','glow','cove','neonp','neona','neonb','neong'}
def unwrap(ob,size):
    me=ob.data; me.uv_layers.new(name='lm'); me.uv_layers.active=me.uv_layers['lm']; act(ob); un=[i for i,m in enumerate(me.materials) if m.name.split('.')[0] in UNLIT]; z=np.zeros(len(me.loops)*2,np.float32); me.uv_layers['lm'].data.foreach_set('uv',z); [setattr(p,'select',p.material_index not in un) for p in me.polygons]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type='FACE'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=PACK,rotate=False)
    for i in range(2): bpy.ops.object.mode_set(mode='OBJECT'); slivers(me,size,WEIGHT.get(ob.name) if i==0 else None); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=PACK,rotate=ob.name in WEIGHT,rotate_method='CARDINAL')
    bpy.ops.object.mode_set(mode='OBJECT')
    u=np.empty(len(me.loops)*2,np.float32); me.uv_layers['lm'].data.foreach_get('uv',u); u=u.reshape(-1,2); ar=0.
    for p in me.polygons: q=u[p.loop_start:p.loop_start+p.loop_total]; ar+=abs(float(np.sum(q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1])))/2
    A3=sum(p.area for p in me.polygons if p.material_index not in un); print('UNWRAP',ob.name,'max',u.max().round(3),'used',round(ar,3),'cm per dot',round(100*math.sqrt(A3/max(ar,1e-6))/size,1),round(time.time()-T0,1),'s')
def bakes(ob,size,samples):
    me=ob.data; im=bpy.data.images.new('b_'+ob.name,size,size,float_buffer=True); nd=[]
    for m in me.materials: n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; [setattr(q,'select',False) for q in m.node_tree.nodes]; n.select=True; m.node_tree.nodes.active=n; nd.append((m,n))
    for w in('sky','sun','lamp'):
        light(w); act(ob); sc.cycles.samples=samples if w!='sun' else samples//2; sc.cycles.max_bounces=6; sc.cycles.diffuse_bounces=4; sc.cycles.transparent_max_bounces=16; sc.cycles.sample_clamp_indirect=4
        bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='lm',margin=6,use_clear=True); a=np.array(im.pixels[:],np.float32).reshape(size,size,4)[...,:3]; np.save(TMP+'/lm_%s_%s.npy'%(ob.name,w),a.astype(np.float16)); print('BAKED',ob.name,w,'mean',a.mean((0,1)).round(3),'p99',round(float(np.percentile(a,99)),2),round(time.time()-T0,1),'s',flush=True)
    for m,n in nd: m.node_tree.nodes.remove(n)
Sz={'hall':2048,'roof':1024,'low':2048,'up':2048,'out':2048,'ware':2048,'back':int(os.environ.get('BACKPIC','1024'))}
ONLY=[q for q in os.environ.get('MALL_ONLY','').split(',') if q] or list(objs)      # MALL_ONLY=hall,ware bakes just those parts; the others only stand in the light
if FAST: Sz={k:v//2 for k,v in Sz.items()}
for n,o in objs.items():
    if n not in ONLY: continue
    unwrap(o,Sz[n])
    if 'nobake' not in A: bakes(o,Sz[n],32 if FAST else 144)
    o.data.uv_layers.active=o.data.uv_layers['uv']; o.data.uv_layers['uv'].active_render=True
# light for things that move or sit on shelves: at many small points, how much of each light arrives from six sides
def probes():
    pts=[(s['x'],s['y'],s['z']+min(.45,s['t']*.5+.08)) for s in SLOT]; ns=len(pts); st=2.2
    inR=lambda x,y:max(x*math.cos(math.radians(TH(k)))+y*math.sin(math.radians(TH(k))) for k in range(5)); box=[(c,math.cos(-c[4]),math.sin(-c[4])) for c in SOLID]
    def blocked(x,y,z):
        for c,cs,sn in box:
            if c[5]<z<c[6]: dx,dy=x-c[0],y-c[1]; u,v=dx*cs-dy*sn,dx*sn+dy*cs
            else: continue
            if abs(u)<c[2] and abs(v)<c[3]: return True
        return False
    for lv in(0,1):
        for i in range(-62,45):
            for j in range(-44,45):
                x,y=i*st,j*st; r=inR(x,y); z=lv*UP+1.05; w=lv==0 and ware_ground(x,y); z=1.2 if w else z
                if r>35.5 and not(lv==0 and outside_ground(x,y)) and not w: continue
                if lv==1 and r<15.2: z=UP+1.05
                if not blocked(x,y,z): pts.append((x,y,z))
    v=[];f=[];e=.012; D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    for p in pts:
        for d in D:
            d=Vector(d); a=Vector((0,0,1)) if abs(d.z)<.5 else Vector((1,0,0)); s=a.cross(d).normalized()*e; t=d.cross(s).normalized()*e; c=Vector(p)+d*.02; i0=len(v); v+=[tuple(c-s-t),tuple(c+s-t),tuple(c+s+t),tuple(c-s+t)]; f.append((i0,i0+1,i0+2,i0+3))
    me=bpy.data.meshes.new('probe'); me.from_pydata(v,[],f); me.update(); ob=bpy.data.objects.new('probe',me); sc.collection.objects.link(ob); m=bpy.data.materials.new('probe'); m.use_nodes=True; me.materials.append(m); ca=me.color_attributes.new('p','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=ca; act(ob); res=[]; sc.render.bake.target='VERTEX_COLORS'
    for w,rg in(('sky',1.),('sun',1.),('lamp',4.)):
        light(w); sc.cycles.samples=64 if FAST else 512; bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='VERTEX_COLORS'); a=np.empty(len(me.loops)*4,np.float32); me.color_attributes['p'].data.foreach_get('color',a); a=(a.reshape(-1,4)[:,:3]@np.array([.3,.55,.15])).reshape(len(pts),6,4).mean(2); res.append(np.clip(np.sqrt(np.clip(a/rg,0,1))*255+.5,0,255).astype(np.uint8))
    sc.render.bake.target='IMAGE_TEXTURES'; open(OUT+'probes.bin','wb').write(np.array([len(pts),ns],np.uint32).tobytes()+np.array(pts,np.float32).tobytes()+np.stack(res,2).tobytes()); print('PROBES',len(pts),'of them shelves',ns,'mean',[r[:,4].mean().round(1) for r in res],round(time.time()-T0,1),'s'); bpy.data.objects.remove(ob)
if 'nobake' not in A: probes()
if 'nobake' not in A: import subprocess; print(subprocess.run([bpy.app.binary_path,'-b','--python',HERE+'/quiet.py','--',TMP],capture_output=True,text=True).stdout.count('QUIET'),'light pictures cleaned',flush=True)
if 'nobake' not in A: py("import runpy,sys; sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name='__main__')",HERE+'/lightpics.py',TMP,OUT)
yard_json(); gains(); ware_json(OUT+'ware.json')
for n,o in((n,o) for n,o in objs.items() if n in ONLY): export(OUT+n+'.glb',[o] if n!='out' else split_out(o))
print('MALL done',round(time.time()-T0,1),'s')
