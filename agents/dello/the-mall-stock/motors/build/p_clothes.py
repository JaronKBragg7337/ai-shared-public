# Second batch of clothes and hair (12/23): seven outfits, the tilted fedora, four short haircuts. MakeHuman system assets (CC0); pictures cleaned by p_cloth_paint.py (run that first).
from m_scans import *
CL=os.environ['MALL_TMP']+'/cloth/'
def hem(o,w=.0035,up=.013):
    """turn every open edge of the cloth inward, so sleeves, collars and hems have a thickness and a clean inside"""
    bm=bmesh.new(); bm.from_mesh(o.data); bm.normal_update(); B=[e for e in bm.edges if e.is_boundary]; V={v for e in B for v in e.verts}; nor={v:v.normal.copy() for v in V}; inn={}
    for v in V:
        d=sum(((f.calc_center_median()-v.co).normalized() for f in v.link_faces),Vector()); d-=nor[v]*d.dot(nor[v]); inn[v]=d.normalized() if d.length>1e-6 else Vector((0,0,0))
    pos={v:v.co.copy() for v in V}; src={v:v for v in V}; E=B
    for a,b in ((w,0),(w*1.5,up)):
        r=bmesh.ops.extrude_edge_only(bm,edges=E)['geom']; nv=[g for g in r if isinstance(g,bmesh.types.BMVert)]; S_=set(nv)
        for v in nv:
            old=next((e.other_vert(v) for e in v.link_edges if e.other_vert(v) not in S_ and e.other_vert(v) in src),None)
            if old is None: continue
            s=src[old]; src[v]=s; v.co=pos[s]-nor[s]*a+inn[s]*b
        E=[g for g in r if isinstance(g,bmesh.types.BMEdge) and g.is_boundary]
    bmesh.ops.recalc_face_normals(bm,faces=[]) if 0 else None; bm.to_mesh(o.data); bm.free(); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
def unbutton(o,u,v,r):
    """leave out the loose button: a flat disc that sticks up over the hem"""
    bm=bmesh.new(); bm.from_mesh(o.data); L=bm.loops.layers.uv[0]; k=[f for f in bm.faces if all(math.hypot(l[L].uv.x-u,l[L].uv.y-v)<r for l in f.loops)]; print('NOTE button',len(k)); bmesh.ops.delete(bm,geom=k,context='FACES'); bmesh.ops.delete(bm,geom=[v_ for v_ in bm.verts if not v_.link_faces],context='VERTS'); bm.to_mesh(o.data); bm.free()
def rim_of(bm):
    """the open edge of the biggest piece of a haircut (loose strands do not count)"""
    left=set(bm.verts); best=[]
    while left:
        q=[left.pop()]; c=[q[0]]
        while q:
            for e in q.pop().link_edges:
                for w in e.verts:
                    if w in left: left.discard(w); q.append(w); c.append(w)
        best=c if len(c)>len(best) else best
    return [v.co.copy() for v in best if v.is_boundary]
def foot(b,neck,drop):
    """the turned stand, with a wider ring that is closed on top so the neck sits in wood"""
    P=[v.co for v in b.data.vertices if v.co.z<neck+.012]; cx,cy=(min(p.x for p in P)+max(p.x for p in P))/2,(min(p.y for p in P)+max(p.y for p in P))/2; r=max(math.hypot(p.x-cx,p.y-cy) for p in P); k=K('foot'); k.tex('oak',(1.05,.92,.78)); z=neck; k.lathe([(0,z-drop),(.095,z-drop),(.100,z-drop+.008),(.098,z-drop+.020),(.060,z-drop+.034),(.026,z-drop+.050),(.022,z-.050),(.034,z-.030),(r*1.05,z-.012),(r*1.09,z+.002),(r*1.06,z+.009),(r*1.00,z+.009),(r*.90,z+.005),(0,z+.005)],cx,cy,seg=32); return k.build()
def close_in(o,b,flat_=.022,rise=.35,low=.0012):
    """hair that stands off at its rim is laid against the head: close to the rim it may stand 1.5 mm off, further in more and more, so nobody looks into a black gap"""
    from mathutils.bvhtree import BVHTree; from mathutils.kdtree import KDTree
    bpy.context.view_layer.update(); T=BVHTree.FromPolygons([v.co for v in b.data.vertices],[list(p.vertices) for p in b.data.polygons]); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0002); R_=rim_of(bm); K_=KDTree(len(R_)); [K_.insert(p,i) for i,p in enumerate(R_)]; K_.balance(); M={}
    P0={v:v.co.copy() for v in bm.verts}
    def want(p0):
        """where this point should stand: never inside the head, near the rim hardly off it"""
        s_=K_.find(p0)[2]; p,n,_,d=T.find_nearest(p0); h=(p0-p).dot(n); cap=low+rise*max(0,s_-flat_); d=d if h>0 else -d; t=min(max(d,low),cap); return p+n*t if abs(t-d)>1e-6 and d<.05 else p0
    M={v:want(v.co)-v.co for v in bm.verts}
    for _ in range(3): M={v:(M[v]*2+sum((M[e.other_vert(v)] for e in v.link_edges),Vector()))/(2+len(v.link_edges)) for v in M}      # even it out so the strands stay smooth
    for v,e in M.items(): v.co+=e
    for v in bm.verts:
        p,n,_,d=T.find_nearest(v.co); h=(v.co-p).dot(n)
        if h<low: v.co=p+n*low
        elif K_.find(P0[v])[2]<.012 and h>low*1.6: v.co=p+n*low*1.6
    print('NOTE laid in',len(R_),round(max((v.co-P0[v]).length for v in P0),4)); bm.to_mesh(o.data); bm.free()
def hair(h,who='male_generic',dy=0,rim=False,view=(-.75,-1.5,.2),tm=5200):
    """a short cut on a head form: rims laid in, and the head drawn in wherever it would show through"""
    def f(id):
        o=mh('hair/%s/%s.obj'%(h,h),'hair',dy,'hair/%s/%s_diffuse.png'%(h,h)); seethrough(o); z=.545 if who[0]=='f' else .69; b=head_stand(who,[],z); rim and close_in(o,b,*(rim if isinstance(rim,tuple) else ())); lo,hi=bounds([b]); l2,h2=bounds([o]); c=Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,z+(hi[2]-z)*.55)); tuck_in(b,o,max(z+.015,l2[2]-.01),.004,c,(.007 if isinstance(rim,tuple) else .024) if rim else 0); fo=foot(b,z,.13); rk_materials(); print('NOTE',id,tris(o),l2,h2,lo,hi); finish(id,[o,b,fo],size=1024,shelf=352,tris_max=tm,view=view,alpha=True,ao=.5,ao_dist=.05)
    return f
def wear(cl,pic,who='male_generic',shoe=None,view=(-.55,-1.6,.2),tm=9200,sh=512,rough=.86,drop=None):
    def f(id):
        c=mh('clothes/%s/%s.obj'%(cl,cl),'cloth',0); m=new_mat('cl_'+cl); n=N(m); t=n.new('TexImage'); t.image=bpy.data.images.load(CL+pic+'.png'); n.done(t.outputs[0],rough); c.data.materials.append(m); C=[c]; drop and unbutton(c,*drop)
        if shoe: C.append(mh('clothes/%s/%s.obj'%(shoe,shoe),'shoe',0,'clothes/%s/%s_diffuse.png'%(shoe,shoe)))
        b=body(who,C); hem(c); lo,hi=bounds(C+[b]); print('NOTE',id,lo,hi,[tris(o) for o in C+[b]]); [clean([o]) for o in C]; finish(id,[*C,b,plate(float(lo[2]))],size=2048,shelf=sh,tris_max=tm,view=view,ao=.55,ao_dist=.10)
    return f
def tuck_in(b,o,z0,gap=.007,c=None,rim=0):
    """draw the head in wherever it would come through what it wears"""
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); T=BVHTree.FromPolygons([<email> for v in o.data.vertices],[list(p.vertices) for p in o.data.polygons]); lo,hi=bounds([b]); c=c or Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,z0+.01)); n=0
    from mathutils.kdtree import KDTree
    bm=bmesh.new(); bm.from_mesh(o.data); R_=rim_of(bm); bm.free(); K_=KDTree(max(1,len(R_))); [K_.insert(p,i) for i,p in enumerate(R_)]; K_.balance()
    for v in b.data.vertices:
        if v.co.z>z0:
            d=v.co-c; L=d.length; h=T.ray_cast(c,d.normalized())
            if h[0] is not None and h[3]<L+gap and not (rim and K_.find(h[0])[2]<rim): v.co=c+d.normalized()*max(.01,h[3]-gap); n+=1
    b.data.update(); print('NOTE tucked',n)
def tilted(id):
    """the same hat pushed to one side, in brown"""
    o=mh('clothes/fedora_cocked/fedora_cocked.obj','hat',float(os.environ.get('HATDY','.73')),None); m=new_mat('felt'); n=N(m); t=n.new('TexImage'); t.image=bpy.data.images.load(PK+'clothes/fedora_cocked/fedora_diffuse.png'); n.done(n.mix(1,t.outputs[0],(.92,.60,.38),'MULTIPLY'),.9); o.data.materials.append(m); hem(o,.002,.006)
    b=head_stand('male_generic',[],.69); tuck_in(b,o,.845,.008); fo=foot(b,.69,.13); rk_materials(); print('NOTE hat',bounds([o]),bounds([b])); finish(id,[o,b,fo],size=1024,shelf=512,tris_max=5200,view=(-1.0,-1.4,.3),ao=.55,ao_dist=.05)
if __name__=='__main__':
    M='male_casualsuit0'; Fm='female_generic'
    run({'outfit-blue-tee':wear('female_casualsuit01','tee-jeans-w',Fm),'outfit-red-tee-shorts':wear('female_casualsuit02','tee-shorts-w',Fm,drop=(483.5/615,1-265/615,24/615)),'outfit-training':wear('female_sportsuit01','sport-w',Fm),
     'outfit-green-longsleeve':wear(M+'2','long-sleeve',shoe='shoes04'),'outfit-striped-shirt':wear(M+'3','striped-shirt',shoe='shoes03'),'outfit-mustard-tee':wear(M+'4','tee-mustard',shoe='shoes01'),'outfit-heartbeat-tee':wear(M+'6','white-tee',shoe='shoes04'),
     'outfit-green-jacket':wear(M+'5','green-jacket',shoe='shoes01'),
     'fedora-tilted':tilted,'wig-short-messy':hair('short01',rim=(.006,1.4,.0028)),'wig-short-brown':hair('short02',rim=True),'wig-short-auburn':hair('short03','female_generic',rim=True),'wig-short-slick':hair('short04',dy=.93,rim=True)})
