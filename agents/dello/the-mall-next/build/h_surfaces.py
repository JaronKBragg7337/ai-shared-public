# The Sample Room: 30 x 30 x 1.2 cm sample boards carrying CC0 photo textures from Poly Haven that our builds use.
import sys,os,shutil,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from h_common import *
P='C:/Users/lilli/Projects/'; CAFE=P+'cafe-sonnet/build/tex/'; TUR=P+'turkey-work/polyhaven/'; KING=P+'kingdom/game/assets/src/tex/'; RACE=P+'race-team/game/assets/src/tex/'
def cafe(n): return CAFE+n+'_diff.jpg',CAFE+n+'_nor_gl.jpg',CAFE+n+'_rough.jpg'
def set_(root,n,d='diff'):
    f=lambda k:next(iter(sorted(glob.glob(root+n+'/'+n+'_'+k+'*.jpg'))),None); return f(d),f('nor_gl'),f('rough')
def ren(n):
    b='render/assets/textures/'+n; return pull(b+'_diff_2k.jpg'),pull(b+'_nor_gl_2k.jpg'),pull(b+'_rough_2k.jpg')
S={'sample-marble':cafe('marble_01'),'sample-herringbone-floor':cafe('herringbone_parquet'),'sample-white-oak':cafe('white_oak_veneer'),'sample-long-white-tile':cafe('long_white_tiles'),
 'sample-granite-tile':cafe('granite_tile'),'sample-red-brick':cafe('red_brick_03'),'sample-floor-tile':cafe('floor_tiles_06'),'sample-worn-wood-floor':ren('wood_floor_worn'),
 'sample-stone-floor':set_(KING,'monastery_stone_floor'),'sample-castle-blocks':set_(KING,'medieval_blocks_03'),'sample-concrete-block':set_(RACE,'concrete_block_wall'),
 'sample-bark':set_(TUR,'bark_brown_02'),'sample-rusty-metal':set_(TUR,'rusty_metal_02'),'sample-corrugated-iron':set_(TUR,'corrugated_iron'),
 'sample-brown-leather':set_(KING,'brown_leather','albedo'),'sample-thatch':set_(KING,'thatch_roof_angled')}
only=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
for id,(c,n,r) in S.items():
    if only and id not in only: continue
    print('SRC',id,c,n,r); reset()
    m=bpy.data.materials.new(id); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    def T(f,cs):
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f); t.image.colorspace_settings.name=cs; return t
    nt.links.new(T(c,'sRGB').outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.6
    if 'herringbone' in id: r=None; b.inputs['Roughness'].default_value=.5
    if r: nt.links.new(T(r,'Non-Color').outputs[0],b.inputs['Roughness'])
    if n: nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(T(n,'Non-Color').outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],b.inputs['Normal'])
    if 'iron' in id: b.inputs['Metallic'].default_value=.5
    a,h,e=.15,.012,.0016; i=a-e; S_=2*a
    bm=bmesh.new(); uv=bm.loops.layers.uv.new('uv')
    ring=lambda q,z:[bm.verts.new((x,y,z)) for x,y in ((-q,-q),(q,-q),(q,q),(-q,q))]
    B,M_,Tp=ring(a,0),ring(a,h-e),ring(i,h)
    def face(vs,uvs):
        f=bm.faces.new(vs)
        for l,u in zip(f.loops,uvs): l[uv].uv=u
    top=lambda v:(v.co.x/S_+.5,v.co.y/S_+.5)
    face(Tp,[top(v) for v in Tp])
    for k in range(4):
        j=(k+1)%4
        face([M_[k],M_[j],Tp[j],Tp[k]],[top(v) for v in (M_[k],M_[j],Tp[j],Tp[k])])
        face([B[k],B[j],M_[j],M_[k]],[(0,0),(1,0),(1,h/S_),(0,h/S_)])
    bm.normal_update(); me=bpy.data.meshes.new(id); bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new(id,me); bpy.context.scene.collection.objects.link(o)
    finish(id,[o],size=1024,normal=bool(n),ao=.25,ao_dist=.02,view=(-.35,-.75,1.0),uv_angle=60)
    shutil.copyfile(c,SITE+'get/%s.jpg'%id)
