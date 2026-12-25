# The Defender: people, step 1 of 2 (Blender). One body from CC0 MakeHuman parts through MPFB: skin, eyes, teeth, hair, clothes, our own robe, uniforms, glasses and beards,
# the shape of the face for every expression, and an atlas layout. Pictures are painted afterwards by skin.py, so colours can change without Blender.
#   blender -b --python geo.py -- judge,pell        ->  out/<id>.npz + out/<id>.json
import sys,os,math,json,time; sys.dont_write_bytecode=True; HERE=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); MALL=HERE+'/../../the-mall/build'; sys.path[:0]=[MALL,HERE]
import bpy,bmesh,numpy as np; from mathutils import Vector,Matrix; from mathutils.bvhtree import BVHTree; from mathutils.kdtree import KDTree; from rk import K
from cast import CAST,hx
PACK='C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/'; OUT=HERE+'/out/'
BONES=['pelvis','spine_01','spine_02','spine_03','neck_01','head']+[b+s for s in('_l','_r') for b in('clavicle','upperarm','lowerarm','hand')]+[b+s for s in('_l','_r') for b in('thigh','calf','foot')]; BI={b:i for i,b in enumerate(BONES)}; FING=('index','middle','ring','pinky','thumb')
def home(n): return 'hand'+n[-2:] if n.split('_')[0] in FING else 'foot'+n[-2:] if n.startswith('ball') else 'pelvis' if n=='Root' else n
UNIT=dict(open={'mouth-open':.66},wide={'mouth-retraction':.85,'mouth-part-later':.10},purse={'mouth-pursing':.95,'mouth-protusion':.22},press={'mouth-compression':.55},smile={'mouth-corner-puller':.85,'eye-left-slit':.22,'eye-right-slit':.22},frown={'mouth-depression':.85,'eyebrows-left-inner-up':.25,'eyebrows-right-inner-up':.25},blink={'eye-left-closure':1.,'eye-right-closure':1.},browUp={'eyebrows-left-inner-up':1.5,'eyebrows-right-inner-up':1.5,'eyebrows-left-extern-up':1.4,'eyebrows-right-extern-up':1.4,'eye-left-opened-up':.25,'eye-right-opened-up':.25},browDown={'eyebrows-left-down':1.35,'eyebrows-right-down':1.35,'eye-left-slit':.25,'eye-right-slit':.25})
MORPH=['open','wide','purse','press','bite','smile','frown','blink','browUp','browDown','flat_l','flat_r','point_r']
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); nrm=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
class Part:
    """points V, triangles F, a picture place per corner UV, bone weights W, moving-face deltas M; cls = atlas group of each triangle, src = which picture; ex = extra per-point numbers"""
    def __init__(s,name,V,F,UV,W,src,cls,mat,M=None): s.name,s.V,s.F,s.UV,s.W,s.src,s.mat=name,np.asarray(V,float),np.asarray(F,int).reshape(-1,3),np.asarray(UV,float).reshape(-1,3,2),np.asarray(W,float),src,mat; s.M=M or {}; s.cls=np.array([cls]*len(s.F),object) if isinstance(cls,str) else np.asarray(cls,object)
    def cut(s,keep):
        keep=np.asarray(keep); F=s.F[keep]; u,ix=np.unique(F,return_inverse=True); q=Part(s.name,s.V[u],ix.reshape(-1,3),s.UV[keep],s.W[u],s.src,s.cls[keep],s.mat,{k:v[u] for k,v in s.M.items()}); q.old=u; [setattr(q,a,getattr(s,a)) for a in('col','hard') if hasattr(s,a)]; return q
    def finer(s):
        """every triangle cut in four"""
        F=s.F; E_=np.sort(np.r_[F[:,:2],F[:,1:],F[:,[2,0]]],1); u,inv=np.unique(E_,axis=0,return_inverse=True); inv=inv.reshape(-1); n,m=len(s.V),len(F); mid=lambda A:np.concatenate([A,(A[u[:,0]]+A[u[:,1]])/2]); a,b,c=(inv[:m]+n,inv[m:2*m]+n,inv[2*m:]+n); F2=np.concatenate([np.stack(t,1) for t in((F[:,0],a,c),(a,F[:,1],b),(c,b,F[:,2]),(a,b,c))]); U=s.UV; ab,bc,ca=(U[:,0]+U[:,1])/2,(U[:,1]+U[:,2])/2,(U[:,2]+U[:,0])/2; U2=np.concatenate([np.stack(t,1) for t in((U[:,0],ab,ca),(ab,U[:,1],bc),(ca,bc,U[:,2]),(ab,bc,ca))]); q=Part(s.name,mid(s.V),F2,U2,mid(s.W),s.src,np.concatenate([s.cls]*4),s.mat,{k:mid(v) for k,v in s.M.items()}); q.mid=mid; return q
def normals(V,F):
    N=np.zeros_like(V); f=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); [np.add.at(N,F[:,i],f) for i in range(3)]; return nrm(N)
def bvh(V,F): return BVHTree.FromPolygons(V.tolist(),F.tolist())
def bary(p,a,b,c):
    u,v,w=b-a,c-a,p-a; d00,d01,d11,d20,d21=u@u,u@v,v@v,w@u,w@v; d=d00*d11-d01*d01
    if abs(d)<1e-16: return np.array([1.,0,0])
    y=(d11*d20-d01*d21)/d; z=(d00*d21-d01*d20)/d; q=np.clip([1-y-z,y,z],0,1); return q/q.sum()
def evald(o,uv=True):
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); m=e.to_mesh(preserve_all_data_layers=True,depsgraph=dg); W=np.array(o.matrix_world); a=np.empty(len(m.vertices)*3,'f4'); m.vertices.foreach_get('co',a); V=a.reshape(-1,3)@W[:3,:3].T+W[:3,3]
    if not uv: e.to_mesh_clear(); return V
    m.calc_loop_triangles(); n=len(m.loop_triangles); F=np.empty(n*3,'i4'); m.loop_triangles.foreach_get('vertices',F); L=np.empty(n*3,'i4'); m.loop_triangles.foreach_get('loops',L); u=np.empty(len(m.loops)*2,'f4'); m.uv_layers[0].data.foreach_get('uv',u); UV=u.reshape(-1,2)[L].reshape(-1,3,2)
    gn={g.index:g.name for g in o.vertex_groups}; B=np.zeros((len(V),len(BONES))); G={k:np.zeros(len(V)) for k in('lips','ears','scalp')}
    for v in m.vertices:
        for g in v.groups:
            n_=gn.get(g.group,''); h=home(n_) if n_ else ''
            if h in BI: B[v.index,BI[h]]+=g.weight
            elif n_ in G: G[n_][v.index]=g.weight
    e.to_mesh_clear(); s=B.sum(1); B[s==0,0]=1; return V,F.reshape(-1,3),UV,B/np.maximum(B.sum(1,keepdims=True),1e-9),G
def decimate(p,aim,keep=None,hold=None):
    """fewer triangles; points whose keep is 0 stay exactly where they are. Bones and face deltas are read off the full shape afterwards"""
    if len(p.F)<=aim: return p
    if hold is not None:          # thinned out with the mouth held open and closed again after: lips that touch must not swap points
        p0=p; p=Part(p0.name,p0.V+hold,p0.F,p0.UV,p0.W,p0.src,p0.cls,p0.mat,{**p0.M,'_h':hold}); [setattr(p,a,getattr(p0,a)) for a in('col','hard') if hasattr(p0,a)]
    me=bpy.data.meshes.new('d'); me.from_pydata(p.V.tolist(),[],p.F.tolist()); uv=me.uv_layers.new(name='u'); uv.data.foreach_set('uv',p.UV.reshape(-1).astype('f4')); cl=sorted(set(p.cls)); [me.materials.append(bpy.data.materials.new('m')) for _ in cl]; me.polygons.foreach_set('material_index',[cl.index(c) for c in p.cls]); o=bpy.data.objects.new('d',me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active=o; m=o.modifiers.new('d','DECIMATE'); lo=0.
    if keep is not None:
        g=o.vertex_groups.new(name='k'); [g.add([int(i)],float(keep[i]),'REPLACE') for i in range(len(keep))]; m.vertex_group='k'; m.vertex_group_factor=1.; fix=(keep[p.F]<=0).all(1).sum(); assert fix<aim,('too many kept',fix,aim)
    r=aim/len(p.F)
    for _ in range(4):
        m.ratio=r; dg=bpy.context.evaluated_depsgraph_get(); dg.update(); e=o.evaluated_get(dg); t=e.to_mesh(); t.calc_loop_triangles(); n=len(t.loop_triangles)
        if n<=aim*1.04 or r<.02: break
        e.to_mesh_clear(); r*=aim/n*.98
    V=np.array([v.co for v in t.vertices]); F=np.array([q.vertices for q in t.loop_triangles]); L=np.array([q.loops for q in t.loop_triangles]); mi=np.array([t.polygons[q.polygon_index].material_index for q in t.loop_triangles]); u=np.empty(len(t.loops)*2,'f4'); t.uv_layers[0].data.foreach_get('uv',u); UV=u.reshape(-1,2)[L]; e.to_mesh_clear(); bpy.data.objects.remove(o)
    kd=KDTree(len(p.V)); [kd.insert(v,i) for i,v in enumerate(p.V)]; kd.balance(); tr=bvh(p.V,p.F); W=np.zeros((len(V),p.W.shape[1])); M={k:np.zeros((len(V),3)) for k in p.M}; ex=np.zeros(len(V),int)
    for i,v in enumerate(V):
        _,j,d=kd.find(v); ex[i]=j
        if d<2e-5: W[i]=p.W[j]; [M[k].__setitem__(i,p.M[k][j]) for k in M]
        else:
            h,_,f,_=tr.find_nearest(v); t_=p.F[f]; b=bary(np.array(h),*p.V[t_]); W[i]=b@p.W[t_]; [M[k].__setitem__(i,b@p.M[k][t_]) for k in M]
    if hold is not None: V=V-M.pop('_h')
    q=Part(p.name,V,F,UV,W,p.src,np.array([cl[i] for i in mi],object),p.mat,M); q.near=ex; [setattr(q,a,getattr(p,a)) for a in('col','hard') if hasattr(p,a)]; return q
# =====================================================================================================================================================================
def build(name):
    T0=time.time(); sp=CAST[name]; big=sp.get('big',True); G=sp.get('gear',[]); Fm=not sp['g']; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); view=bpy.context.view_layer
    from bl_ext.user_default.mpfb.services.humanservice import HumanService as H; from bl_ext.user_default.mpfb.services.targetservice import TargetService as TS; from bl_ext.user_default.mpfb.services.clothesservice import ClothesService as CS; import bl_ext.user_default.mpfb as mp; TD=os.path.dirname(mp.__file__)+'/data/targets/'
    md=TS.get_default_macro_info_dict(); md.update(gender=float(sp['g']),age=sp['age'],muscle=sp['mus'],weight=sp['wt'],height=sp['h'],proportions=sp.get('prop',.5),cupsize=sp.get('cup',.45),firmness=.45); r=sp.get('race',(.03,.03)); md['race']=dict(asian=r[1],african=r[0],caucasian=1-r[0]-r[1])
    body=H.create_human(scale=.1,macro_detail_dict=md); tg={'eyes/l-eye-height2-decr':.18,'eyes/l-eye-height1-decr':.10,'eyebrows/eyebrows-trans-up':.28,'mouth/mouth-angles-up':.22}; tg.update(sp['face'])
    for t,w in list(tg.items()):
        if '/l-' in t: tg[t.replace('/l-','/r-')]=w*sp.get('skew',.88)
    for t,w in tg.items():
        f=TD+t+'.target.gz'
        if os.path.exists(f): TS.load_target(body,f,weight=w,name=t.split('/')[-1])
        else: print('NO FACE SHAPE',t)
    rig=H.add_builtin_rig(body,'game_engine'); add=lambda kind,n,t,sub=None:H.add_mhclo_asset(PACK+'%s/%s/%s.mhclo'%(kind,sub or n,n),body,asset_type=t,subdiv_levels=0,material_type='GAMEENGINE'); hair=sp['hair']
    O=dict(eyes=add('eyes','high-poly','Eyes'),teeth=add('teeth',sp.get('teeth','teeth_base'),'Teeth'),tongue=add('tongue','tongue01','Tongue'),brow=add('eyebrows',sp['brow'],'Eyebrows'),lash=add('eyelashes','eyelashes01' if sp['g'] else 'eyelashes02','Eyelashes'),cloth=add('clothes',sp['top'],'Clothes'),shoe=add('clothes',sp['shoe'],'Clothes'))
    if hair.get('mh'): O['hair']=add('hair',hair['mh'],'Hair')
    for o in O.values():
        for m in list(o.modifiers):
            if m.type=='SUBSURF': o.modifiers.remove(m)
    if sp.get('short') or 'skirt' in G:          # bare arms or shins: the clothes' own 'leave this skin out' lists go, our look-through test decides
        for m in list(body.modifiers):
            if m.type=='MASK' and 'elete' in (m.vertex_group or m.name): body.modifiers.remove(m)
        print('MASKS left',[(m.name,m.vertex_group) for m in body.modifiers if m.type=='MASK'])
    view.update(); RW=rig.matrix_world.copy(); hd=lambda b:np.array(<email>[b].head_local); JP=np.array([hd(b) for b in BONES])
    # ---- every shape of the face
    alls=dict(skin=body,teeth=O['teeth'],tongue=O['tongue']); base={n:evald(o) for n,o in alls.items()}; kb=lambda n:body.data.shape_keys.key_blocks[n]
    def with_(us):
        ks=[]
        for t,w in us.items(): TS.load_target(body,TD+'expression/units/caucasian/%s.target.gz'%t,weight=w,name='x_'+t); ks.append('x_'+t)
        for k_,w in zip(ks,us.values()): kb(k_).value=w
        view.update(); R={'skin':evald(body,False)}
        if 'mouth-open' in us:
            for n in('teeth','tongue'): CS.fit_clothes_to_human(O[n],body,set_parent=False); view.update(); R[n]=evald(O[n],False)
        for k_ in ks: body.shape_key_remove(kb(k_))
        for k_ in list(body.data.shape_keys.key_blocks):
            if k_.name.startswith('temporary_fitting'): body.shape_key_remove(k_)
        return R
    M={u:with_(t) for u,t in UNIT.items()}
    for n in('teeth','tongue'): CS.fit_clothes_to_human(O[n],body,set_parent=False)
    # ---- hands: loosely curled at rest, flat for an oath or a table, one finger out for pointing
    def fing(side,deg,only=None):
        for b in rig.pose.bones:
            if b.name.split('_')[0] in FING and b.name.endswith('_'+side): b.matrix_basis=Matrix.Identity(4)
        view.update(); wp=lambda n:(<email>[n].matrix); ax=(wp('pinky_01_'+side).translation-wp('index_01_'+side).translation).normalized(); dr_=lambda f:(wp(f+'_02_'+side).translation-wp(f+'_01_'+side).translation).normalized(); mdl=dr_('middle'); pn=ax.cross(mdl).normalized()
        for f in('index','ring','pinky','thumb'):          # fingers lie closer together than in the model's star-shaped hand
            d_=dr_(f); d_=(d_-pn*d_.dot(pn)).normalized(); an=math.atan2(d_.cross(mdl).dot(pn),d_.dot(mdl))*(.30 if f=='thumb' else .70); pb=rig.pose.bones['%s_01_%s'%(f,side)]; Mx=<email>; T=Matrix.Translation(Mx.translation); pb.matrix=RW.inverted()@(<email>(an,4,pn)@T.inverted()@Mx); view.update()
        for f in FING:
            for k in(1,2,3):
                d=deg.get(f,deg['*']) if isinstance(deg,dict) else deg; d=(d*.30 if f=='thumb' and not isinstance(deg,dict) else d)*(.8 if k==1 else 1.05)
                pb=rig.pose.bones['%s_0%d_%s'%(f,k,side)]; view.update(); Mx=<email>; T=Matrix.Translation(Mx.translation); pb.matrix=RW.inverted()@(<email>(math.radians(d*(1 if side=='l' else -1)),4,ax*(1 if side=='l' else 1))@T.inverted()@Mx); view.update()
    rest=dict(index=17,middle=23,ring=27,pinky=30,thumb=8); rest['*']=22; [fing(s,rest) for s in 'lr']; hb=evald(body,False); HM={}
    for k,s,d in(('flat_l','l',{'*':3,'thumb':2}),('flat_r','r',{'*':3,'thumb':2}),('point_r','r',{'*':74,'index':3,'thumb':34})): fing(s,d); HM[k]=evald(body,False)-hb; fing(s,rest)
    for b in rig.pose.bones: b.matrix_basis=Matrix.Identity(4)
    view.update(); Vb,F,UV,W,Gr=base['skin']; isH=W[:,[BI['hand_l'],BI['hand_r']]].sum(1); print('HAND moved %.3f'%np.abs(hb-Vb).max()); D={u:m['skin']-Vb for u,m in M.items()}; D.update(HM); V=hb; hand=isH>.5
    skin=Part('skin',V,F,UV,W,'skin','face','skin',D); skin.G=Gr; dom=W.argmax(1); head=dom==BI['head']
    # ---- eyes: only the ball with the coloured part; the clear shell in front goes
    Ve,Fe,Ue,_,_=evald(O['eyes']); mu=Ue.mean(1); shell=(mu[:,0]>.865)&(mu[:,1]<.135); eyes=Part('eyes',Ve,Fe,Ue,np.eye(len(BONES))[[BI['head']]*len(Ve)],'eyes','eyes','eye').cut(~shell); Le,Re=eyes.V[eyes.V[:,0]>0],eyes.V[eyes.V[:,0]<0]; EL,ER=(Le.min(0)+Le.max(0))/2,(Re.min(0)+Re.max(0))/2; er=float((Le.max(0)-Le.min(0))[2]/2); ez=(EL[2]+ER[2])/2; ey=min(Le[:,1].min(),Re[:,1].min()); hx0=(EL[0]+ER[0])/2
    c_=np.where(eyes.V[:,0]>0,1,0)[:,None]*EL+np.where(eyes.V[:,0]>0,0,1)[:,None]*ER; keep=((eyes.V-c_)[eyes.F][:,:,1].mean(1)<er*.30); eyes=eyes.cut(keep)
    hv=V[head]; top=hv[:,2].max(); back=hv[np.abs(hv[:,0])<.03][:,1].max(); Hh=top-ez; C=np.array([hx0,ey+(back-ey)*.52,ez+Hh*.34]); up=hv[hv[:,2]>top-.09]; hxx,hy=(up[:,0].min()+up[:,0].max())/2,(up[:,1].min()+up[:,1].max())/2; rx,ry=(up[:,0].max()-up[:,0].min())/2,(up[:,1].max()-up[:,1].min())/2
    # ---- lips: closed they really touch, and the lower one can go up to the teeth
    op=D['open'][:,2]; lip=Gr['lips']>.3; mid=np.abs(V[:,0]-hx0)<.004; low=op<-.006; upz=V[lip&mid&~low&(V[:,1]<ey+.012)]; loz=V[lip&mid&low&(V[:,1]<ey+.02)]; yl=float((upz[:,2].min()+loz[:,2].max())/2) if len(upz) and len(loz) else ez-.066; print('LIPS line %.4f under the eyes, gap %.2f mm'%(ez-yl,1000*(upz[:,2].min()-loz[:,2].max()) if len(upz) else 0))
    fr=(V[:,1]<ey+.030)&head; wl=np.exp(-((V[:,2]-yl)/.0062)**2)*ss(.030,.020,np.abs(V[:,0]-hx0))*fr; seal=wl*np.where(low,.0009,-.0005); V[:,2]+=seal; skin.V[:,2]+=seal*(skin.V is not V); D['press'][:,2]+=wl*np.where(low,.0008,-.0005); wb=np.clip(-op/.020,0,1)*np.exp(-((V[:,2]-yl+.004)/.0075)**2)*np.exp(-((V[:,0]-hx0)/.021)**2)*fr; D['bite']=np.zeros_like(V); D['bite'][:,2]=.0024*wb; D['bite'][:,1]=.0060*wb; wu=np.exp(-((V[:,2]-yl-.004)/.006)**2)*np.exp(-((V[:,0]-hx0)/.020)**2)*fr*(~low); D['bite'][:,2]+=.0032*wu
    mu0=UV.mean(1); in0=((mu0[:,0]<.17)&(mu0[:,1]>.52)&(mu0[:,1]<.66))|((mu0[:,0]>.74)&(mu0[:,0]<.95)&(mu0[:,1]<.15)); deep=np.zeros(len(V),bool); deep[np.unique(F[in0])]=True; deep[np.unique(F[~in0])]=False; deep&=head&(V[:,2]<ez-.02); mc_=np.array([hx0,ey+.040,yl]); far_=ss(.004,.016,np.linalg.norm(V-V[lip].mean(0),axis=1)); pull=(mc_-V)*np.array([.34,.20,.42])*(deep*np.maximum(far_,.35))[:,None]; D['purse']=np.where(deep[:,None],D['purse']*.6+pull,D['purse']); print('CHEEK inside points',deep.sum())
    # ---- which skin shows: head, hands, and what the clothes leave open
    Vc,Fc,Uc,Wc,_=evald(O['cloth']); cdom=Wc.argmax(1); arms=np.array([BONES[b].startswith(('upperarm','lowerarm','hand')) for b in cdom]); nz=JP[BI['neck_01']][2]; wz=JP[BI['pelvis']][2]; kz=JP[BI['calf_l']][2]
    if sp.get('sleeve'):          # sleeves drawn up a little, so the wrist shows
        for s_ in 'lr': a_,b_=JP[BI['lowerarm_'+s_]],JP[BI['hand_'+s_]]; m_=((Vc[:,0]>0)==(a_[0]>0))&arms; l_=np.linalg.norm(b_-a_); u__=(b_-a_)/l_; t_=((Vc-a_)@u__)/l_; Vc=Vc-u__*(sp['sleeve']*ss(.35,1.,t_)*m_)[:,None]
    puff=sp.get('puff',0.)
    if puff: Vc=Vc+normals(Vc,Fc)*puff*ss(nz+.02,nz-.05,Vc[:,2])[:,None]
    if sp.get('short'):
        cut_=sp['short']; hs=np.full(len(Vc),-1.); ux=np.zeros((len(Vc),3)); lg=np.zeros(len(Vc))
        for s_ in 'lr':
            a_=JP[BI['upperarm_'+s_]]; b_=JP[BI['lowerarm_'+s_]]; m_=((Vc[:,0]>0)==(a_[0]>0))&arms; l_=np.linalg.norm(b_-a_); u__=(b_-a_)/l_; far=(Vc-JP[BI['lowerarm_'+s_]])@u__>0; hs[m_]=((Vc[m_]-a_)@u__)/l_; ux[m_]=u__; lg[m_]=l_
        kp=(hs[Fc]<cut_).any(1); Fc,Uc=Fc[kp],Uc[kp]; us_=np.unique(Fc); mv=np.zeros(len(Vc),bool); mv[us_]=True; mv&=hs>cut_-.10; Vc=Vc-ux*((hs-cut_)*lg*(mv&(hs>cut_)))[:,None]
        ax_=np.zeros((len(Vc),3)); 
        for s_ in 'lr': a_=JP[BI['upperarm_'+s_]]; m_=mv&((Vc[:,0]>0)==(a_[0]>0)); ax_[m_]=a_+ux[m_]*(((Vc[m_]-a_)*ux[m_]).sum(1))[:,None]
        Vc=np.where(mv[:,None],ax_+(Vc-ax_)*1.05,Vc); re_=np.full(len(Vc),-1); re_[us_]=np.arange(len(us_)); Vc,Wc,Fc=Vc[us_],Wc[us_],re_[Fc]; cdom=Wc.argmax(1); arms=np.array([BONES[b].startswith(('upperarm','lowerarm','hand')) for b in cdom]); print('SHORT sleeves',len(Fc))
    ctree=bvh(Vc,Fc); N=normals(V,F); vis=np.ones(len(V),bool)
    for i in np.where(~hand&(V[:,2]<nz+.06))[0]:
        h=ctree.ray_cast(Vector(V[i]+N[i]*.0004),Vector(N[i]),.06); g=ctree.find_nearest(Vector(V[i]))
        if h[0] is not None or (g[3] is not None and g[3]<.004 and (np.array(g[0])-V[i])@N[i]>-.004): vis[i]=False
    for k_ in range(2):          # two rings more than what is seen
        q=vis.copy(); fv=vis[F].any(1); q[F[fv]]=True; vis=q if k_==0 else q
    legs=np.isin(dom,[BI[b] for b in BONES if b.startswith(('thigh','calf','foot','pelvis'))]); vis&=~legs|('skirt' in G); tor=np.isin(dom,[BI[b] for b in BONES if b.startswith(('spine','clavicle')) or (b.startswith(('upperarm','lowerarm')) and not sp.get('short'))]); vis&=~(tor&(V[:,2]<nz-(.115 if not sp.get('short') else .15))&(sp.get('short') is not None or 'skirt' in G)); vis&=~(((('tie' in G)&('cardigan' in G))|('workjacket' in G))&tor&(V[:,2]<nz-(.004 if 'tie' in G else .022))); skin.V=V-N*(.0035*(~vis|((~head)&(~hand)&(V[:,2]<nz-.03))))[:,None]; ks=vis[F].any(1)
    cls=np.full(len(F),'rest',object); ce=V[F].mean(1); fh=head[F].all(1); fhand=hand[F].any(1); front=fh&(ce[:,1]<hy+.012)&(ce[:,2]>ez-.135)&(ce[:,2]<ez+Hh*.62); cls[fh]='scalp'; cls[front]='face'; cls[fhand]='hand'; cls[~fh&~fhand]='neck'; skin.cls=cls
    # the picture's places for the inside of the mouth
    mu=UV.mean(1); inside=((mu[:,0]<.17)&(mu[:,1]>.52)&(mu[:,1]<.66))|((mu[:,0]>.74)&(mu[:,0]<.95)&(mu[:,1]<.15)); skin.inside=inside; skin.cls[inside&fh]='mouth'
    # ---- a map of where every bit of head skin lies, for painting: u .60-.97, v .10-.90 at 2048
    X0,X1,Y0,Y1=1228,1988,184,1864; pw,ph=X1-X0,Y1-Y0; VA=np.c_[V,Gr['lips'],Gr['ears'],isH*0]; P=np.zeros((ph,pw,6),'f4'); hm=np.zeros((ph,pw),bool); Fh=np.where(head[F].any(1)&~inside)[0]; uvp=UV*2048-np.array([X0,Y0])
    for f in Fh:
        t=uvp[f]; lo=np.floor(t.min(0)).astype(int)-1; hi=np.ceil(t.max(0)).astype(int)+2; lo=np.maximum(lo,0); hi=np.minimum(hi,[pw,ph])
        if (hi<=lo).any() or (hi-lo).max()>300: continue
        gx,gy=np.meshgrid(np.arange(lo[0],hi[0])+.5,np.arange(lo[1],hi[1])+.5); a,b,c=t; d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(d)<1e-9: continue
        y=((gx-a[0])*(c[1]-a[1])-(c[0]-a[0])*(gy-a[1]))/d; z=((b[0]-a[0])*(gy-a[1])-(gx-a[0])*(b[1]-a[1]))/d; x=1-y-z; ok=(x>-.12)&(y>-.12)&(z>-.12)&~(hm[lo[1]:hi[1],lo[0]:hi[0]]&((x<0)|(y<0)|(z<0)))
        q=x[...,None]*VA[F[f,0]]+y[...,None]*VA[F[f,1]]+z[...,None]*VA[F[f,2]]; P[lo[1]:hi[1],lo[0]:hi[0]][ok]=q[ok]; hm[lo[1]:hi[1],lo[0]:hi[0]]|=ok
    maps=dict(P=P[::2,::2,:3].astype('f4'),ok=hm[::2,::2],lips=P[::2,::2,3],ears=P[::2,::2,4])
    def pic(path):
        im=bpy.data.images.load(path,check_existing=True); a=np.empty(im.size[0]*im.size[1]*4,'f4'); im.pixels.foreach_get(a); return a.reshape(im.size[1],im.size[0],4)
    def pick(tr,Fx,Ux,Vx,A,h): f=h[2]; b=bary(np.array(h[0]),*Vx[Fx[f]]); u=b@Ux[f]; n=A.shape; return A[int(min(n[0]-1,max(0,u[1]*n[0]))),int(min(n[1]-1,max(0,u[0]*n[1])))]
    Pm,ok=maps['P'],maps['ok']; Vw,Fw,Uw,_,_=evald(O['brow']); bt=bvh(Vw,Fw); Ab=pic([PACK+'eyebrows/%s/%s'%(sp['brow'],x) for x in os.listdir(PACK+'eyebrows/'+sp['brow']) if x.endswith('.png')][0]); B=np.zeros(ok.shape,'f4'); lo,hi=Vw.min(0)-.003,Vw.max(0)+.003
    for j,i in zip(*np.where(ok&(Pm>lo).all(2)&(Pm<hi).all(2)&(Pm[...,1]<ey+.05))):
        h=bt.find_nearest(Vector(Pm[j,i]))
        if h[3]<.0075: B[j,i]=pick(bt,Fw,Uw,Vw,Ab,h)[3]*(1-max(0,h[3]-.004)/.0035)
    maps['brow']=B; Vl,Fl,Ul,_,_=evald(O['lash']); st=bvh(V,F[fh]); dl=np.array([st.find_nearest(Vector(p))[3] for p in Vl]); root=Vl[dl<.0012]; L1,L2=np.zeros(ok.shape,'f4'),np.zeros(ok.shape,'f4')
    if len(root):
        ku,kl=KDTree(len(root)),KDTree(len(root)); lid=np.where(root[:,0]>hx0,EL[2],ER[2]); [(ku if p[2]>z-.0008 else kl).insert(p,i) for i,(p,z) in enumerate(zip(root,lid))]; ku.balance(); kl.balance(); near=ok&(np.abs(Pm[...,2]-ez)<.022)&(Pm[...,1]<ey+.03)
        for j,i in zip(*np.where(near)):
            a,b=ku.find(Pm[j,i])[2],kl.find(Pm[j,i])[2]; L1[j,i]=math.exp(-((a or 1)/.0011)**2); L2[j,i]=math.exp(-((b or 1)/.0009)**2)
    maps['lash1'],maps['lash2']=L1,L2; parts=[]
    # ---- hair
    n_s=normals(V,F)
    def crop(what,layers,want):
        """hair made from the scalp itself: layers of skin lifted off the head, painted with strands"""
        g=Part('hair',V,F,UV,W,what,what,'hair',D); f=want[F].max(1)>0; f&=fh; q=g.cut(f); q.want=want[q.old]; vs=nrm(n_s[q.old]+.0); out=[]
        if len(q.F)<1500: z=q.finer(); z.want=z.mid(q.want); vs=nrm(z.mid(vs)); q=z
        for a in layers: r=Part('hair',q.V+vs*a(q.V,q.want)[:,None],q.F,q.UV,q.W,what,what,'hair',q.M); out.append(r)
        return out
    azi=lambda p:np.degrees(np.arctan2(np.abs(p[...,0]-C[0]),-(p[...,1]-C[1]))); hgt=lambda p:(p[...,2]-ez)/Hh
    if hair.get('mh'):
        Vh,Fh_,Uh,_,_=evald(O['hair']); 
        if hair.get('shape'): Vh=hair['shape'](Vh,dict(C=C,ez=ez,ey=ey,top=top,H=Hh,hx=hxx,hy=hy,nz=nz,np=np,ss=ss))
        if hair.get('bob') is not None:          # long hair cut to a length, ends turned in a little
            zb=ez-hair['bob']; Vh=Vh.copy(); up_=Vh[:,2]>=zb; kp=up_[Fh_].any(1); Fh_,Uh=Fh_[kp],Uh[kp].copy(); acc=np.zeros((len(Vh),4)); ua=np.zeros((len(Fh_),3,3))
            for q_ in range(3):
                for r_ in range(3):
                    lo_,hi_=Fh_[:,q_],Fh_[:,r_]; m=(~up_[lo_])&up_[hi_]; t=((zb-Vh[lo_,2])/np.maximum(Vh[hi_,2]-Vh[lo_,2],1e-6))[:,None]; p_=Vh[lo_]+(Vh[hi_]-Vh[lo_])*t; np.add.at(acc,lo_[m],np.c_[p_,np.ones(len(p_))][m]); uu=Uh[:,q_]+(Uh[:,r_]-Uh[:,q_])*t; ua[m,q_]+=np.c_[uu,np.ones(len(uu))][m]
            m=acc[:,3]>0; Vh[m]=acc[m,:3]/acc[m,3:]; m=ua[...,2]>0; Uh[m]=ua[m][:,:2]/ua[m][:,2:]; us_=np.unique(Fh_); re_=np.zeros(len(Vh),int); re_[us_]=np.arange(len(us_)); Vh,Fh_=Vh[us_],re_[Fh_]
            t=np.clip((ez-.02-Vh[:,2])/max(ez-.02-zb,.01),0,1); cen=np.array([hx0,hy+.012]); d_=Vh[:,:2]-cen; r_=np.linalg.norm(d_,axis=1); back_=np.clip(d_[:,1]/.09,0,1); lim_=.105+.012*(1-t) if hair['bob']<.17 else 9.; r2=np.where(r_>lim_,lim_+(r_-lim_)*.25,r_); r2=r2*(1+.05*np.sin(np.pi*np.clip(t*1.1,0,1))-hair.get('curl_in',.10 if hair['bob']<.17 else .02)*ss(.60,1.,t)*(.4+.6*back_)); Vh[:,:2]=cen+d_*np.where(t>0,r2/np.maximum(r_,1e-6),1)[:,None]; print('BOB cut',len(Fh_),'reach %.3f'%r2.max())
        if hair.get('tail'):          # gathered low at one side, over the front of the shoulder
            import tail; sb_=bvh(V,F[~(isH[F]>.1).any(1)])
            def ray_(o,d,far): q_=[h_[3] for h_ in(sb_.ray_cast(Vector(o),Vector(d),far),ctree.ray_cast(Vector(o),Vector(d),far)) if h_[0] is not None]; return min(q_) if q_ else None
            Vh=tail.sidetail(Vh,dict(ez=ez,nz=nz,ny=float(JP[BI['neck_01']][1]),ray=ray_),hair['tail']); print('TAIL to',Vh[:,2].min()-nz)
        hp=Part('hair',Vh,Fh_,Uh,np.eye(len(BONES))[[BI['head']]*len(Vh)],'hair','hair','hair')
        if Vh[:,2].min()<nz+.02: t=ss(nz+.10,nz-.06,Vh[:,2])*.75; hp.W[:,BI['head']]=1-t; hp.W[:,BI['neck_01']]=t*.45; hp.W[:,BI['spine_03']]=t*.55
        if hair.get('tail'): a=ss(nz+.060,nz-.015,Vh[:,2]); b=ss(nz+.005,nz-.045,Vh[:,2]); hp.W[:]=0; hp.W[:,BI['head']]=1-a; hp.W[:,BI['neck_01']]=a*.4*(1-b); hp.W[:,BI['spine_03']]=a*(1-.4*(1-b))
        Ah=pic(next(PACK+'hair/%s/%s'%(hair['mh'],x) for x in os.listdir(PACK+'hair/'+hair['mh']) if x.endswith('diffuse.png'))); ht=bvh(Vh,Fh_); cov=np.zeros(ok.shape,'f4')
        Cv=np.array(C); tuck=0
        for i in np.where(head&~Gr['ears'].astype(bool)&(V[:,2]>ez+.012))[0]:          # no scalp through the hair
            d=skin.V[i]-Cv; l_=np.linalg.norm(d); d/=l_; h=ht.ray_cast(Vector(skin.V[i]+d*.05),Vector(-d),.11)
            if h[0] is None: continue
            r_=(np.array(h[0])-Cv)@d; near=ht.ray_cast(Vector(skin.V[i]-d*.03),Vector(d),.09); r_=min(r_,(np.array(near[0])-Cv)@d) if near[0] is not None else r_
            hi_=(V[i,2]-ez)/Hh>.50; gap_=.0075 if hi_ else .0035
            if l_>r_-gap_ and (hi_ or pick(ht,Fh_,Uh,Vh,Ah,h)[3]>.5): skin.V[i]=skin.V[i]-d*min(.022,l_-(r_-gap_)); tuck+=1
        print('SCALP tucked',tuck)
        for j,i in zip(*np.where(ok&(Pm[...,2]>ez-.10))):
            if (j+i)%2: continue
            p=Vector(Pm[j,i]); d=(p-Vector(C)).normalized(); a=0; q=p-d*.006
            for _ in range(3):
                h=ht.ray_cast(q,d,.07)
                if h[0] is None: break
                a=max(a,pick(ht,Fh_,Uh,Vh,Ah,h)[3]); q=h[0]+d*.0004
                if a>.6: break
            cov[j,i]=a
        cov[:,1:]=np.maximum(cov[:,1:],np.where((np.add.outer(np.arange(cov.shape[0]),np.arange(1,cov.shape[1]))%2)==1,cov[:,:-1],0)); maps['cover']=cov; parts.append(hp)
    line=np.array(hair.get('line',[(0,.60),(25,.56),(44,.46),(58,.42),(68,.08),(76,-.10),(82,.02),(90,.34),(104,.36),(116,.10),(128,-.26),(150,-.48),(180,-.54)]),float); edge=lambda p:hgt(p)-np.interp(azi(p),line[:,0],line[:,1]); topf=hair.get('below')          # bald on top: hair only below this height
    def E(p): e=edge(p); return e if topf is None else np.minimum(e,np.interp(azi(p),[q[0] for q in topf],[q[1] for q in topf])-hgt(p))
    maps['edge']=np.where(ok,E(Pm),-1).astype('f4'); ear=Gr['ears']>.3
    if hair.get('crop'):
        c=hair['crop']; me=maps['edge']; b_=np.zeros(ok.shape,bool); b_[:,1:]|=ok[:,1:]&ok[:,:-1]&((me[:,1:]>0)!=(me[:,:-1]>0)); b_[1:]|=ok[1:]&ok[:-1]&((me[1:]>0)!=(me[:-1]>0)); bp=Pm[b_]; kb=KDTree(len(bp)); [kb.insert(Vector(p),i) for i,p in enumerate(bp)]; kb.balance()          # real distance to the hairline, not height: a steep temple has a soft edge too
        eV=E(V); dV=np.array([kb.find(Vector(p))[2] if h_ else 1. for p,h_ in zip(V,head)])/Hh; want=np.where(ear|~head,-1,np.where(eV>0,dV,-dV)+.06); rng=np.random.default_rng(len(name)*7+3); fq=[(rng.normal(size=3)*c.get('lump',60),rng.uniform(0,6.28)) for _ in range(14)]; lum=lambda p:sum(np.sin(p@q+a) for q,a in fq)/14**.5
        vol=lambda p,w:np.interp(azi(p),[0,60,100,180],c['side'])*(1-ss(.25,.75,hgt(p)))+ss(.25,.75,hgt(p))*np.interp(azi(p),[0,60,180],c['top'])
        if c.get('part') is not None:
            px=hx0+c['part']; v0=vol; vol=lambda p,w:v0(p,w)*(1-.72*np.exp(-((p[...,0]-px)/.0060)**2)*ss(C[1]+.050,C[1]+.010,p[...,1])*ss(.45,.62,hgt(p)))*(1+.22*np.exp(-((p[...,0]-px+math.copysign(.030,c['part']))/.018)**2)*ss(C[1]+.03,C[1]-.02,p[...,1])*ss(.45,.62,hgt(p)))
        for a in c.get('layers',(.45,1.)): parts+=crop('crop',[lambda p,w,a=a:(vol(p,w)*a+c.get('rough',.001)*lum(p)*a)*ss(0,c.get('soft',.20),w-.05)+.0006+.0006*a],want)
    if sp.get('beard'):
        b=sp['beard']
        def bw(V,lips,ears):
            h_=V[...,2]-yl; x_=np.abs(V[...,0]-hx0); bk=np.clip((V[...,1]-ey-.022)/.065,0,1); topl=np.interp(x_,[0,.010,.024,.034,.050],[.0205,.0195,.0165,.0115,.0115])+bk*.050; m_=ss(topl+.0050,topl-.0070,h_)
            soul=1-.85*np.exp(-(x_/.016)**4)*np.exp(-((h_+.0085)/.0050)**2); line=1-np.exp(-(x_/.030)**6)*np.exp(-((h_)/.0052)**4); w_=m_*soul*line*(1-np.clip(lips*1.6,0,1))*(1-ears)*ss(ey+.100,ey+.086,V[...,1])*ss(-.082,-.066,h_)
            if not b.get('full',1): w_=w_*ss(.047,.029,x_)*ss(-.062,-.044,h_)          # moustache and chin only
            return w_
        w=bw(V,Gr['lips'],Gr['ears'])*head; w=np.where(w>.12,w,-1); maps['beard']=np.where(ok,bw(Pm,maps['lips'],maps['ears']),0).astype('f4')
        for a in(.5,1.): parts+=crop('beard',[lambda p,q,a=a:b['len']*a*ss(.12,.85,q)*(1+.35*ss(-.010,-.040,p[:,2]-yl))+.0004],w)
    # ---- teeth: a small strip read off the real ones, upper and lower
    Vt,Ft,Ut,_,_=base['teeth']; dt=M['open']['teeth']-Vt; lowt=dt[:,2]<-.004; At=pic(PACK+'teeth/%s/teeth.png'%sp.get('teeth','teeth_base')); nx=16 if big else 12; TW,TH_=160,44; TX=np.zeros((TH_*2,TW,3),'f4')
    for k_,sel in enumerate((~lowt,lowt)):
        ft=Ft[sel[Ft].all(1)]; tt=bvh(Vt,ft); vv=Vt[np.unique(ft)]; f_=vv[(np.abs(vv[:,0]-hx0)<.012)]; yf=f_[:,1].min(); z0,z1=(np.percentile(f_[f_[:,1]<yf+.006][:,2],1),np.percentile(f_[f_[:,1]<yf+.006][:,2],99)); z1=min(z1,z0+.013) if k_==0 else z1; z0=z0 if k_==0 else max(z0,z1-.015); ca=np.array([hx0,yf+.030]); rad_=np.radians(50)
        zoff=(yl-(.0022 if k_==0 else .0030))-(z0 if k_==0 else z1); print('ROW',k_,'edge %.1f mm from the lip line, moved %.1f'%(((z0 if k_==0 else z1)-yl)*1e3,zoff*1e3)); zoff=float(np.clip(zoff,-.006,.006))
        def hit(a,z):
            d=Vector((math.sin(a),-math.cos(a)*1.0,0)); o_=Vector((ca[0],ca[1],z))+d*.075; h=tt.ray_cast(o_,-d,.075); return h
        gz=[z0+.0002,z0+(z1-z0)*.4,z1]; Vs=[]; aa=(np.arange(nx+1)/nx*2-1)*rad_; fine_=np.linspace(-1,1,61)*rad_; R_=[]
        best=np.array([max([(np.array(h[0])[:2]-ca)@np.array([math.sin(a),-math.cos(a)]) for z in np.linspace(z0,z1,6) for h in[hit(a,z)] if h[0] is not None] or [0]) for a in fine_]); has=best>.012; md_=np.median(best[has]); q=np.where(has,best,np.nan)          # the even curve the teeth stand on, without falling into the gaps between them
        for i in range(len(q)): w_=best[max(0,i-3):i+4]; w_=w_[w_>.012]; q[i]=w_.max() if len(w_) else np.nan
        ok_=~np.isnan(q); q=np.interp(np.arange(len(q)),np.where(ok_)[0],q[ok_]); q=(q+q[::-1])/2
        for _ in range(4): q=np.r_[q[0],(q[:-2]+2*q[1:-1]+q[2:])/4,q[-1]]
        cv_=np.interp(aa,fine_,q); R_=[cv_-.0008-(.0030 if j==(2 if k_==0 else 0) else 0)-.0016*np.abs(aa/rad_)**6 for j in range(3)]
        for i in range(nx+1):
            for j,z in enumerate(gz): Vs.append(np.array([ca[0]+math.sin(aa[i])*R_[j][i],ca[1]-math.cos(aa[i])*R_[j][i],z]))
        Vs=np.array(Vs); Fs,Us=[],[]; m=len(gz)
        for i in range(nx):
            for j in range(m-1): a,b,c_,d_=i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1; Fs+=[(a,b,c_),(a,c_,d_)]
        Vs[:,2]+=zoff; vz=lambda i:((Vs[i][2]-zoff-z0)/(z1-z0)); us=lambda i:[(i//m)/nx,(k_+np.clip(vz(i),.01,.99))/2]; Us=[[us(i) for i in t] for t in Fs]; Fs=np.array(Fs); fn=np.cross(Vs[Fs[0][1]]-Vs[Fs[0][0]],Vs[Fs[0][2]]-Vs[Fs[0][0]]); 
        if fn@(Vs[Fs[0][0]]-np.r_[ca,z0])<0: Fs=Fs[:,::-1]; Us=[t[::-1] for t in Us]
        for y in range(TH_):
            for x in range(TW):
                h=hit((( x+.5)/TW*2-1)*rad_,z0+(z1-z0)*(y+.5)/TH_); TX[k_*TH_+y,x]=pick(tt,ft,Ut[sel[Ft].all(1)],Vt,At,h)[:3]*(1 if (np.array(h[0])[:2]-ca)@np.array([math.sin(((x+.5)/TW*2-1)*rad_),-math.cos(((x+.5)/TW*2-1)*rad_)])>.018 else .35) if h[0] is not None else (.03,.012,.012)
        A_=Vt[lowt]; B_=A_+dt[lowt]; ca_,cb_=A_.mean(0),B_.mean(0); u_,_,vt_=np.linalg.svd((A_-ca_).T@(B_-cb_)); R3=(<email>([1,1,np.sign(np.linalg.det(vt_.T@u_.T))])@u_.T); dl_=((Vs-ca_)@R3.T+cb_-Vs) if k_ else np.zeros_like(Vs); print('TEETH',k_,'mm wide %.0f high %.1f drop %.1f-%.1f'%(np.ptp(Vs[:,0])*1e3,(z1-z0)*1e3,-dl_[:,2].max()*1e3,-dl_[:,2].min()*1e3)); pu_=np.zeros_like(Vs); pu_[:,:2]=(ca-Vs[:,:2])*.13; parts.append(Part('teeth',Vs,Fs,Us,np.eye(len(BONES))[[BI['head']]*len(Vs)],'teeth','teeth','teeth',{'open':dl_,'purse':pu_}))
    maps['teeth']=TX; Vg,Fg,Ug,_,_=base['tongue']; tn=Part('tongue',Vg-np.array([0,-.002,.002]),Fg,Ug*0,np.eye(len(BONES))[[BI['head']]*len(Vg)],'flat','flat','tongue',{'open':M['open']['tongue']-Vg}); tn.col=(.30,.075,.070); parts.append(decimate(tn,90))
    # ---- clothes
    tz=np.zeros(len(Fc)); par=np.arange(len(Fc)); key={}          # panels of cloth, by how the picture is cut
    def find(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for f in range(len(Fc)):
        for c in range(3):
            k_=(Fc[f,c],round(Uc[f,c,0]*4096),round(Uc[f,c,1]*4096))
            if k_ in key: par[find(f)]=find(key[k_])
            else: key[k_]=f
    rt=np.array([find(f) for f in range(len(Fc))]); cc=Vc[Fc].mean(1); fa=np.linalg.norm(np.cross(Vc[Fc[:,1]]-Vc[Fc[:,0]],Vc[Fc[:,2]]-Vc[Fc[:,0]]),axis=1); ccl=np.full(len(Fc),'top',object)
    for r_ in np.unique(rt):
        m=rt==r_; z=(cc[m][:,2]*fa[m]).sum()/max(fa[m].sum(),1e-12); 
        if z<wz-.02 and not arms[Fc[m][:,0]].mean()>.5: ccl[m]='bottom'
    cloth=Part('cloth',Vc,Fc,Uc,Wc,'cloth',ccl,'cloth'); cloth.rt=rt; Cfull=cloth
    # helpers that read the cloth's surface
    armw=Wc[:,[BI[b] for b in BONES if b.startswith(('upperarm','lowerarm','hand'))]].sum(1); torso=~(armw[Fc]>.5).all(1); cyy=JP[BI['spine_02']][1]; bb=~(isH[F]>.1).any(1)&(V[F][:,:,2].mean(1)<nz+.03)&(W[:,[BI[b] for b in BONES if b.startswith(('spine','neck','clavicle'))]].sum(1)[F]>.5).all(1); bv=BVHTree.FromPolygons(np.r_[Vc,V].tolist(),np.r_[Fc[torso],F[bb]+len(Vc)].tolist()); allc=bvh(Vc,Fc)
    def front_(x,z,back=False): h=bv.ray_cast(Vector((x,1. if back else -1.,z)),Vector((0,-1 if back else 1,0))); return h[0].y if h[0] else None
    def around(a,z,cx=0.): d=Vector((math.sin(a),-math.cos(a),0)); o_=Vector((cx,cyy,z)); h=bv.ray_cast(o_+d*.7,-d); return (h[0]-o_).length if h[0] else None
    Zs=[(b,JP[BI[b]][2]) for b in('spine_03','spine_02','spine_01')]
    def hang(p,k=.62):
        w=np.zeros(len(BONES)); z=p[2]; s3,s2,s1=[q[1] for q in Zs]
        if z>s3: w[BI['spine_03']]=1
        elif z>s2: t=(z-s2)/(s3-s2); w[BI['spine_03']],w[BI['spine_02']]=t,1-t
        elif z>s1: t=(z-s1)/(s2-s1); w[BI['spine_02']],w[BI['spine_01']]=t,1-t
        elif z>wz: t=(z-wz)/(s1-wz); w[BI['spine_01']],w[BI['pelvis']]=t,1-t
        else: f=min(1,(wz-z)/.20)*k; s=.5+.5*max(-1,min(1,p[0]/.085)); w[BI['pelvis']],w[BI['thigh_l']],w[BI['thigh_r']]=1-f,f*s,f*(1-s)
        return w
    def sheet(rows,col,mat='cloth',close=False,W_=None,name_='extra',two=False):
        """a woven piece from rows of points; faces look away from the body's middle"""
        n=len(rows[0]); V_=np.array([p for r in rows for p in r],float); F_=[]
        for j in range(len(rows)-1):
            for i in range(n if close else n-1): a,b,c,d=j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i; F_+=[(a,b,c),(a,c,d)]
        F_=np.array(F_); fc=V_[F_].mean(1); fn=np.cross(V_[F_[:,1]]-V_[F_[:,0]],V_[F_[:,2]]-V_[F_[:,0]]); o_=fc-np.array([0,cyy,0]); o_[:,2]=0
        if W_ is None and (fn*o_).sum()<0: F_=F_[:,::-1]
        w=np.array([hang(p) for p in V_]) if W_ is None else W_; q=Part(name_,V_,F_,np.zeros((len(F_),3,2)),w,'flat','flat',mat); q.col=col; parts.append(q); return q
    def rigid(k,bone,mat='metal'):
        """small solid things on one bone, each face with its own colour"""
        if not k.f: return
        Vk,Fk,ck=[],[],[]; v=np.array(k.v)
        for f in k.f:
            for i in range(1,len(f[0])-1): Fk.append((f[0][0],f[0][i],f[0][i+1])); ck.append(f[2][:3])
        q=np.round(v*5e4).astype(np.int64); u,ix,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1); Fk=inv[np.array(Fk)]; ok_=(Fk[:,0]!=Fk[:,1])&(Fk[:,1]!=Fk[:,2])&(Fk[:,0]!=Fk[:,2]); Vk=v[ix]; w=np.eye(len(BONES))[[BI[bone]]*len(Vk)] if isinstance(bone,str) else np.array([bone(p) for p in Vk]); p=Part('gear',Vk,Fk[ok_],np.zeros((ok_.sum(),3,2)),w,'flat','flat',mat); p.cols=[c for c,o_ in zip(ck,ok_) if o_]; p.hard=not any(f[4] for f in k.f); p.thin=mat=='glass' and bone=='head'; parts.append(p); return p
    def plate(k,x,z,f,off=.004,lean=True):
        y=front_(x,z); y=-.12 if y is None else y; a,b=front_(x-.02,z),front_(x+.02,z); yaw=math.degrees(math.atan2((b or y)-(a or y),.04)); u,d=front_(x,z+.02),front_(x,z-.02); pit=math.degrees(math.atan2((u or y)-(d or y),.04)) if lean else 0
        with k.at(x,y-off,z,rz=yaw,rx=-pit): f()
    def coin(k,prof,y0,y1): c=(0,(y0+y1)/2,0); F_=[(x,y0,z) for x,z in prof]; B_=[(x,y1,z) for x,z in prof]; k.poly(F_,toward=(0,y0-9,0)); [k.poly([F_[i],F_[(i+1)%len(F_)],B_[(i+1)%len(F_)],B_[i]],away=c) for i in range(len(F_))]
    def star(n,r,q=.45): return [((r if i%2==0 else r*q)*math.cos(math.radians(90+180*i/n)),(r if i%2==0 else r*q)*math.sin(math.radians(90+180*i/n))) for i in range(2*n)]
    def panel(zt,zb,hw,off,col,NX=4,NZ=12,cx=0.,smooth=2,mat='cloth',nm='extra'):
        g=[]
        for j in range(NZ+1):
            z=zt+(zb-zt)*j/NZ; w=hw(j/NZ); r_=[]
            for i in range(NX+1): x=cx+(i/NX*2-1)*w; q=[y for y in(front_(x,z),front_(x*.96,z+.01),front_(x*.96,z-.01)) if y is not None]; r_.append([x,min(q) if q else None,z])
            ok_=[q[1] for q in r_ if q[1] is not None]; bs=min(ok_) if ok_ else (min(q[1] for q in g[-1]) if g else -.1)
            for q in r_: q[1]=bs+.05 if q[1] is None else min(q[1],bs+.05)
            g.append(r_)
        for _ in range(smooth): g=[[[q[0],sum(g[min(NZ,max(0,j+a))][min(NX,max(0,i+b))][1] for a in(-1,0,1) for b in(-1,0,1))/9,q[2]] for i,q in enumerate(r_)] for j,r_ in enumerate(g)]
        return sheet([[(q[0],q[1]-off,q[2]) for q in r_] for r_ in g],col,mat,name_=nm)
    def wrap(zt,zb,grow,col,NA=30,NZ=6,a0=0.,a1=math.tau,sm=3,mat='cloth',W_=None,nm='extra'):
        close=abs(a1-a0)>=math.tau-1e-6; n=NA if close else NA+1; ang=[a0+(a1-a0)*i/NA for i in range(n)]; zs=[zt+(zb-zt)*j/NZ for j in range(NZ+1)]; R=np.zeros((NZ+1,n))
        for j,z in enumerate(zs):
            for i,a in enumerate(ang): r_=[q for q in(around(a+d,z) for d in(-.12,0,.12)) if q]; R[j,i]=max(r_) if r_ else (R[j-1,i] if j else .15)
        for j in range(1,NZ+1):
            if zs[j]<wz: R[j]=np.maximum(R[j],R[j-1]*.995)
        for _ in range(sm): R=(np.roll(R,1,1)+R*2+np.roll(R,-1,1))/4 if close else np.c_[R[:,:1],(R[:,:-2]+2*R[:,1:-1]+R[:,2:])/4,R[:,-1:]]
        rows=[[((R[j,i]+grow(j/NZ,ang[i]))*math.sin(ang[i]),cyy-(R[j,i]+grow(j/NZ,ang[i]))*math.cos(ang[i]),zs[j]) for i in range(n)] for j in range(NZ+1)]; return sheet(rows,col,mat,close,name_=nm)
    skt=bvh(V,F[((dom!=BI['upperarm_l'])&(dom!=BI['upperarm_r']))[F].all(1)&~inside]); ns=dict(locals()); ns.update(globals()); import gear; gone=gear.dress(name,sp,G,ns)          # our own pieces; may hand back which cloth triangles to leave out
    cloth=ns['cloth'] if 'cloth' in ns else cloth; cloth=ns.get('cloth_new',cloth)
    if gone is not None: cloth=cloth.cut(~gone)
    # ---- shoes
    Vs,Fs,Us,Ws,_=evald(O['shoe']); shoe=Part('shoe',Vs,Fs,Us,Ws,'shoe','shoe','leather')
    # ---- how many triangles each part may keep
    lim=dict(skin=6900,cloth=4300,hair=2600,shoe=420,eyes=420,crop=2300,beard=900) if big else dict(skin=3500,cloth=2500,hair=1500,shoe=220,eyes=260,crop=1300,beard=520); lim.update(sp.get('lim',{})); used=sum(len(p.F) for p in parts if p.name in('extra','gear','teeth','tongue')); print('OWN pieces',used)
    sk=skin.cut(ks); o_=sk.old; vv=sk.V; h=vv[:,2]; hdv=head[o_]; near_l=np.exp(-((h-yl)/.016)**2)*(np.abs(vv[:,0]-hx0)<.036)*(vv[:,1]<ey+.03); near_e=np.exp(-((h-ez)/.014)**2)*(np.abs(np.abs(vv[:,0]-hx0)-abs(EL[0]-hx0))<.024)*(vv[:,1]<ey+.03); fr_=(vv[:,1]<hy-.005)&(h>ez-.13)&(h<ez+.05)&hdv; keep=np.where(hdv,.55,1.); keep=np.where(ear[o_],.40 if big else .8,keep); keep=np.where(hand[o_],.20 if big else .75,keep); keep=np.where(fr_,.07 if big else .22,keep); keep=np.where((near_l>.35)|(near_e>.35),0. if big else .06,keep); hid=np.zeros(len(vv))
    if hair.get('mh'): cv=np.where(hdv&(edge(vv)>.16)&(h>ez+.02),1.,0); keep=np.where(cv>0,1.,keep)
    if big:          # triangles left over go to the skin: hands and ears
        hq=min(sum(len(p.F) for p in parts if p.name=='hair' and p.src=='hair'),lim['hair'])+min(sum(len(p.F) for p in parts if p.src=='crop'),lim['crop'])+min(sum(len(p.F) for p in parts if p.src=='beard'),lim['beard']); spare=15850-used-lim['skin']-lim['eyes']-lim['shoe']-hq-min(lim['cloth'],len(cloth.F))-sum(len(p.F) for p in parts if p.name=='cloth2'); lim['skin']+=max(0,min(2200,spare)); print('SKIN gets',lim['skin'])
    sk=decimate(sk,lim['skin'],keep,sk.M['open']*.7); parts.insert(0,sk); parts.insert(1,decimate(eyes,lim['eyes'])); hh_=sum(len(p.F) for p in parts if p.name=='hair' and p.src=='hair'); hh_=min(hh_,lim['hair'])+min(sum(len(p.F) for p in parts if p.src=='crop'),lim['crop'])+min(sum(len(p.F) for p in parts if p.src=='beard'),lim['beard']); room=(15950 if big else 8950)-used-len(sk.F)-lim['eyes']-lim['shoe']-hh_-sum(len(p.F) for p in parts if p.name=='cloth2'); print('ROOM for cloth',room); cl=decimate(cloth,max(500,min(lim['cloth'],room))); parts.append(cl); parts.append(decimate(shoe,lim['shoe']))
    hs=[p for p in parts if p.name=='hair']; tot=sum(len(p.F) for p in hs if p.src!='beard'); totb=sum(len(p.F) for p in hs if p.src=='beard')
    for i,p in enumerate(parts):
        if p.name=='hair': a=lim['hair'] if p.src=='hair' else lim[p.src]; t=totb if p.src=='beard' else tot; parts[i]=decimate(p,int(len(p.F)*a/t)) if t>a else p
    print('TRIS',[(p.name+':'+p.src,len(p.F)) for p in parts],'all',sum(len(p.F) for p in parts))
    # ---- atlas: how fine each group is, in picture dots per metre (before everything is squeezed into the square)
    bald=not hair.get('mh') ; fine=dict(face=1900,scalp=950 if bald else 420,mouth=500,hand=850,neck=640,top=560,over=560,bottom=260,shoe=280,hair=820,crop=950,beard=1500,eyes=2700,teeth=2600); fine.update(sp.get('fine',{})); groups=[]; Un=[]; Gid=[]; info=[]
    for pi,p in enumerate(parts):
        p.UV2=np.zeros_like(p.UV)
        if p.src=='flat': continue
        for c in sorted(set(p.cls)):
            m=p.cls==c; t=p.V[p.F[m]]; a3=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1).sum(); u=p.UV[m]; e1,e2=u[:,1]-u[:,0],u[:,2]-u[:,0]; a2=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]).sum(); k_=fine[c]*math.sqrt(a3/max(a2,1e-12))/1024          # picture units
            groups.append((pi,np.where(m)[0],k_)); info.append((p.src,c,round(k_,3)))
    uvs=[]; 
    for gi,(pi,ix,k_) in enumerate(groups): uvs.append(parts[pi].UV[ix]*k_+np.array([(gi%12)*9.,(gi//12)*9.]))
    U0=np.concatenate(uvs); nt=len(U0); me=bpy.data.meshes.new('at'); vv=np.concatenate([parts[pi].V[parts[pi].F[ix]].reshape(-1,3) for pi,ix,_ in groups]); 
    # weld by place in the picture so that each panel stays one piece
    q=np.round(U0.reshape(-1,2)*20000).astype(np.int64); u_,inv=np.unique(q,axis=0,return_inverse=True); inv=inv.reshape(-1); vz=np.zeros((len(u_),3)); vz[inv,:2]=U0.reshape(-1,2); T_=inv.reshape(-1,3); good=(T_[:,0]!=T_[:,1])&(T_[:,1]!=T_[:,2])&(T_[:,0]!=T_[:,2]); 
    _,fx,back=np.unique(np.sort(T_[good],1),axis=0,return_index=True,return_inverse=True); back=back.reshape(-1); gi_=np.where(good)[0][fx]; me.from_pydata(vz.tolist(),[],T_[gi_].tolist()); lay=me.uv_layers.new(name='u'); order=np.array([list(p_.vertices) for p_ in me.polygons]); lay.data.foreach_set('uv',vz[order.reshape(-1),:2].astype('f4').reshape(-1)); ob=bpy.data.objects.new('at',me); bpy.context.scene.collection.objects.link(ob); [o.select_set(False) for o in view.objects]; ob.select_set(True); view.objects.active=ob
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=False,scale=True,margin_method='FRACTION',margin=.0035,shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT'); u=np.empty(len(me.loops)*2,'f4'); me.uv_layers['u'].data.foreach_get('uv',u); bpy.data.objects.remove(ob); SQ=1008/1024; UU=u.reshape(-1,3,2); U1=np.zeros((nt,3,2)); U1[:,:]=UU[0,0]; gt=np.where(good)[0]; K_=order[back]; u3=UU[back]
    for c in range(3):
        m_=K_==T_[gt][:,c:c+1]; assert m_.any(1).all(); U1[gt,c]=u3[np.arange(len(gt)),m_.argmax(1)]
    U1*=SQ
    k0=0
    for pi,ix,_ in groups: parts[pi].UV2[ix]=U1[k0:k0+len(ix)]; k0+=len(ix)
    d0=np.linalg.norm(U0[:,1]-U0[:,0],axis=1); d1=np.linalg.norm(U1[:,1]-U1[:,0],axis=1); S=float(np.median(d1[d0>1e-3]/d0[d0>1e-3])); print('ATLAS squeeze %.3f'%S,info)
    pal=[]; 
    def cell(c):
        c=tuple(round(float(x),4) for x in c)
        if c not in pal: pal.append(c)
        i=pal.index(c); return ((i*8+4)/1024,1016.5/1024)
    for p in parts:
        if p.src=='flat': p.UV2[:]=[[cell(c)]*3 for c in p.cols] if hasattr(p,'cols') else np.array(cell(p.col))
    # ---- one body: join, soft normals, light that never reaches the creases
    off=0; FV,FF,FU,FW,FM,mat,src,own=[],[],[],[],{k:[] for k in MORPH},[],[],[]
    MATS=['skin','eye','teeth','tongue','hair','cloth','leather','metal','glass']; SRC=[]; srcname=lambda p:p.src
    for p in parts:
        FV.append(p.V); FF.append(p.F+off); FU.append(p.UV2); FW.append(p.W); n=len(p.V); mat+=[MATS.index(p.mat)]*n; own+=[parts.index(p)]*n; off+=n
        for k_ in MORPH: FM[k_].append(p.M.get(k_,np.zeros((n,3))))
        sx=p.src; SRC.append(sx) if sx not in SRC else 0; src+=[SRC.index(sx)]*len(p.F)
    AV,AF,AU,AW=np.concatenate(FV),np.concatenate(FF),np.concatenate(FU),np.concatenate(FW); AM=np.stack([np.concatenate(FM[k_]) for k_ in MORPH]); mat=np.array(mat); own=np.array(own); src=np.array(src); OU=np.concatenate([p.UV for p in parts]); CL=np.concatenate([p.cls.astype(str) for p in parts]); N_=normals(AV,AF); sharp=np.array([getattr(p,'hard',False) for p in parts])
    thin=np.array([getattr(p,'thin',False) for p in parts]); AFs=AF[~thin[own[AF[:,0]]]]; tr=bvh(AV,AFs); hairy=np.array([p.name=='hair' for p in parts]); golden=[(math.acos(1-2*(i+.5)/40),math.pi*(1+5**.5)*i) for i in range(40)]; DR=np.array([[math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)] for a,b in golden]); ao=np.ones(len(AV)); nohair=bvh(AV,AFs[~hairy[own[AFs[:,0]]]])
    for i in range(len(AV)):
        n=N_[i]; q=DR[(DR@n)>.12]; p=AV[i]+n*(.0025 if not hairy[own[i]] else .006); s=c=0.; t_=tr if not hairy[own[i]] else nohair
        for d in q:
            w=(d@n)*(1.25 if d[2]>-.2 else .5); h=t_.ray_cast(Vector(p),Vector(d),.30); s+=w; c+=w*(1. if h[0] is None else min(1,(h[3]/.30)**.55*.9))
        ao[i]=c/max(s,1e-6)
    ao[mat==MATS.index('eye')]=1; ao=np.maximum(ao,np.where(mat==MATS.index('hair'),.42,.10))
    print('AO %.2f-%.2f  t %.0fs'%(ao.min(),ao.max(),time.time()-T0))
    feet=AV[(AW[:,[BI['foot_l'],BI['foot_r']]].sum(1)>.5)][:,2].min()
    np.savez_compressed(OUT+name+'.npz',V=AV.astype('f4'),F=AF.astype('i4'),U=AU.astype('f4'),O=OU.astype('f4'),W=AW.astype('f4'),M=AM.astype('f4'),N=N_.astype('f4'),mat=mat.astype('u1'),own=own.astype('u1'),src=src.astype('u1'),cls=CL.astype('U8'),ao=ao.astype('f4'),J=JP.astype('f4'),hard=sharp,**{'map_'+k_:np.asarray(v) for k_,v in maps.items()},nV=Vc.astype('f4'),nF=Fc,nU=Uc.astype('f4'),nR=rt,nC=ccl.astype('U8'))
    json.dump(dict(id=name,srcs=SRC,mats=MATS,morph=MORPH,pal=pal,bones=BONES,eyes=[EL.tolist(),ER.tolist()],er=er,ez=float(ez),ey=float(ey),hx=float(hx0),C=C.tolist(),H=float(Hh),top=float(top),yl=yl,nz=float(nz),wz=float(wz),squeeze=S,crop=[X0,Y0,X1,Y1]),open(OUT+name+'.json','w')); print('BUILT',name,'points',len(AV),'tris',len(AF),'%.0f s'%(time.time()-T0))
A=sys.argv[sys.argv.index('--')+1:]
import os; HERE_=os.path.dirname(os.path.abspath(__file__))
if os.path.exists(HERE_+'/out/_also.txt'): A=[','.join([A[0]]+[x for x in open(HERE_+'/out/_also.txt').read().strip().split(',') if x])]+A[1:]; os.remove(HERE_+'/out/_also.txt')          # late additions to a batch that is still in line
X_=OUT+'_first.txt'; first=open(X_).read().strip() if os.path.exists(X_) else ''; os.path.exists(X_) and os.remove(X_)          # bodies to slip in ahead of a run that is already in line
for n in [x for x in (first+','+A[0]).split(',') if x]:
    try: build(n)
    except Exception: import traceback; print('FAILED',n); traceback.print_exc()
