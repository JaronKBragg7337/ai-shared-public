# Paints one person's picture: every dot knows where on the body it sits, so seams, stripes, patches, dust and wear are drawn in place.
import os,math,numpy as np; from PIL import Image
from cast import hx; from look import frags
PACK='C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/'; N=1024
s2l=lambda a:np.where(a<=.04045,a/12.92,((np.maximum(a,0)+.055)/1.055)**2.4); l2s=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.power(np.maximum(a,1e-8),1/2.4)-.055); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); C=lambda h:np.array(hx(h))
def blur(a,r):
    n=max(1,int(round(r*.95))); a=a.astype('f4')
    for _ in range(3):
        for ax in(0,1): p=[(0,0)]*a.ndim; p[ax]=(n+1,n); c=np.cumsum(np.pad(a,p,'edge'),ax,dtype='f8'); L=c.shape[ax]; a=((np.take(c,range(2*n+1,L),ax)-np.take(c,range(0,L-2*n-1),ax))/(2*n+1)).astype('f4')
    return a
def vn(P,f,seed=0):
    """soft noise in space, -1..1"""
    q=P*f+seed*17.3; b=np.floor(q).astype(np.int64); t=q-b; t=t*t*(3-2*t); r=0
    for i in range(8):
        d=np.array([i&1,i>>1&1,i>>2&1]); c=b+d; h=(c[:,0]*73856093^c[:,1]*19349663^c[:,2]*83492791^(seed+1)*2654435761)&0x7fffffff; h=(h^(h>>13))*1274126177&0x7fffffff; v=(h%20011)/10005.5-1; w=np.prod(np.where(d,t,1-t),1); r=r+v*w
    return r
def fbm(P,f,seed=0,o=4): return sum(vn(P,f*2**i,seed+i*3)*.5**i for i in range(o))/1.6
def pic(p,n=1024): return np.asarray(Image.open(p).convert('RGBA').resize((n,n),Image.LANCZOS),'f4')/255
def samp(T,uv):
    n=T.shape[0]; x,y=np.mod(uv[:,0],1)*n-.5,np.mod(1-uv[:,1],1)*n-.5; i,j=np.floor(x).astype(int),np.floor(y).astype(int); fx,fy=(x-i)[:,None],(y-j)[:,None]; g=lambda a,b:T[b%n,a%n]; r=lambda v:v if v.ndim>1 else v[:,None]; return (r(g(i,j))*(1-fx)+r(g(i+1,j))*fx)*(1-fy)+(r(g(i,j+1))*(1-fx)+r(g(i+1,j+1))*fx)*fy
def relief(p):
    """folds and seams out of a normal picture: light on ridges, dark in creases"""
    a=pic(p)[...,:3]*2-1; nx,ny=a[...,0],a[...,1]; r=0
    for q,w in((1.2,.5),(4,1.1),(11,1.8)): x,y=blur(nx,q),blur(ny,q); r=r+w*(np.gradient(x,axis=1)-np.gradient(y,axis=0))*q
    return r/np.maximum(r.std(),1e-6)
def paint(who,sp,M,J,rig,k):
    F,pid,W=M['F'],M['pid'],M['W']; nm=J['names']; col=sp['col']; seed=int(who[1])*11+3; X=M['U'].reshape(-1,2)*N; ti,w,y,x=frags(X,np.ones(len(X)),np.arange(len(X)).reshape(-1,3),N,N); at=lambda a:np.einsum('nk,nkj->nj',w,a[ti]); P=at(M['V'][F]); Nn=at(M['N']); Nn/=np.maximum(np.linalg.norm(Nn,axis=1,keepdims=True),1e-9); S=at(M['S']); Cc=at(M['C']); p=pid[ti]; ao=np.clip(M['ao'][y,x],0,1); m=len(p); out=np.zeros((m,3)); al=np.ones(m); H=rig.H; g=rig.g; Y=lambda b:H[b]
    ez,ey,ex,hy,Hh=J['ez']*k-g,J['ey']*k,J['ex']*k,J['hy']*k,J['Hh']*k; wz,nz,kz,az=[J[q]*k-g for q in('wz','nz','kz','az')]; shx=J['shx']*k; wt=lambda *b:np.einsum('nk,nk->n',w,W[:,[i for i,q in enumerate(rig.names) if q.startswith(b)]].sum(1)[F][ti]); IS=lambda n:p==nm.index(n) if n in nm else np.zeros(m,bool)
    lum=lambda a:<email>([.3,.6,.1]); hc=C(sp['haircol']); dust=np.array([.42,.33,.22]); hg=(P[:,2]-ez)/Hh; azm=np.degrees(np.arctan2(np.abs(P[:,0]),-(P[:,1]-hy))); aox=np.ones(m)
    def cloth(i,c,fold=None,rough=.10,weave=.05,sd=0): Pi=P[i]; v=1+rough*fbm(Pi,14,seed+sd)+weave*vn(Pi,420,seed+sd+1)+.05*fbm(Pi,60,seed+sd+2,2); v=v*(1+(np.clip(fold,-2.5,2.5)*.10 if fold is not None else 0)); return c*v[:,None]
    def line(d,wd): return np.exp(-(d/wd)**2)
    # ---- skin
    i=np.where(IS('skin'))[0]
    if len(i):
        T=0
        for n,q in sp['skins']: d=PACK+'skins/'+n+'/'; T=T+q*np.log(s2l(pic(d+[f for f in os.listdir(d) if 'diffuse' in f][0],2048)[...,:3])+.004)
        T=np.exp(T)-.004; c=samp(T,S[i]); h,a,Pi=hg[i],azm[i],P[i]; head=wt('head','neck')[i]; fz=(head>.9)&(h>.15)&(h<.42)&(a<25); tone=C(sp['tone']); fore=np.median(c[fz],0) if fz.sum()>50 else np.median(c,0); c=c*(tone/fore); L=lum(c); lt=lum(tone); c=c*np.clip(lt*.62/np.maximum(L,1e-4),1,3)[:,None]**.55 if sp['race'][0]>.5 else c*np.clip(lt*.45/np.maximum(L,1e-4),1,3)[:,None]**.5; far=np.clip(L/lt,.0,3); c=c/np.maximum(far/1.25,1)[:,None]
        L=lum(c)/lt; z_=ss(34,44,a)*ss(-.95,-.70,h)*(head>.6)*(1-.8*ss(80,86,a)*ss(104,98,a)*(h<.25)); q=ss(1.06,.90,L)*z_; c=c*(1-q[:,None])+tone*.94*(1+.05*vn(Pi,300,seed))[:,None]*q[:,None]          # short hair left on the temples of the photo
        c=c*(1+.05*fbm(Pi,40,seed))[:,None]; red=np.array([1.10,.93,.90]); dx=np.abs(Pi[:,0]); front=(Nn[i][:,1]<.3)&(head>.6); b=np.exp(-((dx-.036)/.020)**2-((h+.42)/.17)**2)*front+.8*np.exp(-(dx/.014)**2-((h+.33)/.11)**2)*front+.6*(azm[i]>78)*(np.abs(h+.18)<.35)*(head>.9); c=c*(1+(red-1)*(b*.9)[:,None])
        # eyebrows, lashes, a soft lid line
        u=(dx-ex*.55)/(ex*1.05); arch=ez+Hh*(.215+(.055 if sp['gender']==0 else .03)*np.sin(np.clip(u,0,1)*2.3)); th=(.0052 if sp['gender'] else .0040)*(1.15-.65*np.clip(u,0,1)); st=.75+.35*vn(np.c_[Pi[:,0]*3,Pi[:,1],Pi[:,2]],700,seed); br=ss(1.45,.55,np.abs(Pi[:,2]-arch)/th)*ss(-.10,.06,u)*ss(1.10,.80,u)*front*np.clip(st,0,1); bc=np.minimum(hc*.8,.09) if not sp.get('grey') else hc*.55; c=c*(1-br*.88)[:,None]+bc*(br*.88)[:,None]
        d=np.hypot((dx-ex)/.0165,(Pi[:,2]-ez)/.0085); lid=line(d-1.0,.28)*(Pi[:,2]>ez-.003)*front*(Pi[:,1]<ey+.02); c=c*(1-.62*lid)[:,None]
        li=np.exp(-(dx/.022)**4-((h+.66)/.075)**4)*front; c=c*(1+(np.array([1.03,.78,.78])-1)*(li*.8)[:,None])
        if sp['gender'] and 'beard' in sp['gear']: k_=ss(-.42,-.62,h)*ss(100,70,a)*(h>-1.5)*front*(1-li); bc=C(col['beard']); c=c*(1-.75*k_)[:,None]+bc*.8*(.75*k_*(.8+.3*vn(Pi,500,seed)))[:,None]
        elif sp['gender']: k_=ss(-.40,-.62,h)*ss(95,60,a)*(h>-1.3)*front*(1-li); c=c*(1-.22*k_)[:,None]
        ln=np.interp(a,[0,25,42,55,66,78,90,102,115,130,180],[.66,.66,.58,.47,.34,.14,.24,.02,-.18,-.42,-.52] if sp.get('hair')!='braid01' else [.64,.60,.44,.24,.04,-.06,.16,-.02,-.22,-.44,-.54]); sc=ss(-.03,.09,h-ln)*(head>.5); c=c*(1-.93*sc)[:,None]+hc*.55*(.93*sc)[:,None]
        if sp.get('gloves'):          # fingerless work gloves
            hd=wt('hand')[i]+wt('grip_')[i]; gl=(hd>.35)&(wt('grip2','thumb')[i]<.45); q=cloth(i,C('#6b4526'),sd=5); c=np.where(gl[:,None],q*(1-.35*line(wt('grip_')[i]-.5,.25))[:,None],c)
        if who=='p3': lo_=wt('pelvis','thigh')[i]>.4; c=np.where(lo_[:,None],C(col['legs'])*.55,c)
        nails=wt('grip2')[i]; dirt=.12*np.clip(fbm(Pi,30,seed+9)+.2,0,1); c=c*(1-dirt[:,None])+dust*.5*dirt[:,None]; out[i]=c; aox[i]=.80
    i=np.where(IS('eyes'))[0]; c=s2l(samp(pic(PACK+'eyes/materials/%s_eye.png'%sp['eyes'])[...,:3],S[i])); q=lum(c)[:,None]; c=q+(c-q)*(.55 if 'brown' in sp['eyes'] else .85); out[i]=np.minimum(c*1.25+.008,.72); ao[i]=np.maximum(ao[i],.80)
    i=np.where(IS('hair'))[0]
    if len(i):
        d=PACK+'hair/'+sp['hair']+'/'; T=pic(d+[f for f in os.listdir(d) if 'diffuse' in f][0]); c=samp(T,S[i]); L=lum(s2l(c[:,:3])); L=L/np.maximum(np.median(L[c[:,3]>.5]),1e-4); v=np.clip(L,.25,3.2)**.75*(1+.25*vn(P[i],90,seed)); gr=sp.get('grey',0); q=hc*v[:,None]; gk=ss(.75-gr,1.15-gr*.5,.5+.5*vn(P[i]*np.array([1,1,.12]),110,seed+4))*.55; q=q*(1-gk[:,None])+np.array([.46,.44,.41])*(v[:,None]**.6)*gk[:,None] if 0<gr<.7 else q; out[i]=q; al[i]=c[:,3]; aox[i]=.9
    # ---- the clothes
    a=sp['top']; d=PACK+'clothes/'+a+'/'; i=np.where(IS('cloth')|IS('coatyoke')|(IS('sweater'))|IS('vest'))[0]
    TX=s2l(pic(d+a+'_diffuse.png')[...,:3]); RL=relief(d+a+'_normal.png'); base=blur(TX,30); DT=lum(TX)/np.maximum(lum(base),1e-3); fold=np.zeros(m); fold[i]=samp(RL,S[i])[:,0]; det=np.ones(m); det[i]=np.clip(samp(DT,S[i])[:,0],.3,2.2)
    u_,v_=np.mod(S[:,0],1),np.mod(1-S[:,1],1); lg_=wt('thigh','calf','foot')>.5; legs={'male_casualsuit02':(v_>.395)&(u_<.785),'female_casualsuit01':(v_>.395)&(u_<.755),'male_casualsuit01':(u_>.355)&(u_<.72),'male_casualsuit05':(v_>.545)&(u_<.60),'male_worksuit01':~((v_>.035)&(v_<.34)&(u_>.30)&(u_<.70))}[a]; ic=IS('cloth'); legs=(legs|lg_)&~(wt('upperarm','lowerarm','hand')>.3)&~(P[:,2]>wz+.16) if a!='male_worksuit01' else legs|lg_
    i=np.where(ic&legs)[0]; Pi=P[i]; lt=lum(samp(TX,S[i])); lt=lt/np.median(lt); c=C(col['legs'])*(np.clip(lt,.35,2.4)**.80)[:,None]*(1+.10*fbm(Pi,16,seed+2)+.05*vn(Pi,420,seed))[:,None]*(1+.07*np.clip(fold[i],-2.5,2.5))[:,None]
    # knees: worn pale, a sewn patch on one of them
    for q,sx in(('l',1),('r',-1)):
        kn=H['calf_'+q]; dx,dz=Pi[:,0]-kn[0]-.024*sx,Pi[:,2]-kn[2]+.012; fr=ss(.2,-.4,Nn[i][:,1]+.45*Nn[i][:,0]*-sx); c=c*(1+.28*np.exp(-(dx/.05)**2-(dz/.075)**2)*fr)[:,None]
        if (who,q) in(('p0','l'),('p2','r'),('p3','l'),('p3','r'),('p4','r'),('p1','l')):
            tl=.12*sx+.05*int(who[1]); ux,uz=dx*math.cos(tl)+dz*math.sin(tl),-dx*math.sin(tl)+dz*math.cos(tl); uz=uz+(.10 if who=='p3' and q=='r' else 0); hw,hh=.050,.062; e=np.maximum(np.abs(ux)/hw,np.abs(uz)/hh); inside=(e<1)&(Pi[:,1]<kn[1]+.012)&((Pi[:,0]>0)==(sx>0)); pc=C({'p0':'#8d4a3a','p1':'#47503c','p2':'#7a6a4a','p3':'#b0693a' if q=='l' else '#4a5f52','p4':'#3f5166'}[who]); pq=cloth(i,pc,sd=8,weave=.10); pq=pq*(1+.10*np.sign(np.sin(ux*900)*np.sin(uz*900)))[:,None] if q=='l' else pq
            c=np.where(inside[:,None],pq*(1-.45*ss(.90,1.,e))[:,None],c*(1-.45*ss(1.14,1.0,e)*(Pi[:,1]<kn[1]+.012))[:,None]); sti=(np.abs(e-.86)<.035)&(np.sin((ux+uz)*620)>0)&inside; c=np.where(sti[:,None],np.array([.62,.55,.42]),c)
    out[i]=c
    i=np.where(ic&~legs)[0]; Pi=P[i]; c=cloth(i,C(col['top']),fold[i]*1.3,.12)
    if a=='male_casualsuit05':
        t=blur(TX,5); q=samp(t,S[i]); shirt=(q[:,0]>q[:,1]*1.25); c=np.where(shirt[:,None],cloth(i,C(col['shirt']),fold[i]),c*np.clip(det[i],.6,1.6)[:,None]); 
    if a=='male_casualsuit01': c=c*np.clip(det[i],.72,1.25)[:,None]
    if who=='p2':          # a rust work shirt with a pale collar edge, sleeves with a band
        c=c*(1-.30*(np.sin(Pi[:,2]*2*math.pi/.011)>.82)*(wt('upperarm')[i]<.3))[:,None]
    if who=='p1': c=c*(1-.20*(np.abs(np.mod(np.where(wt('upperarm','lowerarm')[i]>.5,P[i][:,1],Pi[:,0])+.5,.028)-.014)>.0118))[:,None]
    out[i]=c; arms=wt('upperarm','lowerarm')
    i=np.where(IS('shoe'))[0]; d=PACK+'clothes/'+sp['shoe']+'/'; T=s2l(pic(d+sp['shoe']+'_diffuse.png')[...,:3]); L=lum(samp(T,S[i])); L=L/np.maximum(np.median(L),1e-4); c=C(col['shoe'])*(np.clip(L,.18,2.0)**.8)[:,None]*(1+.15*fbm(P[i],30,seed))[:,None]; sole=ss(.026,.018,P[i][:,2]); c=c*(1-sole[:,None])+np.array([.055,.045,.036])*sole[:,None]; out[i]=c
    if IS('coat').any():
        i=np.where(IS('coat'))[0]; Pi=P[i]; c=C(col['coat'])*(1+.08*fbm(Pi,9,seed)+.05*fbm(Pi,50,seed+1,2)+.06*np.clip(fold[i],-2.5,2.5))[:,None]; t=arms[i]<.35; fr=Nn[i][:,1]<.1; dx=Pi[:,0]-.012; c=c*(1-.55*line(dx,.0022)*fr*t)[:,None]*(1+.18*line(dx+.006,.004)*fr*t)[:,None]; zc=nz-.235*k
        for z in np.arange(nz-.12*k,wz-.12,-.105): dd=np.hypot(Pi[:,0]+.012,Pi[:,2]-z); b=(dd<.0125)&fr&t; c=np.where(b[:,None],np.array([.055,.075,.10])*(1+.9*ss(.0125,.006,dd)*(dd>.004))[:,None],c); c=c*(1-.4*line(dd-.0145,.003)*fr*t)[:,None]
        for sx in(-1,1):          # pocket flaps
            ux,uz=(Pi[:,0]*sx-.115*k),Pi[:,2]-(wz-.045); e=np.maximum(np.abs(ux)/.062,np.abs(uz+.10*ux)/.027); q=fr&t; c=c*(1-.42*line((e-1)*.03,.0035)*q)[:,None]*(1+.10*(e<.95)*q)[:,None]; c=c*(1-.30*line((np.maximum(np.abs(ux)/.058,np.abs(uz+.075)/.085)-1)*.05,.0030)*q*(uz<-.02))[:,None]
        hem=Pi[:,2].min(); c=c*(1-.35*line(Pi[:,2]-hem-.028,.0022)*t)[:,None]; cf=wt('lowerarm','hand')[i]; tt=np.clip(((np.abs(Pi[:,0])-abs(H['hand_l'][0]))),-1,1); c=c*(1-.35*line(tt+.045,.003)*(cf>.7))[:,None]; grime=np.clip(fbm(Pi,22,seed+6)*1.1-.15+ss(hem+.30,hem,Pi[:,2])*.35*t,0,.7); c=c*(1-grime*.55)[:,None]+dust*.8*(grime*.40)[:,None]; out[i]=c
    if IS('hood').any(): i=np.where(IS('hood'))[0]; c=C(col['hood'])*(1+.16*fbm(P[i],24,seed)+.05*vn(P[i],300,seed))[:,None]; out[i]=c
    if IS('sweater').any() or IS('rib').any():
        i=np.where(IS('sweater')|IS('rib'))[0]; Pi=P[i]; s_=np.zeros(len(i)); ar=arms[i]+wt('hand')[i]; al_=np.zeros(len(i))
        for q in 'lr': a_,b_=H['upperarm_'+q],H['hand_'+q]; d_=(b_-a_)/np.linalg.norm(b_-a_); m_=(Pi[:,0]>0)==(q=='l'); al_=np.where(m_,(Pi-a_)@d_,al_)
        vv=np.where(ar>.5,al_+.02,nz-Pi[:,2]); per=.092; f_=np.mod(vv+.0025*vn(Pi,60,seed),per)/per; st=ss(.40,.415,f_)*ss(.915,.90,f_); c=C(col['top'])*(1-st[:,None])+C(col['top2'])*st[:,None]; thin_=ss(.0,.012,np.abs(f_-.16)-.030); red=C('#a8402c'); c=c*thin_[:,None]+red*(1-thin_[:,None])
        rib=IS('rib')[i]|(ar>.5)&(al_>np.where(ar>.5,al_,-9).max()-.055); ang=np.arctan2(Pi[:,0],-(Pi[:,1]-.0)); c=np.where(IS('rib')[i][:,None],C(col['top2'])*(1+.30*np.sin(ang*95))[:,None],c); row=np.sin(vv*2*math.pi/.0075); across=np.where(ar>.5,np.arctan2(Pi[:,1],Pi[:,2]-H['lowerarm_l'][2])*6,Pi[:,0]*120); c=c*(1+.13*row+.10*np.sin(across*5.2+row)+.10*fbm(Pi,30,seed))[:,None]*(1+.05*np.clip(fold[i],-2,2))[:,None]; out[i]=c
    if IS('vest').any():
        i=np.where(IS('vest'))[0]; Pi=P[i]; c=C(col['vest'])*(1+.20*fbm(Pi,20,seed)+.10*fbm(Pi,90,seed+1,2)+.06*np.clip(fold[i],-2,2))[:,None]; fr=Nn[i][:,1]<0; back=Nn[i][:,1]>.35; c=np.where((back&(np.abs(Pi[:,0])<.15))[:,None],c*np.array([.72,.78,.85]),c)
        for z in np.arange(wz+.015,wz+.215,.052): dd=np.hypot(np.abs(Pi[:,0])-.030,Pi[:,2]-z); b=(dd<.0085)&fr&(Pi[:,0]<0); c=np.where(b[:,None],np.array([.55,.37,.13]),c); c=c*(1-.45*line(dd-.0105,.0028)*fr*(Pi[:,0]<0))[:,None]
        for sx in(-1,1): ux,uz=Pi[:,0]*sx-.085,Pi[:,2]-(wz+.075); c=c*(1-.55*line(uz+.16*ux,.0026)*(np.abs(ux)<.042)*fr)[:,None]*(1+.22*line(uz+.16*ux-.007,.005)*(np.abs(ux)<.042)*fr)[:,None]
        out[i]=c
    for q in('boots','bootcuff'):
        if IS(q).any():
            i=np.where(IS(q))[0]; Pi=P[i]; c=C(col['boots'])*(1+.16*fbm(Pi,18,seed)+.08*fbm(Pi,80,seed+1,2))[:,None]; tp=Pi[:,2].max()
            if who=='p0': c=c*(1-.35*line(tp-Pi[:,2]-.026,.003))[:,None]*(1+.35*ss(.022,.012,tp-Pi[:,2]))[:,None]
            else:
                c=c*(1.25 if q=='bootcuff' else 1.); cr=line(np.mod(Pi[:,2]+.004*vn(Pi,30,seed),.034)-.017,.004)*ss(az+.16,az+.02,Pi[:,2]); c=c*(1-.35*cr)[:,None]; bk=line(np.abs(np.abs(Pi[:,0])-abs(H['calf_l'][0]))-.0,.003)*(Nn[i][:,1]>.3); c=c*(1-.4*bk)[:,None]
                for zz in(az+.10,az+.045): b=np.abs(Pi[:,2]-zz)<.011; c=np.where(b[:,None],c*.62,c); bu=b&(np.abs(np.abs(Pi[:,0])-abs(H['calf_l'][0])-.034)<.013)&(Nn[i][:,1]<.3); c=np.where(bu[:,None],np.array([.50,.36,.15]),c)
            out[i]=c
    if IS('hat').any(): i=np.where(IS('hat'))[0]; Pi=P[i]; r=np.hypot(Pi[:,0],Pi[:,1]-hy); c=C(col['hat'])*(1+.14*fbm(Pi,16,seed)+.08*vn(Pi,260,seed+1))[:,None]; c=c*(1-.30*ss(r.max()-.020,r.max()-.002,r))[:,None]; z0=Pi[:,2].min(); sw=ss(z0+.10,z0+.055,Pi[:,2])*(r<r.max()*.62); c=c*(1-.38*sw*(.7+.5*vn(Pi,30,seed)))[:,None]; du=np.clip(Nn[i][:,2],0,1)*np.clip(.35+.6*fbm(Pi,20,seed+4),0,1)*.35; c=c*(1-du[:,None])+dust*1.2*du[:,None]; out[i]=c
    if IS('beard').any(): i=np.where(IS('beard'))[0]; Pi=P[i]; q=np.c_[Pi[:,0],Pi[:,1],Pi[:,2]*.18]; v=.62+.34*vn(q,330,seed)+.30*vn(q,150,seed+2)+.16*fbm(Pi,40,seed+1); gk=ss(.1,.7,vn(q,220,seed+5)+.3) if who=='p1' else 0*v; bc=C(col['beard']); c=bc*np.clip(v,.18,1.5)[:,None]; c=c*(1-gk[:,None]*.5)+np.array([.55,.53,.50])*(gk*np.clip(v,.2,1.4)*.5)[:,None]; out[i]=c
    if IS('apron').any():
        i=np.where(IS('apron')|IS('pocket'))[0]; Pi=P[i]; pk=IS('pocket')[i]; c=C(col['apron'])*(1+.20*fbm(Pi,14,seed)+.12*fbm(Pi,70,seed+1,3))[:,None]; c=np.where(pk[:,None],c*.86,c); stain=ss(.25,.55,fbm(Pi,13,seed+8)); c=c*(1-.38*stain)[:,None]; scr=ss(.86,.95,vn(np.c_[Pi[:,0]*4+Pi[:,2]*2,Pi[:,1],Pi[:,2]*.6],60,seed+3)); c=c*(1+.5*scr)[:,None]; zp=wz+.015
        uvb=S[i]; out[i]=c
    i=np.where(IS('strap2'))[0]
    if len(i): out[i]=C('#4a2f1b')*(1+.2*fbm(P[i],40,seed))[:,None]
    i=np.where(IS('strap'))[0]
    if len(i): out[i]=C('#3b2718')*(1+.2*fbm(P[i],40,seed)+.25*(np.abs(np.mod(P[i][:,2]*0+S[i][:,0]*150,1)-.5)<.12))[:,None]
    i=np.where(IS('roll'))[0]
    if len(i): out[i]=cloth(i,C(col['top']),None)
    i=np.where(IS('gear'))[0]
    if len(i): out[i]=np.clip(Cc[i],0,1)*(1+.14*fbm(P[i],45,seed)+.08*vn(P[i],300,seed+1))[:,None]
    # ---- dust from the road, thicker low down
    b=~(IS('team')|IS('eyes')|IS('hair')); lo=np.clip(ss(.42,.0,P[:,2])*.36+ss(.05,.0,P[:,2])*.25,0,1)*np.clip(.55+.9*fbm(P,16,seed+20,3),0,1.3)*b*np.where(IS('shoe')|IS('boots'),.62,1.); out=out*(1-lo[:,None]*.75)+dust*.85*lo[:,None]*.75
    lin=out*((1-aox)+aox*(.30+.70*ao))[:,None] if False else out*(1-aox*.68*(1-ao))[:,None]
    i=np.where(IS('team'))[0]          # the player's colour goes here: plain mid grey, only its own weave and creases on it
    if len(i): Pi=P[i]; v=.2140*(1+.07*fbm(Pi,26,seed)+.10*np.sin(Pi[:,2]*2*math.pi/.0085+vn(Pi,40,seed))*.6)*(1-.42*(1-ao[i])); v=v*(.2140/np.mean(v)); lin[i]=v[:,None]
    im=np.zeros((N,N,4),'f4'); im[y,x,:3]=np.clip(l2s(np.clip(lin,0,1)),0,1); im[y,x,3]=al; have=np.zeros((N,N),bool); have[y,x]=True; a=im[...,3].copy()
    for _ in range(10):          # colours run on past the edges, so nothing shines through at a seam
        s=np.zeros((N,N,4),'f4'); n=np.zeros((N,N),'f4')
        for dy,dx in((0,1),(1,0),(0,-1),(-1,0)): q=np.roll(im,(dy,dx),(0,1)); h=np.roll(have,(dy,dx),(0,1)); s+=q*h[...,None]; n+=h
        f=~have&(n>0); im[f]=s[f]/n[f][:,None]; have|=f
    im[~have]=[.4,.35,.3,1]; return (np.clip(im,0,1)*255+.5).astype('u1')
