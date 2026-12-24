# The Mall: the crew. The Road's people pipeline (MakeHuman CC0 bodies, clothes, hair through MPFB), with faces shaped one by one, clothes dyed in the mall's green, brass
# and cream, and uniforms, hats, coats and tools of our own. No motions in here: every body shares moves.bin. The Road's 13 people are only re-packed (light.py).
#   export MALL_TMP=...; blender -b --python people.py -- only=crew_guard,crew_cook
import sys,os,math,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import bpy,bmesh,numpy as np; from mathutils import Vector,Matrix; from rk import *
A=sys.argv[sys.argv.index('--')+1:]; OUT=os.path.dirname(HERE)+'/site/mall/assets/people/'; TMP=os.environ['MALL_TMP']; PACK='C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/'; os.makedirs(TMP,exist_ok=True); os.makedirs(OUT,exist_ok=True)
MO=open('C:/Users/lilli/Projects/kingdom/blender/build_motion.py').read(); MO=MO[MO.index("view.update(); GROUND"):MO.index("# ---- key every pose")]      # only its finger curl is used here
def hx(h,k=1.0): h=h.lstrip('#'); return tuple(((c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)*k) for c in (int(h[i:i+2],16)/255 for i in(0,2,4)))
GREEN,GREEN2,BRASS,CREAM,WALNUT,PEARL,INK=hx('#24483c'),hx('#2f5a4b'),hx('#c79a4b'),hx('#efe4d0'),hx('#5a3a24'),hx('#b9bcc2'),hx('#23262b'); WHITE=hx('#f1efe9')
SMILE={'expression/units/caucasian/mouth-corner-puller':.34,'expression/units/caucasian/mouth-parling':0}
CREW={
 'crew_guard':dict(g=1,age=.58,mus=.72,wt=.58,h=0.52,skin='middleage_african_male',hair='short01',brow='eyebrow009',eyes='brown',top='male_casualsuit01',shoe='shoes03',dye='shirt',cols=(WHITE,INK),face={'nose/nose-scale-horiz-incr':.4,'chin/chin-width-incr':.5,'cheek/l-cheek-bones-incr':.4},smile=.18,gear=['tie','peak','radio','epaulettes','pin']),
 'crew_info':dict(g=0,age=.42,mus=.45,wt=.46,h=0.64,skin='young_asian_female',hair='long01',haircol=hx('#2e211b'),brow='eyebrow010',eyes='brown',top='male_elegantsuit01',shoe='shoes04',dye='suit',cols=(hx('#265443'),hx('#2b2d31'),hx('#b98a3c')),face={'nose/nose-scale-vert-decr':.3,'mouth/mouth-upperlip-volume-incr':.4,'chin/chin-height-decr':.3},smile=.5,gear=['pin','tag']),
 'crew_cleaner':dict(g=1,age=.80,mus=.45,wt=.52,h=0.52,skin='old_asian_male',hair='short02',haircol=hx('#8d8a86'),brow='eyebrow012',eyes='brown',top='male_worksuit01',shoe='shoes01',shoecol=hx('#4a3222'),dye='bib',cols=(GREEN2,CREAM),face={'nose/nose-width2-incr':.4,'mouth/mouth-laugh-lines-out':.5},smile=.45,gear=['cap','pin','cloth']),
 'crew_cook':dict(g=1,age=.62,mus=.5,wt=.80,h=0.47,skin='middleage_caucasian_male',hair='short02',haircol=hx('#3a2a1e'),brow='eyebrow009',eyes='green',top='male_casualsuit01',shoe='shoes03',dye='shirt',cols=(WHITE,hx('#33363c')),face={'nose/nose-hump-incr':.5,'nose/nose-scale-depth-incr':.4,'cheek/l-cheek-volume-incr':.7,'chin/chin-prominent-incr':.3},smile=.42,gear=['toque','waistapron','buttons','scarf','pin']),
 'crew_seller':dict(g=1,age=.55,mus=.52,wt=.48,h=0.54,skin='middleage_caucasian_male',hair='short02',haircol=hx('#6b4a2e'),brow='eyebrow008',eyes='blue',top='male_elegantsuit01',shoe='shoes03',dye='suit',cols=(hx('#3b4350'),hx('#363d49'),hx('#2f6b55')),face={'chin/chin-width-incr':.6,'chin/chin-height-incr':.3,'nose/nose-point-up':.3},smile=.55,gear=['pin','square']),
 'crew_mechanic':dict(g=0,age=.50,mus=.74,wt=.55,h=0.56,skin='young_caucasian_female',hair='braid01',haircol=hx('#5a2f1c'),brow='eyebrow003',eyes='green',top='male_casualsuit01',shoe='shoes01',shoecol=hx('#4a3222'),dye='shirt',cols=(hx('#39454f'),hx('#353f48')),face={'mouth/mouth-scale-horiz-incr':.4,'cheek/l-cheek-bones-incr':.5},smile=.35,gear=['cap2','zip','rag','collar','pin']),
 'crew_gardener':dict(g=0,age=.86,mus=.42,wt=.56,h=0.55,skin='old_caucasian_female',hair='long01',haircol=hx('#c9c6c0'),brow='eyebrow007',eyes='lightblue',top='male_casualsuit01',shoe='shoes01',shoecol=hx('#4a3222'),dye='shirt',cols=(hx('#d9c7a2'),hx('#5d5343')),face={'cheek/l-cheek-volume-incr':.4,'mouth/mouth-laugh-lines-out':.5,'nose/nose-point-up':.3},smile=.6,gear=['straw','apron','gloves','pin']),
 'crew_cashier':dict(g=1,age=.40,mus=.46,wt=.44,h=0.47,skin='young_african_male',hair='short01',brow='eyebrow004',eyes='brown',top='male_casualsuit01',shoe='shoes03',dye='shirt',cols=(CREAM,hx('#3a3f45')),face={'nose/nose-scale-horiz-decr':.3,'chin/chin-width-decr':.4,'ears/l-ear-scale-incr':.5},smile=.6,gear=['apron','tag','pin','glasses']),
 'crew_keeper_triangle':dict(g=1,age=.68,mus=.48,wt=.42,h=0.56,skin='old_caucasian_male',hair='short02',haircol=hx('#6f6a64'),brow='eyebrow008',eyes='ice',top='male_casualsuit05',shoe='shoes03',dye='coat',cols=(WALNUT,CREAM,hx('#3a332c')),face={'nose/nose-hump-incr':.7,'nose/nose-scale-vert-incr':.4,'cheek/l-cheek-bones-incr':.7,'chin/chin-height-incr':.5},smile=.30,gear=['coat','goggles','pin']),
 'crew_keeper_shift':dict(g=0,age=.72,mus=.44,wt=.42,h=0.55,skin='middleage_asian_female',hair='bob01',haircol=hx('#d3d6da'),brow='eyebrow006',eyes='grey',top='male_casualsuit01',shoe='shoes04',dye='shirt',cols=(PEARL,hx('#80848c')),face={'cheek/l-cheek-bones-incr':.6,'chin/chin-width-decr':.3,'nose/nose-scale-horiz-decr':.3},smile=.38,gear=['tunic','pin']),
}
only=next((a[5:].split(',') for a in A if a.startswith('only=')),list(CREW))
def img_of(m):
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE' and n.image and 'normal' not in n.image.name.lower() and '_ao' not in n.image.name.lower(): return n
def s2l(a): return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
def l2s(a): return np.where(a<=.0031308,a*12.92,1.055*np.power(np.maximum(a,1e-8),1/2.4)-.055)
def dye(o,kind,cols):
    """the same cloth, folds and seams kept, in our colours"""
    for m in o.data.materials:
        n=img_of(m)
        if not n: continue
        im=n.image; w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(h,w,4); srgb=a[...,:3]; r,g,b=srgb[...,0],srgb[...,1],srgb[...,2]; lum=<email>([.3,.59,.11],np.float32); L=s2l(np.maximum(lum,.004)); sat=(srgb.max(2)-srgb.min(2))/np.maximum(srgb.max(2),.02); out=srgb.copy()
        def soft(q,n=9):
            q=q.astype(np.float32)
            for ax in(0,1):
                c=np.cumsum(np.concatenate([np.take(q,range(-n-1,0),ax),q,np.take(q,range(0,n),ax)],ax),ax); q=(np.take(c,range(2*n+1,c.shape[ax]),ax)-np.take(c,range(0,c.shape[ax]-2*n-1),ax))/(2*n+1)
            return q
        def put(mask,c,k=1.0,lo=.18,hi=2.0):
            if not mask.any(): return
            med=np.median(L[mask]); d=np.clip((L[mask]/med)**k,lo,hi); out[mask]=np.clip(l2s(np.clip(np.array(c)*d[:,None],0,1)),0,1)
        if kind=='hair': pale=sum(cols)/3>.3; put(lum>-1,cols,.42 if pale else .8,.55 if pale else .25,1.5 if pale else 2.6)
        elif kind=='shirt': top=soft(b-r)>.115; put(top,cols[0],.50,.45,1.25); put(~top&(lum>.02)&(soft(r-b)<.06),cols[1],.55,.3,1.8)
        elif kind=='bib': blue=soft(b-r,5)>.12; put(blue,cols[0],.65,.35,1.7); put(~blue&(lum>.62),cols[1],.6)
        elif kind=='suit':
            jk=(lum<.30)&(sat<.35); H=np.arange(h)[:,None]/h; low=(H<.53)&(np.arange(w)[None,:]/w<.735); put(jk&~low,cols[0],.45,.5,1.7); put(jk&low,cols[1],.45,.45,1.7); tie=(~jk)&(b>r+.03)&(lum<.75); put(tie,cols[2],.5,.45,1.9)
        elif kind=='coat': jean=soft(b-r,5)>.10; red=soft(r-g,7)>.055; jk=~jean&~red&(lum>.03); put(jk,cols[0],.7,.35,1.7); put(red&~jean,cols[1],.16,.55,1.2); put(jean,cols[2],.6)
        a[...,:3]=out; q=bpy.data.images.new(im.name+'_dyed_'+kind,w,h,alpha=True); q.colorspace_settings.name=im.colorspace_settings.name; q.pixels.foreach_set(a.ravel()); q.pack(); n.image=q
def flat(n,c,rough=.7):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; m.use_backface_culling=False; return m
def build(name):
    sp=CREW[name]; G=sp['gear']; reset(); gpu(); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); view=bpy.context.view_layer
    from bl_ext.user_default.mpfb.services.humanservice import HumanService as H; from bl_ext.user_default.mpfb.services.targetservice import TargetService as TS; import bl_ext.user_default.mpfb as mp; TD=os.path.dirname(mp.__file__)+'/data/targets/'
    md=TS.get_default_macro_info_dict(); md.update(gender=float(sp['g']),age=sp['age'],muscle=sp['mus'],weight=sp['wt'],height=sp['h']); af=.9 if '_african_' in sp['skin'] else .03; asn=.9 if '_asian_' in sp['skin'] else .03; md['race']=dict(asian=asn,african=af,caucasian=1-af-asn)
    body=H.create_human(scale=.1,macro_detail_dict=md); tg=dict(sp['face']); tg['expression/units/caucasian/mouth-corner-puller']=sp['smile']; tg.update({'eyes/l-eye-scale-incr':.35,'expression/units/caucasian/eyebrows-left-up':sp['smile']*.4,'expression/units/caucasian/eyebrows-right-up':sp['smile']*.4})
    for t,w in list(tg.items()):
        if '/l-' in t: tg[t.replace('/l-','/r-')]=w
    for t,w in tg.items():
        f=TD+t+'.target.gz'
        if os.path.exists(f): TS.load_target(body,f,weight=w,name=t.split('/')[-1])
        else: print('no face shape',t)
    rig=H.add_builtin_rig(body,'game_engine'); H.set_character_skin(PACK+'skins/%s/%s.mhmat'%(sp['skin'],sp['skin']),body,skin_type='GAMEENGINE')
    def add(kind,n,t): return H.add_mhclo_asset(PACK+'%s/%s/%s.mhclo'%(kind,n,n),body,asset_type=t,subdiv_levels=0,material_type='GAMEENGINE')
    P=dict(skin=body); P['eyes']=add('eyes','high-poly','Eyes'); P['lash']=add('eyelashes','eyelashes02' if sp['g'] else 'eyelashes01','Eyelashes'); P['brows']=add('eyebrows',sp['brow'],'Eyebrows'); P['cloth']=add('clothes',sp['top'],'Clothes'); P['shoe']=add('clothes',sp['shoe'],'Clothes')
    if sp.get('hair'): P['hair']=add('hair',sp['hair'],'Hair')
    for m in P['eyes'].data.materials:
        n=img_of(m)
        if n: n.image=bpy.data.images.load(PACK+'eyes/materials/%s_eye.png'%sp['eyes'])
        else: print('eyes: no picture on',m.name,[x.type for x in m.node_tree.nodes])
    import bmesh; em=P['eyes'].data; bm_=bmesh.new(); bm_.from_mesh(em); ul=bm_.loops.layers.uv.active; shell=[f for f in bm_.faces if sum(l[ul].uv.x for l in f.loops)/len(f.loops)>.865 and sum(l[ul].uv.y for l in f.loops)/len(f.loops)<.135]; print('EYE shell faces',len(shell),'of',len(bm_.faces)); bmesh.ops.delete(bm_,geom=shell,context='FACES'); bm_.to_mesh(em); bm_.free()
    dye(P['cloth'],sp['dye'],sp['cols'])
    if sp.get('haircol') and 'hair' in P: dye(P['hair'],'hair',sp['haircol']); dye(P['brows'],'hair',tuple(c*.6 for c in sp['haircol']))
    if sp.get('shoecol'): dye(P['shoe'],'hair',sp['shoecol'])
    view.update()
    for n,o in P.items():
        act(o)
        if o.data.shape_keys: bpy.ops.object.shape_key_remove(all=True,apply_mix=True)
        for m in list(o.modifiers):
            if m.type in('ARMATURE','SUBSURF'): o.modifiers.remove(m)
            else:
                try: bpy.ops.object.modifier_apply(modifier=m.name)
                except Exception as e: print('mod',m.name,e); o.modifiers.remove(m)
    bones={b.name for b in rig.data.bones}; RW=rig.matrix_world.copy(); hd=lambda b:(<email>[b].head_local)
    def dom(o):
        gn={g.index:g.name for g in o.vertex_groups}; return [max(((g.weight,gn[g.group]) for g in v.groups if gn[g.group] in bones),default=(0,''))[1] for v in o.data.vertices]
    ds=dom(body); hv=[<email> for v,b in zip(body.data.vertices,ds) if b=='head']; top=max(p.z for p in hv); up=[p for p in hv if p.z>top-.09]; hxx=(min(p.x for p in up)+max(p.x for p in up))/2; y0,y1=min(p.y for p in up),max(p.y for p in up); hy=(y0+y1)/2; rx,ry=(max(p.x for p in up)-min(p.x for p in up))/2,(y1-y0)/2; EY=[P['eyes']<email> for v in P['eyes'].data.vertices]; ez=sum(p.z for p in EY)/len(EY); ef=min(p.y for p in EY)
    wz=hd('pelvis').z; nz=hd('neck_01').z; kz=hd('calf_l').z; hz=hd('head').z; cl=P['cloth']; CV=np.array([tuple(<email>) for v in cl.data.vertices]); cdom=np.array(dom(cl)); arms=np.array([b.startswith(('upperarm','lowerarm','hand')) for b in cdom]); SV=np.array([tuple(p) for p in hv]); extra=[]; Zs={b:hd(b).z for b in('spine_03','spine_02','spine_01','pelvis','thigh_l','thigh_r')}
    # the surface of the clothes: seen from the front (smallest y) or all round
    body_v=CV[~arms]
    from mathutils.bvhtree import BVHTree
    nS=len(CV); SK=[tuple(<email>) for v in body.data.vertices]; bv=BVHTree.FromPolygons([tuple(p) for p in CV]+SK,[tuple(p.vertices) for p in cl.data.polygons if not all(arms[i] for i in p.vertices)]+[tuple(i+nS for i in p.vertices) for p in body.data.polygons if all(ds[i].startswith(('spine','neck','clavicle')) for i in p.vertices)]); cyy=hd('spine_02').y
    def front(x,z,back=False):
        h=bv.ray_cast(Vector((x,1.0 if back else -1.0,z)),Vector((0,-1 if back else 1,0))); return h[0].y if h[0] else None
    def around(a,z,c=(0,None)):
        cy=cyy if c[1] is None else c[1]; d=Vector((math.sin(a),-math.cos(a),0)); h=bv.ray_cast(Vector((c[0],cy,z))+d*.6,-d); return (h[0]-Vector((c[0],cy,z))).length if h[0] else None
    def weigh(bm,ly,v,I,hang=.62):
        z=v.co.z
        if z>Zs['spine_03']: w={'spine_03':1}
        elif z>Zs['spine_02']: t=(z-Zs['spine_02'])/(Zs['spine_03']-Zs['spine_02']); w={'spine_03':t,'spine_02':1-t}
        elif z>Zs['spine_01']: t=(z-Zs['spine_01'])/(Zs['spine_02']-Zs['spine_01']); w={'spine_02':t,'spine_01':1-t}
        elif z>wz: t=(z-wz)/(Zs['spine_01']-wz); w={'spine_01':t,'pelvis':1-t}
        else: f=min(1,(wz-z)/.20)*hang; s=.5+.5*max(-1,min(1,v.co.x/.085)); w={'pelvis':1-f,'thigh_l':f*s,'thigh_r':f*(1-s)}
        for b,x in w.items(): v[ly][I[b]]=x
    def cloth_grid(nm,grid,mats,mi=lambda j,i:0,close=False,hang=.62):
        o=bpy.data.objects.new(nm,bpy.data.meshes.new(nm)); bpy.context.scene.collection.objects.link(o); names=list(Zs); [o.vertex_groups.new(name=b) for b in names]; I={b:i for i,b in enumerate(names)}; bm=bmesh.new(); ly=bm.verts.layers.deform.verify(); V_=[[bm.verts.new(p) for p in r] for r in grid]
        for r in V_:
            for v in r: weigh(bm,ly,v,I,hang)
        n=len(grid[0])
        for j in range(len(grid)-1):
            for i in range(n if close else n-1): f=bm.faces.new((V_[j][i],V_[j+1][i],V_[j+1][(i+1)%n],V_[j][(i+1)%n])); f.material_index=mi(j,i); f.smooth=True
        bm.normal_update(); bm.to_mesh(o.data); bm.free(); [o.data.materials.append(m) for m in mats]; extra.append(o); return o
    def panel(nm,zt,zb,hw,off,mats,NX=9,NZ=14,mi=lambda j,i:0,cx=0,smooth=3,drape=True,hang=.80):
        """a flat piece lying on the front of the clothes: apron, tie, zip"""
        g=[]
        for j in range(NZ+1):
            z=zt+(zb-zt)*j/NZ; w=hw(j/NZ); row=[]
            for i in range(NX+1):
                x=cx+(i/NX*2-1)*w; y=min([q for q in(front(x,z),front(x*.96,z+.01),front(x*.96,z-.01)) if q is not None],default=None); row.append([x,y,z])
            ok=[q[1] for q in row if q[1] is not None]; base=min(ok) if ok else (min(q[1] for q in g[-1]) if g else -.1)
            for q in row: q[1]=base+.05 if q[1] is None else min(q[1],base+(.075 if w>.1 else .05))
            g.append(row)
        if drape:                                                                     # below the belly it hangs, it does not cling to the legs
            for j in range(1,NZ+1):
                if g[j][0][2]<wz+.02:
                    lo=min(q for q in(front(x_/100,g[j][0][2]) for x_ in range(-20,21,2)) if q is not None) if g[j][0][2]>kz else g[j-1][NX//2][1]
                    for i in range(NX+1): u=abs(i/NX*2-1); g[j][i][1]=min(g[j][i][1],lo+.022*u**3,g[j-1][i][1]+.004)
        for _ in range(smooth): g=[[[q[0],sum(g[min(NZ,max(0,j+a))][min(NX,max(0,i+b))][1] for a in(-1,0,1) for b in(-1,0,1))/9,q[2]] for i,q in enumerate(r)] for j,r in enumerate(g)]
        return cloth_grid(nm,[[(q[0],q[1]-off,q[2]) for q in r] for r in g],mats,mi,False,hang)
    def wrap(nm,zt,zb,a0,a1,grow,mats,NA=28,NZ=8,mi=lambda j,i:0,hang=.72):
        """a piece that goes round the body: skirts of a coat, a belt, a band"""
        close=abs(a1-a0)>=math.tau-1e-6; n=NA if close else NA+1; R=np.zeros((NZ+1,n)); zs=[zt+(zb-zt)*j/NZ for j in range(NZ+1)]; ang=[a0+(a1-a0)*i/NA for i in range(n)]
        for j,z in enumerate(zs):
            for i,a in enumerate(ang): r=[around(a+d,z) for d in(-.12,0,.12)]; r=[q for q in r if q]; R[j,i]=max(r) if r else (R[j-1,i] if j else .15)
        for j in range(1,NZ+1): 
            if zs[j]<wz: R[j]=np.maximum(R[j],R[j-1]*.995)
        for _ in range(4 if NZ<3 else 2): R=(np.roll(R,1,1)+R*2+np.roll(R,-1,1))/4 if close else np.c_[R[:,:1],(R[:,:-2]+2*R[:,1:-1]+R[:,2:])/4,R[:,-1:]]
        return cloth_grid(nm,[[((R[j,i]+grow(j/NZ,ang[i]))*math.sin(ang[i]),cyy-(R[j,i]+grow(j/NZ,ang[i]))*math.cos(ang[i]),zs[j]) for i in range(n)] for j in range(NZ+1)],mats,mi,close,hang)
    kits=[]
    def kit(bone): k=K('gear_'+bone); kits.append((k,bone)); return k
    def plate(k,x,z,f,off=.004):
        """stand on the cloth at the chest: x left, z height; drawing axes there: X = left, Z = up, -Y = out"""
        y=front(x,z); y=-.12 if y is None else y; a,b=front(x-.02,z),front(x+.02,z); yaw=math.degrees(math.atan2((b or y)-(a or y),.04)); u,d=front(x,z+.02),front(x,z-.02); pit=math.degrees(math.atan2((u or y)-(d or y),.04))
        with k.at(x,y-off,z,rz=yaw,rx=-pit): f()
    NG=lambda n,r,t0=90:[(r*math.cos(math.radians(t0+360*i/n)),r*math.sin(math.radians(t0+360*i/n))) for i in range(n)]
    def coin(k,prof,y0,y1): c=(0,(y0+y1)/2,0); F=[(x,y0,z) for x,z in prof]; B=[(x,y1,z) for x,z in prof]; k.poly(F,toward=(0,y0-9,0)); [k.poly([F[i],F[(i+1)%len(F)],B[(i+1)%len(F)],B[i]],away=c) for i in range(len(F))]
    if 'pin' in G:
        k=kit('spine_03'); px=.088 if sp['g'] else .080; pzz=nz-.135
        if 'coat' in G: px=.098
        if sp['dye']=='suit': px,pzz=(.066,nz-.105) if sp['g'] else (.058,nz-.100)
        if 'apron' in G: px,pzz=.066,nz-.185
        def pin(): k.set(BRASS,.3); coin(k,NG(5,.0215),-.004,0); k.set(GREEN,.5); coin(k,NG(5,.0168),-.0055,-.003); k.set(tuple(min(1,c*1.35) for c in BRASS),.3); coin(k,NG(3,.0135),-.0085,-.005)
        plate(k,px,pzz,pin,.026 if 'apron' in G else .006 if 'coat' not in G else .010)
    if 'tag' in G:
        k=kit('spine_03')
        def tag(): k.set(CREAM,.5); k.box(0,-.003,-.012,.062,.005,.024,.002); k.set(GREEN,.5); k.box(0,-.0062,.0045,.052,.001,.004); k.set(INK,.5); [k.box(q,-.0062,-.0055,w,.001,.0045) for q,w in((-.014,.018),(.006,.014),(.0195,.006))]
        plate(k,-.092 if 'apron' not in G else -.055,nz-(.145 if 'apron' not in G else .185),tag,.006 if 'apron' not in G else .026)
    if 'square' in G: k=kit('spine_03'); plate(k,.098,nz-.172,lambda:(k.set(hx('#cfa85c'),.7),k.poly([(-.022,-.004,0),(.022,-.004,.004),(.014,-.006,.024),(.002,-.005,.012),(-.010,-.006,.026)],toward=(0,-9,0))),.006)
    if 'tie' in G or 'buttons' in G: panel('front',nz-.030,nz-.175,lambda t:.052*(1-t)+.010,.004,[flat('shirt',WHITE)],NX=4,NZ=7,smooth=2,drape=False)
    if 'tie' in G:
        nk=front(0,nz-.055) ; panel('tie',nz-.045,wz+.10,lambda t:.014 if t<.04 else .013+.022*min(1,t/.8) if t<.93 else .035*(1-t)/.07+.002,.012,[flat('tie',hx('#1c2530'))],NX=2,NZ=14,smooth=2,drape=False); k=kit('spine_03'); plate(k,0,nz-.050,lambda:(k.set(hx('#1c2530'),.6),k.prism([(-.019,.016),(.019,.016),(.012,-.016),(-.012,-.016)],-.012,.004,.003)),.010); plate(k,0,nz-.235,lambda:(k.set(BRASS,.3),k.box(0,-.004,-.003,.042,.006,.006,.001)),.012)
    if 'epaulettes' in G:
        for s,b in((1,'clavicle_l'),(-1,'clavicle_r')):
            k=kit(b); S0=hd('upperarm_l' if s>0 else 'upperarm_r'); a=Vector((s*.085,hd('clavicle_l').y+.02,0)); e=Vector((S0.x-s*.01,S0.y+.004,0)); zt=lambda q:(lambda h:h[0].z if h[0] else S0.z+.05)(BVHTree.FromPolygons([tuple(p) for p in CV],[tuple(p.vertices) for p in cl.data.polygons]).ray_cast(Vector((q.x,q.y,3)),Vector((0,0,-1)))); a.z,e.z=zt(a)+.006,zt(e)+.006; k.set(GREEN,.6); k.beam(a,e,.044,.007); q=a.lerp(e,.86); q.z+=.002; q2=a.lerp(e,.96); q2.z+=.002; k.set(BRASS,.3); k.beam(q,q2,.046,.008)
    if 'radio' in G:
        k=kit('pelvis'); a=math.radians(-98); z=wz+.035; r=around(a,z) or .17; x,y=math.sin(a)*(r+.018),cyy-math.cos(a)*(r+.018)
        with k.at(x,y,z,rz=math.degrees(a)): k.set((.012,.012,.014),.5); k.box(0,0,-.045,.055,.030,.105,.006); k.cyl((.016,.004,.055),(.016,.004,.150),.0055,.004,8); k.cyl((-.012,0,.055),(-.012,0,.070),.007,seg=8); k.set((.05,.05,.055),.6); k.box(0,-.0155,-.03,.038,.003,.040); k.set(hx('#3aa06a'),.3); k.box(.012,-.0165,.035,.010,.002,.006)
        k=kit('spine_03'); plate(k,-.115,nz-.085,lambda:(k.set((.012,.012,.014),.5),k.box(0,-.010,-.028,.036,.020,.050,.005),k.set((.06,.06,.065),.6),k.box(0,-.021,-.020,.024,.002,.026)),.004)
    if 'buttons' in G:
        k=kit('spine_02'); 
        for x in(-.045,.055):
            for z in(nz-.16,nz-.235,nz-.31): plate(k,x,z,lambda:(k.set(hx('#2f5a4b'),.4),k.cyl((0,0,0),(0,-.006,0),.0085,.007,10)),.003)
        panel('placket',nz-.10,nz-.36,lambda t:.0022,.0055,[flat('seam',hx('#b9b6ae'))],NX=1,NZ=8,cx=.080,smooth=1,drape=False)
    if 'zip' in G: panel('zip',nz-.085,wz-.03,lambda t:.0045,.006,[flat('zip',hx('#b98f45'))],NX=1,NZ=14,smooth=1,drape=False)
    def neckband(k,c,z0,z1,g0,g1,tilt=.022):
        nv=[v for v in(<email> for v in body.data.vertices) if abs(v.z-(nz+.025))<.02 and abs(v.x)<.10]; nrx=max(abs(v.x) for v in nv); a_,b_=min(v.y for v in nv),max(v.y for v in nv); cc=(a_+b_)/2; Q=lambda a,z,g:((nrx+g)*math.sin(a),cc-((b_-a_)/2+g)*math.cos(a),z+tilt*(1-math.cos(a))/2); k.set(c,.8)
        for i in range(20):
            a,b=i/20*math.tau,(i+1)/20*math.tau
            for (za,ga),(zb,gb) in(((z0,g0),((z0+z1)/2,max(g0,g1)+.003)),(((z0+z1)/2,max(g0,g1)+.003),(z1,g1))): k.poly([Q(a,za,ga),Q(b,za,ga),Q(b,zb,gb),Q(a,zb,gb)],away=(0,cc,nz),smooth=True)
        return a_
    if 'scarf' in G:
        k=kit('neck_01'); y_=neckband(k,GREEN2,nz-.026,nz+.016,.018,.007); k.box(0,y_-.020,nz-.030,.030,.022,.026,.006)
        for x0,x1,l in((-.004,-.030,.060),(.004,.026,.066)): k.poly([(x0-.010,y_-.030,nz-.016),(x0+.010,y_-.032,nz-.016),(x1+.014,y_-.034,nz-.016-l),(x1-.012,y_-.030,nz-.022-l*.9)],toward=(0,-9,0)); k.poly([(x0-.010,y_-.028,nz-.016),(x0+.010,y_-.030,nz-.016),(x1+.014,y_-.032,nz-.016-l),(x1-.012,y_-.028,nz-.022-l*.9)],toward=(0,9,0))
    if 'apron' in G:
        m=[flat('apron',GREEN2 if name!='crew_gardener' else GREEN,.85),flat('trim',BRASS)]; zt=nz-.135; hwf=lambda z:.112 if z>wz+.20 else .112+min(1,(wz+.20-z)/.09)*.080; zb=kz+.09; ap=panel('apron',zt,zb,lambda t:hwf(zt+(zb-zt)*t),.017,m,NX=10,NZ=16,mi=lambda j,i:1 if j==0 else 0)
        for s in(1,-1):                                                              # straps over the shoulders
            pts=[]; 
            for i in range(7): t=i/6; x=s*(.100-.022*t); z=zt+(nz+.012-zt)*t; y=front(x,z); pts.append((x,(y if y is not None else pts[-1][1]+.03)-.010,z))
            g=[[(p[0]-.012,p[1],p[2]),(p[0]+.012,p[1],p[2])] for p in pts]; cloth_grid('strap',g,[m[0]])
        wrap('ties',wz+.175,wz+.150,math.radians(42),math.radians(318),lambda t,a:.007,[m[0]],NA=20,NZ=1)
        k=kit('spine_01'); plate(k,0,wz+.055,lambda:None); y=front(0,wz+.03); y=(-.13 if y is None else y)-.030; k.set(tuple(c*1.25 for c in GREEN2),.85); k.box(0,y+.004,wz-.10,.20,.004,.115,.002) if False else None
        if name=='crew_gardener': k=kit('spine_02'); plate(k,-.03,nz-.19,lambda:(k.set(hx('#7a4a2a'),.6),k.cyl((0,-.024,-.02),(0,-.024,.055),.008,.007,8),k.set((.55,.56,.57),.35),k.box(0,-.024,.055,.026,.004,.055,.002)),.0)
    if 'waistapron' in G:
        m=[flat('apron',WHITE,.85),flat('band',GREEN2)]; zt=wz+.145; zb=kz+.05; panel('apron',zt,zb,lambda t:.165,.024,m,NX=11,NZ=13,mi=lambda j,i:1 if j==0 else 0,hang=.86); wrap('ties',wz+.145,wz+.105,math.radians(55),math.radians(305),lambda t,a:.009,[m[1]],NA=20,NZ=1); k=kit('pelvis'); y=front(-.12,wz+.06); k.set(hx('#7fa593'),.8); y=(-.1 if y is None else y)-.030; k.poly([(-.155,y+.012,wz+.12),(-.105,y,wz+.12),(-.100,y-.004,wz-.10),(-.150,y+.008,wz-.085)],toward=(0,-9,0)); k.poly([(-.155,y+.014,wz+.12),(-.105,y+.002,wz+.12),(-.100,y-.002,wz-.10),(-.150,y+.010,wz-.085)],toward=(0,9,0))
    if 'coat' in G:
        W,Bm=flat('coat',tuple(c*1.0 for c in WALNUT),.85),flat('coattrim',BRASS); a0=math.radians(9); wrap('coat',wz+.10,kz-.02,a0,math.tau-a0,lambda t,a:.016+.060*t+.018*t*abs(math.sin(a*3.5)),[W,Bm],NA=34,NZ=10,mi=lambda j,i:1 if j==9 or i in(0,33) else 0,hang=.80)
        for s,b in((1,'l'),(-1,'r')):
            k=kit('lowerarm_'+b); w0,e0=hd('hand_'+b),hd('lowerarm_'+b); d=(e0-w0).normalized(); near=[ (Vector(p)-w0-d*((Vector(p)-w0).dot(d))).length for p,q in zip(CV,cdom) if q in('lowerarm_'+b,'hand_'+b) and abs((Vector(p)-w0).dot(d)-.035)<.03]; r=(max(near) if near else .045)+.003; k.set(BRASS,.35); k.cyl(w0+d*.018,w0+d*.030,r,r,16,caps=False); k.set(tuple(c*.75 for c in WALNUT),.8); k.cyl(w0+d*.030,w0+d*.085,r,r+.004,16,caps=False); k.set(BRASS,.35); k.cyl(w0+d*.085,w0+d*.092,r+.005,r+.005,16,caps=False)
        k=kit('spine_02'); 
        for z in(nz-.20,nz-.275,nz-.35):
            for x in(.070,-.070): plate(k,x,z,lambda:(k.set(BRASS,.3),k.cyl((0,0,0),(0,-.007,0),.0105,.008,12)),.004)
        k=kit('spine_01'); plate(k,.0,wz+.13,lambda:(k.set(BRASS,.3),k.tube([(-.024,-.004,-.016),(.024,-.004,-.016),(.024,-.004,.016),(-.024,-.004,.016),(-.024,-.004,-.016)],.0035,6)),.016); wrap('belt',wz+.150,wz+.110,0,math.tau,lambda t,a:.014,[flat('beltm',tuple(c*.45 for c in WALNUT))],NA=26,NZ=1)
    if 'tunic' in G:
        T=flat('tunic',tuple(c*.97 for c in PEARL),.85); Hm=flat('hem',hx('#8f949c')); a0=math.radians(5); wrap('tunic',wz+.115,wz-.27,a0,math.tau-a0,lambda t,a:.010+.042*t+.008*t*math.sin(a*5),[T,Hm],NA=32,NZ=8,mi=lambda j,i:1 if j==7 else 0,hang=.70); wrap('sash',wz+.150,wz+.100,0,math.tau,lambda t,a:.011,[flat('sashm',GREEN2)],NA=26,NZ=1); k=kit('spine_01'); plate(k,.0,wz+.125,lambda:(k.set(BRASS,.3),coin(k,NG(5,.026),-.006,0),k.set(PEARL,.4),coin(k,NG(5,.018),-.008,-.004)),.013)
    if 'rag' in G or 'cloth' in G:
        k=kit('thigh_r'); a=math.radians(-150); z=wz-.02; r=(around(a,z) or .16)+.010; x,y=math.sin(a)*r,cyy-math.cos(a)*r; c=hx('#b04a35') if 'rag' in G else CREAM
        with k.at(x,y,z,rz=math.degrees(a)): 
            k.set(c,.85)
            for i,(w,l,o) in enumerate(((.050,.15,0),(.040,.19,.008),(.034,.12,-.010))): g=[(-w/2+o,-.004*i-.002,.01),(o,-.012-.004*i,.012),(w/2+o,-.004*i,.01),(w/2+o+.006,-.010-.004*i,-l*.6),(o+.004,-.018-.004*i,-l),(-w/2+o-.004,-.006-.004*i,-l*.8)]; k.poly(g,toward=(0,-9,0)); k.poly([(p[0],p[1]+.002,p[2]) for p in g],toward=(0,9,0))
    kh=kit('head'); fx,fy=rx+.034,ry+.040; hat=next((q for q in('peak','cap','cap2','toque','straw') if q in G),None); base=top-.085
    def el(k,prof,seg=26,ph=lambda a:0):
        for (r0,z0),(r1,z1) in zip(prof,prof[1:]):
            for i in range(seg):
                a0,a1=i/seg*math.tau,(i+1)/seg*math.tau; Q=lambda r,a,z:(r*fx*math.cos(a),r*fy*math.sin(a),z+ph(a)*r); p=[Q(r0,a0,z0),Q(r0,a1,z0),Q(r1,a1,z1),Q(r1,a0,z1)]; p=p[:3] if r1<1e-5 else p; m=((r0+r1)/2,(z0+z1)/2); nr,nzv=(z1-z0),-(r1-r0); am=(a0+a1)/2; cc=sum((Vector(q) for q in p),Vector())/len(p); k.poly(p,toward=cc+Vector((nr*math.cos(am),nr*math.sin(am),nzv)).normalized(),smooth=True)
    def visor(k,c,out,drop,w=1.03,seg=12,arc=74):
        k.set(c,.3); T=[]; 
        for up_ in(0,-.004): T.append([[(w*fx*math.sin(a)*(1+0*q),-fy*(math.cos(a)*(1+q*out)) ,-.004+up_-drop*q*(.4+.6*math.cos(a)))for a in[math.radians(-arc+2*arc*i/seg) for i in range(seg+1)]] for q in(0,.5,1)])
        for tt,s in((T[0],1),(T[1],-1)):
            for j in range(2):
                for i in range(seg): k.poly([tt[j][i],tt[j][i+1],tt[j+1][i+1],tt[j+1][i]],toward=(0,-fy,9*s),smooth=True)
    if hat:
        with kh.at(hxx,hy,base+{'peak':.016,'straw':.012}.get(hat,.006),rx={'toque':-4,'straw':-9}.get(hat,-7)):
            k=kh
            if hat=='peak': k.set(GREEN,.6); el(k,[(1.0,-.012),(1.0,.034)]); k.set(BRASS,.3); el(k,[(1.012,.026),(1.012,.034)]); k.set(WHITE,.7); el(k,[(.99,.030),(.99,.062)]); el(k,[(1.0,.034),(1.20,.066),(1.24,.082),(1.16,.096),(.70,.106),(0,.104)],ph=lambda a:-.020*math.sin(a)); visor(k,(.010,.010,.012),.42,.022); k.set(BRASS,.3); 
            if hat=='peak':
                with k.at(0,-fy*1.06,.040,rx=-14): coin(k,NG(5,.024),-.006,.004); k.set(GREEN,.4); coin(k,NG(3,.014),-.009,-.004)
            if hat in('cap','cap2'):
                c=GREEN2 if hat=='cap' else hx('#2b343c'); k.set(c,.7); el(k,[(1.0,-.014),(1.0,.026),(.94,.060),(.76,.086),(.42,.099),(0,.102)]); visor(k,tuple(q*.7 for q in c),.92,.030,1.0,12,58); k.set(BRASS,.3); k.cyl((0,0,.100),(0,0,.107),.009,seg=8)
                with k.at(0,-fy*.985,.034,rx=-14): k.set(CREAM,.5); coin(k,NG(5,.019),-.003,.004); k.set(BRASS,.4); coin(k,NG(3,.012),-.006,-.002)
            if hat=='toque':
                k.set(WHITE,.8); el(k,[(1.0,-.010),(1.03,.075)]); sg=26; pl=lambda a:.0
                def puff(r,z):
                    return [((r*(1+.045*math.sin(a*9)))*fx*math.cos(a),(r*(1+.045*math.sin(a*9)))*fy*math.sin(a),z+.010*math.sin(a*2+.6)) for a in[i/36*math.tau for i in range(36)]]
                R=[puff(1.02,.074),puff(1.26,.108),puff(1.34,.150),puff(1.22,.190),puff(.80,.212),puff(.30,.216)]
                for a_,b_ in zip(R,R[1:]):
                    for i in range(36): k.poly([a_[i],a_[(i+1)%36],b_[(i+1)%36],b_[i]],away=(0,0,.12),smooth=True)
                k.poly(R[-1],toward=(0,0,9))
            if hat=='straw':
                c=hx('#d9b877'); wv=lambda a:.006*math.sin(a*2+.4)+.004*math.cos(a*3); k.set(c,.9); el(k,[(1.02,.004),(1.5,-.004),(2.05,-.026)],30,wv); k.set(tuple(q*.8 for q in c),.9); el(k,[(2.05,-.030),(1.5,-.008),(1.02,.0)],30,wv); k.set(c,.9); el(k,[(1.02,.0),(1.0,.045),(.93,.088),(.70,.108),(0,.104)]); k.set(GREEN2,.7); el(k,[(1.03,.004),(1.022,.032)])
    if 'glasses' in G:
        k=kh; k.set((.030,.022,.016),.3); gy=ef-.016
        for s in(1,-1): cx=hxx+s*.032; k.tube([(cx+.0235*math.cos(a),gy+.004*abs(math.cos(a)),ez+.0185*math.sin(a)) for a in[i/18*math.tau for i in range(19)]],.0015,4); k.beam((hxx+s*.0555,gy+.004,ez+.004),(hxx+s*(rx+.001),hy+.01,ez+.006),.003,.005)
        k.beam((hxx-.0095,gy,ez+.004),(hxx+.0095,gy,ez+.004),.003,.003)
    if 'goggles' in G:
        k=kh; gz=ez+.072; HV=np.array([tuple(p) for p in hv]); yf=lambda x:min([p[1] for p in HV if abs(p[0]-hxx-x)<.02 and abs(p[2]-gz)<.02],default=ef); 
        for s in(1,-1):
            c=Vector((hxx+s*.034,yf(s*.034)-.012,gz)); n=Vector((s*.28,-1,.38)).normalized(); k.set(BRASS,.3); k.cyl(c+n*-.012,c+n*.016,.029,.027,18); k.set((.02,.05,.05),.1); k.cyl(c+n*.0162,c+n*.0175,.0215,.020,16); k.set(tuple(q*.5 for q in WALNUT),.7); k.cyl(c+n*-.022,c+n*-.010,.031,.030,16)
        k.set(BRASS,.3); k.beam((hxx-.010,yf(0)-.016,gz+.002),(hxx+.010,yf(0)-.016,gz+.002),.008,.006); k.set(tuple(q*.42 for q in WALNUT),.8); ha=[v for v in(P['hair']<email> for v in P['hair'].data.vertices)] if 'hair' in P else []; al=[Vector(p) for p in HV]+ha
        def rr(a,z): d=Vector((math.sin(a),-math.cos(a),0)); q=[(p.x-hxx)*d.x+(p.y-hy)*d.y for p in al if abs(p.z-z)<.018]; return max(q)+.004
        A_=[math.radians(28+304*i/18) for i in range(19)]; zz=lambda a:gz-.030*(1-math.cos(a))/2*1.0; pt=lambda a,dz:(hxx+math.sin(a)*rr(a,zz(a)),hy-math.cos(a)*rr(a,zz(a)),zz(a)+dz)
        for a,b in zip(A_,A_[1:]): k.poly([pt(a,-.011),pt(b,-.011),pt(b,.011),pt(a,.011)],away=(hxx,hy,gz),smooth=True)
    for k,b in kits:
        if not k.f: continue
        g=k.build(); vg=g.vertex_groups.new(name=b); vg.add(list(range(len(g.data.vertices))),1,'REPLACE'); extra.append(g); m=g.data.materials[0]; m.use_nodes=True; nt=m.node_tree
        if not any(n.type=='VERTEX_COLOR' for n in nt.nodes): vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='c'; nt.links.new(vc.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    if hat and 'hair' in P:       # hair under the hat is taken off
        o=P['hair']; cut={'toque':.070,'straw':.030}.get(hat,.078); bm=bmesh.new(); bm.from_mesh(o.data); W=o.matrix_world; bmesh.ops.delete(bm,geom=[v for v in bm.verts if (<email>).z>top-cut],context='VERTS'); bm.verts.ensure_lookup_table(); 'cap2' in G and bmesh.ops.delete(bm,geom=[v for v in bm.verts if (<email>).y<hy-.03 and abs((<email>).x-hxx)<.060 and (<email>).z<ez-.018],context='VERTS'); bm.to_mesh(o.data); bm.free()
    def tris(o): return sum(len(p.vertices)-2 for p in o.data.polygons)
    if 'gloves' in G: gl=flat('glove',hx('#8a6a3c'),.9); body.data.materials.append(gl); gi_=len(body.data.materials)-1
    # skin nobody sees goes; the face keeps its detail, the rest is made light
    act(body); dd=dom(body); bm=bmesh.new(); bm.from_mesh(body.data); bm.verts.ensure_lookup_table(); hid=[f for f in bm.faces if all(dd[v.index].startswith(('foot','ball','calf','thigh','pelvis','spine_01','spine_02')) for v in f.verts)]; bmesh.ops.delete(bm,geom=hid,context='FACES'); bm.to_mesh(body.data); bm.free()
    aim=dict(skin=2500,eyes=260,lash=368,brows=192,cloth=1700,shoe=300,hair=1300 if sp.get('hair')=='long01' and not hat else 1050); print('RAW',{n:tris(o) for n,o in P.items()},{o.name:tris(o) for o in extra})
    # the inside of the mouth: a face goes only if it cannot be seen from any side outside the head
    from mathutils.bvhtree import BVHTree
    bm_=bmesh.new(); bm_.from_mesh(body.data); bm_.transform(body.matrix_world); bm_.faces.ensure_lookup_table(); tree=BVHTree.FromBMesh(bm_); dd=dom(body); D_=[Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))) for a in[math.radians(q) for q in range(-90,91,15)] for e in[math.radians(q) for q in(-50,-30,-15,0,15,30,50)]]; gone=[]
    for f in bm_.faces:
        q=f.calc_center_median()
        if dd[f.verts[0].index]!='head' or not(q.z<ez-.046 and abs(q.x-hxx)<.05 and q.y<hy+.02): continue
        pts=[q.lerp(v.co,.8) for v in f.verts]+[q]
        if not any(tree.ray_cast(p+d*.0006,d,.4)[0] is None for p in pts for d in D_): gone.append(f.index)
    gs=set(gone)
    for _ in(0,1): gs={i for i in gs if all(g.index in gs or dd[g.verts[0].index]!='head' for v in bm_.faces[i].verts for g in v.link_faces)}
    gone=sorted(gs); bm_.free(); bm_=bmesh.new(); bm_.from_mesh(body.data); bm_.faces.ensure_lookup_table(); print('MOUTH inside faces',len(gone),'of',len(bm_.faces)); bmesh.ops.delete(bm_,geom=[bm_.faces[i] for i in gone],context='FACES'); bm_.to_mesh(body.data); bm_.free()
    if 'hair' in P and not hat:       # the scalp sits a little lower, so it never shows through the hair
        Wi=body.matrix_world.inverted(); c0=Vector((hxx,hy,top-.10)); dd=dom(body)
        for v in body.data.vertices:
            q=<email>
            if dd[v.index]=='head' and q.z>top-.055: f_=min(1,(q.z-top+.055)/.025); v.co=Wi@(q+(c0-q).normalized()*.010*f_)
    if tris(body)>aim['skin']:
        vg=body.vertex_groups.new(name='keep'); dd=dom(body)
        for i,b in enumerate(dd): q=<email>[i].co; vg.add([i],.06 if b=='head' and q.y<hy-.03 and abs(q.x-hxx)<.034 and ez-.092<q.z<ez-.046 else .32 if b=='head' and q.y<hy-.01 and q.z<ez+.045 else .55 if b.startswith(('hand','index','middle','ring','pinky','thumb')) else 1,'REPLACE')
        import collections; print('SKIN',collections.Counter(b.split('_')[0] for b in dd)); m=body.modifiers.new('d','DECIMATE'); m.vertex_group='keep'; m.vertex_group_factor=1.0; m.ratio=aim['skin']/tris(body); bpy.ops.object.modifier_apply(modifier='d')
    for n,o in P.items():
        t=tris(o)
        if n!='skin' and t>aim[n]: act(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=aim[n]/t; bpy.ops.object.modifier_apply(modifier='d')
    if 'gloves' in G:
        dd=dom(body); H_=lambda i:dd[i].startswith(('hand','index','middle','ring','pinky','thumb')); 
        for p in body.data.polygons:
            if all(H_(i) for i in p.vertices): p.material_index=gi_
        for v in body.data.vertices:
            if H_(v.index): v.co+=v.normal*.0022/body.matrix_world.to_scale().x
    paint=[P.pop('brows'),P.pop('lash')]; view.update()
    for o in paint: o.parent=None; o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4)
    allo=[*P.values(),*extra]; hands=lambda o,p,dd:o is body and dd[p.vertices[0]].startswith(('hand','index','middle','ring','pinky','thumb'))
    for o in allo:
        me=o.data
        while len(me.uv_layers)>1: me.uv_layers.remove(me.uv_layers[-1])
        if not me.uv_layers: me.uv_layers.new(name='uv')
        me.uv_layers[0].name='uv'; me.uv_layers.new(name='atlas')
        for a in [a for a in me.color_attributes if a.name!='c']: me.color_attributes.remove(a)
        if 'c' not in me.color_attributes: a=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); a.data.foreach_set('color',np.ones(len(me.loops)*4,np.float32))
        base_s={P['eyes']:3.0,P.get('hair'):1.15}.get(o,1.0); sc=np.full(len(me.polygons),base_s,np.float32)
        if o is body: dd=dom(o); fr=[(<email>) for v in me.vertices]; sc=np.array([3.1 if dd[p.vertices[0]]=='head' and fr[p.vertices[0]].y<hy+.02 else 1.4 for p in me.polygons],np.float32)
        elif o.name.startswith('gear'): sc[:]=1.5
        me.attributes.new('scale','FLOAT','FACE').data.foreach_set('value',sc)
    act(allo[0]); [o.select_set(True) for o in allo]; bpy.ops.object.join(); J=view.objects.active; J.name=name; me=J.data
    me.uv_layers.active=me.uv_layers['atlas']; act(J); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(82),island_margin=.0015); bpy.ops.object.mode_set(mode='OBJECT')
    sc=np.empty(len(me.polygons),np.float32); me.attributes['scale'].data.foreach_get('value',sc); uv=me.uv_layers['atlas'].data
    for p in me.polygons:
        s=float(sc[p.index])
        if s!=1:
            for li in p.loop_indices: uv[li].uv=uv[li].uv*s+Vector((3*round(s*10),0))
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=.0022,rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
    N=1024; im=bpy.data.images.new('at',N,N,alpha=True,float_buffer=True); scn=bpy.context.scene; scn.cycles.samples=16
    for m in me.materials: n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; m.node_tree.nodes.active=n
    px=lambda:np.array(im.pixels[:],np.float32).reshape(N,N,4)
    act(J); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'COLOR'},margin=5,use_clear=True); col=px()[...,:3].copy(); im.pixels.foreach_set(np.zeros(N*N*4,np.float32)); own=[(m,next(n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL')) for m in me.materials]; scn.cycles.samples=16
    for o,ext,mx,op in((paint[1],.0025,.006,.62),(paint[0],.006,.014,.95)):
        me2=o.data; mt=me2.materials[0]; nt=mt.node_tree; src=img_of(mt); out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(e.outputs[0],out.inputs[0]); o.hide_render=False; R_=[]
        for k_ in(0,1):
            nt.links.new(src.outputs['Color' if k_==0 else 'Alpha'],e.inputs[0])
            for q in view.objects: q.select_set(False)
            o.select_set(True); J.select_set(True); view.objects.active=J; bpy.ops.object.bake(type='EMIT',margin=2,use_clear=True,use_selected_to_active=True,cage_extrusion=ext,max_ray_distance=mx); R_.append(px()[...,:3].copy())
        aa=np.clip(R_[1][...,:1]*1.15,0,1)*op; print('PAINT',o.name,round(float(aa.max()),2),int((aa>.3).sum())); cc=R_[0] if o is paint[0] else R_[0]*0+.006; col=col*(1-aa)+np.minimum(cc,.25)*aa; bpy.data.objects.remove(o)
    act(J); scn.cycles.samples=48; scn.world.light_settings.distance=.22; bpy.ops.object.bake(type='AO',margin=5,use_clear=True); ao=px()[...,:1].copy()
    for m in me.materials:
        nt=m.node_tree; src=img_of(m); out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); e=nt.nodes.new('ShaderNodeEmission'); nmz=(m.name+' '+(src.image.name if src else '')).lower(); see=any(h in nmz for h in('hair','brow','short0','afro','bob0','long0','ponytail','braid','lash')); src and nt.links.new(src.outputs['Alpha'],e.inputs[0]) if see and src else setattr(e.inputs[0],'default_value',(1,1,1,1)); nt.links.new(e.outputs[0],out.inputs[0])
    scn.cycles.samples=4; bpy.ops.object.bake(type='EMIT',margin=5,use_clear=True); al=px()[...,:1].copy()
    for m in me.materials: nt=m.node_tree; out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); e=nt.nodes.new('ShaderNodeEmission'); at_=nt.nodes.new('ShaderNodeAttribute'); at_.attribute_name='scale'; nt.links.new(at_.outputs['Fac'],e.inputs[0]); nt.links.new(e.outputs[0],out.inputs[0])
    bpy.ops.object.bake(type='EMIT',margin=5,use_clear=True); fm=px()[...,:1].copy(); eye_=(abs(fm-3.0)<.04); face_=(abs(fm-3.1)<.04); print('MASK eyes',int(eye_.sum()),'face',int(face_.sum())); k_ao=np.where(eye_,.24,np.where(face_,.34,.54)); lin=np.clip(col*(1-k_ao+k_ao*ao),0,1); o=np.concatenate([l2s(lin),al],2); o2=bpy.data.images.new('out',N,N,alpha=True); o2.pixels.foreach_set(o.astype(np.float32).ravel()); o2.filepath_raw=TMP+'/%s.png'%name; o2.file_format='PNG'; o2.save()
    me.materials.clear(); me.materials.append(bpy.data.materials.new('person'))
    for p in me.polygons: p.material_index=0; p.use_smooth=True
    me.uv_layers.remove(me.uv_layers['uv']); me.color_attributes.remove(me.color_attributes['c']); me.attributes.remove(me.attributes['scale'])
    for g in [g for g in J.vertex_groups if g.name not in bones]: J.vertex_groups.remove(g)
    mod=J.modifiers.new('arm','ARMATURE'); mod.object=rig; J.parent=rig; J.matrix_parent_inverse=rig.matrix_world.inverted()
    # the hands: closed as in a loose grip, then handed to the hand bone (the same shape The Road's people have)
    ns=dict(bpy=bpy,math=math,json=json,Vector=Vector,Matrix=Matrix,rig=rig,body=J,view=view,__name__='mo'); exec(MO,ns); [ns['curl'](s,30) for s in 'lr']; view.update()
    FI=('index','middle','ring','pinky','thumb'); small=lambda n:n.split('_')[0] in FI or n.startswith('ball') or n=='Root'
    dg=bpy.context.evaluated_depsgraph_get(); ev=J.evaluated_get(dg); m2=ev.to_mesh(); co=np.empty(len(m2.vertices)*3,np.float32); m2.vertices.foreach_get('co',co); ev.to_mesh_clear(); me.vertices.foreach_set('co',co); me.update()
    for pb in rig.pose.bones: pb.matrix_basis=Matrix.Identity(4)
    view.update(); gi={g.name:g for g in J.vertex_groups}
    for v in me.vertices:
        ad={}
        for g in v.groups:
            n=J.vertex_groups[g.group].name
            if small(n): t='pelvis' if n=='Root' else ('foot_' if n.startswith('ball') else 'hand_')+n[-1]; ad[t]=ad.get(t,0)+g.weight
        for t,w in ad.items(): (gi.get(t) or gi.setdefault(t,J.vertex_groups.new(name=t))).add([v.index],w,'ADD')
    for g in [g for g in J.vertex_groups if small(g.name)]: J.vertex_groups.remove(g)
    act(J); bpy.ops.object.vertex_group_limit_total(limit=4); bpy.ops.object.vertex_group_normalize_all(lock_active=False)
    act(rig); bpy.ops.object.mode_set(mode='EDIT'); [rig.data.edit_bones.remove(b) for b in list(rig.data.edit_bones) if small(b.name) and b.name!='Root']; bpy.ops.object.mode_set(mode='OBJECT')
    for ob in(rig,J):
        for kx in list(ob.keys()):
            if not kx.startswith('_'): del ob[kx]
    raw=TMP+'/%s_raw.glb'%name; export(raw,[rig,J],draco=False,anim=False,export_skins=True,export_vertex_color='NONE',export_morph=False)
    import subprocess; subprocess.run(['python',HERE+'/light.py',raw,OUT+name+'.glb'],check=True); subprocess.run(['python','-c',"from PIL import Image; import sys; im=Image.open(sys.argv[1]); im.save(sys.argv[2],quality=80,alpha_quality=55,method=6)",TMP+'/%s.png'%name,OUT+name+'.webp'],check=True)
    print('LEFT','x'); print('PERSON',name,'tris',tris(J),'verts',len(me.vertices),'KB',os.path.getsize(OUT+name+'.glb')//1024,os.path.getsize(OUT+name+'.webp')//1024)
for n in only: build(n)
