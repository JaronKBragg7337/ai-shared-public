from f_mats import *
from f_park import load
import w_common as W
from f_coupe import thin,split
CS='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/mall_wheels/src/coupe.glb'
A=load(CS); W.turn(A,180); bpy.context.view_layer.update(); o=next(q for q in A if q.name.startswith('body')); 
mn=lambda o:o.data.materials[o.data.polygons[0].material_index].name.split('.')[0] if len(o.data.polygons) else ''
for q in split(o):
    if mn(q)!='paint': continue
    q.data=q.data.copy(); q.data.transform(q.matrix_world); q.matrix_world=Matrix.Identity(4)
    def show(t):
        bm=bmesh.new(); bm.from_mesh(q.data); bm.normal_update(); print('NOTE ==',t,len(bm.faces))
        for f in bm.faces:
            c=f.calc_center_median()
            if c.x<-.9 and .93<c.y<1.16 and .5<c.z<.72: print('NOTE',[tuple(round(a,3) for a in v.co) for v in f.verts],'n',tuple(round(a,2) for a in f.normal),'open',sum(len(e.link_faces)==1 for e in f.edges),'twisted',sum(not e.is_contiguous for e in f.edges if len(e.link_faces)==2))
        bm.free()
    show('original'); weld(q,2e-4); show('welded'); thin(q,.74); show('thinned')
