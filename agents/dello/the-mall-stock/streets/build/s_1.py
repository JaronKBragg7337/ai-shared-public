import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *
def pickl(o,lod): return [q for q in o if lod in q.name or (q.parent and lod in q.parent.name)]
def tree(f,pc,grow=1.3,lod='LOD1',jit=.0):
    def g(id):
        import random; r=random.Random(5); o=dull(flatten(pickl(load(LIB+f+'.glb'),lod)),.9); j=join(o,'tree'); me=j.data; li=[i for i,m in enumerate(me.materials) if 'leaves' in m.name or 'needles' in m.name][0]; me.materials[li]=pic('cards',DW+'src/'+pc,.75,alpha=True)
        bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); L=[q for q in bm.faces if q.material_index==li]; seen=set(); n=0; lo=np.min([v.co[:] for q in L for v in q.verts],0); hi=np.max([v.co[:] for q in L for v in q.verts],0); mid=Vector((lo+hi)/2); half=Vector((hi-lo)/2)
        for q in L:
            if q in seen: continue
            st=[q]; isl=[]
            while st:
                a=st.pop()
                if a in seen: continue
                seen.add(a); isl.append(a); st+=[b for e in a.edges for b in e.link_faces if b not in seen and b.material_index==li]
            V={v for a in isl for v in a.verts}; c=sum((v.co for v in V),Vector())/len(V); n+=1; R=Matrix.Rotation(r.uniform(-jit,jit),3,'Z')@Matrix.Rotation(r.uniform(-jit,jit),3,'X')
            if jit:   # a round, slightly lumpy crown: cards spread evenly over a dome, faces outward, some inside so it isn't hollow
                i=n-1; u=(i*.7548777+.02)%1; th=math.acos(1-1.72*u); az=i*.5698403*math.tau+r.uniform(-.2,.2); d=Vector((math.sin(th)*math.cos(az),math.sin(th)*math.sin(az),math.cos(th))); lump=1+.16*math.sin(az*2.0+1.3)*math.sin(th)+.10*math.sin(th*4+az); kk=(r.uniform(.40,.62) if i%5==4 else r.uniform(.74,.88))*lump; c2=mid+Vector((d.x*half.x,d.y*half.y,d.z*half.z*(1.0 if d.z>0 else .80)))*kk
                nm=sum((f.normal*f.calc_area() for f in isl),Vector()); nm=nm.normalized() if nm.length>1e-6 else Vector((0,0,1)); w=(Vector((d.x/half.x,d.y/half.y,d.z/half.z)).normalized()+Vector((r.uniform(-.45,.45),r.uniform(-.45,.45),r.uniform(-.1,.45)))).normalized(); R=Matrix.Rotation(r.uniform(0,6.28),3,w)@nm.rotation_difference(w).to_matrix()
            else: c2=c
            for v in V: v.co=c2+(R@(v.co-c))*grow
        bm.to_mesh(me); bm.free(); print('CARDS',id,n)
        finish(id,[j],size=1024,shelf=512,ao=.35,ao_dist=.5,alpha=True,shared='cards',view=(-.9,-1.5,.12))
    return g
def cabin(id):
    o=dull(flatten(pickl(load(LIB+'cabin.glb'),'LOD1')),.8); j=join(o,'cabin'); z=sorted({round(v.co.z,3) for v in j.data.vertices}); g=max(((b-a),a,b) for a,b in zip(z,z[1:]) if a>z[-1]*.8); print('CULL gap',g)
    for v in j.data.vertices:
        if v.co.z>g[1]+.001: v.co.z-=g[0]-.004
    display(id,[j],'Log Cabin',6,size=2048,shelf=640)
def grass(id): finish(id,dull(flatten(pickl(load(LIB+'grass_clump.glb'),'LOD0')),.75),size=512,shelf=256,alpha=True,ao=.3)
def rocks(id):
    obs=[]; n=N(M_('lich')); p=n.pos(); a=n.noise(p,3,8,.7); b=n.noise(p,60,4,.7); c=n.ramp(a,(.32,(.10,.095,.088)),(.5,(.20,.19,.175)),(.68,(.32,.305,.28))); c=n.mix(c,n.ramp(b,(.3,.72),(.7,1.12)),1,'MULTIPLY'); g=n.t.nodes.new('ShaderNodeNewGeometry'); x=n.t.nodes.new('ShaderNodeSeparateXYZ'); n.t.links.new(g.outputs['Normal'],x.inputs[0]); f=n.math('MULTIPLY',n.ramp(x.outputs[2],(.45,0),(.85,1)),n.ramp(n.noise(p,7,6,.7),(.42,0),(.52,1))); c=n.mix(c,n.mix((.16,.20,.05),(.36,.37,.20),n.noise(p,40,3)),n.math('MULTIPLY',f,.8)); n.bs('Base Color',c); n.bs('Roughness',.93)
    for i,(x,y,r) in enumerate(((-.9,.2,20),(.72,.35,100),(.05,-.75,-30),(1.3,-.55,60))):
        o=flatten(pickl(load(LIB+'rock_0%d.glb'%(i+1)),'LOD0')); lo,hi=ext(o); c=(lo+hi)/2; k=(1.45,1.05,.7,.5)[i]/max(hi-lo); flatten(o,Matrix.Translation((x,y,-.05*k))@Matrix.Rotation(math.radians(r),4,'Z')@(Matrix.Rotation(math.radians(80),4,'X') if i==3 else Matrix.Identity(4))@Matrix.Scale(k,4)@Matrix.Translation((-c[0],-c[1],-lo[2])))
        for q in o:
            q.data.transform(q.matrix_world); q.matrix_world=Matrix.Identity(4); q.data.materials.clear(); q.data.materials.append(bpy.data.materials['lich'])
            for tt,ss,st in (('VORONOI',.55,.30),('CLOUDS',.16,.05)): t=bpy.data.textures.new('t',tt); t.noise_scale=ss; m=q.modifiers.new('d','DISPLACE'); m.texture=t; m.strength=st*(1.45,1.05,.7,.5)[i]; m.texture_coords='GLOBAL'; m.mid_level=.5
            m=q.modifiers.new('dc','DECIMATE'); m.ratio=.45
            bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bm.to_mesh(q.data); bm.free(); act(q)
            for md in list(q.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
            q.data.transform(Matrix.Translation((0,0,-min(v.co.z for v in q.data.vertices)-.05*(1.45,1.05,.7,.5)[i])))
        obs+=o
    for q in obs:   # flat undersides, so they sit
        for v in q.data.vertices: v.co.z=max(0,v.co.z)
    [bpy.ops.object.select_all(action='DESELECT') for _ in (0,)]; [(act(q),bpy.ops.object.shade_smooth_by_angle(angle=math.radians(28))) for q in obs]; finish(id,obs,size=1024,shelf=448,ao_dist=.5)
IT={'broadleaf-tree':tree('broadleaf_01','leaf_1.png',1.45,jit=.5),'broadleaf-tree-tall':tree('broadleaf_02','leaf_2.png',1.5,jit=.5),'autumn-tree':tree('broadleaf_03','leaf_3.png',1.45,jit=.5),'pine-tree':tree('pine_01','needle_1.png',1.25),'pine-tree-small':tree('pine_02','needle_1.png',1.25),'grass-clump':grass,'field-rocks':rocks,'log-cabin-model':cabin}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_1.jpg')
