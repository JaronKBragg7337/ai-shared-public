# The moving pit crew member: his poses come from the game (Last Light, crew_rig.glb), the motion between them is made here. Plain python + numpy, no Blender.
#   from crew_move import *      W=stand_pose()  -> {bone: 4x4 world}, y up, he faces +z, his left is +x
#   clips()  -> [(name, seconds, [W per frame])]
import json,struct,math,numpy as np
RIG='C:/Users/lilli/Projects/heartbeat-observatory/games/last-light/assets/props/crew_rig.glb'; FPS=20
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def glb(path):
    d=open(path,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; J=json.loads(d[20:20+n]); B=d[28+n:]
    def acc(i):
        a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; t=np.dtype(CT[a['componentType']]); c=NC[a['type']]; s=v.get('byteStride') or t.itemsize*c; o=v.get('byteOffset',0)+a.get('byteOffset',0); raw=np.frombuffer(B,np.uint8,s*(a['count']-1)+t.itemsize*c,o); ix=(np.arange(a['count'])[:,None]*s+np.arange(t.itemsize*c)).ravel(); return raw[ix].view(t).reshape(a['count'],c).astype(float)
    return J,acc
# turns as quaternions x,y,z,w
def qmul(a,b): x,y,z,w=a; X,Y,Z,W=b; return np.array([w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W,w*W-x*X-y*Y-z*Z])
def qinv(a): return np.array([-a[0],-a[1],-a[2],a[3]])
def qrot(q,v): u=q[:3]; return v+2*np.cross(u,np.cross(u,v)+q[3]*v)
def qax(ax,deg): ax=np.array(ax,float); ax/=np.linalg.norm(ax); a=math.radians(deg)/2; return np.array([*(ax*math.sin(a)),math.cos(a)])
def qmat(q): x,y,z,w=q; return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def slerp(a,b,t):
    d=float(a@b); b=-b if d<0 else b; d=abs(d)
    if d>.9995: q=a+(b-a)*t; return q/np.linalg.norm(q)
    h=math.acos(min(1,d)); return (a*math.sin((1-t)*h)+b*math.sin(t*h))/math.sin(h)
def qto(a,b):
    """the smallest turn that takes direction a to direction b"""
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); d=float(a@b)
    if d>1-1e-9: return np.array([0,0,0,1.])
    if d<-1+1e-6: c=np.cross(a,[0,0,1.]); return np.array([*(c/np.linalg.norm(c)),0])
    q=np.array([*np.cross(a,b),1+d]); return q/np.linalg.norm(q)
sm=lambda a,b,t:(lambda x:x*x*(3-2*x))(min(1,max(0,(t-a)/(b-a))))
J,acc=glb(RIG); ND=J['nodes']; SK=J['skins'][0]['joints']; NAME=[ND[i]['name'] for i in SK]; pa={c:i for i,n in enumerate(ND) for c in n.get('children',[])}; PAR={ND[i]['name']:(ND[pa[i]]['name'] if pa.get(i) in SK else None) for i in SK}
ORDER=[]
def _o(b): [_o(c) for c in NAME if PAR[c]==b and not ORDER.append(c)] if b is not None else None
def _walk(b): ORDER.append(b); [_walk(c) for c in NAME if PAR[c]==b]
ORDER.clear(); [_walk(b) for b in NAME if PAR[b] is None]
REST={ND[i]['name']:(np.array(ND[i].get('translation',[0,0,0.]),float),np.array(ND[i].get('rotation',[0,0,0,1.]),float)) for i in SK}
PN=['stand','walk_a','walk_b','kneel','kneel_back','fuel','bend']; POSE={p:{b:[v[0].copy(),v[1].copy()] for b,v in REST.items()} for p in PN}
for c in J['animations'][0]['channels']:
    s=J['animations'][0]['samplers'][c['sampler']]; k={'translation':0,'rotation':1}.get(c['target']['path']); n=ND[c['target']['node']]['name']
    if k is None or n not in REST: continue
    v=acc(s['output'])
    for i,p in enumerate(PN): POSE[p][n][k]=v[min(i,len(v)-1)]/(np.linalg.norm(v[min(i,len(v)-1)]) if k else 1)
class Fig:
    """one body in one moment: local places and turns, and the world ones worked out from them"""
    def __init__(s,p='stand'): s.t={b:v[0].copy() for b,v in POSE[p].items()}; s.q={b:v[1].copy() for b,v in POSE[p].items()}; s.fk()
    def mix(s,p,w,only=None):
        for b in s.q:
            if only and not only(b): continue
            s.q[b]=slerp(s.q[b],POSE[p][b][1],w); s.t[b]=s.t[b]+(POSE[p][b][0]-s.t[b])*w
        s.fk(); return s
    def fk(s,frm=None):
        s.P=getattr(s,'P',{}); s.R=getattr(s,'R',{})
        for b in ORDER:
            a=PAR[b]
            if a is None: s.P[b],s.R[b]=s.t[b].copy(),s.q[b].copy()
            else: s.P[b]=s.P[a]+qrot(s.R[a],s.t[b]); s.R[b]=qmul(s.R[a],s.q[b])
            s.R[b]/=np.linalg.norm(s.R[b])
        return s
    def turn(s,b,ax,deg):
        """turn one bone about a world direction; everything on it comes along"""
        if abs(deg)<1e-4: return s
        a=PAR[b]; s.q[b]=qmul(qinv(s.R[a]) if a else np.array([0,0,0,1.]),qmul(qax(ax,deg),s.R[b])); return s.fk()
    def setw(s,b,R): a=PAR[b]; s.q[b]=qmul(qinv(s.R[a]),R); return s.fk()
    def aim(s,b,ch,d,w=1):
        """point a bone's far end somewhere"""
        q=qto(s.P[ch]-s.P[b],np.array(d,float)); q=slerp(np.array([0,0,0,1.]),q,w); return s.setw(b,qmul(q,s.R[b]))
    def reach(s,up,lo,end,T,pole,keep=None):
        """two bones bend so that the end lands on T; the joint between goes towards pole; the end keeps the turn it is given"""
        A=s.P[up]; a=np.linalg.norm(s.P[lo]-A); b=np.linalg.norm(s.P[end]-s.P[lo]); d=np.array(T,float)-A; L=min(np.linalg.norm(d),(a+b)*.9985); u=d/np.linalg.norm(d); c=np.clip((a*a+L*L-b*b)/(2*a*L),-1,1); p=np.array(pole,float); p=p-u*(p@u); p/=np.linalg.norm(p); K_=A+u*a*c+p*a*math.sqrt(1-c*c)
        s.aim(up,lo,K_-A); s.aim(lo,end,A+u*L-s.P[lo]); return s.setw(end,keep) if keep is not None else s
    def mats(s): 
        o={}
        for b in ORDER: m=np.eye(4); m[:3,:3]=qmat(s.R[b]); m[:3,3]=s.P[b]; o[b]=m
        return o
FING=lambda b:b.endswith('_r') and b.split('_')[0] in('thumb','index','middle','ring','pinky')
def base():
    """standing, wheel gun in the right hand (the fingers stay round the grip all the time)"""
    f=Fig('stand'); f.mix('kneel',1,FING); return f
KN=Fig('kneel'); ST=Fig('stand'); FL0,FR0=ST.P['foot_l'].copy(),ST.P['foot_r'].copy(); FL1,FR1=KN.P['foot_l'].copy(),KN.P['foot_r'].copy()
# the gun arm while standing: a little out and forward, so the gun hangs clear of the leg
def gunarm(f,w=1): f.turn('upperarm_r',(0,0,1),-9*w); f.turn('upperarm_r',(1,0,0),-8*w); f.turn('lowerarm_r',(1,0,0),-5*w); return f
def breathe(f,t,T,k=1):
    a=math.sin(t/T*math.tau); f.turn('spine_02',(1,0,0),-1.1*a*k); f.turn('neck_01',(1,0,0),.9*a*k); [f.turn('clavicle_'+s,(0,0,1),d*1.0*a*k) for s,d in(('l',1),('r',-1))]; return f
def legs(f,L,R,qL,qR,drop=0):
    """feet exactly where they should be; the hips sink just enough for the legs to reach"""
    for s,T in(('l',L),('r',R)): h=f.P['thigh_'+s]; ll=np.linalg.norm(f.P['calf_'+s]-h)+np.linalg.norm(f.P['foot_'+s]-f.P['calf_'+s]); dx=math.hypot(T[0]-h[0],T[2]-h[2]); top=T[1]+math.sqrt(max(.01,(ll*.996)**2-dx*dx)); drop=max(drop,h[1]-top)
    if drop: f.t['pelvis']=f.t['pelvis']+qrot(qinv(f.R['Root']),np.array([0,-drop,0])); f.fk()
    for s,T,q in(('l',L,qL),('r',R,qR)): f.reach('thigh_'+s,'calf_'+s,'foot_'+s,T,(.12 if s=='l' else -.12,0,1),q)
    return f
def look(f,yaw,pitch=0): f.turn('neck_01',(0,1,0),yaw*.4); f.turn('head',(0,1,0),yaw*.6); side=qrot(qax((0,1,0),yaw),np.array([1.,0,0])); f.turn('head',side,pitch); return f
def pitstop(t):
    f=base(); down=sm(1.55,2.30,t)*(1-sm(5.75,6.5,t)); back=(sm(3.35,3.72,t)-sm(4.25,4.65,t))*.9; f.mix('kneel',down,lambda b:not FING(b)); f.mix('kneel_back',back*down,lambda b:not FING(b)); up=1-down; gunarm(f,up); breathe(f,t,3.0,.5+.5*up)
    work=down*(1-back)*(sm(2.35,2.5,t)*(1-sm(3.2,3.35,t))+sm(4.7,4.85,t)*(1-sm(5.55,5.7,t)))                      # the gun is on the nut
    if work>.01: h=f.P['hand_r']+np.array([.045*work,.0,.085*work])+np.array([.004*math.sin(t*41),.005*math.sin(t*53+1),.006*math.sin(t*47)])*work; f.reach('upperarm_r','lowerarm_r','hand_r',h,(-1,-.6,-.2),f.R['hand_r']); l=f.P['hand_l']+np.array([.02,.10,.06])*work; f.reach('upperarm_l','lowerarm_l','hand_l',l,(1,-.6,-.2),f.R['hand_l']); f.turn('spine_03',(1,0,0),4*work)
    if back>.01: f.turn('spine_01',(1,0,0),-3*back)
    uL=sm(1.55,1.98,t)*(1-sm(6.08,6.5,t)); uR=sm(1.80,2.30,t)*(1-sm(5.75,6.20,t)); L=FL0+(FL1-FL0)*uL+np.array([0,.085*math.sin(math.pi*uL),0]); R=FR0+(FR1-FR0)*uR+np.array([0,.095*math.sin(math.pi*uR),0]); legs(f,L,R,slerp(ST.R['foot_l'],KN.R['foot_l'],uL),slerp(ST.R['foot_r'],KN.R['foot_r'],uR))
    # hears the car, watches it in, looks at the wheel, then waves it out and watches it go
    yaw=46*sm(.25,.7,t)*(1-sm(1.0,1.7,t))-44*sm(7.35,7.9,t)*(1-sm(8.5,9.3,t))+8*sm(6.4,6.7,t)*(1-sm(7.2,7.4,t)); look(f,yaw,3*down*(1-back)-4*sm(.3,.7,t)*(1-sm(1.0,1.5,t)))
    g=sm(6.45,6.95,t)*(1-sm(8.0,8.6,t))
    if g>.001: wv=16*math.sin((t-6.9)*7.5)*sm(6.9,7.1,t)*(1-sm(7.8,8.0,t)); f.turn('clavicle_l',(0,0,1),13*g); f.turn('upperarm_l',(0,0,1),92*g); f.turn('upperarm_l',(0,1,0),-22*g); f.turn('lowerarm_l',(0,0,1),(62+wv)*g); f.turn('lowerarm_l',(1,0,0),14*g)
    return f
def gun(t,T=2.4):
    f=base(); f.mix('kneel',1,lambda b:not FING(b)); breathe(f,t,T,.5); on=sm(.15,.4,t)*(1-sm(1.9,2.2,t)); h=f.P['hand_r']+np.array([.045,0,.085])*on+np.array([.004*math.sin(t*41),.005*math.sin(t*53+1),.006*math.sin(t*47)])*on; f.reach('upperarm_r','lowerarm_r','hand_r',h,(-1,-.6,-.2),f.R['hand_r']); l=f.P['hand_l']+np.array([.02,.10,.06]); f.reach('upperarm_l','lowerarm_l','hand_l',l,(1,-.6,-.2),f.R['hand_l']); f.turn('spine_03',(1,0,0),4*on); legs(f,FL1,FR1,KN.R['foot_l'],KN.R['foot_r']); return look(f,0,3)
def walk(t,T=1.10):
    ph=t/T; c=math.cos(ph*math.tau); f=base(); A,B=Fig('walk_a'),Fig('walk_b'); f.mix('walk_a' if c>0 else 'walk_b',abs(c)*.9,lambda b:not FING(b) and not b.startswith(('thigh','calf','foot','ball'))); gunarm(f,.8); f.t['pelvis']=f.t['pelvis']*1.0; f.fk(); S=.30; Q=[]
    for s,o in(('l',0),('r',.5)):
        u=(ph+o)%1; front,rear=(A,B) if s=='l' else (B,A); x=FL0[0]*.75*(1 if s=='l' else -1)
        if u<.58: k=u/.58; z=S-2*S*k; y=.075+.055*sm(.72,1,k); q=slerp(front.R['foot_'+s],ST.R['foot_'+s],sm(0,.22,k)); q=slerp(q,rear.R['foot_'+s],sm(.62,1,k))      # on the ground: heel, flat, toe
        else: k=(u-.58)/.42; z=-S+2*S*(k*k*(3-2*k)); y=.13*(1-k)+.075*k+.075*math.sin(math.pi*k); q=slerp(rear.R['foot_'+s],front.R['foot_'+s],sm(.1,.9,k))
        Q.append((np.array([x,y,z]),q))
    f.turn('pelvis',(0,1,0),-5*c); f.turn('spine_02',(0,1,0),9*c); legs(f,Q[0][0],Q[1][0],Q[0][1],Q[1][1],.018+.012*math.cos(ph*2*math.tau)); f.turn('head',(0,1,0),-4*c); return f
def wait(t,T=8.0):
    f=base(); gunarm(f); breathe(f,t,4.0); s=math.sin(t/T*math.tau); f.t['pelvis']=f.t['pelvis']+np.array([.018*s,0,0]); f.fk(); f.turn('spine_01',(0,0,1),1.6*s); legs(f,FL0,FR0,ST.R['foot_l'],ST.R['foot_r']); return look(f,38*(sm(.8,1.5,t)-sm(2.6,3.3,t))-34*(sm(4.4,5.1,t)-sm(6.2,7.0,t)),2*s)
def still_pose(): return legs(gunarm(base()),FL0,FR0,ST.R['foot_l'],ST.R['foot_r']).mats()
def rest():
    f=Fig(); f.t={b:v[0].copy() for b,v in REST.items()}; f.q={b:v[1].copy() for b,v in REST.items()}; return f.fk().mats()
def clips():
    out=[]
    for n,fn,T in(('pit stop',pitstop,9.6),('walk',walk,1.1),('wheel gun',gun,2.4),('wait',wait,8.0)): k=round(T*FPS); out.append((n,T,[fn(i/k*T if i<k else 0) for i in range(k+1)]))
    return out
if __name__=='__main__':
    # does anything jump, sink or stretch?
    for n,T,F in clips():
        P=np.array([[f.P[b] for b in ORDER] for f in F]); v=np.abs(np.diff(P,axis=0)).max((0,2))*FPS; q=np.array([[f.R[b] for b in ORDER] for f in F]); d=np.degrees(2*np.arccos(np.clip(np.abs((q[1:]*q[:-1]).sum(2)),0,1)))*FPS; i=ORDER.index; print(n,T,'fastest',ORDER[int(v.argmax())],round(float(v.max()),2),'m/s; fastest turn',ORDER[int(d.max(0).argmax())],round(float(d.max())),'deg/s; lowest ball',P[:,[i('ball_l'),i('ball_r')],1].min().round(3),'foot',P[:,[i('foot_l'),i('foot_r')],1].min().round(3),'loop gap',np.abs(P[0]-P[-1]).max().round(4),'hips',P[:,i('pelvis'),1].min().round(2),P[:,i('pelvis'),1].max().round(2))
