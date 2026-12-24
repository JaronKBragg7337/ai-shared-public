# works the light directions out again for pieces whose flat boards look grey and glassy (thinning scrambled them). Nothing else in the file changes: same shape, same pictures.
# blender -b --python reshade.py -- <out folder or 'same'> <file.glb> ...      a file from .../get/ also does its little sister in .../assets/shelf/
import bpy,sys,os,math,json,struct
import numpy as np
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; a=a[:1]+[l.strip() for f in a[1:] for l in (open(f[1:]) if f[0]=='@' else [f])]
def js(f): b=open(f,'rb').read(); return json.loads(b[20:20+struct.unpack('<I',b[12:16])[0]])
def fix(f,o):
    bpy.ops.wm.read_factory_settings(use_empty=True); d=js(f); draco='KHR_draco_mesh_compression' in d.get('extensionsUsed',[]); im=d.get('images',[]); webp=any(q.get('mimeType')=='image/webp' for q in im)
    bpy.ops.import_scene.gltf(filepath=f); M=[q for q in bpy.context.scene.objects if q.type=='MESH']; note=''
    for q in M:
        me=q.data; nl=len(me.loops); np_=len(me.polygons); 
        if not np_: continue
        X=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',X); X=X.reshape(-1,3).astype('f8'); V=np.empty(nl,np.int32); me.loops.foreach_get('vertex_index',V); N=np.empty(nl*3,np.float32); me.corner_normals.foreach_get('vector',N); N=N.reshape(-1,3).astype('f8')
        if nl!=np_*3: note+=' not all triangles'; continue
        I=V.reshape(-1,3); c=np.cross(X[I[:,1]]-X[I[:,0]],X[I[:,2]]-X[I[:,0]]); A=np.linalg.norm(c,axis=1); u=c/(A[:,None]+1e-20); D=np.linalg.norm(X.max(0)-X.min(0))
        _,W=np.unique(np.round(X/D*4000).astype(int),axis=0,return_inverse=True); C=W.ravel()[V]; F=np.repeat(np.arange(np_),3); k=np.argsort(C,kind='stable'); C,F=C[k],F[k]; st=np.r_[0,np.flatnonzero(np.diff(C))+1]; cnt=np.diff(np.r_[st,nl]); rs,rc=np.repeat(st,cnt),np.repeat(cnt,cnt); bend=np.zeros(nl); same=np.zeros(nl); hold=np.zeros((nl,3)); ha=np.zeros(nl)
        for m_ in range(int(min(cnt.max(),40))):      # a face is flat when nothing of its own size bends away from it by 2 to 62 degrees: boards, boxes and rounded boxes are, pots and rods are not
            ok=m_<rc; fj=F[np.where(ok,rs+m_,0)]; t=(u[fj]*u[F]).sum(1); w=A[fj]*ok; bend+=w*((t>.47)&(t<.9994)); same+=w*(t>=.9994)
        flatc=np.empty(nl,bool); flatc[k]=bend<.12*same; flat=flatc.reshape(-1,3).all(1)&(A>1e-14); N=N.reshape(-1,3,3); lean=(N*u[:,None]).sum(2).min(1)<.985; bad=flat&lean; bk=bad[F]
        for m_ in range(int(min(cnt.max(),40))):      # the narrow rounded edge beside a mended face takes that face's direction where they meet
            ok=m_<rc; j_=np.where(ok,rs+m_,0); fj=F[j_]; t=(u[fj]*u[F]).sum(1); g_=ok&bk[j_]&(t>.47)&(A[fj]>4*A[F])&(A[fj]>ha); hold[g_]=u[fj][g_]; ha[g_]=A[fj][g_]
        N[bad]=u[bad][:,None]; G=np.empty((nl,3)); G[k]=hold; hs=np.empty(nl); hs[k]=ha; q_=(hs>0)&~np.repeat(bad,3); N=N.reshape(-1,3); N[q_]=G[q_]
        me.normals_split_custom_set([tuple(v) for v in N.reshape(-1,3)]); note+=' %d of %d'%(bad.sum(),np_)
    [z.select_set(True) for z in bpy.context.scene.objects]; os.makedirs(os.path.dirname(o),exist_ok=True)
    kw=dict(filepath=o,export_format='GLB',use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_image_format='AUTO',export_animations=False,export_cameras=False,export_lights=False,export_vertex_color='NONE',export_extras=False,export_copyright=d.get('asset',{}).get('copyright',''))
    if draco: kw.update(export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=13,export_draco_normal_quantization=8,export_draco_texcoord_quantization=12)
    s0=os.path.getsize(f); bpy.ops.export_scene.gltf(**kw)
    if d.get('asset',{}).get('extras'):      # keep the note that says its pictures are already saved small
        b=open(o,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; e=json.loads(b[20:20+L]); e['asset']['extras']=d['asset']['extras']; h=json.dumps(e,separators=(',',':')).encode(); h+=b' '*(-len(h)%4); r=b[20+L:]; open(o,'wb').write(b'glTF'+struct.pack('<II',2,20+len(h)+len(r))+struct.pack('<I',len(h))+b'JSON'+h+r)
    e=js(o); look=lambda z:sorted(json.dumps([m.get('alphaMode','OPAQUE'),m.get('doubleSided',False),[round(v,2) for v in m.get('pbrMetallicRoughness',{}).get('baseColorFactor',[1]*4)],[round(v,2) for v in m.get('emissiveFactor',[0]*3)],round(m.get('pbrMetallicRoughness',{}).get('metallicFactor',1),2),sorted(m.get('extensions',{}))]) for m in z.get('materials',[])); note+='' if look(d)==look(e) else ' LOOK DIFFERS %s %s'%(look(d),look(e)); print('RESHADE',os.path.basename(f),'draco' if draco else 'plain',s0//1024,'>',os.path.getsize(o)//1024,'KB nodes',len(d.get('nodes',[])),len(e.get('nodes',[])),'names same' if sorted(n.get('name','') for n in d['nodes'])==sorted(n.get('name','') for n in e['nodes']) else 'NAMES DIFFER','pictures',len(im),len(e.get('images',[])),{q.get('mimeType') for q in e.get('images',[])},'emis' if any('emissiveTexture' in m for m in d.get('materials',[]))==any('emissiveTexture' in m for m in e.get('materials',[])) else 'EMISSION DIFFERS',note)
for f in a[1:]:
    for g in (f,f.replace('/get/','/assets/shelf/')):
        try: fix(g,g if OUT=='same' else OUT+('/get/' if g==f else '/shelf/')+os.path.basename(g))
        except Exception as x: import traceback; print('RESHADE',traceback.format_exc()[-420:].replace(chr(10),' | ')); print('RESHADE FAILED',g,repr(x)[:200])
