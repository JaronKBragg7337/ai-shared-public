# find the safety-glasses lens in each person: its corners in the clothing picture
import bpy,sys,json,math
from collections import defaultdict
out={}
A=sys.argv[sys.argv.index('--')+1:]
for f in A[1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f); res=[]
    for o in [o for o in bpy.data.objects if o.type=='MESH']:
        me=o.data; uv=me.uv_layers[0].data if me.uv_layers else None
        if not uv: continue
        W=o.matrix_world; key={}; vid=[]
        for v in me.vertices:
            c=<email>; vid.append(key.setdefault((round(c.x,4),round(c.y,4),round(c.z,4)),len(key)))
        P={}
        for v in me.vertices: P[vid[v.index]]=<email>
        par=list(range(len(key)))
        def fnd(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        for p in me.polygons:
            q=[vid[i] for i in p.vertices]
            for b in q[1:]: par[fnd(b)]=fnd(q[0])
        G=defaultdict(list)
        for p in me.polygons: G[fnd(vid[p.vertices[0]])].append(p)
        for g,ps in G.items():
            ids={vid[i] for p in ps for i in p.vertices}; zs=[P[i].z for i in ids]; xs=[P[i].x for i in ids]; ys=[P[i].y for i in ids]
            h=max(zs)-min(zs); w=max(xs)-min(xs)
            if 20<=len(ps)<=26 and .025<h<.045 and .09<w<.2 and min(zs)>1.3:
                res.append(dict(faces=len(ps),h=round(h,4),w=round(w,4),z=round(min(zs),3),tris=[[[round(uv[l].uv.x,5),round(uv[l].uv.y,5),round((P[vid[me.loops[l].vertex_index]].z-min(zs))/h,3),round((P[vid[me.loops[l].vertex_index]].x-(min(xs)+max(xs))/2)/w*2,3)] for l in p.loop_indices] for p in ps]))
    out[f]=res; print('LENS',f.split('/')[-1],[(r['faces'],r['h'],r['w'],r['z']) for r in res])
json.dump(out,open(A[0],'w'))
