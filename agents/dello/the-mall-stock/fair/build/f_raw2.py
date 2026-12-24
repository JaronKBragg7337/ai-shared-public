from f_common import *
def R(path,names,tag,**k): reset(); o=only(path,names); raw(o,tag,**k)
for i in (1,3,4,6): R(TREE+'assets/world.glb',['present_p%02d'%i],'p%02d'%i)
reset(); o=only(TREE+'santa/sleigh.glb',['reindeer'])
bm=bmesh.new(); bm.from_mesh(o[0].data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<1.2],context='VERTS'); bm.to_mesh(o[0].data); bm.free(); raw(o,'deerhead',view=(-1.3,-1,.2))
reset(); o=only(TREE+'santa/sleigh.glb',['sleigh','sleigh_lantern']); raw(o,'sleighback',view=(1.0,1.5,.9)); raw(o,'sleightop',view=(-.5,-1.0,1.6))
