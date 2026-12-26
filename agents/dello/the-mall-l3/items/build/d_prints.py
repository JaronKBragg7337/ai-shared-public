# Framed prints of pictures drawn by HB Render, our own renderer. Real wood frame with mitred corners, pale mount with a bevelled window, paper back with a hanging wire.
#   blender -b --python d_prints.py -- <ids>
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from l3_common import *
A='C:/Users/lilli/AI-Shared/agents/dello/hb-render/pictures/'; R='C:/Users/lilli/Projects/hb-render/out/'; D='C:/Users/lilli/Projects/hb-render-dello/'
def m_(n,col=(1,1,1),ro=.6,img=None,me=0,scale=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=ro; b.inputs['Metallic'].default_value=me; b.inputs['Base Color'].default_value=(*col,1)
    if img: u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='uv'; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img,check_existing=True); t.extension='EXTEND' if n in('sign','cap') else 'REPEAT'; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.clamp_result=False; x.inputs[0].default_value=1; x.inputs[7].default_value=(*col,1); nt.links.new(u.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],x.inputs[6]); nt.links.new(x.outputs[2],b.inputs['Base Color'])
    return m
def prep(id,src,crop,ratio,W,H,title,gain=1.):
    """the picture as it will be printed, and the line of lettering under it"""
    p,q=SH.TMP+'/'+id+'.png',SH.TMP+'/'+id+'_cap.png'
    SH._py("""
import sys,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
src,p,q,x0,y0,x1,y1,rat,title,font,gain=sys.argv[1:]; a=Image.open(src).convert('RGB'); w,h=a.size; a=a.crop((int(float(x0)*w),int(float(y0)*h),int(float(x1)*w),int(float(y1)*h))); w,h=a.size; W=2048 if float(rat)>=1 else int(2048*float(rat)); H=int(W/float(rat)); a=a.resize((W,H),Image.LANCZOS)
if w<W: a=a.filter(ImageFilter.UnsharpMask(1.6,45,2))
g=float(gain)
if g!=1: v=np.asarray(a,np.float32)/255; v=1-(1-v)**g; a=Image.fromarray((v*255+.5).astype(np.uint8))
a.save(p)
c=Image.new('RGB',(2400,100),(243,240,232)); d=ImageDraw.Draw(c); f=ImageFont.truetype(font,58); f.set_variation_by_axes([480]) if hasattr(f,'set_variation_by_axes') else None; d.text((14,50),title,font=f,fill=(74,68,60),anchor='lm'); f=ImageFont.truetype(font,46); f.set_variation_by_axes([450]); d.text((2386,52),'HB Render',font=f,fill=(110,102,92),anchor='rm'); c.save(q)
""",src,p,q,*crop,ratio,title,HOUSE+'/../fonts/EBGaramond.ttf',gain); return p,q
def framed(id,src,title,frame='oak',W=.90,ratio=16/9,crop=(0,0,1,1),mat=.066,gain=1.,low=.016):
    """W is the outside width"""
    fw=.024; iw=W-2*(fw+mat); ih=iw/ratio; H=ih+2*(fw+mat)+low; pic,cap=prep(id,src,crop,ratio,W,H,title,gain); V=[];F=[];U=[];M=[]; mats=['fr','mat','core','sign','cap','kraft','metal','cord']
    def q(P,m,uv=None,out=None):
        P=[Vector(p) for p in P]; n=(P[1]-P[0]).cross(P[2]-P[0])
        uv=uv or [(p.x*2,p.z*2) for p in P]
        if out is not None and n.dot(Vector(out))<0: P=P[::-1]; uv=uv[::-1]
        b=len(V); V.extend(P); F.append(list(range(b,b+len(P)))); U.extend(uv); M.append(mats.index(m))
    x0,x1=-W/2,W/2; X0,X1=-iw/2,iw/2; Z0=fw+mat+low; Z1=Z0+ih; DP=.030
    # the frame: one moulding, four mitred lengths. (in from the outside edge, depth: 0 = front)
    pr=[(0,DP),(0,.0050),(.0012,.0022),(.0042,.0006),(.0080,0),(.0150,.0002),(.0185,.0016),(.0198,.0042),(.0206,.0052),(.0226,.0052),(.0240,.0066),(.0240,.0150)]; L=[0]
    for a,b in zip(pr,pr[1:]): L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    rs=np.random.RandomState(abs(hash(title))%9999 if 0 else sum(map(ord,title)))
    for side in range(4):
        ou=rs.rand(2)*3
        for i in range(len(pr)-1):
            P=[];uv=[]
            for (a,dp),l,e in((pr[i],L[i],0),(pr[i+1],L[i+1],0),(pr[i+1],L[i+1],1),(pr[i],L[i],1)):
                if side<2: s=(a if side==0 else H-a); x=(x0+a) if not e else (x1-a); P.append((x,dp,s)); uv.append((l/.55+ou[1],x/.55+ou[0]))
                else: x=(x0+a) if side==2 else (x1-a); z=a if not e else H-a; P.append((x,dp,z)); uv.append((l/.55+ou[1],z/.55+ou[0]))
            c=sum((Vector(p) for p in P),Vector())/4; k=pr[i]; k2=pr[i+1]; t=(k2[0]-k[0],k2[1]-k[1]); nn=(-t[1],t[0]) ; nn=(t[1],-t[0]) if 0 else nn   # outward: away from the wood, in (inward, depth) terms
            inn={0:(0,0,1),1:(0,0,-1),2:(1,0,0),3:(-1,0,0)}[side]; o=Vector(inn)*(-nn[0]*-1)+Vector((0,1,0))*(nn[1]*1); o=Vector(inn)*(t[1])+Vector((0,1,0))*(-t[0]); q(P,'fr',uv,out=o)
    # mount: four strips around the window, a strip of it carries the title; the bevel shows its white core
    my=.0100; py=my+.0022; a0,a1=x0+fw-.001,x1-fw+.001; b0,b1=fw-.001,H-fw+.001; bv=.0022; cz1=Z0-.0095; cz0=cz1-iw/24
    q([(a0,my,Z1),(a1,my,Z1),(a1,my,b1),(a0,my,b1)],'mat',out=(0,-1,0)); q([(a0,my,Z0),(X0,my,Z0),(X0,my,Z1),(a0,my,Z1)],'mat',out=(0,-1,0)); q([(X1,my,Z0),(a1,my,Z0),(a1,my,Z1),(X1,my,Z1)],'mat',out=(0,-1,0))
    q([(a0,my,cz1),(a1,my,cz1),(a1,my,Z0),(a0,my,Z0)],'mat',out=(0,-1,0)); q([(a0,my,b0),(a1,my,b0),(a1,my,cz0),(a0,my,cz0)],'mat',out=(0,-1,0)); q([(a0,my,cz0),(X0,my,cz0),(X0,my,cz1),(a0,my,cz1)],'mat',out=(0,-1,0)); q([(X1,my,cz0),(a1,my,cz0),(a1,my,cz1),(X1,my,cz1)],'mat',out=(0,-1,0)); q([(X0,my,cz0),(X1,my,cz0),(X1,my,cz1),(X0,my,cz1)],'cap',[(0,0),(1,0),(1,1),(0,1)],(0,-1,0))
    B=[(X0,Z0),(X1,Z0),(X1,Z1),(X0,Z1)]; I=[(X0+bv,Z0+bv),(X1-bv,Z0+bv),(X1-bv,Z1-bv),(X0+bv,Z1-bv)]
    for i in range(4): j=(i+1)%4; c=Vector((-(B[i][0]+B[j][0]),-1e-3,(Z0+Z1)-(B[i][1]+B[j][1]))); q([(B[i][0],my,B[i][1]),(B[j][0],my,B[j][1]),(I[j][0],py,I[j][1]),(I[i][0],py,I[i][1])],'core',out=c)
    q([(X0+bv,py,Z0+bv),(X1-bv,py,Z0+bv),(X1-bv,py,Z1-bv),(X0+bv,py,Z1-bv)],'sign',[(bv/iw,bv/ih),(1-bv/iw,bv/ih),(1-bv/iw,1-bv/ih),(bv/iw,1-bv/ih)],(0,-1,0))
    # behind: the wood's own back edge, brown paper, two rings and a wire
    fb=.0225
    for i,(p,s) in enumerate((((x0,0),(x1,0)),((x1,0),(x1,H)),((x1,H),(x0,H)),((x0,H),(x0,0)))): f=lambda e:(math.copysign(abs(e[0])-fb,e[0]),e[1]+fb if e[1]==0 else e[1]-fb); q([(p[0],DP,p[1]),(s[0],DP,s[1]),(f(s)[0],DP,f(s)[1]),(f(p)[0],DP,f(p)[1])],'fr',[(v[0]/.5+.3,v[1]/.5) if i%2 else (v[1]/.5+.3,v[0]/.5) for v in(p,s,f(s),f(p))],(0,1,0))
    g=fb-.004; q([(x0+g,DP+.0004,g),(x1-g,DP+.0004,g),(x1-g,DP+.0004,H-g),(x0+g,DP+.0004,H-g)],'kraft',out=(0,1,0))
    me=bpy.data.meshes.new('print'); me.from_pydata([tuple(v) for v in V],[],F); u=me.uv_layers.new(name='uv'); u.data.foreach_set('uv',np.array(U,np.float32).ravel()); me.polygons.foreach_set('material_index',np.array(M,np.int32))
    wood=m_('wood',(.80,.70,.60),.42,HPIC+'oak.webp') if frame=='oak' else m_('wood',(.030,.027,.025),.34)
    for n,mm in(('fr',wood),('mat',m_('mat',(.895,.868,.800),.92)),('core',m_('core',(.97,.96,.93),.9)),('sign',m_('sign',(1,1,1),.62,pic)),('cap',m_('cap',(1,1,1),.92,cap)),('kraft',m_('kraft',(.36,.24,.135),.9)),('metal',m_('metal',(.62,.60,.56),.35,me=1)),('cord',m_('cord',(.55,.53,.50),.45,me=1))): me.materials.append(mm)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth=p.material_index==0
    me.set_sharp_from_angle(angle=math.radians(33)); ob=bpy.data.objects.new('print',me); bpy.context.scene.collection.objects.link(ob); obs=[ob]
    hz=H*.72
    for s in(-1,1):
        bpy.ops.mesh.primitive_torus_add(major_radius=.0085,minor_radius=.0013,major_segments=16,minor_segments=6,location=(s*(W/2-.050),DP+.0022,hz),rotation=(math.radians(90),0,0)); o=bpy.context.object; o.data.materials.append(me.materials[6]); obs.append(o)
        bpy.ops.mesh.primitive_cube_add(size=1,location=(s*(W/2-.028),DP+.0013,hz)); o=bpy.context.object; o.scale=(.030,.0020,.011); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(me.materials[6]); obs.append(o)
    cu=bpy.data.curves.new('w','CURVE'); cu.dimensions='3D'; sp=cu.splines.new('POLY'); n=13; sp.points.add(n-1); hw=W/2-.058
    for i in range(n): t=i/(n-1)*2-1; sp.points[i].co=(t*hw,DP+.0028,hz-.016*(1-abs(t)**2),1)
    cu.bevel_depth=.0011; cu.bevel_resolution=1; o=bpy.data.objects.new('w',cu); bpy.context.scene.collection.objects.link(o); act(o); bpy.ops.object.convert(target='MESH'); o=bpy.context.object; o.data.materials.append(me.materials[7]); [setattr(p,'use_smooth',True) for p in o.data.polygons]; obs.append(o)
    for o in obs[1:]:
        if not o.data.uv_layers.get('uv'): o.data.uv_layers.new(name='uv')
    done(id,obs,size=2048,shelf=1536,q=84,back=.38,boost={'sign':2.1,'cap':2.1,'core':1.},ao=.35,ao_dist=.03,view=(-.55,-1.5,.18)); peek(id,'close',(-.22,-.4,.30),2.8,(-.5,-1.5,.35)); peek(id,'back',(0,0,.5),1.1,(.6,1.5,.25))
P={'print-violin-shop':(A+'final-wide3.png','The violin shop','oak',{}),
 'print-violin-bench':(A+'final-bench3.png','Afternoon at the bench','black',{}),
 'print-five-violins':(A+'final-wall.png','Five on the wall','oak',dict(gain=1.12)),
 'print-quiet-room':(D+'out/dello/bed-new.png','The quiet room','black',dict(gain=1.18)),
 'print-water-on-sand':(R+'bottle-sand.png','Water on sand','oak',{}),
 'print-lighthouse':(R+'before-a-lighthouse-on-a-rocky-shore-at-sunset.png','The lighthouse','oak',{}),
 'print-cabin':(SH.TMP+'/cabin_calm.png','Cabin in the clearing','black',{}),
 'print-red-canoe':(R+'anything-a-red-canoe-on-a-misty-lake-at-dawn.png','Red canoe, still water','black',{}),
 'violin-drawing':(SH.TMP+'/plan_print.jpg','How to draw a violin','oak',dict(W=.62,ratio=1/1.403,mat=.050))}
ITEMS={k:(lambda id,v=v:framed(id,v[0],v[1],v[2],**v[3])) for k,v in P.items()}
if __name__=='__main__': run(ITEMS,os.environ.get('TAG','prints'))
