# The Atlas field robot, the vertical take-off jet and its swivel nozzle, and the water bottle from the desert film
from m_common import *
import struct
from m_modkit import label
SR=os.path.dirname(HERE)+'/src/'
def grabbed(f,paint,drop=(),weld=True):
    """everything from a grabbed file, one object per material, painted with ours"""
    A=load(os.environ['MALL_TMP']+'/'+f); clean(A); bake_in(A); D={}
    for o in A:
        if not o.data.materials or not o.data.materials[0]: continue
        n=o.data.materials[0].name.split('.')[0]; D.setdefault(n,[]).append(o)
    out={}
    for n,obs in D.items():
        if n in drop: [bpy.data.objects.remove(o) for o in obs]; continue
        o=join(obs,n); m=paint.get(n)
        if m is None: print('NOTE no paint for',n,tris(o)); m='x'
        if m in bpy.data.materials: o.data.materials.clear(); o.data.materials.append(bpy.data.materials[m]); 
        for p in o.data.polygons: p.material_index=0
        if weld: bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0003); bm.to_mesh(o.data); bm.free(); act(o); bpy.ops.object.shade_auto_smooth(angle=math.radians(38)) if hasattr(bpy.ops.object,'shade_auto_smooth') else None
        out[n]=o
    return out
def atlas(id):
    painted('ivory',(.74,.70,.61),.38,wear=.35,rust=.08,grime=.28,gh=.9,edge=.005,scale=2.5); painted('ivory2',(.60,.55,.46),.42,wear=.35,rust=.08,grime=.3,gh=.9,edge=.005,scale=2.5); painted('orange',(.80,.20,.018),.36,wear=.4,rust=.08,grime=.25,gh=.9,edge=.005,scale=2.5); painted('graph',(.055,.060,.068),.42,.2,wear=.35,rust=.05,grime=.25,gh=.9,edge=.005,scale=2.5); bare('frame',(.10,.105,.115),.38,.85,rust=.05,grime=.3); bare('framel',(.36,.37,.38),.32,.9,rust=.04,grime=.25); cloth('clothm',(.075,.070,.060)); rubber('rub'); bare('copper',(.52,.23,.09),.3,.95,rust=0,grime=.1); flat('lens',(.03,.10,.13),.08,.3,(.05,.65,.85),.55); flat('lensd',(.010,.013,.016),.08,.3); flat('emit',(.9,.45,.1),.4,0,(1,.45,.08),1); flat('warn',(.75,.03,.02),.4,0,(.9,.05,.02),.6)
    O=grabbed('atlas.glb',dict(armorIvory='ivory',armorIvoryWarm='ivory2',armorOrange='orange',armorGraphite='graph',frame='frame',frameLight='framel',exposedEdge='framel',cloth='clothm',rubber='rub',copper='copper',lens='lens',lensDark='lensd',emitter='emit',warning='warn'),drop=('decal','floorPlate','floorDark','concrete')); obs=list(O.values()); print('NOTE atlas',{n:tris(o) for n,o in O.items()},bounds(obs))
    flat('ink',(.05,.055,.06),.6); lo,hi=bounds(obs); finish(id,obs,size=2048,shelf=608,tris_max=11500,view=(-.75,-1.5,.25),ao=.6,ao_dist=.10)
JP=dict(body='grey',bodyDark='dark',bodyLight='light',panel='panel',glass='canopy',rubber='rub',silver='silver',titanium='titan',hotMetal='hot',blue='blue',blueLight='blue2',purple='purple',green='green',red='red',gold='gold',MeshStandardMaterial='red')
def jetpaint(k=1):
    N.SC=k; e=.02; painted('grey',(.30,.335,.37),.42,.25,wear=.10,rust=0,grime=.35,gh=1.5,edge=e,dust=.12,streak=.35); painted('dark',(.045,.055,.068),.38,.3,wear=.12,rust=0,grime=.2,edge=e,dust=.12); painted('light',(.52,.56,.60),.38,.3,wear=.1,rust=0,grime=.3,edge=e,dust=.1); painted('panel',(.16,.185,.215),.45,.25,wear=.1,rust=0,grime=.25,edge=e,dust=.12); flat('canopy',(.02,.055,.075),.05,.4); rubber('rub'); bare('silver',(.55,.57,.59),.25,.95,rust=0,grime=.2); bare('titan',(.25,.255,.27),.32,.95,rust=.05,grime=.3); bare('hot',(.36,.27,.18),.33,.95,rust=.12,grime=.3); bare('gold',(.60,.36,.10),.25,.95,rust=0,grime=.1)
    for n,c in dict(blue=(.02,.11,.55),blue2=(.06,.28,.80),purple=(.26,.05,.52),green=(.03,.42,.12),red=(.60,.045,.04)).items(): painted(n,c,.35,.25,wear=.2,rust=0,grime=.2,edge=e,dust=.08)
    N.SC=1
def stand(h,r,x=0,y=0,name=None,w=.5,d=.30):
    k=K('st'); k.tex('oak',(1.0,.88,.74)); k.box(x,y,0,w,d,.05,.012); k.set((.60,.60,.62),.25,metal=1) if 0 else None; bare('rod',(.55,.55,.56),.22,.95,rust=0,grime=0); k.mat='rod'; k.c=(1,1,1,1); k.cyl((x,y,.05),(x,y,h),r,seg=14); k.lathe([(r*3.2,.05),(r*2.8,.062),(r*1.2,.075)],x,y,seg=18); return k.build()
def jet(id):
    s=1/7; jetpaint(7); O=grabbed('jet.glb',JP,drop=('orangeGlow','blueGlow')); obs=list(O.values()); print('NOTE jet',{n:tris(o) for n,o in O.items()},bounds(obs)); scale_all(obs,s); bake_in(obs); flatten(obs,Matrix.Rotation(math.radians(JT),4,'Z')); lo,hi=bounds(obs); up=.55; [o.data.transform(Matrix.Translation((0,0,up-float(lo[2])))) for o in obs]; lo,hi=bounds(obs)
    big=max(obs,key=lambda o:tris(o)); st=stand(up+.10,.014,0,.05,w=.62,d=.34); rk_materials(); finish(id,obs+[st],size=2048,shelf=528,tris_max=10600,view=(-1.2,-1.3,.45),ao=.55,ao_dist=.10)
JT=180
def nozzle(id):
    s=1/2.5; jetpaint(2.5); O=grabbed('nozzle.glb',JP,drop=('orangeGlow','blueGlow')); obs=list(O.values())
    k=K('sleeve'); k.c=(1,1,1,1); painted('sleevep',(.030,.032,.036),.5,.4,wear=.1,rust=0,grime=.3); k.mat='sleevep'; a=1.45; p=Vector((0,0,0)); th=a*.2; J_=[]
    for L_,da in ((.65,a*.3),(.82,a*.5)): p=p+Vector((0,-math.sin(th),math.cos(th)))*L_; J_.append((Vector((p.x,-p.z,p.y)),L_)); th+=da
    for c,_ in J_: k.lathe([(max(.001,1.035*math.cos(q)),1.035*math.sin(q)) for q in np.linspace(-math.pi/2,math.pi/2,11)],c.x,c.y,c.z,seg=26)
    obs.append(k.build()); print('NOTE nozzle',{n:tris(o) for n,o in O.items()},bounds(obs)); scale_all(obs,s); bake_in(obs); lo,hi=bounds(obs); up=.62; c=((lo[0]+hi[0])/2,(lo[1]+hi[1])/2); [o.data.transform(Matrix.Translation((-float(c[0]),-float(c[1]),up-float(lo[2])))) for o in obs]; lo,hi=bounds(obs)
    k=K('cradle'); k.tex('oak',(1.0,.88,.74)); L=float(hi[1]-lo[1]); W=float(hi[0]-lo[0]); y0=float(hi[1])-.30; k.box(0,y0-.30,0,W*.9,1.05,.07,.015); bare('rod',(.40,.40,.41),.3,.95,rust=0,grime=0); k.mat='rod'; k.c=(1,1,1,1)
    for y in (y0+.12,): 
        for sx in (-1,1): k.beam((sx*.34,y,.07),(sx*.34,y,float(hi[2])-.52),.05,.05); k.beam((sx*.34,y-.45,.07),(sx*.34,y,.62),.04,.04); k.beam((sx*.34,y,float(hi[2])-.54),(sx*.45,y,float(hi[2])-.54),.05,.05)
    o=k.build(); rk_materials(); finish(id,obs+[o],size=2048,shelf=480,tris_max=8400,view=(-1.3,-1.1,.35),ao=.55,ao_dist=.12)
def glass_mat(id,names=('glass',)):
    for p in (SITE+'get/%s.glb'%id,SITE+'assets/shelf/%s.glb'%id):
        d=open(p,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); rest=d[20+n:]; m=j['materials'][0]; s=json.loads(json.dumps(m)); s['name']=m['name']+'_solid'; [s.pop(q,None) for q in ('alphaMode','alphaCutoff')]; m['alphaMode']='BLEND'; m.pop('alphaCutoff',None); j['materials'].append(s)
        for nd in j['nodes']:
            if 'mesh' in nd and not any(nd['name'].startswith(q) for q in names): [q.__setitem__('material',1) for q in j['meshes'][nd['mesh']]['primitives']]
        b=json.dumps(j,separators=(',',':')).encode(); b+=b' '*(-len(b)%4); o=struct.pack('<4sII',b'glTF',2,20+len(b)+len(rest))+struct.pack('<I4s',len(b),b'JSON')+b+rest; open(p,'wb').write(o)
def bottle(id):
    """the film's own bottle: same outline (half a litre, five grip rings), with water, a cap and a plain label"""
    R,H,n=.0325,.215,.0125; bt,st=H*.68,H*.86; P=[(0,.004),(R*.35,.0025),(R*.7,.0005),(R*.92,0),(R*.985,.0012),(R,.006)]
    for i in range(31): y=.012+(bt-.016)*i/30; u=i/30; f=(u*5)%1; P.append((R-.0018*math.exp(-((f-.5)/.16)**2)-.0012*math.exp(-((u-.5)/.22)**2),y))
    for i in range(1,11): q=i/10; P.append((R+(n-R)*(1-(1-q)**2.2),bt+(st-bt)*q))
    P+=[(n+.0022,st+.0015),(n+.0022,st+.003),(n,st+.004),(n,H)]; seg=30; g=K('glass'); flat('pet',(.62,.80,.86),.06); m=bpy.data.materials['pet']; next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Alpha'].default_value=.26; g.mat='pet'; g.c=(1,1,1,1); g.lathe(P,seg=seg); G=g.build(); k=K('in'); k.c=(1,1,1,1); flat('water',(.22,.47,.55),.06); m=bpy.data.materials['water']; k.mat='water'; lv=.128; W=[(max(0,r-.0012),z+.001) for r,z in P if z<lv]; W+=[(W[-1][0],lv),(0,lv)]; k.lathe(W,seg=24)
    flat('cap',(.02,.16,.42),.4); k.mat='cap'; k.lathe([(n+.0018,st+.0060),(n+.0030,st+.0062),(n+.0030,H+.0005),(n+.0018,H+.002),(0,H+.002)],seg=30); [k.box(math.cos(a)*(n+.0030),math.sin(a)*(n+.0030),st+.0075,.0012,.0012,H-st-.0085,.0002) for a in np.linspace(0,math.tau,24,endpoint=False)]
    flat('lab',(.80,.84,.82),.5); flat('lab2',(.03,.24,.42),.5); flat('lab3',(.80,.42,.16),.5); rr=R+.0005
    def band(z0,z1,mat,d=0): k.mat=mat; k.lathe([(rr+d,z0),(rr+d,z1)],seg=seg)
    band(.058,.106,'lab'); 
    for i in range(seg):                                                                                     # hills and a sun on the label
        a0,a1=i/seg*math.tau,(i+1)/seg*math.tau; h=lambda a:.071+.006*math.sin(a*3)+.004*math.sin(a*5+1); k.mat='lab2'; e=rr+.00025; p=lambda a,z:(math.cos(a)*e,math.sin(a)*e,z); k.poly([p(a0,.058),p(a1,.058),p(a1,h(a1)),p(a0,h(a0))],away=(0,0,.07))
    k.mat='lab3'; e=rr+.0002; q=[(-math.pi/2+math.cos(t)*.24,.090+math.sin(t)*.24*rr) for t in np.linspace(0,math.tau,18,endpoint=False)]; k.poly([(math.cos(a)*e,math.sin(a)*e,z) for a,z in q],away=(0,0,.09)); I=k.build()
    finish(id,[G,I],size=1024,shelf=512,view=(-.6,-1.5,.45),alpha=True,soft=True,parts=True,ao=.3,ao_dist=.02); glass_mat(id)
if __name__=='__main__': run({'atlas-robot':atlas,'vertical-jet':jet,'swivel-nozzle':nozzle,'water-bottle':bottle})
