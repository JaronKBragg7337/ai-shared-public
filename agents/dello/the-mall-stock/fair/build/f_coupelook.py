from f_mats import *
import shelf
from mathutils.bvhtree import BVHTree
o=next(q for q in shelf.load(shelf.SITE+'get/summit-sports-coupe.glb') if q.name.startswith('body')); M=o.matrix_world; V=[<email> for v in o.data.vertices]; F=[tuple(p.vertices) for p in o.data.polygons]; T=BVHTree.FromPolygons(V,F); uv=o.data.uv_layers[0].data
from mathutils.interpolate import poly_3d_calc
im=next(n.image for n in o.data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE' and 'Base' in ''.join(l.to_socket.name for l in n.outputs[0].links)+n.image.name or n.type=='TEX_IMAGE' and any(l.to_socket.name=='Base Color' for l in n.outputs[0].links)); w,h=im.size; px=np.array(im.pixels[:]).reshape(h,w,4); print('NOTE',im.name,w,h)


for y,z in((1.04,.61),(1.03,.612),(1.05,.60),(1.0,.61),(1.04,.66)):
    x=-3
    for k in range(4):
        h_,n,f,d=T.ray_cast(Vector((x,y,z)),Vector((1,0,0)))
        if f is None: break
        p=o.data.polygons[f]; W_=poly_3d_calc([V[q] for q in p.vertices],h_); u=sum(uv[l].uv[0]*a for l,a in zip(p.loop_indices,W_)); v=sum(uv[l].uv[1]*a for l,a in zip(p.loop_indices,W_)); c=px[min(h-1,int(v*h)),min(w-1,int(u*w))][:3]
        print('NOTE',(y,z),'layer',k,'x',round(h_.x,3),'face',f,[tuple(round(q,3) for q in V[a]) for a in F[f]],'n',tuple(round(q,2) for q in o.data.polygons[f].normal),'corner n',[tuple(round(q,2) for q in o.data.corner_normals[l].vector) for l in p.loop_indices],'c',tuple(round(float(q),2) for q in c)); x=h_.x+.0005
