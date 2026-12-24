import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *
from mathutils.bvhtree import BVHTree
def shell(o,rays=26,far=200,block=()):
    """keep only what can be seen from outside; block = squares that shut the doorways"""
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm,faces=bm.faces); sn=set(); tw=[]
    for f in bm.faces:   # the town keeps every small shop twice in the same spot; two skins in one place bake black
        c=tuple(sorted(tuple(round(x*500) for x in v.co) for v in f.verts)); (tw.append(f) if c in sn else sn.add(c))
    print('TWINS',len(tw)); bmesh.ops.delete(bm,geom=tw,context='FACES'); bm.faces.ensure_lookup_table(); T=BVHTree.FromBMesh(bm)
    if block:
        bm.verts.index_update(); vs_=[v.co.copy() for v in bm.verts]; ps_=[[v.index for v in f.verts] for f in bm.faces]
        for b in block: i0=len(vs_); vs_+=[Vector(q) for q in b]; ps_.append([i0,i0+1,i0+2,i0+3])
        T=BVHTree.FromPolygons(vs_,ps_)
    G=(1+5**.5)/2; D=[Vector((math.cos(math.tau*i/G)*math.sqrt(1-z*z),math.sin(math.tau*i/G)*math.sqrt(1-z*z),z)) for i in range(rays*2) for z in [1-(2*i+1)/(rays*2)]]; D=[d for d in D if d.z>-.35]
    kill=[]; flip=[]
    def seen(f,n):
        c=f.calc_center_median(); A_=f.calc_area(); vs=[c]+[c.lerp(v.co,.8) for v in f.verts]; vs+=[c.lerp(a.co.lerp(b.co,.5),k) for a,b in zip(f.verts,[*f.verts[1:],f.verts[0]]) for k in (.9,.45)]+[c.lerp(v.co,.95) for v in f.verts] if A_>.12 else []
        for d in D:
            if d.dot(n)<.05: continue
            for p in (vs if A_>.008 else vs[:1]):
                if T.ray_cast(p+n*.004,d,far)[0] is None: return True
        return False
    for f in bm.faces:   # many of the town's boards are wound the wrong way round (the game draws both sides): turn those
        n=f.normal.copy()
        if seen(f,n): continue
        (flip if seen(f,-n) else kill).append(f)
    ks=set(kill); fl=set(flip); ek=lambda e:tuple(sorted(tuple(round(x*200) for x in v.co) for v in e.verts)); E_={}
    for f in bm.faces:
        if f not in ks: [E_.setdefault(ek(e),[]).append(f) for e in f.edges]
    back=[]
    for f in kill:
        g=next((g for e in f.edges for g in E_.get(ek(e),()) if g.material_index==f.material_index and abs(g.normal.dot(f.normal))>.999 and max(g.calc_area(),f.calc_area())>.02 and g.calc_area()<=f.calc_area()*1.6+.01 and f.calc_area()<=g.calc_area()*1.6+.01),None)
        if g: back.append(f); ((g in fl)==(g.normal.dot(f.normal)>0)) and flip.append(f)
    kill=[f for f in kill if f not in set(back)]; print('KEPT',len(back)); [f.normal_flip() for f in flip]; print('TURNED',len(flip))
    bmesh.ops.delete(bm,geom=kill,context='FACES'); bm.to_mesh(o.data); bm.free(); return o
def pieces(bm):
    """loose pieces: [(low corner, high corner, faces)]"""
    par={}
    def fd(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    ky=lambda v:tuple(round(c,3) for c in v.co)
    for f in bm.faces:
        ks=[ky(v) for v in f.verts]; [par.setdefault(k,k) for k in ks]; a=fd(ks[0])
        for k in ks[1:]: par[fd(k)]=a
    G={}
    for f in bm.faces: G.setdefault(fd(ky(f.verts[0])),[]).append(f)
    out=[]
    for fs in G.values(): P=np.array([tuple(v.co) for f in fs for v in f.verts]); out.append((P.min(0),P.max(0),fs))
    return out
def tidy(j,gone=(),flat=(),pick=(),mid=None):
    """take away street lamps that came along, and pieces lying wholly inside the 'gone' boxes; 'flat' boxes press everything in them below a height (metres, from the middle of the house)"""
    lo,hi=mid or ext([j]); c=np.array(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,0)); bm=bmesh.new(); bm.from_mesh(j.data); L=[(a-c,b-c,fs) for a,b,fs in pieces(bm)]; big=[l for l in L if l[1][2]>2.4 and l[0][2]<1.5 and (l[1]-l[0])[0]>3 and (l[1]-l[0])[1]>3]; kill=[]; post=[]
    if big:
        W=max(big,key=lambda l:np.prod((l[1]-l[0])[:2]))
        for a,b,fs in L:
            d=b-a; m=(a+b)/2; out=b[0]<W[0][0]-.3 or a[0]>W[1][0]+.3 or b[1]<W[0][1]-.3 or a[1]>W[1][1]+.3; roofed=any((q[0][:2]<=m[:2]).all() and (m[:2]<=q[1][:2]).all() and np.prod((q[1]-q[0])[:2])>3 and q[1][2]>b[2] for q in L)
            if any(abs(q[1][2]-a[2])<.06 and (q[0][:2]<=m[:2]).all() and (m[:2]<=q[1][:2]).all() and min((q[1]-q[0])[:2])>.5 for q in L): continue
            if out and not roofed and max(d[0],d[1])<1.4 and (d[2]>2.8 or a[2]>2.9 or (a[2]<1 and max(d[0],d[1])<.35 and d[2]<.5 and b[0]<W[0][0]-.8)): kill+=fs; print('LAMP',a.round(1),b.round(1)); post=[*post,(a,b)] if d[2]>2.8 else post
        for a,b,fs in L:   # the straps, bolts, bends and feet of a post or drain pipe that was taken away
            if any((a[:2]<=q[:2]+.14).all() and (b[:2]>=p[:2]-.14).all() for p,q in post) and max(b-a)<.75 and fs[0] not in kill: kill+=fs; print('STRAP',a.round(2),b.round(2))
    for a,b,fs in L:
        if any(abs(a[0]-q[0])+abs(a[1]-q[1])+abs(b[0]-q[2])+abs(b[1]-q[3])+abs(b[2]-q[4])<.25 for q in pick): kill+=fs; print('PICKED',len(fs))
        if any((a>=np.array(q[:3])).all() and (b<=np.array(q[3:])).all() for q in gone): kill+=fs
        for q in flat:
            if (a[:2]>=np.array(q[:2])).all() and (b[:2]<=np.array(q[2:4])).all():
                for f in fs:
                    for v in f.verts: v.co.z=min(v.co.z,q[4])
    bmesh.ops.delete(bm,geom=list(set(kill)),context='FACES'); bm.to_mesh(j.data); bm.free(); return c
def board(text,x,y,z,w,h,bg,fg,frame,post=0):
    """a name board; the middle of its front at x,y,z"""
    def g(c):
        k=K('board'); k.set(frame,.5); k.box(x+c[0],y+c[1]+.06,z-h/2-.06,w+.12,.10,h+.12); [k.box(x+c[0]+sx*w*.36,y+c[1]+.10,z-h/2-post,.08,.08,post+.1) for sx in (-1,1) if post]; f=words('bd'+''.join(q for q in text if q.isalnum()),text,int(150*w/h),150,bg,fg,'georgiab.ttf',.62); return [k.build(),plane('bt',pic('bt_'+text[:9],f,.55),x+c[0],y+c[1],z,w,h)]
    return g
def drive(x0,y0,x1,y1,z):
    def g(c): k=K('drive'); k.set((.40,.40,.385),.92); k.box((x0+x1)/2+c[0],(y0+y1)/2+c[1],z-.05,x1-x0,y1-y0,.08); return [k.build()]
    return g
def footing(j,gr):
    """the low houses hang a hand above the ground on a thin slab, with a dark gap under it: set a plain concrete footing under the slab"""
    bm=bmesh.new(); bm.from_mesh(j.data); L=[(a,b) for a,b,fs in pieces(bm) if b[2]-a[2]<.03 and (b[0]-a[0])*(b[1]-a[1])>60 and a[2]<.6]; bm.free()
    if not L or L[0][0][2]<=gr+.03: return []
    a,b=L[0]; print('FOOTING',round(float(a[2]-gr),2))
    def g(c): k=K('footing'); k.set((.36,.355,.335),.92); z0,z1=gr,float(a[2])+.004; k.box(float(a[0]+b[0])/2,float(a[1]+b[1])/2,z0,float(b[0]-a[0])-.05,float(b[1]-a[1])-.05,z1-z0); return [k.build()]
    return [g]
def steps(j,gr):
    """the lowest porch step has no front in the town file (it sat in the hill): fill it"""
    bm=bmesh.new(); bm.from_mesh(j.data); L=[(a.copy(),b.copy()) for a,b,fs in pieces(bm) if a[2]<gr+.03 and .08<b[2]-a[2]<.21 and 1.2<max((b-a)[:2])<3.4 and .2<min((b-a)[:2])<.5 and j.data.materials[fs[0].material_index].name.startswith('t_concrete')]; bm.free(); print('STEPS',len(L))
    def one(a,b):
        def g(c): k=K('step'); k.set((.43,.42,.40),.92); k.box(float(a[0]+b[0])/2,float(a[1]+b[1])/2,gr,float(b[0]-a[0])-.012,float(b[1]-a[1])-.012,float(b[2])-.012-gr); return [k.build()]
        return g
    return [one(a,b) for a,b in L]
def reroof(j,tint):
    """these roofs wear an old picture with rows of dark streaks: lay the town's own better shingles on them, the ones the other houses have"""
    idx={i for i,m in enumerate(j.data.materials) if m and m.name.startswith('t_shingle')}
    if not idx or not tint: return
    keep=set(bpy.data.objects); o=load(RAW+'h-B12.glb'); tinted(o); am=next(m for q in o for m in q.data.materials if m and m.name.startswith('t_ash_roofShingl')); am.use_fake_user=True
    for q in list(bpy.data.objects):
        if q not in keep: bpy.data.objects.remove(q)
    me=j.data; uv=me.uv_layers.active.data; ca=me.color_attributes['c']; Z=Vector((0,0,1)); k=0
    for p in me.polygons:
        if p.material_index not in idx: continue
        n=p.normal; hz=Z.cross(n); hz=hz.normalized() if hz.length>.05 else Vector((1,0,0)); up=n.cross(hz); up=-up if up.z<0 else up; k+=1
        for li,vi in zip(p.loop_indices,p.vertices): q=me.vertices[vi].co; uv[li].uv=(q.dot(hz)*.25,q.dot(up)*.5); ca.data[li if ca.domain=='CORNER' else vi].color=(*tint,1)
    for i in idx: me.materials[i]=am
    print('REROOF',k)
def cans(j,gr):
    """the town's trash cans came with one half missing: take them out and stand a whole one in the same spot"""
    bm=bmesh.new(); bm.from_mesh(j.data); L=pieces(bm); kill=[]; out=[]
    for a,b,fs in L:
        d=b-a
        if not(.72<d[2]<1.0 and .64<max(d[0],d[1])<.8 and a[2]<.8 and j.data.materials[fs[0].material_index].name.startswith('t_metal')): continue
        V=np.array([tuple(v.co) for f in fs for v in f.verts]); m=(a+b)/2
        if d[1]<d[0]*.8: w=[np.ptp(V[abs(V[:,1]-y)<.02][:,0]) for y in (a[1],b[1])]; m[1]=(a[1],b[1])[int(np.argmax(w))]
        elif d[0]<d[1]*.8: w=[np.ptp(V[abs(V[:,0]-x)<.02][:,1]) for x in (a[0],b[0])]; m[0]=(a[0],b[0])[int(np.argmax(w))]
        out.append((float(m[0]),float(m[1]),float(b[2])-.95)); kill+=[f for p,q,g in L if (p>=a-.06).all() and (q<=b+np.array((.06,.06,.4))).all() for f in g]
    bmesh.ops.delete(bm,geom=list(set(kill)),context='FACES'); bm.to_mesh(j.data); bm.free(); print('CANS',[(round(x,2),round(y,2)) for x,y,z in out])
    def one(x,y,z):
        def g(c):
            k=K('can'); h0=max(z,gr); S_=lambda P: k.lathe(P,x,y,h0,18,smooth=False); k.set((.10,.125,.12),.5,.35); S_([(.285,0),(.30,.26)]); S_([(.314,.30),(.322,.54)]); S_([(.336,.58),(.345,.80)])
            k.set((.075,.092,.088),.45,.45); S_([(.30,.26),(.322,.265),(.322,.295),(.31,.30)]); S_([(.32,.54),(.344,.545),(.344,.575),(.33,.58)]); S_([(.345,.80),(.378,.80),(.378,.845),(.33,.885),(.12,.915),(0,.92)]); k.box(x,y,h0+.905,.17,.035,.05); return [k.build()]
        return g
    return [one(*q) for q in out]
def windows_both(j):
    """the courthouse has front windows on one half only (nobody walks there in the city); on a model you see it, so the same windows go in the other half, mirrored"""
    bm=bmesh.new(); bm.from_mesh(j.data); uv=bm.loops.layers.uv.active; bx=lambda f:([min(v.co[i] for v in f.verts) for i in range(3)],[max(v.co[i] for v in f.verts) for i in range(3)]); L=[(f,*bx(f)) for f in bm.faces]
    dead=[f for f,a,b in L if abs(a[0]-28.5)<.1 and abs(b[0]-38)<.1 and abs(a[1]-17)<.06 and abs(b[1]-17)<.06 and a[2]>2.3 and b[2]<13.7]; wall=dead[0]; src=[f for f,a,b in L if a[0]>14.85 and b[0]<22.02 and a[1]>16.65 and b[1]<17.65 and a[2]>2.3 and b[2]<13.7]; print('WINDOWS',len(dead),len(src))
    for f in src:
        n=bm.faces.new([bm.verts.new((52-l.vert.co.x,l.vert.co.y,l.vert.co.z)) for l in reversed(f.loops)]); n.material_index=f.material_index
        if uv:
            for l,m in zip(n.loops,reversed(f.loops)): l[uv].uv=m[uv].uv
        for cl in bm.loops.layers.color.values()+bm.loops.layers.float_color.values():
            for l,m in zip(n.loops,reversed(f.loops)): l[cl]=m[cl]
    for z0,z1 in ((2.5,5.1),(6.7,9.3),(10.9,13.5)):
        for x0,x1 in ((28.5,30.2),(37.0,38.0)):
            n=bm.faces.new([bm.verts.new(q) for q in ((x0,17,z0),(x1,17,z0),(x1,17,z1),(x0,17,z1))]); n.material_index=wall.material_index
            if uv:
                for l in n.loops: l[uv].uv=(l.vert.co.x*.25,l.vert.co.z*.25)
            for cl in bm.loops.layers.color.values()+bm.loops.layers.float_color.values():
                for l in n.loops: l[cl]=wall.loops[0][cl]
    bmesh.ops.delete(bm,geom=dead,context='FACES'); bm.to_mesh(j.data); bm.free()
def whole(j):
    """the town leaves out every triangle that lies mostly under the ground, so half of each foundation wall was missing: put the other half back"""
    bm=bmesh.new(); bm.from_mesh(j.data); uv=bm.loops.layers.uv.active; cols=bm.loops.layers.color.values()+bm.loops.layers.float_color.values(); ky=lambda ps:tuple(sorted(tuple(round(v*50) for v in p) for p in ps)); have={ky([v.co for v in f.verts]) for f in bm.faces}; n=0; z0=min(v.co.z for v in bm.verts)
    for f in list(bm.faces):
        if len(f.verts)!=3 or min(v.co.z for v in f.verts)>z0+.12 or f.calc_area()<.35 or abs(f.normal.z)>.05: continue
        L=list(f.loops)
        for i in range(3):
            a,b,c=L[i],L[(i+1)%3],L[(i+2)%3]; e,g=b.vert.co-a.vert.co,c.vert.co-a.vert.co
            if abs(e.normalized().dot(g.normalized()))>.02: continue
            d=b.vert.co+c.vert.co-a.vert.co
            if d.z>a.vert.co.z-.3 or ky([b.vert.co,c.vert.co,d]) in have: break
            q=bm.faces.new([bm.verts.new(p) for p in (b.vert.co,d,c.vert.co)]); q.material_index=f.material_index; have.add(ky([b.vert.co,c.vert.co,d])); n+=1
            if uv: q.loops[0][uv].uv=b[uv].uv; q.loops[1][uv].uv=b[uv].uv+c[uv].uv-a[uv].uv; q.loops[2][uv].uv=c[uv].uv
            for cl in cols: q.loops[0][cl]=b[cl]; q.loops[1][cl]=b[cl]; q.loops[2][cl]=c[cl]
            break
    print('FOUNDATION',n); bm.to_mesh(j.data); bm.free()
def doors(j,name):
    """the town's doorways stand open on dark, emptied rooms: hang a closed door in each. Returns the door objects and the squares that shut the holes."""
    bm=bmesh.new(); bm.from_mesh(j.data); T=BVHTree.FromBMesh(bm); lo,hi=ext([j]); C=(lo+hi)/2; J=set()
    for a,b,fs in pieces(bm):
        d=b-a
        for ax in (0,1):
            if 2.08<d[2]<2.18 and .08<d[ax]<.12 and d[1-ax]<.06: J.add((ax,round(float(a[2]),2),round(float((a[1-ax]+b[1-ax])/2),2),round(float((a[ax]+b[ax])/2),2)))
    bm.free(); J=sorted(J); K_=K('doors'); B=[]; col=[(.20,.050,.032),(.035,.125,.095),(.045,.085,.17),(.25,.135,.06)][sum(map(ord,name))%4]
    for q,r in zip(J,J[1:]):
        w=r[3]-q[3]-.10
        if q[:3]!=r[:3] or not .7<w<2.2: continue
        ax,z0,pl,_=q; m=(q[3]+r[3])/2; s=1 if pl>C[1-ax] else -1; P=lambda along,inn,z:Vector((along,pl-s*inn,z) if ax==0 else (pl-s*inn,along,z)); hit=T.ray_cast(P(m,-.5,z0+1.1),P(0,1,0)-P(0,0,0),30); 
        if hit[0] is not None and hit[3]<.62: continue
        H=2.05; n=2 if w>1.3 else 1; lw=w/n; B.append([P(q[3],.06,z0-.02),P(r[3],.06,z0-.02),P(r[3],.06,z0+2.1),P(q[3],.06,z0+2.1)]); print('DOOR',name,ax,round(m,2),pl,round(w,2))
        o=P(m,0,z0)
        with K_.at(o.x,o.y,o.z,rz={(0,-1):0,(0,1):180,(1,1):90,(1,-1):-90}[(ax,s)]):
            K_.set((.62,.60,.55),.6); [K_.box(e*(w/2+.010),.055,-.02,.03,.15,2.16) for e in (-1,1)]; K_.box(0,.055,H,w,.15,.09); [K_.box(e*(w/2+.13),.075,-.02,.24,.12,H+.36,skip='+y,-z') for e in (-1,1)]; K_.box(0,.075,H+.05,w+.06,.12,.29,skip='+y')
            for i in range(n):
                x=(i-(n-1)/2)*lw; g=lw-.012; K_.set(col,.42); [K_.box(x+e*(g/2-.055),.085,.006,.11,.05,H-.006,skip='+y') for e in (-1,1)]; [K_.box(x,.085,z,g-.22,.05,h,skip='+y,-x,+x') for z,h in ((.006,.20),(.86,.14),(H-.13,.13))]; K_.box(x,.095,.206,g-.22,.03,.654,skip='+y,-x,+x,-z,+z'); K_.box(x,.082,.29,g-.38,.03,.48,skip='+y')
                K_.tex('hglass'); K_.box(x,.098,1.0,g-.22,.02,H-1.13,skip='+y,-x,+x,-z,+z'); K_.set((.72,.50,.20),.3,1); e=(1 if i==0 else -1); K_.box(x+e*(g/2-.055),.048,.86,.05,.03,.20,skip='+y')
    return ([K_.build()] if B else []),B
def slab_in(j):
    """the post office roof slab ends exactly where its concrete edge does and flickers through it: draw it in a little"""
    lo,hi=ext([j]); me=j.data; vs={v for p in me.polygons if me.materials[p.material_index].name.startswith('t_shingle') for v in p.vertices if 3.3<me.vertices[v].co.z<3.5}; P=np.array([tuple(me.vertices[v].co) for v in vs]); a,b=P.min(0),P.max(0); m=(a+b)/2; print('SLAB',len(vs),a,b)
    for v in vs: q=me.vertices[v].co; q.x+=.08*np.sign(m[0]-q.x); q.y+=.08*np.sign(m[1]-q.y); q.z+=.02
def weld(j):
    """the town's walls came in as loose triangles; join them again, so a wall is one piece in the picture instead of many slivers"""
    bm=bmesh.new(); bm.from_mesh(j.data); n=len(bm.verts); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0015)
    for e in bm.edges: e.smooth=len(e.link_faces)==2 and e.calc_face_angle(3)<math.radians(35)
    print('WELD',n,len(bm.verts)); bm.to_mesh(j.data); bm.free()
    for q in ('custom_normal','sharp_face'):
        if q in j.data.attributes: j.data.attributes.remove(j.data.attributes[q])
    j.data.polygons.foreach_set('use_smooth',[True]*len(j.data.polygons)); j.data.update()
def house(raw,name,n,deg,cut=None,dropp='leaf|bark',ground='grass',gr=0,gone=(),flat=(),more=(),pick=(),pre=None,roof=None,**kw):
    def g(id):
        o=load(RAW+raw+'.glb'); tinted(o); glassy('hglass',(.10,.145,.17),.08)
        for q in o:
            for i,m in enumerate(q.data.materials):
                if m and m.name.startswith('t_glass'): q.data.materials[i]=bpy.data.materials['hglass']
        o=turn(drop(o,dropp),deg)
        lo,hi=ext(o)
        j=join(o,'house'); whole(j); pre and pre(j); reroof(j,roof)
        if cut:   # x0,y0,x1,y1 trims in metres from each side: loose garden things outside the house
            bm=bmesh.new(); bm.from_mesh(j.data); a=[lo[0]+cut[0],lo[1]+cut[1],hi[0]-cut[2],hi[1]-cut[3]]; bmesh.ops.delete(bm,geom=[f for f in bm.faces if not(a[0]<=f.calc_center_median().x<=a[2] and a[1]<=f.calc_center_median().y<=a[3])],context='FACES'); bm.to_mesh(j.data); bm.free()
        if gr:   # the hill it stood on: everything below this height is cut away, so the house sits level on its stand
            bm=bmesh.new(); bm.from_mesh(j.data); bmesh.ops.bisect_plane(bm,geom=[*bm.verts,*bm.edges,*bm.faces],dist=1e-5,plane_co=(0,0,gr),plane_no=(0,0,1),clear_inner=True); bm.to_mesh(j.data); bm.free()
        t0=tris(j); mid=ext([j]); foot=footing(j,gr)+cans(j,gr)+steps(j,gr); D_,B_=doors(j,name); shell(j,block=B_); c=tidy(j,gone,flat,pick,mid); weld(j); xs=[o for g_ in [*more,*foot] for o in g_(c)]+D_; print('CULL',id,t0,tris(j),[round(float(v),1) for v in (hi-lo)]); display(id,[j,*xs],name,n,ground=ground,**{'shelf':512,'weight':{'st_plate':3.0,'bt_':1.8,'EastSign':1.8},**kw})
    return g
IT={'ashgrove-arcade-model':house('s-ARCADE','Ashgrove Arcade',12,90),'ashgrove-gazette-model':house('s-GAZETTE','The Ashgrove Gazette',12,90),'ashgrove-tv-model':house('s-TV','Ashgrove TV',12,90),'ashgrove-studio-model':house('s-STUDIO','Ashgrove Studio',12,90),'ashgrove-sparks-model':house('s-SPARKS','Sparks Hall',12,90),'ashgrove-projects-model':house('s-PROJECTS','Ashgrove Projects',12,90),
 'ashgrove-town-hall-model':house('h-B01','Ashgrove Town Hall',14,180,gr=.66),'ashgrove-fire-station-model':house('h-B02','Ashgrove Fire Station',14,0,gr=.26,gone=[(.9,-6,-1,3.4,-3.55,3.3),(-2.2,-10,-1,6.8,-3.7,.5)],flat=[(-2.1,-4.6,6.7,-3.55,3.12)],more=[drive(-1.6,-6.6,6.2,-3.8,.30),board('ASHGROVE FIRE STATION',2.3,-4.42,3.78,6.4,.62,(150,28,22),(250,240,215),(.80,.78,.72),post=.3)]),'ashgrove-diner-model':house('h-B03','Ashgrove Diner',12,0,gr=.16,gone=[(7.6,-.35,-.2,8.45,.55,.9)],more=[board('ASHGROVE DINER',-.33,-3.83,4.195,9.4,.66,(246,236,208),(150,28,22),(.80,.78,.72))]),'ashgrove-chapel-model':house('h-B04','Ashgrove Chapel',16,0,gr=.66),'ashgrove-barn-model':house('h-B09','Ashgrove Barn',12,180,gr=.26,gone=[(-9.5,-7,4.0,-5.6,-4.2,6.2)]),'ashgrove-tudor-model':house('h-B12','Tudor House',12,0,gr=.66),'ashgrove-farmhouse-model':house('h-B26','Farmhouse',12,180,gr=.66,gone=[(6.05,-8.8,-1,9.9,-3.2,2.4)]),'ashgrove-a-frame-model':house('h-B31','A-Frame',12,0,gr=.66,pick=[(-4.86,-4.98,5.34,6.62,12.31)]),'ashgrove-victorian-model':house('h-B43','Victorian House',12,180,gr=.66),
 'ashgrove-library-model':house('h-B05','Ashgrove Library',12,0,roof=(.30,.31,.33),gr=.66,gone=[(-5.5,-4.95,4.3,5.2,-4.5,5.3),(7.7,-7.4,.5,8.2,-6.8,1.2)],more=[board('LIBRARY',-.14,-7.26,5.655,6.2,.42,(246,240,224),(44,36,28),(.80,.78,.72))]),'ashgrove-clinic-model':house('h-B06','Ashgrove Clinic',12,180,roof=(.36,.27,.235),gr=.15,more=[board('ASHGROVE CLINIC',.26,-4.82,3.975,8.72,.62,(244,241,230),(24,88,92),(.80,.78,.72))]),'ashgrove-schoolhouse-model':house('h-B07','Ashgrove Schoolhouse',16,180,roof=(.19,.23,.27),gr=.66,gone=[(-.45,-5.45,5.5,.45,-5.2,6.1)],more=[board('ASHGROVE SCHOOL',-5.1,-6.95,1.95,4.6,.62,(30,62,46),(246,238,214),(.80,.78,.72),post=.95)]),
 'ashgrove-general-store-model':house('h-B08','Ashgrove General Store',12,0,gr=.03,more=[board('GENERAL STORE',.24,-5.75,4.195,8.72,.62,(246,236,208),(34,70,46),(.80,.78,.72))]),'ashgrove-post-office-model':house('h-B10','Ashgrove Post Office',12,180,roof=(.36,.38,.41),gr=.15,pre=slab_in,gone=[(-4.2,-4.75,3.4,4.6,-4.35,4.5)],more=[board('POST OFFICE',.24,-5.03,3.90,8.04,.62,(26,50,92),(246,238,214),(.80,.78,.72))]),
 'ashgrove-cinema-model':house('cinema','The Grand Palace',36,90,ground='stone'),'world2-courthouse-model':house('courthouse','City Courthouse',18,0,ground='stone',pre=windows_both)}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_2.jpg')
