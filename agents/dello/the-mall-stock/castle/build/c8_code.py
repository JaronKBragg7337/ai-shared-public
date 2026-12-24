# castle aisle, batch 8: the things the Kingdom draws in code (sack, sickle, flail, scoop, seed bag, granary, kitchen garden), taken from the running game and given real surfaces
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c4_people import *; from kp import *; import kk,random; _n,_mul=kk._n,kk._mul
RAW='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_castle/raw/'
PIC={'hessian_230':('hessian_230.webp',.94),'rough_wood':('rough_wood.webp',.82),'brown_leather':('brown_leather.webp',.62),'thatch_roof_angled':('thatch_roof_angled.webp',.92),'crop':('crop.jpg',.9)}
def raw(f,drop=()):
    reset(); bpy.ops.import_scene.gltf(filepath=RAW+f+'.glb'); O=[]
    for o in [o for o in bpy.data.objects if o.type=='MESH']:
        if any(o.name.startswith(d) for d in drop) or not o.data.color_attributes: bpy.data.objects.remove(o); continue
        o.data.transform(o.matrix_world); o.parent=None; o.matrix_world=Matrix.Identity(4); o.data.color_attributes[0].name='c'; k=base(o.data.materials[0].name); m=bpy.data.materials.new(o.name.split('.')[0]+'_m'); p=PIC.get(k); paper(m,TX+p[0] if p else None,p[1] if p else .85,0); o.data.materials.clear(); o.data.materials.append(m); [setattr(q,'material_index',0) for q in o.data.polygons]; O.append(o); weld(o)
    bpy.context.view_layer.update()
    for o in O: act(o); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40))
    for o in list(bpy.data.objects):
        if o.type!='MESH': bpy.data.objects.remove(o)
    bpy.context.view_layer.update(); P=np.array([tuple(v.co) for o in O for v in o.data.vertices]); print('SIZE',f,P.min(0).round(2),P.max(0).round(2),[o.name for o in O]); return O
def put(obs,M):
    for o in obs: o.data.transform(M)
def rest(obs,mid=True):
    P=np.array([tuple(v.co) for o in obs for v in o.data.vertices]); a,b=P.min(0),P.max(0); put(obs,Matrix.Translation((-(a[0]+b[0])/2 if mid else 0,-(a[1]+b[1])/2 if mid else 0,-a[2])))
def by_colour(o,test,mat):
    """give the faces whose own colour passes the test another surface"""
    ca=o.data.color_attributes['c']; o.data.materials.append(mat); n=0
    for p in o.data.polygons:
        c=np.mean([ca.data[l if ca.domain=='CORNER' else o.data.loops[l].vertex_index].color[:3] for l in p.loop_indices],0)
        if test(c): p.material_index=len(o.data.materials)-1; n+=1
    print('-- surface',mat.name,n,'of',len(o.data.polygons)); return o
def steel(name='blade',rough=.34,dye=(.62,.62,.60)): m=bpy.data.materials.new(name); paper(m,None,rough,1,dye,vc=False); return m
def peep8():
    for f in ('sack','gear','seedbag','granary','beds'):
        O=raw(f,('Granary shadow',))
        if f=='gear':
            for i,o in enumerate(O): put([o],Matrix.Translation((i*.42-.6,0,0)))
        rest(O); P=np.array([tuple(v.co) for o in O for v in o.data.vertices]); R=float(np.linalg.norm(P.max(0)-P.min(0))); z=float(P.max(0)[2])/2; shots(TMP+'/look/raw8_%s_%%d.jpg'%f,O,[(z,R*1.55,z+R*(1.0 if f=='gear' else .55),-30,50),(z,R*1.55,z+R*.3,150,50)])
def get(f,*names): O=raw(f,('Granary shadow',)); K=[o for o in O if any(o.name.startswith(n) for n in names)]; [bpy.data.objects.remove(o) for o in O if o not in K]; return K
def rounder(o,cuts=1,k=.9): weld(o); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.03],cuts=cuts,smooth=k,use_grid_fill=True); bm.to_mesh(o.data); bm.free(); unnormal(o)
def cloth_sack(id): O=raw('sack'); [rounder(o) for o in O]; rest(O); small(id,O,size=768,shelf=384,view=(-.7,-1.5,.45))
def by_place(o,test,mat):
    o.data.materials.append(mat); n=0
    for p in o.data.polygons:
        if test(p.center,p.normal): p.material_index=len(o.data.materials)-1; n+=1
    print('INFO surface',mat.name,n,'of',len(o.data.polygons))
def sickle(id):
    O=get('gear','Harvest sickle'); o=O[0]; P=np.array([tuple(v.co) for v in o.data.vertices]); hx=P[abs(P[:,1]-(P[:,1].max() if abs(P[P[:,1]>P[:,1].max()-.02][:,0]).max()<.04 else P[:,1].min()))<.05][:,0].max(); print('INFO handle half width',round(float(hx),3)); by_colour(o,lambda c:max(c)-min(c)<.10 and max(c)>.12,steel()); k=len(o.data.materials)-1
    for p in o.data.polygons:
        if p.center.x>hx+.006 or p.center.y<-.024: p.material_index=k
    put(O,Matrix.Rotation(math.radians(-28),4,'Z')); rest(O); small(id,O,size=512,shelf=320,view=(-.5,-1.0,1.35))
def flail(id):
    O=raw('gear'); S=next(o for o in O if o.name.startswith('Flail staff')); B=next(o for o in O if o.name.startswith('Flail beater')); [bpy.data.objects.remove(o) for o in O if o not in (S,B)]
    P=np.array([tuple(v.co) for v in S.data.vertices]); lo,hi=P.min(0),P.max(0); print('INFO staff',lo.round(3),hi.round(3)); Q=np.array([tuple(v.co) for v in B.data.vertices]); print('INFO beater',Q.min(0).round(3),Q.max(0).round(3))
    # the staff runs along Y with its joint at one end: lay the beater back beside it
    e=lo[1] if abs(lo[1])>abs(hi[1]) else hi[1]; s=-1 if e<0 else 1; q=Q.min(0)[1]+Q.max(0)[1]; put([B],Matrix.Rotation(math.radians(180 if (q>0)==(s>0) else 0),4,'Z')); put([B],Matrix.Rotation(math.radians(-32*s),4,'Z')); put([B],Matrix.Translation((.030,e+.052*s,0))); put([S,B],Matrix.Rotation(math.radians(60),4,'Z')); O=[S,B]
    c=C('fl',91); r=Matrix.Rotation(math.radians(60),4,'Z'); L=[Vector((0,e-.012*s,.012)),Vector((.004,e+.034*s,.016)),Vector((.020,e+.062*s,.004)),Vector((.034,e+.040*s,-.004)),Vector((.022,e+.020*s,-.010)),Vector((.004,e-.004*s,-.008))]; c.pipe([r@p for p in curve(L,3)],.0042,6,'leather',(.8,.55,.42)); bpy.context.view_layer.update(); O+=c.done(); rest(O); small(id,O,size=768,shelf=384,view=(-.4,-1.0,1.25))
def scoop(id):
    O=get('gear','Bentwood'); o=O[0]; P=np.array([tuple(v.co) for v in o.data.vertices]); zt=P[:,2].max(); B=P[P[:,2]>zt-.012]; r=(B[:,0].max()-B[:,0].min())/2; cx=(B[:,0].max()+B[:,0].min())/2; cy=float(np.median([p[1] for p in B if abs(p[0]-B[:,0].max())<.02 or abs(p[0]-B[:,0].min())<.02])); w=bpy.data.materials.new('grain'); z0=P[:,2].min(); by_place(o,lambda c,n:math.hypot(c.x-cx,c.y-cy)<r*.86 and c.z>z0+.03 and (n.z>.55 or math.hypot(c.x-cx,c.y-cy)<r*.80),w); ca=o.data.color_attributes['c']; R=random.Random(4)
    for p in o.data.polygons:
        if p.material_index:
            t=R.uniform(.80,1.2) if p.area<.00012 else 1
            for l in p.loop_indices: ca.data[l if ca.domain=='CORNER' else o.data.loops[l].vertex_index].color=(.62*t,.42*t,.17*t,1)
    kk.kk_mats(); put(O,Matrix.Rotation(math.radians(-55),4,'Z')); rest(O); small(id,O,size=768,shelf=320,view=(-.7,-1.2,1.0))
def seed_bag(id):
    O=raw('seedbag'); P=np.array([tuple(v.co) for o in O for v in o.data.vertices]); z0,z1=P[:,2].min(),P[:,2].max(); B=P[P[:,2]<z0+.12]; bc=(B[:,:2].min(0)+B[:,:2].max(0))/2; T=P[P[:,2]>z1-.02]; tc=T[:,:2].mean(0); rim=z0+.20
    for o in O:
        for v in o.data.vertices: k=max(0,(v.co.z-rim)/(z1-rim)); v.co.x+=(bc[0]-tc[0])*k-bc[0]; v.co.y+=(bc[1]-tc[1])*k-bc[1]; v.co.z-=z0-.62
        unnormal(o)
    P=np.array([tuple(v.co) for o in O for v in o.data.vertices]); top=P[:,2].max(); T=P[P[:,2]>top-.05]; print('INFO strap top',top.round(3),T.min(0).round(3),T.max(0).round(3)); back=P[:,1].max()+.055
    c=C('peg',92); c.board((0,back,.04),(0,back,top+.12),.07,.07,'oak',(0,-1,0)); c.board((-.24,back,.035),(.24,back,.035),.085,.07,'oak',(0,0,1)); c.board((0,back-.38,.035),(0,back+.20,.035),.085,.07,'oak',(0,0,1)); c.pipe([(0,back,top-.022),(0,(T[:,1].min()+T[:,1].max())/2-.05,top-.018),(0,T[:,1].min()-.03,top-.006)],[.013,.012,.011],10,'timber'); bpy.context.view_layer.update(); O+=c.done(); small(id,O,size=1024,shelf=448,view=(-.8,-1.4,.55))
def granary(id):
    O=raw('granary',('Granary shadow',)); th=next(o for o in O if 'thatch' in o.name); paper(th.data.materials[0],TX+'thatch_roof_angled.webp',.95,0,(1.75,1.5,1.05)); wh=[o for o in O if 'Wheat' in o.name]; [paper(o.data.materials[0],TX+'crop.jpg',.9,0,(1.25,1.15,1)) for o in wh]
    for o in O:
        if o not in wh and o is not th: m=o.data.materials[0]; paper(m,TX+'rough_wood.webp',.85,0,(1.5,1.38,1.22))
    rest(O); put(O,Matrix.Rotation(math.radians(90),4,'Z')); finish(id,O,size=2048,shelf=640,ao_dist=.6,view=(-.9,-1.4,.55))
def garden(id):
    O=raw('beds'); E=next(o for o in O if o.name.startswith('Earth')); nrm=E.data; soil=PICM('soil') if 0 else None
    P=np.array([tuple(v.co) for o in O for v in o.data.vertices]); x0,y0=P[:,:2].min(0); x1,y1=P[:,:2].max(0); c=C('plot',93); X,Y=2.62,3.80; cx,cy=0,(y0+y1)/2*0
    # turned earth: the mounds keep their shape and take a real soil surface
    m=bpy.data.materials.new('earth'); m.use_nodes=True; m['kk']=1; m['done']=1; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.96; tc=_n(nt,'ShaderNodeTexCoord'); mp=_n(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.8,)*3; t=_n(nt,'ShaderNodeTexImage',projection='BOX',projection_blend=.3); t.image=bpy.data.images.load(TX+'brown_mud_dry.webp',check_existing=True); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],t.inputs[0]); nt.links.new(_mul(nt,t.outputs[0],(.62,.50,.40)),b.inputs['Base Color']); E.data.materials.append(m); n=0
    ca=E.data.color_attributes['c']
    for p in E.data.polygons:
        if p.center.z<.16 and p.area>.004: p.material_index=1; n+=1
    print('INFO soil faces',n,'of',len(E.data.polygons),'plot',x0,x1,y0,y1); g=bpy.data.meshes.new('ground'); N_=26; V=[((i/N_-.5)*2*X,(j/N_-.5)*2*Y,.035+.018*NZ.noise(Vector((i*.9,j*.9,0)))) for j in range(N_+1) for i in range(N_+1)]; g.from_pydata(V,[],[(j*(N_+1)+i,j*(N_+1)+i+1,(j+1)*(N_+1)+i+1,(j+1)*(N_+1)+i) for j in range(N_) for i in range(N_)]); g.uv_layers.new(name='UVMap'); [setattr(p,'use_smooth',True) for p in g.polygons]; g.materials.append(m); go=bpy.data.objects.new('ground',g); bpy.context.scene.collection.objects.link(go)
    for a,b_ in (((-X-.03,-Y,.08),(X+.03,-Y,.08)),((-X-.03,Y,.08),(X+.03,Y,.08))): c.board(a,b_,.16,.055,'oak',(0,-1 if a[1]<0 else 1,0))
    for sx in (1,-1): c.board((sx*X,-Y,.08),(sx*X,Y,.08),.16,.055,'oak',(sx,0,0)); [c.board((sx*(X-.05),sy*(Y-.05),0),(sx*(X-.05),sy*(Y-.05),.24),.07,.07,'timber',(0,-1,0)) for sy in (1,-1)]
    bpy.context.view_layer.update(); O+=[go]+c.done(); finish(id,O,size=2048,shelf=512,ao_dist=.25,uv_angle=80,view=(-1.0,-1.35,.95))
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    if a and a[0]=='peep': peep8()
    else: run({'kingdom-cloth-sack':cloth_sack,'kingdom-sickle':sickle,'kingdom-flail':flail,'kingdom-grain-scoop':scoop,'kingdom-seed-bag':seed_bag,'kingdom-raised-granary':granary,'kingdom-kitchen-garden':garden})
