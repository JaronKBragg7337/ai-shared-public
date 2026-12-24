# castle aisle, batch 7: the cottage yard (hens and the goat), shaped from the game's own measurements and grown together into one skin
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kp import *; import bmesh,kk; from mathutils.bvhtree import BVHTree; _n,_mul=kk._n,kk._mul
def lin(h): return tuple((lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)(((h>>s)&255)/255) for s in (16,8,0))
def ring_loft(c,rows,col,seg=18,axis='y'):
    """rows: axis y = (x,h,y,rx,rh), rings stand across the body; axis z = (x,h,y,rx,ry), rings lie flat. Both ends closed"""
    def P(r,a): x,h,y,p,q=r; return (x+math.cos(a)*p,y,h+math.sin(a)*q) if axis=='y' else (x+math.cos(a)*p,y+math.sin(a)*q,h)
    A=[i/seg*math.tau for i in range(seg)]
    for j,(r0,r1) in enumerate(zip(rows,rows[1:])):
        for i in range(seg): a,b=A[i],A[(i+1)%seg]; k=col(j+.5,math.cos((a+b if b else a+math.tau)/2),math.sin((a+b if b else a+math.tau)/2)) if callable(col) else col; c.tex('plain',k); m=Vector(((r0[0]+r1[0])/2,(r0[2]+r1[2])/2,(r0[1]+r1[1])/2)); c.poly([P(r0,a),P(r0,b),P(r1,b),P(r1,a)],away=m)
    for r,o in ((rows[0],rows[1]),(rows[-1],rows[-2])): c.poly([P(r,a) for a in A],away=Vector((o[0],o[2],o[1])))
def fuse(obs,name,mat,vox=.006,it=8,tris=3200,blur=2,paint=None):
    """join lumps into one smooth skin and carry their colours across"""
    V=[];F=[];K_=[]
    for o in obs:
        n=len(V); V+=[<email> for v in o.data.vertices]; ca=o.data.color_attributes['c']; dc=ca.domain=='CORNER'
        for p in o.data.polygons: F.append([n+i for i in p.vertices]); K_.append(tuple(ca.data[p.loop_indices[0] if dc else p.vertices[0]].color)[:3])
    T=BVHTree.FromPolygons(V,F); me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); [bpy.data.objects.remove(q) for q in obs]; bpy.context.view_layer.update(); act(o)
    for kind,kw in (('REMESH',dict(mode='VOXEL',voxel_size=vox)),('SMOOTH',dict(factor=.5,iterations=it)),('DECIMATE',dict(ratio=1))):
        m=o.modifiers.new('m',kind); [setattr(m,k,v) for k,v in kw.items()]
        if kind=='DECIMATE': m.ratio=min(1,tris/max(1,sum(len(p.vertices)-2 for p in o.data.polygons)))
        bpy.ops.object.modifier_apply(modifier='m')
    me=o.data; C_=np.array([K_[T.find_nearest(v.co)[2]] for v in me.vertices]); E=np.array([e.vertices[:] for e in me.edges])
    for _ in range(blur): S=C_.copy(); n=np.ones(len(C_)); np.add.at(S,E[:,0],C_[E[:,1]]); np.add.at(S,E[:,1],C_[E[:,0]]); np.add.at(n,E[:,0],1); np.add.at(n,E[:,1],1); C_=S/n[:,None]
    if paint: C_=np.array([paint(v.co,v.normal,tuple(k)) for v,k in zip(me.vertices,C_)])
    a=me.color_attributes.new('c','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([C_,np.ones((len(C_),1))],1).astype(np.float32).ravel()); me.uv_layers.new(name='uv'); [setattr(p,'use_smooth',True) for p in me.polygons]; me.materials.clear(); me.materials.append(mat); print('-- fused',name,len(me.polygons)); return o
def skin(kind,scale=1):
    m=bpy.data.materials.new('sk_'+kind); m.use_nodes=True; m['kk']=1; m['done']=1; nt=m.node_tree; b=nt.nodes['Principled BSDF']; v=_n(nt,'ShaderNodeVertexColor',layer_name='c'); tc=_n(nt,'ShaderNodeTexCoord'); b.inputs['Roughness'].default_value=.85
    if kind=='hair':
        t=_n(nt,'ShaderNodeTexImage',projection='BOX',projection_blend=.3); t.image=bpy.data.images.load(TX+'hide.jpg',check_existing=True); mp=_n(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(3.2*scale,)*3; nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],t.inputs[0]); s=_mul(nt,t.outputs[0],(1.75,1.72,1.66))
    elif kind=='wool':
        t=_n(nt,'ShaderNodeTexImage',projection='BOX',projection_blend=.3); t.image=bpy.data.images.load(TX+'curly_teddy_natural.webp',check_existing=True); mp=_n(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(4.2*scale,)*3; nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],t.inputs[0]); s=_mul(nt,t.outputs[0],(1.35,1.33,1.30))
    else:       # overlapping feathers
        mp=_n(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.15,.62,.85); nt.links.new(tc.outputs['Object'],mp.inputs[0]); z=_n(nt,'ShaderNodeTexVoronoi'); z.inputs['Scale'].default_value=88*scale; nt.links.new(mp.outputs[0],z.inputs['Vector']); r=_n(nt,'ShaderNodeValToRGB'); nt.links.new(z.outputs['Distance'],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.12; e[0].color=(1.0,1.0,1.0,1); e[1].position=.80; e[1].color=(.66,.62,.60,1); s=_mul(nt,r.outputs[0],(1.08,1.06,1.04))
        q=_n(nt,'ShaderNodeTexNoise'); q.inputs['Scale'].default_value=300; nt.links.new(tc.outputs['Object'],q.inputs[0]); k=_n(nt,'ShaderNodeMapRange'); k.inputs[3].default_value=.8; k.inputs[4].default_value=1.2; nt.links.new(q.outputs[0],k.inputs[0]); s=_mul(nt,s,k.outputs[0])
    nt.links.new(_mul(nt,s,v.outputs[0]),b.inputs['Base Color']); return m
def hen(body,neck,wing,tail,peck):
    def f(id):
        c=C('hen',71); d=C('henbits',72); up=not peck
        ring_loft(c,[(0,.288,.175,.022,.022),(0,.262,.135,.064,.056),(0,.228,.065,.098,.090),(0,.208,-.015,.110,.108),(0,.212,-.085,.098,.102),(0,.232,-.132,.070,.078),(0,.252,-.158,.030,.038)],lambda j,x,s:tuple(v*(1.18 if s<-.5 else 1) for v in body))
        NP=curve([(0,-.070,.232),(0,-.112,.285),(0,-.140,.338),(0,-.158,.388)] if up else [(0,-.075,.225),(0,-.150,.212),(0,-.212,.150),(0,-.236,.078)],3); c.tex('plain',neck); c.pipe(NP,[.092-.058*(i/(len(NP)-1))**.75 for i in range(len(NP))],14,'plain',neck)
        H=Vector((0,-.170,.402)) if up else Vector((0,-.245,.060)); fw=Vector((0,-1,0)) if up else Vector((0,-.45,-.89)).normalized(); upv=Vector((0,0,1)) if up else Vector((0,-.89,.45)).normalized()
        c.ball(*H,.034,1,1.18,1,16,10,'plain',neck)
        for s in (1,-1):
            with c.at(s*.092,.030,.232,rx=-14,rz=s*5): c.ball(0,0,0,.115,.27,1.0,.54,16,9,'plain',wing)
            with c.at(s*.088,.128,.246,rx=-24,rz=s*-6): c.ball(0,0,0,.060,.24,1.0,.34,12,7,'plain',tail)
            c.ball(s*.046,.012,.128,.044,.82,1,1.25,12,8,'plain',tuple(v*.9 for v in body))
        for i in range(7):       # the tail, a fan of stiff feathers
            q=i-3
            with c.at(q*.011,.150,.268,rz=q*-9,rx=52-abs(q)*7): c.ball(0,.070,0,.088,.20,1.0,.13,10,7,'plain',tail)
        o=fuse(c.done(),'henskin',skin('feather'),vox=.0058,it=5,tris=2600,blur=1)
        leg=lin(0xc98a34); red=(.52,.028,.020)
        for s in (1,-1):
            d.pipe([(s*.046,.018,.105),(s*.047,.024,.060),(s*.048,.008,.014)],[.0125,.0075,.0072],8,'plain',leg)
            for a in (-24,0,24): A=math.radians(a); d.pipe([(s*.048,.006,.013),(s*.048+math.sin(A)*.035,.006-math.cos(A)*.035,.0085),(s*.048+math.sin(A)*.058,.006-math.cos(A)*.058,.005)],[.0070,.0055,.0022],6,'plain',leg)
            d.pipe([(s*.048,.008,.013),(s*.048,.036,.006)],[.006,.002],6,'plain',leg)
            E=H+Vector((s*.0305,0,0))+fw*.010+upv*.006; d.ball(*E,.0062,.55,1,1,10,6,'plain',(.55,.20,.03)); d.ball(*(E+Vector((s*.0022,0,0))),.0042,.6,1,1,8,5,'glaze',(.010,.008,.007)); W=H+fw*.030-upv*.030+Vector((s*.009,0,0)); d.ball(*W,.0155,.42,.8,1.25 if up else 1,10,6,'plain',red)
        d.pipe([H+fw*.030+upv*-.002,H+fw*.050-upv*.004,H+fw*.066-upv*.011],[.0125,.0085,.0016],8,'plain',lin(0xd8a043))
        for i in range(5): t=i/4; B=H+fw*(.026-.060*t)+upv*(.034-.010*abs(t-.4)); d.ball(*(B+upv*.006),.0135-.002*abs(i-2),.34,.85,1.35,8,6,'plain',red)
        d.pipe([H+fw*(.026-.060*i/5)+upv*.031 for i in range(6)],.0062,6,'plain',red)
        small(id,[o]+d.done(),size=768,shelf=384,view=(-1.35,-1.0,.45))
    return f
def goat(id):
    c=C('goat',73); d=C('goatbits',74); cr=lin(0xf6dfb4); G=lambda h,k=1:tuple(v*k for v in lin(h)); Y=.80
    ring_loft(c,[(0,.636,-1.23+Y,.015,.04),(0,.643,-1.19+Y,.100,.140),(0,.637,-1.087+Y,.150,.200),(0,.615,-.98+Y,.165,.215),(0,.600,-.82+Y,.190,.228),(0,.612,-.674+Y,.190,.222),(0,.655,-.535+Y,.158,.192),(0,.659,-.427+Y,.128,.160),(0,.648,-.363+Y,.070,.100),(0,.656,-.346+Y,.008,.031)],lambda j,x,s:lin(0x53392a) if s>.93 else cr if s<-.56 else G(0xb07843) if j>2 else G(0x9a6438),20)
    hoof=lin(0x352b24)
    for s in (1,-1):
        for rear in (0,1):
            x=.112*s; y=(-.54 if rear else -1.092)+Y; L=[(x,.638,y,.088),(x,.467,y-.050,.074),(x*.97,.300,y+.060,.037),(x*.97,.150,y+.034,.0245),(x*.97,.052,y+.024,.0235)] if rear else [(x,.604,y,.070),(x,.44,y+.006,.052),(x*.95,.282,y-.018,.036),(x*.95,.135,y-.012,.0235),(x*.95,.050,y-.020,.0225)]
            cols=(0xa67549,0xc9a276,0xb79a79,0x6e5743)
            for j in range(4): a,b=L[j],L[j+1]; c.pipe([(a[0],a[2],a[1]),(b[0],b[2],b[1])],[a[3],b[3]],12,'plain',lin(cols[j]))
            k=L[2]; c.ball(k[0],k[2],k[1],.040,1,1.1,1.1,12,8,'plain',lin(0xb79168)); ft=L[4]
            for t in (1,-1):
                with d.at(ft[0]+.0118*t,ft[2]-.007,0): d.rev([(0,0),(.019,0),(.0195,.006),(.0150,.052),(.0125,.066),(0,.070)],0,0,0,12,None,'plain',col=hoof,squash=1.55)
    c.ball(.0,-.715+.010+Y,.430,.098,1,1.05,.85,14,9,'plain',lin(0xd9ad97)); 
    for s in (1,-1): c.pipe([(s*.050,-.735+Y,.385),(s*.060,-.755+Y,.330)],[.022,.012],10,'plain',lin(0xc48a74))
    for h,y,r,k in ((.735,-.395,.040,0xc09666),(.800,-.360,.036,0xc09666),(.850,-.335,.026,0xf0d8ba)): c.ball(0,y+Y,h,r,.85,.8,1.3,10,7,'plain',lin(k))
    HY,HZ=-1.075+Y,.718; Q=lambda x,y,z:(x,z+HY,y+HZ)
    ring_loft(c,[(x,y+HZ,z+HY,a,b) for x,y,z,a,b in ((0,-.095,-.011,.112,.135),(0,.016,-.055,.120,.128),(0,.118,-.099,.098,.105),(0,.237,-.154,.076,.080),(0,.322,-.172,.070,.074))],lambda j,x,s:lin(0x7a5230) if s>.6 else cr if s<-.7 else lin(0xb07843),16,'z')
    ring_loft(c,[(x,y+HZ,z+HY,a*.95,b*.95) for x,y,z,a,b in ((0,.244,-.420,.020,.020),(0,.244,-.402,.038,.034),(0,.258,-.355,.047,.045),(0,.300,-.285,.062,.070),(0,.333,-.212,.080,.092),(0,.348,-.143,.074,.084),(0,.334,-.093,.037,.06),(0,.326,-.087,.01,.02))],lambda j,x,s:lin(0x4a3b35) if j<1.6 else lin(0xf2dab6) if s<-.54 else cr if s>.86 and j<4 else lin(0xb17c49),18)
    c.ball(*Q(0,.222,-.350),.040,.9,1.25,.55,12,7,'plain',lin(0xe2c399))
    for s in (1,-1):       # ears held out to the side, a dished leaf shape
        with c.at(*Q(s*.070,.372,-.165),rz=s*14,ry=s*12): c.ball(s*.070,0,0,.080,1.0,.30,.40,12,8,'plain',lin(0xb98a58))
    o=fuse(c.done(),'goatskin',skin('hair'),vox=.0115,it=7,tris=4200,blur=2)
    for s in (1,-1):
        E=Vector(Q(s*.0715,.345,-.248)); d.ball(*E,.0165,.62,1,.85,14,8,'plain',lin(0x4a3322)); d.ball(*(E+Vector((s*.0045,-.001,0))),.0135,.62,1,.85,14,8,'glaze',(.45,.24,.04)); d.ball(*(E+Vector((s*.0098,-.0015,0))),.0072,.5,1.25,.52,10,6,'glaze',(.008,.006,.005)); d.ball(*Q(s*.017,.250,-.4175),.0062,1,.5,.6,8,5,'plain',(.02,.012,.010))
        hn=curve([Q(s*.036,.400,-.180),Q(s*.044,.480,-.150),Q(s*.050,.548,-.085),Q(s*.058,.580,.000),Q(s*.066,.575,.055)],4); d.pipe(hn,[.022*(1-.80*(i/(len(hn)-1))**1.3)*(1+.045*(i%2)) for i in range(len(hn))],10,'horn',(.40,.31,.20))
        d.pipe([Q(s*.006,.238,-.421),Q(s*.020,.236,-.410),Q(s*.033,.238,-.385)],[.0016,.0022,.0012],5,'plain',(.035,.02,.017))
    T=BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons]); R=d.R       # a beard, hair by hair, from the skin of the chin
    for i in range(34):
        x=R.uniform(-.017,.017); y=HY-.315+R.uniform(-.040,.022); h=T.ray_cast(Vector((x,y,HZ+.05)),Vector((0,0,1)),.4)[0]
        if h is None: continue
        L_=R.uniform(.055,.105); d.pipe([(x,y,h.z+.006),(x*.8,y+.010,h.z-L_*.55),(x*.3,y+.004,h.z-L_)],[.0050,.0040,.0008],4,'plain',tuple(v*R.uniform(.75,1.05) for v in lin(0xe0c5a0)),caps=False)
    # a leather collar with its bell, lying on the neck
    n=28; P=[]; cz=HZ+.115
    for i in range(n): a=i/n*math.tau; q=Vector((math.cos(a),math.sin(a),0)); c0=Vector((0,HY-.095,cz-.020*math.sin(a))); h=T.ray_cast(c0+q*.24,-q,.24)[0]; P.append(((h-c0).length if h is not None else .10))
    for _ in range(4): P=[max(P[i],(P[i-1]+P[i]*2+P[(i+1)%n])/4) for i in range(n)]
    P=[(math.cos(i/n*math.tau)*(P[i%n]+.0045),HY-.095+math.sin(i/n*math.tau)*(P[i%n]+.0045),cz-.020*math.sin(i/n*math.tau)) for i in range(n+1)]
    d.pipe(P,.0080,6,'leather',(.75,.5,.38),flat=2.2,caps=False); f=P[int(n*.75)]; b=(0,f[1]-.014,f[2]-.052); d.rev([(0,.040),(.010,.038),(.014,.030),(.017,.006),(.022,-.004),(.019,-.004),(.012,.020),(0,.024)],*b,18,None,'gilt',col=(.60,.36,.09)); d.pipe([(b[0],b[1],b[2]+.036),(b[0],b[1]+.008,b[2]+.052)],.004,5,'iron')
    small(id,[o]+d.done(),size=1024,shelf=448,view=(-1.35,-1.05,.40))
if __name__=='__main__': run({'kingdom-hen':hen((.36,.105,.032),(.56,.23,.055),(.27,.070,.024),(.030,.034,.032),False),'kingdom-pecking-hen':hen((.66,.52,.34),(.74,.58,.36),(.60,.45,.28),(.055,.050,.045),True),'kingdom-goat':goat})
