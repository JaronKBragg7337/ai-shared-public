# plain numbers: does anything go through the ground, through the steps, the cabin, or the back while it moves?
import sys; sys.argv=['trike_dry.py']; exec(open('C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build/trike_dry.py').read().split("if shots:")[0])
R=RG.Rig(J,kit.PIST); M=MV(R); po=dict(R.P)
for x in kit.PIST: po[x[0]]=x[2]; po[x[3]]=x[5]
def world(g,W,sk):
    X=np.concatenate(g.v)
    if not sk: Rb,tb=W[g.bone]; return (X-po[g.bone])@Rb.T+tb
    Y=np.zeros_like(X); by={}
    for i,w in enumerate(g.w):
        for b,q in w: by.setdefault(b,([],[])); by[b][0].append(i); by[b][1].append(q)
    for b,(i,q) in by.items(): Rb,tb=W[b]; Y[i]+=((X[i]-po[b])@Rb.T+tb)*np.array(q)[:,None]
    return Y
FLm=mirror(FL); legb=lambda b: b.split('.')[0].rstrip('0123456789') in('femur','tibia','meta','foot','toe','humer','radius','hand','fing') or b[:2] in('pl','pf')
GL=[(h,gr) for g,b,gr,mir in PIECES for h in ([g,mirror(g)] if mir else [g])]
def cagebox(W,V):   # into the cabin's own resting place
    Rb,tb=W['cabin']; return (V-tb)@Rb+po['cabin']
a=np.array([1.045,.18,F0-.03]); b=np.array([1.50,.18,1.27]); d=(b-a)/np.linalg.norm(b-a); L=np.linalg.norm(b-a); n=np.cross((0,1,0),d)
for c,(fn,dur,loop,v) in M.items():
    lo=9; wl=''; st=0; ws=set(); fc=-9; bk=9; ws2=set(); fw=0
    for t in np.linspace(0,dur,17)[:-1] if loop else np.linspace(0,dur,13):
        W=fn(float(t)); Vf=[(world(g,W,True),'frame',g) for g in(FL,FLm)]
        for h,gr in GL:
            if gr in('cargo','saddle','guns','lamps'): continue
            V=world(h,W,False)
            if V[:,2].min()<lo: lo=V[:,2].min(); wl=h.name
            if h.bone and legb(h.bone):
                q=cagebox(W,V)-a; s=q@d; k=(s>0)&(s<L+.05)&(np.abs(q[:,1])<.25)&(np.abs(q@n)<.075)
                if k.any(): st=max(st,int(k.sum())); ws.add(h.name)
            if h.bone=='head':
                q=cagebox(W,V); k=(q[:,1]>Y0-.36)&(q[:,2]>F0-.16); fc=max(fc,float((q[:,1]).max())); fw+=int(k.sum())
                # frill against the back: how far into the resting chest shape
                if gr=='frill':
                    Rb,tb=W['chest']; q=(V-tb)@Rb+po['chest']; q=q[(q[:,1]>-2.05)]
                    if len(q):
                        s_=np.array([TORSO.s_y(y) for y in q[:,1]]); C=TORSO.at(s_,np.zeros(len(q))+.0); cz=np.interp(q[:,1],TORSO.P.mean(1)[::-1,1] if TORSO.P.mean(1)[0,1]>TORSO.P.mean(1)[-1,1] else TORSO.P.mean(1)[:,1],(TORSO.P.mean(1)[::-1,2] if TORSO.P.mean(1)[0,1]>TORSO.P.mean(1)[-1,1] else TORSO.P.mean(1)[:,2])); ang=np.arctan2(np.abs(q[:,0]),q[:,2]-cz); rr=np.hypot(q[:,0],q[:,2]-cz)
                        for i in range(len(q)):
                            sec_=TORSO.at(np.full(40,s_[i]),np.linspace(0,1,40)); sa=np.arctan2(np.abs(sec_[:,0]),sec_[:,2]-cz[i]); sr=np.hypot(sec_[:,0],sec_[:,2]-cz[i]); dd=rr[i]-np.interp(ang[i],sa,sr)
                            if dd<bk: bk=dd
                            if dd<.13: ws2.add(h.name)
        for V,_,g in Vf:
            z=V[:,2].min(); 
            if z<lo: lo=z; wl='frame'
            idx=np.array([legb(w[0][0]) for w in g.w]); q=cagebox(W,V[idx])-a; s=q@d; k=(s>0)&(s<L+.05)&(np.abs(q[:,1])<.25)&(np.abs(q@n)<.075); st=max(st,int(k.sum())); ws|={'frame'} if k.any() else set()
    print('%-7s lowest point %.3f (%s) | steps touched by %s %s | head reaches back to y=%.2f, points inside the cabin %d | frill to bare back %.2f m %s'%(c,lo,wl,st,sorted(ws),fc,fw,bk,sorted(ws2)[:6]))
