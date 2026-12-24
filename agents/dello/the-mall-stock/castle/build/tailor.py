# finishing for the Kingdom's people: smooth cloth edges, hems turned in to the skin, a properly made crown, no skin where nobody can see it
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kk import *
import bmesh; from mathutils.bvhtree import BVHTree
def _lay(bm): return bm.loops.layers.uv.active,(bm.loops.layers.float_color.get('c') or bm.loops.layers.color.get('c'))
def _loops(bm):
    """the open edges of a cloth, walked into rings"""
    E={e for e in bm.edges if len(e.link_faces)==1}; out=[]
    while E:
        e=E.pop(); a,b=e.verts; L=[a,b]
        while True:
            n=next((q for q in L[-1].link_edges if q in E),None)
            if n is None: break
            E.discard(n); L.append(n.other_vert(L[-1]))
            if L[-1] is L[0]: break
        cl=L[-1] is L[0]
        if cl: L=L[:-1]
        out.append((L,cl))
    return out
def tree(obs):
    V=[];F=[]
    for o in obs: n=len(V); V+=[v.co.copy() for v in o.data.vertices]; F+=[[n+i for i in p.vertices] for p in o.data.polygons]
    return BVHTree.FromPolygons(V,F)
def unnormal(o):
    act(o); o.data.has_custom_normals and bpy.ops.mesh.customdata_custom_splitnormals_clear(); [setattr(p,'use_smooth',True) for p in o.data.polygons]
def pieces(obs):
    """every separate garment as its own tree, so edges can be kept outside the layer they lie on"""
    out=[]
    for o in obs:
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00012); seen=set()
        for f in bm.faces:
            if f in seen: continue
            st=[f]; seen.add(f); g=[]
            while st:
                a=st.pop(); g.append(a)
                for e in a.edges:
                    for b in e.link_faces:
                        if b not in seen: seen.add(b); st.append(b)
            if len(g)<20: continue
            ix={}; F=[[ix.setdefault(v,len(ix)) for v in a.verts] for a in g]; V=[v.co.copy() for v in ix]; out.append((o.name,BVHTree.FromPolygons(V,F),V))
        bm.free()
    return out
def hem(o,skin,r=.0035,rounds=14,turn=.016,least=14,clear=.003,step=2,fringe=0,bind=None,layers=(),lift=.0035,soft=.35,back=-.30,over=(),reach=.022,high=9):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00012); uv,cl=_lay(bm); T=[]; bm.normal_update()
    side={}       # for every point near another garment: which of them it lies on
    for v in bm.verts:
        for k,(nm,tr,V) in enumerate(layers):
            p,nn,_i,d=tr.find_nearest(v.co,.035)
            if p is None or d<1e-5: continue
            if nm in over and nm!=o.name and v.normal.dot(nn)>-.2: side.setdefault(v,[]).append(k)
            elif (v.co-p).dot(nn)>.0004 and v.normal.dot(nn)>.2: side.setdefault(v,[]).append(k)
    moved=set()
    for L,closed in _loops(bm):
        n=len(L)
        if n<least: continue
        rng=range(n) if closed else range(1,n-1)
        for k in range(rounds):
            for w in (.5,back):
                Q=[v.co.copy() for v in L]
                for i in rng: L[i].co=Q[i]+((Q[(i-1)%n]+Q[(i+1)%n])/2-Q[i])*w
        ring=set(L); near=set()
        for v in L:
            for e in v.link_edges: w=e.other_vert(v); (w not in ring) and near.add(w)
        for _ in range(4):
            M={w:sum((e.other_vert(w).co for e in w.link_edges),Vector())/len(w.link_edges) for w in near if len(w.link_edges)}
            for w,p in M.items(): w.co=w.co.lerp(p,soft)
        T.append((L,closed)); moved|=ring|near
    if over: moved|=set(side)
    for _ in range(3):
        for v in moved:
            if skin:
                p,nn,_i,d=skin.find_nearest(v.co,.03)
                if p is not None and (v.co-p).dot(nn)<clear: v.co=p+nn*clear
            for k in side.get(v,()):
                p,nn,_i,d=layers[k][1].find_nearest(v.co,.05)
                if p is not None and (v.co-p).dot(nn)<lift: v.co=p+nn*lift
    bm.normal_update()
    if bind: o.data.materials.append(bind[0])
    for L,closed in T:
        idx=list(range(0,len(L),step)); n=len(idx)
        if n<5: continue
        P=[L[i].co.copy() for i in idx]; N=[L[i].normal.copy() for i in idx]; info=[]
        for i,j in enumerate(idx):
            lp=L[j].link_loops[0]; info.append((lp[uv].uv.copy() if uv else Vector((0,0)),(tuple(bind[1])+(1,) if bind else tuple(lp[cl])) if cl else None))
        fr=[]; vote=0
        for i in range(n):
            t=(P[(i+1)%n]-P[i-1] if closed or 0<i<n-1 else P[1]-P[0] if i==0 else P[-1]-P[-2]).normalized(); a=(N[i]-t*N[i].dot(t)); a=a.normalized() if a.length>1e-5 else t.orthogonal().normalized(); b=t.cross(a); f_=L[idx[i]].link_faces[0].calc_center_median()-P[i]; vote+=1 if b.dot(f_)<0 else -1; fr.append((t,a,b))
        sg=1 if vote>=0 else -1; rings=[]
        for i in range(n):
            t,a,b=fr[i]; b=b*sg; q=P[i]-a*(turn if P[i].z>high or high==9 else turn*.35)+b*.001
            if skin:
                p,nn,_i,d=skin.find_nearest(P[i],.045 if P[i].z>high else reach)
                if p is not None: q=p-nn*.004
            rr=r*(1+(fringe*NZ.noise(P[i]*70) if fringe else 0)); rings.append([bm.verts.new(c) for c in (P[i]+a*rr*.7-b*rr*1.3,P[i]+a*rr*1.05+b*rr*.3,P[i]+b*rr*1.2,P[i]-a*rr*.9+b*rr*.4,q)])
        for i in range(n if closed else n-1):
            k=(i+1)%n; d=(P[k]-P[i]).length/.6
            for m in range(4):
                q=[(i,m),(k,m),(k,m+1),(i,m+1)]; q=q[::-1] if sg>0 else q
                f=bm.faces.new([rings[w][g] for w,g in q]); f.smooth=True
                if bind: f.material_index=len(o.data.materials)-1
                for l,(w,g) in zip(f.loops,q):
                    if uv: l[uv].uv=info[i][0]+Vector((d if w==k else 0,g*.012))
                    if cl: c=info[w][1]; l[cl]=tuple(x*(.6 if g==4 else 1.0) for x in c[:3])+(1,)
    bm.to_mesh(o.data); bm.free(); unnormal(o); return o
def halves(o,x=0.0):
    """a surcoat of two dyes, sewn at the middle: a clean seam instead of a smear"""
    bm=bmesh.new(); bm.from_mesh(o.data); uv,cl=_lay(bm); S={-1:[],1:[]}
    for f in bm.faces:
        c=f.calc_center_median().x-x
        if abs(c)>.08: S[1 if c>0 else -1].append([sum(l[cl][i] for l in f.loops)/len(f.loops) for i in range(3)])
    A={k:np.median(np.array(v),0) for k,v in S.items()}; bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(x,0,0),plane_no=(1,0,0),dist=.0005)
    for f in bm.faces:
        k=1 if f.calc_center_median().x>x else -1
        for l in f.loops:
            c=np.array(l[cl][:3]); s=c.mean()/max(1e-4,A[k].mean()); l[cl]=(*(A[k]*min(1.15,max(.55,s)) if abs(l.vert.co.x-x)>.10 else A[k]),1)
    bm.to_mesh(o.data); bm.free(); unnormal(o); print('-- two dyes',{k:v.round(3).tolist() for k,v in A.items()})
def undress(sk,cloth,far=.05,keep=2):
    """take away skin that is wholly under clothes, keeping a margin at every opening"""
    T=tree(cloth); bm=bmesh.new(); bm.from_mesh(sk.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00005); bm.normal_update(); C_={}
    for v in bm.verts:
        n=v.normal; t=n.orthogonal().normalized(); b=n.cross(t); D=[n]+[(n+(t*math.cos(a)+b*math.sin(a))*.9).normalized() for a in (0,1.57,3.14,4.71)]; C_[v]=all(T.ray_cast(v.co+n*.0005,d,far)[0] is not None for d in D)
    for _ in range(keep): C_={v:C_[v] and all(C_[e.other_vert(v)] for e in v.link_edges) for v in bm.verts}
    G=[f for f in bm.faces if all(C_[v] for v in f.verts)]; n0=len(bm.faces); bmesh.ops.delete(bm,geom=G,context='FACES'); bm.to_mesh(sk.data); bm.free(); unnormal(sk); print('-- skin',n0,'->',len(sk.data.polygons))
def crown(o,mat):
    """the King's crown again, at the same place and tilt: a rolled band, eight tapered points and a ball on each"""
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0002); seen=set(); G=[]
    for f in bm.faces:
        if f in seen: continue
        st=[f]; seen.add(f); g=set()
        while st:
            a=st.pop(); g|=set(a.verts)
            for e in a.edges:
                for b in e.link_faces:
                    if b not in seen: seen.add(b); st.append(b)
        G.append(np.array([tuple(v.co) for v in g]))
    G.sort(key=len,reverse=True); B=G[0]; cen=B.mean(0); _,_,vt=np.linalg.svd(B-cen); up=Vector(vt[2]); up=up if up.z>0 else -up; balls=[Vector(g.mean(0)) for g in G[1:] if len(g)>=6]; cen=Vector(cen); D=(B-np.array(cen)); h=<email>(up); R_=np.linalg.norm(D-np.outer(h,up),axis=1); r=float(R_.max())-.002; z0,z1=float(h.min()),float(h.max()); print('-- crown',len(balls),'points r',round(r,3),'band',round(z0,3),round(z1,3)); bm.free()
    x=up.orthogonal().normalized(); y=up.cross(x); M=Matrix((x,y,up)).transposed().to_4x4(); M.translation=cen; c=C('crown',44); gold=(.86,.52,.13)
    el=[Vector(((b-cen).dot(x),(b-cen).dot(y),(b-cen).dot(up))) for b in balls]; ex=max(abs(e.x) for e in el); ey=max(abs(e.y) for e in el)
    c.rev([(r-.006,z0+.002),(r-.001,z0-.001),(r+.003,z0+.002),(r+.003,z0+.007),(r,z0+.009),(r,z1-.009),(r+.003,z1-.007),(r+.003,z1-.002),(r-.001,z1+.001),(r-.006,z1-.002),(r-.004,(z0+z1)/2),(r-.006,z0+.002)],0,0,0,48,None,'gilt',col=gold)
    for e in el:
        a=math.atan2(e.y,e.x); H=e.z-z1; w=.030; n=5
        for s in (1,-1):       # outer and inner face of each point, curved with the band and hollowed at the sides
            rr=r+.0002-(0 if s>0 else .0028); g=[]
            for j in range(n+1): t=j/n; ww=w*(1-t)**1.5+.0022; g.append([Vector(((rr+.004*t)*math.cos(a+k*ww/r),(rr+.004*t)*math.sin(a+k*ww/r),z1-.002+t*(H-.002))) for k in (-1,-.5,0,.5,1)])
            c.tex('gilt',gold); ax=Vector((0,0,z1+.01))
            for j in range(n):
                for i in range(4): q=[g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]]; m=sum(q,Vector())/4; c.poly(q,away=Vector((m.x*(.5 if s>0 else 1.5),m.y*(.5 if s>0 else 1.5),m.z)))
        c.ball((r+.004)*math.cos(a),(r+.004)*math.sin(a),e.z,.0068,1,1,1,12,8,'gilt',gold)
    k=c.done(); [o_.data.transform(M) for o_ in k]
    k=k[0] if len(k)==1 else _join(k)
    for a in list(k.data.uv_layers)[1:]: k.data.uv_layers.remove(a)
    bpy.data.objects.remove(o); k.name='gold'; k.data.materials.clear(); k.data.materials.append(mat); [setattr(p,'material_index',0) for p in k.data.polygons]; return k
def _join(k):
    bpy.ops.object.select_all(action='DESELECT'); [q.select_set(True) for q in k]; bpy.context.view_layer.objects.active=k[0]; bpy.ops.object.join(); return k[0]
def weld(o):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0001); bm.to_mesh(o.data); bm.free(); unnormal(o)
def lighten(o,ratio):
    act(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=ratio; bpy.ops.object.modifier_apply(modifier='d')

def belt(P,under,buckle=True,h=.044,gap=.0045):
    """a proper belt where the ragged one was: same height, same tilt, lying on the cloth, with an iron buckle"""
    o=P['leather']; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00012); seen=set(); G=[]
    for f in bm.faces:
        if f in seen: continue
        st=[f]; seen.add(f); g=[]
        while st:
            a=st.pop(); g.append(a)
            for e in a.edges:
                for b in e.link_faces:
                    if b not in seen: seen.add(b); st.append(b)
        G.append(g)
    best=None
    for g in G:
        V=np.array([tuple(v.co) for v in {v for f in g for v in f.verts}]); lo,hi=V.min(0),V.max(0)
        if hi[0]-lo[0]>.28 and lo[2]>.75: best=(g,V)
    if not best: print('NOTE no belt'); bm.free(); return
    g,V=best; cl=bm.loops.layers.float_color.get('c') or bm.loops.layers.color.get('c'); col=tuple(np.median(np.array([l[cl][:3] for f in g for l in f.loops]),0)); bmesh.ops.delete(bm,geom=g,context='FACES'); bm.to_mesh(o.data); bm.free(); unnormal(o)
    cen=V.mean(0); _,_,vt=np.linalg.svd(V-cen); up=Vector(vt[2]); up=up if up.z>0 else -up; up=(up+Vector((0,0,1))).normalized(); x=(Vector((1,0,0))-up*up.x).normalized(); y=up.cross(x); cen=Vector(cen); T=tree(under); n=56; hs=(-h/2,-h*.17,h*.17,h/2); R=[]
    for i in range(n):
        a=i/n*math.tau; d=x*math.cos(a)+y*math.sin(a); rs=[]
        for q in hs:
            c=cen+up*q; m_=int(np.argmax((V-np.array(cen))@np.array(d)/np.linalg.norm(V-np.array(cen),axis=1))); r0_=abs(float((V[m_]-np.array(cen))@np.array(d))); s0=c+d*(r0_+.010); hit=T.ray_cast(s0,-d,.45)
            rs.append(min(r0_+.004,(hit[0]-c).dot(d)) if hit[0] is not None and (hit[0]-c).dot(d)>.05 else None)
        R.append(max([r for r in rs if r] or [0]))
    med=float(np.median([r for r in R if r])); R=[r or med for r in R]
    for _ in range(6): R=[max(R[i],(R[i-1]+R[(i+1)%n])/2) if _<3 else (R[i]*2+R[i-1]+R[(i+1)%n])/4 for i in range(n)]
    c=C('belt',61); c.tex('leather',tuple(col)); pf=[(-h/2,-.002),(-h/2-.0006,.0032),(-h/2+.004,.0050),(h/2-.004,.0050),(h/2+.0006,.0032),(h/2,-.002)]; pt=lambda i,k: cen+(x*math.cos(i/n*math.tau)+y*math.sin(i/n*math.tau))*(R[i%n]+gap+pf[k][1])+up*pf[k][0]
    for i in range(n):
        for k in range(5): q=[pt(i,k),pt(i+1,k),pt(i+1,k+1),pt(i,k+1)]; c.poly(q,away=cen+up*(-h*.2 if k==4 else h*.2 if k==0 else 0))
    if buckle:
        i=int(round(n*.75)); a=i/n*math.tau; d=x*math.cos(a)+y*math.sin(a); t=up.cross(d).normalized(); m=cen+d*(R[i]+gap+.0075); w,hh=.024,h*.62
        c.pipe([m+t*w+up*hh,m-t*w+up*hh,m-t*w-up*hh,m+t*w-up*hh,m+t*w+up*hh,m-t*w+up*hh*.99],.0036,6,'iron',(1.5,1.42,1.3)); c.pipe([m+t*w,m-t*w*1.05+d*.003],.0026,6,'iron',(1.5,1.42,1.3))
        e=[m-t*(w+.004)+d*-.001,m-t*(w+.045)-d*.006]        # the loose end tucked through
    return c.done()

def collar(P,mat,wide=.078,thick=.017):
    """a fur collar, laid fresh round the neck and over the shoulders of whatever he wears"""
    o=P['fur']; bm=bmesh.new(); bm.from_mesh(o.data); cl=bm.loops.layers.float_color.get('c') or bm.loops.layers.color.get('c'); top=max(v.co.z for v in bm.verts); G=[f for f in bm.faces if f.calc_center_median().z>top-.22]; zs=[v.co.z for f in G for v in f.verts]; lo,hi=min(zs),max(zs); col=tuple(np.median(np.array([l[cl][:3] for f in G for l in f.loops]),0)); bmesh.ops.delete(bm,geom=G,context='FACES'); left=len(bm.faces); bm.to_mesh(o.data); bm.free()
    if not left: bpy.data.objects.remove(P.pop('fur'))
    else: unnormal(o)
    sk=next(q for k,q in P.items() if k.startswith('skin')); z0=lo+.62*(hi-lo); V=np.array([tuple(v.co) for v in sk.data.vertices]); N_=V[(abs(V[:,2]-z0)<.014)&(np.hypot(V[:,0]-np.median(V[abs(V[:,2]-z0)<.014][:,0]),0)<.09)]; cen=(N_.min(0)+N_.max(0))/2; T=tree([P[k] for k in ('velvet','cape','wool') if k in P]); n=44; m=9; A=[i/n*math.tau for i in range(n)]; ang=np.arctan2(N_[:,1]-cen[1],N_[:,0]-cen[0]); rad=np.hypot(N_[:,0]-cen[0],N_[:,1]-cen[1]); print('-- neck',cen.round(3),rad.mean().round(3),'collar z',round(lo,3),round(hi,3))
    rin=[max([r for r,a in zip(rad,ang) if math.cos(a-b)>.94] or [rad.max()])+.007 for b in A]; 
    for _ in range(6): rin=[(rin[i-1]+rin[i]*2+rin[(i+1)%n])/4 for i in range(n)]
    B=np.full((n,m),np.nan)
    for i,a in enumerate(A):
        for j in range(m):
            r=rin[i]+wide*(1+.14*max(0,-math.sin(a)))*j/(m-1); h=T.ray_cast(Vector((cen[0]+math.cos(a)*r,cen[1]+math.sin(a)*r,hi+.03)),Vector((0,0,-1)),.4)
            if h[0] is not None and h[0].z>lo-.045 and h[1].z>.05: B[i,j]=h[0].z
        g=np.where(~np.isnan(B[i]))[0]
        if len(g): f=g[0]; sl=(B[i,min(f+1,m-1)]-B[i,f]) if f+1<m and not np.isnan(B[i,min(f+1,m-1)]) else 0; B[i,:f]=[B[i,f]-sl*.5*(f-j) for j in range(f)]
    for j in range(m):
        ok=np.where(~np.isnan(B[:,j]))[0]
        if len(ok): B[:,j]=np.interp(np.arange(n),np.concatenate([ok-n,ok,ok+n]),np.tile(B[ok,j],3))
    B=np.where(np.isnan(B),np.nanmedian(B),B)
    for _ in range(4): B[:,1:-1]=(B[:,:-2]+2*B[:,1:-1]+B[:,2:])/4; B=(np.roll(B,1,0)+np.roll(B,-1,0)+2*B)/4
    B=B+.004
    B=np.minimum(B,B[:,:1]*0+z0+.03); c=C('collar',62); c.tex('fur',col); pts=[]
    for i,a in enumerate(A):
        ring=[]
        for j in range(m): t=j/(m-1); r=rin[i]+wide*(1+.14*max(0,-math.sin(a)))*t; h=thick*max(0,1-abs(2*t-.9)**2.6/1.15)**.6; ring.append((r,B[i,j]+.004+h))
        ring=[(ring[0][0]+.004,ring[0][1]-.022)]+ring+[(ring[-1][0]-.004,ring[-1][1]-.014)]; row=[]
        for k,(r,z) in enumerate(ring): p=Vector((cen[0]+math.cos(a)*r,cen[1]+math.sin(a)*r,z)); q=1 if 0<k<len(ring)-1 else 0; f=q*(.0045*NZ.noise(p*38)+.0030*NZ.noise(p*95)); d=Vector((math.cos(a)*(.6 if k>m*.6 else -.4 if k<3 else 0),math.sin(a)*(.6 if k>m*.6 else -.4 if k<3 else 0),1)).normalized(); row.append(p+d*f)
        pts.append(row)
    for i in range(n):
        for k in range(m+1): q=[pts[i][k],pts[(i+1)%n][k],pts[(i+1)%n][k+1],pts[i][k+1]]; mid=sum(q,Vector())/4; a=(i+.5)/n*math.tau; rm=rin[i]+wide*.5; c.poly(q,away=Vector((cen[0]+math.cos(a)*rm,cen[1]+math.sin(a)*rm,mid.z-.05)))
    return c.done()
def soften_brows(o,sk,k):
    T=tree([sk])
    for v in o.data.vertices:
        p,n,_i,d=T.find_nearest(v.co); h=(v.co-p).dot(n); c=v.co+Vector((0,0,k*max(0,1-abs(v.co.x-0)/.05))); p,n,_i,d=T.find_nearest(c); v.co=p+n*max(.0008,min(h,.0022))

def round_cap(o,z,cuts=1,out=()):
    """a soft cap has no corners"""
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00012); F=[f for f in bm.faces if f.calc_center_median().z>z]
    if not F: bm.free(); return
    V=list({v for f in F for v in f.verts})
    E=list({e for f in F for e in f.edges}); bmesh.ops.subdivide_edges(bm,edges=E,cuts=cuts,smooth=1.0,use_grid_fill=True); V=[v for v in bm.verts if v.co.z>z and not any(len(e.link_faces)==1 for e in v.link_edges)]
    for _ in range(4): bmesh.ops.smooth_vert(bm,verts=V,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    c=sum((v.co for v in V),Vector())/len(V)
    for v in V: v.co=c+(v.co-c)*1.07
    if out:
        T=tree(out)
        for _ in range(2):
            for v in bm.verts:
                if v.co.z>z-.02:
                    p,n,_i,d=T.find_nearest(v.co,.04)
                    if p is not None and (v.co-p).dot(n)<.0065: v.co=p+n*.0065
            bmesh.ops.smooth_vert(bm,verts=V,factor=.3,use_axis_x=True,use_axis_y=True,use_axis_z=True) if _==0 else None
    bm.to_mesh(o.data); bm.free(); unnormal(o); print('-- cap rounded',len(F))

def under(sk,zmin,hood,far=.014,R=.075):
    """the skin goes on a little way beneath a hood, so no gap shows at its edge"""
    bm=bmesh.new(); bm.from_mesh(sk.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00005); bm.normal_update(); uv=bm.loops.layers.uv.active; cl=bm.loops.layers.float_color.get('c') or bm.loops.layers.color.get('c'); n=0
    E=[e for e in bm.edges if len(e.link_faces)==1 and min(v.co.z for v in e.verts)>zmin]; D={}
    for e in E:
        f=e.link_faces[0]; m=(e.verts[0].co+e.verts[1].co)/2; t=(e.verts[1].co-e.verts[0].co).normalized(); d=t.cross(f.normal); d=d if d.dot(m-f.calc_center_median())>0 else -d
        for v in e.verts: D.setdefault(v,Vector()); D[v]+=d
    N={}
    for v,d in D.items():
        if d.length<1e-6: continue
        d.normalize(); nn=v.normal; d=(d-nn*d.dot(nn)).normalized(); N[v]=[bm.verts.new(v.co+d*far*k-nn*((far*k)**2/(2*R)+.0006)) for k in (.5,1)]
    T=tree([hood])
    for q in N.values():
        for v in q:
            p,nn,_i,_d=T.find_nearest(v.co,.03)
            if p is not None and (v.co-p).dot(nn)>-.0028: v.co=p-nn*.0028
    for e in E:
        a,b=e.verts
        if a not in N or b not in N: continue
        f0=e.link_faces[0]; la=next(l for l in f0.loops if l.vert is a); lb=next(l for l in f0.loops if l.vert is b); ua,ub=la[uv].uv.copy(),lb[uv].uv.copy(); order=la.link_loop_next.vert is b
        for (p,q,r,s_) in ((a,b,N[b][0],N[a][0]),(N[a][0],N[b][0],N[b][1],N[a][1])):
            vs=[p,q,r,s_] if not order else [q,p,s_,r]; f=bm.faces.new(vs); f.smooth=True; n+=1
            for l in f.loops:
                l[uv].uv=ua if l.vert in (a,N[a][0],N[a][1]) else ub
                if cl: l[cl]=la[cl] if l.vert in (a,N[a][0],N[a][1]) else lb[cl]
    bm.to_mesh(sk.data); bm.free(); unnormal(sk); print('-- skin carried on under the hood',n)
