# small repairs on the finished outside model, without drawing its light again:
# the flat wreaths go (real ones hang there now), and the white boards of the barricades take their light from the open orange stripe beside it instead of from under it
# blender -b --python build/mend_out.py [-- look]
import bpy,sys,os,math,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import numpy as np
SRC=H+'/kept/out.before-1040.glb'; DST=H+'/../site/mall/assets/core/out.glb'; LOOK='look' in sys.argv
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=SRC); O=[o for o in bpy.context.scene.objects if o.type=='MESH']; W=[]
for o in O:
    me=o.data; n=len(me.polygons); mats=[m.name.split('.')[0] for m in me.materials]
    if LOOK: print('OBJ',o.name,n,mats,[u.name for u in me.uv_layers],[(c.name,c.domain,c.data_type) for c in me.color_attributes],{k:o[k] for k in o.keys()},o.parent and o.parent.name)
    if 'vc' not in mats or not me.color_attributes: continue
    X=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',X); X=(np.array(o.matrix_world)[:3,:3]@X.reshape(-1,3).T).T+np.array(o.matrix_world)[:3,3]
    V=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',V); ca=me.color_attributes[0]; C=np.empty(len(ca.data)*4,np.float32); ca.data.foreach_get('color',C); C=C.reshape(-1,4)[:,:3]; C=C if ca.domain=='CORNER' else C[V]
    mi=np.empty(n,np.int32); me.polygons.foreach_get('material_index',mi); I=V.reshape(-1,3); T=X[I]; c=C.reshape(-1,3,3).mean(1); N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); A=np.linalg.norm(N,axis=1)/2; N=N/(2*A[:,None]+1e-12); M=T.mean(1); vc=mi==mats.index('vc')
    near=lambda a,t:np.abs(c-np.array(a)).max(1)<t
    # wreath: dark green in the shade .020/.070/.034 times .8 to 1.4, small, at chest height; and its bow
    g=c[:,1]/.070; green=vc&(g>.78)&(g<1.42)&(np.abs(c[:,0]-.020*g)<.004)&(np.abs(c[:,2]-.034*g)<.004)&(M[:,2]>1.2)&(M[:,2]<2.05)&(A<.02); bow=vc&near((.52,.018,.016),.02)&(M[:,2]>1.1)&(M[:,2]<1.6)&(A<.02)
    # gather by place
    pts=M[green]; cl=[]
    for p in pts:
        for q in cl:
            if np.hypot(*(q[0][:2]-p[:2]))<.5: q[1].append(p); break
        else: cl.append([p,[p]])
    gone=np.zeros(n,bool)
    for q0,L in cl:
        P=np.array(L)
        if len(P)<40: continue
        ctr=(P.min(0)+P.max(0))/2; d=np.linalg.norm(M-ctr,axis=1); s=(green|bow)&(d<.62); gone|=s; nn=N[green&(d<.62)]; W.append([o.name,*np.round(ctr,3).tolist(),int(s.sum()),np.round(nn.mean(0),2).tolist()])
    # barricades
    uv=me.uv_layers[1]; U=np.empty(len(uv.data)*2,np.float32); uv.data.foreach_get('uv',U); U=U.reshape(-1,3,2)
    white=vc&near((.80,.79,.76),.012)&(A>.1)&(np.abs(N[:,2])<.05); org=np.where(vc&near((.80,.13,.008),.02)&(A>.004)&(np.abs(N[:,2])<.05))[0]; k=0
    for f in np.where(white)[0]:
        d=np.linalg.norm(M[org]-M[f],axis=1)+(N[org]@N[f]<.9)*99+np.abs(M[org][:,2]-M[f][2])*3; j=org[np.argmin(d)]
        if d.min()<1.2: U[f]=U[j].mean(0); k+=1
    if k: uv.data.foreach_set('uv',U.reshape(-1).astype(np.float32)); 
    print('MEND',o.name,'white faces',k,'orange',len(org),'wreath faces',int(gone.sum()))
    if gone.any():
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in np.where(gone)[0]],context='FACES'); bm.to_mesh(me); bm.free()
for w in W: print('WREATH',w)
json.dump(W,open(H+'/wreaths.json','w'))
if not LOOK:
    kw=dict(filepath=DST,export_format='GLB',use_selection=False,export_yup=True,export_extras=True,export_apply=False,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_cameras=False,export_lights=False,export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=14,export_draco_normal_quantization=9,export_draco_texcoord_quantization=13,export_draco_color_quantization=9)
    bpy.ops.export_scene.gltf(**kw); print('WROTE',os.path.getsize(DST),'was',os.path.getsize(SRC))
