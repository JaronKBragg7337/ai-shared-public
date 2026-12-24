# Heartbeat TV: the two probes with their messages, the news truck, the dishes and the props of the episodes
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
import random; TX='C:/Users/lilli/AI-Shared/projects/heartbeat-tv/'; PT=TX+'pioneer-episode/space/tex/'; VT=TX+'voyager-episode/space/tex/'
C0=dict(letters=0,flank=0,stand=.45)
def pic(name,img,tint=(1,1,1),rough=.5,metal=0,scale=1,box=False,glow=0):
    m=mat(name,tint,rough,metal); nt=m.node_tree; b=prin(m); t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img,check_existing=True)
    if box: t.projection='BOX'; t.projection_blend=.2; c=nt.nodes.new('ShaderNodeTexCoord'); g=nt.nodes.new('ShaderNodeMapping'); g.inputs['Scale'].default_value=(scale,)*3; nt.links.new(c.outputs['Object'],g.inputs[0]); nt.links.new(g.outputs[0],t.inputs[0])
    x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(*tint,1); nt.links.new(t.outputs[0],x.inputs[6]); nt.links.new(x.outputs[2],b.inputs['Base Color'])
    if glow: nt.links.new(x.outputs[2],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=glow
    return m
def dress(A,table):
    for o in A:
        k=next((k for k in sorted(table,key=len,reverse=True) if k in o.name),None)
        if k is None: print('DBG no look for',o.name); continue
        o.data.materials.clear(); o.data.materials.append(table[k]); [setattr(p,'material_index',0) for p in o.data.polygons]
    return A
def thin(o,r):
    bpy.context.view_layer.update(); act(o); d=o.modifiers.new('d','DECIMATE'); d.ratio=r; bpy.ops.object.modifier_apply(modifier='d'); soft(o)
def named(A,s): return [o for o in A if s in o.name]
# ---- engravings drawn as real thin shapes, from the episode's own drawings, so they stay sharp up close
class Engrave:
    def __init__(s,asp): s.v=[]; s.f=[]; s.asp=asp; s.fat=1   # own space: x 0..1 right, y 0..1 down (y counted in heights); asp = height/width
    def pt(s,x,y): return (x-.5,(.5-y)*s.asp)
    def quad(s,q): i=len(s.v); s.v+=q; s.f.append(tuple(range(i,i+len(q))))
    def line(s,a,b,w):
        a=Vector(s.pt(*a)); b=Vector(s.pt(*b)); d=(b-a); d=d/max(d.length,1e-9); n=Vector((-d.y,d.x))*w*s.fat/2; s.quad([a-n,b-n,b+n,a+n])
    def path(s,P,w):
        P=[Vector(s.pt(*p)) for p in P]; N=[]
        for i in range(len(P)): d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); N.append(Vector((-d.y,d.x))*w*s.fat/2)
        for i in range(len(P)-1): s.quad([P[i]-N[i],P[i+1]-N[i+1],P[i+1]+N[i+1],P[i]+N[i]])
    def ring(s,c,r,w,seg=40):
        w*=s.fat
        c=Vector(s.pt(*c)); A=[c+Vector((math.cos(i/seg*math.tau),math.sin(i/seg*math.tau)))*1 for i in range(seg)]
        for i in range(seg): u=A[i]-c; v=A[(i+1)%seg]-c; s.quad([c+u*(r-w/2),c+u*(r+w/2),c+v*(r+w/2),c+v*(r-w/2)][::1])
    def disc(s,c,r,seg=14): c=Vector(s.pt(*c)); s.quad([c+Vector((math.cos(i/seg*math.tau),math.sin(i/seg*math.tau)))*r for i in range(seg)])
    def build(s,width,M,m,name='letters'):
        """first face = the colour patch, a square laid on the first drawn shape"""
        me=bpy.data.meshes.new(name); V=[(p[0]*width,p[1]*width,0) for p in s.v]; F=[f if sum((V[f[i]][0]*V[f[(i+1)%len(f)]][1]-V[f[(i+1)%len(f)]][0]*V[f[i]][1]) for i in range(len(f)))>0 else f[::-1] for f in s.f]; n=len(V); q=width*.012; V+=[(-q*.0,0,0),(q,0,0),(q,q,0),(0,q,0)]; me.from_pydata(V,[],[(n,n+1,n+2,n+3)]+list(F)); me.update(); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); hide_dot(o); o.data.transform(M); o.data.materials.append(m); o.data.uv_layers.new(name='uv'); return o
def plaque_art(fat=1):
    e=Engrave(2672/4096); e.fat=fat; lw=.0040; S=1/1.533; m=.025; e.asp=2672/4096
    e.disc((.31,.43),.0125,16)
    a=[(m,m*1.53),(1-m,m*1.53),(1-m,1-m*1.53),(m,1-m*1.53)]; [e.line(a[i],a[(i+1)%4],.0016) for i in range(4)]
    for c in((.05,.08),(.95,.08),(.05,.92),(.95,.92)): e.ring(c,.008,.003,20)
    cx,cy=.31,.43
    for ang,L in[(12,.20),(40,.12),(73,.17),(105,.09),(140,.15),(166,.22),(200,.11),(228,.16),(262,.13),(300,.19),(330,.10)]:
        t=math.radians(ang); b=(cx+L*math.cos(t),cy-L*math.sin(t)*1.533); e.line((cx,cy),b,.0032); e.disc(b,.0042,10)
    e.line((cx,cy),(.62,cy),.0028); sx,sy=.79,.40
    e.path([(sx+.13*math.cos(math.radians(d)),sy-.16+.14*math.sin(math.radians(d))) for d in range(200,341,10)],.0022); e.line((sx-.12,sy-.21),(sx+.12,sy-.21),.0032)
    H=[(sx+.05*math.cos(math.radians(d)),sy-.13+.05*1.533*math.sin(math.radians(d))) for d in range(0,361,60)]; [e.line(H[i],H[i+1],.0018) for i in range(6)]
    e.line((sx-.05,sy-.13),(sx-.16,sy-.05),.0026); e.line((sx+.05,sy-.13),(sx+.17,sy-.07),.0026)
    def fig(x0,h,wave):
        hy=.86-h; hr=h*.075; e.ring((x0,hy+hr*1.533),hr,lw,28); neck=hy+2*hr*1.533; sh=neck+h*.06; hip=neck+h*.42; foot=.86; e.line((x0,neck),(x0,hip),lw); e.line((x0-h*.11,sh),(x0+h*.11,sh),lw); e.line((x0-h*.11,sh),(x0-h*.15,sh+h*.30),lw)
        if wave: e.line((x0+h*.11,sh),(x0+h*.20,sh-h*.18),lw); e.line((x0+h*.20,sh-h*.18),(x0+h*.18,sh-h*.30),lw)
        else: e.line((x0+h*.11,sh),(x0+h*.15,sh+h*.30),lw)
        e.line((x0,hip),(x0-h*.08,foot),lw); e.line((x0,hip),(x0+h*.08,foot),lw)
    fig(.72,.44,True); fig(.84,.40,False); py=.93; xs=[.115+i*.056 for i in range(10)]; rs=[.016,.004,.006,.006,.005,.012,.011,.008,.008,.004]
    for x,r in zip(xs,rs): e.ring((x,py),r,.003,24 if r>.007 else 14)
    P=[(xs[3]+(xs[-1]+.05-xs[3])*t,py-.012-.11*math.sin(t*math.pi*.62)) for t in np.linspace(0,1,18)]; e.path(P,.0020); x,y=P[-1]; e.quad([Vector(e.pt(x+.012,y-.004)),Vector(e.pt(x-.004,y-.012)),Vector(e.pt(x-.002,y+.006))]); return e
def record_art(fat=1):
    e=Engrave(1); e.fat=fat; c=.5; k=1/2048; X=.62*c; e.disc((X,.71),22*k,14); w=12*k
    e.ring((X,X),260*k,w,56); e.ring((X,X),60*k,w,28); e.line((X+120*k,X-280*k),(X+330*k,X+40*k),14*k)
    for i,L in enumerate((240,150,200,120,260,170,140,210,110,190)): a=math.radians(i*36+7); e.line((X,.71),(X+L*k*math.cos(a),.71+L*k*math.sin(a)),10*k)
    for i in range(5): e.line((c*1.2,c*.45+i*90*k),(c*1.75,c*.45+i*90*k),8*k)
    e.ring((c*1.4,c*1.45),90*k,w,32); e.ring((c*1.62,c*1.45),90*k,w,32); return e
def grooves(p,S=1536):
    """a picture of a gold record: fine rings, wider gaps between the tracks"""
    _py(f'''
import numpy as np; from PIL import Image
S={S}; y,x=np.mgrid[0:S,0:S]; r=np.hypot(x-S/2+.5,y-S/2+.5)/(S/2); a=np.arctan2(y-S/2,x-S/2); rng=np.random.default_rng(3); t=np.sort(rng.uniform(.40,.95,14)); g=.90+.07*np.sin(r*S/2*1.35)+.05*np.sin(r*S/2*.31+1)
for q in t: g=np.where(abs(r-q)<.0045,1.04,g)
g=np.where((r<.37)|(r>.965),1.0,g); sh=1+.10*np.cos(2*a+.9)+.05*np.cos(4*a); g=g*sh; C=np.stack([g*.86,g*.60,g*.23],-1); Image.fromarray((np.clip(C,0,1)**(1/2.2)*255).astype('uint8')).save(r"{p}")
''') if False else None
    import subprocess; code=f'''
import numpy as np; from PIL import Image
S={S}; y,x=np.mgrid[0:S,0:S]; r=np.hypot(x-S/2+.5,y-S/2+.5)/(S/2); a=np.arctan2(y-S/2,x-S/2); rng=np.random.default_rng(3); t=np.sort(rng.uniform(.40,.95,14)); g=.90+.08*np.sin(r*S/2*.9)+.05*np.sin(r*S/2*.21+1)
for q in t: g=np.where(abs(r-q)<.0055,1.08,g)
g=np.where((r<.37)|(r>.965),1.0,g); sh=1+.10*np.cos(2*a+.9)+.05*np.cos(4*a); g=g*sh; C=np.stack([g*.86,g*.60,g*.23],-1); Image.fromarray((np.clip(C,0,1)**(1/2.2)*255).astype("uint8")).save(r"{p}")
'''; subprocess.run(['python','-c',code],check=True); return p
GOLD=(.86,.58,.20)
def probe_looks():
    return dict(DishFront=mat('dish',(.86,.86,.84),.5),DishBack=mat('dishb',(.66,.66,.64),.55),Metal=mat('metal',(.60,.60,.62),.35,.9),Feed=mat('feed',(.82,.82,.80),.5),MLI=pic('mli',PT+'T_MLI.png',(1,.72,.32),.32,.85,2.2,True),Dark=mat('dark',(.028,.028,.033),.5),Louver=mat('louver',(.85,.85,.87),.22,.9),Boom=mat('boom',(.46,.46,.46),.4,.6),RTGCore=mat('rtgc',(.19,.19,.20),.4,.6),RTG=mat('rtg',(.115,.115,.125),.45,.5),Plaque=mat('plaque',GOLD,.36,.5))
def pose(A,f,at,roll,tip,high,s,body=(-.36,0,0)):
    """the dish looks up, the message looks at the visitor (tip<0: a little down at him); at = the middle of the message, high = how high it hangs. Gives the post's top"""
    x=Vector((1,0,0)); f=Vector(f); a=math.radians(roll); u=x*math.cos(a)+f.cross(x)*math.sin(a); t=math.radians(tip); up=u*math.cos(t)+f*math.sin(t); fw=f*math.cos(t)-u*math.sin(t); rt=(-fw).cross(up); R=Matrix((rt,-fw,up)).to_4x4(); b=R@(Vector(body)*s); h=R@(Vector(at)*s); T=Matrix.Translation((-b.x,-b.y,high-h.z)); move(A,T@<email>(s,4)); lo,hi=bounds(A); print('DBG pose',[round(v,2) for v in lo],[round(v,2) for v in hi]); return b.z+high-h.z
def pioneer(kind):
    def f(id):
        A=bring('pioneer',0); A=dress(A,probe_looks()); 
        for o in A:
            if 'Dish' in o.name: thin(o,.30)
            if 'RTGCore' in o.name: thin(o,.6)
        q=named(A,'Plaque')[0]; V=[v.co.copy() for v in q.data.vertices]; c=sum(V,Vector())/len(V); lo,hi=bounds([q]); print('DBG plaque',lo,hi)
        # the plaque lies in its own x (15 cm) and z (23 cm), facing -y; writing runs along z, up is towards the dish (+x)
        n=Vector((0,-1,0)); up=Vector((1,0,0)); rt=up.cross(n); M=Matrix((rt,up,n)).transposed().to_4x4(); M.translation=Vector((c.x,lo.y,c.z))+n*.004
        k=K('plate'); k.set(GOLD,.36,.5); o=k; k.box(0,0,-.005,.236,.156,.006,.002); o=k.build(); rk_materials(); o.data.transform(M); A.remove(q); bpy.data.objects.remove(q); A.append(o)
        A.append(plaque_art(1.35).build(.229,<email>((0,0,.0021)),mat('cut',(.055,.030,.010),.7),'letters'))
        at=(-.11,-.735,0); f_=(0,-1,0)
        if kind=='real': z=pose(A,f_,at,0,-4,1.62,1); A+=mount(z,1); finish(id,A,size=2048,shelf=1024,ao=.45,ao_dist=.4,view=(-.8,-1.5,.45),boost={**C0,'plate':2.5,'PIO_Boom':.4},uv_angle=60,centre=False,bits=17,zoom=2.0,look=(.44,.62,.5))
        else: z=pose(A,f_,at,0,-4,1.12,.34); A+=mount(z,.34,'PIONEER','CARRIES A PLAQUE  1:3'); finish(id,A,size=1024,shelf=512,ao=.45,ao_dist=.15,view=(-.8,-1.5,.45),boost={**C0,'plate':2.5,'PIO_Boom':.4},centre=False,bits=16,zoom=1.7,look=(.44,.62,.5))
    return f
def mount(z,s,title=None,sub=''):
    """one steel post from a round foot up into the middle of the probe's body (z)"""
    k=K('stand')
    if title: r=.27; k.tex('oak',(.30,.19,.125)); k.lathe([(0,0),(r-.006,0),(r,.006),(r,.075),(r-.008,.085),(0,.085)],seg=48); k.set((.60,.61,.63),.27,1); k.cyl((0,0,.084),(0,0,z),.015,seg=16); k.cyl((0,0,.084),(0,0,.10),.035,.026,seg=24)
    else: k.set((.10,.105,.115),.45,.4); k.lathe([(0,0),(.95,0),(1.0,.02),(1.0,.05),(.9,.075),(.24,.11),(.16,.20),(0,.20)],seg=56); k.set((.42,.43,.45),.35,.9); k.cyl((0,0,.15),(0,0,z),.075,.06,seg=24)
    o=k.build(); rk_materials(); out=[o]
    if title:   # a small brass-lettered block in front of the foot
        k=K('stand'); w=.60; k.tex('oak',(.30,.19,.125)); k.prism([(-.30,0),(-.20,0),(-.20,.075),(-.30,.028)],-w/2,w/2) if False else k.box(0,-.305,0,w,.09,.075,.006); q=k.build(); rk_materials(); out.append(q); br=mat('brass',(.80,.58,.22),.26,1); sm=mat('pale',(.72,.63,.50),.5)
        out+=[hide_dot(words(title,.052,side(-w/2+.02,-.3512,.040,'-y'),br,'letters','LEFT',wide=w*.44)),hide_dot(words(sub,.030,side(w/2-.02,-.3512,.040,'-y'),sm,'letters','RIGHT',res=1,bold=False,wide=w*.46))]
    return out
def voyager(kind):
    def f(id):
        A=bring('voyager',0); L=probe_looks(); black=mat('blanket',(.050,.048,.050),.42,.15); L.update(Bay=black,MLI=black,Deck=mat('deck',(.30,.30,.31),.5,.4),MagBoom=mat('mag',(.62,.60,.55),.45,.4),RecordRim=mat('rim',(.80,.55,.20),.3,.6),Record=mat('rec',GOLD,.32,.55),Struct=mat('struct',(.52,.52,.53),.4,.7),DishFront=mat('dish',(.88,.88,.86),.45)); A=dress(A,L)
        for o in A:
            if 'Dish' in o.name: thin(o,.15 if kind=='real' else .2)
            elif 'MagBoom' in o.name or 'Struct' in o.name: thin(o,.6 if 'Struct' in o.name else .8)
            elif 'RTGCore' in o.name: thin(o,.55)
        q=next(o for o in A if o.name.startswith('VOY_Record') and 'Rim' not in o.name); lo,hi=bounds([q]); c=(lo+hi)/2; print('DBG record',lo,hi)
        n=Vector((0,0,1)); up=Vector((1,0,0)); rt=up.cross(n); M=Matrix((rt,up,n)).transposed().to_4x4(); M.translation=Vector((c.x,c.y,hi.z))+n*.004
        A.append(record_art(1.4).build(.31,M,mat('cut',(.13,.068,.018),.6),'letters')); q.name='disc'
        at=(-.38,0,.935); f_=(0,0,1)
        if kind=='real': z=pose(A,f_,at,12,-25,2.25,1); A+=mount(z,1); finish(id,A,size=2048,shelf=640,ao=.45,ao_dist=.4,view=(-.7,-1.5,.4),boost={**C0,'disc':1.6,'VOY_MagBoom':.35,'VOY_Boom':.5},uv_angle=60,centre=False,bits=16,zoom=2.7,look=(.74,.40,.55))
        else: z=pose(A,f_,at,12,-22,1.35,.2); A+=mount(z,.2,'VOYAGER','CARRIES THE GOLDEN RECORD  1:5'); finish(id,A,size=1024,shelf=512,ao=.45,ao_dist=.15,view=(-.7,-1.5,.4),boost={**C0,'disc':2.5,'VOY_MagBoom':.35},centre=False,bits=16,zoom=1.9,look=(.72,.42,.52))
    return f
def record(id):
    rec=pic('grooves',grooves(os.environ['MALL_TMP']+'/groove.png'),(1,1,1),.26,.7); gold=mat('gold',GOLD,.30,.6); rim=mat('rim',(.78,.52,.18),.28,.7); cut=mat('cut',(.12,.062,.016),.6); lab=mat('lab',(.80,.55,.20),.35,.5); ink=mat('ink',(.10,.05,.015),.6); out=[]
    k=K('stand'); k.tex('oak',(.30,.19,.125)); k.box(0,0,0,.76,.26,.05,.008); k.box(-.18,.028,.05,.30,.035,.018,.004); k.box(.19,.028,.05,.30,.035,.018,.004); k.set((.60,.61,.63),.27,1)
    for x in(-.18,.19): k.cyl((x,.085,.045),(x,.105,.28),.006,seg=10); k.box(x,-.002,.05,.20,.008,.030,.002)
    out.append(k.build()); rk_materials()
    def disc(R,t,name,m,M,edge,uvpic=False,seg=72):
        me=bpy.data.meshes.new(name); V=[];F=[];U=[]
        for i in range(seg): a=i/seg*math.tau; V.append((R*math.cos(a),R*math.sin(a),t))
        F.append(tuple(range(seg))); V+=[(x,y,0) for x,y,z in V[:seg]]; F.append(tuple(range(2*seg-1,seg-1,-1))); F+=[(i,i+seg,(i+1)%seg+seg,(i+1)%seg) for i in range(seg)]; me.from_pydata(V,[],F); u=me.uv_layers.new(name='uv')
        for l in me.loops: c=me.vertices[l.vertex_index].co; u.data[l.index].uv=(.5+c.x/R/2,.5+c.y/R/2)
        me.materials.append(m); me.materials.append(edge); [setattr(p,'material_index',0 if p.index==0 else 1) for p in me.polygons]; me.transform(M); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); soft(o); return o
    def lean_(x,R): return Matrix.Translation((x,.020,.068))@Matrix.Rotation(math.radians(-14),4,'X')@Matrix.Translation((0,0,R))@Matrix.Rotation(math.pi/2,4,'X')
    # the cover, engraved
    R=.165; M=lean_(-.18,R); k=K('rim'); k.set((.78,.52,.18),.28,.7); k.lathe([(R-.010,0),(R,0),(R,.012),(R-.003,.014),(R-.010,.014)],seg=72); o=k.build(); rk_materials(); o.data.transform(M); out.append(o); out.append(disc(R-.009,.010,'cover',gold,M,gold)); out.append(record_art().build(.31,<email>((0,0,.0104)),cut,'letters'))
    # the record itself
    R=.1525; M=lean_(.19,R); out.append(disc(R,.004,'record',rec,M,rim)); out.append(disc(.056,.0044,'label',lab,M,lab,seg=48)); k=K('hole'); k.set((.03,.02,.012),.6); k.cyl((0,0,.0042),(0,0,.0047),.0042,seg=18); o=k.build(); rk_materials(); o.data.transform(M); out.append(o); T=lambda y:<email>((0,y,.0047))
    for t,s,y in(('THE SOUNDS',.0135,.026),('OF EARTH',.0135,-.022),('SIDE 1',.0075,-.040)): out.append(hide_dot(words(t,s,T(y),ink,'letters',res=1)))
    br=mat('brass',(.80,.58,.22),.26,1); sm=mat('pale',(.86,.78,.64),.5)
    out+=[hide_dot(words('THE GOLDEN RECORD',.030,side(-.355,-.1312,.026,'-y'),br,'letters','LEFT')),hide_dot(words('FLEW ON VOYAGER 1 AND 2, 1977',.0165,side(.355,-.1312,.026,'-y'),sm,'letters','RIGHT',res=1,bold=False))]
    finish(id,out,size=1024,shelf=512,ao=.5,ao_dist=.06,view=(-.35,-1.6,.42),boost={**C0,'record':1.7,'cover':.8,'label':.6,'rim':.6,'hole':1})
def plaque(id):
    out=[]; k=K('stand'); k.tex('oak',(.30,.19,.125)); k.box(0,0,0,.34,.15,.045,.007); k.box(0,.018,.045,.26,.030,.012,.003); k.set((.60,.61,.63),.27,1); k.cyl((-.07,.055,.04),(-.07,.075,.17),.005,seg=10); k.cyl((.07,.055,.04),(.07,.075,.17),.005,seg=10); k.box(0,-.0,.045,.16,.006,.020,.002); out.append(k.build()); rk_materials()
    M=Matrix.Translation((0,.012,.058))@Matrix.Rotation(math.radians(-14),4,'X')@Matrix.Translation((0,0,.0765))@Matrix.Rotation(math.pi/2,4,'X'); k=K('plate'); k.set(GOLD,.33,.55); k.box(0,0,0,.2286,.1524,.0035,.0008)
    for x,y in((-.45,.42),(.45,.42),(-.45,-.42),(.45,-.42)): k.set((.55,.40,.16),.4,.6); k.cyl((x*.2286,y*.1524,.0034),(x*.2286,y*.1524,.0046),.0019,seg=10)
    o=k.build(); rk_materials(); o.data.transform(M); out.append(o); out.append(plaque_art().build(.2286,<email>((0,0,.0038)),mat('cut',(.055,.030,.010),.7),'letters')); br=mat('brass',(.80,.58,.22),.26,1); sm=mat('pale',(.86,.78,.64),.5)
    out+=[hide_dot(words('THE PIONEER PLAQUE',.0185,side(-.158,-.0762,.029,'-y'),br,'letters','LEFT')),hide_dot(words('FLEW ON PIONEER 10 AND 11',.0095,side(-.158,-.0762,.0125,'-y'),sm,'letters','LEFT',res=1,bold=False)),hide_dot(words('1972  1973',.0095,side(.158,-.0762,.0125,'-y'),sm,'letters','RIGHT',res=1,bold=False))]
    finish(id,out,size=512,shelf=256,ao=.5,ao_dist=.04,view=(-.3,-1.6,.42),boost=C0)
def livery(y,face,M_):
    """the side of the truck drawn as shapes: panel x from -3.30 to .95, z .60 to 3.00, the writing reads left to right from outside"""
    W,H=4.25,2.40; Q=side(0,0,0,'-y') if face=='-y' else side(0,0,0,'+y'); x0=-1.175; o=[]; blue=mat('hbnblue',(.008,.045,.40),.35); red=mat('hbnred',(.62,.007,.018),.35); ink=mat('hbnink',(.014,.018,.026),.4); wh=mat('hbnwhite',(.90,.90,.90),.35); grey=mat('hbngrey',(.06,.07,.09),.4); s=1 if face=='-y' else -1
    def at(u,v,d=.004): return side(x0+s*(u-.5)*W,y-s*d,3.0-v*H,face)
    def poly(P,m,d=.003):
        me=bpy.data.meshes.new('letters'); V=[at(u,v,d).translation for u,v in P]; me.from_pydata([tuple(p) for p in V],[],[tuple(range(len(P)))]); me.update(); 
        if me.polygons[0].normal.y*(-s)<0: me.flip_normals()
        q=bpy.data.objects.new('letters',me); bpy.context.scene.collection.objects.link(q); me.materials.append(m); me.uv_layers.new(name='uv'); o.append(q)
    poly([(0,.530),(1,.605),(1,.680),(0,.605)],blue); poly([(0,.612),(1,.687),(1,.768),(0,.693)],red); poly([(.742,.118),(.928,.118),(.928,.225),(.742,.225)],red)
    o.append(hide_dot(words('HBN',.80,at(.078,.352),blue,'letters','LEFT',res=3))); o.append(hide_dot(words('HEARTBEAT',.245,at(.428,.300),ink,'letters','LEFT',res=2))); o.append(hide_dot(words('NEWS',.245,at(.428,.410),red,'letters','LEFT',res=2))); o.append(hide_dot(words('LIVE',.225,at(.835,.171,.007),wh,'letters'))); o.append(hide_dot(words('heartbeatobservatory.com',.150,at(.073,.850),grey,'letters','LEFT',res=1))); return o
def truck(rocket):
    def f(id):
        A=bring('truck',0); P=mat('paint',(.80,.81,.83),.28); A=dress(A,dict(Livery=P,White=P,Rear=P,Trim=mat('trim',(.26,.26,.28),.3,.7),Glass=mat('glass',(.012,.016,.020),.05,.2),Tire=mat('tire',(.022,.022,.022),.85),Metal=mat('chrome',(.72,.72,.74),.2,.95),Dark=mat('plastic',(.035,.035,.04),.5),Lamp=mat('lamp',(1,.95,.85),.3,0,.6),Tail=mat('tail',(.75,.02,.015),.3,0,.25),RocketBody=mat('rw',(.86,.86,.86),.25,.1),RocketRed=mat('rr',(.62,.03,.035),.3),Strap=mat('strap',(.02,.02,.02),.6),Nozzle=mat('noz',(.16,.14,.12),.35,.9)))
        if not rocket:
            for o in list(A):
                if any(t in o.name for t in('Rocket','Strap','Nozzle')): A.remove(o); bpy.data.objects.remove(o)
            A=prune(A,lambda a,b,o:'Metal' in o.name and (a[0]+b[0])/2<-3.32)
        A+=livery(-1.150,'-y',None)+livery(1.150,'+y',None); red=mat('hbnred2',(.62,.007,.018),.35); blue=mat('hbnblue2',(.008,.045,.40),.35)
        A.append(hide_dot(words('HBN',.42,Matrix.Translation((-3.306,0,2.62))@Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'),blue,'letters')))
        # doors, handles, wheel hubs and a rain gutter: the film model never needed them
        k=K('extra'); k.set((.30,.31,.33),.35,.6)
        for s in(-1,1):
            for x in(1.02,2.05): k.box(x,s*1.118,.80,.012,.012,1.35)
            k.set((.05,.05,.055),.4); k.box(1.20,s*1.128,1.45,.17,.03,.035,.008); k.set((.30,.31,.33),.35,.6); k.box(-1.17,s*1.156,2.985,4.26,.03,.03,.006)
            for x in(-2.40,2.15):
                k.set((.62,.63,.65),.25,.9); k.cyl((x,s*1.10,.42),(x,s*1.135,.42),.20,.17,seg=20); k.set((.10,.10,.11),.5,.5)
                for i in range(6): a=i*math.tau/6; k.cyl((x+.11*math.cos(a),s*1.12,.42+.11*math.sin(a)),(x+.11*math.cos(a),s*1.142,.42+.11*math.sin(a)),.018,seg=6)
        if not rocket:
            k.set((.30,.31,.33),.35,.6); k.box(-3.312,0,.70,.014,.014,2.2); [k.box(-3.312,s*1.0,.70,.014,.014,2.2) for s in(-1,1)]; k.box(-3.312,0,.70,.014,2.0,.014); k.box(-3.312,0,2.30,.014,2.0,.014); k.set((.55,.56,.58),.25,.9); [k.box(-3.325,s*.09,1.30,.03,.022,.30,.006) for s in(-1,1)]
        A.append(k.build()); rk_materials(); print('DBG tires',[ (I and [round(float(v),2) for v in (a+b)/2]) for I,a,b in isles(next(o for o in A if 'Tire' in o.name))][:6]); move(A,Matrix.Rotation(-math.pi/2,4,'Z')); A=cull(A,keep=('letters',)); finish(id,A,size=1024,shelf=512,ao=.6,ao_dist=.4,view=(-1.35,-1.1,.45),boost={**C0,'TRK_Glass':.6})
    return f
def roofdish(id):
    A=bring('roofdish',0); W=mat('white',(.84,.84,.83),.4); A=dress(A,dict(Dish=W,Metal=mat('metal',(.42,.43,.45),.4,.7))); [thin(o,.35) for o in A if 'Dish' in o.name]; move(A,Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Rotation(math.radians(-28),4,'Y')); lo,hi=bounds(A); move(A,Matrix.Translation((0,0,.62-lo.z))); lo,hi=bounds(A); k=K('mast'); k.set((.40,.41,.43),.4,.7); k.cyl((0,0,0),(0,0,.95),.028,seg=16); k.box(0,0,0,.34,.34,.012,.003); [k.beam((sx*.15,sy*.15,.012),(0,0,.30),.02,.02) for sx in(-1,1) for sy in(-1,1)]; [k.cyl((sx*.14,sy*.14,.01),(sx*.14,sy*.14,.028),.011,seg=6) for sx in(-1,1) for sy in(-1,1)]; k.set((.02,.02,.02),.6); k.tube([(0,.03,.92),(.03,.05,.6),(.02,.05,.25),(.08,.10,.03),(.16,.16,.014)],.005,6); A.append(k.build()); rk_materials(); finish(id,A,size=512,shelf=256,ao=.5,ao_dist=.2,view=(-.9,-1.5,.35))
def prop(which):
    def f(id):
        A=bring('props',0); keep={'cup':('PROP_Cup','PROP_Coffee','PROP_CupRed'),'paper':('PROP_Paper',),'ball':('PROP_Ball',)}[which]
        for o in list(A):
            if not any(o.name.startswith(q) for q in keep): A.remove(o); bpy.data.objects.remove(o)
        A=dress(A,dict(PROP_Cup=mat('cup',(.86,.86,.84),.2),PROP_CupRed=mat('cupred',(.62,.03,.035),.3),PROP_Coffee=mat('coffee',(.045,.018,.008),.08),PROP_Paper=pic('paper',PT+'T_Paper.png',(1,1,1),.85),PROP_Ball=pic('paper',PT+'T_Paper.png',(1,1,1),.85)))
        if which=='cup': shift([o for o in A if 'Coffee' in o.name],0,0,.013)
        if which=='ball':
            for o in A:
                for l in o.data.uv_layers.active.data: l.uv.x=1-l.uv.x   # the film model wears its front page back to front
            [thin(o,.42) for o in A]
        if which=='paper': move(A,Matrix.Rotation(math.pi/2,4,'Y'))
        finish(id,A,size=512,shelf=256,ao=.55,ao_dist=.03,view=(-.8,-1.4,.8))
    return f
def canberra(id):
    A=bring('canberra',0)
    for o in list(A):
        if any(t in o.name for t in('Ground','Hill','Building','Windows')): A.remove(o); bpy.data.objects.remove(o)
    A=dress(A,dict(CDS_Dish=mat('dish',(.88,.88,.87),.45),CDS_DishBack=mat('dishb',(.70,.70,.70),.5),CDS_Concrete=mat('conc',(.52,.50,.47),.85),CDS_Steel=mat('steel',(.62,.63,.65),.4,.5))); [thin(o,.42) for o in A if 'CDS_Dish' in o.name]; move(A,Matrix.Rotation(-math.pi/2,4,'Z')); lo,hi=bounds(A); print('DBG canb',lo,hi); size_to(A,1/38); S=onboard(A,'DEEP SPACE DISH','70 METRES ACROSS  1:38'); finish(id,A+S,size=1024,shelf=512,ao=.55,ao_dist=.12,view=(-1.1,-1.4,.3),boost=C0)
def drone(id):
    A=bring('drone',0); P=np.array([v.co[:] for o in A for v in o.data.vertices]); c=P.mean(0); w,v=np.linalg.eigh(np.cov((P-c).T)); n=Vector(v[:,0]); n=n if n.z>0 else -n; x=Vector((1,0,0)); x=(x-n*x.dot(n)).normalized(); y=n.cross(x); move(A,Matrix((x,y,n)).to_4x4()@Matrix.Translation(-Vector(c)))
    M={k:m for k,m in dict(carbon=mat('carbon',(.030,.031,.034),.42,.2),motor=mat('motor',(.55,.24,.05),.3,.8),prop=mat('prop',(.70,.72,.74),.35),plate=mat('plate2',(.055,.058,.064),.5,.2)).items()}
    for o in A:
        o.data.materials.clear(); [o.data.materials.append(m) for m in M.values()]
        for I,a,b in isles(o):
            d=sorted(b-a); q='motor' if len(I)>40 else 'prop' if d[0]<.012 and d[2]>.07 and len(I)<=12 and max(abs(a+b)/2)>.05 else 'carbon'; [setattr(o.data.polygons[i],'material_index',list(M).index(q)) for i in I]
    lo,hi=bounds(A); print('DBG drone',lo,hi); k=K('kit'); z=hi.z*.35
    k.set((.80,.16,.05),.5); k.box(0,.0,z-.002,.030,.062,.020,.003); k.set((.02,.02,.022),.7); k.box(0,0,z-.003,.033,.014,.023,.002)   # battery and its strap
    k.set((.02,.02,.022),.4); k.box(0,-.050,z-.034,.022,.016,.022,.003); k.set((.01,.012,.02),.05,.3); k.cyl((0,-.057,z-.023),(0,-.064,z-.023),.007,seg=14)   # the little camera
    k.set((.02,.02,.022),.6); k.tube([(.008,.05,z+.004),(.016,.066,z+.03),(.012,.078,z+.062)],.0016,6); o=k.build(); rk_materials(); A.append(o); finish(id,A,size=512,shelf=256,ao=.5,ao_dist=.03,view=(-1,-1.3,.9))
if __name__=='__main__': run({
 'tv-voyager-probe':voyager('model'),'tv-voyager-real':voyager('real'),'tv-golden-record':record,
 'tv-pioneer-probe':pioneer('model'),'tv-pioneer-real':pioneer('real'),'tv-pioneer-plaque':plaque,
 'tv-news-truck':truck(False),'tv-news-truck-rocket':truck(True),'tv-roof-dish':roofdish,'tv-coffee-cup':prop('cup'),'tv-paper-page':prop('paper'),'tv-paper-ball':prop('ball'),'tv-canberra-dish':canberra,'tv-inventor-drone':drone})
