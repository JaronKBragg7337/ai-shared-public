# The Road: the crew. MakeHuman bodies, clothes and hair (CC0) through MPFB; vests, chaps, aprons, hard hats and caps are ours. One picture and one
# drawing piece a person; every motion is worked out on that person's own skeleton, so feet stay planted.
#   blender -b --python build_people.py -- only=feller,loader [preview]
import sys,os,math,json,random; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/the-road/build')
import bpy,bmesh,numpy as np; from mathutils import Vector,Matrix; from rk import *
A=sys.argv[sys.argv.index('--')+1:]; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=ROOT+'/site/lab/robo-dino-look/assets/people/'; TMP=os.environ['ROAD_TMP']; PACK='C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/'
MO=open('C:/Users/lilli/Projects/kingdom/blender/build_motion.py').read(); MO=MO[MO.index("view.update(); GROUND"):MO.index("# ---- key every pose")]      # our own walking maths from the Kingdom
HI=(.62,.86,.03); OR=(.95,.22,.02); WORK=['stand','walk','carry','push','bench','lift','coffee']
S={ # who drives, who rides, who comes along
 'pilot':dict(gender=0,age=.50,muscle=.62,weight=.48,skin='young_african_female',hair='short04',top='male_worksuit01',suit=(.085,.10,.115),shoe='shoes01',hat=('flight',(.80,.30,.06)),clips=['stand','walk','sit','pilot']),
 'rider':dict(gender=1,age=.52,muscle=.62,weight=.5,skin='middleage_caucasian_male',hair='short02',top='male_casualsuit05',tint=(.50,.46,.42),shoe='shoes01',hat=('flight',(.10,.22,.22)),chaps=(.09,.05,.025),clips=['stand','walk','sit','ride']),
 'guide':dict(gender=1,age=.66,muscle=.55,weight=.6,skin='old_asian_male',hair='short02',top='male_worksuit01',suit=(.20,.115,.05),shoe='shoes01',hat=('cap',(.16,.05,.03)),clips=['stand','walk','bench2','point']),
 'guest2':dict(gender=0,age=.80,muscle=.4,weight=.52,skin='old_african_female',hair='bob02',top='female_casualsuit02',shoe='shoes03',clips=['stand','walk','bench2']),
 'guest3':dict(gender=1,age=.46,muscle=.55,weight=.47,skin='young_asian_male',hair='short03',top='male_casualsuit02',tint=(.9,.75,.55),shoe='shoes04',clips=['stand','walk','bench2']),
 'guest1':dict(gender=0,age=.5,muscle=.45,weight=.5,skin='young_caucasian_female',hair='ponytail01',top='female_casualsuit01',shoe='shoes03',clips=['stand','walk','bench2']),
}
only=next((a[5:].split(',') for a in A if a.startswith('only=')),list(S))
def img_of(m):
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE' and n.image and 'normal' not in n.image.name.lower() and '_ao' not in n.image.name.lower(): return n
def build(name):
    sp=S[name]; reset(); gpu(); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); view=bpy.context.view_layer
    from bl_ext.user_default.mpfb.services.humanservice import HumanService as H; from bl_ext.user_default.mpfb.services.targetservice import TargetService
    md=TargetService.get_default_macro_info_dict(); md.update(gender=float(sp['gender']),age=sp['age'],muscle=sp['muscle'],weight=sp['weight']); af=.9 if '_african_' in sp['skin'] else .03; asn=.9 if '_asian_' in sp['skin'] else .03; md['race']=dict(asian=asn,african=af,caucasian=1-af-asn)
    body=H.create_human(scale=.1,macro_detail_dict=md); rig=H.add_builtin_rig(body,'game_engine'); H.set_character_skin(PACK+'skins/%s/%s.mhmat'%(sp['skin'],sp['skin']),body,skin_type='GAMEENGINE')
    def add(kind,n,t): return H.add_mhclo_asset(PACK+'%s/%s/%s.mhclo'%(kind,n,n),body,asset_type=t,subdiv_levels=0,material_type='GAMEENGINE')
    P=dict(skin=body); P['eyes']=add('eyes','low-poly','Eyes'); P['brows']=add('eyebrows','eyebrow001' if sp['gender'] else 'eyebrow007','Eyebrows'); P['cloth']=add('clothes',sp['top'],'Clothes'); P['shoe']=add('clothes',sp['shoe'],'Clothes')
    if sp.get('hair'): P['hair']=add('hair',sp['hair'],'Hair')
    view.update()
    for n,o in P.items():
        act(o)
        if o.data.shape_keys: bpy.ops.object.shape_key_remove(all=True,apply_mix=True)
        for m in list(o.modifiers):
            if m.type=='ARMATURE': o.modifiers.remove(m)
            elif m.type=='SUBSURF': o.modifiers.remove(m)
            else:
                try: bpy.ops.object.modifier_apply(modifier=m.name)
                except Exception as e: print('mod',m.name,e); o.modifiers.remove(m)
    bones={b.name for b in rig.data.bones}; RW=rig.matrix_world.copy(); hd=lambda b:(<email>[b].head_local)
    def dom(o):
        gn={g.index:g.name for g in o.vertex_groups}; r=[]
        for v in o.data.vertices: b=max(((g.weight,gn[g.group]) for g in v.groups if gn[g.group] in bones),default=(0,'')); r.append(b[1])
        return r
    # the skull, for hats: measured from the skin
    ds=dom(body); hv=[<email> for v,b in zip(body.data.vertices,ds) if b=='head']; top=max(p.z for p in hv); up=[p for p in hv if p.z>top-.09]; hx=(min(p.x for p in up)+max(p.x for p in up))/2; y0,y1=min(p.y for p in up),max(p.y for p in up); hy=(y0+y1)/2; rx,ry=(max(p.x for p in up)-min(p.x for p in up))/2,(y1-y0)/2; eye=hd('head').z; EY=[P['eyes']<email> for v in P['eyes'].data.vertices]; ez=sum(p.z for p in EY)/len(EY); ef=min(p.y for p in EY)
    extra=[]; suit=sp.get('suit')
    def shell(src,name,keep,grow,mat):
        """a second layer cut from the clothes and pushed out: vest, chaps, apron"""
        o=src.copy(); o.data=src.data.copy(); o.name=name; bpy.context.scene.collection.objects.link(o); d=dom(o); bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bm.normal_update(); W=o.matrix_world
        ok=[keep(<email>,d[v.index],v.normal) for v in bm.verts]; bmesh.ops.delete(bm,geom=[f for f in bm.faces if not all(ok[v.index] for v in f.verts)],context='FACES'); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bm.normal_update()
        for v in bm.verts: v.co+=v.normal*(grow if not v.is_boundary else grow*.55)
        for _ in range(2): bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.35,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        bm.to_mesh(o.data); bm.free(); o.data.materials.clear(); o.data.materials.append(mat); extra.append(o); return o
    def flat(n,c,rough=.7,strips=None):
        m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough
        if strips:
            g=nt.nodes.new('ShaderNodeNewGeometry'); x=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'],x.inputs[0]); last=None
            for ax,lo,hi in strips:
                src=x.outputs[2]
                if ax=='X': ab=nt.nodes.new('ShaderNodeMath'); ab.operation='ABSOLUTE'; nt.links.new(x.outputs[0],ab.inputs[0]); src=ab.outputs[0]
                p=nt.nodes.new('ShaderNodeMath'); p.operation='COMPARE'; p.inputs[1].default_value=(lo+hi)/2; p.inputs[2].default_value=(hi-lo)/2; nt.links.new(src,p.inputs[0])
                if last: q=nt.nodes.new('ShaderNodeMath'); q.operation='MAXIMUM'; nt.links.new(last,q.inputs[0]); nt.links.new(p.outputs[0],q.inputs[1]); last=q.outputs[0]
                else: last=p.outputs[0]
            mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*c,1); mx.inputs[7].default_value=(.72,.73,.72,1); nt.links.new(last,mx.inputs[0]); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
        return m
    wz=hd('pelvis').z; nz=hd('neck_01').z; kz=hd('calf_l').z; shx=abs(hd('upperarm_l').x)
    if suit:       # one-piece work suit: the whole outfit in one cloth, with a light band on the arms and legs
        c=P['cloth']; c.data.materials.clear(); c.data.materials.append(flat('suitm',suit,.82,[('Z',kz-.30,kz-.27),('X',shx+.17,shx+.20)]))
    if sp.get('vest'): shell(P['cloth'],'vest',lambda p,b,n:p.z>wz-.03 and p.z<nz+.02 and abs(p.x)<shx+.035 and not b.startswith(('lowerarm','hand')) and not (n.y<-.3 and abs(p.x)<.035 and p.z>wz+.36),.016,flat('vestm',sp['vest'],.75,[('Z',wz+.05,wz+.10),('Z',wz+.20,wz+.25),('X',.085,.125)]))
    if sp.get('chaps'): shell(P['cloth'],'chaps',lambda p,b,n:p.z<wz-.03 and p.z>.05 and n.y<.45,.014,flat('chapsm',sp['chaps'],.8,[('Z',kz-.24,kz-.225)]))
    if sp.get('apron'): 
        zt,zb=nz-.12,kz+.10; m=flat('apronm',sp['apron'],.85); m.use_backface_culling=False; vs=[P['cloth']<email> for v in P['cloth'].data.vertices]; bm=bmesh.new(); ly=bm.verts.layers.deform.verify(); NX,NZ=9,14; grid=[]
        o=bpy.data.objects.new('apron',bpy.data.meshes.new('apron')); bpy.context.scene.collection.objects.link(o); names=['spine_03','spine_02','spine_01','pelvis','thigh_l','thigh_r']; [o.vertex_groups.new(name=b) for b in names]; Zs={b:hd(b).z for b in names}
        for j in range(NZ+1):
            z=zt+(zb-zt)*j/NZ; hw=.115 if z>wz+.22 else .115+min(1,(wz+.22-z)/.10)*.085; row=[]
            for i in range(NX+1):
                x=(i/NX*2-1)*hw; near=[p.y for p in vs if abs(p.x-x)<.035 and abs(p.z-z)<.04 and p.y<.05]; row.append([x,min(near) if near else None,z])
            grid.append(row)
        for j in range(NZ+1):
            ok=[q[1] for q in grid[j] if q[1] is not None]; base=min(ok) if ok else None
            for i,q in enumerate(grid[j]): q[1]=(q[1] if q[1] is not None else base if base is not None else grid[j-1][i][1]); q[1]=min(q[1],(base if base is not None else q[1])+.05)
        for _ in range(3): grid=[[[q[0],sum(grid[min(NZ,max(0,j+a))][min(NX,max(0,i+b))][1] for a in(-1,0,1) for b in(-1,0,1))/9,q[2]] for i,q in enumerate(r)] for j,r in enumerate(grid)]
        V_=[[bm.verts.new((q[0],q[1]-.020,q[2])) for q in r] for r in grid]
        for r in V_:
            for v in r:
                z=v.co.z
                if z>Zs['spine_03']: w={0:1}
                elif z>Zs['spine_02']: w={0:.4,1:.6}
                elif z>Zs['spine_01']: w={1:.5,2:.5}
                elif z>wz: w={2:.4,3:.6}
                else: f_=min(1,(wz-z)/.18)*.62; side=.5+.5*max(-1,min(1,v.co.x/.10)); w={3:1-f_,4:f_*side,5:f_*(1-side)}
                for g_,x_ in w.items(): v[ly][g_]=x_
        for j in range(NZ):
            for i in range(NX): bm.faces.new((V_[j][i],V_[j+1][i],V_[j+1][i+1],V_[j][i+1]))
        bm.normal_update(); bm.to_mesh(o.data); bm.free(); o.data.materials.append(m); extra.append(o)
    k=K('gear')
    if sp.get('hat'):
        kind,c=sp['hat']; fx,fy=rx+.030,ry+.034; base=top-.085; ck='hat'
        with k.at(hx,hy,base):
            k.set(c,.3)
            def el(prof,seg=26):
                for (r0,z0),(r1,z1) in zip(prof,prof[1:]):
                    for i in range(seg):
                        a0,a1=i/seg*math.tau,(i+1)/seg*math.tau; Q=lambda r,a,z:(r*fx*math.cos(a),r*fy*math.sin(a),z); p=[Q(r0,a0,z0),Q(r0,a1,z0),Q(r1,a1,z1),Q(r1,a0,z1)]; p=p[:3] if r1<1e-5 else p; (kind=='flight' and math.sin((a0+a1)/2)<-.52 and (z0+z1)/2<.0) or k.poly(p,away=(0,0,-.02),smooth=True)
            if kind=='flight':
                el([(.99,-.150),(1.10,-.135),(1.15,-.06),(1.14,.02),(1.05,.075),(.86,.118),(.56,.146),(.24,.156),(0,.157)]); k.set((.03,.03,.032),.5); el([(1.165,-.004),(1.165,.018),(1.15,.02)]); el([(1.165,-.004),(1.13,-.006)])
                k.set((.05,.07,.09),.08); R_=1.20
                for i in range(12): a0=math.radians(-150+i*10); a1=math.radians(-150+(i+1)*10); q=lambda a,z,r=R_:(r*fx*math.cos(a),r*fy*math.sin(a),z); k.poly([q(a0,.020),q(a1,.020),q(a1,.082,1.08),q(a0,.082,1.08)],away=(0,0,0),smooth=True)
                for s_x in(-1,1): k.set((.05,.05,.055),.4); k.cyl((s_x*fx*1.08,.01,-.055),(s_x*(fx*1.08+.032),.01,-.055),.042,.034,14)
            elif kind=='hard':
                el([(1.0,0),(1.0,.035),(.95,.075),(.80,.115),(.52,.142),(.22,.150),(0,.151)]); el([(1.15,-.008),(1.0,.006)]); el([(1.15,-.008),(1.0,-.004)])
                k.box(0,-fy-.028,-.010,fx*1.25,.075,.010,.004); k.prism([(-.0,.0)]*3,0,0) if False else None; k.beam((0,-fy*.80,.085),(0,fy*.80,.085),.035,.14*.9) if False else [k.beam((o_,-fy*.72,.108),(o_,fy*.72,.108),.012,.062) for o_ in (-.028,.028)]
            else:
                el([(1.0,-.012),(1.0,.035),(.94,.075),(.74,.105),(.40,.120),(0,.123)]); k.box(0,-fy-.045,-.010,fx*1.35,.115,.008,.003); k.set(tuple(x*.6 for x in c),.5); k.cyl((0,0,.12),(0,0,.128),.010,seg=8)
        if sp.get('mesh'):
            V=lambda u,w:(hx+u*.075,hy-fy*.62+w*.085-.045,base+.105+w*.075)      # the mesh face screen, flipped up on the hat
            k.set((.04,.04,.04),.5); [k.beam(V(-1+i*.2,0),V(-1+i*.2,1),.0016,.0016) for i in range(11)]; [k.beam(V(-1,j/7),V(1,j/7),.0016,.0016) for j in range(8)]; k.tube([V(-1,0),V(1,0),V(1,1),V(-1,1),V(-1,0)],.0035,5)
    if sp.get('muffs'):
        for s in (-1,1): k.set((.75,.10,.03),.4); k.cyl((hx+s*(rx+.002),hy+.005,ez-.025),(hx+s*(rx+.040),hy+.005,ez-.025),.036,.031,14); k.set((.04,.04,.04),.7); k.cyl((hx+s*(rx-.012),hy+.005,ez-.025),(hx+s*(rx+.004),hy+.005,ez-.025),.038,seg=14); k.beam((hx+s*(rx+.028),hy+.005,ez+.0),(hx+s*(rx+.024),hy+.005,top-.05),.012,.006,up=(1,0,0))
    if sp.get('glasses'):
        k.set((.10,.11,.12),.12); R=.078
        for i in range(12): a0=math.radians(-155+i*130/12); a1=math.radians(-155+(i+1)*130/12); q=lambda a,z:(hx+math.cos(a)*(rx*.93),ef+.055+math.sin(a)*R,z); k.poly([q(a0,ez-.018),q(a1,ez-.018),q(a1,ez+.018),q(a0,ez+.018)],away=(hx,ef+.055,ez),smooth=True)
        k.set((.04,.04,.04),.5); [k.beam((hx+s*rx*.86,ef+.035,ez+.010),(hx+s*(rx+.002),hy+.02,ez+.008),.004,.008) for s in (-1,1)]
    if k.f:
        g=k.build(); vg=g.vertex_groups.new(name='head'); vg.add(list(range(len(g.data.vertices))),1,'REPLACE'); extra.append(g); m=g.data.materials[0]; m.use_nodes=True; nt=m.node_tree; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='c'; nt.links.new(vc.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    if sp.get('hat') and 'hair' in P:       # hair under the hat is taken off
        o=P['hair']; bm=bmesh.new(); bm.from_mesh(o.data); W=o.matrix_world; bmesh.ops.delete(bm,geom=[v for v in bm.verts if (<email>).z>top-.075],context='VERTS'); bm.to_mesh(o.data); bm.free()
    def tris(o): return sum(len(p.vertices)-2 for p in o.data.polygons)
    aim_t=dict(skin=1700,eyes=96,brows=80,cloth=2100,shoe=420,hair=900)
    for n,o in P.items():
        t=tris(o)
        if t>aim_t[n]: act(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=aim_t[n]/t; m.use_symmetry=False; bpy.ops.object.modifier_apply(modifier='d')
    for o in extra:
        if o.name in('vest','chaps','apron') and tris(o)>700: act(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=700/tris(o); bpy.ops.object.modifier_apply(modifier='d')
    tint=sp.get('tint')
    if tint:
        m=P['cloth'].data.materials[0]; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); im=img_of(m); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.clamp_result=False; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*tint,1); nt.links.new(im.outputs[0],mx.inputs[6]); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    allo=[*P.values(),*extra]
    for o in allo:
        me=o.data
        while len(me.uv_layers)>1: me.uv_layers.remove(me.uv_layers[-1])
        if not me.uv_layers: me.uv_layers.new(name='uv')
        me.uv_layers[0].name='uv'; me.uv_layers.new(name='atlas')
        o['part']=o.name
        for a in [a for a in me.color_attributes if a.name!='c']: me.color_attributes.remove(a)
        if 'c' not in me.color_attributes: a=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); a.data.foreach_set('color',np.ones(len(me.loops)*4,np.float32))
        zz=me.attributes.new('scale','FLOAT','FACE'); zz.data.foreach_set('value',np.full(len(me.polygons),{P['skin']:1.9,P['eyes']:1.4,P['brows']:1.2,P.get('hair'):1.1}.get(o,1.0),np.float32))
    act(allo[0]); [o.select_set(True) for o in allo]; bpy.ops.object.join(); J=view.objects.active; J.name=name; me=J.data
    me.uv_layers.active=me.uv_layers['atlas']; act(J); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(72),island_margin=.002); bpy.ops.object.mode_set(mode='OBJECT')
    # the face and hands get more of the picture than the trousers
    sc=np.empty(len(me.polygons),np.float32); me.attributes['scale'].data.foreach_get('value',sc); uv=me.uv_layers['atlas'].data
    for p in me.polygons:
        s=sc[p.index]
        if s!=1:
            for li in p.loop_indices: uv[li].uv=uv[li].uv*s+Vector((3*s,0))
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=.003,rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
    # bake: colour, creases, see-through hair
    N=1024; im=bpy.data.images.new('at',N,N,alpha=True,float_buffer=True); scn=bpy.context.scene; scn.cycles.samples=8
    def tgt():
        for m in me.materials: n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; m.node_tree.nodes.active=n
    tgt(); px=lambda:np.array(im.pixels[:],np.float32).reshape(N,N,4)
    act(J); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'COLOR'},margin=5,use_clear=True); col=px()[...,:3].copy(); scn.cycles.samples=32; scn.world.light_settings.distance=.25; bpy.ops.object.bake(type='AO',margin=5,use_clear=True); ao=px()[...,:1].copy()
    for m in me.materials:
        nt=m.node_tree; src=img_of(m); out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); e=nt.nodes.new('ShaderNodeEmission'); see=('hair' in m.name.lower() or 'brow' in m.name.lower() or any(h in m.name.lower() for h in('short0','afro','bob','lash')) or (src and any(h in src.image.name.lower() for h in('short0','afro','bob','eyebrow'))))
        if see and src: nt.links.new(src.outputs['Alpha'],e.inputs[0])
        else: e.inputs[0].default_value=(1,1,1,1)
        nt.links.new(e.outputs[0],out.inputs[0])
    scn.cycles.samples=4; bpy.ops.object.bake(type='EMIT',margin=5,use_clear=True); al=px()[...,:1].copy()
    lin=np.clip(col*(.42+.58*ao),0,1); sr=np.where(lin<=.0031308,lin*12.92,1.055*np.power(np.maximum(lin,1e-8),1/2.4)-.055); o=np.concatenate([sr,al],2); o2=bpy.data.images.new('out',N,N,alpha=True); o2.pixels.foreach_set(o.astype(np.float32).ravel()); o2.filepath_raw=TMP+'/%s.png'%name; o2.file_format='PNG'; o2.save()
    for m in list(me.materials): pass
    me.materials.clear(); m=bpy.data.materials.new('person'); m.use_nodes=True; t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=o2; bs=m.node_tree.nodes['Principled BSDF']; m.node_tree.links.new(t.outputs[0],bs.inputs['Base Color']); m.node_tree.links.new(t.outputs[1],bs.inputs['Alpha']); bs.inputs['Roughness'].default_value=.75; me.materials.append(m)
    for p in me.polygons: p.material_index=0; p.use_smooth=True
    me.uv_layers.remove(me.uv_layers['uv']); me.color_attributes.remove(me.color_attributes['c']); me.attributes.remove(me.attributes['scale'])
    for g in [g for g in J.vertex_groups if g.name not in bones]: J.vertex_groups.remove(g)
    mod=J.modifiers.new('arm','ARMATURE'); mod.object=rig; J.parent=rig; J.matrix_parent_inverse=rig.matrix_world.inverted()
    # ---- motions, on this person's own bones
    ns=dict(bpy=bpy,math=math,json=json,Vector=Vector,Matrix=Matrix,rig=rig,body=J,view=view,__name__='mo'); exec(MO,ns); [ns['LOCAL'].__setitem__('hand_'+q,-ns['LOCAL']['hand_'+q]) for q in 'lr']; stand,arm,apt,foot,reach,gait,setp,Z0,HZ,GR=[ns[x] for x in('stand','arm','arm_pts','foot','reach_drop','gait','set_pose','ANKZ','HIPZ','GROUND')]; s_=lambda t:math.sin(t*math.tau); c_=lambda t:math.cos(t*math.tau); f=HZ/.93
    U=lambda e,w,h,**kw:apt((e[0],e[1],e[2]*f),(w[0],w[1],w[2]*f),(h[0],h[1],h[2]*f),**kw)
    wide=lambda b=.0,fw=.10:dict(legL=foot('l',.125+fw,x=.17,yaw=10),legR=foot('r',.125-fw*1.6,x=.17,yaw=14)); C={}
    C['stand']=(12,4.2,True,lambda t:stand(pel=(.018*s_(t),0,-.014),twist=1.5*s_(t),head=(2*s_(t*2),6*s_(t)),lean=1.2*c_(t)))
    C['walk']=(16,1.10,True,lambda t:gait(t,1.2*f)); C['carry']=(16,1.15,True,lambda t:gait(t,.86*f,D=.66,strike=9,off=34,clr=.04,drop=.032,bob=.01,sway=.028,pyaw=3,lean=-5,twist=2,arms=lambda p:(ns['CRADLE'](),ns['CRADLE']())))
    C['saw']=(6,.5,True,lambda t:reach(dict(pel=(0,-.05,-.17),ppitch=20,lean=30,head=(4,0),armL=U((.27,.36,.80),(.07,.56,.62+.006*s_(t)),(.02,.60,.60),palm=(-.3,0,-1),curl=62),armR=U((.30,.12,.80),(.17,.30,.62+.006*c_(t)),(.12,.37,.61),palm=(-1,0,-.3),curl=62),**wide())))
    C['hammer']=(12,1.1,True,lambda t:(lambda u:reach(dict(pel=(0,-.03,-.12),ppitch=14,lean=22-8*u,twist=14*u,head=(4,0),armL=arm(sw=20,el=30),armR=U((.30,.18-.10*u,.92+.40*u),(.18,.46-.30*u,.70+.75*u),(.15,.53-.28*u,.68+.84*u),palm=(-1,0,0),curl=60),**wide())))(.5-.5*c_(t) if t<.7 else max(0,1-(t-.7)/.12)*(.5-.5*c_(.7))))
    sit=ns['sit']
    def drive(t):
        d=sit(1.0); z=d['pel'][2]+HZ; a=.012*s_(t); d['armL']=apt((.26,-.12,z+.22),(.18,.12+a,z+.24),(.15,.20+a,z+.26),palm=(-.6,0,-.7),curl=45); d['armR']=apt((.26,-.12,z+.22),(.18,.12-a,z+.24),(.15,.20-a,z+.26),palm=(-.6,0,-.7),curl=45); d['head']=(0,7*s_(t)); return d
    def pilot(t):
        d=sit(1.0); z=d['pel'][2]+HZ; a=.012*s_(t); b=.012*c_(t); d['armL']=apt((.33,.02,z+.24),(.35,.26+a,z+.21),(.345,.34+a,z+.235),palm=(-1,0,-.1),curl=62); d['armR']=apt((.33,.02,z+.24),(.35,.26+b,z+.21),(.345,.34+b,z+.235),palm=(-1,0,-.1),curl=62); d['head']=(-2,9*s_(t)); return d
    def bench2(t):
        d=sit(1.0); d['head']=(2*c_(t),16*s_(t)); d['twist']=4*s_(t); return d
    def ride(t):
        u=s_(t); d=dict(pel=(0,0,-.27*f),ppitch=6,lean=9+1.2*u,head=(-6,8*u),legL=foot('l',.10,lift=.02,x=.40,yaw=16),legR=foot('r',.10,lift=.02,x=.40,yaw=16),straight=.985); z=HZ-.27*f; q=lambda:apt((.30,.16,z+.28),(.20,.40,z+.30+.01*u),(.10,.46,z+.315+.01*u),palm=(0,0,-1),curl=62); d['armL']=q(); d['armR']=q(); return d
    C['pilot']=(12,5.0,True,pilot); C['bench2']=(12,6.0,True,bench2); C['ride']=(12,3.0,True,ride)
    C['drive']=(8,3.6,True,drive); C['sit']=(12,1.7,False,lambda t:sit(t))
    C['push']=(12,2.4,True,lambda t:(lambda u:reach(dict(pel=(0,.03*u,-.05),ppitch=5,lean=12+6*u,head=(9,0),armL=U((.27,.18+.06*u,1.02),(.19,.38+.12*u,.98),(.17,.47+.12*u,.985),palm=(0,.3,-1),curl=14),armR=U((.27,.18+.06*u,1.02),(.19,.38+.12*u,.98),(.17,.47+.12*u,.985),palm=(0,.3,-1),curl=14),**wide(fw=.14))))(.5-.5*c_(t)))
    C['bench']=(12,1.5,True,lambda t:reach(dict(pel=(.01*s_(t),0,-.03),ppitch=5,lean=17,head=(14,0),armL=U((.28,.14,1.0),(.17,.36,.96),(.10,.42,.95),palm=(0,0,-1),curl=20),armR=U((.28,.16+.02*s_(t),1.0),(.12+.05*c_(t),.40+.05*s_(t),.965),(.07+.05*c_(t),.47+.05*s_(t),.955),palm=(0,0,-1),curl=26),**wide(fw=.04))))
    C['lift']=(16,3.0,True,lambda t:(lambda u:reach(dict(pel=(0,-.10*u,-.02-.24*u),ppitch=14*u,lean=4+30*u,twist=26*s_(t)*(1-u),head=(8,0),armL=U((.26,.14+.12*u,1.06-.32*u),(.21,.36+.10*u,1.0-.44*u),(.17,.44+.10*u,.99-.47*u),palm=(-.6,0,.7),curl=34),armR=U((.26,.14+.12*u,1.06-.32*u),(.21,.36+.10*u,1.0-.44*u),(.17,.44+.10*u,.99-.47*u),palm=(-.6,0,.7),curl=34),**wide(fw=.05))))((.5+.5*c_(t))**1.5))
    C['clip']=(10,3.0,True,lambda t:stand(pel=(.02,0,-.014),lean=2,head=(16-(12 if .55<t<.9 else 0),10*(.55<t<.9)),armL=U((.25,.06,1.08),(.12,.27,1.06),(.04,.33,1.08),palm=(-.3,0,1),curl=26),armR=U((.26,.10,1.10),(.10+.015*s_(t*3),.31,1.14),(.05+.015*s_(t*3),.37,1.13),palm=(-.5,0,-.7),curl=40)))
    C['spray']=(16,2.6,True,lambda t:reach(dict(pel=(.04*s_(t),0,-.04),twist=-10*s_(t),lean=9,head=(9,-9*s_(t)),armL=arm(sw=8,el=22),armR=U((.27+.05*s_(t),.24,1.10),(.12+.20*s_(t),.46,1.02+.09*s_(t*2)),(.09+.23*s_(t),.55,1.02+.09*s_(t*2)),palm=(-1,0,-.2),curl=50),**wide(fw=.08))))
    C['coffee']=(14,5.0,True,lambda t:(lambda u:stand(pel=(-.02,0,-.014),head=(-6*u,8*(1-u)),armL=arm(sw=4,el=12),armR=U((.25,.06+.06*u,1.06+.10*u),(.17-.05*u,.27-.05*u,1.08+.24*u),(.12-.07*u,.33-.11*u,1.11+.28*u),palm=(-1,0,0),curl=44)))(math.sin(math.pi*min(1,max(0,(t-.35)/.4)))**.6 if .35<t<.75 else 0))
    C['point']=(10,3.0,True,lambda t:stand(twist=-8,head=(0,-14),armR=U((.40,.14,1.26),(.52+.02*s_(t),.32,1.30+.03*s_(t)),(.56,.40,1.31+.03*s_(t)),palm=(0,0,-1),curl=20),armL=arm(sw=3,el=10)))
    act(rig); bpy.ops.object.mode_set(mode='POSE'); 
    for pb in rig.pose.bones: pb.rotation_mode='QUATERNION'
    fr=0; prev={}; meta=[]
    for cn in sp['clips']:
        n,secs,loop,fn=C[cn]; st=fr
        for i in range(n):
            setp(fn(i/n if loop else i/(n-1)))
            for pb in rig.pose.bones:
                q=pb.rotation_quaternion.copy()
                if pb.name in prev and prev[pb.name].dot(q)<0: q.negate(); pb.rotation_quaternion=q
                prev[pb.name]=q; pb.keyframe_insert('rotation_quaternion',frame=fr); pb.keyframe_insert('location',frame=fr)
            fr+=1
        meta.append([cn,st,n,secs,int(loop)])
    bpy.ops.object.mode_set(mode='OBJECT')
    # fingers closed as in a loose grip, then handed to the hand bone: 23 bones instead of 53
    FI=('index','middle','ring','pinky','thumb'); small=lambda n:n.split('_')[0] in FI or n.startswith('ball')
    scn.frame_set(0)
    for pb in rig.pose.bones:
        if pb.name.split('_')[0] not in FI: pb.matrix_basis=Matrix.Identity(4)
    view.update(); dg=bpy.context.evaluated_depsgraph_get(); ev=J.evaluated_get(dg); m2=ev.to_mesh(); co=np.empty(len(m2.vertices)*3,np.float32); m2.vertices.foreach_get('co',co); ev.to_mesh_clear(); me.vertices.foreach_set('co',co); me.update(); gi={g.name:g for g in J.vertex_groups}
    for v in me.vertices:
        ad={}
        for g in v.groups:
            n=J.vertex_groups[g.group].name
            if small(n): t=('foot_' if n.startswith('ball') else 'hand_')+n[-1]; ad[t]=ad.get(t,0)+g.weight
        for t,w in ad.items(): gi[t].add([v.index],w,'ADD')
    for g in [g for g in J.vertex_groups if small(g.name)]: J.vertex_groups.remove(g)
    act(J); bpy.ops.object.vertex_group_limit_total(limit=4); bpy.ops.object.vertex_group_normalize_all(lock_active=False)
    act(rig); bpy.ops.object.mode_set(mode='EDIT'); [rig.data.edit_bones.remove(b) for b in list(rig.data.edit_bones) if small(b.name)]; bpy.ops.object.mode_set(mode='OBJECT')
    for kx in list(rig.keys()):
        if not kx.startswith('_'): del rig[kx]
    for kx in list(J.keys()):
        if not kx.startswith('_'): del J[kx]
    rig['clips']=json.dumps(meta); rig['ground']=GR; rig.name=name+'_rig'; scn.frame_start=0; scn.frame_end=fr-1; scn.render.fps=30; rig.animation_data.action.name='all'
    export(OUT+name+'.glb',[rig,J],draco=False,anim=True,export_skins=True,export_force_sampling=True,export_animation_mode='ACTIONS',export_frame_range=True,export_optimize_animation_size=False,export_vertex_color='NONE',export_morph=False)
    import subprocess; subprocess.run(['python','C:/Users/lilli/Projects/kingdom/blender/tools/glb_diet.py',OUT+name+'.glb','8'],check=False); subprocess.run(['python','-c',"from PIL import Image; import sys; im=Image.open(sys.argv[1]); im.save(sys.argv[2],quality=82,method=6)",TMP+'/%s.png'%name,OUT+name+'.webp'],check=False); print('KB',os.path.getsize(OUT+name+'.glb')//1024,os.path.getsize(OUT+name+'.webp')//1024)
    print('PERSON',name,'tris',tris(J),'verts',len(me.vertices),'frames',fr,'bones',len(rig.data.bones))
    if 'preview' in A:
        exec(open(os.path.dirname(os.path.abspath(__file__))+'/preview.py').read(),globals()); pv_scene(300,520,12); bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,GR)); fs=[]
        for cn,st,n,_,_ in meta[:6]: scn.frame_set(st+n//3); pv_cam((1.6,-3.6,1.35),(0,-.1,.92),52); fn_=TMP+'/pp_%s_%s.png'%(name,cn); pv_shot(fn_); fs.append(fn_)
for n in only: build(n)
