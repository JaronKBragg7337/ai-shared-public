# Last Light: pit crew, marshal, spectators (our own figures from the MakeHuman base, CC0), painted with their own skin, cloth and hair picture; the air cart and the starter's stand rebuilt with real detail
from m_common import *
from m_modkit import label
shelf.PAINT[0]=8
LL='C:/Users/lilli/Projects/heartbeat-observatory/games/last-light/assets/props/'; RED=(.50,.022,.016); CREAM=(.80,.77,.68); ORANGE=(.85,.20,.015)
def atlas_png():
    """the game's people picture, with the trainers painted plain (the photo under them carried a real shoe maker's stripes)"""
    f=os.environ['MALL_TMP']+'/people_atlas_plain.png'
    if not os.path.exists(f): subprocess.run(['python','-c',"""import sys
from PIL import Image,ImageFilter,ImageDraw
im=Image.open(sys.argv[1]).convert('RGBA'); a=im.getchannel('A'); rgb=im.convert('RGB'); box=(1096,1472,1267,1650); t=rgb.crop(box); g=t.convert('L')
white=g.point(lambda v:255 if v>95 else 0).filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.MinFilter(11)); up=Image.new('L',t.size,0); up.paste(white.crop((0,85,171,170)),(0,85)); up=up.filter(ImageFilter.GaussianBlur(1.2))
weave=g.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3)); cloth=Image.merge('RGB',[weave.point(lambda v,k=k:int(min(max(v,150),190)*k)) for k in (1.0,.985,.95)])
sock=t.crop((128,146,171,178)); base=Image.merge('RGB',[g.filter(ImageFilter.GaussianBlur(1)).point(lambda v,k=k:int(min(v,64)*k)) for k in (1,1,1.06)]); base.paste(cloth,(0,0),up); base.paste(sock,(128,146)); rgb.paste(base,box[:2]); rgb.putalpha(a); rgb.save(sys.argv[2])""",LL+'people_atlas.webp',f],check=True)
    return f
def tuck(obs):
    """legs that poked through the skirt: draw them in a little, under the cloth only"""
    for o in obs:
        M=o.matrix_world; I=M.inverted(); k_=[m.name.split('.')[0]=='fixed' for m in o.data.materials]; skin=set(); cloth=set()
        for p in o.data.polygons: (skin if k_[p.material_index] else cloth).update(p.vertices)
        for i in skin-cloth:
            v=o.data.vertices[i]; w=<email>
            if .50<w.z<.97 and abs(w.x)<.165: c=.075 if w.x>0 else -.075; k=.90 if w.z<.80 else .93; v.co=I@Vector((c+(w.x-c)*k,w.y*k,w.z))
def dress(obs,c1=RED,c2=CREAM):
    """the game's own paint job: one picture times the colour of each corner times the team colour"""
    im=bpy.data.images.load(atlas_png(),check_existing=True); done=set()
    for o in obs:
        uv=o.data.uv_layers[0].name; vc=o.data.color_attributes[0].name if len(o.data.color_attributes) else None
        for i,m in enumerate(o.data.materials):
            n0=m.name.split('.')[0]; key='pp_'+n0
            if key not in bpy.data.materials:
                q=new_mat(key); n=N(q); t=n.new('TexImage'); t.image=im; u=n.new('UVMap'); u.uv_map=uv; n.put(t.inputs[0],u.outputs[0]); v=n.new('VertexColor'); v.layer_name=vc or 'c'; c=n.mix(1,t.outputs[0],v.outputs[0],'MULTIPLY'); c=n.mix(1,c,{'tint':c1,'tint2':c2}.get(n0,(1,1,1)),'MULTIPLY'); n.done(c,.78 if n0!='tint2' else .35); n.put(n.b.inputs['Alpha'],n.math('GREATER_THAN',t.outputs[1],.5))
            o.data.materials[i]=bpy.data.materials[key]
def rename_uv(obs):
    for o in obs: o.data.uv_layers[0].name='uv'; [setattr(a,'name','c') for a in list(o.data.color_attributes)[:1]]
def face_first(obs,h=.30,k=2.1): lo,hi=bounds(obs); z=hi[2]-lo[2]-h; return lambda c:k if c.z>z else 1
def fin_(id,obs,man,view,extra=(),size=2048,sh=512,tm=6000,alpha=False): bpy.context.view_layer.update(); return finish(id,[*man,*extra],size=size,shelf=sh,tris_max=tm,view=view,alpha=alpha,ao=.5,ao_dist=.12,grow=face_first(man))
def still(node,view=(-.6,-1.6,.25),c1=RED,extra=None,turn_=180,legs=False,pre=None,**kw):
    def f(id):
        A=load(LL+'people.glb'); obs=only_these(A,family(bpy.data.objects[node])); clean(obs); flatten(obs); rename_uv(obs); turn_ and turn(obs,turn_); print('NOTE mats',[[m.name for m in o.data.materials] for o in obs]); legs and tuck(obs); pre and pre(obs); dress(obs,c1); lo,hi=bounds(obs); fin_(id,obs,obs,view,extra(obs) if extra else (),**kw)
    return f
def rig(pose,tool=None,view=(-.7,-1.5,.35),c1=RED,extra=None,pre=None,**kw):
    P=['stand','walk_a','walk_b','kneel','kneel_back','fuel','bend']
    def f(id):
        s=bpy.context.scene; s.render.fps=30; b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=LL+'crew_rig.glb'); N_=[o for o in bpy.data.objects if o not in b]; arm=next(o for o in N_ if o.type=='ARMATURE'); sk=bpy.data.objects['crew_skin']; act_=arm.animation_data.action if arm.animation_data and arm.animation_data.action else (bpy.data.actions[0] if bpy.data.actions else None)
        if arm.animation_data is None: arm.animation_data_create()
        arm.animation_data.action=act_; fr=act_.frame_range; print('NOTE frames',tuple(fr)); s.frame_set(int(round(fr[0]))+P.index(pose)); pre and pre(sk); bpy.context.view_layer.update(); act(sk); bpy.ops.object.modifier_apply(modifier=next(m.name for m in sk.modifiers if m.type=='ARMATURE')); 
        H={h:(<email>[h].matrix) for h in ('hand_r','hand_l')}; print('NOTE hands',[tuple(round(v,2) for v in H[h].to_translation()) for h in H]); T=bpy.data.objects[tool] if tool else None
        ob=[sk]; 
        for o in N_:
            if o not in (sk,T): bpy.data.objects.remove(o)
        flatten(ob); rename_uv(ob); ex=[]
        if T:
            pal={}
            for h in ('hand_r','hand_l'): gi=sk.vertex_groups[h].index; Q=[v.co for v in sk.data.vertices if any(g.group==gi and g.weight>.6 for g in v.groups)]; pal[h]=sum(Q,Vector())/len(Q)
            T.parent=None; T.data=T.data.copy(); T.matrix_world=Matrix.Identity(4); bpy.context.view_layer.update(); lo,hi=bounds([T]); print('NOTE tool',lo,hi,pal); rename_uv([T]); ex=[T]; Z=Matrix.Rotation(math.pi,4,'Z')
            if 'gun' in tool: M=Matrix.Rotation(math.radians(24),4,'X')@Z; grip=Vector((.02,-.2,-.11)); T.data.transform(Matrix.Translation(pal['hand_r']-M@grip)@M)      # grip as the game has it, socket pointing forward
            else: T.data.transform(Matrix.Translation((pal['hand_r']+pal['hand_l'])/2-Z@Vector((0,-.46,.215)))@Z)
        dress(ob+ex,c1); extra and ex.extend(extra(ob,H)); fin_(id,ob,ob,view,ex,**kw)
    return f
def flag(H,col=((.85,.62,.02),),checker=False,up=1.0,out=(0,-.25,1),side=-1):
    """a stick and a cloth that hangs in folds"""
    p=H; k=K('flag'); k.c=(1,1,1,1); flat('stick',(.55,.38,.20),.6); k.mat='stick'; d=Vector(out).normalized(); k.cyl(p-d*.16,p+d*.95,.011,.009,8); flat('cl0',col[0],.85); flat('cl1',(.015,.015,.016),.85); sx=Vector((side,0,0)); n,m=12,9
    def q(u,v): b=p+d*(.93-.62*v); w=.05*math.sin(u*9+v*2)*u**.7; return b+sx*(.74*u)+Vector((0,-w-.03*u,-.16*u*u-.05*u))
    for i in range(n):
        for j in range(m):
            k.mat='cl1' if checker and (i//2+j//2)%2 else 'cl0'; P_=[q(i/n,j/m),q((i+1)/n,j/m),q((i+1)/n,(j+1)/m),q(i/n,(j+1)/m)]; k.poly(P_,smooth=True); k.poly([(a[0],a[1]+.007,a[2]) for a in P_[::-1]],smooth=True)
    return k.build()
def marshal(node,view,hand,pre=None,extra=None,fin={},**kw):
    def f(id):
        A=load(LL+'people.glb'); obs=only_these(A,family(bpy.data.objects[node])); clean(obs); flatten(obs); rename_uv(obs); turn(obs,180); pre and pre(obs); dress(obs,ORANGE); lo,hi=bounds(obs); P=np.array([tuple(v.co) for o in obs for v in o.data.vertices]); print('NOTE',node,lo,hi,'right',P[P[:,0].argmin()],'left',P[P[:,0].argmax()],'front',P[P[:,1].argmin()]); fl=flag(Vector(hand),**kw); fin_(id,obs,obs,view,[fl,*(extra(obs) if extra else ())],**fin)
    return f
def rail_piece(obs):
    lo,hi=bounds(obs); k=K('rail'); k.c=(1,1,1,1); painted('railp',(.78,.76,.70),.45,.2,wear=.3,rust=.25,grime=.3,gh=.4); k.mat='railp'; y=lo[1]+.10
    for x in (-.75,.75): k.cyl((x,y,0),(x,y,1.02),.026,seg=10); k.cyl((x,y,0),(x,y,.012),.07,seg=12)
    for z in (1.02,.62,.26): k.cyl((-.95,y,z),(.95,y,z),.024 if z>1 else .018,seg=10)
    return [k.build()]
def air_cart(id):
    """a tall air bottle on two wheels with a regulator, gauge, hose reel and pull handle"""
    k=K('cart'); k.c=(1,1,1,1); M=lambda m:setattr(k,'mat',m); painted('blue',(.012,.075,.20),.38,wear=.35,rust=.12,grime=.25,gh=.4,edge=.006,scale=2); painted('redp',RED,.38,wear=.4,rust=.15,grime=.35,gh=.5,edge=.006,scale=2); bare('brass',(.52,.36,.13),.3,.9,rust=0,grime=0); bare('chrome',(.55,.55,.56),.18,.95,rust=.04,grime=0); rubber('rub',grime=.5,gh=.2); flat('hose',(.33,.020,.014),.5); flat('white',(.86,.85,.80),.4); flat('ink',(.03,.03,.035),.6)
    M('blue'); k.lathe([(0,.0),(.095,.0),(.115,.02),(.115,1.10),(.108,1.17),(.085,1.23),(.050,1.265),(.036,1.28),(.036,1.30),(0,1.30)],0,.02,.13,28); M('white'); k.lathe([(.1162,.78),(.1162,.98)],0,.02,.13,28); M('brass'); k.cyl((0,.02,1.42),(0,.02,1.52),.026,.020,12); k.cyl((-.055,.02,1.475),(.075,.02,1.475),.014,seg=10); M('chrome'); k.cyl((0,.02,1.52),(0,.02,1.555),.046,seg=14); [k.box(math.cos(a)*.046,.02+math.sin(a)*.046,1.523,.014,.014,.030,.003) for a in np.linspace(0,5.5,8)]
    for (x,z,r) in ((.10,1.53,.042),(-.09,1.50,.034)): M('brass'); k.cyl((x,.02,1.475),(x,.02,z-r*.8),.008,seg=8); M('chrome'); k.cyl((x,-.02,z),(x,.035,z),r,seg=20); M('white'); k.cyl((x,-.0215,z),(x,-.0225,z),r*.86,seg=20); M('ink'); k.beam((x,-.024,z),(x+r*.55,-.024,z+r*.35),.004,.002)
    M('redp')                                                                                              # the hand truck
    for s in (-1,1): k.tube([(s*.17,.17,.10),(s*.17,.19,1.20),(s*.15,.24,1.34),(s*.09,.27,1.40)],.016,10)
    k.tube([(-.09,.27,1.40),(.09,.27,1.40)],.016,10); [k.beam((-.17,.18,z),(.17,.18,z),.035,.012) for z in (.35,.72,1.05)]; k.box(0,.03,.100,.40,.34,.022,.005); 
    for z in (.42,1.06): M('chrome'); k.lathe([(.117,-.02),(.121,-.02),(.121,.02),(.117,.02)],0,.02,z,24)
    M('chrome'); k.cyl((-.27,.20,.125),(.27,.20,.125),.011,seg=8)
    for s in (-1,1):
        M('rub'); k.lathe([(.075,-.028),(.105,-.034),(.122,-.022),(.125,0),(.122,.022),(.105,.034),(.075,.028)],s*.245,.20,.125,24,'x'); M('redp'); k.lathe([(.076,.026),(.066,.018),(.03,.012),(.026,.034),(0,.036)] if s>0 else [(0,-.036),(.026,-.034),(.03,-.012),(.066,-.018),(.076,-.026)],s*.245,.20,.125,20,'x'); k.lathe([(0,-.012),(.076,-.026)] if s>0 else [(.076,.026),(0,.012)],s*.245,.20,.125,20,'x')
    M('hose'); cx,cy,cz=0,-.155,.58
    for q in range(4):
        R_=.150-.006*(q%2); P=[(cx+math.cos(a)*R_,cy-.018*q+.010*math.sin(a),cz+math.sin(a)*R_) for a in np.linspace(0,math.tau,19)]; k.tube(P,.0105,6)
    k.tube([(.12,-.155,.67),(.16,-.06,.95),(.13,.0,1.30),(.075,.02,1.475)],.0105,6); k.tube([(-.10,-.21,.47),(-.16,-.23,.28),(-.10,-.24,.17),(.05,-.22,.155)],.0105,6); M('chrome'); k.cyl((.05,-.22,.155),(.12,-.215,.155),.014,seg=8); k.beam((0,-.095,.70),(0,-.24,.70),.03,.010); k.beam((0,-.095,.46),(0,-.24,.46),.03,.010); k.cyl((0,-.24,.70),(0,-.24,.76),.008,seg=6)
    o=k.build(); t=[label('AIR',.085,(0,-.0975,.885),(90,0,0),'ink')]
    for v in t[0].data.vertices: w=t[0]<email>; a=w.x/.1168; v.co=t[0].matrix_world.inverted()@Vector((math.sin(a)*.1168,.02-math.cos(a)*.1168,w.z))
    finish(id,[o,*t],size=1024,shelf=512,view=(-.9,-1.5,.45),tris_max=5200,ao_dist=.12)
def stand(id):
    """the starter's stand: a steel tower over the finish line with stairs, rails, a roof, a flag rack and a light board"""
    k=K('stand'); k.c=(1,1,1,1); M=lambda m:setattr(k,'mat',m); painted('redp',RED,.42,wear=.35,rust=.25,grime=.35,gh=1.0,edge=.010); painted('whitep',(.80,.78,.72),.45,wear=.35,rust=.3,grime=.35,gh=1.2,edge=.010); bare('zinc',(.36,.37,.38),.45,.6,rust=.15,gh=.8); painted('deckp',(.36,.36,.35),.5,.4,wear=.2,rust=.25,grime=.2,pic=os.path.dirname(HERE)+'/src/tread.png',tile=.5); painted('roofp',(.70,.69,.64),.45,.2,wear=.2,rust=.3,streak=.5,grime=0,pic=os.path.dirname(HERE)+'/src/corr.png',tile=.9); flat('blk',(.018,.018,.02),.6); flat('wht',(.86,.85,.80),.6); flat('grn',(.02,.40,.10),.3,0,(.05,.95,.25),1); flat('offl',(.10,.015,.01),.35); flat('yel',(.85,.60,.02),.7); flat('rdc',(.60,.02,.015),.7); flat('grc',(.02,.30,.08),.7)
    W_,D_,H=1.9,1.9,2.75; X,Y=W_/2-.05,D_/2-.05
    M('whitep'); [k.box(s*X,t*Y,.0,.10,.10,H+2.05,.008) for s in (-1,1) for t in (-1,1)]; M('zinc'); [k.box(s*X,t*Y,0,.26,.26,.02,.004) for s in (-1,1) for t in (-1,1)]
    M('whitep')
    for z in (.95,H-.18): [k.box(0,t*Y,z,W_-.1,.05,.07,.004) for t in (-1,1)]; [k.box(s*X,0,z,.05,D_-.1,.07,.004) for s in (-1,1)]
    M('zinc')
    for t in (-1,1): k.beam((-X,t*Y,.98),(X,t*Y,H-.2),.03,.03); k.beam((X,t*Y,.98),(-X,t*Y,H-.2),.03,.03)
    k.beam((-X,-Y,.98),(-X,Y,H-.2),.03,.03); k.beam((-X,Y,.98),(-X,-Y,H-.2),.03,.03)
    M('deckp'); k.box(0,0,H-.10,W_+.16,D_+.16,.10,.006); M('zinc')
    for z in (.55,1.05):
        k.cyl((-X,-Y,H+z),(X,-Y,H+z),.022,seg=8); k.cyl((-X,Y,H+z),(X,Y,H+z),.022,seg=8); k.cyl((-X,-Y,H+z),(-X,Y,H+z),.022,seg=8); k.cyl((X,-Y,H+z),(X,.05,H+z),.022,seg=8)
    k.cyl((X,.05,H),(X,.05,H+1.05),.022,seg=8)
    n=24; w=(W_-.04)/n                                                                                       # chequered board on the front, stripes on the sides
    for i in range(n):
        for j in range(6): M('blk' if (i+j)%2 else 'wht'); k.box(-W_/2+.02+(i+.5)*w,-Y-.062,H+.03+j*w,w,.012,w)
    M('redp'); k.box(-X-.062,0,H+.03,.012,D_-.04,.46,.003); k.box(0,-Y-.062,H+.03+6*w,W_,.016,.05,.003); k.box(0,-Y-.062,H-.0,W_,.016,.03,.003)
    M('roofp'); k.box(0,-.06,H+2.10,W_+.55,D_+.65,.05,.01); M('redp'); k.box(0,-.06-(D_+.65)/2,H+2.04,W_+.57,.03,.16,.004); [k.box(s*(W_+.56)/2,-.06,H+2.04,.03,D_+.65,.16,.004) for s in (-1,1)]; M('whitep'); [k.box(0,t*Y,H+2.02,W_,.06,.08,.004) for t in (-1,1)]
    n=11; y0,y1=.52,3.05                                                                                    # stairs rise along the right side towards the back... entered from behind
    M('redp')
    for s in (-1,1): k.beam((X+.42+s*.33,2.65,.06),(X+.42+s*.33,.30,H-.05),.045,.18)
    M('deckp')
    for i in range(n): t=(i+.5)/n; k.box(X+.42,2.65+(.30-2.65)*t,.06+(H-.16)*t+.02,.64,.24,.035,.004)
    k.box(X+.42,.0,H-.10,.84,.66,.10,.006); M('zinc')
    for s in (-1,1):
        if s>0 or 1:
            a=(X+.42+s*.33,2.60,.10); b=(X+.42+s*.33,.32,H); k.cyl((a[0],a[1],a[2]+.95),(b[0],b[1],b[2]+1.0),.020,seg=8); [k.cyl((a[0],a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t-.02),(a[0],a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t+.97),.017,seg=6) for t in (.02,.5,.98)]
    k.cyl((X+.75,.32,H+1.0),(X+.75,-.30,H+1.0),.020,seg=8); k.cyl((X+.75,-.30,H),(X+.75,-.30,H+1.0),.020,seg=8); k.cyl((X+.75,-.30,H+1.0),(X,-.30,H+1.0),.020,seg=8); M('zinc'); [k.cyl((X+.75,t,0),(X+.75,t,H),.028,seg=8) for t in (.25,-.28)]
    M('blk'); k.box(X-.32,-Y-.13,H+2.24,.34,.12,.86,.02); 
    for i in range(3): M(('offl','offl','grn')[i]); k.cyl((X-.32,-Y-.19,H+2.94-i*.26),(X-.32,-Y-.20,H+2.94-i*.26),.095,seg=18); M('blk'); k.lathe([(.105,0),(.118,-.09),(.112,-.09),(.100,0)],X-.32,-Y-.19,H+2.94-i*.26,18,'y')
    for i,c in enumerate(('yel','rdc','grc','wht')):                                                        # rolled flags in the rack
        x=-.62+i*.17; M('zinc'); k.cyl((x,-Y+.10,H+.10),(x-.03,-Y+.02,H+1.40),.011,seg=6); M(c); k.lathe([(.012,.0),(.040,.05),(.034,.45),(.012,.55)],x-.022,-Y+.04,H+.80,8)
    o=k.build(); finish(id,[o,label('LAST LIGHT',.20,(-.28,-.06-(D_+.65)/2-.018,H+2.46),(90,0,0),'redp')] if 0 else [o],size=2048,shelf=768,view=(-1.1,-1.5,.12),tris_max=9000,ao_dist=.3)
if __name__=='__main__':
    run({'lastlight-crew-kneel':rig('kneel','prop_gun'),'lastlight-crew-fuel':rig('fuel','prop_can'),'lastlight-crew-walk':rig('walk_a',view=(-1.3,-1.2,.25)),'lastlight-crew-crossed':still('crew_crossed_far'),
     'lastlight-marshal-stand':marshal('marshal_stand',(-.3,-1.6,.2),(-.195,-.040,.84),col=((.85,.60,.02),),out=(-.42,-.42,.75)),'lastlight-marshal-kneel':marshal('marshal_kneel',(-.5,-1.5,.3),(-.147,-.560,.632),checker=True,col=((.86,.85,.80),),out=(-.30,-.30,.9)),
     'lastlight-spectator-rail':still('person_rail_far',extra=rail_piece,c1=(.95,.92,.85)),'lastlight-spectator':still('person_stand_far',view=(-.5,-1.6,.2),legs=True,c1=(.92,.92,.95)),'lastlight-air-cart':air_cart,'lastlight-starter-stand':stand})
