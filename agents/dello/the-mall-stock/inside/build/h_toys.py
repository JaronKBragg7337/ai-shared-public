# The Toy Shelf: Kenney (kenney.nl, CC0) low-poly pieces from render/assets/kenney, scaled down to desk toys
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from h_common import *
K0='render/assets/kenney/'
# id, kit, file, longest side in metres, on a wooden base?, extra turn (degrees about Z)
S=[('toy-sedan','car-kit','sedan',.14,0,0),('toy-sports-hatch','car-kit','hatchback-sports',.14,0,0),('toy-suv','car-kit','suv',.15,0,0),('toy-taxi','car-kit','taxi',.14,0,0),('toy-race-car','car-kit','race',.16,0,0),
 ('toy-fire-truck','car-kit','firetruck',.22,0,0),('toy-tractor','car-kit','tractor',.13,0,0),('toy-delivery-van','car-kit','delivery',.18,0,0),
 ('toy-little-house','city-kit-suburban','building-type-a',.13,1,0),('toy-family-house','city-kit-suburban','building-type-h',.14,1,0),('toy-corner-shop','city-kit-commercial','building-a',.12,1,0),('toy-tall-tower','city-kit-commercial','building-skyscraper-b',.24,1,0),
 ('toy-tall-tree','city-kit-suburban','tree-large',.14,1,0),('toy-small-tree','city-kit-suburban','tree-small',.11,1,0),
 ('toy-armchair','furniture-kit','loungechair',.08,0,0),('toy-radio','furniture-kit','radio',.09,0,0),('toy-old-television','furniture-kit','televisionvintage',.09,0,0),('toy-wooden-chair','furniture-kit','bench',.10,0,0)]
only=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
for p in ls(K0):
    if '/Textures/' in p: pull(p)
for id,kit,name,L,base,turn in S:
    if only and id not in only: continue
    reset(); obs=load(pull(K0+kit+'/'+name+'.glb')); bpy.context.view_layer.update()
    W=[o.matrix_world.copy() for o in obs]
    for o,w in zip(obs,W):
        o.data=o.data.copy(); o.data.transform(Matrix.Rotation(math.radians(turn),4,'Z')@w); o.parent=None; o.matrix_world=Matrix.Identity(4)
    P=np.array([v.co for o in obs for v in o.data.vertices]); lo,hi=P.min(0),P.max(0); d=hi-lo; k=L/float(max(d))
    for o in obs: o.data.transform(Matrix.Scale(k,4)@Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])))
    if base:
        r=max(.035,float(max(d[0],d[1]))*k*.5*1.3); h=.014
        for o in obs: o.data.transform(Matrix.Translation((0,0,h)))
        b=K(id+'_base'); b.tex('oak',(1.05,.95,.80)); b.lathe([(0,0),(r-.004,0),(r,.004),(r,h-.004),(r-.004,h),(0,h)],seg=32,smooth=False); obs.append(b.build()); rk_materials()
    for o in obs:
        for m in o.data.materials:
            if m and m.use_nodes:
                for n in m.node_tree.nodes:
                    if n.type=='BSDF_PRINCIPLED':
                        if not n.inputs['Metallic'].links: n.inputs['Metallic'].default_value=0
                        if not n.inputs['Roughness'].links: n.inputs['Roughness'].default_value=max(.42,min(n.inputs['Roughness'].default_value,.6)) if m.name.split('.')[0]!='oak' else .55
    finish(id,obs,size=512,shelf=512,ao=.5,ao_dist=max(.012,L*.18),view=(-.9,-1.4,.8))
