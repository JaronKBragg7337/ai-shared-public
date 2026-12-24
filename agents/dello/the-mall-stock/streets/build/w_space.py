# Liftoff: globes from real public data (The Cosmos' own copies) and the Space You Land shapes as display models
import sys,os,re,base64; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from w_common import *
from shelf import _py
def mat(name,color,rough=.5,metal=0,img=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if img: t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=img; m.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
    return m
def stand(R,cz):
    """walnut foot, brass post and half ring to hold a globe"""
    k=K('stand'); k.tex('oak',(.55,.34,.22)); k.lathe([(0,0),(.105,0),(.108,.012),(.092,.028),(.03,.04),(0,.04)],seg=32)
    k.set((.72,.52,.18),.28,1); k.cyl((0,0,.03),(0,0,cz-R-.012),.011,seg=10)
    r=R+.014; tilt=math.radians(23.4); P=lambda a:(r*math.sin(a),0,cz-r*math.cos(a))
    k.tube([P(-tilt+i*(math.pi)/24) for i in range(25)],.0055,8)
    for a in (-tilt,math.pi-tilt): k.cyl(P(a),(R*.99*math.sin(a),0,cz-R*.99*math.cos(a)),.006,seg=8)
    o=k.build(); rk_materials(); return o
def globe(img):
    def f(id):
        im=bpy.data.images.load(img,check_existing=True); R=.15; cz=.245
        bpy.ops.mesh.primitive_uv_sphere_add(segments=56,ring_count=28,radius=R); o=bpy.context.object; o.name='globe'; bpy.ops.object.shade_smooth()
        o.data.transform(Matrix.Rotation(math.radians(23.4),4,'Y')@Matrix.Rotation(math.radians(-90),4,'Z')); o.location=(0,0,cz); o.data.materials.append(mat('map',(1,1,1),.55,0,im)); bpy.context.view_layer.update()
        finish(id,[o,stand(R,cz)],size=1024,shelf=1024 if False else 512,view=(-.5,-1.6,.45),ao=.25,ao_dist=.05)
    return f
def moon(id):
    js=open(S+'lola-data.js').read(); B=js[js.index('export const B64'):]; raw=base64.b64decode(re.search(r'"?albedo"?\s*:\s*[\'"`]([A-Za-z0-9+/=]+)',B).group(1))
    # as lola.js reads it: raw deflate, then LEB128 zig-zag deltas from the left neighbour (first of a row from the one above)
    import zlib; by=zlib.decompress(raw,-15); g=np.zeros((180,360),np.int32); p_=0
    for j in range(180):
        for i in range(360):
            v=sh=0
            while True:
                c=by[p_]; p_+=1; v|=(c&127)<<sh; sh+=7
                if c<128: break
            d=(v>>1)^-(v&1); g[j,i]=d+(g[j,i-1] if i else (g[j-1,0] if j else 0))
    print('MOON',g.min(),g.max(),p_,len(by)); p=TMP+'/moon.png'; np.save(p+'.npy',np.clip(g,0,255).astype(np.uint8))
    _py("import numpy as np,sys; from PIL import Image; Image.fromarray(np.load(sys.argv[1])).resize((1440,720),Image.BICUBIC).convert('RGB').save(sys.argv[2])",p+'.npy',p)
    globe(p)(id)
def cylinder_or(o): return len(o.data.polygons)>12
def syl(src,scale,plinth,view,panel=True):
    def f(id):
        A=load(S+src+'.glb'); flatten(A)
        for o in A:
            o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4)
        P=np.array([v.co[:] for o in A for v in o.data.vertices]); lo,hi=P.min(0),P.max(0); c=Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]))
        col={'dark':((.045,.052,.065),.45,.6),'steel':((.33,.36,.40),.38,.65),'red':((.45,.018,.012),.35,.2),'glass':((.02,.09,.13),.05,.6),'glow':((.9,.35,.05),.4,0),'wall':((.56,.55,.50),.6,.15),'blue':((.035,.09,.19),.45,.35),'orange':((.75,.21,.015),.4,.2)}
        done=set(); out=[]
        for o in A:
            for m in o.data.materials:
                if m.name in done: continue
                done.add(m.name); n=m.name.split('.')[0]; cc,r,mt=col.get(n,((.4,.4,.4),.5,0)); b=m.node_tree.nodes.get('Principled BSDF')
                for s_,v in (('Base Color',(*cc,1)),('Roughness',r),('Metallic',mt),('Alpha',1),('Emission Strength',0)):
                    for l in list(b.inputs[s_].links): m.node_tree.links.remove(l)
                    b.inputs[s_].default_value=v
            o.data.transform(Matrix.Scale(scale,4)@Matrix.Translation(-c))
            # soften every hard block edge so it catches the light
            bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); w=min(o.dimensions) if o.dimensions.length else .02
            e=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>.9]
            if e: bmesh.ops.bevel(bm,geom=e,offset=min(.09*scale,max(w,.001)*.22),segments=2,affect='EDGES',profile=.5,clamp_overlap=True)
            bm.to_mesh(o.data); bm.free()
        P=np.array([v.co[:] for o in A for v in o.data.vertices]); lo,hi=P.min(0),P.max(0)
        if plinth:
            k=K('stand'); h=plinth
            k.tex('oak',(.42,.26,.17)); k.box(0,0,0,(hi[0]-lo[0])*1.15,(hi[1]-lo[1])*1.12,.035,.008); k.set((.72,.52,.18),.3,1); k.box(0,(lo[1]-hi[1])*.56-.002,.008,.12,.006,.02,.001)
            for o in A: o.data.transform(Matrix.Translation((0,0,.035+h)))
            if h: k.set((.65,.66,.68),.25,1); [k.cyl((0,y,.03),(0,y,.035+h+.04),.009,seg=10) for y in (-.12,.12)]
            s=k.build(); rk_materials(); A=A+[s]
        finish(id,A,size=1024,tris_max=8000,view=view,ao_dist=.08 if plinth else .25,ao=.6)
    return f
run({'space-earth-globe':globe(S+'earth-2k.jpg'),'space-moon-globe':moon,'space-jupiter-globe':globe(S+'jupiter-1k.jpg'),'space-callisto-globe':globe(S+'callisto-1k.jpg'),
 'space-gunship-model':syl('fortis-gunship',.07,.06,(-1.3,-1.2,.7)),
 'space-habitat-model':syl('fortis-habitat',.045,.0001,(-1.1,-1.4,.65)),
 'space-cargo-crate':syl('industrial-prop',.5,None,(-1.1,-1.4,.75))})
