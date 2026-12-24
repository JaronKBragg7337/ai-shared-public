# shared by the m_*.py scripts (job "motors"): the list, loading, painted-in-Blender surfaces (all ours, no pictures from elsewhere)
import sys,os,time,math,json,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import shelf; from w_common import *
from shelf import *
JOB=os.path.dirname(HERE)+'/stock/motors.json'; CC0='https://creativecommons.org/publicdomain/zero/1.0/'
ROUGH.update({'stackside':.85,'stackend':.85,'gravel':.95,'asphalt':.95,'grass':.97,'mud':.95,'leaves':.95}); TILE.update({'stackside':1.2,'stackend':1.2,'mud':2.0,'grass':2.0,'leaves':2.0})
WORLDS={'The Road':'/road/harvest/','Last Light':'/games/last-light/','Render studio kits':'/render/','Asset pack: ModKit':'/lab/northstar-addressable-world/','Spectral GT-RS':None,'Rustfall':'/games/rustfall/','Atlas Field Unit':None,'Air Vehicles':None,'Race team scans':None,'Render studio film':'/render/'}
def item(id,world,name,what,kind,maker='Heartbeat Observatory',share=True,big=False,source='',license='CC0 1.0',license_url=CC0,**kw):
    J=json.load(open(JOB,encoding='utf8')) if os.path.exists(JOB) else []
    d=dict(id=id,name=name,shop='motors',world=world,what=what,maker=maker,license=license,license_url=license_url,source=source); d['from']=world; d['from_url']=WORLDS[world]; d.update(share=share,big=big,kind=kind); d.update(kw)
    for i,x in enumerate(J):
        if x['id']==id: J[i]=d; break
    else: J.append(d)
    json.dump(J,open(JOB,'w',encoding='utf8'),indent=1,ensure_ascii=False)
def only_these(obs,keep):
    for o in list(obs):
        if o not in keep: bpy.data.objects.remove(o)
    bpy.context.view_layer.update(); return keep
def clean(obs):
    for o in obs:
        for m in list(o.modifiers): o.modifiers.remove(m)
    return obs
def bounds(obs):
    bpy.context.view_layer.update(); P=np.array([tuple(<email>) for o in obs for v in o.data.vertices]); return P.min(0),P.max(0)
def scale_all(obs,k):
    bpy.context.view_layer.update(); W=[o.matrix_world.copy() for o in obs]
    for o in obs: o.parent=None
    for o,w in zip(obs,W): o.matrix_world=Matrix.Scale(k,4)@w
    bpy.context.view_layer.update(); return obs
def bake_in(obs):
    """push every transform into the mesh"""
    bpy.context.view_layer.update(); W=[o.matrix_world.copy() for o in obs]
    for o,w in zip(obs,W):
        if o.data.users>1: o.data=o.data.copy()
        o.parent=None; o.data.transform(w); o.matrix_world=Matrix.Identity(4)
        if w.determinant()<0: o.data.flip_normals()
    bpy.context.view_layer.update(); return obs
def soften(o,w=.01,seg=2,angle=35,weld=.0004):
    """weld, round the hard edges by w metres, smooth"""
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=weld)
    E=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(angle)]
    if E and w: bmesh.ops.bevel(bm,geom=E,offset=w,segments=seg,affect='EDGES',profile=.5,clamp_overlap=True)
    for f in bm.faces: f.smooth=True
    bm.to_mesh(o.data); bm.free(); act(o)
    if o.data.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(angle)); return o
# ---------------------------------------------------------------- painted surfaces
class N:
    """small helper for building shader nodes. SC: how many times smaller than life the thing stands (a 1:6 model gets rust and rivets 6 times smaller too)"""
    SC=1
    def __init__(s,m): s.m=m; m.use_nodes=True; s.t=m.node_tree; s.t.nodes.clear(); s.out=s.t.nodes.new('ShaderNodeOutputMaterial'); s.b=s.t.nodes.new('ShaderNodeBsdfPrincipled'); s.t.links.new(s.b.outputs[0],s.out.inputs[0]); s.co=None
    def new(s,k,**p):
        n=s.t.nodes.new('ShaderNode'+k); [setattr(n,a,v) for a,v in p.items()]; return n
    def put(s,i,v):
        if hasattr(v,'links'): s.t.links.new(v,i)
        elif hasattr(i.default_value,'__len__') and hasattr(v,'__len__') and len(i.default_value)==4 and len(v)==3: i.default_value=(*v,1)
        elif hasattr(i.default_value,'__len__') and not hasattr(v,'__len__'): i.default_value=(v,)*len(i.default_value)
        else: i.default_value=v
    def pos(s):
        if not s.co:
            s.co=s.new('TexCoord').outputs['Object']
            if N.SC!=1: v=s.new('VectorMath',operation='SCALE'); s.put(v.inputs[0],s.co); v.inputs['Scale'].default_value=N.SC; s.co=v.outputs[0]
        return s.co
    def math(s,op,a,b=0,c=None,clamp=False):
        n=s.new('Math',operation=op,use_clamp=clamp); s.put(n.inputs[0],a); s.put(n.inputs[1],b); c is not None and s.put(n.inputs[2],c); return n.outputs[0]
    def noise(s,scale,detail=5,rough=.6,stretch=None,seed=0,dist=0):
        v=s.pos(); mp=s.new('Mapping'); s.put(mp.inputs[0],v); mp.inputs['Location'].default_value=(seed*3.17,seed*1.73,seed*5.31); mp.inputs['Scale'].default_value=stretch or (1,1,1); n=s.new('TexNoise'); s.put(n.inputs['Vector'],mp.outputs[0]); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; n.inputs['Roughness'].default_value=rough; n.inputs['Distortion'].default_value=dist; return n.outputs[0]
    def step(s,v,lo,hi): n=s.new('MapRange',interpolation_type='SMOOTHSTEP'); s.put(n.inputs[0],v); n.inputs[1].default_value=lo; n.inputs[2].default_value=hi; return n.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        n=s.new('Mix',data_type='RGBA',blend_type=mode,clamp_result=False); s.put(n.inputs[0],f); s.put(n.inputs[6],a); s.put(n.inputs[7],b); return n.outputs[2]
    def edge(s,r=.02,samples=8):
        """1 on outside corners"""
        g=s.new('NewGeometry'); bv=s.new('Bevel',samples=samples); bv.inputs[0].default_value=r/N.SC; d=s.new('VectorMath',operation='DOT_PRODUCT'); s.put(d.inputs[0],bv.outputs[0]); s.put(d.inputs[1],g.outputs['Normal']); return s.math('SUBTRACT',1,d.outputs['Value'])
    def up(s): g=s.new('NewGeometry'); x=s.new('SeparateXYZ'); s.put(x.inputs[0],g.outputs['Normal']); return x.outputs[2]
    def axis(s,i): x=s.new('SeparateXYZ'); s.put(x.inputs[0],s.pos()); return x.outputs[i]
    def pic(s,name,tile,tint=(1,1,1)):
        t=s.new('TexImage',projection='BOX',projection_blend=.15); t.image=bpy.data.images.load(name if ':' in name else TEXDIR+name+'.webp',check_existing=True); mp=s.new('Mapping'); s.put(mp.inputs[0],s.pos()); mp.inputs['Scale'].default_value=(1/tile,)*3; s.put(t.inputs[0],mp.outputs[0]); return s.mix(1,t.outputs[0],tint,'MULTIPLY')
    def done(s,col,rough,metal=0,emit=None,k=1): s.put(s.b.inputs['Base Color'],col); s.put(s.b.inputs['Roughness'],rough); s.put(s.b.inputs['Metallic'],metal); emit is not None and (s.put(s.b.inputs['Emission Color'],emit),s.put(s.b.inputs['Emission Strength'],k)); return s.m
def seed_of(n): return (sum(ord(c)*(i+1) for i,c in enumerate(n))%97)/7
def new_mat(name): m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m['done']=1; return m
def painted(name,col,rough=.5,metal=0,wear=.5,rust=.35,grime=.4,gh=1.0,base=(.30,.29,.28),edge=.012,scale=1.0,vary=.16,dust=.25,streak=.3,m=None,pic=None,tile=1):
    """sheet metal with a coat of paint that has been out in the weather. wear: bare metal on corners and in chips · rust: brown blooms · grime: dirt rising from the ground to gh metres · dust on top faces"""
    m=m or new_mat(name); n=N(m); sd=seed_of(name); big=n.noise(1.1*scale,5,.6,seed=sd); fine=n.noise(9*scale,6,.65,seed=sd+3); grit=n.noise(46*scale,3,.6,seed=sd+7)
    c=n.mix(n.step(big,.3,.72),[v*(1-vary) for v in col],[min(1,v*(1+vary)) for v in col]); c=n.mix(1,c,n.pic(pic,tile,(2,2,2)),'MULTIPLY') if pic else c; ro=n.math('ADD',rough-.08,n.math('MULTIPLY',fine,.16)); me=metal
    if streak: st=n.noise(2.6*scale,4,.6,stretch=(6,6,.55),seed=sd+11); c=n.mix(n.math('MULTIPLY',n.step(st,.52,.75),streak*.55),c,[v*.45+.012 for v in col])
    if wear or rust:
        e=n.edge(edge); chips=n.math('MULTIPLY',n.step(fine,.64-.10*wear,.70-.10*wear),wear*.55); rim=n.step(n.math('ADD',e,n.math('MULTIPLY',n.math('SUBTRACT',fine,.5),.55)),.30-.16*wear,.46-.14*wear); w=n.math('MAXIMUM',n.math('MULTIPLY',rim,min(1,wear*1.5)),chips,clamp=True)
        rs=n.noise(2.1*scale,7,.68,seed=sd+17,dist=.4); r1=n.step(rs,.70-.22*rust,.80-.20*rust); rc=n.mix(n.step(grit,.35,.7),(.105,.036,.012),(.27,.105,.034))
        bare=n.mix(n.math('MULTIPLY',n.step(fine,.40,.62),min(1,.35+rust)),base,rc); c=n.mix(w,c,bare); r2=n.math('MULTIPLY',r1,min(1,rust*2)); c=n.mix(r2,c,rc); ro=n.math('ADD',ro,n.math('MULTIPLY',r2,.4),clamp=True); me=n.math('MULTIPLY',n.math('SUBTRACT',1,r2),n.math('ADD',metal,n.math('MULTIPLY',w,.55*(1-rust)),clamp=True))
    if grime: z=n.axis(2); g=n.math('MULTIPLY',n.math('MULTIPLY',n.math('SUBTRACT',1,n.step(z,0,gh)),n.step(n.noise(3.2*scale,5,.7,seed=sd+23),.30,.62)),grime); c=n.mix(g,c,(.115,.085,.058)); ro=n.math('ADD',ro,n.math('MULTIPLY',g,.35),clamp=True)
    if dust: d=n.math('MULTIPLY',n.math('MULTIPLY',n.step(n.up(),.5,.95),n.step(big,.28,.7)),dust); c=n.mix(d,c,(.36,.29,.205)); ro=n.math('ADD',ro,n.math('MULTIPLY',d,.4),clamp=True)
    return n.done(c,ro,me)
def bare(name,col=(.33,.32,.31),rough=.42,metal=.85,rust=.25,grime=.3,gh=.8,scale=1.0,m=None,pic=None,tile=1):
    m=m or new_mat(name); n=N(m); sd=seed_of(name); f=n.noise(14*scale,6,.65,stretch=(1,1,2.5),seed=sd); c=n.mix(n.step(f,.3,.7),[v*.72 for v in col],[min(1,v*1.18) for v in col]); c=n.mix(1,c,n.pic(pic,tile,(2,2,2)),'MULTIPLY') if pic else c; rs=n.noise(2.6*scale,7,.7,seed=sd+5,dist=.3); r=n.math('MULTIPLY',n.step(rs,.70-.25*rust,.82-.2*rust),min(1,rust*2.2)); c=n.mix(r,c,n.mix(n.step(f,.3,.7),(.10,.036,.013),(.25,.10,.035)))
    if grime: g=n.math('MULTIPLY',n.math('MULTIPLY',n.math('SUBTRACT',1,n.step(n.axis(2),0,gh)),n.step(n.noise(3.2*scale,5,.7,seed=sd+23),.3,.62)),grime); c=n.mix(g,c,(.10,.075,.052)); r=n.math('MAXIMUM',r,g)
    return n.done(c,n.math('ADD',n.math('ADD',rough-.08,n.math('MULTIPLY',f,.16)),n.math('MULTIPLY',r,.35),clamp=True),n.math('MULTIPLY',metal,n.math('SUBTRACT',1,r)))
def rubber(name,col=(.026,.025,.025),grime=.5,gh=.35,m=None):
    m=m or new_mat(name); n=N(m); f=n.noise(20,4,.6,seed=seed_of(name)); g=n.math('MULTIPLY',n.step(n.noise(5,5,.65,seed=2),.35,.7),grime); return n.done(n.mix(g,n.mix(f,[v*.8 for v in col],[v*1.4 for v in col]),(.14,.105,.075)),n.math('ADD',.78,n.math('MULTIPLY',f,.2)),0)
def cloth(name,col,rough=.93,dirt=.3,weave=240,m=None):
    m=m or new_mat(name); n=N(m); sd=seed_of(name); f=n.noise(weave,2,.5,seed=sd); b=n.noise(3,5,.6,seed=sd+4); c=n.mix(f,[v*.80 for v in col],[min(1,v*1.18) for v in col]); c=n.mix(n.math('MULTIPLY',n.step(b,.4,.75),dirt),c,[v*.5+.02 for v in col]); return n.done(c,rough,0)
def flat(name,col,rough=.5,metal=0,emit=None,k=1,m=None):
    m=m or new_mat(name); n=N(m); return n.done((*col,1),rough,metal,(*emit,1) if emit else None,k)
def pictured(name,pic,tile,tint=(1,1,1),rough=.85,metal=0,grime=.3,gh=.8,m=None,vary=.25):
    """one of our own surface pictures, wrapped by position, with dirt rising from the ground"""
    m=m or new_mat(name); n=N(m); sd=seed_of(name); c=n.pic(pic,tile,tint); b=n.noise(1.3,5,.6,seed=sd); c=n.mix(n.math('MULTIPLY',n.step(b,.35,.75),vary*1.6),c,n.mix(1,c,(.55,.52,.48),'MULTIPLY'))
    if grime: g=n.math('MULTIPLY',n.math('MULTIPLY',n.math('SUBTRACT',1,n.step(n.axis(2),0,gh)),n.step(n.noise(3.2,5,.7,seed=sd+23),.3,.62)),grime); c=n.mix(g,c,(.10,.078,.055))
    return n.done(c,rough,metal)
