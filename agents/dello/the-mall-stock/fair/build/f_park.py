# Parkworks: rides, stands and street furniture, taken out of the game's own code (src/pw_*.glb), slimmed and given real surfaces
from f_mats import *
import re,collections
def srgb(h): return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(0,2,4))
def boxify(o,small=.10):
    """a soft-cornered box of 300 triangles becomes the same box with one clean bevel (44)"""
    me=o.data; M=o.matrix_world; P=np.array([tuple(<email>) for v in me.vertices]); best=[]
    for p in me.polygons:
        a,b,c=(Vector(P[i]) for i in p.vertices[:3]); x=(b-a).cross(c-a); L=x.length
        if L>1e-9: best.append((L,x/L))
    best.sort(key=lambda q:-q[0]); n1=best[0][1]; n2=next((n for L,n in best if abs(n.dot(n1))<.05),None)
    if n2 is None: return o
    n2=(n2-n1*n2.dot(n1)).normalized(); n3=n1.cross(n2); A=np.array([n1,n2,n3]); Q=P@A.T; lo,hi=Q.min(0),Q.max(0); d=hi-lo; f=Q[np.abs(Q[:,0]-hi[0])<1e-4]; r=max(0,(d[1]-(f[:,1].max()-f[:,1].min()))/2) if len(f) else 0; r=min(max(r,.002),d.min()*.35); c=(lo+hi)/2
    if not .0<d.min(): return o
    mt=me.materials[0].name
    if 'timber' in mt.lower():
        i=int(np.argmax(d)); n=(n1,n2,n3)[i]; ax='xyz'[max(range(3),key=lambda q:abs(n[q]))]; dk='Dark' in mt; mt=('td_' if dk else 'tb_')+ax
        if not bpy.data.materials.get(mt): grain(mt,ax,*(((.20,.105,.055),(.075,.036,.018)) if dk else ()))
    k=K(o.name); k.set(mat=mt); k.box(0,0,-d[2]/2,d[0],d[1],d[2],r if d.max()>small else 0); q=k.build(smooth=False)
    B=Matrix(((n1.x,n2.x,n3.x,0),(n1.y,n2.y,n3.y,0),(n1.z,n2.z,n3.z,0),(0,0,0,1))); w=B@Vector(c); q.data.transform(Matrix.Translation(w)@B); nm=o.name; bpy.data.objects.remove(o); q.name=nm; shadeauto(q,30) if 0 else None; return q
def grain(name,ax,col=(.36,.20,.10),dark=(.15,.075,.035),rough=.62,wear=.5,k=1.0):
    """sawn boards whose grain runs along x, y or z"""
    s=M_(name); st=[1,1,1]; st['xyz'.index(ax)]=.045; a=s.noise(34*k,6,s.pos(st),.62); st['xyz'.index(ax)]=.012; b=s.noise(95*k,3,s.pos(st)); c=s.mix(s.ramp(a,.36,.66),dark,col); c=s.mix(1,c,s.ramp(b,.35,.65,.78,1.12),'MULTIPLY'); c=s.mix(1,c,s.ramp(s.noise(1.6,5),.3,.72,1.18,.80),'MULTIPLY')
    if wear: e=s.math('MULTIPLY',s.edge(.012),wear); c=s.mix(e,c,(.52,.36,.21))
    return s.put(c,s.ramp(a,.3,.7,rough*1.15,rough*.85),0,bump=a,h=.0012)
PAINT=dict(paintCream='f1d8a5',paintWhite='eee9df',paintRed='b83f38',paintYellow='e2ad3a',paintTeal='2f7777',paintBlue='315c85',paintGreen='3f7650')
def surfaces():
    """the park's named paints, the way they would look after a season outdoors"""
    for m in list(bpy.data.materials):
        n=m.name.split('/')[-1].split('.')[0]; new=None
        if m.get('done') or not m.name.startswith('parkworks/'): continue
        if n in PAINT: new=paint('w_'+n,tuple(min(1,q*1.12) for q in srgb(PAINT[n])),.40,.55,(.30,.27,.23),.010,.12,5,dirt=.38)
        elif n=='steelDark': new=paint('w_'+n,(.035,.043,.047),.42,.5,(.30,.29,.27),.008,.2,7,metal=.35,dirt=.25,undermetal=1)
        elif n=='galvanized': new=metal('w_'+n,(.42,.44,.44),.42,.35,9,dark=.25)
        elif n=='brass': new=metal('w_'+n,(.72,.47,.17),.30,.35,12,dark=.3)
        elif n=='copper': new=metal('w_'+n,(.55,.25,.12),.36,.35,9,dark=.35)
        elif n=='rubber': new=paint('w_'+n,(.018,.018,.019),.85,0,dirt=.3)
        elif n=='glass': new=M_('w_glass').put((.36,.55,.60),.05,0)
        elif 'lamp' in n: new=glow('w_lamp',(1,.78,.42),1)
        elif n=='concrete': s=M_('w_concrete'); t=s.pic(RT+'concrete.webp',.33); new=s.put(s.mix(1,s.mix(1,t,(2.0,1.88,1.68),'MULTIPLY'),s.ramp(s.noise(1.2,6,rough=.7),.35,.7,.72,1.08),'MULTIPLY'),.88,0)
        if new: m.user_remap(bpy.data.materials[new]); continue
        b=next((q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'),None)          # everything else keeps its own picture, with a little weather on it
        if b and b.inputs['Base Color'].links and 'sign' not in n:
            s=M_.__new__(M_); s.m=m; s.nt=m.node_tree; s.b=b; c=b.inputs['Base Color'].links[0].from_socket; s.to(s.mix(1,c,s.ramp(s.noise(2.2,6,rough=.7),.3,.75,1.25,.80),'MULTIPLY'),b.inputs['Base Color']); m['done']=1
def slim(obs,keep=()):
    out=[]
    for o in obs:
        t=tris(o); g=o.data.materials[0].name; u=300 if t%300==0 else 108 if (t%108==0 and t>=108 and 'instanced' in o.name) else 0
        if u and 'sign' not in g:
            if t==u: out.append(boxify(o)); continue
            bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bm.to_mesh(o.data); bm.free(); act(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT'); L=[q for q in bpy.context.selected_objects]; out+=[boxify(q) if tris(q)==u else q for q in L]; continue
        weld(o,1e-5); out.append(o)
    return out
def park(f): 
    A=load(SRC+'pw_%s.glb'%f); a=sum(tris(o) for o in A); flatten(A); [setattr(o,'name',re.sub(r'_\d+$','',o.name.split('.')[0])) for o in A]; B=slim(A); surfaces(); print('NOTE',f,a,'->',sum(tris(o) for o in B)); return B
def group(obs,test,name,at=None):
    """join every piece whose name passes the test into one named part, its origin at the axle"""
    g=[o for o in obs if test(o.name)]; j=join(g,name); 
    if at is not None: at=Vector(at); j.data.transform(Matrix.Translation(-at)); j.location=at
    bpy.context.view_layer.update(); return j
BO={'sign':2.6,'menu':2.4,'label':2.2}
def whole(f,edit=None,**kw):
    def g(id):
        o=park(f); o=(edit(o) or o) if edit else o; k=dict(size=2048,shelf=1024,q=62,ao_dist=.35,ao=.6,boost=BO,view=(-.9,-1.5,.6),cs=6); k.update(kw); finish(id,o,**k)
    return g
SM=dict(size=1024,shelf=512)
def names(f):
    o=load(SRC+'pw_%s.glb'%f); c=collections.Counter(); 
    for q in o: P=np.array([tuple(q.matrix_world@Vector(v)) for v in q.bound_box]); c[re.sub(r'_\d+(\.\d+)?$','',q.name)]+=tris(q); print('N',re.sub(r'_\d+(\.\d+)?$','',q.name),[m.name.split('/')[-1] for m in q.data.materials],tris(q),np.round((P.min(0)+P.max(0))/2,2).tolist(),np.round(P.max(0)-P.min(0),2).tolist())
