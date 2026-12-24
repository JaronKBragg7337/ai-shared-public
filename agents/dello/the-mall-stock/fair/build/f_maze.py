# Hedge Maze: lantern, carved pumpkin, gate, the watching eye, shadow monsters. Turkey Trouble: feather, windmill
from f_mats import *
from f_rides1 import loft
def iron(n='iron',c=(.045,.045,.048)): return metal(n,c,.48,.35,14,m=.85,dark=.2)
def lantern(id):
    iron(); wood('post',(.62,.46,.34),1.6,.7,tex='roughwood',gain=1.3,wear=.3); glow('flame',(1,.62,.20),1); s=M_('pane'); z=s.n('SeparateXYZ',{0:s.pos()}).outputs[2]; g=s.ramp(z,2.24,2.66,1,.32); c=s.mix(1,(1,.52,.14),s.mix(1,(1,1,1),g,'MULTIPLY'),'MULTIPLY'); s.put(c,.12,0,emit=c,k=.9)
    o=[O('post',lambda k:(k.box(0,0,.10,.15,.15,2.0,.02),k.box(0,0,2.10,.19,.19,.05,.012)),0,smooth=0),O('iron',lambda k:(k.lathe([(.30,0),(.30,.03),(.15,.08),(.13,.10)],seg=12),k.box(0,0,.10,.165,.165,.09,.004),k.box(0,0,1.86,.165,.165,.06,.004)),smooth=30)]
    H=2.15
    o.append(O('iron',lambda k:(k.box(0,0,H,.30,.30,.035,.01),k.box(0,0,H+.035,.26,.26,.03,.006),k.box(0,0,H+.50,.34,.34,.03,.008),[k.box(sx*.125,sy*.125,H+.06,.024,.024,.45,0) for sx in(1,-1) for sy in(1,-1)],[k.box(sx*.125,0,H+.30,.012,.24,.014,0) for sx in(1,-1)],[k.box(0,sy*.125,H+.30,.24,.012,.014,0) for sy in(1,-1)],[k.box(sx*.125,0,H+.06,.012,.014,.45,0) for sx in(1,-1)],[k.box(0,sy*.125,H+.06,.014,.012,.45,0) for sy in(1,-1)]),smooth=0))
    o.append(O('iron',lambda k:(k.lathe([(.245,.53),(.17,.60),(.105,.70),(.055,.74),(.055,.79),(.075,.80),(.02,.85),(0,.86)],0,0,H,4)),smooth=20)); move(o[-1],Rz(45)); o.append(tube('iron',[(.05*math.cos(a),0,H+.89+.05*math.sin(a)) for a in[i/10*math.tau for i in range(10)]],.009,5,1,closed=True))
    o.append(O('pane',lambda k:[k.poly([(a,-.118,H+.07),(-a,-.118,H+.07),(-a,-.118,H+.50),(a,-.118,H+.50)],away=(0,0,H+.3)) for a in(.115,)]+[k.poly([(s_*.118,.115,H+.07),(s_*.118,-.115,H+.07),(s_*.118,-.115,H+.50),(s_*.118,.115,H+.50)],away=(0,0,H+.3)) for s_ in(1,-1)]+[k.poly([(.115,.118,H+.07),(-.115,.118,H+.07),(-.115,.118,H+.50),(.115,.118,H+.50)],away=(0,0,H+.3))],smooth=0))
    # a scroll bracket on two sides
    for s_ in(1,-1): o.append(tube('iron',[(s_*.08,0,1.55),(s_*.20,0,1.70),(s_*.22,0,1.92),(s_*.14,0,2.02),(s_*.10,0,1.94),(s_*.15,0,1.90)],.012,5,3))
    finish(id,o,size=1024,shelf=512,q=76,view=(-1,-1.5,.35),ao_dist=.2,ao=.6,boost={'pane':1.5},cs=8)
def pumpkin(id):
    s=M_('skin'); p=s.n('SeparateXYZ',{0:s.pos()}).outputs; a=s.math('ARCTAN2',p[1],p[0]); rib=s.math('ABSOLUTE',s.math('SINE',s.math('MULTIPLY',a,7))); c=s.mix(s.ramp(rib,0,.45),(.36,.085,.006),(.74,.24,.022)); c=s.mix(1,c,s.ramp(s.noise(16,6,rough=.7),.3,.72,.78,1.14),'MULTIPLY'); c=s.mix(s.ramp(p[2],.03,.14,.6,0),c,(.30,.17,.05)); s.put(c,s.ramp(s.noise(30,4),.3,.7,.34,.52),0,bump=s.noise(26,6,rough=.7),h=.003)
    s=M_('flesh'); c=s.mix(s.ramp(s.noise(60,4),.3,.7),(1,.46,.07),(1,.66,.16)); s.put(c,.7,0,emit=c,k=.55); s=M_('inside'); z=s.n('SeparateXYZ',{0:s.pos()}).outputs[2]; c=s.mix(s.ramp(z,.10,.52),(1,.72,.26),(1,.34,.03)); s.put(c,.8,0,emit=c,k=1.0); s=M_('stem'); s.put(s.mix(s.ramp(s.noise(30,5,s.pos((1,1,.2))),.3,.7),(.16,.13,.04),(.38,.31,.13)),.8,0,bump=s.noise(50,4,s.pos((1,1,.15))),h=.004)
    R=.42; n,m=84,30
    def skin(rr,mat,nm,n=n,m=m):
        V_=[];F=[]
        for j in range(m+1):
            f=j/m*math.pi; sr=math.sin(f)**.80; zz=math.cos(f)
            for i in range(n): t=i/n*math.tau; g=1-.085*(1-abs(math.sin(t*7))**.6)*math.sin(f)**.5; V_.append((rr*sr*g*math.cos(t),rr*sr*g*math.sin(t),.325+rr*.78*(zz-.13*math.exp(-(f/.38)**2)*1.2+.08*math.exp(-((math.pi-f)/.4)**2))*(1)))
        for j in range(m):
            for i in range(n): F.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
        me=bpy.data.meshes.new(nm); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials[mat]); o=bpy.data.objects.new(nm,me); bpy.context.scene.collection.objects.link(o); weld(o,1e-4); [setattr(q,'use_smooth',True) for q in o.data.polygons]; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
    a=skin(R,'skin','a'); hol=skin(R-.045,'flesh','h',42,14)
    def cut(target,tool,op='DIFFERENCE'):
        q=target.modifiers.new('b','BOOLEAN'); q.object=tool; q.operation=op; q.solver='EXACT'; act(target); bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(tool)
    cut(a,hol)
    def hole(pts):
        k=K('t'); k.set(mat='flesh'); f=[(x,-.9,z) for x,z in pts]; b=[(x*.72,-.12,.325+(z-.325)*.72) for x,z in pts]; c=(0,-.5,sum(z for x,z in pts)/len(pts)); cx=sum(x for x,z in pts)/len(pts); c=(cx*.85,-.5,.325+(c[2]-.325)*.86); k.poly(f,away=c); k.poly(b,away=c)
        for i in range(len(pts)): j=(i+1)%len(pts); k.poly([f[i],f[j],b[j],b[i]],away=c)
        t=k.build(); weld(t,1e-5); bm=bmesh.new(); bm.from_mesh(t.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(t.data); bm.free(); return t
    for s_ in(1,-1): cut(a,hole([(s_*.055,.375),(s_*.215,.395),(s_*.150,.515)][::s_]))
    cut(a,hole([(-.030,.318),(.030,.318),(0,.372)]))
    U=[(-.27,.300),(-.20,.262),(-.165,.300),(-.115,.245),(-.05,.232),(-.030,.268),(.030,.268),(.05,.232),(.115,.245),(.165,.300),(.20,.262),(.27,.300)]; L=[(.215,.185),(.13,.138),(.10,.180),(.045,.170),(.035,.122),(-.035,.122),(-.045,.170),(-.10,.180),(-.13,.138),(-.215,.185)]; cut(a,hole(U+L)); shadeauto(a,45)
    o=[a,ball('inside',(0,.05,.31),(.335,.29,.235),20,12)]
    # lid seam and a curled stem, two tendrils
    o.append(tube('stem',[(0,0,.555),(.004,-.01,.62),(.022,.005,.685),(.062,.02,.732),(.092,.03,.738)],[.062,.036,.031,.034,.040],9,3)); [o.append(tube('stem',P,[.008,.007,.005,.002],5,4)) for P in([(.02,.02,.585),(.12,.05,.62),(.17,-.02,.585),(.13,-.08,.60)],[(-.02,.02,.585),(-.12,.07,.60),(-.20,.05,.575),(-.18,-.03,.59)])]
    act(a); d=a.modifiers.new('d','DECIMATE'); d.ratio=min(1,5200/tris(a)); bpy.ops.object.modifier_apply(modifier='d'); shadeauto(a,45); print('NOTE pumpkin',[tris(q) for q in o]); finish(id,o,size=1024,shelf=512,q=76,view=(-.55,-1.5,.45),ao_dist=.15,ao=.45,cs=8)
def gate(id):
    s=M_('stone'); t=s.pic(KT+'medieval_blocks_05.webp',.45); s.put(s.mix(1,s.mix(1,t,(1.35,1.32,1.22),'MULTIPLY'),s.mix(s.ramp(s.noise(2.2,7,rough=.72),.50,.72,0,.55),(1,1,1),(.55,.72,.42)),'MULTIPLY'),.9,0,bump=s.n('RGBToBW',{0:t}).outputs[0],h=.008); s=M_('smooth'); s.put(s.mix(1,(.44,.42,.38),s.ramp(s.noise(5,7,rough=.72),.3,.7,.62,1.12),'MULTIPLY'),.88,0,bump=s.noise(30,5),h=.003); iron(); metal('brass',(.62,.42,.16),.35,.3,20,dark=.4); glow('lamp',(1,.62,.22),1); o=[]
    for s_ in(1,-1):
        x=s_*2.05; o.append(O('stone',lambda k:k.box(x,0,.30,.70,.70,3.55,.03),0,smooth=0)); o.append(O('smooth',lambda k:(k.box(x,0,0,.94,.94,.18,.03),k.box(x,0,.18,.82,.82,.12,.03),k.box(x,0,3.85,.84,.84,.12,.03),k.box(x,0,3.97,.96,.96,.10,.03),k.lathe([(.20,4.07),(.16,4.13),(.14,4.20)],x,0,0,14)),0,smooth=30)); o.append(ball('smooth',(x,0,4.46),.30,16,10))
    # iron arch with curls and a lantern
    A=[(2.05*math.cos(t)*.86,0,3.75+1.75*math.sin(t)) for t in[math.pi*i/14 for i in range(15)]]; B=[(1.50*math.cos(t)*.98,0,3.75+1.30*math.sin(t)) for t in[math.pi*i/14 for i in range(15)]]; o+=[tube('iron',A,.032,6,1),tube('iron',B,.022,6,1)]
    for i in range(1,14,1):
        p,q=Vector(A[i]),Vector(B[i]); o.append(tube('iron',[p,q],.011,4,1,caps=False))
        if i%2: c=(p+q)/2; o.append(tube('iron',[(c.x+.09*math.cos(t),0,c.z+.09*math.sin(t)) for t in[j/8*math.tau for j in range(8)]],.010,4,1,closed=True))
    o.append(O('iron',lambda k:(k.cyl((0,0,5.02),(0,0,4.82),.012,seg=5),k.lathe([(.0,.62),(.05,.60),(.16,.50),(.17,.47),(.12,.46)],0,0,4.22,6),k.lathe([(.12,.06),(.12,.03),(.04,0),(0,-.05)],0,0,4.22,6),[k.cyl((.13*math.cos(a),.13*math.sin(a),4.27),(.15*math.cos(a),.15*math.sin(a),4.69),.010,seg=4,caps=False) for a in[i/6*math.tau for i in range(6)]]),smooth=20)); o.append(O('lamp',lambda k:k.lathe([(.115,.06),(.135,.46)],0,0,4.22,6),smooth=0))
    # two leaves standing a little open, bars that rise to the middle
    def leaf():
        W=1.62; q=[]; top=lambda x:2.55+.85*(x/W)**1.6
        for i in range(12):
            x=.05+i*(W-.09)/11; q.append(tube('iron',[(x,0,.14),(x,0,top(x)+.10)],.013,5,1)); q.append(O('iron',lambda k:k.lathe([(.013,0),(.030,.03),(.024,.07),(0,.16)],x,0,top(x)+.09,5)))
        for z in(.14,.95,2.30): q.append(O('iron',lambda k:k.box(W/2,0,z,W,.030,.045,0),smooth=0))
        q.append(tube('iron',[(x,0,top(x)) for x in[W*i/8 for i in range(9)]],.018,5,1)); q.append(O('iron',lambda k:(k.box(.02,0,.05,.05,.05,2.75,.006),k.box(W-.02,0,.05,.045,.045,3.30,.006)),smooth=0))
        for i in range(5): # hearts of two curls between the lower rails
            x=.20+i*.305; [q.append(tube('iron',[(x,0,.24),(x+s_*.13,0,.52),(x+s_*.10,0,.74),(x+s_*.02,0,.72),(x+s_*.045,0,.62)],.009,4,3)) for s_ in(1,-1)]
        return q
    for s_ in(1,-1):
        q=leaf(); 
        if s_<0: q.append(O('brass',lambda k:(k.box(1.55,0,1.10,.12,.07,.20,.01),k.lathe([(0,-.09),(.035,-.08),(.035,-.05),(.014,-.04),(.014,.04),(.035,.05),(.035,.08),(0,.09)],1.55,0,1.36,8,'y'))))
        for u in q: move(u,T_(-s_*1.68*-1,0,0)@Rz(0)@((Rz(180-22) if s_>0 else Rz(22))))
        o+=q
    finish(id,o,size=2048,shelf=512,q=72,view=(-.6,-1.5,.25),ao_dist=.5,ao=.55,cs=6)
def eye(id):
    iron(); s=M_('ball'); e=s.n('TexCoord').outputs['Object']; mp=s.n('Mapping',{0:e,'Location':(.5,0,.5-1.95/2.5),'Scale':(1/2.5,1,1/2.5)}).outputs[0]; x=s.n('SeparateXYZ',{0:mp}).outputs; cb=s.n('CombineXYZ',{0:x[0],1:x[2]}).outputs[0]
    f=s.n('TexImage',{0:cb},extension='EXTEND'); f.image=bpy.data.images.load(TMP+'/eye.png'); g=s.n('TexImage',{0:cb},extension='EXTEND'); g.image=bpy.data.images.load(TMP+'/eye_glow.png'); fr=s.ramp(x[1],-.25,.05); s.put(s.mix(fr,f.outputs[0],s.mix(s.ramp(s.noise(3,6),.35,.7),(.42,.10,.08),(.62,.50,.38))),.10,0,emit=s.mix(fr,g.outputs[0],(0,0,0)),k=.55)
    b=ball('ball',(0,0,0),1.25,56,36); 
    for v in b.data.vertices:      # the clear bulge over the iris
        c=v.co.normalized(); a=math.acos(max(-1,min(1,-c.y))); v.co=c*(1.25+.07*math.exp(-(a/.36)**4))
    o=[]; z=1.95
    for i in range(3):
        a=math.radians(90+120*i); q=Vector((math.cos(a),math.sin(a),0)); o.append(tube('iron',[q*1.15,q*.98+Vector((0,0,.16)),q*.62+Vector((0,0,.42)),q*.78+Vector((0,0,.72)),q*1.12+Vector((0,0,1.22)),q*1.285+Vector((0,0,1.72)),q*1.30+Vector((0,0,2.10))],[.075,.085,.095,.085,.07,.055,.012],8,3)); o.append(O('iron',lambda k:k.lathe([(0,.0),(.17,.0),(.16,.05),(.10,.09),(0,.10)],*(q*1.15),12)))
    o.append(O('iron',lambda k:k.lathe([(.60,.40),(.66,.42),(.66,.48),(.60,.50),(.55,.48),(.55,.42),(.60,.40)],seg=24)))
    st=join(o,'stand'); b.name='eye'; b.location=(0,0,z); bpy.context.view_layer.update(); finish(id,[st,b],size=2048,shelf=768,q=74,parts=True,view=(-.55,-1.5,.2),ao_dist=.5,ao=.45,boost={'ball':1.6},cs=8)
def shadow(kind):
    def g(id):
        s=M_('dark'); s.put(s.mix(s.ramp(s.noise(14,6,rough=.7),.3,.7),(.010,.009,.014),(.040,.034,.052)),s.ramp(s.noise(30,4),.3,.7,.55,.85),0,bump=s.noise(42,5,rough=.65),h=.004); M_('wet').put((.022,.018,.030),.32,0); glow('amber',(1,.56,.10),1); M_('slit').put((.02,.005,.0),.3,0); r=random.Random(len(kind)); o=[]; h={'squid':.92,'bat':.95,'spider':.72}[kind]
        body=[(-.56,h+.03,.06,.05),(-.46,h+.05,.24,.20),(-.18,h+.07,.40,.33),(.12,h+.05,.37,.30),(.34,h+.12,.27,.24),(.56,h+.20,.27,.245),(.70,h+.18,.19,.17),(.77,h+.16,.06,.05)]; o.append(loft('dark',body,n=16,sub=3))
        # brow, eyes: two big, two small
        from mathutils.bvhtree import BVHTree
        bv=BVHTree.FromPolygons([v.co for v in o[0].data.vertices],[p.vertices[:] for p in o[0].data.polygons])
        def on(x,z): c,n,_,_=bv.ray_cast(Vector((x,-9,h+z)),Vector((0,1,0))); return (c,(n if n.y<0 else -n)) if c else (Vector((x,-.5,h+z)),Vector((0,-1,0)))
        for s_ in(1,-1):
            for x,z,R in((.135,.205,.092),((.050 if kind=='spider' else .235),.315 if kind=='spider' else .270,.034)):
                c,n=on(s_*x,z); M=T_(*(c+n*R*.12))@(n+Vector((0,-.5,0))).normalized().to_track_quat('-Y','Z').to_matrix().to_4x4(); e=ball('amber',(0,0,0),(R,R*.50,R*1.02),16,10); move(e,M); o.append(e); e=ball('slit',(0,-R*.40,0),(R*.17,R*.16,R*.74),8,7); move(e,M); o.append(e)
            pt=[on(s_*x,z) for x,z in((.255,.300),(.165,.315),(.040,.225))]; o.append(tube('dark',[c+n*k for (c,n),k in zip(pt,(.015,.045,.035))],[.022,.036,.016],7,3))
        zz=[(-.19,-.600,.085),(-.15,-.690,.035),(-.115,-.725,.075),(-.075,-.755,.020),(-.035,-.768,.065),(0,-.772,.012),(.035,-.768,.065),(.075,-.755,.020),(.115,-.725,.075),(.15,-.690,.035),(.19,-.600,.085)]; o.append(tube('amber',[on(x,z)[0]+on(x,z)[1]*.004 for x,y,z in zz],[.004,.010,.011,.012,.012,.012,.012,.012,.011,.010,.004],5,1))
        if kind=='squid':
            for i in range(8):
                a=i/8*math.tau+.2; q=Vector((math.cos(a),math.sin(a)*.9,0)); t=Vector((-q.y,q.x,0))*(1 if i%2 else -1); o.append(tube('dark',[q*.22+Vector((0,.0,h-.10)),q*.42+Vector((0,0,h-.28)),q*.56+Vector((0,0,.36)),q*.72+Vector((0,0,.075)),q*.98+t*.10+Vector((0,0,.05)),q*1.06+t*.28+Vector((0,0,.045)),q*.94+t*.40+Vector((0,0,.05))],[.105,.092,.074,.058,.042,.028,.010],8,3))
        if kind=='spider':
            for i in range(8):
                a=math.radians((-62,-24,16,54)[i%4]); s_=1 if i<4 else -1; q=Vector((s_*math.cos(a),math.sin(a),0)); L=(1.12,1.0,1.02,1.2)[i%4]; o.append(tube('dark',[q*.26+Vector((0,0,h)),q*.52*L+Vector((0,0,h+.42)),q*.70*L+Vector((0,0,h+.40)),q*.98*L+Vector((0,0,.30)),q*1.14*L+Vector((0,0,0))],[.075,.052,.050,.034,.008],7,3)); o.append(ball('dark',q*.61*L+Vector((0,0,h+.445)),.062,8,6))
            o.append(ball('dark',(0,.62,h+.16),(.42,.50,.38),18,12))
        if kind=='bat':
            for i in range(6): a=i/6*math.tau+.5; q=Vector((math.cos(a),math.sin(a),0)); o.append(tube('dark',[q*.22+Vector((0,0,h-.14)),q*.30+Vector((0,0,h-.42)),q*.34+Vector((0,0,.22)),q*.46+Vector((0,0,.03)),q*.58+Vector((0,0,.03))],[.062,.050,.038,.028,.008],7,2))
            for s_ in(1,-1):
                sh=Vector((s_*.24,.0,h+.22)); w=Vector((s_*.62,-.10,h+.62)); T_i=[Vector((s_*1.52,-.10,h+.50)),Vector((s_*1.36,.22,h+.12)),Vector((s_*1.02,.40,h-.08)),Vector((s_*.62,.42,h-.10))]; root=Vector((s_*.20,.34,h-.02)); o.append(tube('dark',[sh,sh.lerp(w,.5)+Vector((0,0,.03)),w],[.055,.042,.036],7,2))
                for q in T_i: o.append(tube('dark',[w,w.lerp(q,.5)+Vector((0,.0,.06)),q],[.030,.022,.007],5,3))
                k=K('wing'); k.set(mat='wet'); E_=[*T_i,root]
                for a,b in zip(E_,E_[1:]):
                    n=6; ed=[a.lerp(b,i/n)+(w-a.lerp(b,i/n))*.22*math.sin(math.pi*i/n) for i in range(n+1)]; md=[w.lerp(e,.55)+Vector((0,.05*math.sin(math.pi*i/n),.035*math.sin(math.pi*i/n))) for i,e in enumerate(ed)]
                    for i in range(n): k.poly([w,md[i],md[i+1]]); k.poly([md[i],ed[i],ed[i+1],md[i+1]])
                for i in range(3): k.poly([sh.lerp(root,i/3),sh.lerp(root,(i+1)/3),w])
                q=k.build(); weld(q,1e-4); bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(q.data); bm.free(); m=q.modifiers.new('s','SOLIDIFY'); m.thickness=.012; act(q); bpy.ops.object.modifier_apply(modifier='s'); shadeauto(q,60); o.append(q)
                o.append(O('dark',lambda k:k.lathe([(.085,0),(.06,.14),(0,.30)],0,0,0,7))); move(o[-1],T_(s_*.15,-.48,h+.38)@Ry(s_*18)@Rx(8))
        for q in o: 
            lo=min(v.co.z for v in q.data.vertices)
        finish(id,o,size=1024,shelf=512,q=74,view=(-.75,-1.5,.35),ao_dist=.3,ao=.4,boost={'amber':1.8},cs=8)
    return g
if __name__=='__main__': run({'maze-lantern':lantern,'maze-carved-pumpkin':pumpkin,'maze-gate':gate,'maze-watching-eye':eye,'maze-shadow-squid':shadow('squid'),'maze-shadow-bat':shadow('bat'),'maze-shadow-spider':shadow('spider')})
