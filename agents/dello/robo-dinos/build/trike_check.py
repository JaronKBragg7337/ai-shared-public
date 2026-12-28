# plain numbers: do the feet stay planted, do the legs reach, do the loops close? (no Blender needed)
import sys, types; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build')
m=types.ModuleType('mathutils'); m.Vector=m.Matrix=object; g=types.ModuleType('mathutils.geometry'); g.delaunay_2d_cdt=None; sys.modules.update({'bpy':types.ModuleType('bpy'),'mathutils':m,'mathutils.geometry':g})
import numpy as np; from trike import *; import rig as RG, trike_moves as TM
R=RG.Rig(J,[]); M=TM.moves(R)
for n,(fn,dur,loop,v) in M.items():
    ts=np.linspace(0,dur,241); W=[fn(t if not loop or t<dur else 0.) for t in ts]; lowest={}; slip={}
    for k in('foot','hand','toe1','fing1'):
        for d in 'LR':
            nm=k+'.'+d; p=np.array([w[nm][1] for w in W]); pad=np.array([w[nm][1]+w[nm][0]@(A(P(nm)[0],P(nm)[1]+(.0 if k in('toe1','fing1') else .02),0)-P(nm)) for w in W]); lowest[nm]=round(float(pad[:,2].min()),3)
            if k in('toe1','fing1'):
                dn_=(np.abs(p[:,2]-P(nm)[2])<1e-6); vy=np.diff(p[:,1])/np.diff(ts); both=dn_[1:]&dn_[:-1]; slip[nm]=(round(float(dn_.mean()),2),round(float(np.abs(vy[both]-v).max()) if both.any() else 0,3),round(float(np.abs(np.diff(p[:,0])[both]).max()) if both.any() else 0,4))
    c=max(np.abs(W[0][k][1]-fn(dur-1e-6)[k][1]).max() for k in W[0]) if loop else 0
    three=np.mean([sum(abs(w[q+'.'+d][1][2]-P(q+'.'+d)[2])<1e-6 for q in('toe1','fing1') for d in 'LR') for w in W])
    print(n,'| reach left (minus = fine)',{k:round(x,3) for k,x in TM.GAP.items() if k and k.split()[0]==n},'| feet down on average',round(three,2),'| slip',slip,'| lowest',min(lowest.values()),'| loop',round(c,4))

# the same thing as it will really play: keys only, straight lines between them
for n,(fn,dur,loop,v) in M.items():
    if not loop or v==0: continue
    f=TM.KEYS.get(n,20); N=int(round(dur*f)); K=[fn(i/f if i<N else 0.) for i in range(N+1)]; w=0
    for k in('toe1.L','toe1.R','fing1.L','fing1.R'):
        z=np.array([q[k][1][2] for q in K]); y=np.array([q[k][1][1] for q in K]); dn_=(np.abs(z[1:]-P(k)[2])<1e-6)&(np.abs(z[:-1]-P(k)[2])<1e-6); w=max(w,float(np.abs(np.diff(y)[dn_]*f-v).max()))
    print(n,'whole keys',abs(dur*f-N)<1e-9,'| worst foot creep between keys %.4f m/s'%w)
