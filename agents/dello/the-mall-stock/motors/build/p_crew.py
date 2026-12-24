# Last Light's pit crew, second batch (12/23): standing with the pit board, leaning, and one that really moves (skeleton inside the download; see crew_move.py and crew_glb.py)
from m_people import *
import crew_move as cm
BLUE=(.020,.085,.26); C3=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)      # y-up numbers to Blender's z-up
up=lambda A:np.asarray(A)@C3.T            # (n,3) y-up -> z-up
dn=lambda A:np.asarray(A)@C3              # z-up -> y-up
def co_(me): a=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',a); return a.reshape(-1,3)
def vec(me,name,A): a=me.attributes.new(name,'FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.asarray(A,np.float32).ravel())
def bend(sk,W):
    """put the figure in a pose by the plain rule every engine uses: each point follows its bones"""
    ib=cm.acc(cm.J['skins'][0]['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1); S={b:W[b]@ib[i] for i,b in enumerate(cm.NAME)}; me=sk.data; X=dn(co_(me)); Y=np.zeros_like(X); g={v.index:v.name for v in sk.vertex_groups}
    for v in me.vertices:
        q=[(g[e.group],e.weight) for e in v.groups if e.weight>0 and g[e.group] in S]; t=sum(w for _,w in q); M=sum(S[b]*(w/t) for b,w in q); Y[v.index]=M[:3,:3]@X[v.index]+M[:3,3]
    me.vertices.foreach_set('co',up(Y).ravel()); me.update(); return X,Y
def fresh():
    """the figure and its tools from the game file, bones thrown away (the numbers come from crew_move)"""
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=LL+'crew_rig.glb'); N_=[o for o in bpy.data.objects if o not in b]; sk=bpy.data.objects['crew_skin']; gun=bpy.data.objects['prop_gun']
    for o in (sk,gun): W_=o.matrix_world.copy(); o.parent=None; o.matrix_world=W_; [o.modifiers.remove(m) for m in list(o.modifiers)]
    bpy.context.view_layer.update(); print('NOTE at',[tuple(round(v,3) for v in o.matrix_world.to_translation()) for o in (sk,gun)],[tuple(round(math.degrees(v)) for v in o.matrix_world.to_euler()) for o in (sk,gun)])
    for o in N_:
        if o not in (sk,gun): bpy.data.objects.remove(o)
    for o in (sk,gun): o.data=o.data.copy(); o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4)
    bpy.context.view_layer.update(); neck(sk); return sk,gun
def tube(rings,name,mat,up_=lambda x,y,z:(x,-z,y),n=22,cap=True):
    """a closed sleeve of cloth from rings (height, middle z, half width, half depth); y-up numbers in, z-up out"""
    bm=bmesh.new(); R_=[[bm.verts.new(up_(math.sin(i/n*math.tau)*rx,y,cz+math.cos(i/n*math.tau)*rz)) for i in range(n)] for y,cz,rx,rz in rings]; bm.verts.ensure_lookup_table()
    for a,b in zip(R_,R_[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    if cap: bm.faces.new(R_[0][::-1]); bm.faces.new(R_[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(f,'smooth',True) for f in bm.faces]; me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat); return o
UNDER=[(1.355,.020,.100,.086),(1.38,.016,.095,.083),(1.40,.014,.090,.074),(1.42,.012,.078,.062),(1.44,.010,.064,.056),(1.46,.012,.060,.054),(1.48,.014,.058,.054),(1.50,.016,.056,.052),(1.52,.020,.054,.047),(1.54,.028,.054,.045),(1.56,.030,.052,.046),(1.59,.038,.050,.044)]
def tidy(o,hair=False):
    """three small faults of the game's far figure: socks that come through the trouser leg, a balaclava that took the suit's colour, hair that sits so tight the head shows through"""
    from m_modkit import islands
    me=o.data; Z=co_(me); n=[0,0,0]
    for F in islands(o):
        v=np.unique([i for f in F for i in me.polygons[f].vertices]); lo,hi=Z[v].min(0),Z[v].max(0)
        if .18<hi[2]<.26 and lo[2]<.06 and hi[0]-lo[0]<.12:                    # sock
            q=v[Z[v,2]>.085]; c=Z[v][:,:2].mean(0); Z[q,:2]=c+(Z[q,:2]-c)*.55; Z[q,2]=.085+(Z[q,2]-.085)*.45; n[0]+=1
        elif not hair and 1.38<lo[2]<1.42 and 1.55<hi[2]<1.62 and hi[0]-lo[0]>.2:      # balaclava bib
            m0=bpy.data.materials.get('neck') or bpy.data.materials.new('neck'); me.materials.append(m0); k=len(me.materials)-1; n[1]+=1
            for f in F: me.polygons[f].material_index=k
        elif hair and lo[2]>1.50 and hi[2]>1.70 and 40<len(F)<200:             # hair
            c=(lo+hi)/2; Z[v]=c+(Z[v]-c)*np.array([1.055,1.055,1.05]); n[2]+=1
    me.vertices.foreach_set('co',Z.ravel()); me.update(); print('NOTE tidied socks, bib, hair',n)
def neck(sk):
    """the game's figure has only the back half of a neck and nothing under the open collar: a dark undershirt and balaclava neck fill it"""
    tidy(sk); m=cloth('pp_neck',(.026,.026,.029),dirt=.1); q=tube(UNDER,'neckp',m); q.data.uv_layers.new(name=sk.data.uv_layers[0].name); m0=bpy.data.materials.get('neck') or bpy.data.materials.new('neck'); q.data.materials[0]=m0; sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a)))); g={n:q.vertex_groups.new(name=n) for n in ('spine_03','neck_01','head')}
    for v in q.data.vertices:
        h=v.co.z; a=sm(1.42,1.50,h); b=.45*sm(1.50,1.57,h)
        for n,w in (('spine_03',1-a),('neck_01',a-b),('head',b)):
            if w>0: g[n].add([v.index],w,'REPLACE')
    act(sk); q.select_set(True); bpy.ops.object.join()
KW=cm.Fig('kneel').mats(); PALM=None
def palm(sk):
    """the middle of the right palm, measured kneeling, in the hand's own space"""
    i=sk.vertex_groups['hand_r'].index; X=dn(co_(sk.data)); ib=cm.acc(cm.J['skins'][0]['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1); S={b:KW[b]@ib[k] for k,b in enumerate(cm.NAME)}; g={v.index:v.name for v in sk.vertex_groups}; P=[]
    for v in sk.data.vertices:
        if any(e.group==i and e.weight>.6 for e in v.groups): q=[(g[e.group],e.weight) for e in v.groups if g[e.group] in S]; t=sum(w for _,w in q); M=sum(S[b]*(w/t) for b,w in q); P.append(M[:3,:3]@X[v.index]+M[:3,3])
    p=np.mean(P,0); return p,(np.linalg.inv(KW['hand_r'])@np.r_[p,1])[:3]
def split_head(sk):
    """helmet and neck as their own part, so the head can turn"""
    ids={sk.vertex_groups[n].index for n in ('head',)}; H={v.index for v in sk.data.vertices if sum(e.weight for e in v.groups if e.group in ids)>.5}; q=sk.copy(); q.data=sk.data.copy(); bpy.context.scene.collection.objects.link(q)
    for ob,keep in ((sk,False),(q,True)):
        bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(v.index in H for v in f.verts)!=keep],context='FACES'); bm.to_mesh(ob.data); bm.free()
    return q
def moving(id):
    sk,gun=fresh(); W=cm.still_pose(); pw,pl=palm(sk)
    # the wheel gun without its loose air line: a stiff line would cut through his leg when he stands
    from m_modkit import islands
    I=islands(gun); bm=bmesh.new(); bm.from_mesh(gun.data); bm.faces.ensure_lookup_table(); G0=dn(co_(gun.data)); drop=[f for F in I if G0[[v for f_ in F for v in gun.data.polygons[f_].vertices]][:,1].min()<-.24 for f in F]; bmesh.ops.delete(bm,geom=[bm.faces[f] for f in drop],context='FACES'); bm.to_mesh(gun.data); bm.free()
    A=cm.qmat(cm.qmul(cm.qax((1,0,0),24),cm.qax((0,1,0),180))); K_=(dn(co_(gun.data))-np.array([.02,-.11,.2]))@A.T+pw; L=(np.linalg.inv(KW['hand_r'])@np.c_[K_,np.ones(len(K_))].T).T
    ib=cm.acc(cm.J['skins'][0]['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1); RH=np.linalg.inv(ib[cm.NAME.index('hand_r')]); Gr=(RH@L.T).T[:,:3]; Gs=(W['hand_r']@L.T).T[:,:3]
    X,Y=bend(sk,W); vec(sk.data,'restp',X); vec(sk.data,'standp',Y); vec(sk.data,'gun',np.zeros_like(X)); gun.data.vertices.foreach_set('co',up(Gs).ravel()); vec(gun.data,'restp',Gr); vec(gun.data,'standp',Gs); vec(gun.data,'gun',np.ones_like(Gs)); gun.vertex_groups.clear(); g=gun.vertex_groups.new(name='hand_r'); g.add(list(range(len(gun.data.vertices))),1,'REPLACE')
    rename_uv([sk]); rename_uv([gun]); dress([sk,gun],BLUE); hd=split_head(sk); act(sk); gun.select_set(True); bpy.ops.object.join(); sk.name='body'; hd.name='head'; c=up([W['head'][:3,3]])[0]; hd.data.transform(Matrix.Translation(-Vector(c))); hd.location=Vector(c); bpy.context.view_layer.update()
    lo,hi=bounds([sk,hd]); z=hi[2]-lo[2]-.30; finish(id,[sk,hd],size=2048,shelf=512,tris_max=9000,view=(-.7,-1.6,.25),parts=True,ao=.5,ao_dist=.12,grow=lambda c:2.0 if c.z>z else 1)
    D={k:[] for k in ('pos','nor','uv','rest','stand','gun','w','head')}
    for n in ('x_body','x_head'):
        o=bpy.data.objects[n]; me=o.data; me.calc_loop_triangles(); T=np.array([t.loops[:] for t in me.loop_triangles]).ravel(); vi=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); nr=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',nr); uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2); uv[:,1]=1-uv[:,1]
        Wg=np.zeros((len(me.vertices),len(cm.NAME)),np.float32); gn={g.index:g.name for g in o.vertex_groups}
        for v in me.vertices:
            for e in v.groups:
                if gn.get(e.group) in cm.NAME: Wg[v.index,cm.NAME.index(gn[e.group])]+=e.weight
        V=vi[T]; at=lambda k:np.array([d.vector[:] for d in me.attributes[k].data])[V]; D['pos'].append(dn(co_(me)+np.array(o.matrix_world.to_translation()))[V]); D['nor'].append(dn(nr.reshape(-1,3))[T]); D['uv'].append(uv[T]); D['rest'].append(at('restp')); D['stand'].append(at('standp')); D['gun'].append(at('gun')[:,0]); D['w'].append(Wg[V]); D['head'].append(np.full(len(T),n=='x_head'))
    np.savez(TMP+'/crew_moving.npz',**{k:np.concatenate(v) for k,v in D.items()}); print('NOTE corners',sum(len(v) for v in D['pos'])); subprocess.run(['python','-B',HERE+'/crew_glb.py',id],check=True)
def board(px,pz,h=2.16):
    """the pit board: a pole with a round sign, STOP on one side and GO on the other"""
    k=K('board'); k.c=(1,1,1,1); painted('polep',(.80,.78,.72),.4,.1,wear=.4,rust=.2,grime=.3,gh=.4,edge=.004,scale=3); flat('redb',(.52,.018,.014),.4); flat('grnb',(.015,.26,.07),.4); flat('whib',(.88,.86,.80),.45); rubber('rubb'); r=.235; z=h-r
    k.mat='polep'; k.cyl((px,pz,.03),(px,pz,h-2*r+.02),.0145,seg=12); k.mat='rubb'; k.cyl((px,pz,0),(px,pz,.05),.020,seg=12); k.lathe([(.0150,-.13),(.0205,-.12),(.0205,.12),(.0150,.13)],px,pz,1.13,14)
    k.mat='whib'; k.lathe([(r-.004,-.014),(r+.004,-.010),(r+.004,.010),(r-.004,.014)],px,pz,z,40,'y'); k.lathe([(0,-.0142),(r-.004,-.0142)],px,pz,z,40,'y'); k.lathe([(r-.004,.0142),(0,.0142)],px,pz,z,40,'y'); k.mat='redb'; k.lathe([(0,-.0150),(r-.026,-.0150)],px,pz,z,40,'y'); k.mat='grnb'; k.lathe([(r-.026,.0150),(0,.0150)],px,pz,z,40,'y'); k.mat='polep'; k.box(px,pz,z-r-.05,.045,.036,.09,.006)
    return [k.build(),label('STOP',.115,(px,pz-.0165,z),(90,0,0),'whib'),label('GO',.150,(px,pz+.0165,z),(90,0,180),'whib')]
def standing(id):
    """he holds the board upright beside him, the other hand on his hip"""
    sk,gun=fresh(); bpy.data.objects.remove(gun); pw,pl=palm(sk); f=cm.base(); f.t['pelvis']=f.t['pelvis']+np.array([.022,0,0]); f.fk(); f.turn('spine_01',(0,0,1),2.2); q=cm.qmul(cm.qax((1,0,0),-24),cm.KN.R['hand_r']); q=cm.qmul(cm.qax((0,1,0),-26),q); f.reach('upperarm_r','lowerarm_r','hand_r',np.array([-.335,1.115,.215]),(-.7,-1,-.5),q)
    hip=f.P['pelvis']+np.array([.185,.055,.035]); f.reach('upperarm_l','lowerarm_l','hand_l',hip,(1,-.05,-.55)); cm.legs(f,cm.FL0+np.array([.045,0,.05]),cm.FR0,cm.qmul(cm.qax((0,1,0),14),cm.ST.R['foot_l']),cm.ST.R['foot_r']); cm.look(f,20,2)
    W=f.mats(); bend(sk,W); p=(W['hand_r']@np.r_[pl,1])[:3]; pz=up([p])[0]; print('NOTE palm',pz); rename_uv([sk]); lo,hi=bounds([sk]); [o.data.transform(Matrix.Translation((0,0,-float(lo[2])))) for o in (sk,)]; ob=[sk]; dress(ob,RED); fin_(id,ob,ob,(-.75,-1.6,.22),board(float(pz[0]),float(pz[1])),tm=8200)
TEE=[(1.30,-.075,.110,.055),(1.32,-.075,.108,.055),(1.34,-.072,.104,.049),(1.36,-.070,.098,.043),(1.38,-.068,.092,.041),(1.40,-.060,.084,.041),(1.42,-.046,.069,.050),(1.435,-.037,.0615,.060),(1.449,-.034,.0590,.0615),(1.4525,-.034,.0560,.0585),(1.449,-.034,.0530,.0555)]
def wall(obs):
    """something real to lean on: a stretch of pit wall with a padded top, and a dark tee under the open collar"""
    lo,hi=bounds(obs); ym=float(lo[1]+hi[1])/2; [tidy(o,True) for o in obs]; m=cloth('tee',(.030,.031,.035),dirt=.1); t=tube(TEE,'tee',m,lambda x,y,z:(x,ym-z,y),cap=False); print('NOTE lean',lo,hi)
    from m_modkit import concrete
    concrete('conc',grime=.6,gh=.5); painted('red_',(.50,.022,.016),.45,wear=.35,rust=.1,grime=.35,gh=.5,edge=.006,scale=2.5); flat('whib',(.86,.84,.78),.5); painted('stl',(.10,.10,.105),.45,.6,wear=.5,rust=.3,grime=.2,edge=.005,scale=2.5); rubber('pad',grime=.25)
    y=ym-.215; w=1.70; k=K('pitwall'); k.c=(1,1,1,1); k.mat='conc'; k.box(0,y,0,w,.36,.15,.022); k.box(0,y,.14,w,.150,.83,.012); k.mat='stl'; k.box(0,y,.965,w+.02,.185,.040,.005); k.mat='pad'; k.box(0,y,1.004,w-.01,.198,.142,.030)
    k.mat='red_'; k.box(0,y-.081,.41,w-.10,.014,.42,.005); k.box(0,y+.081,.41,w-.10,.014,.42,.005); k.mat='stl'
    for x in np.linspace(-w/2+.09,w/2-.09,5):
        for z in (.445,.795):
            for s_ in (-1,1): k.cyl((x,y+s_*.086,z),(x,y+s_*.094,z),.010,seg=8)
    return [t,k.build(),label('LAST LIGHT',.150,(0,y-.0888,.62),(90,0,0),'whib'),label('LAST LIGHT',.150,(0,y+.0888,.62),(90,0,180),'whib')]
if __name__=='__main__':
    run({'lastlight-crew-stand':standing,'lastlight-crew-lean':still('crew_lean_far',view=(-1.25,-1.35,.42),extra=wall,tm=8000,alpha=True),'lastlight-crew-moving':moving})
