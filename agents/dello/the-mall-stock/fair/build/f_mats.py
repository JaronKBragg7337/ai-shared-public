# procedural surfaces, baked flat by shelf.finish. Coordinates are the thing's own metres.
from f_common import *
from shelf import _py
KT='C:/Users/lilli/Projects/heartbeat-observatory/lab/kingdom/assets/tex/'; RT=TEXDIR
class M_:
    def __init__(s,name):
        s.m=bpy.data.materials.get(name) or bpy.data.materials.new(name); s.m.use_nodes=True; s.nt=s.m.node_tree; s.nt.nodes.clear(); s.out=s.nt.nodes.new('ShaderNodeOutputMaterial'); s.b=s.nt.nodes.new('ShaderNodeBsdfPrincipled'); s.nt.links.new(s.b.outputs[0],s.out.inputs[0]); s.m['done']=1; s.m.use_backface_culling=False
    def n(s,t,ins=None,**kw):
        q=s.nt.nodes.new('ShaderNode'+t); [setattr(q,k,v) for k,v in kw.items()]
        for k,v in (ins or {}).items(): s.to(v,q.inputs[k])
        return q
    def to(s,v,sock):
        if hasattr(v,'outputs'): v=v.outputs[0]
        if hasattr(v,'links') and hasattr(v,'is_output'): s.nt.links.new(v,sock)
        else: sock.default_value=(*v,1) if hasattr(v,'__len__') and len(v)==3 and len(sock.default_value)==4 else v
    def math(s,op,a,b=0,c=None): return s.n('Math',{0:a,1:b,**({2:c} if c is not None else {})},operation=op).outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        q=s.nt.nodes.new('ShaderNodeMix'); q.data_type='RGBA'; q.blend_type=mode; q.clamp_result=False; s.to(f,q.inputs[0]); s.to(a,q.inputs[6]); s.to(b,q.inputs[7]); return q.outputs[2]
    def pos(s,scale=(1,1,1),rot=(0,0,0)): c=s.n('TexCoord').outputs['Object']; return s.n('Mapping',{0:c,'Scale':scale,'Rotation':[math.radians(r) for r in rot]}).outputs[0]
    def noise(s,scale,detail=4,p=None,rough=.55): return s.n('TexNoise',{'Vector':p or s.pos(),'Scale':scale,'Detail':detail,'Roughness':rough}).outputs[0]
    def ramp(s,f,a,b,lo=0,hi=1):
        q=s.n('MapRange',{0:f,1:a,2:b,3:lo,4:hi},clamp=True); return q.outputs[0]
    def pic(s,path,scale=1,rot=(0,0,0),cs='sRGB',p=None,blend=.25,sz=None):
        t=s.n('TexImage',{0:p or s.pos(sz or (scale,)*3,rot)},projection='BOX',projection_blend=blend); t.image=bpy.data.images.load(path,check_existing=True); t.image.colorspace_settings.name=cs; return t.outputs[0]
    def put(s,col=None,rough=None,metal=None,emit=None,k=1,bump=None,h=.002,strength=1.0,alpha=None):
        if col is not None: s.to(col,s.b.inputs['Base Color'])
        if rough is not None: s.to(rough,s.b.inputs['Roughness'])
        if metal is not None: s.to(metal,s.b.inputs['Metallic'])
        if emit is not None: s.to(emit,s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value=k
        if bump is not None: s.nt.links.new(s.n('Bump',{'Height':bump,'Distance':h,'Strength':strength}).outputs[0],s.b.inputs['Normal'])
        if alpha is not None: s.to(alpha,s.b.inputs['Alpha'])
        return s.m.name
    def edge(s,r=.004,lo=.02,hi=.25):
        """1 on worn corners"""
        bv=s.n('Bevel',{'Radius':r},samples=8).outputs[0]; g=s.n('NewGeometry').outputs['Normal']; d=s.n('VectorMath',{0:bv,1:g},operation='DOT_PRODUCT').outputs['Value']; return s.ramp(s.math('SUBTRACT',1,d),lo,hi)
def paint(name,col,rough=.38,wear=0,under=(.42,.27,.14),r=.003,tone=.10,scale=40,metal=0,dirt=0,bump=0,undermetal=0):
    s=M_(name); n1=s.noise(scale,5); c=s.mix(1,col,s.ramp(n1,.3,.7,1-tone,1+tone*.5),'MULTIPLY'); ro=s.ramp(s.noise(scale*2.3,4),.3,.7,rough*.85,min(1,rough*1.2)); m=metal
    if dirt: d=s.ramp(s.noise(scale*.35,6,rough=.7),.52,.78,0,dirt); c=s.mix(d,c,(.10,.08,.06)); ro=s.math('ADD',ro,s.math('MULTIPLY',d,.3))
    if wear:
        e=s.math('MULTIPLY',s.edge(r),s.ramp(s.noise(scale*3,5,rough=.7),.62-.4*wear,.75-.3*wear)); c=s.mix(e,c,under); ro=s.math('ADD',s.math('MULTIPLY',ro,s.math('SUBTRACT',1,e)),s.math('MULTIPLY',e,.65 if not undermetal else .35))
        if undermetal: m=s.math('MAXIMUM',metal,e)
    return s.put(c,ro,m,bump=n1 if bump else None,h=bump or .001)
def wood(name,tint=(1,1,1),scale=2.2,rough=.5,rot=(0,0,0),tex='oak',gain=1.6,wear=0,sz=None,bump=0):
    """tex: a road picture name or a kingdom one (dark_wood, rough_wood, old_planks_02)"""
    s=M_(name); f=(RT if os.path.exists(RT+tex+'.webp') else KT)+tex+'.webp'; t=s.pic(f,scale,rot,sz=sz); c=s.mix(1,t,[q*gain for q in tint],'MULTIPLY'); ro=s.ramp(s.noise(60,4),.3,.7,rough*.85,min(1,rough*1.15))
    if wear: e=s.edge(.004); c=s.mix(s.math('MULTIPLY',e,wear),c,[min(1,q*1.5*.5) for q in tint])
    return s.put(c,ro,0,bump=t if bump else None,h=bump or .001)
def painted_wood(name,col,scale=2.2,rough=.42,wear=.6,rot=(0,0,0),show=.22,r=.003,under=(.55,.36,.19)):
    """paint thin enough that the grain still shows, rubbed through on the corners"""
    s=M_(name); t=s.pic(RT+'oak.webp',scale,rot); g=s.n('RGBToBW',{0:t}).outputs[0]; g=s.ramp(g,.08,.42,1-show*1.6,1+show*.6); c=s.mix(1,col,g,'MULTIPLY')
    if wear: e=s.math('MULTIPLY',s.edge(r,.03,.3),s.ramp(s.noise(160,5,rough=.7),.62-.35*wear,.78-.3*wear)); c=s.mix(e,c,s.mix(1,under,g,'MULTIPLY'))
    return s.put(c,s.ramp(s.noise(90,4),.3,.7,rough*.85,rough*1.2),0,bump=g,h=.0004)
def metal(name,col=(.62,.60,.56),rough=.32,scratch=.25,scale=60,m=1,dark=.0):
    s=M_(name); n1=s.noise(scale,6,s.pos((1,1,.12)),.7); c=s.mix(1,col,s.ramp(n1,.3,.7,1-scratch*.6,1.08),'MULTIPLY')
    if dark: c=s.mix(s.ramp(s.noise(scale*.25,6,rough=.7),.45,.75,0,dark),c,(.05,.04,.03))
    return s.put(c,s.ramp(n1,.25,.75,rough*.75,min(1,rough*(1+scratch*2))),m)
def rusty(name,col=(.35,.36,.36),amount=.5,rough=.55,scale=1.6,m=.4):
    s=M_(name); t=s.pic(KT+'rusty_metal_04.webp',scale); f=s.ramp(s.noise(scale*3,7,rough=.72),.62-amount*.3,.70-amount*.2); return s.put(s.mix(f,s.mix(1,col,s.ramp(s.noise(30),.3,.7,.85,1.1),'MULTIPLY'),t),s.math('ADD',rough,s.math('MULTIPLY',f,.3)),s.math('MULTIPLY',m,s.math('SUBTRACT',1,f)))
def cloth(name,col,tex='rough_linen',scale=4,rough=.9,h=1.0,gain=1.0,tone=.12):
    s=M_(name); g=s.n('RGBToBW',{0:s.pic(KT+tex+'.webp',scale)}).outputs[0]; k=s.math('MULTIPLY',g,gain); c=s.mix(1,s.mix(1,col,s.ramp(s.noise(14,4),.3,.7,1-tone,1+tone),'MULTIPLY'),s.math('ADD',s.math('MULTIPLY',k,.9),.35),'MULTIPLY'); return s.put(c,rough,0,bump=g,h=.001*h)
def velvet(name,col,rough=.75): 
    s=M_(name); g=s.noise(220,3); w=s.noise(18,4); c=s.mix(1,s.mix(1,col,s.ramp(w,.3,.7,.7,1.25),'MULTIPLY'),s.ramp(g,.3,.7,.85,1.12),'MULTIPLY'); return s.put(c,rough,0,bump=g,h=.0006)
def fur(name,col,col2=None,stretch=(1,1,.25),scale=220,rough=.95,h=.003,vcol=None):
    s=M_(name); a=s.noise(scale,5,s.pos(stretch),.65); b=s.noise(scale*.22,4,s.pos(stretch)); base=s.n('VertexColor',layer_name=vcol).outputs[0] if vcol else (s.mix(s.ramp(b,.35,.65),col,col2) if col2 else col)
    c=s.mix(1,base,s.ramp(a,.3,.7,.55,1.4),'MULTIPLY'); return s.put(c,rough,0,bump=s.math('ADD',a,s.math('MULTIPLY',b,.6)),h=h)
def plain(name,col,rough=.5,m=0): return M_(name).put(col,rough,m)
def glow(name,col,k=1.0,rough=.4): return M_(name).put(col,rough,0,emit=col,k=k)
def image(name,path,rough=.5,emit=0,metal=0):
    """a picture laid on with the shape's own uv (0..1)"""
    s=M_(name); t=s.n('TexImage'); t.image=bpy.data.images.load(path); return s.put(t.outputs[0],rough,metal,**(dict(emit=t.outputs[0],k=emit) if emit else {}))
# ---- shapes
def O(mat,fn,bev=0,seg=2,ang=35,smooth=40,name='o',merge=1e-4):
    k=K(name); k.set(mat=mat); fn(k); o=k.build(); weld(o,merge)
    if bev: bevel(o,bev,seg,ang)
    if smooth: shadeauto(o,smooth)
    return o
def ball(mat,c,r,seg=20,rings=12,rot=(0,0,0),name='ball'):
    r=(r,)*3 if not hasattr(r,'__len__') else r; me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=rings,radius=1,matrix=Matrix.Translation(c)@Matrix.Rotation(math.radians(rot[2]),4,'Z')@Matrix.Rotation(math.radians(rot[1]),4,'Y')@Matrix.Rotation(math.radians(rot[0]),4,'X')@Matrix.Diagonal((*r,1)),calc_uvs=False); [setattr(f,'smooth',True) for f in bm.faces]; bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials[mat]); return o
def tube(mat,pts,r,seg=8,sub=4,name='tube',closed=False,caps=True,flat=1.0):
    """a smooth round pipe through the points; r may be a number or a list"""
    P=[Vector(p) for p in pts]; n=len(P); R=list(r) if hasattr(r,'__len__') else [r]*n; Q=[]; RR=[]
    G=lambda a,i:a[i%n] if closed else a[max(0,min(n-1,i))]
    for i in range(n if closed else n-1):
        a,b,c,d=(G(P,i+j) for j in(-1,0,1,2)); ra,rb=G(R,i),G(R,i+1)
        for s in range(sub): t=s/sub; Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)); RR.append(ra+(rb-ra)*t)
    if not closed: Q.append(P[-1]); RR.append(R[-1])
    m=len(Q); T=[((Q[(i+1)%m] if closed or i<m-1 else Q[i])-(Q[(i-1)%m] if closed or i>0 else Q[i])).normalized() for i in range(m)]
    u=T[0].orthogonal().normalized(); V_=[]; F=[]
    for i in range(m):
        u=(u-T[i]*u.dot(T[i])).normalized(); v=T[i].cross(u); V_+=[Q[i]+(u*math.cos(k/seg*math.tau)+v*math.sin(k/seg*math.tau)*flat)*RR[i] for k in range(seg)]
    for i in range(m if closed else m-1):
        for k in range(seg): a=i*seg+k; b=i*seg+(k+1)%seg; j=(i+1)%m; F.append((a,b,j*seg+(k+1)%seg,j*seg+k))
    if caps and not closed: F.append(tuple(range(seg))[::-1]); F.append(tuple((m-1)*seg+k for k in range(seg)))
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(q) for q in V_],[],F); me.uv_layers.new(name='uv'); [setattr(p,'use_smooth',len(p.vertices)==4) for p in me.polygons]; me.materials.append(bpy.data.materials[mat]); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def strip(mat,pts,sides,w,th=.0008,sub=4,name='strip'):
    """a ribbon: path, a sideways direction at each point, width (number or list)"""
    P=[Vector(p) for p in pts]; S=[Vector(s).normalized() for s in sides]; n=len(P); W=list(w) if hasattr(w,'__len__') else [w]*n; g=lambda a,i:a[max(0,min(n-1,i))]; V_=[]; 
    for i in range(n-1):
        a,b,c,d=(g(P,i+j) for j in(-1,0,1,2))
        for s in range(sub+(i==n-2)): t=s/sub; q=.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3); sd=S[i].lerp(S[i+1],t).normalized(); ww=W[i]+(W[i+1]-W[i])*t; V_+=[q-sd*ww/2,q,q+sd*ww/2]
    m=len(V_)//3; F=[]
    for i in range(m-1): F+=[(i*3,i*3+1,i*3+4,i*3+3),(i*3+1,i*3+2,i*3+5,i*3+4)]
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(q) for q in V_],[],F); me.uv_layers.new(name='uv'); [setattr(p,'use_smooth',True) for p in me.polygons]; me.materials.append(bpy.data.materials[mat]); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if th: q=o.modifiers.new('s','SOLIDIFY'); q.thickness=th; q.offset=0; act(o); bpy.ops.object.modifier_apply(modifier='s')
    return o
def bow(mat,at,size=.05,rot=0,w=None,tails=True,tilt=0,th=.0008,loops=2,sub=3):
    """a tied ribbon bow lying flat, facing up. size = reach of one loop"""
    w=w or size*.42; o=[]; Lp=[(0,.05),(.35,.42),(.78,.55),(1.0,.30),(.80,.06),(.36,.03),(0,.03)]
    for i in range(loops):
        a=(i/loops)*math.tau if loops>2 else i*math.pi; d=Vector((math.cos(a),math.sin(a),0)); sd=Vector((-d.y,d.x,0)); up=Vector((0,0,1))
        o.append(strip(mat,[d*(p*size)+up*(z*size*.9) for p,z in Lp],[sd]*7,[w*.34,w*.9,w*1.12,w*1.15,w*1.05,w*.8,w*.34],th,sub))
    if tails:
        for sg in (1,-1):
            for_=[(0,.04),(.35,.10),(.8,.02),(1.25,.07),(1.55,.01)]; a=math.radians(62 if sg>0 else 118)+math.pi; d=Vector((math.cos(a),math.sin(a),0)); sd=Vector((-d.y,d.x,0)); o.append(strip(mat,[d*(p*size)+up*(z*size) for p,z in for_],[sd]*5,[w*.3,w*.75,w*.85,w*.9,w*.95],th,sub))
    o.append(ball(mat,(0,0,size*.12),(size*.17,size*.2,size*.14),12,8))
    mx=Matrix.Translation(at)@Matrix.Rotation(math.radians(tilt),4,'X')@Matrix.Rotation(math.radians(rot),4,'Z')
    for q in o: q.data.transform(mx)
    return o
def mirror(obs,axis='x'):
    out=[]
    for o in obs: c=o.copy(); c.data=o.data.copy(); bpy.context.scene.collection.objects.link(c); c.data.transform(Matrix.Scale(-1,4,(1,0,0))); c.data.flip_normals(); out.append(c)
    return out
def move(obs,M):
    for o in (obs if hasattr(obs,'__len__') else [obs]): o.data.transform(<email>_world); o.matrix_world=Matrix.Identity(4)
    return obs
T_=lambda *a:Matrix.Translation(a); Rz=lambda d:Matrix.Rotation(math.radians(d),4,'Z'); Rx=lambda d:Matrix.Rotation(math.radians(d),4,'X'); Ry=lambda d:Matrix.Rotation(math.radians(d),4,'Y')
