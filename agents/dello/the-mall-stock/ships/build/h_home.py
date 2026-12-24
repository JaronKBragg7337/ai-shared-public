# Room & Board: Poly Haven furniture (CC0) from our builds
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from h_common import *
from shelf import _py
C='games/corner-cafe/models/'; R='render/assets/models/'
# id, folder, tris, size, view
S=[('gothic-bed',R+'GothicBed_01',9000,1024,(-1.1,-1.3,.8)),('desk-lamp',R+'desk_lamp_arm_01',5000,1024,(-.8,-1.5,.55)),
 ('painted-nightstand',R+'painted_wooden_nightstand',5000,1024,(-.8,-1.5,.7)),('throw-pillows',R+'throw_pillows_01',5000,1024,(-.6,-1.5,.8)),
 ('mid-century-lounge-chair',R+'mid_century_lounge_chair',8000,1024,(-1,-1.4,.65)),('long-sofa',C+'sofa_03',9000,1024,(-.7,-1.5,.7)),
 ('round-wooden-table',C+'round_wooden_table_01',6000,1024,(-.9,-1.5,.8)),('cafe-dining-chair',C+'dining_chair_02',6000,1024,(-1,-1.4,.65)),
 ('old-cash-register',C+'CashRegister_01',9000,1024,(-.8,-1.5,.8)),('wall-clock',C+'wall_clock',3500,1024,(-.45,-1.6,.3)),
 ('standing-chalkboard',C+'standing_chalkboard_01',4000,1024,(-.9,-1.5,.6)),('hanging-factory-lamp',C+'hanging_industrial_lamp',6000,1024,(-.8,-1.5,.35)),
 ('enamel-pot',C+'pot_enamel_01',4000,1024,(-.8,-1.4,.9)),('wooden-cutting-board',C+'wooden_cutting_board',2000,1024,(-.35,-.9,1.1))]
only=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
for id,folder,tm,size,view in S:
    if only and id not in only: continue
    t=time.time()
    files=ls(folder+'/'); [pull(p) for p in files]; g=next(p for p in files if p.endswith('.gltf'))
    if id=='wall-clock':   # no maker's mark on the face: paint it out in our temp copy
        _py("import sys; from PIL import Image,ImageFilter; f=sys.argv[1]; a=Image.open(f).convert('RGB'); w=a.width/1024; box=tuple(int(v*w) for v in (243,610,317,664)); up=tuple(int(v*w) for v in (243,556,317,610)); a.paste(a.crop(up),box[:2]); a.save(f,quality=94)",SRC+folder+'/textures/wall_clock_diff_1k.jpg')
    reset(); obs=load(SRC+g)
    for o in obs:  # glass panes would bake opaque and hide what is behind them
        gl=[i for i,m in enumerate(o.data.materials) if m and 'glass' in m.name.lower()]
        print('MATS',id,[m.name for m in o.data.materials if m],len(o.data.polygons))
        if gl:
            bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in gl],context='FACES'); bm.to_mesh(o.data); bm.free()
    finish(id,obs,size=size,tris_max=tm,normal=True,view=view,ao=.5,shelf=384 if id in ('desk-lamp','throw-pillows','hanging-factory-lamp') else 512)
    print('TOOK',id,round(time.time()-t,1))
