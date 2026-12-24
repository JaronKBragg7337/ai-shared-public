# Rustfall: the game's own shapes (built by its own code, exported without any pictures) painted fresh with our own surfaces
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from m_common import *
shelf.PAINT[0]=24; RAW=os.environ['MALL_TMP']+'/rust_all.glb'; SRC=JOB.replace('stock/motors.json','src/')
S2L=lambda h:tuple((lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in (0,2,4))
def surf(name,m):
    """turn the name of one of the game's surfaces into one of ours"""
    b=next((q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'),None); em=tuple(b.inputs['Emission Color'].default_value)[:3] if b else (0,0,0); es=b.inputs['Emission Strength'].default_value if b else 0
    p=name.split('_'); t=(1,1,1)
    if p[0] in 'PC':
        c=S2L(p[1].zfill(6)); r,me=int(p[2])/100,int(p[3])/100
        if max(em)*es>.03: return flat(name,c,r,0,em,1,m=m)
        if me>=.5: return bare(name,c,max(.35,r),me,rust=.35,m=m)
        return painted(name,c,r,me,wear=.15,rust=.15,grime=.35,gh=.6,m=m)
    k=p[1]; t=S2L(p[2][1:].zfill(6)) if len(p)>2 and p[2].startswith('t') else (1,1,1); T=lambda c:tuple(a*b for a,b in zip(c,t)); X=lambda n:SRC+n+'.png'
    Z=dict(
     MET01=lambda:painted(name,T((.235,.115,.062)),.74,.25,wear=.4,rust=.8,grime=.45,gh=.9,pic=X('plates'),tile=1.1,m=m),
     MET02=lambda:painted(name,T((.150,.160,.075)),.62,.05,wear=.65,rust=.42,grime=.5,gh=1.0,pic=X('plates'),tile=1.3,edge=.014,m=m),
     MET03=lambda:bare(name,T((.17,.178,.185)),.42,.8,rust=.22,m=m),
     MET04=lambda:painted(name,T((.33,.32,.30)),.6,.35,wear=.4,rust=.6,pic=X('corr'),tile=1.0,m=m),
     MET05=lambda:painted(name,T((.25,.245,.24)),.48,.55,wear=.35,rust=.38,grime=.5,gh=.7,pic=X('tread'),tile=.62,m=m),
     MET06=lambda:painted(name,T((.235,.215,.20)),.58,.35,wear=.6,rust=.5,grime=.4,gh=1.0,pic=X('plates'),tile=1.2,streak=.6,edge=.014,m=m),
     MET07=lambda:bare(name,T((.42,.20,.105)),.42,.8,rust=.18,m=m),
     MET08=lambda:painted(name,T((.5,.5,.5)),.55,.05,wear=.5,rust=.32,grime=.25,vary=.06,pic=X('hazard'),tile=.62,m=m),
     MET09=lambda:painted(name,T((.62,.62,.62)),.5,.1,wear=.25,rust=.2,grime=.2,pic=X('panel'),tile=.62,m=m),
     STR01=lambda:pictured(name,'plank',1.5,T((1.15,1.0,.85)),.88,grime=.45,m=m), STR08=lambda:pictured(name,'roughwood',1.6,T((1.35,1.15,.88)),.86,grime=.35,m=m), IND03=lambda:pictured(name,'plank',1.5,T((.95,.90,.84)),.9,grime=.45,m=m),
     STR02=lambda:painted(name,T((.30,.27,.24)),.62,.3,wear=.45,rust=.66,streak=.6,pic=X('corr'),tile=.95,m=m), IND01=lambda:painted(name,T((.33,.34,.34)),.55,.4,wear=.35,rust=.5,streak=.6,pic=X('corr'),tile=1.0,m=m),
     STR03=lambda:pictured(name,'brick',1.6,T((1,1,1)),.92,m=m), IND05=lambda:pictured(name,'brick',1.6,T((.86,.82,.78)),.92,m=m),
     STR04=lambda:pictured(name,'concrete',2.2,T((.92,.9,.86)),.92,m=m), IND04=lambda:pictured(name,'concrete',2.2,T((.95,.93,.89)),.92,m=m),
     STR05=lambda:painted(name,T((.50,.46,.42)),.64,.3,wear=.35,rust=.55,streak=.5,pic=X('patch'),tile=1.7,m=m),
     STR06=lambda:pictured(name,X('burlap'),.30,T((.62,.47,.28)),.96,grime=.5,gh=.5,m=m),
     STR09=lambda:painted(name,T((.040,.120,.215)),.55,.1,wear=.55,rust=.45,streak=.6,m=m), IND02=lambda:painted(name,T((.10,.235,.215)),.5,.1,wear=.55,rust=.52,streak=.5,m=m),
     CRV01=lambda:hide(name,T((.215,.165,.105)),m), CRV02=lambda:hide(name,T((.62,.53,.38)),m,0), CRV03=lambda:rubber(name,(.030,.029,.028),grime=.55,gh=.9,m=m), 
     CRV04=lambda:painted(name,T((.58,.58,.58)),.66,0,wear=.5,rust=.38,grime=.55,gh=.9,vary=.10,pic=X('camo'),tile=1.7,edge=.012,m=m),
     CRV05=lambda:pictured(name,X('canvas'),.22,T((.27,.27,.145)),.95,m=m), CRV06=lambda:cloth(name,T((.125,.062,.032)),.58,dirt=.5,weave=60,m=m),
     CRV07=lambda:painted(name,T((.60,.33,.022)),.5,.05,wear=.5,rust=.52,streak=.6,m=m), CRV08=lambda:flat(name,(.030,.042,.047),.08,0,m=m), CRV09=lambda:flat(name,(.02,.10,.12),.3,0,(.05,.75,.85),1,m=m),
     IND06=lambda:pictured(name,'gravel',2,T((1,1,1)),.96,m=m), IND07=lambda:pictured(name,'asphalt',2,T((1,1,1)),.95,m=m), IND09=lambda:pictured(name,X('canvas'),.20,T((.055,.155,.25)),.72,grime=.45,m=m))
    Z['IND08']=Z['MET05']; f=Z.get(k); 
    if not f: print('NOTE no surface for',k); return pictured(name,'mud',2,(1,1,1),.95,m=m)
    return f()
def hide(name,col,m,sick=1):
    """skin of a mutant animal: blotchy brown with sore pink and moss green, dark in the folds"""
    n=N(m); sd=seed_of(name); a=n.noise(3.2,6,.62,seed=sd,dist=.6); b=n.noise(11,5,.62,seed=sd+3); c=n.mix(n.step(a,.32,.68),[v*.55 for v in col],[min(1,v*1.35) for v in col])
    if sick: c=n.mix(n.math('MULTIPLY',n.step(n.noise(2.1,5,.6,seed=sd+9),.56,.72),.6),c,(.30,.095,.070)); c=n.mix(n.math('MULTIPLY',n.step(n.noise(2.6,5,.6,seed=sd+15),.58,.74),.55),c,(.090,.120,.040))
    c=n.mix(n.math('MULTIPLY',n.step(b,.55,.75),.45),c,[v*.4 for v in col]); g=n.math('MULTIPLY',n.math('SUBTRACT',1,n.step(n.axis(2),0,.5)),.5); return n.done(n.mix(g,c,(.075,.055,.036)),n.math('ADD',.62,n.math('MULTIPLY',b,.25)),0)
_all=None
def get(key,drop=(),weld=True):
    """the parts of one thing; {'b':[...],'w0':[...]}"""
    global _all; _all=None
    if _all is None: _all=load(RAW)
    G={}; keep=[]
    for o in _all:
        k,w=o.name.split('|')[:2]; w=w.split('.')[0]
        if k==key and not any(d in ' '.join(m.name for m in o.data.materials) for d in drop): G.setdefault(w,[]).append(o); keep.append(o)
    only_these(_all,keep); bake_in(keep)
    for o in keep:
        act(o); o.data.has_custom_normals and bpy.ops.mesh.customdata_custom_splitnormals_clear(); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0003); bm.to_mesh(o.data); bm.free(); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38))
        for i,m in enumerate(o.data.materials):
            b=m.name.split('.')[0]
            if not m.get('done'): m['done']=1; surf(b,m)
    return G
def total(obs): return sum(tris(o) for o in obs)
def clusters(obs,gap=.12):
    """groups of parts whose boxes touch: [(parts, low corner, high corner)] biggest first"""
    B=[bounds([o]) for o in obs]; par=list(range(len(obs)))
    def f(a):
        while par[a]!=a: a=par[a]
        return a
    for i in range(len(obs)):
        for j in range(i): 
            if f(i)!=f(j) and (B[i][0]-gap<B[j][1]).all() and (B[j][0]-gap<B[i][1]).all(): par[f(i)]=f(j)
    G={}
    for i in range(len(obs)): G.setdefault(f(i),[]).append(i)
    return sorted([([obs[i] for i in g],np.min([B[i][0] for i in g],0),np.max([B[i][1] for i in g],0)) for g in G.values()],key=lambda c:-float(np.prod(c[2]-c[1]+.05)))
