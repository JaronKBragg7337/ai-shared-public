# Shift, the friend who can become anything: a calm drop of pearl and liquid chrome, 45 cm tall, and the glass egg it comes in. Faces -Y.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from r_lib import *
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def sdf(P):
    """the shape as a distance: round body, a tapering top that ends in a small curl, two soft feet"""
    def sph(c,r): return np.linalg.norm(P-np.array(c),axis=1)-r
    def ell(c,r): r=np.array(r); q=(P-np.array(c)); k0=np.linalg.norm(q/r,axis=1); k1=np.linalg.norm(q/(r*r),axis=1)+1e-9; return k0*(k0-1)/k1
    d=ell((0,.004,.158),(.148,.138,.152)); d=smin(d,sph((0,.004,.262),.100),.09)
    for c,r,k in (((0,.010,.330),.066,.07),((0,.022,.374),.043,.05),((0,.042,.408),.030,.035),((0,.068,.426),.0235,.028),((0,.090,.424),.0195,.02)): d=smin(d,sph(c,r),k)
    for s in (-1,1): d=smin(d,ell((s*.068,-.060,.034),(.056,.074,.036)),.04)
    return d
def grad(P,e=1e-4): return np.stack([(sdf(P+np.eye(3)[i]*e)-sdf(P-np.eye(3)[i]*e))/(2*e) for i in range(3)],1)
def skin(faces=1560,h=.004):
    """an even all-quad skin over the shape, closed, same left and right"""
    import openvdb; lo=np.array((-.20,-.20,-.03)); n=(np.array((.40,.40,.52))/h).astype(int)+1; g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*h for i in range(3)],indexing='ij'),-1).reshape(-1,3); d=np.concatenate([sdf(g[i:i+200000]) for i in range(0,len(g),200000)]); d=np.maximum(d,-g[:,2]).reshape(n).astype(np.float32)
    G=openvdb.FloatGrid(1.0); G.copyFromArray(d); P,Q=G.convertToQuads(0.0); me=bpy.data.meshes.new('raw'); me.from_pydata([tuple(lo+p*h) for p in P],[],[tuple(int(i) for i in q) for q in Q]); o=bpy.data.objects.new('raw',me); bpy.context.scene.collection.objects.link(o); act(o); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=5e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    bpy.ops.object.quadriflow_remesh(use_mesh_symmetry=False,use_preserve_sharp=False,use_preserve_boundary=False,smooth_normals=True,mode='FACES',target_faces=faces,seed=1); me=o.data; P=np.array([tuple(v.co) for v in me.vertices]); F=[tuple(p.vertices) for p in me.polygons]
    for _ in range(3): N=grad(P); q=np.linalg.norm(N,axis=1); up=P[:,2]>.004; P[up]-=(N/(q**2)[:,None]*sdf(P)[:,None])[up]
    P[:,2]=np.maximum(P[:,2],0); bpy.data.objects.remove(o); e={}; [e.__setitem__(tuple(sorted((f[i],f[i-1]))),e.get(tuple(sorted((f[i],f[i-1]))),0)+1) for f in F for i in range(len(f))]; print('NOTE quads',sum(len(f)==4 for f in F),'of',len(F),'verts',len(P),'closed',all(v==2 for v in e.values())); return P,F
def creature():
    M('pearl',.13,.88); M('eye',.05); P,F=skin(); assert len(F)<2500; me=bpy.data.meshes.new('friend'); me.from_pydata([tuple(p) for p in P],[],F); me.materials.append(bpy.data.materials['pearl']); me.uv_layers.new(name='uv'); me.color_attributes.new('c','FLOAT_COLOR','CORNER'); [setattr(p,'use_smooth',True) for p in me.polygons]; me.update(); o=bpy.data.objects.new('friend',me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    A,B,C,D=hx('#dfe0ea'),hx('#ffb9a4'),hx('#8fd8cc'),hx('#ab9af0')
    def col(p,n,c):
        q=p*9; a=noise.noise(q)*.5+.5; b=noise.noise(q*.8+Vector((9,4,2)))*.5+.5; r=mix(A,mix(C,D,ss(.35,.65,a)),.55*ss(.30,.75,b)+.25*ss(.1,-.8,n.z)); r=mix(r,B,.55*ss(.45,.8,noise.noise(q*.7+Vector((3,8,5)))*.5+.5)); 
        for s in (-1,1): d=(p-Vector((s*.082,-.118,.198))).length; r=mix(r,hx('#ff9f96'),.55*math.exp(-(d/.022)**2)) if p.y<0 else r
        return r
    paint(o,col); ed=[(e.vertices,(me.vertices[e.vertices[0]].co-me.vertices[e.vertices[1]].co).length) for e in me.edges]; print('NOTE edges min/mean/max',min(l for _,l in ed),sum(l for _,l in ed)/len(ed),max(l for _,l in ed)); obs=[o]
    for s,nm in ((1,'eye_l'),(-1,'eye_r')):   # its own left is +X
        x,z=s*.047,.236; y=-.3; 
        for _ in range(60): y+=float(sdf(np.array([[x,y,z]]))[0])*.9
        n=Vector(grad(np.array([[x,y,z]]))[0]).normalized(); c=Vector((x,y,z))-n*.0015; R=(-n).to_track_quat('Y','Z').to_matrix().to_4x4(); k=S(nm); k.m('eye','#141218'); k.ball(c,(.0170,.0090,.0245),18,12,R); k.m('glow','#ffffff'); k.ball(c+R.to_3x3()@Vector((-.0045,-.0072,.0085)),(.0040,.0016,.0046),10,6,R); k.ball(c+R.to_3x3()@Vector((.0050,-.0076,-.0085)),(.0020,.0010,.0022),8,5,R); obs.append(k.build(c))
    note('friend-shift',eyes=[[round(v,4) for v in o.location] for o in obs[1:]],height=round(float(P[:,2].max()),3)); return obs
@item('friend-shift',thumb=th((-.55,-1.5,.30),1.08,dark=.25,expo=.55),views=[(-.5,-1.5,.3),(1.5,-.3,.2),(.2,1.5,.5)],parts=True,centre=False,ground=False,size=1024,shelf=512,ao_dist=.10,ao=.35)
def a(): return creature()
@item('friend-egg',thumb=th((-.8,-1.4,.42),1.1,dark=.1,expo=.35),views=[(-.7,-1.5,.4),(1.5,-.3,.25),(.4,1.4,.6)],parts=True,centre=False,ground=False,size=1024,shelf=512,ao_dist=.08,alpha=True,glass=('glass',))
def a():
    wood='#5b331c'; metal='#d9a441'; M('walnut',.38,var=.20,vs=38,stretch=(1.1,7,7),var2=(tuple(v*.45 for v in hx(wood)),.50,.72,11)); M('brass',.20,1,var=.04,vs=70); M('moss',.95,var=.45,vs=170,var2=(hx('#a9b84a'),.52,.70,40)); M('stone',.7,var=.2,vs=60); M('glass_',.04); bpy.data.materials['glass_'].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.24
    egg=lambda z:.128*math.sqrt(max(0,1-((z-.142)/(.142 if z<.142 else .200))**2)); Z0,ZC=.030,.205; bz=.026
    k=S('base'); k.m('walnut',wood); k.turn([(0,0),(.094,0),(.100,.004),(.1010,.012),(.0960,.0225),(.086,.0265),(.074,.0275),(0,.0275)],seg=44); k.m('brass',metal); k.turn([(.0995,.0075),(.1022,.0085),(.1022,.0115),(.0995,.0125)],seg=44,close=True); r0=egg(Z0); k.turn([(r0-.004,.026),(r0+.010,.026),(r0+.010,.031),(r0+.004,.0345),(r0-.004,.0345)],seg=36,close=True)
    rc=egg(ZC); k.turn([(rc-.0022,ZC-.004),(rc+.0036,ZC-.004),(rc+.0036,ZC+.002),(rc-.0022,ZC+.002)],seg=44,close=True); k.pipe([Vector((-.016,rc+.008,ZC)),Vector((.016,rc+.008,ZC))],.0056,10); k.pipe([Vector((0,rc+.004,ZC-.002)),Vector((0,egg(.13)+.004,.13)),Vector((0,r0+.012,.034))],[.0042,.0038,.0046],8,sub=5); 
    k.m('brass',metal); k.rbox((0,-(rc+.005),ZC-.004),(.018,.006,.014),.002,2); b1=k.build(); k=S('moss'); k.m('moss','#4d6b2a'); mr=lambda q:lerp(0,egg(.062)-.006,q); k.grid([[Vector((math.cos(a)*mr(q),math.sin(a)*mr(q),.036+z)) for a in [i/30*T for i in range(30)]] for q,z in ((.72,0),(.93,.012),(.99,.022),(.93,.031),(.75,.036),(.5,.034),(.25,.030),(.001,.029))],cv=True); m=jig(k.build(sharp=80),.007,34,2)
    k=S('bits'); random.seed(5)
    for x,y,r,c in ((-.058,-.034,.0165,'#b9b2a6'),(-.034,-.055,.0110,'#8f8a82'),(.060,-.030,.0130,'#cfc6b6')): k.m('stone',c); k.ico((x,y,.068),(r,r*.85,r*.68),2)
    for i,(x,y,h,l) in enumerate(((.052,.040,.085,1),(.060,.030,.060,.8),(.040,.052,.055,.8))):   # a small fern
        tip=Vector((x*1.05,y*1.05,.066+h)); k.m('moss','#5d8a35'); k.pipe([Vector((x*.9,y*.9,.062)),Vector((x*.96,y*.96,.066+h*.6)),tip],.0011,4,sub=3)
        for q in range(7):
            t=.30+q*.11; c=Vector((x*.9,y*.9,.062)).lerp(tip,t); 
            for s in (-1,1): d=(Vector((-y,x,0)).normalized()*s+Vector((0,0,.35))).normalized(); w=.020*l*(1.15-t); u=Vector((0,0,1)); k.poly([c,c+d*w*.5+u*.003,c+d*w,c+d*w*.5-u*.003],toward=c+Vector((-x,-y,1.5)))
    b=join([b1,m,k.build()],'base'); g=S('glass'); g.m('glass_','#d6ece8'); g.turn([(egg(z),z) for z in [lerp(Z0+.002,ZC,i/11) for i in range(12)]],seg=44); gl=g.build(recalc=True)
    H=Vector((0,rc+.008,ZC)); RR=Matrix.Translation(H)@Matrix.Rotation(math.radians(-78),4,'X')@Matrix.Translation(-H); l=S('lid'); l.stack=[RR]; l.m('brass',metal); l.turn([(rc-.0022,ZC+.0035),(rc+.0036,ZC+.0035),(rc+.0036,ZC+.0095),(rc-.0022,ZC+.0095)],seg=44,close=True); l.rbox((0,rc+.004,ZC+.006),(.014,.014,.007),.002,2); l.rbox((0,-(rc+.005),ZC+.007),(.016,.006,.009),.002,2)
    top=.342; l.turn([(.0125,top-.004),(.0130,top-.0005),(.0070,top+.003),(.0050,top+.008),(.0085,top+.014),(.0095,top+.019),(.0070,top+.025),(0,top+.027)],seg=20); lg=S('glass_lid'); lg.stack=[RR]; lg.m('glass_','#d6ece8'); lg.turn([(egg(z),z) for z in [lerp(ZC+.004,top,math.sin(i/11*math.pi/2)) for i in range(12)]],seg=44)
    note('friend-egg',hinge=[0,round(H.y,4),ZC],lid_open_deg=78,lid_note='lid and glass_lid are drawn open; their origin is the hinge. Turn both by +78 degrees about X to close',floor=[0,0,.070],inside_radius=round(egg(.1),3)); return [b,gl,l.build(H),lg.build(H)]
if __name__=='__main__': run()
