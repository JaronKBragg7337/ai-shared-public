# only the body shapes, to judge the outline
import sys; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build')
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from trike import *; import look
def sheet(c,mir,mat):
    na,nb=60,40; u,v=np.meshgrid(np.linspace(0,1,na),np.linspace(0,1,nb),indexing='ij'); V=c.at(u,v).reshape(-1,3); F=[(i*nb+k,(i+1)*nb+k,(i+1)*nb+k+1,i*nb+k+1) for i in range(na-1) for k in range(nb-1)]; f=F[len(F)//2+nb//2]; n=np.cross(V[f[1]]-V[f[0]],V[f[3]]-V[f[0]]); m=c.nat(u,v).reshape(-1,3)[f[0]]
    if n@m<0: F=[f[::-1] for f in F]
    g=Geo('c%d'%id(c)); g.add(V,F,mat); to_obj(g,None,None)
    if mir: to_obj(mirror(g,'m%d'%id(c)),None,None)
for c,m,k in((TORSO,1,'skin'),(NECK,1,'rubber'),(TAIL,1,'skin'),(SKULL,1,'cloth'),(BEAK,1,'dark'),(JAWC,1,'cloth'),(FRILL,0,'brass'),(THIGH,1,'inner'),(SHIN,1,'skin'),(META,1,'inner'),(UARM,1,'inner'),(FARM,1,'skin'),(HANDC,1,'inner')): sheet(c,m,k)
g=Geo('h'); P_=[H(.26,.44,.40),H(.33,.58,.66),H(.39,.84,.90),H(.43,1.14,1.05),H(.44,1.42,1.10)]; g.sweep(P_,circ(.11,10),mat='steel',scale=[1.1,.95,.72,.42,.06]); to_obj(g,None,None); to_obj(mirror(g),None,None)
g=Geo('cab'); g.box(M4(None,(0,.40,4.5)),2.0,2.7,1.7,'wood'); to_obj(g,None,None)
look.mats(); look.setup(1100,620,16)
look.shots([('tk0_side',(15,-.3,2.4),(0,.3,2.2),46),('tk0_three',(8,-10,3.2),(0,-.3,2.1),44),('tk0_front',(1.5,-13,2.2),(0,-1,2.1),50)],'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/')
