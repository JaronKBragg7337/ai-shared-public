# Paints the robot Triceratops with the shared painter (paint.py, not changed): this file only adds the animal's own markings, worked out from where each spot is on the body,
# so they run across the plates and lie under the chips, rust and dirt.   python trike_paint.py 4096 1,2,3
import sys, types; HERE='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build/'; sys.path.insert(0,HERE)
m=types.ModuleType('mathutils'); m.Vector=m.Matrix=object; g=types.ModuleType('mathutils.geometry'); g.delaunay_2d_cdt=None; sys.modules.update({'bpy':types.ModuleType('bpy'),'mathutils':m,'mathutils.geometry':g})
import numpy as np, torch, math; import trike as TK
SIZE_=sys.argv[1] if len(sys.argv)>1 else '4096'; LV=sys.argv[2] if len(sys.argv)>2 else '2'; HI=np.linalg.inv(TK.HM)
def MARKS(C,nm,tag,lv,st,P,N,n1,n2,n3,sm,D):
    """returns the colour with markings, and how metallic the markings are"""
    MK=torch.zeros_like(n1); X,Y,Z=P[0].abs(),P[1],P[2]; nz=N[2]; F=lambda a:torch.as_tensor(np.asarray(a),dtype=torch.float32,device=D); col=lambda k:F(st[k])[:,None,None]
    def put(C,k,a): return C*(1-a)+(col(k) if isinstance(k,str) else F(k)[:,None,None])*a
    wob=(n1-.5)*.9+(n2-.5)*.45; base=nm.split('.')[0]; Pn=P.cpu().numpy()
    if base.startswith(('horn','nosehorn')):
        # ivory at the root, dark at the point, with growth rings
        c0,c1=(TK.H(.262,.40,.33),TK.H(.440,1.44,1.12)) if base.startswith('horn') else (TK.H(0,.98,.25),TK.H(0,1.235,.655)); Q=F(Pn); Q=torch.stack([Q[0].abs(),Q[1],Q[2]]); ax=c1-c0; t=((Q-F(c0)[:,None,None])*F(ax)[:,None,None]).sum(0)/float(ax@ax); ring=torch.sin(t*(95 if base[0]=='h' else 40)+6*(n2-.5))
        C=col('horn0').expand_as(C)*(1+.16*(n1-.5)+.10*ring*sm(.75,.15,t)); return put(C,'horn1',(sm(.38,.92,t+.10*wob)+.10*sm(.6,.9,ring)*sm(.7,.2,t)).clamp(0,1)),MK
    if base.startswith('beak'):
        s=torch.sin(Pn_to(P,D)*46+5*(n2-.5)+3*(n1-.5)); C=col('beak').expand_as(C)*(1+.3*(n1-.5)); return put(C,'beak2',.55*sm(.35,.95,s)*sm(.30,.62,n2)),MK
    if lv=='1': return C,MK
    if base.startswith(('frill','rim')):
        q=np.moveaxis(Pn,0,-1); L=(q-HI_T)@HI_R-TK.FO; u=np.abs(L[...,0])/.97; v=<email>; th=np.degrees(np.arctan2(u,v)); r=np.hypot(u,v); R,r0=TK.fR(np.clip(th,0,TK.THM)),TK.fr0(np.clip(th,0,TK.THM)); q_=F((r-r0)/(R-r0)); thT=F(th)
        if base.startswith('rim'):
            i='abcdefghi'.index(base[-1])
            if lv=='2': C=put(C,'red' if i%2 else 'cream',torch.ones_like(n1)); C=C*(1+.14*(n1-.5)); return put(C,'choc',.85*sm(.99,.955,q_+.02*wob)),MK
            return put(C,'cream',.9*((q_-1.055).abs()<.012).float()),((q_-1.055).abs()<.012).float()
        a0=np.radians(50.); du=r*np.sin(np.radians(th)-a0); dv=r*np.cos(np.radians(th)-a0)-.835; e=F(np.sqrt((du/1.0)**2+(dv/1.12)**2+.10*du*dv))+.028*wob
        band=lambda a,b,w=.007: sm(a-w,a+w,e)*sm(b+w,b-w,e)
        if lv=='2':
            fl=.80+.085*torch.cos(thT*2*math.pi/11.9)+.03*wob; C=put(C,'choc',sm(.20,.05,q_+.05*torch.cos(thT*2*math.pi/17)+.10*wob)); C=put(C,'cream',sm(fl-.055,fl-.040,q_)); C=put(C,'red',sm(fl-.006,fl+.006,q_))
            # the big eye spot
            C=put(C,'cream',sm(.402,.390,e)); C=put(C,'red',band(.0,.360)); C=put(C,'cream',sm(.222,.210,e)); C=put(C,'ink',sm(.150,.140,e)); hl=F(np.hypot(du+.045,(dv-.055)/1.1)); C=put(C,'cream',sm(.040,.034,hl+.01*wob))
            # a tapering bar down the middle
            if base=='frill_top': w=.055+.10*q_; C=put(C,'choc',sm(w+.012,w-.012,X+.03*wob)*sm(.70,.60,q_)); 
            return C,MK
        k=(band(.360,.378,.004)+band(.205,.222,.004)+sm(.082,.076,e)).clamp(0,1); C=put(C,'red',band(.222,.360,.004)); return put(C,'cream',k),k*.95
    if lv!='2':
        if base in('blade_b','thigh_c'): C=put(C,'red',torch.ones_like(n1))
        return C,MK
    if base in('crown','nose','cheek','jugal','lip','jaw_a','jaw_b'):
        q=np.moveaxis(Pn,0,-1); L=(q-HI_T)@HI_R; f_,h_=F(-L[...,1]),F(L[...,2]); x_=F(np.abs(L[...,0])); 
        if base.startswith('jaw'): C=col('cream').expand_as(C)*(.92+.16*(n1-.5)); return put(C,'choc',.9*sm(.030,.0,x_-.03-.05*sm(.2,1.,f_)+.05*wob)*0),MK
        blaze=.150-.105*sm(.35,1.08,f_)+.05*torch.sin(f_*13.)*sm(1.1,.6,f_); C=put(C,'choc',sm(.018,-.018,x_-blaze+.05*wob)*(1. if base in('crown','nose') else 0.))
        d=torch.sqrt((f_-.475)**2*.80+(h_-.165)**2*1.25+(x_-.36)**2*.5); C=put(C,'cream',sm(.268,.255,d+.03*wob)); C=put(C,'ink',sm(.205,.192,d+.03*wob))
        if base in('jugal','cheek'): C=put(C,'red',sm(.06,.10,-f_+.27+.04*wob)*sm(.20,.12,h_+.03*wob)); 
        if base=='lip': C=put(C,'cream',sm(-.135,-.165,h_+.018*torch.sin(f_*17.)+.03*wob)); s=((f_-.50)*.35+(h_-.02)).abs(); C=put(C,'red',sm(.024,.017,s+.015*wob)*sm(.36,.44,f_)*sm(1.02,.80,f_))
        return C,MK
    if base in('blade_b','thigh_c','uparm_c'): return put(C,'choc',torch.ones_like(n1))*(1+.25*(n1-.5)),MK
    if tag=='belly': return C,MK
    # the saddle: dark over the back with tongues running down the sides, edged with a pale line; bands on the tail; dark socks
    if any(k in base for k in('thigh','uparm','blade')): mm=(Z-(2.42 if 'thigh' in base else 2.32))*1.5+.42*torch.cos(Y*2*math.pi/.56+.8)+.55*wob
    elif any(k in base for k in('shin','knee','calf','ankle','forearm','elbow','armhand','toe','fing')): mm=torch.where(Z<.9,(.42-Z)*3.,-(1.32-Z).abs()*5.+.25+0*Z)+.6*wob
    elif base.startswith('tail'): mm=.55*torch.cos(Y*2*math.pi/.66)+.55*(nz-.25)+.45*wob
    elif base.startswith('neck'): mm=(nz-.45)*1.4+.5*wob
    else: mm=(nz-.33)*1.55+.56*torch.cos(Y*2*math.pi/.62+.5*torch.sin(Y*2.1))*sm(1.0,.35,nz)+.55*wob
    C=put(C,'rim',sm(-.13,-.09,mm)); return put(C,'choc',sm(-.02,.02,mm)),MK
HI_T=TK.HM[:3,3]; HI_R=TK.HM[:3,:3]/TK.HS**2     # (point - place) @ R / scale
def Pn_to(P,D): q=np.moveaxis(P.cpu().numpy(),0,-1); L=(q-HI_T)@HI_R; return torch.as_tensor(L[...,2]*.75-L[...,1]*-.35+np.abs(L[...,0])*1.6,dtype=torch.float32,device=D)
src=open(HERE+'paint.py').read()
for a,b in(("        if st.get('patches') and rng.random()","        _pt=st.get('patches') and rng.random()"),("<st['patches']: C=lin(*st['pcols'][int(rng.integers(len(st['pcols'])))])[:,None,None].expand(3,Hh,W).clone()","<st['patches']\n        if _pt: C=lin(*st['pcols'][int(rng.integers(len(st['pcols'])))])[:,None,None].expand(3,Hh,W).clone()\n        C,MKM=MARKS(C,nm,tag,lv,st,P,N,n1,n2,n3,sm,D)"),("metal=torch.full_like(d,st.get('metal',0.));","metal=torch.maximum(torch.full_like(d,st.get('metal',0.)),MKM);")):
    assert src.count(a)==1,('the shared painter changed here:',a); src=src.replace(a,b)
sys.argv=['paint.py','trike',SIZE_,LV]; exec(compile(src,'paint.py+marks','exec'))
