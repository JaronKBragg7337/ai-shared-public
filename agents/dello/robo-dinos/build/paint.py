# Paints the armour: panel lines, rivets, vents, stripes, chips, dirt. One picture per level of armour, one shared bump picture. torch, plain python.
import sys, json, math, numpy as np, torch, torch.nn.functional as TF
from PIL import Image
who=sys.argv[1]; SIZE=int(sys.argv[2]) if len(sys.argv)>2 else 4096; levels=(sys.argv[3] if len(sys.argv)>3 else '1,2,3').split(',')
O='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/'; D=torch.device('cuda'); z=np.load(O+who+'_isl.npz',allow_pickle=True); ISL=json.loads(str(z['isl'])); K0=float(z['k']); AT={int(a):b for a,b in json.loads(str(z['at'])).items()}; S=SIZE/4096; K=K0*S; PAD=max(2,int(6*S))
T=lambda a: torch.as_tensor(np.asarray(a),dtype=torch.float32,device=D)
g_=torch.Generator(device=D)
def fbm(n,s,seed,oct=6):
    g_.manual_seed(seed); o=torch.zeros(1,1,n,n,device=D); a=1.; t=0
    for i in range(oct):
        c=max(2,round(n/s)); q=torch.rand(1,1,c,c,device=D,generator=g_); q=torch.cat([q,q[:,:,:3]],2); q=torch.cat([q,q[:,:,:,:3]],3); m=round(n*(c+3)/c); u=TF.interpolate(q,size=(m,m),mode='bicubic',align_corners=False); b=round(n/c); o+=a*u[:,:,b:b+n,b:b+n]; t+=a; a*=.55; s/=2
        if s<2: break
    o=o[0,0]/t; return ((o-o.mean())/o.std()*.17+.5).clamp(0,1)
NB=2048; MET=NB/K   # one noise picture covers this many metres
print('px per metre',round(K),'noise covers',round(MET,2),'m')
N1=fbm(NB,.60*K,1); N2=fbm(NB,.16*K,2); N3=fbm(NB,.035*K,3); N4=fbm(NB,.30*K,4,3); N5=fbm(NB,.010*K,5,3)
def scratches(n,seed):
    from PIL import ImageDraw; im=Image.new('L',(NB,NB),0); d=ImageDraw.Draw(im); r=np.random.default_rng(seed)
    for _ in range(n):
        x,y=r.random(2)*NB; a=r.normal(.25,.5) if r.random()<.7 else r.random()*math.pi; L=r.exponential(.10)*K+3; v=int(r.uniform(50,255)); d.line([x,y,x+math.cos(a)*L,y+math.sin(a)*L],fill=v,width=1 if r.random()<.8 else max(1,round(2*S)))
    return T(np.asarray(im)/255.)
SC=scratches(int(520*MET*MET/9),7)
def lin(*c): return T(c)
def segd(px,py,a,b):
    ax,ay=a; bx,by=b; dx,dy=bx-ax,by-ay; L=dx*dx+dy*dy+1e-12; t=(((px-ax)*dx+(py-ay)*dy)/L).clamp(0,1); return torch.sqrt((px-ax-t*dx)**2+(py-ay-t*dy)**2)
def rrect(px,py,cx,cy,w,h,r,rot=0.):
    x=px-cx; y=py-cy; c,s=math.cos(rot),math.sin(rot); x,y=x*c+y*s,-x*s+y*c; qx=x.abs()-w/2+r; qy=y.abs()-h/2+r; return torch.sqrt(qx.clamp(min=0)**2+qy.clamp(min=0)**2)+torch.maximum(qx,qy).clamp(max=0)-r
sm=lambda a,b,x: (lambda t: t*t*(3-2*t))(((x-a)/(b-a)).clamp(0,1))
def poff(p,d):
    p=np.asarray(p,float); a=np.roll(p,1,0); b=np.roll(p,-1,0); n=lambda v:v/np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1e-9); e0=n(p-a); e1=n(b-p); n0=np.stack([-e0[:,1],e0[:,0]],1); n1=np.stack([-e1[:,1],e1[:,0]],1); m=n(n0+n1); c=np.maximum((m*n0).sum(1),.35); return p+m*(d/c)[:,None]
alb={l:torch.zeros(SIZE,SIZE,3,device=D)+.05 for l in levels}; orm={l:torch.zeros(SIZE,SIZE,3,device=D)+T([1,.6,0]) for l in levels}; NRM=torch.zeros(SIZE,SIZE,3,device=D)+T([.5,.5,1.])
STY=json.loads(open(O+'../build/style_%s.json'%who).read())
for idx,I in enumerate(ISL):
    rng=np.random.default_rng(1000+idx*7+I['feat'].get('auto',0)); w,h=I['w'],I['h']; W=int(math.ceil(w*K))+2*PAD; Hh=int(math.ceil(h*K))+2*PAD; X0,Y0=int(round(AT[idx][0]*S))-PAD,int(round(AT[idx][1]*S))-PAD
    ys,xs=torch.meshgrid(torch.arange(Hh,device=D,dtype=torch.float32),torch.arange(W,device=D,dtype=torch.float32),indexing='ij'); px=(xs+.5-PAD)/K; py=(ys+.5-PAD)/K; ol=np.array(I['outline']); n=len(ol); dist=torch.full((Hh,W),9.,device=D); ins=torch.zeros((Hh,W),dtype=torch.bool,device=D)
    for i in range(n):
        a,b=ol[i-1],ol[i]; dist=torch.minimum(dist,segd(px,py,a,b))
        if a[1]!=b[1]: ins^=((a[1]>py)!=(b[1]>py))&(px<(b[0]-a[0])*(py-a[1])/(b[1]-a[1])+a[0])
    d=torch.where(ins,dist,-dist); gx=(px/w*2-1).clamp(-1,1); gy=(py/h*2-1).clamp(-1,1); smp=lambda q: TF.grid_sample(T(z['pos'][idx] if q=='p' else z['nor'][idx]).permute(2,0,1)[None],torch.stack([gx,gy],2)[None],align_corners=True,mode='bilinear')[0]
    P=smp('p'); N=smp('n'); X,Y,Z=P[0].abs(),P[1],P[2]; nz=N[2]; small=min(w,h)
    ox,oy=rng.integers(0,NB,2); q=lambda A: torch.roll(A,(int(oy),int(ox)),(0,1))[torch.arange(Hh,device=D)%NB][:,torch.arange(W,device=D)%NB]; n1,n2,n3,n4,n5,sc=map(q,(N1,N2,N3,N4,N5,SC))
    ht=-.0035*torch.exp(-(d.clamp(min=0)/.0045)**2)+.0022*(n4-.5)*(1.6 if small>.3 else .5)+.0002*(n3-.5); groove=lambda dd,wd,dp: -dp*sm(wd,wd*.35,dd); cav=torch.zeros_like(d); tint=torch.zeros_like(d); edge=d.clamp(min=0).clone(); dark=torch.zeros_like(d); seeds=torch.zeros_like(d); patch=torch.zeros_like(d); accent=torch.zeros_like(d)
    if small>.30: dd=(d-.040).abs(); ht+=groove(dd,.0042,.0022); cav+=sm(.011,.002,dd)*.7; accent=((d>.012)&(d<.036)).float()
    f=I['feat']; bx0,by0,bx1,by1=I['bb']; U=lambda u,v:(bx0+(bx1-bx0)*u,by0+(by1-by0)*v); ink=torch.ones_like(d) if small<=.30 else sm(.050,.056,d)
    # cut lines that break a big plate into smaller ones
    cuts=[]
    if small>.42:
        for c in range(1 if small<.7 else 2):
            al=(w>h)^(c%2==1); fr=rng.uniform(.28,.72); fr2=np.clip(fr+rng.choice([-1,1])*rng.uniform(.06,.16),.15,.85); j=rng.uniform(.25,.65); g=.05*(1 if al else w/h); p_=[(-.1,fr),(j,fr),(j+.10,fr2),(1.1,fr2)]; cuts.append([U(a,b) if al else U(b,a) for a,b in p_])
    for cl in f.get('cuts',[]): cuts.append([U(*p) for p in cl])
    for cl in cuts:
        dd=torch.full_like(d,9.); 
        for a,b in zip(cl[:-1],cl[1:]): dd=torch.minimum(dd,segd(px,py,a,b))
        ht+=groove(dd,.0045,.0026)*ink; cav=torch.maximum(cav,sm(.012,.002,dd)*ink); edge=torch.where(ink>.5,torch.minimum(edge,dd),edge)
        hor=abs(cl[-1][0]-cl[0][0])>abs(cl[-1][1]-cl[0][1]); ln=T(np.array(cl)); 
        if hor: yy=torch.as_tensor(np.interp(px[0].cpu().numpy(),[p[0] for p in cl],[p[1] for p in cl]),device=D,dtype=torch.float32)[None]; side=(py>yy).float()
        else: xx_=torch.as_tensor(np.interp(py[:,0].cpu().numpy(),[p[1] for p in cl],[p[0] for p in cl]),device=D,dtype=torch.float32)[:,None]; side=(px>xx_).float()
        tint+=side*rng.uniform(-.09,.09); ht+=side*.0006*ink
    rv=[]
    hs=list(f.get('hatch',[])); 
    if not hs and small>.5 and rng.random()<.7: hs=[(rng.uniform(.3,.7),rng.uniform(.3,.7),rng.uniform(.14,.24),rng.uniform(.10,.18))]
    for (u,v,hw,hh) in hs:
        cx,cy=U(u,v); r=rrect(px,py,cx,cy,hw,hh,.022); ht+=groove(r.abs(),.0045,.0030)-.0008*sm(.0,-.01,r); cav=torch.maximum(cav,sm(.013,.002,r.abs())); edge=torch.minimum(edge,r.abs()+.002); tint+=(r<0).float()*rng.uniform(-.10,.12); seeds+=((r.abs()<.006)&(rng.random()<2)).float()*.8
        for sx in(-1,1):
            for sy in(-1,1): rv.append((cx+sx*(hw/2-.022),cy+sy*(hh/2-.020),.0085,1))
        l=rrect(px,py,cx,cy,hw*.34,.026,.013); ht-=.006*sm(.002,-.004,l); cav=torch.maximum(cav,sm(.004,-.006,l)*.9); dark=torch.maximum(dark,sm(.0,-.006,l)*.8)
    for vn in f.get('vent',[]):
        u,v,vw,vh,nn,ro=vn; cx,cy=U(u,v); vert=vh<vw*.5 or True; fr=rrect(px,py,cx,cy,vw+.05,vh+.05,.03); ht+=.0022*sm(.004,-.002,fr)*sm(-.030,-.022,-(-fr)) if False else .0016*sm(.003,-.003,fr); edge=torch.minimum(edge,fr.abs()+.003)
        for i in range(int(nn)):
            t=(i+.5)/nn-.5; sl=rrect(px,py,cx+t*vw,cy,vw/nn*.50,vh*.92,vw/nn*.24,.30); m=sm(.0015,-.0035,sl); ht-=.012*m; dark=torch.maximum(dark,m); cav=torch.maximum(cav,sm(.010,.0,sl)*.8); edge=torch.minimum(edge,sl.abs()+.004); seeds+=(sl.abs()<.004).float()*.6
    if small>.16:
        ip=poff(ol,.0205 if small>.3 else .017); L=np.linalg.norm(np.roll(ip,-1,0)-ip,axis=1); cum=np.r_[0,np.cumsum(L)]; m=max(4,int(cum[-1]/(.095 if small>.3 else .075)))
        for t in np.arange(m)*cum[-1]/m: i=min(len(ip)-1,int(np.searchsorted(cum,t,'right')-1)); a,b=ip[i],ip[(i+1)%len(ip)]; p=a+(b-a)*((t-cum[i])/max(L[i],1e-9)); rv.append((p[0],p[1],.0060 if small>.3 else .0045,0))
    for (cx,cy,r,kind) in rv:
        ic,jc=int(cy*K)+PAD,int(cx*K)+PAD; R=int(r*3.2*K)+2; a0,a1,b0,b1=max(0,ic-R),min(Hh,ic+R),max(0,jc-R),min(W,jc+R)
        if a1<=a0 or b1<=b0: continue
        s=(slice(a0,a1),slice(b0,b1)); e=torch.sqrt((px[s]-cx)**2+(py[s]-cy)**2)
        if kind: ht[s]+=groove((e-r).abs(),.0022,.0016); an=rng.random()*3.14; bar=((px[s]-cx)*math.sin(an)-(py[s]-cy)*math.cos(an)).abs(); ht[s]-=.0022*sm(.0022,.0008,bar)*(e<r*.8); cav[s]=torch.maximum(cav[s],sm(r*1.7,r*.9,e)*.55); patch[s]=torch.maximum(patch[s],(e<r).float())
        else: ht[s]+=.0016*torch.sqrt((1-(e/r)**2).clamp(min=0)); cav[s]=torch.maximum(cav[s],sm(r*2.1,r*.9,e)*(e>r*.85)*.7)
        edge[s]=torch.minimum(edge[s],(e-r).abs()+.0035); seeds[s]+=(e<r).float()*(.35 if rng.random()<.35 else 0)
    # where water runs: straight down the armour
    zg=torch.stack([(z_:=T(z['pos'][idx][...,2]))[20,39]-z_[20,0],z_[39,20]-z_[0,20]]); vx,vy=-float(zg[0])/w,-float(zg[1])/h; L=math.hypot(vx,vy); str_=torch.zeros_like(d)
    if L>.15:
        vx,vy=vx/L,vy/L; lo=(n2>.52).float()*(edge<.006).float()*.35; src=(seeds+lo).clamp(0,1)[None,None]; 
        for i in range(1,26): t=i*.0125*K; g=torch.stack([((xs-vx*t+.5)/W*2-1),((ys-vy*t+.5)/Hh*2-1)],2)[None]; str_=torch.maximum(str_,TF.grid_sample(src,g,align_corners=False,padding_mode='zeros')[0,0]*(1-i/26.)**1.3)
        str_=TF.avg_pool2d(str_[None,None],5,1,2)[0,0]*sm(.35,.62,n3*.5+n2*.5)
    for lv in levels:
        st=STY[lv]; tag=I['tag']; nm=I['name']; base=lin(*st['belly' if tag=='belly' else 'base']); C=base[:,None,None].expand(3,Hh,W).clone(); pdark=torch.zeros_like(d)
        if st.get('stripes'):
            leg=any(k in nm for k in('thigh','shin','knee','calf','ankle','toe','arm')); hd=any(k in nm for k in('crown','nose','cheek','lip','jaw')); wp=.10*torch.sin(3.3*Z+1.7*Y+2*X)+.06*torch.sin(9.1*Z-4*Y)+.12*(n2-.5)
            sc_=st.get('sscale',1.)
            if leg: c=(Z*1.0-.45*Y+wp)*2.35/sc_; wd=.30*sm(.55,2.9,Z)*(.5+.5*sm(-.2,.5,N[0].abs()))
            elif hd: c=(Y*.9+Z*.55+wp*.55)*3.6/sc_; wd=.40*sm(st.get('hz0',4.95),st.get('hz1',5.62),Z)
            else: c=(Y+.30*Z+wp)*(1.75+.10*Y.clamp(min=0))/sc_; wd=.36*sm(-.50,.95,nz)
            if tag=='belly': wd=wd*0
            fr=(c-torch.floor(c)-.5).abs(); s_=sm(.012,-.012,fr-wd*(.72+.56*torch.frac(torch.floor(c)*.618))*.5*1.35); pdark=s_*(wd>.02)
            if hd and 'eye' in STY: ex,ey,ez,er=STY['eye']; e=torch.sqrt((X-ex)**2*.6+(Y-ey)**2*.8+(Z-ez)**2*1.5); pdark=torch.maximum(pdark,sm(er+.05,er+.03,e+.05*(n2-.5)))
            C=C*(1-pdark)+lin(*st['stripe'])[:,None,None]*pdark
        if st.get('patches') and rng.random()<st['patches']: C=lin(*st['pcols'][int(rng.integers(len(st['pcols'])))])[:,None,None].expand(3,Hh,W).clone()
        C=C*(1+tint+.16*(n1-.5)+.05*(n3-.5))
        if st.get('trim') and small>.30: C=C*(1-accent)+lin(*st['trim'])[:,None,None]*accent
        rough=st['rough']+.22*(n1-.5)+.16*(n3-.5); metal=torch.full_like(d,st.get('metal',0.)); 
        if st.get('trim') and small>.30: metal=torch.maximum(metal,accent*.95); rough=rough*(1-accent)+accent*.32
        # dust thrown up from the ground, thin on top
        low=sm(1.7,.15,Z)*st['mud']; wear=st['wear']*(1+.9*low+(.5 if 'toe' in nm or 'ankle' in nm else 0)+(.35 if 'lip' in nm or 'jaw' in nm else 0)); ew=torch.exp(-edge/.006)*.36+torch.exp(-edge/.020)*.24+torch.exp(-edge/.09)*.07
        nn_=n3*.62+n5*.38; cq=ew*wear+.10*(n2-.5)*wear+.035*wear-(1-nn_)*.60+.060; chip=sm(.0,.03,cq); prim=sm(-.022,-.008,cq); scm=(sc*sm(.45,.7,n1*.5+n2*.5)*wear*1.15).clamp(0,1); chip=torch.maximum(chip,(scm>.62).float()*.85); 
        chip=torch.maximum(chip,patch*st.get('screw',.8)); pc=lin(*st['primer'])[:,None,None]; mc=lin(*st['bare'])[:,None,None]*(.82+.5*(n3-.5)); C=C*(1-prim)+pc*prim; C=C*(1-chip)+mc*chip; metal=metal*(1-prim)*(1-chip)+chip; rough=rough*(1-chip)+(.40+.25*(n5-.5))*chip; rough=rough*(1-.25*scm)
        ru=(sm(.52,.74,n2*.6+n3*.4+.25*chip+.10*str_)*st['rust']*(.35+.65*chip.clamp(0,1)+.5*st.get('rustall',0))).clamp(0,1); rc=lin(.19,.062,.018)[:,None,None]*(.7+.9*(n3-.35)); C=C*(1-ru)+rc*ru; metal=metal*(1-ru); rough=rough*(1-ru)+.85*ru
        C=C*(1-.55*str_*st['streak']*T([.8,.95,1.1])[:,None,None]); rough=(rough+.18*str_*st['streak'])
        gr=(cav*st['grime']).clamp(0,1); C=C*(1-.80*gr); rough=rough+.25*gr*(1-metal)
        du=(low*sm(.30,.70,n2*.5+n1*.5+.30*low)+.30*st['dust']*sm(.35,.95,nz)*sm(.40,.70,n1)+.35*st['dust']*sm(.06,.0,d)*sm(.45,.65,n2)).clamp(0,.92); C=C*(1-du)+lin(.23,.165,.105)[:,None,None]*(.8+.5*(n3-.5))*du; rough=rough*(1-du)+.93*du; metal=metal*(1-du)
        C=C*(1-dark*.94); rough=rough*(1-dark)+.75*dark; metal=metal*(1-dark)
        rim=sm(.001,-.004,d)*.75; C=C*(1-rim)+mc*rim*.9; metal=metal*(1-rim)+rim; rough=rough*(1-rim)+.45*rim
        sl=(slice(max(0,Y0),min(SIZE,Y0+Hh)),slice(max(0,X0),min(SIZE,X0+W))); s2=(slice(sl[0].start-Y0,sl[0].stop-Y0),slice(sl[1].start-X0,sl[1].stop-X0)); alb[lv][sl]=C.permute(1,2,0).clamp(0,1)[s2]; orm[lv][sl]=torch.stack([1-.45*cav,rough.clamp(.08,1),metal.clamp(0,1)],2)[s2]
    dx=(torch.roll(ht,-1,1)-torch.roll(ht,1,1))*K*.5; dy=(torch.roll(ht,-1,0)-torch.roll(ht,1,0))*K*.5; nn=torch.stack([-dx,dy,torch.ones_like(dx)],2); nn=nn/nn.norm(dim=2,keepdim=True); NRM[sl]=(nn*.5+.5)[s2]
srgb=lambda c: torch.where(c<=.0031308,c*12.92,1.055*c.clamp(min=1e-6)**(1/2.4)-.055)
def save(a,n): Image.fromarray((a.clamp(0,1)*255+.5).byte().cpu().numpy()).save(O+'tex/'+n+'.png')
save(NRM,who+'_n')
for l in levels: save(srgb(alb[l]),who+'_a%s'%l); save(orm[l],who+'_o%s'%l)
print('PAINTED',who,len(ISL),'pieces')
