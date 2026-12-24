# Corner Cafe, the rest: three Poly Haven pieces the game uses and three of its people. The hair cutting and the bigger face in the picture are the castle aisle's (c4_people.py).
import sys,os,inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
import shelf
MD='C:/Users/lilli/Projects/heartbeat-observatory/games/corner-cafe/models/%s/%s.gltf'; PPL='C:/Users/lilli/Projects/heartbeat-observatory/games/corner-cafe/people/'
def ph(n):
    obs=load(MD%(n,n)); W=[o.matrix_world.copy() for o in obs]
    for o,w in zip(obs,W): o.parent=None; o.data.transform(w); o.matrix_world=Matrix.Identity(4)
    return obs
def firstuv(obs):
    for o in obs:
        for u in list(o.data.uv_layers)[1:]: o.data.uv_layers.remove(u)
        o.data.uv_layers[0].name='uv'
    return obs
@thing('cafe-cardboard-box',(-.7,-1.4,.8),size=1024,shelf=512,tris_max=1500,ao_dist=.1)
def a(): return firstuv(ph('cardboard_box_01'))
@thing('cafe-trash-bag',(-.6,-1.5,.5),size=1024,shelf=512,tris_max=2600,ao_dist=.1)
def a(): return firstuv(ph('trashbag'))
@thing('cafe-street-lamp',(-.45,-1.5,.2),1.03,size=1024,shelf=512,tris_max=5200,ao_dist=.15)
def a():
    o=firstuv(ph('street_lamp_01'))
    for q in list(o):
        for i,m in enumerate(q.data.materials):
            if m and 'glass' in m.name: q.data.materials[i]=P('lampglass','#ffe0a0',.3,0,.75)
            elif m and 'bulb' in m.name: q.data.materials[i]=P('lampbulb','#fff2cc',.3,0,1)
    return o
def alpha_pic(img,blur=0,gain=1):
    im=bpy.data.images.load(img,check_existing=True); w,h=im.size; a=np.array(im.pixels[:],np.float32).reshape(h,w,4)[...,3]
    for _ in range(blur): a=(a+np.roll(a,1,0)+np.roll(a,-1,0)+np.roll(a,1,1)+np.roll(a,-1,1))/5
    return np.clip(a*gain,0,1)
def cut(o,A,thr=.45,sub=1):
    """turn see-through hair cards into real edges: every triangle is trimmed along the line where the hair stops"""
    me=o.data; me.calc_loop_triangles(); uvl=me.uv_layers[0].data; ca=me.color_attributes['c'] if 'c' in me.color_attributes else None; h,w=A.shape; out=[]
    def al(uv): x=uv[0]%1*w-.5; y=uv[1]%1*h-.5; i,j=int(math.floor(x)),int(math.floor(y)); fx,fy=x-i,y-j; g=lambda a,b:A[min(max(b,0),h-1),min(max(a,0),w-1)]; return g(i,j)*(1-fx)*(1-fy)+g(i+1,j)*fx*(1-fy)+g(i,j+1)*(1-fx)*fy+g(i+1,j+1)*fx*fy
    def corner(l): lp=me.loops[l]; p=me.vertices[lp.vertex_index].co; u=uvl[l].uv; c=(ca.data[l].color if ca.domain=='CORNER' else ca.data[lp.vertex_index].color) if ca else (1,1,1,1); return np.array([*p,*u,*c[:3]])
    for t in me.loop_triangles:
        T=[[corner(l) for l in t.loops]]
        for _ in range(sub): T=[q for a,b,c in T for ab,bc,cc in [((a+b)/2,(b+c)/2,(c+a)/2)] for q in ([a,ab,cc],[ab,b,bc],[cc,bc,c],[ab,bc,cc])]
        F=[[(v,al(v[3:5])-thr) for v in q] for q in T]
        if all(d>0 for q in F for _,d in q): out.append([corner(l) for l in t.loops]); continue
        for q in F:
            r=[]
            for i in range(3):
                (a,da),(b,db)=q[i],q[(i+1)%3]
                if da>0: r.append(a)
                if (da>0)!=(db>0): r.append(a+(b-a)*(da/(da-db)))
            if len(r)>2: out.append(r)
    k=bpy.data.meshes.new(o.name+'_cut'); V=[v[:3] for r in out for v in r]; n=0; Fc=[]
    for r in out: Fc.append(list(range(n,n+len(r)))); n+=len(r)
    k.from_pydata(V,[],Fc); u=k.uv_layers.new(name='UVMap'); c=k.color_attributes.new('c','FLOAT_COLOR','CORNER'); q=np.array([v for r in out for v in r],np.float32); u.data.foreach_set('uv',q[:,3:5].ravel()); c.data.foreach_set('color',np.concatenate([q[:,5:8],np.ones((len(q),1),np.float32)],1).ravel()); k.materials.append(me.materials[0]); o.data=k
    bm=bmesh.new(); bm.from_mesh(k); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00004); bm.to_mesh(k); bm.free(); [setattr(p,'use_smooth',True) for p in k.polygons]; print('CUT',o.name,len(out)); return o
def zone(o,f):
    a=o.data.attributes.new('zone','INT','FACE'); u=o.data.uv_layers[0].data
    a.data.foreach_set('value',np.array([f(p,u) if callable(f) else f for p in o.data.polygons],np.int32))
BOOST={0:1,1:1.35,2:3.0,3:1.7,4:3.2,5:3.0,6:1.7,7:1.5}; KEEP=(1,2,3,4,5)
def _copy(me):
    z=np.empty(len(me.polygons),np.int32); me.attributes['zone'].data.foreach_get('value',z); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',lt); lz=np.repeat(z,lt); a=np.empty(len(me.loops)*2,np.float32); b=a.copy(); me.uv_layers['uv'].data.foreach_get('uv',a); me.uv_layers['atlas'].data.foreach_get('uv',b); a,b=a.reshape(-1,2),b.reshape(-1,2); k=np.isin(lz,KEEP); b[k]=a[k]+lz[k][:,None]*3; me.uv_layers['atlas'].data.foreach_set('uv',b.ravel())
def _boost(me):
    z=np.empty(len(me.polygons),np.int32); me.attributes['zone'].data.foreach_get('value',z); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',lt); lz=np.repeat(z,lt); b=np.empty(len(me.loops)*2,np.float32); me.uv_layers['atlas'].data.foreach_get('uv',b); b=b.reshape(-1,2); b*=np.array([BOOST[i] for i in range(8)],np.float32)[lz][:,None]; me.uv_layers['atlas'].data.foreach_set('uv',b.ravel())
def own_finish():
    s=inspect.getsource(shelf.finish); a="bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale();"; assert a in s; E="bpy.ops.object.mode_set(mode='%s');"; s=s.replace(a,E%'OBJECT'+" _copy(me);"+E%'EDIT'+" bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale();"+E%'OBJECT'+" _boost(me);"+E%'EDIT'+" bpy.ops.uv.select_all(action='SELECT');").replace('def finish(','def finish_fig('); shelf.__dict__.update(_copy=_copy,_boost=_boost); exec(s,shelf.__dict__); return shelf.__dict__['finish_fig']
finish_fig=own_finish(); THINGS_FIG[0]=finish_fig

from mathutils.bvhtree import BVHTree
from mathutils.geometry import barycentric_transform
def tuck(sk,cloth):
    """skin that touches the clothes goes a little inside them, so nothing pokes through"""
    T_=[BVHTree.FromObject(c,bpy.context.evaluated_depsgraph_get()) for c in cloth]; n=0
    for v in sk.data.vertices:
        for t in T_:
            p,nn,i,d=t.find_nearest(v.co,.035)
            if p is None: continue
            h=(v.co-p).dot(nn)
            if ((v.co-p)-nn*h).length<.004 and h>-.010: v.co=p-nn*.014; n+=1
    print('NOTE tucked',n)
def face(sk,eyes,brow):
    """lids over the round eyes (with the skin's own picture), lashes and brows: the game leaves them out because its people are always small"""
    dg=bpy.context.evaluated_depsgraph_get(); bt=BVHTree.FromObject(sk,dg); me=sk.data; me.calc_loop_triangles(); uv=me.uv_layers[0].data; tr=[(tuple(t.vertices),tuple(t.loops)) for t in me.loop_triangles]; bt=BVHTree.FromPolygons([v.co for v in me.vertices],[t[0] for t in tr])
    def skuv(p):
        q,nn,i,d=bt.find_nearest(p); vs,ls=tr[i]; r=barycentric_transform(q,*[me.vertices[a].co for a in vs],*[Vector((*uv[l].uv,0)) for l in ls]); return (r.x,r.y)
    P_=np.array([tuple(v.co) for v in eyes.data.vertices]); mx=P_[:,0]; c=(mx.min()+mx.max())/2; E=[]
    for side in (mx<c,mx>=c):
        Q=P_[side]; A=np.concatenate([2*Q,np.ones((len(Q),1))],1); s_=np.linalg.lstsq(A,(Q**2).sum(1),rcond=None)[0]; C=Vector(s_[:3]); R=math.sqrt(max(1e-8,s_[3]+C.dot(C))); m=Vector(Q.mean(0)); E.append((C,R,m,Q))
    u=(E[1][0]-E[0][0]).normalized(); fw=sum(((e[2]-e[0]).normalized() for e in E),Vector()).normalized(); up=u.cross(fw)*-1; up=up if up.z>0 else -up; fw=(up.cross(u)); fw=fw if fw.y<0 else -fw; print('NOTE eyes',[(round(e[1],4),[round(q,3) for q in e[0]]) for e in E],[round(q,2) for q in fw])
    k=S('brow'); M('brow',.8); N_=[]
    for C,R,m,Q in E:   # the game sets the eyes a little low and far out: put each one behind its own opening in the skin
        g=[(i*.0015,j*.0015) for i in range(-10,11) for j in range(-4,20)]; dp={}
        for q in g: h=bt.ray_cast(C+u*q[0]+up*q[1]+fw*.08,-fw,.2); dp[q]=(h[0]-C).dot(fw) if h[0] else -1
        H=[q for q in g if -.2<dp[q]<-.018]; cx,cz=np.mean(H,0) if H else (0,.013); rim=[dp[q] for q in g if dp[q]>-.012 and .003<math.hypot(q[0]-cx,q[1]-cz)<.0085]; dl=float(np.mean(rim)) if rim else -.001
        N_.append((C+u*cx+up*cz+fw*(dl-R-.0012),R)); print('NOTE hole',len(H),round(cx,4),round(cz,4),round(dl,4))
    for v in eyes.data.vertices: i=0 if v.co.x<c else 1; v.co=v.co+(N_[i][0]-E[i][0])
    for si,(C,R) in enumerate(N_):
        # brow: laid on the skin
        s=-1 if si==0 else 1; row=[[],[],[]]
        for i in range(15):
            t=i/14; x=(-.015+.039*t)*s; z=.0172+.0030*math.sin(t*2.3)-.0045*t*t; w=(.0062*(1-t)**.5+.0016)*(1 if t>0 else .75)
            for q in (0,1,2):
                o=C+u*x+up*(z+(q/2-.5)*w)+fw*.10; h=bt.ray_cast(o,-fw,.15); row[q].append((h[0]+fw*(.0024 if q==1 else .0010)) if h[0] else o-fw*.075)
        k.m('brow',brow); k.grid(row)
    b=k.build(sharp=80,recalc=False); zone(b,0); return [b]
def dig(o,test):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if test(f.calc_center_median())],context='FACES'); bm.to_mesh(o.data); bm.free()
def joints(sk):
    """shoulder, elbow and wrist read off the arm itself (the page's own bone points lie beside it)"""
    V=[v.co.copy() for v in sk.data.vertices]; hgt=max(v.z for v in V)-min(v.z for v in V); q_=hgt/1.72; J={}
    for side,sg in (('L',1),('R',-1)):
        tip=max([v for v in V if v.z>.45*hgt],key=lambda v:v.x*sg-.3*v.z); arm=[v for v in V if v.x*sg>.23*q_ and (v-tip).length<.5]; top=[v for v in V if .16*q_<v.x*sg<.21*q_ and v.z>.70*hgt]; o=sum(top,Vector())/len(top); d=(o-tip).normalized()
        def cut_(p,n):
            bm=bmesh.new(); bm.from_mesh(sk.data); r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=p,plane_no=n); c=[v.co.copy() for v in r['geom_cut'] if isinstance(v,bmesh.types.BMVert) and (v.co-p).length<.10*q_ and v.co.x*sg>.10]; bm.free(); return c
        best=None; p=tip
        for i in range(12,24):
            c=cut_(tip+d*i*.01*q_,d)
            if len(c)<5: continue
            m=sum(c,Vector())/len(c); r=sum((v-m).length for v in c)/len(c)
            if best is None or r<best[0]: best=(r,m,i)
        W=best[1]; pts=[]; p=W
        for i in range(1,11):
            c=cut_(p+d*.05*q_,d)
            if c: m=sum(c,Vector())/len(c); d=((m-p).normalized()*.4+d*.6).normalized(); p=m
            else: p=p+d*.05*q_
            pts.append(p.copy())
        J['wr'+side]=W; J['el'+side]=pts[4]; J['sh'+side]=pts[9]; print('NOTE arm',side,'tip',[round(v,3) for v in tip],'wrist r',round(best[0],3),'at',best[2],[[round(v,3) for v in q] for q in (W,pts[4],pts[9])])
    zt=max(v.z for v in V); N_=[v for v in V if abs(v.x)<.07 and zt-.275<v.z<zt-.235]; J['neck']=sum(N_,Vector())/len(N_); J['neck'].x=0; print('NOTE neck',[round(v,3) for v in J['neck']]); return J
def hide(sk,cloth):
    """skin that lies under the clothes is never seen: leave it out"""
    B=[BVHTree.FromPolygons([v.co for v in c.data.vertices],[tuple(p.vertices) for p in c.data.polygons]) for c in cloth]; bm=bmesh.new(); bm.from_mesh(sk.data); bm.normal_update()
    def under(p,n): return any(b.ray_cast(p+n*.0005,n,.075)[0] is not None for b in B)
    H=set(f for f in bm.faces if under(f.calc_center_median(),f.normal) and all(under(v.co,f.normal) for v in f.verts)); keep=[f for f in H if any(g not in H for e in f.edges for g in e.link_faces)]; bmesh.ops.delete(bm,geom=[f for f in H if f not in set(keep)],context='FACES'); bm.to_mesh(sk.data); bm.free()
def dup(o): q=o.copy(); q.data=o.data.copy(); bpy.context.scene.collection.objects.link(q); return q
def tone(sk,W):
    """the skin's own colour just above the wrist"""
    me=sk.data; m=me.materials[0]; im=[n.image for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image][0]; w,h=im.size; px=np.array(im.pixels[:],np.float32).reshape(h,w,4); uv=me.uv_layers[0].data; c=[]
    for l in sorted(me.loops,key=lambda l:(me.vertices[l.vertex_index].co-W).length)[:24]: u=uv[l.index].uv; c.append(px[int(u[1]%1*h)%h,int(u[0]%1*w)%w,:3])
    return '#%02x%02x%02x'%tuple(int(255*float(q)) for q in np.mean(c,0))
def cuthand(sk,W,E):
    """the page's hands are a few long thin triangles. cut them off at the wrist (arms still held out, so nothing else is near) and remember the edge"""
    col=tone(sk,W); A=(W-E).normalized(); bm=bmesh.new(); bm.from_mesh(sk.data); R=[f for f in bm.faces if (f.calc_center_median()-W).length<.34 and (f.calc_center_median()-W).dot(A)>-.12]
    g=list({v for f in R for v in f.verts}|{e for f in R for e in f.edges})+R; r=bmesh.ops.bisect_plane(bm,geom=g,plane_co=W-A*.004,plane_no=A,clear_outer=True); ring=[v.co.copy() for v in r['geom_cut'] if isinstance(v,bmesh.types.BMVert)]; bm.to_mesh(sk.data); bm.free(); return ring,col
def bend(J,side,D1,D2):
    """arm: shoulder and elbow turned to the wanted directions, softly, for skin and sleeves alike. gives the function and the new elbow and wrist"""
    S_,E,W=(J[n+side] for n in ('sh','el','wr')); d1=(E-S_).normalized(); d2=(W-E).normalized(); Q1=d1.rotation_difference(Vector(D1).normalized()); Q2=(Q1@d2).rotation_difference(Vector(D2).normalized()); I=Quaternion(); E2=S_+Q1@(E-S_); sg=1 if side=='L' else -1
    def seg(p,a,b): d=b-a; t=max(0,min(1,(p-a).dot(d)/d.dot(d))); return (p-a-d*t).length
    def f(p):
        if p.x*sg<.06: return p
        t1=(p-S_).dot(d1); ds=min(seg(p,S_,E),seg(p,E,W+d2*.12)); w=ss(-.07,.10,t1)*(1-ss(.085,.150,ds) if t1<.20 else 1 if ds<.16 else 0)
        if w<=0: return p
        q=S_+I.slerp(Q1,w)@(p-S_); w2=ss(-.055,.055,(p-E).dot(d2))*w; return E2+I.slerp(Q2,w2)@(q-E2)
    return f,E2,E2+Q2@Q1@(W-E)
def hand(k,ring,col,W,E,right,up,sc=1,curl=(16,26,20)):
    """palm, four fingers, thumb. up: the way the palm looks"""
    A=(W-E).normalized(); F=A; N=(Vector(up)-F*F.dot(Vector(up))).normalized(); X=F.cross(N)*(1 if right else -1); k.m('hand',col)
    c=sum(ring,Vector())/max(1,len(ring)) if ring else W; rs=max([abs((q-c).dot(X)) for q in ring] or [.025]); rn=max([abs((q-c).dot(N)) for q in ring] or [.019]); print('NOTE wrist',len(ring),round(rs,3),round(rn,3),col); rs=min(rs,.034); rn=min(rn,.028)
    P_=lambda f,s,n: c+(F*f+X*s+N*n)*sc; sec=[(-.016,rs/sc*1.03,rn/sc*1.03),(.004,rs/sc*1.02,rn/sc),(.024,.031,.0175),(.050,.0395,.0150),(.076,.0415,.0125),(.092,.0385,.0085)]
    k.grid([[P_(f,a*(abs(math.cos(t))**.8)*(1 if math.cos(t)>=0 else -1),b*(abs(math.sin(t))**.9)*(1 if math.sin(t)>=0 else -1)) for t in [j/12*T for j in range(12)]] for f,a,b in sec],cv=True,cap=(False,True))
    for i,(s0,L,r) in enumerate(((.0300,.073,.0088),(.0103,.081,.0091),(-.0098,.075,.0088),(-.0285,.059,.0078))):
        p=Vector((.080-.004*abs(i-1),s0,0)); a=0; pts=[p-Vector((.012,0,0)),p.copy()]; rr=[r*1.02,r*1.05]; sp=(.07,.015,-.04,-.11)[i]
        for j,(q,e) in enumerate(zip((.46,.30,.24),(r*.98,r*.90,r*.78))): a+=math.radians(curl[j]*(1+.10*i)); p=p+Vector((math.cos(a),sp,math.sin(a)))*(L*q); pts.append(p.copy()); rr.append(e)
        pts.append(p+Vector((math.cos(a),0,math.sin(a)))*.0045); rr.append(r*.40); k.pipe([P_(*q) for q in pts],[q*sc for q in rr],7,sub=2,up=tuple(N))
    k.pipe([P_(*q) for q in ((.008,.018,.002),(.030,.038,.008),(.054,.052,.015),(.076,.058,.021),(.090,.059,.024),(.0945,.059,.025))],[q*sc for q in (.0130,.0135,.0112,.0098,.0082,.0036)],7,sub=2,up=tuple(N)); return P_
def apron(k,obs,top,bot,col='#b5533c'):
    """a cloth apron laid over the front of the body, with a pocket and straps"""
    dg=bpy.context.evaluated_depsgraph_get(); B=[BVHTree.FromObject(o,dg) for o in obs]; k.m('cloth',col); nr,nc=22,13; Y=np.zeros((nr,nc)); XX=np.zeros((nr,nc)); ZZ=np.linspace(top,bot,nr)
    def front(x,z,y0=-.24):
        h=[b.ray_cast(Vector((x,y0,z)),Vector((0,1,0)),.5)[0] for b in B]; h=[q.y for q in h if q]; return min(h) if h else None
    for i,z in enumerate(ZZ):
        t=(top-z)/(top-bot); hw=.080+.075*ss(.08,.30,t)+.012*t; r=[front(-hw+2*hw*j/(nc-1),z) for j in range(nc)]; mn=min([q for q in r if q is not None] or [-.1]); r=[mn+.03 if q is None else q for q in r]; f=ss(.40,.62,t); Y[i]=[lerp(q,mn,f*.85) for q in r]; XX[i]=[-hw+2*hw*j/(nc-1) for j in range(nc)]
    Y0=Y.copy()
    for _ in range(6): Z=np.pad(Y,1,'edge'); Y=np.minimum(Y0,(Z[:-2,1:-1]+Z[2:,1:-1]+Z[1:-1,:-2]+Z[1:-1,2:]+Z[1:-1,1:-1])/5)
    for i in range(nr): t=i/(nr-1); Y[i]+=-.010-.006*ss(.5,1,t)*np.sin(np.linspace(0,1,nc)*math.pi*5+1)-.004
    k.grid([[(XX[i][j],Y[i][j],ZZ[i]) for j in range(nc)]+[(XX[i][j],Y[i][j]+.006,ZZ[i]) for j in range(nc-1,-1,-1)] for i in range(nr)],cv=True,cap=(True,True))
    a,b=10,14; k.m('cloth','#9c4430'); k.grid([[(XX[i][j],Y[i][j]-.005,ZZ[i]) for j in range(3,10)] for i in range(a,b+1)]); k.pipe([(XX[a][j],Y[a][j]-.006,ZZ[a]) for j in range(3,10)],.0035,5)
    k.m('cloth','#7f3524'); zi=8; zw=ZZ[zi]; R=[]
    for q in range(15):
        w=math.radians(-62+(360-56)*q/14); d=Vector((math.sin(w),-math.cos(w),0)); o=Vector((0,.0,zw))+d*.24; h=[t.ray_cast(o,-d,.3)[0] for t in B]; h=[v for v in h if v]; 
        if h: R.append(max(h,key=lambda v:(v-Vector((0,0,zw))).length)+d*.005)
    R=[v for v in R if v.length and abs(v.x)<.21]; R=[Vector((XX[zi][-1],Y[zi][-1]+.002,zw))]+[v for v in sorted(R,key=lambda v:math.atan2(v.x,-v.y)%T) if v.y>Y[zi][-1]+.012]+[Vector((XX[zi][0],Y[zi][0]+.002,zw))]; k.pipe(R,.011,4,ratio=.3,sub=1,up=(0,0,1)) if 0 else k.pipe(R,.006,6,sub=1)
    return (Vector((XX[0][0]+.008,Y[0][0],top-.006)),Vector((XX[0][-1]-.008,Y[0][-1],top-.006))),B
def person(id,rid,view=(-.45,-1.6,.18)):
    hn={'pp_woman':'braid01','pp_man':'short02','pp_cook':'ponytail01'}[rid]
    def f():
        obs=raw(rid,60); out=[]; K_={}; J={o.name[3:].split('.')[0]:Vector([float(a+b)/2 for a,b in zip(*box(o))]) for o in obs if o.name.startswith('mk_')}; print('NOTE joints',{q:[round(c,3) for c in v] for q,v in J.items()})
        obs=drop(obs,[o for o in obs if o.name.startswith(('mk_','neck'))]); obs=drop(obs,[o for o in obs if not o.name.startswith('food') and not imgname(o.data.materials[0]) and tris(o)<200])
        for o in obs:
            for u in list(o.data.uv_layers)[1:]: o.data.uv_layers.remove(u)
            if not o.data.uv_layers: o.data.uv_layers.new(name='uv')
            o.data.uv_layers[0].name='uv'; n=imgname(o.data.materials[0]); lo,hi=box(o); d=hi-lo; t=tris(o)
            food=o.name.startswith('food'); print('NOTE part',o.name,t,[round(float(v),2) for v in (*lo,*hi)],n)
            hair=not food and alpha_mode(o.data.materials[0]) and lo[2]>1.2
            if hair: cut(o,alpha_pic(PPL+hn+'.webp',1),.4,1); o.data.uv_layers[0].name='uv'; zone(o,3)
            elif not food and d[2]>1.3: zone(o,lambda p,u: 2 if sum(u[l].uv[0] for l in p.loop_indices)/len(p.loop_indices)>.63 and .13<sum(u[l].uv[1] for l in p.loop_indices)/len(p.loop_indices)<.83 else 1)
            elif not food and lo[2]>1.4 and d[0]<.2: zone(o,4)
            else: zone(o,0)
            out.append(o); kind='food' if food else 'hair' if hair else 'skin' if d[2]>1.5 else 'eyes' if (lo[2]>1.4 and d[0]<.2) else 'cloth'; K_.setdefault(kind,[]).append(o)
        sk=K_['skin'][0]; out+=face(sk,K_['eyes'][0],{'pp_woman':(.012,.009,.008),'pp_man':(.13,.10,.078),'pp_cook':(.085,.050,.035)}[rid])
        shoe=min(K_['cloth'],key=lambda q:box(q)[1][2]); zs=box(shoe)[1][2]-.045; dig(sk,lambda c:c.z<zs); tuck(sk,[q for q in K_['cloth'] if box(q)[1][2]>1.2 or box(q)[1][2]<.4]); J=joints(sk); cutR=cuthand(sk,J['wrR'],J['elR']); cutL=cuthand(sk,J['wrL'],J['elL'])
        if rid=='pp_man':
            for v in sk.data.vertices:
                nz=J['neck'].z; g=1-.13*(1-ss(nz+.02,nz+.065,v.co.z)) if v.co.z>nz-.08 and abs(v.co.x)<.12 else 1; v.co.x*=g; v.co.y=J['neck'].y+(v.co.y-J['neck'].y)*g
            dig(sk,lambda c:c.z<J['neck'].z-.035 and min((c-J['wrL']).length,(c-J['wrR']).length)>.07)
        if rid=='pp_cook':   # the sports top stops short: carry it down to the trousers
            top=max(K_['cloth'],key=lambda q:box(q)[1][2]); zz=sorted(v.co.z for v in top.data.vertices if abs(v.co.x)<.12); gi=max(range(len(zz)-1),key=lambda i:zz[i+1]-zz[i]); zp,zt=zz[gi],zz[gi+1]; print('NOTE waist',round(float(zp),3),round(zt,3)); t=dup(sk); dig(t,lambda c:not(zp-.07<c.z<zt+.05 and abs(c.x)<.20)); bm=bmesh.new(); bm.from_mesh(t.data); bm.normal_update(); [setattr(v,'co',v.co+v.normal*.004) for v in bm.verts]; bm.to_mesh(t.data); bm.free(); t.data.materials.clear(); t.data.materials.append(P('teeblue','#1c4f9e',.85)); t.name='tee'; zone(t,0); out.append(t); K_['cloth'].append(t)
        hide(sk,K_['cloth']); slim(shoe,1300); [slim(q,3400) for q in K_['cloth'] if q is not shoe]; [slim(q,3200) for q in K_.get('hair',[])]; print('NOTE counts',{q.name:tris(q) for q in out})
        AR={'pp_man':((-.16,.02,-1),(-.05,-.26,-1),(.16,.02,-1),(.03,-.30,-1),-13),'pp_woman':((-.16,.10,-1),(.10,-1,.02),(.17,.03,-1),(.02,-.30,-1),14),'pp_cook':((-.20,.12,-1),(-.02,-1,-.02),(.20,.12,-1),(.02,-1,-.02),7)}[rid]
        fR,eR,wR=bend(J,'R',*AR[:2]); fL,eL,wL=bend(J,'L',*AR[2:4]); nk=J['neck']; ya=math.radians(AR[4])
        def pose(p):
            p=fL(fR(p)); w=ss(nk.z+.005,nk.z+.085,p.z)
            return nk+Matrix.Rotation(ya*w,3,'Z')@(p-nk) if w>0 else p
        for o in out:
            if not o.name.startswith('food'): [setattr(v,'co',pose(v.co.copy())) for v in o.data.vertices]; o.data.update()
        rR=[fR(q) for q in cutR[0]]; rL=[fL(q) for q in cutL[0]]
        k=S('hands'); M('hand',.55,var=.08,vs=60); M('cloth',.92,var=.10,vs=300); fd=[o for o in out if o.name.startswith('food')]
        if rid=='pp_man': hand(k,rR,cutR[1],wR,eR,True,(1,0,0)); hand(k,rL,cutL[1],wL,eL,False,(-1,0,0),1,(20,30,22))
        elif rid=='pp_woman':
            P_=hand(k,rR,cutR[1],wR,eR,True,(0,0,1),.93,(4,8,6)); hand(k,rL,cutL[1],wL,eL,False,(-1,0,0),.93); lo,hi=boxes(fd); c=P_(.075,.004,.010); move(fd,c.x-(lo[0]+hi[0])/2,c.y-(lo[1]+hi[1])/2,c.z+.004-lo[2])
        else:
            a=hand(k,rR,cutR[1],wR,eR,True,(0,0,1),.92,(3,6,5)); b=hand(k,rL,cutL[1],wL,eL,False,(0,0,1),.92,(3,6,5)); p,q=a(.085,0,.012),b(.085,0,.012); c=(p+q)/2; wd=abs(p.x-q.x)+.07; z=max(p.z,q.z)+.012; print('NOTE tray',[round(v,3) for v in c],round(wd,3)); lo,hi=boxes(fd); move(fd,c.x-(lo[0]+hi[0])/2,c.y-.02-(lo[1]+hi[1])/2,z+.006-lo[2])
            M('brushed',.30,1,var=.06,vs=80); k.m('brushed','#b9bdc2'); y=c.y-.02; k.rbox((c.x,y,z),(wd,.32,.010),.005,1); [k.rbox((c.x+sx*wd/2,y,z+.010),(.012,.32,.022),.004,1) for sx in (-1,1)]; [k.rbox((c.x,y+sy*.158,z+.010),(wd,.012,.022),.004,1) for sy in (-1,1)]
            (l,r),B=apron(k,[sk]+[q for q in K_['cloth'] if box(q)[1][2]>.5],J['neck'].z-.185,.55); k.m('cloth','#7f3524'); nk=J['neck']
            for s_,e in ((-1,l),(1,r)):
                R=[e]; 
                for t in (.25,.5,.75,1): x,y_=lerp(e.x,s_*.066,t),lerp(e.y,nk.y+.02,t); h=[b.ray_cast(Vector((x,y_,nk.z+.05)),Vector((0,0,-1)),.3)[0] for b in B]; h=[v.z for v in h if v]; R.append(Vector((x,y_,(max(h) if h else e.z+.05*t)+.005)))
                k.pipe(R+[Vector((s_*.02,nk.y+.075,R[-1].z+.004))],.0055,6,sub=2)
        h=k.build(sharp=50); zone(h,0); out.append(h)
        return out
    thing(id,view,1.03,size=1536,shelf=512,ao=.6,ao_dist=.12,fig=True)(f)
def alpha_mode(m): b=bsdf(m); return bool(b and b.inputs['Alpha'].links)
person('cafe-guest-woman','pp_woman'); person('cafe-guest-man','pp_man'); person('cafe-cook','pp_cook')
if __name__=='__main__': main('cafex')
