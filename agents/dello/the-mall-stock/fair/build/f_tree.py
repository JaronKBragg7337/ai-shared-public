from f_atlas import *
def bigtree(id):
    """the tree from the game: every bough where it stood, each on fewer triangles; the ornaments and the star; small warm lights"""
    A=load(TREE+'assets/world.glb'); T,OR,ST=(bpy.data.objects[n] for n in('big_tree','tree_ornaments','tree_star')); r=random.Random(5); print(len(A))
    SW={'red':((150,14,22),.22,.55,0),'gold':((222,170,74),.24,.9,0),'silver':((205,212,220),.2,.95,0),'blue':((28,64,150),.22,.6,0),'star':((255,214,120),.3,.3,.9),'warm':((255,206,128),.4,0,1),'iron':((40,40,42),.5,.6,0),'dark':((14,26,16),1,0,0),'bark':((70,52,38),.95,0,0)}
    im=next(x for x in bpy.data.materials['fir'].node_tree.nodes if x.type=='TEX_IMAGE').image; im.filepath_raw=TMP+'/fir.png'; im.file_format='PNG'; im.save(); im=next(x for x in bpy.data.materials['trunk'].node_tree.nodes if x.type=='TEX_IMAGE').image; im.filepath_raw=TMP+'/trunk.png'; im.file_format='PNG'; im.save(); sheetpics('bigtree',SHEET,TMP+'/fir.png',TMP+'/trunk.png',json.dumps(SW),1.12)
    me=T.data; uvl=me.uv_layers[0].data; names=[m.name for m in me.materials]; V_=[];F=[];U=[];N=[]
    def poly(P,uv,n=None):
        if n:
            q=[Vector(p) for p in P]; a=sum(((q[j]-q[0]).cross(q[j+1]-q[0]) for j in range(1,len(q)-1)),Vector())
            if a.dot(sum((Vector(x) for x in n),Vector()))<0: P,uv,n=list(P)[::-1],list(uv)[::-1],list(n)[::-1]
        i=len(V_); V_.extend(tuple(p) for p in P); F.append(tuple(range(i,i+len(P)))); U.extend(uv); N.extend(n or [None]*len(P))
    # islands by shared vertices (after welding same place + same uv the file keeps them as they were)
    par=list(range(len(me.vertices)))
    def fd(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for p in me.polygons:
        for a in p.vertices[1:]: par[fd(a)]=fd(p.vertices[0])
    vuv={}; mat={}
    for p in me.polygons:
        for li in p.loop_indices: v=me.loops[li].vertex_index; vuv[v]=tuple(uvl[li].uv); mat[v]=p.material_index
    G={}
    for v in vuv: G.setdefault(fd(v),[]).append(v)
    def nrm(p): q=Vector((p.x,p.y,0)); q=q.normalized() if q.length>1e-3 else Vector((0,0,1)); return tuple((q*.75+Vector((0,0,.66))).normalized())
    tips=[]; kinds={}; miss=[]
    for g in G.values():
        n=names[mat[g[0]]]; kinds[n]=kinds.get(n,0)+1; P=[me.vertices[v].co for v in g]
        if n in('fir','fir_fin'):
            us=[vuv[v][0] for v in g]; u0,u1=min(us),max(us); um=(u0+u1)/2; vs=sorted({round(vuv[v][1],3) for v in g}); lo,hi=vs[0],vs[-1]
            if n=='fir_fin': continue
            L=[];C=[];R=[]
            for v in g:
                a,b=vuv[v]; (L if a<u0+(u1-u0)*.2 else R if a>u1-(u1-u0)*.2 else C).append((b,me.vertices[v].co.copy(),a))
            zz=sum(me.vertices[v].co.z for v in g)/len(g)
            if min(len(L),len(C),len(R))<2: miss.append(round(zz,1)); continue
            if zz<8 and r.random()<.19: continue
            sh=-.5 if u0>.45 and r.random()<.55 else 0
            at=lambda S,t:min(S,key=lambda q:abs(q[0]-(lo+(hi-lo)*t))); rows=[[at(S,t) for S in(L,C,R)] for t in ((0,.5,1))]
            for a,b in zip(rows,rows[1:]):
                for i in(0,1): Q=[a[i],a[i+1],b[i+1],b[i]]; poly([q[1] for q in Q],[leafuv(q[2]+sh,q[0]) for q in Q],[nrm(q[1]) for q in Q])
            e=max(C,key=lambda q:q[1].xy.length); tips.append((e[1],e[1]-min(C,key=lambda q:q[1].xy.length)[1]))
        elif n=='needles_dark':
            for f in me.polygons:
                if fd(f.vertices[0])==fd(g[0]): zt=max(me.vertices[v].co.z for v in g); poly([Vector((me.vertices[v].co.x*(.45 if zt>10 else .8),me.vertices[v].co.y*(.45 if zt>10 else .8),me.vertices[v].co.z-(.35 if me.vertices[v].co.z>10.8 else 0))) for v in f.vertices],[swuv(SW,'dark')]*len(f.vertices))
    print('NOTE',kinds,len(F),'missed',len(miss),miss[:30])
    for i in range(46):                 # small boughs close the top
        t=i/45; z=8.9+2.25*t; a=i*2.399; L_=.95*(1-t)**.8+.20; W_=L_*.42; d=Vector((math.cos(a),math.sin(a),.05+.95*t)).normalized(); sd=Vector((-math.sin(a),math.cos(a),0)); up=sd.cross(d); up=up if up.z>0 else -up; b=Vector((0,0,z-.1)); x0=.5 if r.random()<.5 else 0
        rows=[(b+d*L_*q-Vector((0,0,.16*q*q*(1-t))),q) for q in(0,.5,1)]
        for (p,q),(p2,q2) in zip(rows,rows[1:]):
            for s0,s1 in((-1,0),(0,1)): Q=[(p+sd*W_*s0-up*abs(s0)*.10*W_,x0+.25+.21*s0,q),(p+sd*W_*s1-up*abs(s1)*.10*W_,x0+.25+.21*s1,q),(p2+sd*W_*s1-up*abs(s1)*.10*W_,x0+.25+.21*s1,q2),(p2+sd*W_*s0-up*abs(s0)*.10*W_,x0+.25+.21*s0,q2)]; poly([x[0] for x in Q],[leafuv(x[1],.01+.97*x[2]) for x in Q],[nrm(x[0]) for x in Q])
    # trunk
    k=11; 
    for j in range(5):
        z0,z1=j*2.3,min((j+1)*2.3,11.2); R0,R1=(.36*(1-z/12)+.03+(.10 if z<.1 else 0) for z in(z0,z1))
        for i in range(k):
            a,b=i/k*math.tau,(i+1)/k*math.tau; P=[Vector((math.cos(t)*q,math.sin(t)*q,z)) for t,q,z in((a,R0,z0),(b,R0,z0),(b,R1,z1),(a,R1,z1))]; uu=[(i/k*.18+.003,.01),((i+1)/k*.18+.003,.01),((i+1)/k*.18+.003,.165),(i/k*.18+.003,.165)]; poly(P,uu,[tuple(Vector((p.x,p.y,0)).normalized()) for p in P])
    def ball_(c,rad,sw,seg=6,rg=4):
        u=swuv(SW,sw); W=lambda e,t:Vector((math.cos(e)*math.cos(t),math.cos(e)*math.sin(t),math.sin(e)))
        for j in range(rg):
            e0,e1=-math.pi/2+math.pi*j/rg,-math.pi/2+math.pi*(j+1)/rg
            for i in range(seg):
                a,b=i/seg*math.tau,(i+1)/seg*math.tau; q=[W(e0,a),W(e0,b),W(e1,b),W(e1,a)]
                if j==0: q=[q[0],q[2],q[3]]
                elif j==rg-1: q=q[:3]
                poly([c+x*rad for x in q],[u]*len(q),[tuple(x) for x in q])
    # ornaments: read each ball's place and size, build a lighter ball
    om=OR.data; on=[m.name for m in om.materials]; bm=bmesh.new(); bm.from_mesh(om); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); seen=set(); nb=0
    for v in bm.verts:
        if v in seen: continue
        st=[v]; seen.add(v); g=[]
        while st:
            a=st.pop(); g.append(a)
            for e in a.link_edges:
                b=e.other_vert(a)
                if b not in seen: seen.add(b); st.append(b)
        if len(g)<40: continue
        P=np.array([tuple(q.co) for q in g]); c=(P.min(0)+P.max(0))/2; rad=float((P.max(0)-P.min(0)).max())/2; c[0]*=.93; c[1]*=.93; ball_(Vector(c),rad*1.5,on[v.link_faces[0].material_index][4:],*((10,6) if c[2]<2.6 else (6,4))); nb+=1
    # lights on the bough tips
    r.shuffle(tips); nl=0
    for p,d in tips:
        if nl>=170: break
        c=p-d.normalized()*r.uniform(.05,.5)+Vector((0,0,.05)); s=.032; u=swuv(SW,'warm'); X=[Vector(q)*s for q in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1.5),(0,0,-1))]; nl+=1
        for i in range(4):
            for z in(4,5): q=[X[i],X[(i+1)%4],X[z]] if z==4 else [X[(i+1)%4],X[i],X[z]]; poly([c+x for x in q],[u]*3)
    sm=ST.data; sn=[m.name for m in sm.materials]
    for f in sm.polygons: poly([sm.vertices[v].co for v in f.vertices],[swuv(SW,'star' if sn[f.material_index]=='star' else 'iron')]*len(f.vertices))
    m2=bpy.data.meshes.new(id); m2.from_pydata(V_,[],F); ul=m2.uv_layers.new(name='uv'); ul.data.foreach_set('uv',np.array(U,np.float32).ravel()); m2.update(); fl=[p.normal.copy() for p in m2.polygons]; NN=[]; i=0
    for p in m2.polygons:
        for li in p.loop_indices: NN.append(N[li] or tuple(fl[p.index]))
    [setattr(p,'use_smooth',True) for p in m2.polygons]; m2.normals_split_custom_set(NN); J=bpy.data.objects.new(id,m2); bpy.context.scene.collection.objects.link(J)
    print('NOTE balls',nb,'lights',nl); emit(id,J,'bigtree',shelf=640,q=52,view=(-.9,-1.5,.12))
run({'tree-christmas-tree':bigtree})
