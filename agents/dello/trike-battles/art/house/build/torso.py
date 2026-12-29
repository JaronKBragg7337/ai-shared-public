# reads the Trike's body shape (made by robo-dinos/build/trike.py) and keeps it as plain numbers at the size used here (x 1.5)
import sys, types, os, numpy as np
from matplotlib.tri import Triangulation
class Vec(tuple):
    def __new__(c,p): return tuple.__new__(c,p)
    x=property(lambda s:s[0]); y=property(lambda s:s[1])
m=types.ModuleType('mathutils'); m.Vector=Vec; m.Matrix=object; g_=types.ModuleType('mathutils.geometry'); g_.delaunay_2d_cdt=None; sys.modules.update({'bpy':types.ModuleType('bpy'),'mathutils':m,'mathutils.geometry':g_}); sys.dont_write_bytecode=True
sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build'); import trike as T, trike_head as TH
t=np.linspace(0,1,24); HC=TH.HORN.fr(t); NC=TH.NHORN.fr(t); HR=[TH.HORN.r(x) for x in t]; NR=[TH.NHORN.r(x) for x in t]
O=os.path.dirname(os.path.abspath(__file__))+'/torso.npz'
np.savez_compressed(O,P=(T.TORSO.P*1.5).astype(np.float32),N=T.TORSO.N.astype(np.float32),J=np.array([[n,p or '',*(q*1.5)] for n,(p,q) in T.J.items()],dtype=object).astype(str),HM=T.HM,HC=HC[0]*1.5,HT=HC[1],HX=HC[2],HY=HC[3],HR=np.array(HR)*1.5,NC=NC[0]*1.5,NT=NC[1],NX=NC[2],NY=NC[3],NR=np.array(NR)*1.5,
  SK=T.SKULL.P*1.5,SKN=T.SKULL.N,BK=T.BEAK.P*1.5,BKN=T.BEAK.N,FR=T.FRILL.P*1.5,TAIL=T.TAIL.P*1.5,NECK=T.NECK.P*1.5,TH=T.THIGH.P*1.5,SHIN=T.SHIN.P*1.5,META=T.META.P*1.5,UARM=T.UARM.P*1.5,FARM=T.FARM.P*1.5,HANDC=T.HANDC.P*1.5)
for n in('hips','cabin','head','gun.L','foot.L','meta.L','tibia.L','hand.L','radius.L','humer.L','femur.L'): print(n,(T.J[n][1]*1.5).round(3))
c=T.TORSO.P*1.5; 
for y in(-.75,.3,1.2,2.0,3.0): i=int(np.argmin(abs(c[:,0,1]-y))); print('y',y,'top',c[i,0,2].round(2),'at b=.205',c[i,24].round(2),'widest',c[i,:,0].max().round(2))
