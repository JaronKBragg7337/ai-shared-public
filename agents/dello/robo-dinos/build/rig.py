# Poses worked out in plain numbers (no Blender needed), then written onto bones. Every joint rests with no turn, so a pose = where + which way.
import math, numpy as np
from kit import A,nrm,rx,ry,rz,basis,M4
import kit
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def ez(t,a,b): return ease((t-a)/(b-a))
def rq(R):
    m=R; t=np.trace(m)
    if t>0: s=math.sqrt(t+1)*2; q=(s/4,(m[2,1]-m[1,2])/s,(m[0,2]-m[2,0])/s,(m[1,0]-m[0,1])/s)
    else:
        i=int(np.argmax(np.diag(m))); j,k=(i+1)%3,(i+2)%3; s=math.sqrt(max(1e-12,1+m[i,i]-m[j,j]-m[k,k]))*2; v=[0,0,0]; v[i]=s/4; v[j]=(m[j,i]+m[i,j])/s; v[k]=(m[k,i]+m[i,k])/s; q=((m[k,j]-m[j,k])/s,*v)
    return np.array(q)
class Rig:
    def __init__(s,J,pist): s.J=J; s.P={n:J[n][1] for n in J}; s.pist=pist; s.order=[]; seen=set()
    def world(s,rot,mov=None,fix=None):
        """rot: turns per joint (relative to its parent); mov: shifts; fix: joints whose world turn is given outright"""
        mov=mov or {}; fix=fix or {}; W={}
        def go(n):
            if n in W: return W[n]
            p,q=s.J[n]
            if p is None: R=rot.get(n,np.eye(3)); W[n]=(R,q+mov.get(n,0)); return W[n]
            Rp,tp=go(p); R=fix[n] if n in fix else <email>(n,np.eye(3)); W[n]=(R,tp+Rp@(q-s.P[p]+mov.get(n,0))); return W[n]
        for n in s.J: go(n)
        for a,ba,pa,b,bb,pb in s.pist:
            Ra,ta=W[ba]; Rb,tb=W[bb]; x=ta+Ra@(pa-s.P[ba]); y=tb+Rb@(pb-s.P[bb]); d0=nrm(pb-pa); d1=nrm(y-x)
            for nm,Rq,o in((a,Ra,x),(b,Rb,y)): e=Rq@d0; W[nm]=(swing(e,d1)@Rq,o)
        return W
def swing(a,b):
    v=np.cross(a,b); c=float(a@b); 
    if c>1-1e-9: return np.eye(3)
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
def leg(P,sd,hipR,hipT,Q,foot,meta,yaw=0.,splay=.12,toe=0.,claw=0.,spread=0.):
    """Q = where the front joint of the foot is; foot, meta = pitch in degrees. returns world turns for the leg's joints"""
    n=lambda x:x+'.'+sd; sg=1 if sd=='L' else -1; H,K,A_,T,B=P[n('femur')],P[n('tibia')],P[n('meta')],P[n('foot')],P[n('toe1')]; Y=rz(yaw); Rf=Y@rx(foot); Tw=Q-Rf@(B-T); Rm=Y@rx(meta); Aw=Tw+Rm@(A_-T); Hw=hipT+hipR@(H-P['hips'])
    def solve(h,a,pole,la,lb):
        u=a-h; D=np.linalg.norm(u); D2=min(D,(la+lb)*.9985); u=u/D; x=(la*la-lb*lb+D2*D2)/(2*D2); y=math.sqrt(max(0,la*la-x*x)); f=nrm(pole-u*(pole@u)); return h+u*x+f*y,np.cross(u,f)
    la,lb=np.linalg.norm(K-H),np.linalg.norm(A_-K); K0,x0=solve(H,A_,K-(H+A_)/2,la,lb); Kw,x1=solve(Hw,Aw,Y@A(sg*splay,-1,.0)+A(0,0,.05),la,lb)
    def turn(d0,x0,d1,x1): d0=nrm(d0); d1=nrm(d1); x0=nrm(x0-d0*(x0@d0)); x1=nrm(x1-d1*(x1@d1)); return np.stack([d1,x1,np.cross(d1,x1)],1)@np.stack([d0,x0,np.cross(d0,x0)],1).T
    R1=turn(K-H,x0,Kw-Hw,x1); R2=turn(A_-K,x0,Aw-Kw,x1); fx={n('femur'):R1,n('tibia'):R2,n('meta'):Rm,n('foot'):Rf}
    for k,a in((1,0),(2,-1),(3,1)): Rt=Y@rz(a*spread)@rx(toe); fx[n('toe%d'%k)]=Rt; fx[n('nail%d'%k)]=Rt@rx(claw)
    fx['_gap']=np.linalg.norm(Aw-Hw)-(la+lb); return fx
# ---- onto Blender bones -------------------------------------------------------------------------------------------
def armature(rig,name='rig'):
    import bpy; from mathutils import Matrix
    ar=bpy.data.armatures.new(name); ob=bpy.data.objects.new(name,ar); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.objects.active=ob; bpy.ops.object.mode_set(mode='EDIT')
    par={n:rig.J[n][0] for n in rig.J}; pos=dict(rig.P)
    for a,ba,pa,b,bb,pb in rig.pist: par[a]=ba; pos[a]=pa; par[b]=bb; pos[b]=pb
    for n in par: e=ar.edit_bones.new(n); e.head=pos[n]; e.tail=pos[n]+A(0,.12,0); e.roll=0
    for n in par:
        if par[n]: ar.edit_bones[n].parent=ar.edit_bones[par[n]]
    bpy.ops.object.mode_set(mode='OBJECT'); rig.par,rig.pos=par,pos; ob.animation_data_create()
    for pb in ob.pose.bones: pb.rotation_mode='QUATERNION'
    return ob
def local(rig,W):
    """each bone's own turn and shift against its parent, from world poses"""
    o={}
    for n,p in rig.par.items():
        R,t=W[n]
        if p is None: o[n]=(R,t-rig.pos[n])
        else: Rp,tp=W[p]; o[n]=(Rp.T@R,Rp.T@(t-tp)-(rig.pos[n]-rig.pos[p]))
    return o
def bake(rig,ob,name,fn,dur,fps=20,loop=True):
    """fn(time) -> world pose. one action per clip. only bones that really move are written"""
    import bpy
    N=max(2,int(round(dur*fps))+1); L=[local(rig,fn(i/fps if i<N-1 or not loop else 0.)) for i in range(N)]; act=bpy.data.actions.new(name); act.use_fake_user=True; ob.animation_data.action=act
    slot=act.slots.new(id_type='OBJECT',name=name); ob.animation_data.action_slot=slot; bag=act.layers.new('l').strips.new(type='KEYFRAME').channelbag(slot,ensure=True); used=0
    fr=np.arange(N,dtype=float)*(24./fps)   # the file is written at 24 pictures a second, whatever the steps between keys
    for n in rig.par:
        q=np.array([rq(l[n][0]) for l in L]); 
        for i in range(1,N):
            if q[i]@q[i-1]<0: q[i]=-q[i]
        t=np.array([l[n][1] for l in L]); 
        for path,arr,rest in(('rotation_quaternion',q,A(1,0,0,0)),('location',t,A(0,0,0))):
            if np.abs(arr-rest).max()<2e-4: continue
            for c in range(arr.shape[1]):
                f=bag.fcurves.new('pose.bones["%s"].%s'%(n,path),index=c); f.keyframe_points.add(N); co=np.empty(N*2); co[0::2]=fr; co[1::2]=arr[:,c]; f.keyframe_points.foreach_set('co',co); [setattr(k,'interpolation','LINEAR') for k in f.keyframe_points]; f.update()
            used+=1
    act.frame_range=(0,(N-1)*24./fps) if hasattr(act,'use_frame_range') and not setattr(act,'use_frame_range',True) else None; return act,used
def apply(rig,ob,W):
    from mathutils import Quaternion,Vector
    for n,(R,t) in local(rig,W).items(): pb=ob.pose.bones[n]; pb.rotation_quaternion=Quaternion(rq(R)); pb.location=Vector(t)
