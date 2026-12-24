# the boulders along the trail become rock: finer faces, broken shape, grain, and snow that lies over the shoulders. The light picture stays as it is.
# blender -b --python build/mend_rocks.py [-- look]
import bpy,bmesh,sys,os,math,shutil; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../the-mall/build/outside')
import numpy as np, o_layout as OL
from mathutils import noise,Vector
DST=H+'/../site/mall/assets/core/out.glb'; SRC=H+'/kept/out.before-rocks.glb'; LOOK='look' in sys.argv
if not os.path.exists(SRC): shutil.copyfile(DST,SRC)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=SRC)
SP=[]
for s,d,r in((47.6,4.3,.62),(48.3,5.3,.38),(53.2,-4.6,.66),(58.8,4.4,.74),(74.0,7.4,.8),(78.8,-3.4,.7)): x,y=OL.tpt(s,d); X,Y=OL.world(OL.TRAIL,x,y); SP.append((X,Y,OL.tground(s,d)-.12,r))
fb=lambda p,k,o=4:sum(noise.noise(p*k*2**i)*.5**i for i in range(o))
srgb=lambda c:(12.92*c if c<.0031308 else 1.055*max(0,c)**(1/2.4)-.055)
tot=0
for o in[o for o in bpy.context.scene.objects if o.type=='MESH']:
    me=o.data; names=[m.name.split('.')[0] for m in me.materials]; W=o.matrix_world
    if LOOK: print('OBJ',o.name,names,len(me.polygons))
    if o.name.split('.')[0] not in('out_trail','bank_trail'): continue
    bm=bmesh.new(); bm.from_mesh(me); hit=False; tag=bm.faces.layers.int.new('k'); cl=bm.loops.layers.color.active or bm.loops.layers.float_color.active
    for n,(X,Y,Z,r) in enumerate(SP):
        F=[]
        for f in bm.faces:
            c=<email>_center_median()
            if math.hypot(c.x-X,c.y-Y)<1.2*r and Z-.05<c.z<Z+1.02*r and all(math.hypot((<email>).x-X,(<email>).y-Y)<1.32*r for v in f.verts):
                m=names[f.material_index]; col=f.loops[0][cl] if cl else (0,0,0,0)
                rock=m=='vc' and .36<col[0]<.60 and abs(col[0]-col[2])<.06
                if LOOK: print('F',o.name,n,m,[round(float(v),2) for v in col],round(c.z-Z,2),'r',r) if m!='vc' and c.z-Z>.3*r else 0
                if rock or (m!='vc' and c.z-Z>.58*r): F.append(f)
        if not F: continue
        print('ROCK',n,o.name,len(F),{names[f.material_index] for f in F}); hit=True
        if LOOK: continue
        # one skin again, so no seam can open; then finer
        V=list({v for f in F for v in f.verts}); fs=set(F); snow=names[F[0].material_index]!='vc'
        for f in bm.faces: f[tag]=(2 if f[tag] else 0) if f not in fs else 1
        bmesh.ops.remove_doubles(bm,verts=V,dist=.004); F=[f for f in bm.faces if f[tag]==1]
        E=list({e for f in F for e in f.edges}); bmesh.ops.subdivide_edges(bm,edges=E,cuts=4 if not snow else 3,use_grid_fill=True,smooth=0)
        F=[f for f in bm.faces if f[tag]==1]; V=list({v for f in F for v in f.verts}); C=Vector((X,Y,Z+.35*r)); iW=W.inverted(); rim={v for v in V if any(f[tag]!=1 for f in v.link_faces) or v.is_boundary}
        def out(d):
            """how far the stone reaches this way: an egg, a few planes broken off it, and lumps. The same sum for the stone and for its snow, so they always meet"""
            h=math.hypot(d.x,d.y); R=1/math.sqrt((h/1.02)**2+(d.z/(.56 if d.z>0 else .95))**2); k=d+Vector((n*7.3,0,0))
            for i in range(6):
                a=n*1.7+i*1.13; b=.10+.5*((i*7+n)%5)/5; e=d.dot(Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))))
                if e>.3: R=min(R,(.80+.05*((i*3+n)%3))/e)
            return r*R*(1+.10*fb(k,1.3,2))
        for v in V:
            q=<email>-C; d=q.normalized(); R=out(d); k=d+Vector((n*7.3,0,0))
            if snow:
                # a soft pillow of its own shape that hangs a little over the stone's shoulder, lower in some places than in others
                egg=r/math.sqrt((math.hypot(d.x,d.y)/1.02)**2+(d.z/.60)**2)*(1+.05*fb(k,1.1,2)); on=v in rim
                p=C+d*(R+.06*r if on else max(.25*R+.75*egg+.03*r,R+.03*r if d.z<.55 else 0))
                if on: p.z-=.07*r+.10*r*fb(k,2.6,2)
            else: p=C+d*(R+r*.022*fb(k,5.5,3))
            v.co=iW@p
        bm.normal_update()
        for f in F:
            f.smooth=True
            if snow: continue
            for l in f.loops:
                p=<email>; k=(p-C)/r+Vector((n*7.3,0,0)); g=.72+.5*fb(k,2.2,4)+.22*noise.noise(k*19)+.25*max(0,noise.noise(k*4.+Vector((9,0,0))))
                lich=max(0,fb(k,3.1,3)-.22)*1.6; b=[.118*g,.112*g,.104*g]; b=[b[0]+lich*.05,b[1]+lich*.075,b[2]+lich*.03]; dust=max(0,(W.to_3x3()@l.vert.normal).z-.45)*1.5; b=[min(.9,c*(1-dust)+.55*dust) for c in b]; l[cl]=(*[srgb(c) for c in b],.96)
        tot+=len(F)
    if hit and not LOOK:
        for f in bm.faces: f[tag]=0 if not f[tag] else f[tag]
        bm.to_mesh(me); me.update()
        # these faces get their own round shading, everything else keeps the shading it had
        k=me.attributes['k'].data; N=[tuple(n.vector) for n in me.corner_normals]; acc={}
        mine=[p for p in me.polygons if k[p.index].value]
        for p in mine:
            for vi in p.vertices: acc[vi]=acc.get(vi,Vector())+p.normal*p.area
        for p in mine:
            for li in p.loop_indices: N[li]=tuple(acc[me.loops[li].vertex_index].normalized())
        me.normals_split_custom_set(N)
    bm.free()
print('FACES',tot)
if not LOOK:
    kw=dict(filepath=DST,export_format='GLB',use_selection=False,export_yup=True,export_extras=True,export_apply=False,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_cameras=False,export_lights=False,export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=14,export_draco_normal_quantization=9,export_draco_texcoord_quantization=13,export_draco_color_quantization=9)
    [o.data.attributes.remove(o.data.attributes['k']) for o in bpy.context.scene.objects if o.type=='MESH' and 'k' in o.data.attributes]; bpy.ops.export_scene.gltf(**kw); print('WROTE',os.path.getsize(DST),'was',os.path.getsize(SRC))
