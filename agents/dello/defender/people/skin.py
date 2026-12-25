# The Defender: people, step 2 of 2. Paints one body's pictures (skin, hair, cloth), lays them on one sheet, and writes the small file the browser reads.
#   python skin.py judge,pell          out/<id>.npz -> ../site/lab/the-defender-3d/a/people/<id>.glb + <id>.webp
import sys,os,json,math,gzip,zlib,struct,time,numpy as np; sys.dont_write_bytecode=True; HERE=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); sys.path.insert(0,HERE)
from PIL import Image,ImageDraw,ImageFilter; from cast import CAST,hx
PACK='C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/'; DST=HERE+'/../site/lab/the-defender-3d/a/people/'; OUT=HERE+'/out/'; os.makedirs(DST,exist_ok=True)
s2l=lambda a:np.where(a<=.04045,a/12.92,((np.maximum(a,0)+.055)/1.055)**2.4); l2s=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.power(np.maximum(a,1e-8),1/2.4)-.055); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def blur(a,r):
    """soft average, three quick box passes; works on 2 or 3 numbers per dot"""
    n=max(1,int(round(r*.95))); a=a.astype('f4')
    for _ in range(3):
        for ax in(0,1):
            p=[(0,0)]*a.ndim; p[ax]=(n+1,n); c=np.cumsum(np.pad(a,p,'edge'),ax,dtype='f8'); L=c.shape[ax]; a=((np.take(c,range(2*n+1,L),ax)-np.take(c,range(0,L-2*n-1),ax))/(2*n+1)).astype('f4')
    return a
def noise(sh,r,seed): a=blur(np.random.default_rng(seed).normal(size=sh).astype('f4'),r) if r>=1 else np.random.default_rng(seed).normal(size=sh).astype('f4'); return (a-a.mean())/a.std()
def pic(p,n=None):
    im=Image.open(p).convert('RGBA'); im=im.resize((n,n),Image.LANCZOS) if n and im.size[0]!=n else im; return np.asarray(im,'f4')[::-1]/255
def tab(u,v,T): n,m=T.shape; x,y=np.mod(u,1)*m,np.mod(v,1)*n; i,j=x.astype(int)%m,y.astype(int)%n; fx,fy=x-np.floor(x),y-np.floor(y); a=T[j,i]*(1-fx)+T[j,(i+1)%m]*fx; b=T[(j+1)%n,i]*(1-fx)+T[(j+1)%n,(i+1)%m]*fx; return a*(1-fy)+b*fy
NT=noise((512,512),1.0,5); NT=NT/NT.std()
def cells(P,s,seed=1):
    """distance to the nearest of many scattered points in space: small curls"""
    q=P/s; b=np.floor(q).astype(np.int64); d1=np.full(P.shape[:-1],9.,'f4')
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            for dz in(-1,0,1):
                c=b+np.array([dx,dy,dz]); h=(c[...,0]*73856093^c[...,1]*19349663^c[...,2]*83492791^seed*7919)&0x7fffffff; r=np.stack([((h*k)%10007)/10007 for k in(16807,48271,69621)],-1); d1=np.minimum(d1,np.sqrt(((c+r-q)**2).sum(-1)).astype('f4'))
    return d1
def skins(sp,n=2048):
    s=0
    for nm,w in sp['skin']: d=PACK+'skins/'+nm+'/'; f=[x for x in os.listdir(d) if 'diffuse' in x][0]; s=s+w*np.log(s2l(pic(d+f)[...,:3])+.004)
    return np.exp(s/sum(w for _,w in sp['skin']))-.004
def strands(P,ok,J,sp,h,seed=0):
    """what short hair looks like, by where it sits on the head: straight hair falls from the crown, curls are little cells. Gives 0..1 tone and 0..1 thickness"""
    C=np.array(J['C']); up=np.array([0,.42,.90]); q=P-C; r=np.linalg.norm(q,axis=-1)+1e-6; q=q/r[...,None]; e1=np.array([1.,0,0]); e2=np.cross(up,e1); a=np.arctan2(q@e2,q@e1)/6.2832; t=np.arccos(np.clip(q@up,-1,1)); st=h.get('style','straight')
    if st=='curl': z=h.get('curl',.0036); c1,c2=cells(P+z*.3*np.sin(P[...,[1,2,0]]*4.4/z),z,3+seed),cells(P,z*.55,9+seed); n=np.clip(1.10-1.05*c1,0,1)*.6+np.clip(1.05-1.0*c2,0,1)*.4; n=.5+(n-.5)*h.get('deep',.75); return np.clip(n,0,1),np.clip(n*1.5-.05,0,1)
    if st=='part':          # combed over from a parting on his left: strands run across the head and a little back, and down again at the back of the head
        px=J['hx']+h['crop']['part']; z0=J['ez']+J['H']*.35; x,y,z=P[...,0]-px,P[...,1],P[...,2]; s_=np.where(x<0,-1.,1.); along=np.hypot(np.abs(x),np.maximum(J['ez']+J['H']-z,0)); u=y+.12*np.abs(x)-(.42*along*ss(.0,.10,along)+.10*along)-s_*.004; v=along/.09
        n1=.5*tab(u/.56*2.6+.06*np.sin(v*3),v*.05+seed*.31,NT)+.35*tab(u/.56*6.0+.3,v*.08+.17,NT)+.22*tab(u/.56*1.1,v*.03+.6,NT); n2=.5*tab(a*2.2,t*.045+seed*.31,NT)+.35*tab(a*5.1+.3,t*.07+.17,NT)+.25*tab(a*.8,t*.03+.6,NT); k=ss(C[1]+.015,C[1]+.060,y); n=.5+.27*(n1*(1-k)+n2*k)
        ln=np.exp(-(x/.0021)**2)*ss(C[1]+.045,C[1]+.005,y)*ss(.42,.55,(z-J['ez'])/J['H']); n=n*(1-.55*ln); return np.clip(n,0,1),np.clip(.5+.55*(n-.42)*2.2,0,1)
    w=.012*np.sin(t*9+a*19) if st=='wave' else .004*np.sin(t*7+a*25); u=a+w; n=.5*tab(u*2.2,t*.045+seed*.31,NT)+.35*tab(u*5.1+.3,t*.07+.17,NT)+.25*tab(u*.8,t*.03+.6,NT); wv=.5*np.sin(t*42+a*30+1.2*np.sin(a*44)) if st=='wave' else 0; n=.5+.26*n+.18*wv; return np.clip(n,0,1),np.clip(.5+.55*(n-.42)*2.2,0,1)
def paint(name,sp,Z,J):
    S={}; cr=J['crop']; X0,Y0,X1,Y1=cr; ok=Z['map_ok']; P=Z['map_P'].astype('f8'); big=sp.get('big',True); C=np.array(J['C']); ez,ey,H,yl,hx0=J['ez'],J['ey'],J['H'],J['yl'],J['hx']; h=sp['hair']; hair=np.array(hx(h['col'])); hair2=np.array(hx(h.get('col2',h['col']))); up2=lambda a:np.asarray(Image.fromarray(a.astype('f4')).resize((X1-X0,Y1-Y0),Image.BILINEAR)); seed=sum(map(ord,name))
    # ---- skin
    m=skins(sp); m*=np.array(sp.get('tint',(1,1,1))); n=m.shape[0]; m*=(1+.030*noise((n//8,n//8),1.5,seed)+.0)[...,None].repeat(8,0).repeat(8,1)[:n,:n]; m*=(1+.022*noise((n,n),1.0,seed+1))[...,None]
    if sp.get('tan'): m*=1-sp['tan']*np.array([.10,.24,.30])
    az=np.degrees(np.arctan2(np.abs(P[...,0]-C[0]),-(P[...,1]-C[1]))); hg=(P[...,2]-ez)/H; reg=m[Y0:Y1,X0:X1]; half=reg[::2,::2]; ed=Z['map_edge']; ears=Z['map_ears']; lips=blur(Z['map_lips'].astype('f4'),1.5)
    fz=ok&(hg>.28)&(hg<.45)&(az<30); fore=np.median(half[fz],0)
    if sp.get('tone'): k=np.array(hx(sp['tone']))/fore; m*=k; reg=m[Y0:Y1,X0:X1]; half=reg[::2,::2]; fore=fore*k
    lm=<email>([.3,.6,.1]); fl=<email>([.3,.6,.1]); k=blur((ss(.78,.50,lm/fl)*(ok&(((az>52)&(hg>-.75))|((az>105)&(hg>-1.35))|(hg>.40))&(ears<.35))).astype('f4'),4); k=np.clip(k*1.7,0,1); half=half*(1-k[...,None])+fore*.92*k[...,None]          # what is left of the hair in the photo
    sd=np.where(ed>0,.03,-.03).astype('f4'); b_=np.zeros(ok.shape,bool); b_[:,1:]|=ok[:,1:]&ok[:,:-1]&((ed[:,1:]>0)!=(ed[:,:-1]>0)); b_[1:]|=ok[1:]&ok[:-1]&((ed[1:]>0)!=(ed[:-1]>0)); bp=P[b_][::2].astype('f4'); near=np.argwhere(ok&(np.abs(ed)<.45))          # metres from the hairline, + inside the hair
    if len(bp):
        for q_ in np.array_split(near,max(1,len(near)//6000)): p_=P[q_[:,0],q_[:,1]].astype('f4'); d_=np.sqrt(np.maximum((p_**2).sum(1)[:,None]+(bp**2).sum(1)[None]-2*p_@bp.T,0)).min(1); sd[q_[:,0],q_[:,1]]=np.minimum(d_,.03)*np.where(ed[q_[:,0],q_[:,1]]>0,1,-1)
    Z['map_sd']=sd; gr=noise(ok.shape,.6,seed+2); bare=ss(.02,.10,np.where(ok,(hg-.30),-1))*0+ss(-.02,.06,np.where(ok,ed,-1))*(ears<.3); g5=blur(half,14); sc=fore*(1+.035*gr)[...,None]*(1+.05*noise(ok.shape,8,seed+3))[...,None]; half=half*(1-bare[...,None])+sc*bare[...,None]
    if h.get('below') or h.get('line') and h['line'][0][1]>.7: k=ss(.34,.66,hg)*(ears<.3)*ok; half=half*(1-k[...,None])+sc*k[...,None]          # a bare head: no painted hair left from the photo
    if h.get('crop'): lm=<email>([.3,.6,.1]); k=blur((ss(.97,.74,lm/fl)*ss(-.040,-.018,sd)*(ok&(az>50)&(hg>-.12)&(ears<.35))).astype('f4'),5); k=np.clip(k*1.5,0,1)[...,None]; half=half*(1-k)+sc*.96*k          # dark temples left over from the photo
    root=np.minimum(hair*(1-h.get('gray',0))+np.array([.42,.40,.37])*h.get('gray',0),.34)*.75; pw_=float(ss(.28,.60,np.array(hair.mean()))); root=root*(1-pw_)+fore*.86*pw_
    if h.get('tail') and 'map_cover' in Z: Z['map_cover']=Z['map_cover']*np.maximum(ss(-.040,-.020,P[...,2]-ez),ss(118,135,az)).astype('f4')          # no hair painted on the neck below the ear
    if 'map_cover' in Z: cw=blur(Z['map_cover'],9); Z['map_cw']=cw; cv=np.maximum(np.maximum(blur(Z['map_cover'],2.2),np.clip(cw*1.7,0,1)**1.3*np.clip(.56+.10*gr,0,1)),ss(-.07,.05,hg+.030*(2*strands(P,ok,J,sp,dict(h,style='straight'))[0]-1)-np.interp(az,[0,14,30,46,180],[.57,.59,.63,.55,.55]))*ok); bk_=ss(96,106,az)*ss(-.22,-.08,hg)*ok; cv=np.maximum(cv,bk_); rs_=strands(P,ok,J,sp,dict(h,style='straight'))[0]; rb=root[None,None]*((.42+.75*rs_)[...,None]*(1-pw_)+pw_)*(1-bk_[...,None]*pw_)+(hair*.80)[None,None]*bk_[...,None]*pw_; k=np.clip(cv*1.15,0,1)*(.93 if pw_>.3 else .985)*(ears<.5); half=half*(1-k[...,None])+rb*k[...,None]
    if h.get('crop'):
        t,d=strands(P,ok,J,sp,h); out_=np.interp(np.where(ok,az,0),[0,40,58,180],[.009,.011,.017,.018]); e_=np.where(ok,sd,-1)+.0035*(2*t-1)+.0012*gr; k=ss(-1.,.25,e_/out_)**(1.0 if h.get('style')!='curl' else 1.2); k=k*(.30+.70*d+(1-.30-.70*d)*ss(0,.7,e_/out_))*(ears<.35)*.94; k=np.where(hg<-.62,0,k); half=half*(1-k[...,None])+((hair*(1-h.get('gray',0))*.72+hair2*.28)*((.55+.75*t) if h.get('style')!='curl' else (.80+.30*t))[...,None])*k[...,None]
    bc=np.array(hx(sp['browcol'])) if sp.get('browcol') else np.minimum(hair*.75+.004,.16); k=np.clip(Z['map_brow']*1.15,0,1)*.88; half=half*(1-k[...,None])+bc*k[...,None]
    g=lambda cx,cz,r,ry=None:np.exp(-((np.abs(P[...,0]-hx0)-cx)/r)**2-((P[...,2]-ez-cz)/(ry or r))**2)*(P[...,1]<ey+.05)*ok
    lum=float(<email>([.2,.7,.1])); warm=np.array([.10,-.05,-.04])*(1 if lum>.2 else .5); half=half*(1+(g(.036,-.040,.017,.013)+.6*g(0,-.042,.010))[...,None]*warm)
    if sp.get('lip'): k=np.clip(lips*1.1,0,1)*sp['lip']; tn=np.array([.44,.13,.12]) if lum>.2 else np.array([.26,.075,.070]); half=half*(1-k[...,None])+tn*k[...,None]
    if sp['g'] and not sp.get('beard'):
        f=ss(-.004,-.016,P[...,2]-yl)*ss(.070,.050,np.abs(P[...,0]-hx0))*(P[...,1]<ey+.075)*ss(-.080,-.062,P[...,2]-yl)+np.exp(-((np.abs(P[...,0]-hx0))/.027)**4)*ss(.003,.008,P[...,2]-yl)*ss(.021,.015,P[...,2]-yl)*(P[...,1]<ey+.02); f=np.clip(f,0,1)*(1-lips)*ok; dots=np.clip(.45+.5*noise(ok.shape,.6,seed+7),0,1); k=f*dots*sp.get('stubble',.16); half=half*(1-k[...,None])+root*k[...,None]
    if 'map_beard' in Z: k=np.clip(Z['map_beard'],0,1)*np.clip(.6+.4*gr,0,1)*.80*(1-lips); b=np.array(hx(sp['beard']['col'])); half=half*(1-k[...,None])+np.minimum(b,.35)*.7*k[...,None]
    k=np.clip(Z['map_lash1'],0,1)*(.86 if not sp['g'] else .62); half=half*(1-k[...,None])+np.array([.012,.008,.007])*k[...,None]; k=np.clip(Z['map_lash2'],0,1)*(.34 if not sp['g'] else .22); half=half*(1-k[...,None])+np.array([.05,.025,.02])*k[...,None]
    # small changes go back into the full-size picture as a difference, so pores stay
    old=reg[::2,::2]; ratio=np.log(np.maximum(half,.002)/np.maximum(old,.002)); full=reg*np.exp(np.stack([up2(ratio[...,i]) for i in range(3)],-1)); reg[:]=np.where(up2(ok.astype('f4'))[...,None]>.5,full,reg)
    yy,xx=np.mgrid[0:n,0:n]/n; ins=((xx<.17)&(yy>.52)&(yy<.66))|((xx>.74)&(xx<.95)&(yy<.15)); m[ins]=m[ins]*np.array([.42,.30,.30])
    # the back of the neck lies outside the face map: painted hair left there goes too
    sk_=Z['mat'][Z['F'][:,0]]==0; Vc_=Z['V'][Z['F']].mean(1); a_=np.degrees(np.arctan2(np.abs(Vc_[:,0]-C[0]),-(Vc_[:,1]-C[1]))); g_=(Vc_[:,2]-ez)/H; r_=np.hypot(Vc_[:,0]-C[0],Vc_[:,1]-C[1]); nk_=sk_&(a_>92)&(g_>-1.9)&(g_<-.30)&(r_>.029)&(r_<.125); im_=Image.new('L',(n,n),0); dr_=ImageDraw.Draw(im_); [dr_.polygon([(float(u*n),float(v*n)) for u,v in t_],fill=255) for t_ in Z['O'][nk_]]
    M_=np.asarray(im_.filter(ImageFilter.MaxFilter(9)),'f4')/255; lo_=np.asarray(im_)>0; M_=np.where(ins,0,M_)          # never the inside of the mouth
    if lo_.sum()>400:
        lm_=<email>([.3,.6,.1]); ref=np.median(m[lo_&(lm_>np.percentile(lm_[lo_],45))],0); rl=float(<email>([.3,.6,.1])); k=blur((M_*ss(.80,.58,lm_/rl)).astype('f4'),5); k=np.clip(k*1.8,0,1)[...,None]*blur(M_,3)[...,None]; y_,x_=np.mgrid[0:n,0:n]; m=m*(1-k)+ref*(.97+.05*noise((n,n),5,seed+21))[...,None]*k
    S['skin']=np.dstack([l2s(np.clip(m,0,1)),np.ones((n,n),'f4')])
    # ---- eyes: never paper white
    e=pic(PACK+'eyes/materials/%s_eye.png'%sp['eyes']); q=s2l(e[...,:3]); sat=(q.max(2)-q.min(2))/np.maximum(q.max(2),.02); wh=ss(.45,.15,sat)*ss(.15,.45,q.mean(2)); L=<email>([.3,.6,.1]); q=np.where(wh[...,None]>.5,q,q*.7+L[...,None]*.3); q=np.where((wh[...,None]<=.5)&(sp['eyes'] in('brown','brownlight')),q*.3+.7*L[...,None]*(np.array([1.62,.80,.36]) if sp['eyes']=='brown' else np.array([1.5,.86,.36])),q); q=np.where((wh[...,None]<=.5)&(sp['eyes'] not in('brown','brownlight')),(q*.42+.58*L[...,None]*{'green':np.array([1.12,1.02,.62]),'bluegreen':np.array([.88,1.04,1.08])}.get(sp['eyes'],np.array([.86,1.02,1.26])))*.80,q); q=q*(1-wh[...,None]*(1-np.array([.74,.70,.66]))); S['eyes']=np.dstack([l2s(q),np.ones(L.shape,'f4')])
    # ---- hair
    if h.get('mh'):
        d=PACK+'hair/'+h['mh']+'/'; a=pic(d+next(x for x in os.listdir(d) if x.endswith('diffuse.png')),1024); L=s2l(a[...,:3]@np.array([.3,.59,.11],'f4')); on=a[...,3]>.6; med=np.median(L[on]); pale=hair.mean()>.25; r=np.clip((np.maximum(L,.001)/med)**(.38 if pale else .62),.42 if pale else .30,1.45 if pale else 2.3); r=r/np.median(r[on]); r=1+(r-1)*h.get('streak',.62 if h['mh']=='long01' and hair.mean()>.02 else 1.); c=np.repeat(hair[None,None],1024,0).repeat(1024,1)
        if h.get('gray'): fn=np.random.default_rng(seed+9).normal(size=(1024+64,1024)).astype('f4'); fn=np.cumsum(fn,0); fn=fn[64:]-fn[:-64]; fn/=fn.std(); k=np.clip(h['gray']*1.05+(.13 if h['gray']>.3 else .05)*fn,h['gray']*.55,.85); c=c*(1-k[...,None])+np.array([.42,.40,.37])*k[...,None]
        q=c*r[...,None]*(1+.05*noise((1024,1024),40,seed+11))[...,None]; w=blur(on.astype('f4'),6); fill=blur(q*on[...,None],6)/np.maximum(w,1e-3)[...,None]; q=np.where(on[...,None],q,np.where(w[...,None]>1e-3,fill,hair)); S['hair']=np.dstack([l2s(np.clip(q,0,1)),a[...,3]])
    def sheet(st,dens,col,c2,gk,edge,seed_,hd):          # painted on the head's own layout, 1024 size
        A=np.zeros((1024,1024,4),'f4'); t=np.clip((st-.5)*1.0+.5,0,1); k=ss(.25,.95,noise(ok.shape,.7,seed_)*.16+.42+gk); c=col*(1-k[...,None])+c2*k[...,None]; q=c*(.42+1.10*t)[...,None]*(.92+.08*ss(.1,.95,edge))[...,None]; al=np.clip(dens*1.05-.12+1.1*(edge-.5),0,1)*ss(0,.25,edge); y0,x0=Y0//2,X0//2; A[...,:3]=l2s(np.clip(col*.8,0,1)); A[y0:y0+ok.shape[0],x0:x0+ok.shape[1],:3]=np.where(ok[...,None],l2s(np.clip(q,0,1)),A[y0:y0+ok.shape[0],x0:x0+ok.shape[1],:3]); A[y0:y0+ok.shape[0],x0:x0+ok.shape[1],3]=np.where(ok,al,0); return A
    if h.get('crop'):
        tmp=np.exp(-((az-62)/26)**2)*ss(.45,.1,hg)*.25          # gray starts at the temples
        for i in(0,1): t,d=strands(P,ok,J,sp,h,i*3); S['crop%d'%i]=sheet(t,np.clip(d+(.45 if i==0 else .10),0,1),hair,hair2,tmp-.02,ss(-.0055,.0125,np.where(ok,sd,-1)+.0040*(2*t-1)+.0010*gr)*(ears<.3),seed+20+i,h)
    if 'map_beard' in Z:
        b=sp['beard']; bcol=np.array(hx(b['col'])); w=np.clip(Z['map_beard'],0,1)
        for i in(0,1):
            if b.get('curl'): c1=cells(P,.0034,31+i); t=np.clip(1.15-1.2*c1,0,1); d=np.clip(t*1.5-.05,0,1)
            else: u=(P[...,0]-hx0)*np.where(P[...,0]>hx0,1,-1); t=np.clip(.5+.30*tab(u*30+.6*P[...,1]*12,P[...,2]*4.5+i*.4,NT)+.22*tab(u*62,P[...,2]*9+.3,NT),0,1); d=np.clip(.5+1.1*(t-.42),0,1)
            S['beard%d'%i]=sheet(t,np.clip(d+(.40 if i==0 else .05),0,1),bcol,np.minimum(bcol*2.2,.6),-.10,ss(.20,1.0,w+.05*gr+.30*(t-.5)),seed+30+i,b)
    T=Z['map_teeth']; T=np.asarray(Image.fromarray((np.clip(T,0,1)*255).astype('u1')).resize((640,352),Image.LANCZOS),'f4')/255; q=s2l(T); L=<email>([.3,.6,.1]); q=np.where((q[...,0]>q[...,1]*2.0)[...,None]&(L>.03)[...,None],np.minimum(q*1.5+.05,.55),np.where((L>.12)[...,None],np.minimum(q*.90,.64)*np.array([1,.955,.86]),q+np.array([.10,.03,.03]))); T2=np.zeros((640,640,4),'f4'); T2=np.dstack([np.asarray(Image.fromarray((l2s(np.clip(q,0,1))*255).astype('u1')).resize((640,640),Image.BILINEAR),'f4')/255,np.ones((640,640),'f4')]); S['teeth']=T2
    S.update(clothes(name,sp,Z,J,seed)); return S
def posmap(Z):
    """where on the body every dot of the clothes picture lies (1024 size)"""
    if 'pm_' in Z: return Z['pm_']
    m=1024; Fc,Vc,tri=Z['nF'],Z['nV'].astype('f8'),Z['nU']; Pm=np.zeros((m,m,3),'f4'); on=np.zeros((m,m),bool)
    for f in range(len(Fc)):
        t=tri[f]*m; lo=np.maximum(np.floor(t.min(0)).astype(int)-1,0); hi=np.minimum(np.ceil(t.max(0)).astype(int)+2,m)
        if (hi<=lo).any(): continue
        gx,gy=np.meshgrid(np.arange(lo[0],hi[0])+.5,np.arange(lo[1],hi[1])+.5); a,b,c=t; d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(d)<1e-9: continue
        y=((gx-a[0])*(c[1]-a[1])-(c[0]-a[0])*(gy-a[1]))/d; z=((b[0]-a[0])*(gy-a[1])-(gx-a[0])*(b[1]-a[1]))/d; x=1-y-z; ok=(x>-.6)&(y>-.6)&(z>-.6)&(~on[lo[1]:hi[1],lo[0]:hi[0]]|((x>=0)&(y>=0)&(z>=0))); q=x[...,None]*Vc[Fc[f,0]]+y[...,None]*Vc[Fc[f,1]]+z[...,None]*Vc[Fc[f,2]]; Pm[lo[1]:hi[1],lo[0]:hi[0]][ok]=q[ok]; on[lo[1]:hi[1],lo[0]:hi[0]]|=ok
    Z['pm_']=(Pm,on); return Pm,on
def folds(Z,J,n,amt=1.):
    """soft creases, seams and hems painted where they really are on the body: elbows, armpits, the small of the back, the middle back seam"""
    m=1024; Pm,on=posmap(Z)
    B=J['bones']; JP=Z['J'].astype('f8'); jn=lambda b:JP[B.index(b)]; X,Y,Zz=Pm[...,0],Pm[...,1],Pm[...,2]; nz=J['nz']; wz=J['wz']; cy=jn('spine_02')[1]; o=np.ones((m,m)); g=lambda d,w:np.exp(-(d/w)**2); wob=noise((m,m),18,77)*.004
    arm=np.zeros((m,m),bool)
    for s,sg in(('l',1),('r',-1)):
        a,b,h=jn('upperarm_'+s),jn('lowerarm_'+s),jn('hand_'+s); u=(b-a)/np.linalg.norm(b-a); w=(h-b)/np.linalg.norm(h-b); d=Pm-b; side=(X*sg>0); ta=(Pm-a)@u/np.linalg.norm(b-a); r=np.linalg.norm(Pm-a-((Pm-a)@u)[...,None]*u,axis=-1); isarm=side&(ta>.18)&(r<.13)&(X*sg>abs(a[0])*.98); arm|=isarm; t=d@((u+w)/np.linalg.norm(u+w)); fr=np.clip(-(d[...,1])/.045,-1,1)          # + on the inside of the bend
        for c,k,wd in((-.040,.8,.0100),(-.014,1.,.0085),(.012,.95,.0090),(.040,.7,.0115)): v=t-c-.020*(fr**2)*np.sign(c+.001)+wob; o-=amt*isarm*(.22*k*g(v,wd)*(.35+.65*np.clip(fr,0,1))-.10*k*g(v-wd*1.8,wd)*(.35+.65*np.clip(fr,0,1)))
        pit=a+np.array([-sg*.030,0,-.095]); 
        for front in(-1,1):          # drag lines from the armpit
            for ex,ez_,k in((.055,-.060,1.),(.075,-.125,.8),(.060,-.200,.6)):
                p0=pit+np.array([0,front*.055,0]); p1=p0+np.array([-sg*ex,0,ez_]); e=p1-p0; q=np.clip(((X-p0[0])*e[0]+(Zz-p0[2])*e[2])/(e[0]**2+e[2]**2),0,1); dist=np.hypot(X-p0[0]-q*e[0],Zz-p0[2]-q*e[2]); ps=~arm&((Y-cy)*front>0)&side; o-=amt*ps*(.20*k*g(dist+wob,.0105)*(1-q*.8)-.07*k*g(dist-.014,.008)*(1-q*.8))
        o-=amt*.30*side*g(np.abs(X*sg)-(abs(a[0])-.004)+.10*np.clip(a[2]-Zz,-.05,.10),.0022)*(Zz>a[2]-.085)*(Zz<a[2]+.09)          # armhole seam
    bk=~arm&(Y>cy)&(Zz>wz-.14)
    for c,k in((.085,1.),(.062,.7),(.110,.6)): v=Zz-(wz+c)-.35*np.abs(X)+wob*1.5; o-=amt*bk*(.17*k*g(v,.0090)-.07*k*g(v-.018,.010))*g(X,.10)          # the small of the back
    o-=amt*.42*bk*g(X,.0019)*(Zz<nz-.01); o+=amt*.07*bk*g(np.abs(X)-.0055,.0028)*(Zz<nz-.01)          # the middle back seam
    o-=amt*.16*bk*ss(nz-.045,nz-.005,Zz)*0
    o=np.where(on,o,1.); return np.asarray(Image.fromarray(np.clip(blur(o.astype('f4'),.7),.45,1.25)).resize((n,n),Image.BICUBIC),'f4')
def clothes(name,sp,Z,J,seed):
    R={}; c=sp['col']; d=PACK+'clothes/'+sp['top']+'/'; f={k:next((d+x for x in os.listdir(d) if x.endswith(k+'.png')),None) for k in('diffuse','normal','ao')}; n=2048; D=pic(f['diffuse'],n)[...,:3]; tri=Z['nU']; Fc=Z['nF']; Vc=Z['nV']; cl=Z['nC']
    if D.shape[0]!=n: n=D.shape[0]
    area=np.linalg.norm(np.cross(Vc[Fc[:,1]]-Vc[Fc[:,0]],Vc[Fc[:,2]]-Vc[Fc[:,0]]),axis=1); e1,e2=tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]; ua=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]); pm=n*math.sqrt(np.median(ua[area>0]/area[area>0]))          # dots per metre
    def mask(which):
        im=Image.new('L',(n,n),0); dr=ImageDraw.Draw(im)
        for t in tri[which]: dr.polygon([(float(x*n),float(y*n)) for x,y in t],fill=255)
        return np.asarray(im.filter(ImageFilter.MaxFilter(9)))>0
    topm=mask(cl=='top'); L=s2l(np.maximum(D,.004))@np.array([.3,.59,.11],'f4'); rel=np.ones((n,n),'f4')
    if f['normal']:
        N=pic(f['normal'],n)[...,:2]*2-1; cu=np.zeros((n,n),'f4')
        for r,k in((3,.55),(9,1.6),(22,3.2)): B=blur(N,r); cu+=k*(np.gradient(B[...,0],axis=1)+np.gradient(B[...,1],axis=0))*r
        rel=np.clip(1+.55*np.tanh(cu*1.3),.55,1.5).astype('f4')
    if f['ao']: rel=rel*np.clip(pic(f['ao'],n)[...,0],.35,1)**.8
    yy,xx=np.mgrid[0:n,0:n].astype('f4'); mx,my=xx/pm,yy/pm; grain=noise((n,n),.7,seed+40); big=noise((n//8,n//8),6,seed+41).repeat(8,0).repeat(8,1)
    det=lambda r=26,p=.8,lo=.45,hi=1.5:np.clip((L/np.maximum(blur(L,r),.002))**p,lo,hi)
    def cloth_(col,pat=None,c2=None):
        col=np.array(hx(col)); o=np.repeat((col*1.)[None,None],n,0).repeat(n,1).astype('f4'); sq=lambda v,p,w:((np.mod(v,p)<w)).astype('f4')
        if pat=='tweed': h_=np.mod(my+np.abs(np.mod(mx,.012)-.006)*1.0,.005)/.005; w_=(h_<.5)*.30-.15; o=o*(1+w_+.16*grain)[...,None]*(1+.10*noise((n,n),1.6,seed+42))[...,None]; k=(noise((n,n),.9,seed+43)>2.4); o[k]=np.array([.35,.16,.06]); 
        elif pat=='weave':          # herringbone of two yarns, with the odd thick thread
            q=np.array(hx(c2 or '#cfcfc8')); cw=.016; zz=np.abs(np.mod(mx,cw)-cw/2)*1.15; h_=np.mod(my+zz,.0072)/.0072; a=ss(.30,.50,h_)*ss(.98,.78,h_); slub=noise((n,n),1.6,seed+42); a=np.clip(a*(.55+.22*slub)+.10*np.clip(slub-1.4,0,1),0,1); o=o*(1-a[...,None]*.42)+q*a[...,None]*.42; o=o*(1+.07*grain)[...,None]*(1+.06*noise((n,n),7,seed+44))[...,None]
        elif pat=='cord': o=o*(.74+.42*np.abs(np.sin(mx*math.pi/.0045)))[...,None]*(1+.04*grain)[...,None]
        elif pat=='knit': o=o*(.80+.26*np.abs(np.sin(mx*math.pi/.0052))*(.6+.4*np.abs(np.sin(my*math.pi/.0060+np.floor(mx/.0052)*1.57))))[...,None]*(1+.05*grain)[...,None]
        elif pat in('plaid','check'):
            q=np.array(hx(c2 or '#222222')); p,w=(.075,.034) if pat=='plaid' else (.022,.0032); a=(blur(sq(mx,p,w),1)+blur(sq(my,p,w),1))/2; thin=blur(np.maximum(sq(mx+p*.35,p,.0028),sq(my+p*.35,p,.0028)),1)*(pat=='plaid'); o=o*(1-a[...,None]*.85)+q*a[...,None]*.85; o=o*(1-thin[...,None]*.6)+np.array([.62,.55,.42])*thin[...,None]*.6; o=o*(1+.05*grain)[...,None]
        elif pat=='pin': q=np.array(hx(c2 or '#ffffff')); a=blur(sq(mx,.011,.0018),1)*.75; o=o*(1-a[...,None])+q*a[...,None]
        else: o=o*(1+.030*grain)[...,None]
        return o*(1+.03*big)[...,None]
    kind=c['kind']; o=np.zeros((n,n,3),'f4'); srgb=D; r,g,b=D[...,0],D[...,1],D[...,2]; lum=<email>([.3,.59,.11],'f4'); sat=(D.max(2)-D.min(2))/np.maximum(D.max(2),.02)
    def calm(f):          # the pieces meet at the armhole: their dark painted edges would show there as torn patches
        Pm,on=posmap(Z); d=np.min([np.linalg.norm(Pm-Z['J'][J['bones'].index('upperarm_'+q)],axis=-1) for q in 'lr'],0); q=(ss(.135,.095,d)*on).astype('f4'); q=np.asarray(Image.fromarray((q*255).astype('u1')).filter(ImageFilter.MaxFilter(21)),'f4')/255; q=np.asarray(Image.fromarray(np.clip(blur(q,3),0,1)).resize((n,n),Image.BICUBIC),'f4'); return f*(1-q)+np.clip(1+(f-1)*.25,.98,1.05)*q
    if kind=='suit':
        jk=(lum<.30)&(sat<.35); low=~topm; H=yy/n; W_=xx/n; low=(H<.53)&(W_<.735)&~topm if topm.any() else (H<.53)&(W_<.735); f_=calm(det(30,.60,.70,1.30)*np.clip(rel,.86,1.14)); J_=cloth_(c['jacket'],'tweed' if c.get('tweed') else 'cord' if c.get('cord') else 'weave' if c.get('weave') else None,c.get('weave'))*f_[...,None]; Pn=cloth_(c['pants'])*f_[...,None]; sh=np.array(hx(c['shirt'])); cond=(~jk)&(lum>.35)|(~jk&(b>r+.03)); tp=[(385,362),(430,390),(432,490),(395,560),(335,700),(265,800),(172,912),(155,885),(186,790),(200,690),(240,590),(266,520),(270,435)]; ti=Image.new('L',(n,n),0); ImageDraw.Draw(ti).polygon([((.33+x/900*.17)*n,(1-.01-y/950*.18)*n) for x,y in tp],fill=255); tie=np.asarray(ti)>0; zone=(W_>.345)&(W_<.492)&(H>.815); jk&=~tie
        o=np.where(low[...,None],Pn,J_); lw=np.clip(L/np.percentile(L[~jk&~tie&(lum>.5)],70),.35,1.08) if (~jk&~tie&(lum>.5)).any() else np.ones((n,n)); o=np.where((~jk&~tie)[...,None],sh*lw[...,None],o)
        if c['tie']!='none': tn=np.array(hx(c['tie'])); sd=np.abs(tab(xx/n*0+mx/.020,my/.020,NT))*0; st=blur((np.mod((mx+my*.9)/.0125,1)<.16).astype('f4'),1); t_=tn*(1+.05*grain)[...,None]*np.clip(.62+.5*blur(rel,4),.6,1.2)[...,None]; t_=t_*(1-.55*st[...,None])+np.array(hx('#cbbd9a'))*.55*st[...,None]; o=np.where(tie[...,None],t_,o)
        else: mid=np.abs((W_-.33)/.17*900-(395-(((1-H)-.01)/.18*950-370)*.40))<4; bt=(np.mod(((1-H)-.01)/.18*950,95)<11)&(np.abs((W_-.33)/.17*900-(395-(((1-H)-.01)/.18*950-370)*.40))<9); o=np.where(tie[...,None],sh*(.90+.02*grain)[...,None]*np.where(mid,.84,1.)[...,None]*np.where(bt,.80,1.)[...,None],o)
    elif kind=='shirt': f_=det(30,.85,.42,1.45)*np.sqrt(rel) if not c.get('knit') else np.clip(rel,.75,1.15); o=np.where(topm[...,None],cloth_(c['top'],'knit' if c.get('knit') else None)*f_[...,None],cloth_(c['bottom'])*(det(60,.8,.4,1.5))[...,None])
    elif kind=='tee': f_=rel; o=np.where(topm[...,None],cloth_(c['top'],'knit' if c.get('knit') else None)*f_[...,None],cloth_(c['bottom'])*det(60,.8,.4,1.5)[...,None])
    elif kind=='stripe': o=np.where(topm[...,None],cloth_(c['top'],c.get('pattern'),c.get('c2'))*rel[...,None],cloth_(c['bottom'])*det(60,.8,.4,1.5)[...,None])
    elif kind=='coat': red=blur((r-g).astype('f4'),7)>.055; o=np.where(topm[...,None],np.where(red[...,None],cloth_(c['shirt'])*rel[...,None],cloth_(c['top'])*(det(30,.8,.5,1.4)*np.sqrt(rel))[...,None]),cloth_(c['bottom'])*det(60,.8,.4,1.5)[...,None])
    elif kind=='bib': blue=blur((b-r).astype('f4'),5)>.12; o=np.where(blue[...,None],cloth_(c['bib'])*det(60,.9,.4,1.6)[...,None],np.where((lum>.62)[...,None],cloth_(c['shirt'],'pin','#a8432f')*rel[...,None],np.array([.30,.28,.25])*np.clip(L*3,.2,1.5)[...,None]))
    if c.get('folds'): o=o*folds(Z,J,n,c['folds'])[...,None]
    R['cloth']=np.dstack([l2s(np.clip(o,0,1)),np.ones((n,n),'f4')]); 
    if 'over' in sp: q=sp['over']; R['over']=np.dstack([l2s(np.clip(cloth_(q['col'],'knit' if q.get('knit') else None)*(blur(rel,5)**.8)[...,None],0,1)),np.ones((n,n),'f4')])
    d=PACK+'clothes/'+sp['shoe']+'/'; a=pic(d+next(x for x in os.listdir(d) if x.endswith('diffuse.png')),1024)[...,:3]; q=s2l(a); l=<email>([.3,.6,.1]); s_=(a.max(2)-a.min(2))/np.maximum(a.max(2),.02); sock=(l>.22)&(s_<.30)
    if sp.get('shoecol'): lea=~sock; q=np.where(lea[...,None],np.array(hx(sp['shoecol']))*np.clip((l/np.median(l[lea&(l>.004)]))**.7,.3,2.4)[...,None],q)
    if sp['shoe'] in('shoes01','shoes03','shoes04'): q=np.where(sock[...,None],np.array(hx('#2b2c30'))*(l/.5)[...,None],q)
    R['shoe']=np.dstack([l2s(np.clip(q,0,1)),np.ones(l.shape,'f4')]); return R
# =====================================================================================================================================================================
def sheet_(Z,J,S,N):
    """every panel of every picture, cut out and laid where step 1 decided"""
    U,O,src,own,F=Z['U'],Z['O'],Z['src'],Z['own'],Z['F']; A=np.zeros((N,N,4),'f4'); A[...,:3]=.5; W=np.zeros((N,N),bool); po=own[F[:,0]]; seen={}
    for i,c in enumerate(J['pal']): s=max(1,round(8*N/1024)); y0=N-math.ceil(15*N/1024); A[y0:,int(i*8*N/1024):int((i+1)*8*N/1024)+1]=[*l2s(np.array(c)),1]; W[y0:]=True
    for p in np.unique(po):
        m=np.where(po==p)[0]; nm=J['srcs'][src[m[0]]]
        if nm=='flat': continue
        if nm in('crop','beard'): seen[nm]=seen.get(nm,-1)+1; nm+=str(min(1,seen[nm]))
        im=S[nm]; u,o=U[m],O[m]; key=np.round(u.reshape(-1,2)*8192).astype(np.int64); _,ix=np.unique(key,axis=0,return_inverse=True); ix=ix.reshape(-1,3); lab=np.arange(ix.max()+1)
        while True:          # joined-up triangles make one panel
            t=lab[ix].min(1); new=lab.copy(); [np.minimum.at(new,ix[:,k],t) for k in range(3)]; new=new[new]
            if (new==lab).all(): break
            lab=new
        g=lab[ix[:,0]]
        for q in np.unique(g):
            k=g==q; a,b=o[k].reshape(-1,2),u[k].reshape(-1,2); ra,rb=np.ptp(a,0),np.ptp(b,0); i=int(rb.argmax()); s=rb[i]/max(ra[i],1e-9) if rb[i]>1e-6 and ra[i]>1e-6 else 1.; t=(b-a*s).mean(0); h=im.shape[0]; f=h/(N*s)          # f: picture dots per sheet dot
            lo=np.floor(b.min(0)*N).astype(int)-4; hi=np.ceil(b.max(0)*N).astype(int)+5; lo=np.maximum(lo,0); hi=np.minimum(hi,N); w_,h_=hi-lo
            if w_<=0 or h_<=0: continue
            x0,y0=(lo/N-t)/s*h; x1,y1=(hi/N-t)/s*h; px,py=[(int(math.floor(min(p0,p1)))-2,int(math.ceil(max(p0,p1)))+2) for p0,p1 in((x0,x1),(y0,y1))]; ex=np.clip(np.arange(px[0],px[1]),0,h-1); wy=np.clip(np.arange(py[0],py[1]),0,h-1); cut=im[np.ix_(wy,ex)]; bx=(x0-px[0],y0-py[0],x1-px[0],y1-py[0]); al=cut[...,3:]; pre=np.concatenate([cut[...,:3],al],2); got=np.dstack([np.asarray(Image.fromarray(pre[...,c]).resize((w_,h_),Image.LANCZOS if f>1.3 else Image.BICUBIC,box=bx)) for c in range(4)])
            mk=Image.new('L',(w_*2,h_*2),0); dr=ImageDraw.Draw(mk); [dr.polygon([((x*N-lo[0])*2,(y*N-lo[1])*2) for x,y in t_],fill=255) for t_ in u[k]]; core=np.asarray(mk.resize((w_,h_),Image.BOX))>8; wide=np.asarray(mk.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(5)).resize((w_,h_),Image.BOX))>8; sl=(slice(lo[1],hi[1]),slice(lo[0],hi[0])); use=core|(wide&~W[sl]); A[sl][use]=got[use]; W[sl]|=core
    return np.clip(A,0,1)
def softer(name,sp,Z,J,V,F,Wt,Nn,mat,ao):
    """small repairs before packing (y is up here): sleeves bend over a longer stretch, trouser ends run level, no dark smudges round buttons or under the hair's edge"""
    B=J['bones']; cl=mat==5; JP=Z['J']; JP=np.stack([JP[:,0],JP[:,2],-JP[:,1]],-1); JP=JP-0; dy=V[:,1].min()*0; ao=ao.copy()
    up=np.stack([Z['V'][:,0],Z['V'][:,2],-Z['V'][:,1]],-1)          # the body before it was set on the floor: same place as the bones in Z
    for s_ in 'lr':
        a,b,c=[B.index(x+'_'+s_) for x in('upperarm','lowerarm','hand')]; ax_=JP[c]-JP[a]; ax_=ax_/np.linalg.norm(ax_); t=(up-JP[b])@ax_; k=cl&(Wt[:,a]+Wt[:,b]>.6)&(np.abs(t)<.13); tot=Wt[k,a]+Wt[k,b]; s=ss(-.075,.075,t[k]); Wt[k,b]=tot*s; Wt[k,a]=tot*(1-s)
        f_=[B.index(x+'_'+s_) for x in('calf','foot')]; fc=F[cl[F[:,0]]]; key=np.round(V*20000).astype(int); _,w=np.unique(key,axis=0,return_inverse=True); w=w.reshape(-1); g=w[fc]; e=np.sort(np.r_[g[:,[0,1]],g[:,[1,2]],g[:,[2,0]]],1); u_,n_=np.unique(e,axis=0,return_counts=True); rim=np.unique(u_[n_==1]); m=np.isin(w,rim)&cl&(V[:,1]<.17)&(Wt[:,f_].sum(1)>.5)
        if m.sum()>=8:
            p=V[m]; c0=p.mean(0); th=np.arctan2(p[:,2]-c0[2],p[:,0]-c0[0]); r=np.hypot(p[:,2]-c0[2],p[:,0]-c0[0]); Q=np.stack([np.ones(len(th)),np.cos(th),np.sin(th)],1); Q2=np.c_[Q,np.cos(2*th),np.sin(2*th)]; y=<email>(Q,p[:,1],rcond=None)[0]; r2=<email>(Q2,r,rcond=None)[0]; big_=np.abs(y-p[:,1]).max()
            if big_<.03: V[m,1]=y; V[m,0]=c0[0]+np.cos(th)*r2; V[m,2]=c0[2]+np.sin(th)*r2
    mid=sum(Wt[:,B.index(x)] for x in('pelvis','spine_01','spine_02','spine_03'))
    if sp['col']['kind']=='suit': k=cl&(mid>.6)&(Nn[:,2]>.25); ao[k]=np.maximum(ao[k],.80+.2*ao[k])
    if 'map_sd' in Z:          # skin beside the hairline carries painted hair already: hardly any shade on top
        o=Z['O'].reshape(-1,2); cr=J['crop']; n=2048; ok=Z['map_ok']; x=((o[:,0]*n-cr[0])/2).astype(int); y=((o[:,1]*n-cr[1])/2).astype(int); vi=F.reshape(-1); g=(mat[vi]==0)&(x>=0)&(y>=0)&(x<ok.shape[1])&(y<ok.shape[0]); g[g]&=ok[y[g],x[g]]&(Z['map_ears'][y[g],x[g]]<.3); s=np.full(len(V),-1.); np.maximum.at(s,vi[g],Z['map_sd'][y[g],x[g]]); k=(s>-.022)&(mat==0); ao[k]=np.maximum(ao[k],.90*ss(-.022,-.008,s[k]))
        if 'map_cw' in Z: s=np.zeros(len(V)); np.maximum.at(s,vi[g],Z['map_cw'][y[g],x[g]]); k=mat==0; ao[k]=np.maximum(ao[k],.86*ss(.0,.22,s[k])*(1-.5*ss(.45,.9,s[k])))
    own=Z['own']; src=Z['src']; po=own[F[:,0]]; main=[p for p in np.unique(own) if J['srcs'][src[np.argmax(po==p)]]=='cloth']; over=[p for p in np.unique(own) if J['srcs'][src[np.argmax(po==p)]]=='over']
    if main:
        q=np.nonzero(own==main[0])[0]
        for p in np.unique(own):          # shoulder straps move with the shirt under them and lie a little higher, so the shirt never shows through
            k=np.nonzero(own==p)[0]
            if len(k) in(15,35) and mat[k[0]]==5 and 'police' in ''.join(sp.get('gear') or [])+('police' if sp['col'].get('uniform') else '') and J['srcs'][src[np.argmax(po==p)]]=='flat':
                f=F[po==main[0]]; f=f[np.linalg.norm(V[f].mean(1)-V[k].mean(0),axis=1)<.16]; g=np.array([[a,b,1-a-b] for a in np.linspace(0,1,9) for b in np.linspace(0,1,9) if a+b<=1.001]); S_=np.einsum('gk,fkc->fgc',g,V[f]).reshape(-1,3); fn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]); fn/=np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-9); up_=np.repeat(fn[:,1]>.2 if len(k)==15 else fn[:,0]*np.sign(V[k][:,0].mean())>.1,len(g)); lay=.0038 if len(k)==15 else .0034+.0036*sum(1 for z in range(p-2,p) if (own==z).sum()==35 and np.sign(V[own==z][:,0].mean())==np.sign(V[k][:,0].mean())); d=((V[k][:,None]-S_[None])**2).sum(2)+np.where(up_,0,1.)[None]; j=d.argmin(1); fi,gi=j//len(g),j%len(g); Wt[k]=np.einsum('nk,nkb->nb',g[gi],Wt[f[fi]]); nn_=Nn[f[fi]].mean(1); nn_/=np.linalg.norm(nn_,axis=1,keepdims=True); V[k]=S_[j]+nn_*lay
        if over and over[-1]+1<=own.max() and (own==over[-1]+1).sum()>100 and mat[own==over[-1]+1].max()==5: over=over+[over[-1]+1]          # the band round the neck counts as wool
        if over:          # shirt that would come through the wool goes under it
            f=F[np.isin(po,over)]; g=np.array([[a,b,1-a-b] for a in np.linspace(0,1,6) for b in np.linspace(0,1,6) if a+b<=1.001]); S_=np.einsum('gk,fkc->fgc',g,V[f]).reshape(-1,3); fn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]); fn/=np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-9); N_=np.repeat(fn,len(g),0); key=np.round(V*20000).astype(int); _,wl=np.unique(key,axis=0,return_inverse=True); wl=wl.reshape(-1); e=np.sort(np.r_[wl[f][:,[0,1]],wl[f][:,[1,2]],wl[f][:,[2,0]]],1); u_,c_=np.unique(e,axis=0,return_counts=True); rim=np.isin(wl,np.unique(u_[c_==1])); R_=V[np.isin(own,over)&rim]
            tv=q[V[q][:,1]>V[f].reshape(-1,3)[:,1].min()+.03]; n0=0
            for i in tv:
                d=((S_-V[i])**2).sum(1); j=int(d.argmin()); n_=N_[j]; h=(V[i]-S_[j])@n_
                if d[j]<.03**2 and h>-.006 and np.sqrt(((R_-S_[j])**2).sum(1).min())>.003: V[i]=S_[j]-n_*.007; n0+=1
    if main and over and 'tie' in (sp.get('gear') or []): k=(own==main[0])&(np.abs(V[:,0])>.08)&(up[:,1]>J['nz']-.075); V[k,1]-=.026*ss(J['nz']-.075,J['nz']-.035,up[k,1])          # what is left of the old shirt beside the new collar
    if main and over and 'tie' in (sp.get('gear') or []):
        for p in np.unique(own):
            k=np.nonzero(own==p)[0]
            if len(k)==70 and mat[k[0]]==5:          # the shirt front ends under the collar, all round it, and under the wool at the sides
                cl_=np.isin(own,[q_ for q_ in np.unique(own) if (own==q_).sum()==108]); cp=V[cl_]; c0=np.array([0,(cp[:,2].min()+cp[:,2].max())/2]); ca=np.arctan2(cp[:,0],cp[:,2]-c0[1]); cr_=np.hypot(cp[:,0],cp[:,2]-c0[1]); row=np.arange(70)//7; cx_=(np.arange(70)%7-3)/3; hi=ss(J['nz']-.17,J['nz']-.09,up[k,1]); V[k,0]*=1-hi*(1-.072/.076); V[k,2]-=hi*.006*np.abs(cx_)
                for i_ in np.nonzero(row<2)[0]: a_=cx_[i_]*(1.42 if row[i_]==0 else 1.26); d_=np.abs(ca-a_); n_=d_<.30; lo_=cp[n_][:,1].min(); b_=n_&(cp[:,1]<lo_+.006); r_=cr_[b_].mean()*(.90 if row[i_]==0 else .965); V[k[i_]]=[r_*np.sin(a_),lo_+(.014 if row[i_]==0 else -.005),c0[1]+r_*np.cos(a_)]
                sk=np.nonzero((mat==0)&(V[:,1]<cp[:,1].min()+.020)&(V[:,1]>J['nz']-.20)&(np.abs(V[:,0])<.13))[0]; f_=1-.26*ss(cp[:,1].min()+.020,cp[:,1].min()+.004,V[sk,1]); V[sk,0]*=f_; V[sk,2]=c0[1]+(V[sk,2]-c0[1])*f_          # the throat below the collar stays behind the shirt
            if len(k)==42 and mat[k[0]]==5: V[k,2]+=.0035
    if 'skirt' in (sp.get('gear') or []) and main:          # thighs stay inside the skirt when she sits
        hem=V[own==main[0]][:,1].min(); B_=J['bones']; Jp=Z['J'].astype('f8'); Jp=np.stack([Jp[:,0],Jp[:,2],-Jp[:,1]],-1)
        for s_ in 'lr':
            a_,b_=Jp[B_.index('thigh_'+s_)],Jp[B_.index('calf_'+s_)]; u_=b_-a_; k=np.nonzero((mat==0)&(V[:,1]>hem)&(V[:,1]<J['wz']+.02)&((V[:,0]>0)==(a_[0]>0))&(Wt[:,[B_.index('thigh_'+s_),B_.index('calf_'+s_),B_.index('pelvis')]].sum(1)>.5))[0]; t_=np.clip((V[k]-a_)@u_/(u_@u_),0,1)[:,None]; c_=a_+t_*u_; V[k]=c_+(V[k]-c_)*(1-.34*ss(hem+.004,hem+.055,V[k,1]))[:,None]
    if main:          # the armpit is a dark fold when the arm goes forward or up, never a bright spot
        JQ=Z['J'].astype('f8'); JQ=np.stack([JQ[:,0],JQ[:,2],-JQ[:,1]],-1)
        for s_ in 'lr': a_=JQ[J['bones'].index('upperarm_'+s_)]; p_=a_+np.array([-.012*np.sign(a_[0]),-.092,-.012]); k=np.isin(own,main+over); d_=np.linalg.norm((V-p_)*np.array([1,1,.62]),axis=1); ao[k]*=(1-.72*ss(.066,.022,d_[k]))
    C=np.array(J['C']); vz=Z['V']; back=np.degrees(np.arctan2(np.abs(vz[:,0]-C[0]),-(vz[:,1]-C[1]))); k=(mat==0)&(back>95)&(np.abs(vz[:,0]-C[0])<.09)&(vz[:,2]>J['ez']-2.2*J['H'])&(vz[:,2]<J['ez']-.2*J['H']); ao[k]=np.maximum(ao[k],.62)          # the nape under the hair: shade, not a dark red patch
    return ao
def pack(name,sp,Z,J,N):
    V,F,U,Wt,M,Nn,mat,own,ao,JP=[Z[k].astype('f8') if Z[k].dtype.kind=='f' else Z[k].astype(int) for k in('V','F','U','W','M','N','mat','own','ao','J')]; hard=Z['hard']; ax=lambda a:np.stack([a[...,0],a[...,2],-a[...,1]],-1); V,Nn,M,JP=ax(V),ax(Nn),ax(M),ax(JP); fl=V[(Wt[:,[J['bones'].index('foot_l'),J['bones'].index('foot_r')]].sum(1)>.5)][:,1].min()
    V[:,1]-=fl; JP[:,1]-=fl; EY=ax(np.array(J['eyes'])); EY[:,1]-=fl; fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); fn/=np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-12); cn=Nn[F]; hd=hard[own[F[:,0]]]; cn[hd]=fn[hd][:,None]
    ao=softer(name,sp,Z,J,V,F,Wt,Nn,mat,ao)
    # what the browser needs to put feet on floors and hands on tables
    sys.path.insert(0,HERE+'/../../the-mall/build'); import light; ms=light.measure(dict(P=JP,pos=V,w=Wt))
    mo=np.abs(M).max((0,2))>2.5e-4; uq=np.round(U.reshape(-1,2)*4095).astype(int); nq=np.round(cn.reshape(-1,3)*100).astype(int)*hd.repeat(3)[:,None]; vi=F.reshape(-1); key=np.c_[~mo[vi],vi,uq,nq]; K_,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1,3); nm=int((K_[:,0]==0).sum()); vv=vi[ix]; uu=uq[ix]; nn=cn.reshape(-1,3)[ix]
    # triangles in an order that walks over the surface, points in the order they are first needed (moving ones first)
    T=inv; adj={}; 
    for t,(a,b,c) in enumerate(T.tolist()): adj.setdefault(a,[]).append(t); adj.setdefault(b,[]).append(t); adj.setdefault(c,[]).append(t)
    used=np.zeros(len(T),bool); order=[]; st=[]; Tl=T.tolist(); nxt=0
    while len(order)<len(T):
        while nxt<len(T) and used[nxt]: nxt+=1
        if nxt>=len(T): break
        used[nxt]=True; q=[nxt]; h=0
        while h<len(q):
            t=q[h]; h+=1; order.append(t)
            for v in Tl[t]:
                for s in adj[v]:
                    if not used[s]: used[s]=True; q.append(s)
    T=T[order]; fl_=T.reshape(-1); _,first=np.unique(fl_,return_index=True); seq=fl_[np.sort(first)]; seq=np.r_[seq[seq<nm],seq[seq>=nm]]; mp=np.empty(len(seq),int); mp[seq]=np.arange(len(seq)); T=mp[T]; r=np.array([np.roll(t,-int(np.argmin(t))) for t in T]); vv,uu,nn=vv[seq],uu[seq],nn[seq]; n=len(vv); P=V[vv]; lo=P.min(0); sc=float((P.max(0)-lo).max())/32767; q=np.round((P-lo)/sc).astype(int)
    B=bytearray(); H={}
    def put(nm_,a,bits=8,delta=True):
        a=np.asarray(a).astype(np.int64); a=a.reshape(len(a),-1); 
        if delta: d=np.diff(a,axis=0,prepend=0); a=np.where(d>=0,d*2,-d*2-1)
        H[nm_]=[len(B),a.shape[1],bits]; a=a.T
        B.extend((a&255).astype('u1').tobytes()); 
        if bits==16: B.extend((a>>8).astype('u1').tobytes())
    put('p',q,16); s=np.abs(nn).sum(1,keepdims=True); oc=nn/s; oc=np.where(oc[:,2:]<0,(1-np.abs(oc[:,[1,0]]))*np.where(oc[:,:2]>=0,1,-1),oc[:,:2]); put('n',np.round(oc*127),16); put('u',uu,16); put('a',np.c_[mat[vv],np.round(ao[vv]*31)])
    w=Wt[vv]; o=np.argsort(-w,1)[:,:4]; ww=np.take_along_axis(w,o,1); ww/=ww.sum(1,keepdims=True); wq=(np.round(ww*51)*5).astype(int); wq[:,0]+=255-wq.sum(1); o=np.where(wq>0,o,0); put('j',o); put('w',wq[:,1:]); i_=r.reshape(-1); hi=np.maximum.accumulate(np.r_[0,i_[:-1]]); hi[0]=-1; e=hi+1-i_; put('i',np.where(e>=0,e*2,-e*2-1),16,False)
    md=M[:,vv[:nm]]; ms_=[]; bl=[]
    for k in range(len(md)): x=float(np.abs(md[k]).max()); ms_.append(round(max(x,1e-6),6)); bl.append(np.round(md[k]/max(x,1e-6)*127).astype(int))
    put('m',np.concatenate(bl,1),16)
    h=dict(v=1,id=name,name=sp['name'],n=n,t=len(r),nm=nm,lo=[round(float(x),5) for x in lo],sc=sc,ms=ms_,morph=J['morph'],bones=J['bones'],P=[[round(float(x),5) for x in p] for p in JP],eyes=[[round(float(x),5) for x in p] for p in EY],s=H,**ms); body=bytes(B)
    def done(pic):          # the body remembers how many bytes its picture has, so the page can tell a wrong pair
        h['pic']=pic; hj=json.dumps(h,separators=(',',':')).encode(); return gzip.compress(struct.pack('<I',len(hj))+hj+body,9,mtime=0)
    z=done(123456); return done,dict(id=name,name=sp['name'],tall=ms['tall'],points=n,tris=len(r),moving=nm,shape_kb=round(len(z)/1024,1))
def make(name,N=None):
    t0=time.time(); sp=CAST[name]; Z=dict(np.load(OUT+name+'.npz',allow_pickle=False)); J=json.load(open(OUT+name+'.json')); big=sp.get('big',True); N=N or sp.get('sheet') or (1024 if big else 768); S=paint(name,sp,Z,J); A=sheet_(Z,J,S,N)[::-1]; im=Image.fromarray((A*255+.5).astype('u1')); im.save(OUT+name+'_sheet.png'); tmp=DST+name+'.new.webp'; cap=(420 if big else 230); done,r=pack(name,sp,Z,J,N); q=90
    while True:
        im.save(tmp,quality=q,alpha_quality=60,method=6,exact=True); kb=os.path.getsize(tmp)/1024
        if kb+r['shape_kb']<=cap-4 or q<50: break
        q-=4
    z=done(os.path.getsize(tmp)); g_=DST+name+'.glb.new'; open(g_,'wb').write(z); os.replace(g_,DST+name+'.glb'); os.replace(tmp,DST+name+'.webp'); r.update(picture_kb=round(kb,1),sheet=N,q=q); lp=DST+'list.json'; L=json.load(open(lp)) if os.path.exists(lp) else []; L=[x for x in L if x['id']!=name]+[r]; ids=list(CAST); L.sort(key=lambda x:ids.index(x['id'])); json.dump(L,open(lp,'w'),indent=0); print(name,r,'%.0fs'%(time.time()-t0))
    if not big: import thumbs; thumbs.one(name)          # the portrait comes from the same build
if __name__=='__main__':
    import traceback
    for n in sys.argv[1].split(','):
        try: make(n)
        except Exception: print('NOT PAINTED',n); traceback.print_exc()
