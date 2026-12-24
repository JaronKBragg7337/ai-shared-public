import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; import random
# ---- The Current: its building kit (nine pieces, one file), given real surfaces: grained wood, worn iron, cloth, rough stone
def grain(o,names):
    """every separate board of these woods gets the version of the wood whose grain runs along its longest side"""
    me=o.data; P=[tuple(round(c,4) for c in v.co) for v in me.vertices]; par={}
    def fd(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for p in P: par.setdefault(p,p)
    for f in me.polygons:
        vs=[P[i] for i in f.vertices]; a=fd(vs[0])
        for b in vs[1:]: par[fd(b)]=a
    G={}
    for p in par: G.setdefault(fd(p),[]).append(p)
    ax={r:'xyz'[int(np.argmax(np.ptp(np.array(ps),axis=0)))] for r,ps in G.items()}; sl={}
    for f in me.polygons:
        n=me.materials[f.material_index].name
        if n in names:
            k=n+'_'+ax[fd(P[f.vertices[0]])]
            if k not in sl: me.materials.append(M_(k)); sl[k]=len(me.materials)-1
            f.material_index=sl[k]
    return sl
def cur(node,h=None,extra=None,sc=1,fix=None,**kw):
    def g(id):
        o=[q for q in load(RAW+'current-kit.glb') if q.name.startswith(node+'.mesh') or (q.parent and q.parent.name.startswith(node))]
        for q in [q for q in bpy.data.objects if q.type=='MESH' and q not in o]: bpy.data.objects.remove(q,do_unlink=True)
        o=[join(o,'thing')] if len(o)>1 else flatten(o); lo,hi=ext(o); flatten(o,Matrix.Scale(sc,4)@Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))); q=o[0]; print('CUR',id,[round(float(v)*sc,2) for v in hi-lo],tris(q))
        me=q.data; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bm.to_mesh(me); bm.free()
        for a in 'xyz': wood('Oiled timber_'+a,(.27,.155,.075),.5,a,.55); wood('Cut timber_'+a,(.52,.34,.17),.55,a,.6)
        grain(q,('Oiled timber','Cut timber'))
        stone('Cut pale stone',(.55,.53,.46),.9,.3); stone('Warm local stone',(.40,.385,.33),.92,.4); cloth('Trade canvas',(.50,.115,.07),260,.95,.2); cloth('Trade canvas cream',(.80,.68,.47),260,.95,.2); plain('Crop leaf',(.16,.32,.10),.55,0,.3,30); plain('Harvest gold',(.74,.46,.07),.45,0,.2,30)
        paint('Forged dark metal',(.055,.065,.065),.45,(.35,.34,.32),.5); paint('Stored water',(.055,.30,.38),.35,(.45,.30,.20),.55,.6); metal('Aged copper',(.62,.27,.13),.38,.45); paint('Weathered metal',(.19,.24,.235),.5,(.40,.30,.22),.6,.5,.35,.05); light('Warm civic light',(1,.78,.40),1.0)
        for s in me.materials:
            if s and s.name.startswith('Harvest gold'): pass
        fix and fix(q); a=extra(id) if extra else []; finish(id,o+a,**{'size':1024,'shelf':512,'ao':.6,'ao_dist':.5,**kw})
    return g
# the kit's own pieces float here and there; close up in a shop they need something to stand on
def x_stall(id):
    k=K('x'); k.tex('Oiled timber_z'); [k.cyl((x,y,2.40),(x,y,2.66),.088,.088,seg=14) for x in (-1.55,1.55) for y in (-.83,.93)]; k.tex('Oiled timber_x'); [k.box(0,y,2.52,3.2,.09,.12,b=.012) for y in (-.83,.93)]; return [k.build()]
def x_farm(id):
    k=K('x'); k.tex('Oiled timber_z'); [k.box(x,y,.14,.09,.09,.70,b=.01) for x in (-1.05,1.05) for y in (.30,.94)]; k.box(0,0,1.98,.10,.10,.60,b=.01); k.tex('Oiled timber_x'); k.box(0,0,1.92,2.75,.10,.13,b=.012); k.tex('Oiled timber_y'); k.box(0,0,2.50,.10,2.6,.11,b=.01); [k.box(x,0,2.02,.09,2.6,.09,b=.01) for x in (-1.30,1.30)]; return [k.build()]
def x_bench(id):
    k=K('x'); k.tex('Forged dark metal'); [(k.box(x,.252,.30,.05,.034,.66,b=.006),k.box(x,.0,.355,.05,.50,.036,b=.006)) for x in (-.58,.58)]; return [k.build()]
def cut_posts(q):
    q.data.transform(q.matrix_world); q.matrix_world=Matrix.Identity(4)
    for v in q.data.vertices:
        if abs(v.co.x)>1.2 and abs(v.co.y)<.11 and v.co.z>1.9: v.co.z=2.02+(v.co.z-1.9)*.12
IT={'current-market-stall':cur('Asset_MarketStall',extra=x_stall,view=(-.7,-1.6,.7)),'current-farm-stand':cur('Asset_FarmStand',extra=x_farm,fix=cut_posts),'current-water-works':cur('Asset_WaterWorks'),'current-timber-yard':cur('Asset_TimberYard'),'current-stone-depot':cur('Asset_StoneDepot'),'current-generator':cur('Asset_Generator'),
 'current-street-lamp':cur('Asset_StreetLamp',size=512,shelf=384),'current-bench':cur('Asset_Bench',extra=x_bench,sc=.58,size=512,shelf=384),'current-cargo-cart':cur('Asset_CargoCart',view=(-1.3,-1.2,.8))}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_11.jpg')
