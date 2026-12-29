# The people on the Trikes, step 1 of 2 (Blender): one body from CC0 MakeHuman parts already on this computer, with our own clothes made to measure on it.
#   bash b.sh p0,p1        ->  out/<who>.npz  (shape, bone weights, picture layout, soft shade). Colours, moves and files are step 2: python go.py p0,p1
import sys,os,math,json,time; sys.dont_write_bytecode=True; HERE=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); sys.path[:0]=[HERE,'C:/Users/lilli/AI-Shared/agents/dello/the-road/build']
import bpy,bmesh,numpy as np; from mathutils import Vector,Matrix; from mathutils.bvhtree import BVHTree; from mathutils.kdtree import KDTree; from rk import K,act,gpu,reset
from cast import CAST,KIND
A=sys.argv[sys.argv.index('--')+1:]; PACK='C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/'
FING=('index','middle','ring','pinky','thumb'); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
def build(who):
    sp=CAST[who]; T0=time.time(); reset(); gpu(); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); view=bpy.context.view_layer; scn=bpy.context.scene
    from bl_ext.user_default.mpfb.services.humanservice import HumanService as H; from bl_ext.user_default.mpfb.services.targetservice import TargetService as TS; import bl_ext.user_default.mpfb as mp; TD=os.path.dirname(mp.__file__)+'/data/targets/'
    md=TS.get_default_macro_info_dict(); md.update(gender=float(sp['gender']),age=sp['age'],muscle=sp['muscle'],weight=sp['weight'],height=sp['height']); af,asn=sp['race']; md['race']=dict(asian=asn,african=af,caucasian=1-af-asn)
    body=H.create_human(scale=.1,macro_detail_dict=md); tg=dict(KIND); tg.update(sp['face'])
    for t,w in tg.items():
        for q in({t,t.replace('/l-','/r-')}):
            f=TD+q+'.target.gz'; print('SAY no shape',q) if not os.path.exists(f) else TS.load_target(body,f,weight=w,name=q.split('/')[-1])
    f=TD+'expression/units/caucasian/mouth-corner-puller.target.gz'
    if os.path.exists(f): TS.load_target(body,f,weight=sp.get('smile',.46),name='smile')
    rig=H.add_builtin_rig(body,'game_engine')
    def add(kind,n,t): return H.add_mhclo_asset(PACK+'%s/%s/%s.mhclo'%(kind,n,n),body,asset_type=t,subdiv_levels=0,material_type='GAMEENGINE')
    P=dict(skin=body); P['eyes']=add('eyes','low-poly','Eyes'); P['cloth']=add('clothes',sp['top'],'Clothes'); P['shoe']=add('clothes',sp['shoe'],'Clothes'); P['hair']=add('hair',sp['hair'],'Hair'); view.update()
    for n,o in P.items():
        act(o)
        if o.data.shape_keys: bpy.ops.object.shape_key_remove(all=True,apply_mix=True)
        for m in list(o.modifiers):
            if m.type=='MASK' and (n!='skin' or m.vertex_group=='body'):
                try: bpy.ops.object.modifier_apply(modifier=m.name); continue
                except Exception as e: print('SAY mod',m.name,e)
            if m.name in o.modifiers: o.modifiers.remove(m)
        o.data.transform(o.matrix_world); o.parent=None; o.matrix_world=Matrix.Identity(4)
    bones=[b.name for b in rig.data.bones]; bs=set(bones); RW=rig.matrix_world.copy(); hd=lambda b:<email>[b].head_local; tl=lambda b:<email>[b].tail_local
    home=lambda n:'hand_'+n[-1] if n.split('_')[0] in FING else 'foot_'+n[-1] if n.startswith('ball') else n
    def wts(o):
        gn={g.index:g.name for g in o.vertex_groups}; r=[]
        for v in o.data.vertices: d={gn[g.group]:g.weight for g in v.groups if gn[g.group] in bs and g.weight>1e-4}; s=sum(d.values()) or 1; r.append({k:w/s for k,w in d.items()} or {'pelvis':1.})
        return r
    dom=lambda o:[home(max(d,key=d.get)) for d in wts(o)]
    verts=lambda o:[v.co.copy() for v in o.data.vertices]
    def tree(objs,keep=None):
        V,F=[],[]
        for o in objs:
            d=dom(o) if keep else None; k=len(V); V+=verts(o); F+=[[i+k for i in p.vertices] for p in o.data.polygons if keep is None or all(keep(d[i],V[k+i]) for i in p.vertices)]
        return BVHTree.FromPolygons(V,F)
    ARM=('upperarm','lowerarm','hand'); LEG=('thigh','calf','foot')
    skin,cloth=P['skin'],P['cloth']; sd=dom(skin); sv=verts(skin); hv=[p for p,b in zip(sv,sd) if b=='head']; top=max(p.z for p in hv); EY=verts(P['eyes']); ez=sum(p.z for p in EY)/len(EY); ey=min(p.y for p in EY); ex=sum(abs(p.x) for p in EY)/len(EY); Hh=top-ez
    wz=hd('pelvis').z; nz=hd('neck_01').z; kz=hd('calf_l').z; az=hd('foot_l').z; shx=abs(hd('upperarm_l').x); shz=hd('upperarm_l').z; up=[p for p in hv if ez+.02<p.z<ez+.08]; hy=(min(p.y for p in up)+max(p.y for p in up))/2; ground=min(p.z for p in verts(P['shoe']))
    extra=[]; SC={}; G=sp['gear']; HARD=set()
    def give(o,fn):
        """bone weights for every point: fn(point) -> {bone: share}"""
        [o.vertex_groups.remove(g) for g in list(o.vertex_groups)]; gs={}
        for v in o.data.vertices:
            for b,w in fn(v.co).items():
                if w>1e-3: (gs.get(b) or gs.setdefault(b,o.vertex_groups.new(name=b))).add([v.index],w,'REPLACE')
        return o
    def near(objs,drop=(),n=4):
        """bone weights copied from the closest points of what is underneath"""
        kd=KDTree(sum(len(o.data.vertices) for o in objs)); W=[]; k=0
        for o in objs:
            for v,w in zip(o.data.vertices,wts(o)):
                w={home(b):0 for b in w}|{}; W.append(w)
        W=[]
        for o in objs:
            for v,w in zip(o.data.vertices,wts(o)):
                q={}
                for b,x in w.items():
                    if not home(b).startswith(tuple(drop) or ('?',)): q[home(b)]=q.get(home(b),0)+x
                if q: kd.insert(v.co,len(W)); W.append(q)
        kd.balance()
        def f(p):
            r={}; t=0
            for _,i,d in kd.find_n(p,n):
                w=1/(d+.004); t+=w
                for b,x in W[i].items(): r[b]=r.get(b,0)+x*w
            s=sum(r.values()); return {b:x/s for b,x in r.items()}
        return f
    def new(name,V,F,sm=True,part=None,scale=1.):
        me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],F); me.update(); o=bpy.data.objects.new(name,me); scn.collection.objects.link(o); extra.append(o); SC[o.name]=scale; o['part']=part or name; me.polygons.foreach_set('use_smooth',[sm]*len(me.polygons)); return o
    def loft(name,rows,closed=True,part=None,scale=1.,cap=False):
        n=len(rows[0]); V=[p for r in rows for p in r]; F=[]
        for j in range(len(rows)-1):
            for i in range(n if closed else n-1): a,b=j*n+i,j*n+(i+1)%n; F.append((a,b,b+n,a+n))
        if cap: F.append(tuple((len(rows)-1)*n+i for i in range(n)))
        o=new(name,V,F,True,part,scale); m=n if closed else n-1; L=lambda a,b:(Vector(a)-Vector(b)).length; per=[sum(L(r[i],r[(i+1)%n]) for i in range(m)) for r in rows]; H_=[0]
        for a,b in zip(rows,rows[1:]): H_.append(H_[-1]+sum(L(p,q) for p,q in zip(a,b))/n+1e-4)
        w=max(per); lay=o.data.uv_layers.new(name='uv').data; k=0
        for f,p in enumerate(o.data.polygons):
            if f<(len(rows)-1)*m:
                j,i=divmod(f,m)
                for li,(dj,di) in zip(p.loop_indices,((0,0),(0,1),(1,1),(1,0))): lay[li].uv=((i+di)/m*w-w/2,H_[j+dj])
            else:
                for li in p.loop_indices: a=k/n*math.tau; k+=1; lay[li].uv=(math.cos(a)*w/7,H_[-1]+w/5+math.sin(a)*w/7)
        o['uvok']=1; out_normals(o); return o
    def out_normals(o): bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    def ring(tr,z,c,NA,far=.55,a0=0,a1=math.tau,hull=False):
        """how far out the body reaches at this height, for NA directions; angle 0 = straight ahead, + = towards their left"""
        r=[]; wrap=abs(a1-a0-math.tau)<1e-6
        for i in range(NA):
            a=a0+(a1-a0)*i/(NA if wrap else NA-1); d=Vector((math.sin(a),-math.cos(a),0)); h=tr.ray_cast(Vector((c[0],c[1],z))+d*far,-d,far); r.append(far-h[3] if h[0] is not None else None)
        if not any(q is not None for q in r): return None
        for i in range(NA):
            if r[i] is None: r[i]=next((r[(i+s*k)%NA] for k in range(1,NA) for s in(1,-1) if r[(i+s*k)%NA] is not None))
        if hull:
            A_=[a0+(a1-a0)*i/NA for i in range(NA)]; pt=sorted((round(q*math.sin(a),6),round(q*math.cos(a),6)) for q,a in zip(r,A_)); cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); lo,hi=[],[]
            for p in pt:
                while len(lo)>1 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
                lo.append(p)
            for p in pt[::-1]:
                while len(hi)>1 and cr(hi[-2],hi[-1],p)<=0: hi.pop()
                hi.append(p)
            Hu=lo[:-1]+hi[:-1]; q=[]
            for a in A_:
                d=(math.sin(a),math.cos(a)); b=0
                for (x0,y0),(x1,y1) in zip(Hu,Hu[1:]+Hu[:1]):
                    ex_,ey_=x1-x0,y1-y0; D=d[0]*ey_-d[1]*ex_
                    if abs(D)<1e-9: continue
                    t=(x0*ey_-y0*ex_)/D; u=(x0*d[1]-y0*d[0])/D
                    if t>0 and -1e-6<=u<=1+1e-6: b=max(b,t)
                q.append(b or .1)
            r=q
        return r
    pt=lambda c,a,r,z:(c[0]+math.sin(a)*r,c[1]-math.cos(a)*r,z)
    def shell(src,name,keep,grow,part=None,rim=.007,scale=1.,smooth=2,cut=None):
        """a second layer cut from the clothes and pushed out, with a real edge folded back"""
        o=src.copy(); o.data=src.data.copy(); o.name=name; scn.collection.objects.link(o); bm=bmesh.new(); bm.from_mesh(o.data)
        if cut is not None: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-5,plane_co=(0,0,cut),plane_no=(0,0,1))
        bm.verts.index_update(); bm.verts.ensure_lookup_table(); bm.normal_update(); dl_=bm.verts.layers.deform.active; gn_={g.index:g.name for g in o.vertex_groups}; d=[home(max(((w,gn_[i]) for i,w in v[dl_].items() if gn_[i] in bs),default=(0,'pelvis'))[1]) for v in bm.verts]; ok=[keep(v.co,d[v.index],v.normal) for v in bm.verts]; g_=grow if callable(grow) else lambda p,b:grow; gr=[g_(v.co,d[v.index]) for v in bm.verts]
        lay=bm.verts.layers.float.new('gr')
        for v in bm.verts: v[lay]=gr[v.index]
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if not all(ok[v.index] for v in f.verts)],context='FACES'); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-4); bm.normal_update(); mv=[(v,v.normal*v[lay]) for v in bm.verts]
        for v,m in mv: v.co+=m
        for _ in range(smooth): bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.4,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        for _ in range(3):          # a cut edge runs straight
            q={v:sum((e.other_vert(v).co for e in v.link_edges if e.is_boundary),Vector())/2 for v in bm.verts if v.is_boundary and sum(e.is_boundary for e in v.link_edges)==2}
            for v,c in q.items(): v.co=v.co.lerp(c,.5)
        if rim:
            bm.normal_update(); be=[e for e in bm.edges if e.is_boundary]; nm={v:v.normal.copy() for e in be for v in e.verts}; r=bmesh.ops.extrude_edge_only(bm,edges=be); nv=[g for g in r['geom'] if isinstance(g,bmesh.types.BMVert)]; kd=[(v.co.copy(),n) for v,n in nm.items()]
            for v in nv: n=min(kd,key=lambda k:(k[0]-v.co).length_squared)[1]; v.co-=n*rim
        bm.to_mesh(o.data); bm.free(); o.data.materials.clear(); o['part']=part or name; o['uvok']=1; extra.append(o); SC[o.name]=scale; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
    def thin(o,n):
        t=sum(len(p.vertices)-2 for p in o.data.polygons)
        if t>n:
            act(o); bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); ed={v.index for v in bm.verts if v.is_boundary}; ed|={e.other_vert(bm.verts[i]).index for i in list(ed) for e in bm.verts[i].link_edges if sum(f.calc_area() for f in e.link_faces)<3e-4}; bm.free(); fx=2*len(ed)<n*.9; m=o.modifiers.new('d','DECIMATE')
            if fx: g=o.vertex_groups.new(name='_k'); [g.add([v.index],0. if v.index in ed else 1.,'REPLACE') for v in o.data.vertices]; m.vertex_group='_k'; m.vertex_group_factor=1.
            m.ratio=n/t; bpy.ops.object.modifier_apply(modifier='d'); print('SAY thin',o.name,t,'->',sum(len(p.vertices)-2 for p in o.data.polygons),'edge kept',fx)
            if fx: o.vertex_groups.remove(o.vertex_groups['_k'])
    def tube(name,cen,rad,NA=22,NR=8,part=None,tilt=None,scale=1.,wob=0,seed=0):
        """a soft roll all the way round the neck: cen(a) = middle of the roll, rad(a) = (half thickness, half height)"""
        rows=[]
        for i in range(NA):
            a=i/NA*math.tau; c=Vector(cen(a)); w,h=rad(a); o_=Vector((math.sin(a),-math.cos(a),0)); r=[]
            for j in range(NR): b=j/NR*math.tau; k=1+wob*math.sin(a*5+b*2+seed)*math.cos(a*3-b+seed*2); r.append(c+o_*math.cos(b)*w*k+Vector((0,0,1))*math.sin(b)*h*k)
            rows.append(r)
        V=[p for r in rows for p in r]; F=[(i*NR+j,((i+1)%NA)*NR+j,((i+1)%NA)*NR+(j+1)%NR,i*NR+(j+1)%NR) for i in range(NA) for j in range(NR)]; o=new(name,V,F,True,part,scale); L=lambda a,b:(V[a]-V[b]).length; w=max(sum(L(i*NR+j,((i+1)%NA)*NR+j) for i in range(NA)) for j in range(NR)); h=sum(L(j,(j+1)%NR) for j in range(NR)); lay=o.data.uv_layers.new(name='uv').data
        for f,p in enumerate(o.data.polygons):
            i,j=divmod(f,NR)
            for li,(di,dj) in zip(p.loop_indices,((0,0),(1,0),(1,1),(0,1))): lay[li].uv=((i+di)/NA*w,(j+dj)/NR*h)
        o['uvok']=1; out_normals(o); return o
    trunk=lambda b,p:not b.startswith(ARM)
    nc=(0,(hd('neck_01').y+hd('head').y)/2); neckT=tree([skin],lambda b,p:b in('neck_01','head','spine_03','clavicle_l','clavicle_r')); bodyT=lambda:tree([skin,cloth],trunk)
    def beard():
        big=sp.get('bigbeard'); c=Vector((0,hy,ez)); lipz=ez-Hh*.62; chin=min((p for p in hv if abs(p.x)<.02 and p.y<hy-.03),key=lambda p:p.z).z
        def f(p,b,n):
            if b not in('head','neck_01'): return False
            a=abs(math.degrees(math.atan2(p.x,-(p.y-hy)))); z=(p.z-ez)/Hh
            if a>80 or z<(-1.28 if big else -1.18)-.0*a: return False
            if a<17 and -.74<z<-.545: return False          # the mouth stays free
            line=-.505 if a<17 else -.505-.13*ss(17,34,a) if a<46 else -.635+.36*ss(46,78,a); return z<line and p.y<hy+.02 and n.y<.75
        def g(p,b): a=abs(math.degrees(math.atan2(p.x,-(p.y-hy)))); z=(p.z-ez)/Hh; k=ss(80,46,a)*(.10+.90*ss(-.56,-.92,z)); return (.0035+(.029 if big else .016)*k)*(1+.25*math.sin(p.x*190)*math.sin(p.z*170))
        o=shell(skin,'beard',f,g,rim=.004,scale=1.5,smooth=1); thin(o,460)
        if big:
            for v in o.data.vertices:
                z=(v.co.z-ez)/Hh; k=ss(-.78,-1.15,z)*ss(.075,.0,abs(v.co.x)); v.co.z-=.030*k; v.co.y-=.010*k
        give(o,lambda p:{'head':1.})
    if 'beard' in G: beard()
    if 'vest' in G:
        zb=wz-.035; o=shell(cloth,'vest',lambda p,b,n:zb-1e-4<p.z and p.z<nz+.012 and abs(p.x)<shx+.005 and not b.startswith(ARM) and not(p.y<hy+.01 and abs(p.x)<.012+.085*ss(wz+.20,nz+.02,p.z)+.03*ss(wz+.02,wz-.03,p.z)),.013,scale=1.,cut=zb); thin(o,760)
    if 'sweater' in G:
        o=shell(cloth,'sweater',lambda p,b,n:p.z>wz-.0601 or b.startswith(ARM),lambda p,b:.016,rim=.011,cut=wz-.06); thin(o,1200)
        cz=wz-.045; tr=bodyT(); c=(0,hd('pelvis').y); rows=[]; NA=26
        for z,g in((cz+.075,.012),(cz+.050,.030),(cz+.010,.032),(cz-.020,.029),(cz-.028,.020),(cz-.020,.006)): r=ring(tr,z,c,NA,hull=True); rows.append([pt(c,i/NA*math.tau,r[i]+g,z) for i in range(NA)])
        give(loft('sweaterhem',rows,part='rib'),near([cloth,skin],ARM+LEG))
    if 'rollneck' in G:
        r=ring(neckT,nz+.035,nc,22); give(tube('rollneck',lambda a:pt(nc,a,r[int(round(a/math.tau*22))%22]+.016,nz+.022-.030*math.cos(a)),lambda a:(.016,.030-.006*math.cos(a)),NR=8,part='rib'),lambda p:{'neck_01':.6,'spine_03':.4})
    if 'coat' in G:
        c=(0,hd('spine_01').y); NA=30; zc=nz-.235; zh=(wz+kz)/2-.055; tr=bodyT(); rows=[]; prev=None; n=11
        o=shell(cloth,'coatyoke',lambda p,b,n:p.z>zc-1e-4 or b.startswith(ARM),lambda p,b:.024 if b.startswith('lowerarm') else .021,part='coat',rim=.010,cut=zc); thin(o,900)
        for j in range(n+1):
            t=j/n; z=zc+.03+(zh-zc-.03)*t; r=ring(tr,z,c,NA,hull=True); ease=.014+.004*t; r=[q+ease for q in r]
            if prev: r=[max(q,p*(.985 if t<.35 else 1.0)+(.0 if t<.35 else .0062)) for q,p in zip(r,prev)]
            prev=r; rows.append([pt(c,i/NA*math.tau,r[i]+.010*ss(.45,1,t)*math.sin(i/NA*math.tau*6+.7)+.004*ss(.4,1,t)*math.sin(i/NA*math.tau*11),z+.006*math.sin(i/NA*math.tau*3)*t) for i in range(NA)])
        last=rows[-1]; rows.append([(c[0]+(p[0]-c[0])*.965,c[1]+(p[1]-c[1])*.965,p[2]+.001) for p in last]); rows.append([(c[0]+(p[0]-c[0])*.945,c[1]+(p[1]-c[1])*.945,p[2]+.035) for p in last])
        nr=near([cloth,skin],ARM+LEG); nl=near([cloth],ARM,8)
        def w(p):
            if p.z>wz+.03: return nr(p)
            bk=ss(c[1]-.02,c[1]+.10,p.y); k=max(ss(wz+.03,wz-.17,p.z)*.80,.97*sum(x for b,x in nl(p).items() if b.startswith(LEG))*ss(wz-.02,wz-.13,p.z)); k=k*(1-bk)+min(k,.55)*bk; s=ss(-.055,.055,p.x); return {'pelvis':1-k,'thigh_l':k*s,'thigh_r':k*(1-s)}
        give(loft('coat',rows,part='coat'),w)
    if 'hood' in G:
        def cen(a): b=.5-.5*math.cos(a); r=ring(neckT,nz+.03,nc,24)[int(round(a/math.tau*24))%24]; return pt(nc,a,r+.022+.032*b,nz+.012+.024*b-.02*b*b)
        def rad(a): b=.5-.5*math.cos(a); return (.018+.026*b*b,.026+.044*b*b)
        o=tube('hood',cen,rad,NA=24,NR=9,wob=.16,seed=1)
        for v in o.data.vertices:          # the bag of the hood hangs down the back
            b=ss(.02,.12,v.co.y-nc[1])*ss(nz+.03,nz-.05,v.co.z)*ss(.15,.03,abs(v.co.x)); v.co.z-=.055*b; v.co.y+=.012*b
        give(o,lambda p:{'spine_03':.8,'neck_01':.2})
    if 'boots' in G:
        for s in 'lr':
            tr=tree([skin],lambda b,p,s=s:b in('calf_'+s,'foot_'+s) or b=='thigh_'+s and p.z<kz+.06); a_,b_=hd('foot_'+s),hd('calf_'+s); zt=kz-(.085 if who=='p0' else .045); rows=[]; NA=16; tall=who=='p5'
            for t,g in [(-.10,.020),(.0,.016),(.12,.015),(.28,.013),(.48,.013),(.70,.014),(.88,.017),(1.,.021),(1.0,.012),(.95,.008)]+([] if not tall else []):
                z=az+.012+(zt-az-.012)*t; q=a_.lerp(b_,(z-a_.z)/(b_.z-a_.z)); c=(q.x,q.y); r=ring(tr,max(z,az-.01),c,NA,far=.16); cl=.105 if t<0 else .2; rows.append([pt(c,i/NA*math.tau,min(cl,r[i])+g+(.0025*math.sin(i*2.1+t*31) if 0<t<.9 else 0),z) for i in range(NA)])
            give(loft('boot_'+s,rows,part='boots'),lambda p,s=s:(lambda k:{'calf_'+s:1-k,'foot_'+s:k})(ss(az+.05,az-.01,p.z)*.7))
            if tall:
                rows=[]
                for t,g in((.86,.018),(.80,.028),(.98,.029),(1.02,.024),(1.0,.012)): z=az+.012+(zt-az-.012)*t; q=a_.lerp(b_,(z-a_.z)/(b_.z-a_.z)); c=(q.x,q.y); r=ring(tr,z,c,NA,far=.16); rows.append([pt(c,i/NA*math.tau,min(.2,r[i])+g,z) for i in range(NA)])
                give(loft('cuff_'+s,rows,part='bootcuff'),lambda p,s=s:{'calf_'+s:1.})
    if 'boots' in G:
        bm=bmesh.new(); bm.from_mesh(cloth.data); lim={}; tr=tree([skin],lambda b,p:b.startswith(('calf','thigh')))
        for v in bm.verts:
            s='l' if v.co.x>0 else 'r'; a_,b_=hd('foot_'+s),hd('calf_'+s)
            if v.co.z>zt+.075: continue
            q=a_.lerp(b_,(v.co.z-a_.z)/(b_.z-a_.z)); d=Vector((v.co.x-q.x,v.co.y-q.y,0)); L=d.length
            if L<1e-5: continue
            u=d/L; k_=(s,int(math.degrees(math.atan2(u.y,u.x))//10))
            if k_ not in lim: q2=a_.lerp(b_,(zt-a_.z)/(b_.z-a_.z)); h=tr.ray_cast(Vector((q2.x,q2.y,zt))+u*.16,-u,.16); lim[k_]=(.16-h[3] if h[0] is not None else .06)+.004
            m=lim[k_]+.09*ss(zt+.012,zt+.085,v.co.z)
            if L>m: v.co.x,v.co.y=q.x+u.x*m,q.y+u.y*m
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<zt-.05],context='VERTS'); bm.to_mesh(cloth.data); bm.free()
    if sp.get('bighair'):
        C_=Vector((0,hy+.01,ez+Hh*.30))
        for v in P['hair'].data.vertices: d=v.co-C_; k=1+(sp['bighair']-1)*ss(-.06,.02,v.co.y-hy+.55*(v.co.z-ez-.02))*ss(.055,.10,d.length); v.co=C_+Vector((d.x*k,d.y*k,d.z*k))
    if sp.get('fringe'):          # nothing hangs over the face
        bm=bmesh.new(); bm.from_mesh(P['hair'].data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<hy-.030 and abs(v.co.x)<.058+.02*ss(.0,-.05,v.co.z-ez) and v.co.z<ez+Hh*sp['fringe'] or who=='p2' and v.co.y<hy-.012 and v.co.z<ez+Hh*.5],context='VERTS'); bm.to_mesh(P['hair'].data); bm.free()
    # ---- things on the head
    def skull(z,NA,objs=None,c=None): return ring(tree([skin]+(objs if objs is not None else []),lambda b,p:b in('head','neck_01')),z,c or (0,hy),NA,far=.4)
    if 'hat' in G:
        NA=30; zb=ez+Hh*.50; c=(0,hy+.004); r=[q+.007 for q in skull(zb,NA,c=c)]; an=[i/NA*math.tau for i in range(NA)]; wave=lambda a,k:.030*k*(.5-.5*math.cos(2*a))-.016*k*(.5+.5*math.cos(a))-.008*k; rows=[]
        def row(k,z,out=0,tp=0): return [(lambda q:(q[0],q[1],q[2]+wave(a,(out/.125)**1.5 if out>0 else 0)-tp*math.exp(-(q[0]/.030)**2)-tp*.55*ss(.02,.09,-(q[1]-c[1]))*0))(pt(c,a,r[i]*k+out,z)) for i,a in enumerate(an)]
        o=loft('hat',[row(1.0,zb-.004),row(1.,zb,.045),row(1.,zb,.090),row(1.,zb,.122),row(1.,zb+.005,.126),row(1.,zb+.009,.121),row(1.,zb+.008,.085),row(1.,zb+.007,.040),row(1.01,zb+.009,.004),row(1.0,zb+.030),row(.96,zb+.060),row(.91,zb+.088,0,.004),row(.80,zb+.108,0,.014),row(.55,zb+.114,0,.026),row(.25,zb+.115,0,.032),row(.02,zb+.115,0,.034)],part='hat'); give(o,lambda p:{'head':1.})
        o=loft('hatband',[row(1.0,zb+.008,.002),row(1.0,zb+.010,.0065),row(.985,zb+.040,.0065),row(.985,zb+.042,.001)],part='team'); give(o,lambda p:{'head':1.}); hatz=zb-.004
        k=K('bow'); 
    if 'beanie' in G:
        NA=26; zb=ez+Hh*.20; c=(0,hy+.004); an=[i/NA*math.tau for i in range(NA)]; tilt=lambda a:.030*(.5+.5*math.cos(a)); R=[]
        for z in np.linspace(zb,top-.02,6): r=skull(z,NA,[P['hair']],c); R.append(r)
        base=[max(R[k][i] for k in range(3)) for i in range(NA)]; rr=lambda t,i:float(np.interp(t*5,range(6),[max(q[i],base[i]*(1-.04*k)) if k<3 else q[i] for k,q in enumerate(R)])); rows=[]
        for t in(.10,.3,.5,.7,.86,.97): rows.append([pt(c,a,rr(t,i)+.012+.004*t,zb+(top-.02-zb)*t+tilt(a)*(1-t)+.012*t) for i,a in enumerate(an)])
        l=rows[-1]; ct=Vector((0,c[1]+.012,top+.034))
        for k,h in((.72,.018),(.42,.030),(.16,.036),(.02,.037)): rows.append([tuple(Vector((p[0]*k,c[1]+(p[1]-c[1])*k+.012*(1-k),l[0][2]*0+top-.002+h))) for p in l])
        give(loft('beanie',rows,part='team'),lambda p:{'head':1.}); rows=[]
        for h,g in((.0,.010),(-.004,.018),(.012,.024),(.040,.025),(.056,.021),(.058,.010)): rows.append([pt(c,a,rr(max(.0,h/(top-.02-zb)),i)+g,zb+h+tilt(a)) for i,a in enumerate(an)])
        give(loft('beanierim',rows,part='team'),lambda p:{'head':1.}); V=[];F=[]; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.034); [setattr(v,'co',v.co*(1+.10*math.sin(v.co.x*260+v.co.z*190)*math.cos(v.co.y*230))+Vector((0,c[1]+.012,top+.060))) for v in bm.verts]; V=[v.co.copy() for v in bm.verts]; F=[[v.index for v in f.verts] for f in bm.faces]; bm.free(); give(new('bobble',V,F,True,'team'),lambda p:{'head':1.})
    def cap(name,front,back,grow,part,NA=26,rows_=7,over=None):
        """a cloth tied tight over the head: front edge at the hairline, back edge at the nape"""
        c=(0,hy); tr=tree([skin]+(over or []),lambda b,p:b in('head','neck_01')); an=[i/NA*math.tau for i in range(NA)]; C=Vector((0,hy,ez+Hh*.30)); rows=[]
        for j in range(rows_+1):
            t=j/rows_; r=[]
            for a in an:
                z0=front+(back-front)*(.5-.5*math.cos(a))**1.0; lo=math.asin(max(-.98,min(.98,(z0-C.z)/.115))); ph=lo+(math.pi/2-lo)*(1-t)**1.0 if False else lo+(math.pi/2*.999-lo)*t; d=Vector((math.sin(a)*math.cos(ph),-math.cos(a)*math.cos(ph),math.sin(ph))); h=tr.ray_cast(C+d*.4,-d,.4); w_=.5-.5*math.cos(a); r.append(C+d*((.4-h[3] if h[0] is not None else .1)+grow-(.003 if j==0 else 0)+.0045*math.sin(t*15+a*2)*w_*(1-t)))
            rows.append(r)
        first=[p+(C-p).normalized()*.012 for p in rows[0]]; return loft(name,[first]+rows,part=part)
    def knot(at,part,tails,bone='head'):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.017); V=[Vector((v.co.x*1.2,v.co.y*.9,v.co.z))+at for v in bm.verts]; F=[[v.index for v in f.verts] for f in bm.faces]; bm.free()
        for (dx,dy,dz),w in tails:
            d=Vector((dx,dy,dz)); L=d.length; d/=L; sd=d.cross(Vector((0,1,0))).normalized(); nn=d.cross(sd); k=len(V); m=5
            for i in range(m+1): t=i/m; c=at+d*L*t+nn*.010*math.sin(t*5); q=w*(.35+.75*math.sin(math.pi*min(1,t*.62+.05))); V+=[c-sd*q+nn*.004,c+nn*.008,c+sd*q+nn*.004,c-nn*.002]
            for i in range(m):
                for j in range(4): F.append((k+i*4+j,k+i*4+(j+1)%4,k+i*4+4+(j+1)%4,k+i*4+4+j))
            F.append(tuple(k+m*4+j for j in range(4)))
        o=new('knot',V,F,True,part); out_normals(o); return give(o,(lambda p:{bone:1.}) if isinstance(bone,str) else bone)
    if 'headkerchief' in G:
        hb=[P['hair']]; o=cap('headkerchief',ez+Hh*.56,ez-Hh*.52,.007,'team',over=hb); give(o,lambda p:{'head':1.}); b_=min((v.co for v in o.data.vertices if v.co.y>hy+.03),key=lambda p:abs(p.x)*3+p.z); knot(Vector((0.006,b_.y+.012,b_.z+.012)),'team',[((.050,.022,-.085),.017),((-.040,.026,-.075),.016)])
    if 'headband' in G:
        NA=26; c=(0,hy); tr=tree([skin,P['hair']],lambda b,p:b in('head','neck_01')); an=[i/NA*math.tau for i in range(NA)]; rows=[]
        for h,g in((-.020,.001),(-.021,.008),(-.010,.012),(.010,.013),(.026,.010),(.027,.002)):
            r=[]
            for a in an: z=ez+Hh*.60+h-.062*(.5-.5*math.cos(a)); d=Vector((math.sin(a),-math.cos(a),0)); q=tr.ray_cast(Vector((*c,z))+d*.4,-d,.4); r.append(pt(c,a,.4-q[3]+g,z))
            rows.append(r)
        give(loft('headband',rows,part='team'),lambda p:{'head':1.})
    if 'goggles' in G:
        NA=26; c=(0,hy); tr=tree([skin,P['hair']],lambda b,p:b in('head','neck_01')); an=[i/NA*math.tau for i in range(NA)]; zf=ez+Hh*.60; zz=lambda a:zf-.030*(.5-.5*math.cos(a)); rows=[]
        def rad_(a,z): d=Vector((math.sin(a),-math.cos(a),0)); q=tr.ray_cast(Vector((*c,z))+d*.4,-d,.4); return .4-q[3] if q[0] is not None else .09
        for h,g in((-.013,.001),(-.013,.006),(.013,.006),(.013,.001)): rows.append([pt(c,a,rad_(a,zz(a))+g,zz(a)+h) for a in an])
        give(loft('strap',rows,part='strap'),lambda p:{'head':1.}); k=K('gog')
        for s in(-1,1):
            a=math.radians(27)*s; r=rad_(a,zf); p=Vector(pt(c,a,r-.004,zf)); d=Vector((math.sin(a)*.72,-math.cos(a),.30)).normalized()
            k.set((.10,.055,.03),.7); k.cyl(p-d*.004,p+d*.016,.0400,.0380,16,caps=False); k.set((.62,.40,.13),.35); k.cyl(p+d*.014,p+d*.026,.0385,.0360,16,caps=False); k.cyl(p+d*.026,p+d*.031,.0360,.0300,16,caps=False); k.set((.045,.20,.23),.1); k.cyl(p+d*.0240,p+d*.0295,.0318,.0316,16)
            for i in range(4): b=i/4*math.tau+.4; u=d.cross(Vector((0,0,1))).normalized(); w=d.cross(u); q=p+d*.018+(u*math.cos(b)+w*math.sin(b))*.0385; k.set((.45,.28,.09),.4); k.cyl(q,q+(u*math.cos(b)+w*math.sin(b))*.004,.0035,seg=5)
        k.set((.10,.055,.03),.7); k.box(0,-(rad_(0,zf)+.010)+hy,zf-.007,.026,.012,.014,.003); o=k.build(); extra.append(o); o['part']='gear'; SC[o.name]=2.0; HARD.add(o.name); give(o,lambda p:{'head':1.})
    # ---- round the neck
    def neckr(z,NA=24): return ring(tree([skin,cloth]+[e for e in extra if e.get('part') in('vest','sweater')],lambda b,p:b in('neck_01','head','spine_03','clavicle_l','clavicle_r') and abs(p.x)<.16),z,nc,NA,far=.3)
    if 'kerchief_f' in G or 'kerchief_b' in G:
        fr='kerchief_f' in G; NA=24; r0=ring(neckT,nz+.030,nc,NA); hold=lambda p:{'spine_03':.65,'neck_01':.35}
        give(tube('kerchief',lambda a:pt(nc,a,r0[int(round(a/math.tau*NA))%NA]+.012,nz+.022-.020*math.cos(a)),lambda a:(.012,.017),NA=NA,NR=7,part='team',wob=.12,seed=3),hold)
        tr=tree([skin,cloth]+[e for e in extra if e.get('part') in('vest','sweater')],trunk); rows=[]; m=8; L=.150 if fr else .185
        for j in range(m+1):
            t=j/m; z=nz+.004+(0 if fr else .028)-L*t; hw=(.088 if fr else .100)*(1-t)**.85+.004; row=[]
            for i in range(9):
                u=i/8*2-1; x=u*hw; z_=z+.018*u*u*(1-t)*(1 if fr else -.8); o_=Vector((x,-.5 if fr else .6,z_)); h=tr.ray_cast(o_,Vector((0,1 if fr else -1,0)),1.); y=h[0].y if h[0] is not None else (nc[1]+(-.05 if fr else .07)); row.append([x,y,z_])
            rows.append(row)
        for _ in range(2): rows=[[[q[0],sum(rows[min(m,max(0,j+a))][min(8,max(0,i+b))][1] for a in(-1,0,1) for b in(-1,0,1))/9,q[2]] for i,q in enumerate(r)] for j,r in enumerate(rows)]
        s=-1 if fr else 1; front=[[(x,y+s*(.010+.005*math.sin(x*70+j)),z) for x,y,z in r] for j,r in enumerate(rows)]; o=loft('bib',front,closed=False,part='team'); give(o,near([cloth],ARM)); 
        a=math.pi if fr else 0; knot(Vector(pt(nc,a,r0[NA//2 if fr else 0]+.026,nz+(.034 if fr else -.002))),'team',[((.045,.03 if fr else -.02,-.055),.013),((-.045,.03 if fr else -.02,-.050),.012)],bone=hold)
    if 'armband' in G:
        a_,b_=hd('upperarm_l'),hd('lowerarm_l'); d=(b_-a_).normalized(); u=d.cross(Vector((0,1,0))).normalized(); w=d.cross(u); tr=tree([skin,cloth],lambda b,p:b in('upperarm_l','lowerarm_l','clavicle_l')); rows=[]; NA=14
        for t,g in((.62,.0),(.62,.007),(.68,.010),(.76,.010),(.82,.007),(.82,.0)):
            c=a_.lerp(b_,t); r=[]
            for i in range(NA): q=u*math.cos(i/NA*math.tau)+w*math.sin(i/NA*math.tau); h=tr.ray_cast(c+q*.2,-q,.2); r.append(c+q*((.2-h[3] if h[0] is not None else .045)+g))
            rows.append(r)
        give(loft('armband',rows,part='team'),lambda p:{'upperarm_l':1.})
    XB=[]
    if 'scarf' in G:
        NA=26; r0=[max(q,.05) for q in neckr(nz+.012,NA)]; r1=ring(neckT,nz+.05,nc,NA); hold=lambda p:(lambda k:{'spine_03':1-k,'neck_01':k})(ss(nz-.02,nz+.09,p.z)*.6)
        give(tube('scarf1',lambda a:pt(nc,a,r1[int(round(a/math.tau*NA))%NA]+.030,nz+.052-.018*math.cos(a)+.008*math.sin(a)),lambda a:(.026,.030),NA=NA,NR=8,part='team',wob=.14,seed=2),hold)
        give(tube('scarf2',lambda a:pt(nc,a,min(.125,r0[int(round(a/math.tau*NA))%NA]*.5+.062),nz+.012-.030*math.cos(a)-.010*math.sin(a+.6)),lambda a:(.030,.028),NA=NA,NR=8,part='team',wob=.16,seed=5),hold)
        tr=tree([skin,cloth],trunk)
        def ribbon(name,x0,x1,z0,z1,face,hw,m,lift,wf,fringe=True):
            rows=[]; s=-1 if face=='front' else 1; ys=[]
            for j in range(m+1):
                t=j/m; z=z0+(z1-z0)*t; x=x0+(x1-x0)*t+.010*math.sin(t*5); q=[]
                for i in range(5):
                    u=i/4*2-1; h=tr.ray_cast(Vector((x+u*hw,s*.7,z)),Vector((0,-s,0)),1.4); q.append(h[0].y if h[0] is not None else None)
                ok=[y for y in q if y is not None]; ys.append((max(ok)*s if s>0 else -min(ok)) if ok else (ys[-1] if ys else .1))
            for k in range(1,len(ys)): ys[k]=max(ys[k],ys[k-1]-.03)
            for j in range(m+1):
                t=j/m; z=z0+(z1-z0)*t; x=x0+(x1-x0)*t+.010*math.sin(t*5); w=hw*(.72+.28*ss(0,.25,t)); y=(ys[j]+lift+.006*math.sin(t*9))*s; th=.0075*s; row=[]
                for u in(-1,-.5,0,.5,1): row.append((x+u*w,y+th*(1-abs(u)**3*.8)+.004*math.sin(u*4+t*7),z))
                for u in(1,.5,0,-.5,-1): row.append((x+u*w,y-th*(1-abs(u)**3*.8)+.004*math.sin(u*4+t*7),z))
                rows.append(row)
            o=loft(name,rows,part='team',cap=True); give(o,wf)
            if fringe:
                V=[];F=[]; x=x1+.010*math.sin(5); y=(ys[-1]+lift)*s
                for i in range(9):
                    u=i/8*2-1; xx=x+u*hw*.94; k=len(V); V+=[(xx-.007,y+.004,z1+.004),(xx+.007,y+.004,z1+.004),(xx+.004,y+.003+.006*math.sin(i*3),z1-.048-.010*math.sin(i*2.3)),(xx-.005,y+.003+.006*math.sin(i*3),z1-.050-.010*math.sin(i*2.3))]; F.append((k,k+1,k+2,k+3))
                give(new(name+'f',V,F,True,'team'),wf)
        nr=near([cloth],ARM+LEG); ribbon('scarf_front',.055,.075,nz+.01,wz+.02,'front',.062,9,.014,lambda p:nr(p))
        z0,z1=nz+.02,kz+.10; zs=[z0-.10,z0-.10+(z1-z0+.10)*.34,z0-.10+(z1-z0+.10)*.67,z1]
        def ws(p):
            q=[('spine_03',z0-.10),('scarf_1',(zs[0]+zs[1])/2),('scarf_2',(zs[1]+zs[2])/2),('scarf_3',(zs[2]+zs[3])/2)]
            if p.z>=q[0][1]: return {'spine_03':1.}
            if p.z<=q[-1][1]: return {'scarf_3':1.}
            for (a,za),(b,zb) in zip(q,q[1:]):
                if za>=p.z>=zb: k=ss(za,zb,p.z); return {a:1-k,b:k}
        bs|={'scarf_1','scarf_2','scarf_3'}; ribbon('scarf_back',-.045,-.060,z0,z1,'back',.066,16,.016,ws); by=[]
        for z in zs: h=tr.ray_cast(Vector((-.05,.7,max(z,wz-.05))),Vector((0,-1,0)),1.4); by.append((h[0].y if h[0] is not None else .1)+.016)
        for k in range(1,4): by[k]=max(by[k],by[k-1]-.02)
        for i in range(3): XB.append(('scarf_%d'%(i+1),'spine_03' if i==0 else 'scarf_%d'%i,(-.05,by[i],zs[i]),(-.055,by[i+1],zs[i+1])))
    # ---- the apron and what is in it
    if 'apron' in G:
        tr=bodyT(); c=(0,hd('pelvis').y); zt,zb=nz-.115,kz+.055; NX=17; rows=[]; m=15; amax=lambda z:math.radians(34+46*ss(wz+.23,wz+.10,z)); prev=None
        for j in range(m+1):
            z=zt+(zb-zt)*j/m; am=amax(z); r=ring(tr,z,c,NX,a0=-am,a1=am); hw=[q for q in r]
            for _ in range(3): hw=[(hw[max(0,i-1)]+hw[i]+hw[min(NX-1,i+1)])/3 for i in range(NX)]
            r=[max(a,b) for a,b in zip(hw,r)]
            if z<wz: m_=max(r[NX//2-3:NX//2+4]); r=[max(q,min(m_,q+.05)) if abs(i-NX//2)<5 else q for i,q in enumerate(r)]
            if prev and z<wz+.02: r=[max(q,p-.004) for q,p in zip(r,prev)]
            prev=r; rows.append([pt(c,-am+2*am*i/(NX-1),r[i]+.015+.006*ss(wz+.02,wz-.06,z)+(.004*math.sin(i*1.3)*ss(wz,kz,z)),z) for i in range(NX)])
        nr=near([cloth,skin],ARM+LEG); nl=near([cloth],ARM,8)
        def w(p):
            if p.z>wz+.02: return nr(p)
            k=max(ss(wz+.02,wz-.20,p.z)*.86,.98*sum(x for b,x in nl(p).items() if b.startswith(LEG))*ss(wz-.05,wz-.17,p.z)); s=ss(-.055,.055,p.x); return {'pelvis':1-k,'thigh_l':k*s,'thigh_r':k*(1-s)}
        def edge(rows):          # the cut edge of thick leather, all the way round
            C_=Vector((c[0],c[1],0)); inn=lambda p:tuple(Vector(p)-(Vector((p[0],p[1],0))-C_).normalized()*.007); rr=[[inn(q) for q in rows[0]]]+rows+[[inn(q) for q in rows[-1]]]; return [[inn(r[0])]+list(r)+[inn(r[-1])] for r in rr]
        give(loft('apron',edge(rows),closed=False,part='apron'),w); AP=BVHTree.FromPolygons([Vector(p) for r in rows for p in r],[(j*NX+i,j*NX+i+1,j*NX+NX+i+1,j*NX+NX+i) for j in range(m) for i in range(NX-1)])
        def onap(a,z,out): d=Vector((math.sin(a),-math.cos(a),0)); h=AP.ray_cast(Vector((*c,z))+d*.6,-d,.6); r=(.6-h[3]) if h[0] is not None else .16; return Vector(pt(c,a,r+out,z))
        pk=[]; zp=wz+.015; PH=.165
        for a0,a1 in((-64,-24),(-20,20),(24,64)):          # three pockets that gape at the top
            rs=[]
            for t in np.linspace(0,1,5): rs.append([tuple(onap(math.radians(a0+(a1-a0)*i/6),zp-PH*t,(.020*(1-t)**1.3+.005)*(math.sin(math.pi*i/6)**.5 if 0<i<6 else .12)+.001)) for i in range(7)])
            rs=[[tuple(Vector(q)-(Vector((q[0],q[1],0))-Vector((c[0],c[1],0))).normalized()*.006) for q in rs[0]]]+rs; pk.append(rs)
            give(loft('pocket',rs,closed=False,part='pocket'),w)
        nk=ring(tree([skin,cloth],lambda b,p:b in('neck_01','spine_03','clavicle_l','clavicle_r')),nz+.02,nc,24)
        for s in(-1,1):          # straps over the shoulders, a belt round the waist
            p0=Vector(rows[0][1 if s<0 else NX-2]); path=[]; tr2=tree([cloth],trunk); zq=shz-.13
            for t in np.linspace(.04,1,11): ang=t*math.pi; x=p0.x+(s*.078-p0.x)*min(1,t*2) if t<.5 else s*.078*(1-(t-.5)*.7); o_=Vector((x,-math.cos(ang)*.5,zq+math.sin(ang)*.5)); h=tr2.ray_cast(o_,(Vector((x,.0,zq))-o_).normalized(),.6); path.append(h[0]+(o_-Vector((x,.0,zq))).normalized()*.011 if h[0] is not None else None)
            for t in np.linspace(.12,1,7): x=s*(.051-.125*t); z=zq+(wz+.085-zq)*t; h=tr2.ray_cast(Vector((x,.6,z)),Vector((0,-1,0)),.7); path.append(h[0]+Vector((0,.008,0)) if h[0] is not None else None)
            path=[p0]+[q for q in path if q is not None]; V=[];F=[]
            for i,p in enumerate(path): V+=[p+Vector((-.016,0,0)),p+Vector((.016,0,0))]
            for i in range(len(path)-1): F.append((2*i,2*i+1,2*i+3,2*i+2))
            o=new('astrap',V,F,True,'strap2'); give(o,near([cloth],ARM))
        NA=26; r=ring(tr,wz+.085,c,NA,hull=True); give(loft('abelt',[[pt(c,i/NA*math.tau,r[i]+g,wz+.085+h) for i in range(NA)] for h,g in((-.016,.010),(-.016,.019),(.016,.019),(.016,.010))],part='strap2'),nr)
        if 'tools' in G:
            k=K('tools'); wood=(.42,.23,.09); steel=(.36,.37,.38); W_=[]
            def stick(a,z,tip,fn):
                """a tool standing in a pocket; fn draws it upwards from its own origin"""
                q=onap(math.radians(a),z,.014); n0=len(k.v); rz_=a; 
                with k.at(q.x,q.y,q.z,rz=rz_,ry=tip): fn()
                W_.append((n0,len(k.v),q))
            def driver(c1):
                def f(): k.set(steel,.4); k.cyl((0,0,-.08),(0,0,.012),.0035,seg=6); k.set(c1,.4); k.cyl((0,0,.010),(0,0,.020),.008,.013,8); k.cyl((0,0,.020),(0,0,.075),.013,.0135,8); k.cyl((0,0,.075),(0,0,.086),.0135,.008,8)
                return f
            def wrench():
                k.set(steel,.4); k.box(0,0,-.08,.020,.008,.19,.002); k.box(0,0,.105,.046,.010,.022,.003); [k.box(s*.017,0,.125,.013,.010,.026,.003) for s in(-1,1)]
            def hammer():
                k.set(wood,.6); k.cyl((0,0,-.12),(0,0,.10),.0105,.0125,8); k.set((.20,.21,.22),.45); k.box(0,0,.10,.030,.028,.030,.004); k.cyl((.012,0,.115),(.062,0,.115),.014,.0165,8); k.beam((-.012,0,.118),(-.066,0,.104),.022,.012)
            def brush(): k.set(wood,.6); k.cyl((0,0,-.05),(0,0,.050),.008,.010,8); k.set((.62,.42,.14),.4); k.box(0,0,.050,.042,.015,.020,.002); k.set((.75,.66,.48),.9); k.box(0,0,.070,.040,.012,.034,.003)
            def rule(): k.set((.80,.60,.16),.6); [k.box(0,(i-1)*.0045,-.06,.022,.0038,.135-.012*i,.0008) for i in range(3)]
            def pliers(): k.set((.62,.10,.05),.5); [k.cyl((s*.006,0,.0),(s*.021,0,.082),.0075,.0085,7) for s in(-1,1)]; k.set((.2,.2,.21),.45); k.box(0,0,-.03,.022,.010,.036,.002)
            stick(-52,zp-.01,8,wrench); stick(-38,zp-.005,-6,driver((.65,.07,.03))); stick(-30,zp+.0,5,driver((.09,.22,.42))); stick(-10,zp-.005,-7,brush); stick(9,zp+.005,6,rule); stick(34,zp-.0,-8,pliers); stick(53,zp+.02,-10,hammer)
            nm=len(k.v); o=k.build(merge=False); o['part']='gear'; extra.append(o); SC[o.name]=1.4; HARD.add(o.name); ow=[None]*nm
            for a,b,q in W_: x={'pelvis':1.}; ow[a:b]=[x]*(b-a)
            it=iter(range(nm)); give(o,lambda p:ow[next(it)])
    if 'vest' in G and 0: pass
    # ---- take away what nobody can see: hair under a hat, skin under cloth, cloth under a coat
    hats=[e for e in extra if e.name.split('.')[0] in('hat','beanie','headkerchief')]
    if hats:
        bt=tree(hats); o=P['hair']; bm=bmesh.new(); bm.from_mesh(o.data); C=Vector((0,hy,ez+Hh*.2)); dl=[]
        lowz=min(v.co.z for e in hats for v in e.data.vertices) if 'hat' not in G else hatz
        for v in bm.verts:
            d=(v.co-C); L=d.length; h=bt.ray_cast(C,d/L,L+.12)
            if (h[0] is not None and (h[3]<L+.10)) or ('hat' in G and v.co.z>hatz-.002) or (v.co.z>ez+Hh*.55 and 'hat' not in G): dl.append(v)
        bmesh.ops.delete(bm,geom=dl,context='VERTS'); bm.to_mesh(o.data); bm.free()
    def hide(o,over,reach,rings=1,only=None):
        bt=tree(over); bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bm.normal_update(); hid=[]
        for v in bm.verts:
            n=v.normal; e1=n.orthogonal().normalized(); e2=n.cross(e1); cnt=sum(bt.ray_cast(v.co-d*.004,d,reach)[0] is not None for d in(n,(n+e1*.7).normalized(),(n-e1*.7).normalized(),(n+e2*.7).normalized(),(n-e2*.7).normalized())); hid.append(cnt>=4 and (only is None or only(v.co)))
        for _ in range(rings): hid=[h and all(hid[e.other_vert(v).index] for e in v.link_edges) for v,h in zip(bm.verts,hid)]
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if hid[v.index]],context='VERTS'); bm.to_mesh(o.data); bm.free()
    by=lambda *n:[e for e in extra if e.get('part') in n]
    lid=(wz-.045-.022) if 'sweater' in G else (wz+kz)/2-.055+.15 if 'coat' in G else None
    if lid: bm=bmesh.new(); bm.from_mesh(cloth.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>lid],context='VERTS'); bm.to_mesh(cloth.data); bm.free()
    if sp.get('sleeve'):          # rolled sleeves: cloth below here is cut off
        o=cloth; lim=sp['sleeve']; bm=bmesh.new(); bm.from_mesh(o.data); dl=[]
        for v in bm.verts:
            s='l' if v.co.x>0 else 'r'; a_,b_=hd('lowerarm_'+s),hd('hand_'+s); t=(v.co-a_).dot(b_-a_)/(b_-a_).length_squared
            if t>lim and abs(v.co.x)>shx+.08 and v.co.z>wz-.25 and (v.co-(a_+(b_-a_)*t)).length<.12: dl.append(v)
        bmesh.ops.delete(bm,geom=dl,context='VERTS'); bm.to_mesh(o.data); bm.free(); tr=tree([cloth],lambda b,p:b.startswith(('lowerarm','upperarm'))); 
        for s in 'lr':
            a_,b_=hd('lowerarm_'+s),hd('hand_'+s); d=(b_-a_).normalized(); u=d.cross(Vector((0,1,0))).normalized(); w=d.cross(u); rows=[]; NA=14; f_=lim*(b_-a_).length
            for h,g in((-.050,.002),(-.052,.010),(-.030,.013),(-.004,.012),(.002,.006),(-.004,-.006)):
                c=a_+d*(f_+h); c2=a_+d*(f_-.03); r=[]
                for i in range(NA): q=u*math.cos(i/NA*math.tau)+w*math.sin(i/NA*math.tau); z=tr.ray_cast(c2+q*.15,-q,.15); r.append(c+q*((.15-z[3] if z[0] is not None else .05)+g+.002*math.sin(i*2.3)))
                rows.append(r)
            give(loft('roll_'+s,rows,part='roll'),lambda p,s=s:{'lowerarm_'+s:1.})
    over=by('coat','vest','sweater','boots','bootcuff','rib','apron')
    if over: hide(cloth,over,.075,rings=1)
    bm=bmesh.new(); bm.from_mesh(cloth.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=3e-4); bm.to_mesh(cloth.data); bm.free()
    hide(P['shoe'],[cloth]+by('boots','coat'),.09,rings=1,only=lambda p:p.z>ground+.075)
    bm=bmesh.new(); bm.from_mesh(skin.data); bm.verts.ensure_lookup_table(); d=dom(skin); bmesh.ops.delete(bm,geom=[v for v in bm.verts if (d[v.index].startswith(('thigh','calf','foot','pelvis','spine_01','spine_02')) or d[v.index].startswith(('spine_03','clavicle')) and v.co.z<shz-.035 and not(v.co.y<hy and v.co.z>nz-.12)) and not(who=='p3' and wz-.16<v.co.z<wz-.03 and abs(v.co.x)<.11)],context='VERTS'); bm.to_mesh(skin.data); bm.free()
    hide(skin,[cloth,P['shoe']]+by('coat','vest','sweater','boots','rib','hat','hood','roll')+[e for e in extra if e.name.split('.')[0] in('beanie','beanierim','headkerchief')],.09,rings=1,only=lambda p:not(abs(p.x)<.075 and p.y<hy-.02 and ez-Hh*1.15<p.z<ez+Hh*.55))
    # inside of the mouth and everything loose inside the head: gone
    bm=bmesh.new(); bm.from_mesh(skin.data); sk=tree([skin]); dl=[]
    for f in bm.faces:
        c=f.calc_center_median()
        if abs(c.x)<.032 and ez-Hh*.95<c.z<ez-Hh*.45 and c.y<hy+.03 and sk.ray_cast(c+Vector((0,-.003,0)),Vector((0,-1,0)),.08)[0] is not None and sk.ray_cast(c+Vector((0,-.003,0)),Vector((0,-.8,.6)),.05)[0] is not None: dl.append(f)
    bmesh.ops.delete(bm,geom=dl,context='FACES'); bm.to_mesh(skin.data); bm.free()
    # thinner: the face and hands keep more than the rest
    tris=lambda o:sum(len(p.vertices)-2 for p in o.data.polygons)
    def cut(o,n,keep=None):
        if tris(o)<=n: return
        act(o); m=o.modifiers.new('d','DECIMATE')
        if keep:
            g=o.vertex_groups.new(name='_k'); d=dom(o); [g.add([v.index],keep(v.co,d[v.index]),'REPLACE') for v in o.data.vertices]; m.vertex_group='_k'; m.vertex_group_factor=1.
        m.ratio=n/tris(o); bpy.ops.object.modifier_apply(modifier='d')
        if keep: o.vertex_groups.remove(o.vertex_groups['_k'])
    print('SAY before',{n:tris(o) for n,o in P.items()},{o.name:tris(o) for o in extra}); used=sum(tris(o) for o in extra); lim=dict(shoe=380,hair=sp.get('hairtris',620)); rest=6300-used-min(lim['shoe'],tris(P['shoe']))-min(lim['hair'],tris(P['hair']))-96; ns=min(tris(skin),max(1500,int(rest*.62))); nc_=max(700,rest-ns)
    cut(skin,ns,lambda p,b:.10 if b=='head' and p.y<hy-.045 and ez-Hh*1.1<p.z<ez+Hh*.35 else .35 if b=='head' else .22 if b.startswith('hand') else 1.); cut(cloth,nc_); cut(P['shoe'],lim['shoe']); cut(P['hair'],lim['hair'])
    for n,o in P.items(): o['uvok']=1; o['part']=n; SC[o.name]={'skin':1.,'eyes':1.3,'hair':.9}.get(n,1.)
    allo=[*P.values(),*extra]; names=[]; print('SAY after',{o.name:tris(o) for o in allo if o.name in[q.name for q in P.values()]})
    for o in allo:
        me=o.data
        while len(me.uv_layers)>1: me.uv_layers.remove(me.uv_layers[-1])
        if not me.uv_layers: me.uv_layers.new(name='uv')
        me.uv_layers[0].name='uv'; l=me.uv_layers.new(name='atlas'); a=np.empty(len(me.loops)*2,'f4'); me.uv_layers['uv'].data.foreach_get('uv',a); l=me.uv_layers['atlas']; l.data.foreach_set('uv',a); me.materials.clear(); [me.color_attributes.remove(a) for a in list(me.color_attributes) if a.name!='c']
        if 'c' not in me.color_attributes: a=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); a.data.foreach_set('color',np.ones(len(me.loops)*4,'f4'))
        p=o['part']; names.append(p) if p not in names else None; n=len(me.polygons); a=me.attributes.new('pid','INT','FACE'); a.data.foreach_set('value',[names.index(p)]*n); sc=np.full(n,SC[o.name],'f4')
        if p=='skin':
            d=dom(o)
            for q in me.polygons:
                b={d[i] for i in q.vertices}; c=q.center
                zo=0
                if 'head' in b: zo=1 if (c.y<hy-.005 and ez-Hh*1.15<c.z<ez+Hh*.72 and abs(c.x)<.078) else 2; sc[q.index]=2.5 if zo==1 else 1.1
                elif any(x.startswith('hand') for x in b): zo=3; sc[q.index]=1.5
                if zo:
                    for li in q.loop_indices: me.uv_layers['atlas'].data[li].uv.x+=5*zo
        if not o.get('uvok'): me.uv_layers.active=me.uv_layers['atlas']; act(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66),island_margin=.001); bpy.ops.object.mode_set(mode='OBJECT'); me=o.data
        a=me.attributes.new('scale','FLOAT','FACE'); a.data.foreach_set('value',sc); a=me.attributes.new('hard','INT','FACE'); a.data.foreach_set('value',[int(o.name in HARD)]*n)
    act(allo[0]); [o.select_set(True) for o in allo]; bpy.ops.object.join(); J=view.objects.active; J.name=who; me=J.data
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    # ---- the picture layout: every piece flat, the face bigger, everything in the player's colour together in its own box
    me.uv_layers.active=me.uv_layers['atlas']
    n=len(me.polygons); sc=np.empty(n,'f4'); me.attributes['scale'].data.foreach_get('value',sc); pid=np.empty(n,'i4'); me.attributes['pid'].data.foreach_get('value',pid); hard=np.empty(n,'i4'); me.attributes['hard'].data.foreach_get('value',hard); uv=np.empty(len(me.loops)*2,'f4'); me.uv_layers['atlas'].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2); team=pid==names.index('team')
    # smart_project gives every piece the same dots a metre; islands that mix scales take the mean
    par=list(range(n)); 
    def fi(i):
        while par[i]!=i: par[i]=par[par[i]]; i=par[i]
        return i
    seen={}; vi=np.array([p.vertices[:] for p in me.polygons]); q_=np.round(uv*40000).astype(int)
    for f in range(n):
        for c in range(3):
            k=(int(vi[f,c]),int(q_[f,c,0]),int(q_[f,c,1])); g=seen.setdefault(k,f); a,b=fi(f),fi(g); par[a]=b
    isl=np.array([fi(i) for i in range(n)]); 
    co=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); A3=np.linalg.norm(np.cross(co[vi[:,1]]-co[vi[:,0]],co[vi[:,2]]-co[vi[:,0]]),axis=1)/2; A2=np.abs((uv[:,1,0]-uv[:,0,0])*(uv[:,2,1]-uv[:,0,1])-(uv[:,2,0]-uv[:,0,0])*(uv[:,1,1]-uv[:,0,1]))/2; hp=names.index('hair')
    if (pid==hp).any(): m=pid==hp; r_=np.median(np.sqrt(A3[m]/np.maximum(A2[m],1e-12))); uv[m]=uv[m]*r_*.9; A2[m]=A3[m]; isl[m]=isl[np.where(m)[0][0]]          # hair keeps its own sheet in one piece
    for i in np.unique(isl):
        m=isl==i
        if pid[m][0]==hp: continue
        s=float(np.mean(sc[m]))*math.sqrt(A3[m].sum()/max(A2[m].sum(),1e-10)); c=uv[m].mean((0,1)); uv[m]=(uv[m]-c)*min(s,4e3)+c
    def put(u): me.uv_layers['atlas'].data.foreach_set('uv',u.astype('f4').ravel())
    def pack(mask,u):
        put(u); bm=bmesh.new(); bm.from_mesh(me); bm.free(); me.polygons.foreach_set('select',mask); me.edges.foreach_set('select',[False]*len(me.edges)); me.vertices.foreach_set('select',[False]*len(me.vertices)); me.polygons.foreach_set('hide',~mask); me.update()
        act(J); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=.0035,rotate=True,rotate_method='CARDINAL',scale=True,margin_method='FRACTION'); bpy.ops.object.mode_set(mode='OBJECT'); o=np.empty(len(me.loops)*2,'f4'); me.uv_layers['atlas'].data.foreach_get('uv',o); me.polygons.foreach_set('hide',np.zeros(n,bool)); return o.reshape(-1,3,2)
    ar=lambda u:np.abs((u[:,1,0]-u[:,0,0])*(u[:,2,1]-u[:,0,1])-(u[:,2,0]-u[:,0,0])*(u[:,1,1]-u[:,0,1])).sum()/2
    ut=pack(team,uv); tb0,tb1=ut[team].min((0,1)),ut[team].max((0,1)); kt=math.sqrt(ar(uv[team])/max(ar(ut[team]),1e-9)); tw=(tb1-tb0)*kt+.012*0          # size of the box at the same scale as the rest
    # a stand-in quad holds the place of the box while the others are packed around it
    me2=bpy.data.meshes.new('hold'); me2.from_pydata([(0,0,9),(1,0,9),(1,1,9),(0,1,9)],[],[(0,1,2),(0,2,3)]); h=bpy.data.objects.new('hold',me2); scn.collection.objects.link(h); me2.uv_layers.new(name='uv'); l=me2.uv_layers.new(name='atlas'); qd=np.array([[0,0],[tw[0],0],[tw[0],tw[1]],[0,0],[tw[0],tw[1]],[0,tw[1]]])+3; l.data.foreach_set('uv',qd.astype('f4').ravel())
    for a,t,v in(('pid','INT',-1),('hard','INT',0),('scale','FLOAT',1.)): x=me2.attributes.new(a,t,'FACE'); x.data.foreach_set('value',[v]*2)
    put(uv); act(J); h.select_set(True); bpy.ops.object.join(); me=J.data; me.uv_layers.active=me.uv_layers['atlas']; n2=len(me.polygons); u=np.empty(len(me.loops)*2,'f4'); me.uv_layers['atlas'].data.foreach_get('uv',u); u=u.reshape(-1,3,2); m2=np.r_[~team,[True,True]]; n=n2; uo=pack(m2,u); hq=uo[-2:]; src=qd.reshape(2,3,2)-3; M_=np.linalg.lstsq(np.c_[src.reshape(-1,2),np.ones(6)],hq.reshape(-1,2),rcond=None)[0]
    tq=(ut[team]-tb0)*kt; uo[:-2][team]=np.c_[tq.reshape(-1,2),np.ones(len(tq)*3)].dot(M_).reshape(-1,3,2); box=[*hq.min((0,1)),*hq.max((0,1))]; put(uo)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().z>8],context='FACES'); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bm.to_mesh(me); bm.free(); n=len(me.polygons); print('SAY box',[round(float(x),3) for x in box],'filled',round(float(ar(uo[:-2])),3),'islands',len(np.unique(isl)))
    # ---- soft shade in the corners
    N=1024; im=bpy.data.images.new('at',N,N,alpha=False,float_buffer=True); m=bpy.data.materials.new('b'); m.use_nodes=True; t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=im; m.node_tree.nodes.active=t; me.materials.clear(); me.materials.append(m); me.polygons.foreach_set('material_index',[0]*n); scn.cycles.samples=48; scn.world.light_settings.distance=.30; act(J); pq=np.empty(n,'i4'); me.attributes['pid'].data.foreach_get('value',pq); hvv=sorted({i for f in np.where(pq==names.index('hair'))[0] for i in me.polygons[f].vertices})
    for i in hvv: me.vertices[i].co.z+=20
    me.update(); bpy.ops.object.bake(type='AO',margin=6,use_clear=True)
    for i in hvv: me.vertices[i].co.z-=20
    me.update()
    ao=np.array(im.pixels[:],'f4').reshape(N,N,4)[...,0]
    # ---- out
    V=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',V); F=np.array([p.vertices[:] for p in me.polygons]); rd=lambda k:(lambda a:(me.uv_layers[k].data.foreach_get('uv',a),a.reshape(-1,3,2))[1])(np.empty(len(me.loops)*2,'f4')); at=lambda k,t:(lambda a:(me.attributes[k].data.foreach_get('value',a),a)[1])(np.empty(n,t)); c=np.empty(len(me.loops)*4,'f4'); me.color_attributes['c'].data.foreach_get('color',c)
    allb=bones+[x[0] for x in XB]; bi={b:i for i,b in enumerate(allb)}; gn={g.index:g.name for g in J.vertex_groups}; W=np.zeros((len(me.vertices),len(allb)),'f4')
    for v in me.vertices:
        for g in v.groups:
            if gn[g.group] in bi: W[v.index,bi[gn[g.group]]]+=g.weight
    s=W.sum(1,keepdims=True); print('SAY loose points',int((s==0).sum())); W=W/np.maximum(s,1e-9); W[s[:,0]==0,bi['pelvis']]=1; R=[np.array(<email>[b].matrix_local) for b in bones]; par_=[rig.data.bones[b].parent.name if rig.data.bones[b].parent else '' for b in bones]
    for b,p,a,z in XB: a,z=Vector(a),Vector(z); y=(z-a).normalized(); x=Vector((1,0,0)); x=(x-y*x.dot(y)).normalized(); w=x.cross(y); R.append(np.array(Matrix(((x.x,y.x,w.x,a.x),(x.y,y.y,w.y,a.y),(x.z,y.z,w.z,a.z),(0,0,0,1))))); par_.append(p)
    np.savez_compressed(HERE+'/out/%s.npz'%who,V=V.reshape(-1,3),F=F,U=rd('atlas'),S=rd('uv'),pid=at('pid','i4'),hard=at('hard','i4'),C=c.reshape(-1,3,4)[...,:3],W=W,rest=np.array(R,'f8'),ao=ao.astype('f2'),info=json.dumps(dict(names=names,bones=allb,par=par_,box=[float(x) for x in box],ground=float(ground),ez=ez,ey=ey,ex=ex,hy=hy,Hh=Hh,top=top,wz=wz,nz=nz,kz=kz,az=az,shx=shx,shz=shz)))
    print('SAY PERSON',who,'tris',n,'points',len(me.vertices),'tall %.2f'%(top-ground),'%.0f s'%(time.time()-T0))
for w in A[0].split(','): build(w)
