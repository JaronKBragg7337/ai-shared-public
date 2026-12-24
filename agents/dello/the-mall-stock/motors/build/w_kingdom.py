# The King's Chest: the Kingdom's own loose pieces (C:/Users/lilli/Projects/kingdom/pieces, read only) with its own pictures and tints
import re
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from w_common import *
KD='C:/Users/lilli/Projects/kingdom/'; TX=KD+'game/assets/tex/'
MATS=json.load(open(KD+'pieces/pieces.json'))['materials']
ROU={'iron':.45,'steel':.5,'gilt':.28,'pewter':.35,'velvet':.95,'bedred':.95,'green':.95,'dwood':.5,'wax':.5,'glass':.1,'water':.08}
METAL={'iron':.45,'steel':.75,'gilt':1,'pewter':.85}
def paint(obs,keep_vc=()):
    """give every material name its real picture or colour, as the game does"""
    seen=set()
    for o in obs:
        has_vc=len(o.data.color_attributes)>0
        for m in o.data.materials:
            if not m or m.name in seen: continue
            seen.add(m.name); n=m.name.split('.')[0]
            if n not in MATS: continue
            src,tile,tint=MATS[n]; tint=[.3,.3,.32] if n=='steel' else tint; m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); out=nt.nodes.new('ShaderNodeOutputMaterial'); b=nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(b.outputs[0],out.inputs[0])
            b.inputs['Roughness'].default_value=ROU.get(n,.85); b.inputs['Metallic'].default_value=METAL.get(n,0)
            col=None
            if src:
                kind,name=src.split(':'); t=nt.nodes.new('ShaderNodeTexImage')
                t.image=bpy.data.images.load(TX+(name+'.webp' if kind=='src' else name),check_existing=True); col=t.outputs[0]
                if kind=='src' or n.startswith('hide'):
                    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/tile,)*3; t.projection='BOX'; t.projection_blend=.2; nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],t.inputs[0])
            def mul(a,v):
                x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.clamp_result=False; x.inputs[0].default_value=1
                if a is None: x.inputs[6].default_value=(1,1,1,1)
                else: nt.links.new(a,x.inputs[6])
                if hasattr(v,'links'): nt.links.new(v,x.inputs[7])
                else: x.inputs[7].default_value=(*v,1)
                return x.outputs[2]
            col=mul(col,tint)
            if has_vc and n in keep_vc:
                v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name=o.data.color_attributes[0].name; col=mul(col,v.outputs[0])
            nt.links.new(col,b.inputs['Base Color'])
def piece(name,at=(0,0,0),rz=0):
    obs=load(KD+'pieces/%s.glb'%name); paint(obs); flatten(obs,Matrix.Translation(at)@Matrix.Rotation(math.radians(rz),4,'Z')); return obs
def banner(id):
    """the Kingdom's arms on a clean swallow-tailed cloth (the game's loose piece folds over itself at the tails), on an iron rod"""
    W,H,nx,nz=1.1,2.5,16,24; me=bpy.data.meshes.new('cloth'); V=[]; UV=[]
    low=lambda u: .27*(1-abs(2*u-1))      # the notch between the two tails
    for j in range(nz+1):
        for i in range(nx+1):
            u=i/nx; t=j/nz; z=low(u)+(H-low(u))*t; V.append(((u-.5)*W,.022*math.sin(u*7+t*2)*(1-t*.8),z)); UV.append((u,z/H))
    F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]
    me.from_pydata(V,[],F); me.update(); l=me.uv_layers.new(name='uv')
    for p in me.polygons:
        p.use_smooth=True
        for li in p.loop_indices: l.data[li].uv=UV[me.loops[li].vertex_index]
    m=bpy.data.materials.new('banner_arms'); me.materials.append(m); o=bpy.data.objects.new('cloth',me); bpy.context.scene.collection.objects.link(o); paint([o])
    k=K('rod'); k.set((.06,.055,.05),.45,1); k.cyl((-.64,0,H+.015),(.64,0,H+.015),.018,seg=10)
    k.set((.6,.42,.12),.3,1); [k.lathe([(0,-.035),(.032,-.015),(.032,.015),(0,.035)],s*.66,0,H+.015,seg=10,axis='x') for s in (-1,1)]
    r=k.build(); rk_materials(); finish(id,[o,r],size=1024,view=(-.4,-1.6,.2),ao=.2,ao_dist=.1)
def crisp(obs,deg=38):
    '''round things stay round, corners stay corners (the game pieces come in smoothed all over, which leaves grey wedges on candles)'''
    for o in obs:
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0002); bpy.ops.object.mode_set(mode='OBJECT')
        if o.data.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(deg))
def candle(obs):
    '''the game's candle has six sides, fine from across a hall; here you stand in front of it, so it gets a turned one: melted well, wick, drips'''
    import bmesh; first=list(obs)
    for o in first:
        me=o.data; wax=[i for i,m in enumerate(me.materials) if m and re.search('wax|candle|tallow',m.name,re.I)]; mw=o.matrix_world
        F=[p.index for p in me.polygons if p.material_index in wax]
        if not F: print('NO WAX',[m.name for m in me.materials]); continue
        V_=[<email>[i].co for f in F for i in me.polygons[f].vertices]; z0=min(v.z for v in V_); z1=max(v.z for v in V_); cx=(min(v.x for v in V_)+max(v.x for v in V_))/2; cy=(min(v.y for v in V_)+max(v.y for v in V_))/2; r=(max(v.x for v in V_)-min(v.x for v in V_))/2; mat=me.materials[wax[0]]
        bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in F],context='FACES'); bm.to_mesh(me); bm.free()
        def turned(pr,seg,wob=0):
            vs=[];fs=[]
            for j,(q,z) in enumerate(pr):
                for k in range(seg):
                    a=k/seg*math.tau; w=1+wob*(math.sin(a*3+1)+.6*math.sin(a*5+2))*(1 if j<len(pr)*.6 else 0); vs.append((cx+math.cos(a)*q*w,cy+math.sin(a)*q*w,z+(wob*.05*math.sin(a*2+.7) if q>r*.5 and z>z1-.03 else 0)))
            for j in range(len(pr)-1):
                for k in range(seg): fs.append((j*seg+k,j*seg+(k+1)%seg,(j+1)*seg+(k+1)%seg,(j+1)*seg+k))
            fs.append(tuple((len(pr)-1)*seg+k for k in range(seg))); return vs,fs
        def add(n,vs,fs,m):
            d=bpy.data.meshes.new(n); d.from_pydata(vs,[],fs); d.materials.append(m); d.uv_layers.new(name='UVMap'); q=bpy.data.objects.new(n,d); bpy.context.scene.collection.objects.link(q); [setattr(p,'use_smooth',True) for p in d.polygons]; obs.append(q); return q
        T=z1-.012; add('wax',*turned([(r*1.04,z0),(r*1.0,z0+.03),(r*.985,(z0+T)/2),(r*.97,T-.03),(r*.965,T-.008),(r*.93,T-.001),(r*.84,T),(r*.72,T-.005),(r*.40,T-.008),(r*.10,T-.007)],28,.012),mat)
        for a,l in ((.6,.075),(2.5,.045),(4.3,.10)):
            x,y=cx+math.cos(a)*r*.985,cy+math.sin(a)*r*.985; vs=[];fs=[]; n=9
            for j in range(n):
                t=j/(n-1); q=.0032+.0014*math.sin(t*3.1)+(.0022*max(0,1-abs(t-.12)/.16)); z=T-.001-l*(1-t)
                if j in(0,n-1): q*=.3
                for k in range(8): b=k/8*math.tau; vs.append((x+math.cos(b)*q,y+math.sin(b)*q,z))
            for j in range(n-1):
                for k in range(8): fs.append((j*8+k,j*8+(k+1)%8,(j+1)*8+(k+1)%8,(j+1)*8+k))
            add('drip',vs,fs,mat)
        k=bpy.data.materials.new('wick'); k.use_nodes=True; k.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.02,.015,.012,1); vs,fs=turned([(.0016,T-.010),(.0016,T+.006),(.0012,z1)],8); add('wick',vs,fs,k)
    return obs
def one(name,sharp=0,wax=0,**kw):
    def f(id):
        obs=piece(name); paint(obs)
        if sharp: crisp(obs,sharp)
        if wax: candle(obs)
        finish(id,obs,**kw)
    return f
def board(id):
    obs=piece('table_cloth'); top=max((o.matrix_world@Vector(c)).z for o in obs for c in o.bound_box)-.003
    for name,x,y,r in (('jug',-.55,.08,30),('jug',.62,.14,-60),('cup',-.34,-.16,0),('cup',.10,.18,0),('cup',.48,-.2,0),('loaf',-.08,-.08,25),('loaf',.14,-.14,-40),('loaf',.02,.04,80),('cheese',.33,.04,0),('bowl',-.80,-.1,0),('bowl',.88,-.12,0),('candle',-.95,.18,0),('candle',.98,.18,0),('ham',-1.0,-.14,0)):
        if name=='ham': continue
        o=piece(name,(x,y,top),r); obs+=o
    finish(id,obs,size=1024,view=(-.7,-1.4,.95))
def crown(id):
    A=load(S+'king.glb'); king=[o for o in A if o.name.startswith('king_near')][0]
    for md in list(king.modifiers): king.modifiers.remove(md)
    flatten([king]); me=king.data; names=[m.name.split('.')[0] for m in me.materials]
    top=max(v.co.z for v in me.vertices); bm=bmesh.new(); bm.from_mesh(me)
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if not(names[f.material_index]=='gold' and f.calc_center_median().z>top-.2)],context='FACES'); bm.to_mesh(me); bm.free()
    print('CROWN faces',len(me.polygons))
    for o in A:
        if o!=king: bpy.data.objects.remove(o)
    me.materials.clear(); m=bpy.data.materials.new('gold'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.85,.58,.17,1); b.inputs['Metallic'].default_value=.95; b.inputs['Roughness'].default_value=.24; me.materials.append(m)
    for p in me.polygons: p.material_index=0
    k=K('jewels'); P=np.array([v.co[:] for v in me.vertices]); c=(P.max(0)+P.min(0))/2; h=P[:,2].min()
    band=P[P[:,2]<h+.04]; print('CROWN z',h,P[:,2].max(),np.percentile(P[:,2],[5,25,50]))
    for i in range(8):
        a=i/8*math.tau+.39; d=np.array((math.cos(a),math.sin(a))); R=P[:,:2]-c[:2]; rad=np.linalg.norm(R,axis=1); near=(R@d)/np.maximum(rad,1e-6)>.93
        low=P[near&(P[:,2]<P[near][:,2].min()+.035)]; rr=np.linalg.norm(low[:,:2]-c[:2],axis=1).max(); z=(low[:,2].min()+low[:,2].max())/2+.012
        k.set(((.5,.02,.03),(.02,.07,.35))[i%2],.08); k.lathe([(0,-.009),(.008,-.004),(.008,.004),(0,.009)],c[0]+d[0]*(rr-.001),c[1]+d[1]*(rr-.001),z,seg=8,smooth=False)
    j=k.build(); rk_materials(); finish(id,[king,j],size=512,ao_dist=.06,view=(-.8,-1.4,.75))
def cottage(id):
    obs=load(S+'cottage.glb'); MATS['thatch'][2]=[1.45,1.12,.62]; paint(obs); flatten(obs); finish(id,obs,size=2048,tris_max=14000,view=(1.3,1.1,.55),ao_dist=1.0)
def animal(kind):
    def f(id):
        A=load(S+'rig_%s.glb'%kind); obs=[o for o in A if o.name.split('.')[0]==kind]
        for o in obs:
            for md in list(o.modifiers): o.modifiers.remove(md)
        for o in bpy.data.objects:
            if o.type=='ARMATURE': o.data.pose_position='REST'
        flatten(obs)
        for o in A:
            if o not in obs: bpy.data.objects.remove(o)
        # the tail cards need see-through pictures the shelf does not carry: take them off and give him a solid tail
        tail=None
        for o in obs:
            names=[m.name.split('.')[0] for m in o.data.materials]; V=[<email> for v in o.data.vertices]; P=np.array([tuple(v) for v in V]); lo,hi=P.min(0),P.max(0); ax=0 if hi[0]-lo[0]>hi[1]-lo[1] else 1
            hf=[p for p in o.data.polygons if names[p.material_index]=='hair']
            if not hf: continue
            C=np.array([tuple(<email>) for p in hf]); HV=np.array([tuple(V[i]) for p in hf for i in p.vertices])
            body=np.array([tuple(V[i]) for p in o.data.polygons if names[p.material_index]!='hair' for i in p.vertices])
            front=1 if body[body[:,2].argmax(),ax]>(lo[ax]+hi[ax])/2 else -1      # the head is the high end
            back=(lambda c:(c-(lo[ax]+hi[ax])/2)*front<-(hi[ax]-lo[ax])*.22)
            T=HV[back(HV[:,ax])]; drop={p.index for p,c in zip(hf,C) if back(c[ax])}; print('TAIL',len(drop),len(hf),ax,front)
            if len(T):
                top=T[T[:,2].argmax()]; lowz=T[:,2].min(); k=K('tail'); k.set((.018,.010,.006),.75); h=top[2]-lowz; d=-front
                pts=[(-.09,0,.035),(.09,-.07,.065),(.14,-.3,.085),(.13,-.62,.07),(.11,-1.0,.008)]
                for (a0,z0,r0),(a1,z1,r1) in zip(pts,pts[1:]):
                    def q(a,z): v=[top[0],top[1],top[2]+z*h]; v[ax]+=a*d; return tuple(v)
                    k.cyl(q(a0,z0),q(a1,z1),r0,r1,seg=10,caps=False)
                tail=k.build()
                bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in drop],context='FACES'); bm.to_mesh(o.data); bm.free()
        for o in obs:
            for m in o.data.materials:
                if m.name.split('.')[0]=='hair': b=m.node_tree.nodes.get('Principled BSDF'); [m.node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links)]; b.inputs['Base Color'].default_value=(.018,.010,.006,1); b.inputs['Roughness'].default_value=.75
        if tail: obs=obs+[tail]
        print('VC',[a.name for a in obs[0].data.color_attributes],[m.name for m in obs[0].data.materials])
        MATS['hide_horse'][2]=[.25,.12,.055]; paint(obs,keep_vc=('hide_horse','hide_ox','leather'))
        # the source faces +X in the game's rig or -Y already: turn so the long side runs along Y
        P=np.array([tuple(<email>) for o in obs for v in o.data.vertices]); e=P.max(0)-P.min(0)
        if e[0]>e[1]: turn(obs,-90)
        if tail: rk_materials()
        finish(id,obs,size=1024,view=(-1.6,-.9,.45),ao_dist=.5)
    return f
run({'kingdom-banner':banner,
 'kingdom-chair':one('chair',size=1024,view=(-1,1.4,.65)),
 'kingdom-candlestand':one('candlestand_hall',sharp=50,wax=1,size=512,view=(-.9,-1.5,.4)),
 'kingdom-supper-table':board,
 'kingdom-treasury-chest':one('chest_iron',size=1024,view=(-.9,-1.4,.8)),
 'kingdom-crown':crown,
 'kingdom-plough':one('plough',size=1024,view=(1.2,-1.4,.6)),
 'kingdom-farm-cart':one('cart',size=1024,view=(-1.5,-.9,.7)),
 'kingdom-ox-yoke':one('yoke',size=512,view=(-1.6,-.4,.6)),
 'kingdom-bucket':one('bucket',size=512,view=(-.9,-1.4,.9)),
 'kingdom-cottage':cottage,
 'kingdom-cart-horse':animal('horse')})
