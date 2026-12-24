# Seasons (winter set), built here: evergreen and wreath with needle cards on a hand-made atlas; the rest through shelf.finish()
import sys,os,math,random,struct,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from h_common import *
from shelf import _py
import mathutils
exec(open(os.path.dirname(os.path.abspath(__file__))+'/h_garden.py').read().split("def base_mats():")[0].split("ME='garden'; V=Vector; UP=V((0,0,1))")[1])   # img, mat, noise, speck, leafpic
V=Vector; UP=V((0,0,1)); TMP=os.environ['MALL_TMP']; N=1024
# ---------- the atlas: three needle sprigs (deep, middle, fresh) across the top 680 px, plain colours below
SW={'bark':((66,44,28),.95,0,0),'red':((168,14,20),.22,.35,0),'gold':((214,160,52),.28,1,0),'silver':((205,208,214),.22,1,0),'blue':((24,52,120),.22,.45,0),
    'light':((255,214,140),.4,0,1),'pot':((132,28,26),.45,0,0),'soil':((38,26,18),.98,0,0),'twine':((196,166,112),.9,0,0),'ribbon':((180,16,24),.4,0,0),'berry':((172,8,14),.25,0,0),'cone':((96,62,36),.8,0,0),'ivory':((232,222,200),.6,0,0)}
def atlas():
    if os.path.exists(TMP+'/xmas_c.png'): return
    code=r'''
import sys,math,random,numpy as np
from PIL import Image,ImageDraw
import json
SW=json.loads(sys.argv[2]); T=sys.argv[1]; N=1024; S=3
col=Image.new('RGBA',(N*S,N*S),(30,66,34,0)); d=ImageDraw.Draw(col)
for k,(dark,lite) in enumerate((((14,46,24),(36,82,44)),((24,66,32),(56,108,54)),((40,88,40),(96,142,66)))):
    r=random.Random(7+k); x0=k*340; W=340; H=680; cx=(x0+W/2)*S
    def needles(ax,ay,bx,by,n,ln,wd):
        dx,dy=bx-ax,by-ay; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
        for i in range(n):
            t=(i+r.random())/n; px,py=ax+dx*t,ay+dy*t; side=1 if i%2 else -1; a=math.atan2(uy,ux)+side*r.uniform(.55,1.15); l=ln*r.uniform(.7,1.1)*(1-.3*t)
            ex,ey=px+math.cos(a)*l,py+math.sin(a)*l; ex=min(max(ex,(x0+4)*S),(x0+W-4)*S); ey=max(ey,3*S); f=r.random()
            c=tuple(int(dark[j]+(lite[j]-dark[j])*f) for j in range(3)); d.line([(px,py),(ex,ey)],fill=c+(255,),width=int(wd*S))
    needles(cx,H*S,cx,40*S,270,108*S,5.2)
    for i in range(11):
        y=(H-40-i*55)*S; side=1 if i%2 else -1
        for sd in (side,-side):
            l=(150-i*7)*S*r.uniform(.8,1.05); ex=cx+sd*l*.72; ey=y-l*.62; d.line([(cx,y),(ex,ey)],fill=(84,62,36,255),width=4*S); needles(cx,y,ex,ey,62,60*S,4.6)
    d.line([(cx,H*S),(cx,60*S)],fill=(92,66,38,255),width=7*S); needles(cx,H*S*.6,cx,30*S,90,80*S,4.6)
orm=Image.new('RGB',(N,N),(255,230,0)); em=Image.new('RGB',(N,N),(0,0,0)); col=col.resize((N,N),Image.LANCZOS); d=ImageDraw.Draw(col); o=ImageDraw.Draw(orm); e=ImageDraw.Draw(em)
for i,(k,v) in enumerate(SW.items()):
    c,rough,metal,glow=v; x=(i%8)*128; y=700+(i//8)*128; box=[x,y,x+127,y+127]
    a=np.random.default_rng(i).normal(0,5 if k not in('bark','soil','twine','cone') else 16,(128,128,1)); t=np.clip(np.array(c)+a,0,255).astype(np.uint8); col.paste(Image.fromarray(t).convert('RGBA'),(x,y)); o.rectangle(box,fill=(255,int(rough*255),int(metal*255)))
    if glow: e.rectangle(box,fill=tuple(c))
col.save(T+'/xmas_c.png'); orm.save(T+'/xmas_orm.png'); em.save(T+'/xmas_e.png')
'''
    _py(code,TMP,json.dumps(SW))
def uvs(u,v): return (u/N,1-v/N)       # pixel (top-left) -> Blender uv
def swuv(k): i=list(SW).index(k); return uvs((i%8)*128+64,700+(i//8)*128+64)
def atlas_mat():
    atlas(); m=bpy.data.materials.new('atlas'); m.use_nodes=True; m.use_backface_culling=False; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    def T(k,cs):
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(TMP+'/xmas_%s.png'%k); t.image.colorspace_settings.name=cs; return t
    c=T('c','sRGB'); nt.links.new(c.outputs[0],b.inputs['Base Color']); g=nt.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.42; nt.links.new(c.outputs[1],g.inputs[0]); nt.links.new(g.outputs[0],b.inputs['Alpha'])
    s=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(T('orm','Non-Color').outputs[0],s.inputs[0]); nt.links.new(s.outputs[1],b.inputs['Roughness']); nt.links.new(s.outputs[2],b.inputs['Metallic'])
    nt.links.new(T('e','sRGB').outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=2.2
    return m,c,g
def ball(k,c,r,sw,seg=10,rings=6):
    k.mat='atlas'; u=swuv(sw); c=V(c)
    for j in range(rings):
        a,b=-math.pi/2+math.pi*j/rings,-math.pi/2+math.pi*(j+1)/rings
        for i in range(seg):
            p,q=i/seg*math.tau,(i+1)/seg*math.tau
            P=[c+V((math.cos(e)*math.cos(t),math.cos(e)*math.sin(t),math.sin(e)))*r for e,t in ((a,p),(a,q),(b,q),(b,p))]
            if j==0: P=P[1:] if False else [P[0],P[2],P[3]]
            elif j==rings-1: P=P[:3]
            k.poly(P,uv=[u]*len(P),away=c,smooth=True)
def flat(k,pts,sw,**kw): k.mat='atlas'; k.poly(pts,uv=[swuv(sw)]*len(pts),**kw)
def rod(k,a,b,r0,r1,sw,seg=6):
    a,b=V(a),V(b); d=(b-a).normalized(); x=d.orthogonal().normalized(); y=d.cross(x)
    for i in range(seg):
        p,q=i/seg*math.tau,(i+1)/seg*math.tau; f=lambda c,r,t:c+(x*math.cos(t)+y*math.sin(t))*r
        flat(k,[f(a,r0,p),f(a,r0,q),f(b,r1,q),f(b,r1,p)],sw,away=(a+b)/2,smooth=True)
def sprig(k,base,d,L,W,shade,droop=.0,lift=.0,fold=.22,roll=0.0,segs=2):
    """a needle card along d, folded along its middle, sagging then turning up at the tip"""
    d=V(d).normalized(); side=d.cross(UP); side=(V((1,0,0)) if side.length<1e-4 else side).normalized(); up=side.cross(d).normalized()
    if roll: q=Matrix.Rotation(roll,3,d); side=q@side; up=q@up
    rows=[]; p=V(base); dd=d.copy()
    for i in range(segs+1):
        t=i/segs
        if i: p=p+dd*(L/segs); dd=(dd+V((0,0,-droop+lift*t*2))).normalized()
        rows.append((p-side*W/2+up*(-fold*W/2),p.copy(),p+side*W/2+up*(-fold*W/2),t))
    x0=shade*340; k.mat='atlas'
    for (a,b,c,t),(e,f,g,s) in zip(rows,rows[1:]):
        v0,v1=680-t*678,680-s*678
        k.poly([a,b,f,e],uv=[uvs(x0+2,v0),uvs(x0+170,v0),uvs(x0+170,v1),uvs(x0+2,v1)]); k.poly([b,c,g,f],uv=[uvs(x0+170,v0),uvs(x0+338,v0),uvs(x0+338,v1),uvs(x0+170,v1)])
def emit(id,obs,view,dims_note=None):
    """one material (the atlas), cut-out leaves: shelf, download, iPhone, picture, meta"""
    scn=bpy.context.scene; gpu()
    act(obs[0]); [o.select_set(True) for o in obs]
    if len(obs)>1: bpy.ops.object.join()
    J=bpy.context.view_layer.objects.active; J.name=id; me=J.data
    for a in list(me.color_attributes): me.color_attributes.remove(a)
    co=np.array([v.co for v in me.vertices]); lo,hi=co.min(0),co.max(0); me.transform(Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))); dims=[round(float(x),3) for x in hi-lo]
    mats=[m for m in me.materials]; m,c,g=atlas_mat(); me.materials.clear(); me.materials.append(m)
    for p in me.polygons: p.material_index=0
    def mask(path):
        b=open(path,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); 
        for q in j['materials']: q['alphaMode']='MASK'; q['alphaCutoff']=.42; q['doubleSided']=True
        s=json.dumps(j,separators=(',',':')).encode(); s+=b' '*((4-len(s)%4)%4); rest=b[20+n:]
        open(path,'wb').write(b[:8]+struct.pack('<I',12+8+len(s)+len(rest))+struct.pack('<I',len(s))+b'JSON'+s+rest)
    def put(path,draco,fmt):
        for o in bpy.context.view_layer.objects: o.select_set(False)
        J.select_set(True); bpy.context.view_layer.objects.active=J
        kw=dict(filepath=path,export_format='GLB',use_selection=True,export_yup=True,export_materials='EXPORT',export_image_format=fmt,export_animations=False,export_cameras=False,export_lights=False,export_vertex_color='NONE',export_extras=False)
        if draco: kw.update(export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=13,export_draco_normal_quantization=8,export_draco_texcoord_quantization=12)
        bpy.ops.export_scene.gltf(**kw); mask(path)
    put(SITE+'get/%s.glb'%id,False,'AUTO'); put(SITE+'assets/shelf/%s.glb'%id,True,'WEBP')
    for o in bpy.context.view_layer.objects: o.select_set(False)
    J.select_set(True); bpy.context.view_layer.objects.active=J
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; nt.links.new(c.outputs[1],b.inputs['Alpha'])
    bpy.ops.wm.usd_export(filepath=SITE+'get/%s.usdz'%id,selected_objects_only=True,export_materials=True,generate_preview_surface=True,export_textures_mode='NEW',overwrite_textures=True,export_animation=False,convert_orientation=True,export_global_up_selection='Y',export_global_forward_selection='NEGATIVE_Z',root_prim_path='/root',export_lights=False,export_cameras=False)
    nt.links.new(g.outputs[0],b.inputs['Alpha']); scn.cycles.transparent_max_bounces=128
    picture(SITE+'assets/thumb/%s.webp'%id,[J],view,samples=96)
    kb=lambda p:round(os.path.getsize(p)/1024); md=dict(id=id,size=dims,tris=tris(J),shelf_kb=kb(SITE+'assets/shelf/%s.glb'%id),get_kb=kb(SITE+'get/%s.glb'%id),usdz_kb=kb(SITE+'get/%s.usdz'%id),parts=None)
    json.dump(md,open(META+id+'.json','w')); print('SHELF',json.dumps(md))
def evergreen(id):
    r=random.Random(12); k=K(id); k.mat='atlas'
    # pot, soil, trunk
    prof=[(0,0),(.19,0),(.245,.30),(.265,.30),(.265,.34),(.235,.34),(.225,.31),(0,.31)]
    for (r0,h0),(r1,h1) in zip(prof,prof[1:]):
        for i in range(16):
            a,b=i/16*math.tau,(i+1)/16*math.tau; P=[V((math.cos(t)*q,math.sin(t)*q,h)) for q,h,t in ((r0,h0,a),(r0,h0,b),(r1,h1,b),(r1,h1,a))]
            if r0==0: P=P[1:]
            elif r1==0: P=P[:3]
            am=(a+b)/2; nr,nz=h1-h0,-(r1-r0); mid=sum(P,V())/len(P)
            flat(k,P,'soil' if h0==.31 else ('gold' if h0==.30 and h1==.34 else 'pot'),toward=mid+V((math.cos(am)*nr,math.sin(am)*nr,nz)),smooth=False)
    rod(k,(0,0,.3),(0,0,1.95),.04,.008,'bark',8)
    z0,z1=.50,1.97
    R=lambda z: .60*max(0,(2.08-z)/(2.08-z0))**.92+.05
    n=17
    for t in range(n):                                     # whorls of limbs
        f=t/(n-1); z=z0+(z1-z0)*f**.92; rr=R(z); m=max(5,round(12-6*f))
        for i in range(m):
            a=i/m*math.tau+t*.83+r.uniform(-.15,.15); el=-.12+.55*f+r.uniform(-.1,.1); L=rr*r.uniform(.9,1.12)
            sprig(k,(0,0,z+r.uniform(-.03,.03)),(math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)),L,L*.60,r.choice((1,1,2,0)),droop=.14,lift=.13,roll=r.uniform(-.35,.35))
    for i in range(300):                                   # short sprigs that close the gaps
        f=r.random()**1.15; z=z0+(z1-z0)*f; rr=R(z); a=r.uniform(0,math.tau); q=rr*r.uniform(.25,.62); el=r.uniform(-.25,.7)
        sprig(k,(math.cos(a)*q,math.sin(a)*q,z-.04),(math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)),min(.30,rr*.55),min(.19,rr*.34),r.choice((0,0,1,2)),droop=.1,roll=r.uniform(-1.3,1.3),segs=1)
    for i in range(14): a=i*2.4; sprig(k,(0,0,1.84+i*.012),(math.cos(a)*.45,math.sin(a)*.45,1),.19-i*.004,.09,2,roll=r.uniform(-1,1),segs=1)
    # lights: a spiral that follows the outside
    for i in range(96):
        f=i/96; z=.56+1.38*f; a=f*math.tau*7.3+r.uniform(-.2,.2); q=R(z)*r.uniform(.84,.98); c=V((math.cos(a)*q,math.sin(a)*q,z+r.uniform(-.025,.025)))
        for sx in ((1,0,0),(0,1,0),(0,0,1)):
            pass
        ball(k,c,.0105,'light',7,5)
    # baubles
    kinds=('red','gold','red','silver','red','gold','blue')
    for i in range(30):
        f=(i+.5)/30; z=.58+1.22*f**1.05; a=i*2.399+.7; q=R(z)*.90; rad=.045-.012*f
        c=V((math.cos(a)*q,math.sin(a)*q,z-.02)); ball(k,c,rad,kinds[i%7],10,6); rod(k,c+V((0,0,rad*.9)),c+V((0,0,rad*1.3)),rad*.28,rad*.28,'gold',6)
    # star
    c=V((0,0,2.06)); R0,R1=.095,.040
    pts=[c+V((math.sin(i/10*math.tau)*(R0 if i%2==0 else R1),0,math.cos(i/10*math.tau)*(R0 if i%2==0 else R1))) for i in range(10)]
    for sg in (-1,1):
        for i in range(10): flat(k,[pts[i],pts[(i+1)%10],c+V((0,sg*.028,0))],'light',toward=c+V((0,sg*9,0)))
    atlas_mat()[0].name='unused'; o=k.build(merge=False); emit(id,[o],(-.8,-1.5,.45))
def wreath(id):
    r=random.Random(4); k=K(id); k.mat='atlas'; R=.23; cz=.34
    pt=lambda a,q,y:V((math.cos(a)*q,y,cz+math.sin(a)*q))
    for i in range(40): a,b=i/40*math.tau,(i+1)/40*math.tau; rod(k,pt(a,R,0),pt(b,R,0),.028,.028,'bark',5)
    for i in range(150):
        a=i/150*math.tau+r.uniform(-.03,.03); q=R+r.uniform(-.045,.045); y=r.uniform(-.045,.025); out=r.uniform(-.75,.75)
        tang=V((-math.sin(a),0,math.cos(a))); rad=V((math.cos(a),0,math.sin(a))); d=tang+rad*out+V((0,r.uniform(-.45,.1),0))
        p=pt(a,q,y)-tang*.05; dd=d.normalized(); side=dd.cross(V((0,1,0))).normalized(); W=.10; L=.17; sh=r.choice((0,1,1,2)); x0=sh*340
        e=p+dd*L; k.mat='atlas'; k.poly([p-side*W/2,p+side*W/2,e+side*W/2,e-side*W/2],uv=[uvs(x0+2,680),uvs(x0+338,680),uvs(x0+338,2),uvs(x0+2,2)])
    for c0 in (.35,2.45,3.7,5.6,1.5):
        for j in range(4): ball(k,pt(c0+r.uniform(-.14,.14),R+r.uniform(-.05,.05),-.075+r.uniform(-.012,.012)),.017,'berry',8,5)
    for a,s,sw in ((2.9,.032,'gold'),(.9,.028,'gold'),(5.1,.030,'silver'),(1.95,.022,'red')): ball(k,pt(a,R+.02,-.08),s,sw,10,6)
    for i in range(34): a=i/34*math.tau; ball(k,pt(a,R+.055*math.sin(a*9),-.072-.012*math.cos(a*9)),.0065,'light',6,4)
    b=V((0,-.095,cz-R+.01))
    for sg in (-1,1):                                       # bow: two loops and two tails
        path=[b,b+V((sg*.075,-.008,.055)),b+V((sg*.135,0,.038)),b+V((sg*.135,0,-.028)),b+V((sg*.07,-.008,-.022)),b]
        for p,q in zip(path,path[1:]): flat(k,[p+V((0,0,.016)),q+V((0,0,.024)),q-V((0,0,.024)),p-V((0,0,.016))],'ribbon',toward=b+V((0,-9,0)),smooth=True)
        t0=b+V((sg*.012,0,0)); t1=b+V((sg*.075,-.012,-.14)); flat(k,[t0+V((-.02,0,0)),t0+V((.02,0,0)),t1+V((.032,0,0)),t1+V((0,0,.028)),t1+V((-.032,0,0))],'ribbon',toward=b+V((0,-9,0)))
    ball(k,b+V((0,-.012,0)),.027,'ribbon',8,5)
    for i in range(24): a,c=i/24*math.tau,(i+1)/24*math.tau; rod(k,pt(math.pi/2,0,0)+V((math.cos(a)*.035,0,R+.075+math.sin(a)*.035)),pt(math.pi/2,0,0)+V((math.cos(c)*.035,0,R+.075+math.sin(c)*.035)),.005,.005,'twine',4)
    atlas_mat()[0].name='unused'; o=k.build(merge=False); emit(id,[o],(-.45,-1.6,.3))
# ---------- the rest
def pm(name,arr,rough=.5,metal=0,emis=None,es=1):
    m=mat(name,arr,rough,metal)
    if emis is not None:
        nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(name+'_e',emis); nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=es
    return m
def paper(kind,base,ink):
    n=256; y,x=np.mgrid[0:n,0:n]/n
    if kind=='dots': xx=(x*6)%1-.5; yy=((y*6+(np.floor(x*6)%2)*.5)%1)-.5; m=(xx**2+yy**2)<.035
    else: m=((x+y)*7)%1<.28
    a=np.where(m[...,None],np.array(ink)[None,None,:],np.array(base)[None,None,:]); return a*(1+(noise(n,n,40,5)-.5)[...,None]*.07)
def strip(k,pts,w,side):
    side=V(side).normalized()*w/2
    for p,q in zip(pts,pts[1:]): p,q=V(p),V(q); k.poly([p-side,p+side,q+side,q-side],smooth=True)
def present(id,sx,sy,sz,pap,rib,view):
    k=K(id); k.tex(pap); k.box(0,0,0,sx,sy,sz,.006); k.box(0,0,sz-.008,sx+.016,sy+.016,sz*.22,.006)
    top=sz-.008+sz*.22; w=min(sx,sy)*.14; k.tex(rib)
    for ax in (0,1):
        a=(sx if ax==0 else sy)/2+.010; P=lambda u,z:(u,0,z) if ax==0 else (0,u,z); sd=(0,1,0) if ax==0 else (1,0,0)
        strip(k,[P(-a+.006,.003),P(-a+.006,sz-.010),P(-a,sz-.008),P(-a,top+.0015+ax*.0004),P(a,top+.0015+ax*.0004),P(a,sz-.008),P(a-.006,sz-.010),P(a-.006,.003)],w,sd)
    c=V((0,0,top+.004)); s=min(sx,sy)
    for i in range(6):
        a=i/6*math.tau+.3; d=V((math.cos(a),math.sin(a),0)); h=1 if i%2 else .72
        strip(k,[c,c+d*s*.12+UP*s*.14*h,c+d*s*.27+UP*s*.15*h,c+d*s*.33+UP*s*.08*h,c+d*s*.22+UP*s*.025,c+d*.01+UP*.008],w*.9,d.cross(UP))
    for i in (0,1):
        a=i*2.6+1.2; d=V((math.cos(a),math.sin(a),0)); strip(k,[c+UP*.002,c+d*s*.2+UP*.004,c+d*s*.38+UP*.001],w*.8,d.cross(UP))
    k.tex(rib); k.box(0,0,top,w,w,w*.7,w*.2)
    o=k.build(); finish(id,[o],size=1024,ao=.45,ao_dist=.04,view=view)
def present_red(id):
    pm('dots',paper('dots',(.62,.04,.05),(.95,.86,.62)),.42); pm('goldrib',speck((.86,.64,.22),.08,3),.3,.85); present(id,.34,.30,.22,'dots','goldrib',(-.8,-1.4,.95))
def present_green(id):
    pm('stripes',paper('stripe',(.05,.27,.16),(.88,.90,.82)),.42); pm('redrib',speck((.72,.04,.06),.08,4),.35); present(id,.22,.22,.30,'stripes','redrib',(-.8,-1.4,.85))
def ornament(id):
    y=np.linspace(0,1,256)[:,None]*np.ones((1,256)); a=np.ones((256,256,3))*np.array((.66,.02,.04)); 
    pm('glass_red',speck((.66,.015,.03),.05,7),.10,.65); pm('cap',speck((.85,.63,.24),.08,9),.3,1); pm('glit',speck((.93,.76,.36),.5,11,(40,90,128)),.35,.9)
    k=K(id); R=.042; k.tex('glass_red'); k.lathe([(R*math.cos(t),R+R*math.sin(t)) for t in [-math.pi/2+math.pi*i/18 for i in range(19)]],seg=32)
    k.tex('glit'); 
    for dz,w in ((-.011,.0016),(.011,.0016),(0,.0045)):
        k.lathe([(math.sqrt(R*R-(dz-w)**2)+.0004,R+dz-w),(math.sqrt(R*R-dz*dz)+.0007,R+dz),(math.sqrt(R*R-(dz+w)**2)+.0004,R+dz+w)],seg=32)
    k.tex('cap'); k.lathe([(.0125,2*R-.003),(.0125,2*R+.008),(.010,2*R+.010),(0,2*R+.010)],seg=20)
    k.tube([(math.cos(i/12*math.tau)*.007,0,2*R+.016+math.sin(i/12*math.tau)*.007) for i in range(13)],.0011,5)
    o=k.build(); finish(id,[o],size=512,ao=.4,ao_dist=.012,view=(-.6,-1.5,.55))
def star(id):
    n=256; y,x=np.mgrid[0:n,0:n]/(n-1)
    # u across a point, v from the heart (0) to the tip (1): warm paper, brighter near the lamp, rows of punched holes
    hole=np.zeros((n,n),bool)
    for j,(v,c) in enumerate(((.2,5),(.34,4),(.48,3),(.62,2),(.75,1))):
        for i in range(c):
            u=.5+(i-(c-1)/2)*.12; hole|=((x-u)*1.0)**2+((y-v)*1.6)**2<.0011
    glow=np.clip(1-y*.75,0,1)[...,None]; base=np.array((.93,.78,.52))*(1+(noise(n,n,30,3)-.5)[...,None]*.08); em=np.array((1.0,.58,.18))*(.18+.55*glow); em=np.where(hole[...,None],np.array((1.0,.93,.7)),em)
    fold=(np.abs(x-.5)<.008)[...,None]; base=np.where(fold,base*.75,base); em=np.where(fold,em*.6,em)
    pm('paper',base,.8,0,em,1); pm('cord',speck((.35,.12,.08),.2,5),.8)
    k=K(id); C=V((0,0,0)); R=.26; k.tex('paper')
    N5=7; inner=.095; T=.075
    for i in range(N5):
        a=math.pi/2+i/N5*math.tau; tip=V((math.cos(a)*R,0,math.sin(a)*R)); l=V((math.cos(a+math.pi/N5)*inner,0,math.sin(a+math.pi/N5)*inner)); rr=V((math.cos(a-math.pi/N5)*inner,0,math.sin(a-math.pi/N5)*inner))
        for sg in (-1,1):
            F=V((0,sg*T,0)); ridge=V((math.cos(a)*inner*.55,sg*T*.78,math.sin(a)*inner*.55))
            for side,u in ((l,.92),(rr,.08)):
                k.poly([F,side,ridge],uv=[(.5,0),(u,.12),(.5,.22)],away=(0,0,0)); k.poly([ridge,side,tip],uv=[(.5,.22),(u,.12),(.5,1)],away=(0,0,0))
    k.tex('cord'); k.tube([(0,0,R),(0,0,R+.06)],.0025,5); k.tube([(math.cos(i/12*math.tau)*.018,0,R+.078+math.sin(i/12*math.tau)*.018) for i in range(13)],.0025,5)
    o=k.build(); finish(id,[o],size=1024,ao=.25,ao_dist=.05,view=(-.35,-1.6,.2))
def candle(id):
    pm('wax',speck((.90,.80,.60),.05,3),.45); pm('brass',speck((.80,.58,.20),.12,7),.28,1); pm('wick',speck((.04,.03,.02),.2,9),.9)
    n=128; v=np.linspace(0,1,n)[:,None]*np.ones((1,n)); fl=np.stack([np.ones_like(v),.92-.55*v,.55-.5*v],2); fl[v<.14]=(.35,.45,1.0)
    pm('flame',fl,.5,0,fl,1)
    k=K(id); k.tex('brass'); k.lathe([(0,0),(.068,0),(.072,.006),(.068,.012),(.030,.016),(.018,.030),(.024,.040),(.052,.046),(.056,.056),(.050,.058),(.034,.050),(0,.050)],seg=28)
    k.tube([(.062,0,.014),(.092,0,.022),(.098,0,.042),(.080,0,.054),(.053,0,.050)],.005,8)
    k.tex('wax'); k.lathe([(0,.048),(.030,.048),(.030,.225),(.028,.232),(.022,.230),(.010,.224),(0,.222)],seg=24)
    for a,l in ((.4,.05),(2.3,.028),(4.4,.072)): c=(math.cos(a)*.030,math.sin(a)*.030); k.cyl((c[0],c[1],.227-l),(c[0],c[1],.228),.0042,.0030,8); k.lathe([(0,-.005),(.005,0),(.003,.006),(0,.008)],c[0],c[1],.227-l,8)
    k.tex('wick'); k.tube([(0,0,.221),(.001,0,.236),(.004,0,.242)],.0014,5)
    k.tex('flame')
    prof=[(0,.238),(.008,.244),(.0115,.256),(.010,.268),(.0055,.284),(.0018,.298),(0,.304)]
    for (r0,h0),(r1,h1) in zip(prof,prof[1:]):
        for i in range(14):
            a,b=i/14*math.tau,(i+1)/14*math.tau; P=[V((math.cos(t)*q,math.sin(t)*q,h)) for q,h,t in ((r0,h0,a),(r0,h0,b),(r1,h1,b),(r1,h1,a))]; U=[(i/14,(h0-.238)/.066),((i+1)/14,(h0-.238)/.066),((i+1)/14,(h1-.238)/.066),(i/14,(h1-.238)/.066)]
            if r0==0: P=P[1:]; U=U[1:]
            elif r1==0: P=P[:3]; U=U[:3]
            k.poly(P,uv=U,away=(0,0,(h0+h1)/2),smooth=True)
    o=k.build(); finish(id,[o],size=512,ao=.3,ao_dist=.02,view=(-.6,-1.5,.55))
def snow_globe(id):
    pm('walnut',speck((.24,.12,.06),.35,3,(3,6,60)),.35); pm('brass',speck((.80,.58,.20),.12,7),.3,1); pm('snow',speck((.93,.95,.98),.04,9,(20,50,100)),.7); pm('fir',speck((.05,.24,.12),.35,11,(20,50,100)),.8); pm('wall',speck((.70,.12,.09),.1,13),.6); pm('roof',speck((.95,.96,.99),.03,15),.7); pm('bark',speck((.20,.12,.07),.3,17),.9)
    pm('win',speck((1,.72,.30),.05,19),.4,0,speck((1,.66,.24),.05,19),1)
    k=K(id); k.tex('walnut'); k.lathe([(0,0),(.064,0),(.068,.006),(.064,.014),(.058,.020),(.052,.040),(.055,.046),(.052,.050),(0,.050)],seg=36); k.tex('brass'); k.lathe([(.0535,.050),(.056,.056),(.050,.060),(.046,.056)],seg=36)
    k.tex('snow'); k.lathe([(.050,.056),(.042,.066),(.022,.072),(0,.074)],seg=28)
    def fir(x,y,z,s):
        k.tex('bark'); k.cyl((x,y,z),(x,y,z+.012*s),.0035*s,seg=6); k.tex('fir')
        for i,(r,h) in enumerate(((.019,.008),(.015,.020),(.011,.032))):
            k.lathe([(0,h*s),(r*s,h*s),(.002*s,(h+.022)*s),(0,(h+.022)*s)],x,y,z,10,smooth=False)
    fir(-.024,.004,.068,1.15); fir(.028,.016,.067,.85); fir(.012,.030,.065,.65)
    k.tex('wall'); k.box(.012,-.006,.069,.028,.024,.020,.001)
    k.tex('roof'); 
    for sg in (-1,1): k.poly([(.012-.017,-.006+sg*.016,.087),(.012+.017,-.006+sg*.016,.087),(.012+.017,-.006,.103),(.012-.017,-.006,.103)],toward=(.012,sg,.2))
    k.tex('wall')
    for x in (-.002,.026): k.poly([(x,-.018,.089),(x,.006,.089),(x,-.006,.102)],away=(.012,-.006,.09))
    k.tex('win')
    for x in (.004,.020): k.poly([(x-.0036,-.0182,.076),(x+.0036,-.0182,.076),(x+.0036,-.0182,.084),(x-.0036,-.0182,.084)],toward=(x,-9,.08))
    r=random.Random(8); k.tex('snow'); C=V((0,0,.112))
    for i in range(70):
        while True:
            p=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.55,1)))*.060
            if p.length<.059: break
        p+=C; s=.0014; k.poly([p+V((s,0,0)),p+V((0,0,s)),p-V((s,0,0))]); k.poly([p+V((s,0,0)),p-V((0,0,s)),p-V((s,0,0))])
    o=k.build(); finish(id,[o],size=1024,ao=.25,ao_dist=.015,thumb=False,usdz=False)
    # the glass goes on afterwards as its own see-through skin, so the little scene stays solid
    def glass():
        g=K('glass'); g.mat='dome'; R=.066
        t0=math.asin((.056-C.z)/R); g.lathe([(R*math.cos(t),C.z+R*math.sin(t)) for t in [t0+(math.pi/2-t0)*i/18 for i in range(19)]],seg=40)
        d=g.build(); bpy.context.view_layer.update(); m=d.data.materials[0]; m.use_nodes=True; m.use_backface_culling=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.82,.90,.95,1); b.inputs['Roughness'].default_value=.03; b.inputs['Alpha'].default_value=.18; m.surface_render_method='BLENDED'; return d
    for path,draco,fmt in ((SITE+'get/%s.glb'%id,False,'AUTO'),(SITE+'assets/shelf/%s.glb'%id,True,'WEBP')):
        reset(); obs=load(path)+[glass()]
        for q in bpy.context.view_layer.objects: q.select_set(q in obs)
        kw=dict(filepath=path,export_format='GLB',use_selection=True,export_yup=True,export_materials='EXPORT',export_image_format=fmt,export_animations=False,export_vertex_color='NONE')
        if draco: kw.update(export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=13,export_draco_normal_quantization=8,export_draco_texcoord_quantization=12)
        bpy.ops.export_scene.gltf(**kw)
    reset(); obs=load(SITE+'get/%s.glb'%id); gpu()
    for q in bpy.context.view_layer.objects: q.select_set(q in obs)
    bpy.ops.wm.usd_export(filepath=SITE+'get/%s.usdz'%id,selected_objects_only=True,export_materials=True,generate_preview_surface=True,export_textures_mode='NEW',overwrite_textures=True,convert_orientation=True,export_global_up_selection='Y',export_global_forward_selection='NEGATIVE_Z',root_prim_path='/root',export_lights=False,export_cameras=False)
    for q in obs:          # for the picture only: clear glass that keeps its reflections (a plain alpha would fade them away)
        m=q.data.materials[0]
        if m.name.startswith('dome'):
            nt=m.node_tree; o_=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); gl=nt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.03; gl.inputs['Color'].default_value=(.55,.68,.80,1); lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value=.5; mx=nt.nodes.new('ShaderNodeMixShader'); pw=nt.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.2; ad=nt.nodes.new('ShaderNodeMath'); ad.operation='ADD'; ad.inputs[1].default_value=.07; nt.links.new(lw.outputs['Facing'],pw.inputs[0]); nt.links.new(pw.outputs[0],ad.inputs[0]); nt.links.new(ad.outputs[0],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(gl.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o_.inputs[0])
    picture(SITE+'assets/thumb/%s.webp'%id,obs,(-.45,-1.6,.45),samples=128)
    md=json.load(open(META+id+'.json')); kb=lambda p:round(os.path.getsize(p)/1024); md.update(tris=sum(tris(q) for q in obs),shelf_kb=kb(SITE+'assets/shelf/%s.glb'%id),get_kb=kb(SITE+'get/%s.glb'%id),usdz_kb=kb(SITE+'get/%s.usdz'%id)); md['size']=[.136,.136,.178]; json.dump(md,open(META+id+'.json','w')); print('SHELF',json.dumps(md))
L={'winter-evergreen':evergreen,'winter-wreath':wreath,'present-red':present_red,'present-green':present_green,'red-ornament':ornament,'paper-star-lantern':star,'snow-globe':snow_globe,'candle':candle}
only=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(L)
for id in only: reset(); L[id](id)
