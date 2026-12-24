# Better faces: eyebrows lifted off the eyes, softer mouths, a hairline instead of bare scalp poking through, warmer (less red) dark skin, and no skin painted under clothes.
# Always starts from the saved originals, so it can be run again and again.   python faces.py [names]
import numpy as np,sys,os,shutil,struct,json; from pglb import *; from facekit import bones,parts; from hidden_skin import covered,skinlike,inner; from put_png import get,put; from PIL import Image
def nearest(S,X,k=10):
    D=np.empty(len(X),np.float32); Q=np.empty((len(X),k),int); S=S.astype(np.float32); s2=(S*S).sum(1)
    for a in range(0,len(X),1500): x=X[a:a+1500].astype(np.float32); d=(x*x).sum(1)[:,None]+s2-2*x@S.T; q=np.argpartition(d,k,1)[:,:k]; Q[a:a+1500]=q; D[a:a+1500]=np.sqrt(np.maximum(np.take_along_axis(d,q,1).min(1),0))
    return D,Q
R='../../the-road/site/road/assets/people/'; M='../site/mall/assets/people/'; G='../site/mall/get/person-'; K='../before_1222pm/people/'; DARK={'grader':2,'joiner':1,'sawyer':1,'clerk':1,'elder':1}
def keep(a,b): os.path.exists(b) or shutil.copy(a,b); return b
def write(src,dst,Pn):
    """put moved points back into a file, in whatever number format it uses"""
    b=bytearray(open(src,'rb').read()); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); a=j['accessors'][j['meshes'][0]['primitives'][0]['attributes']['POSITION']]; v=j['bufferViews'][a['bufferView']]; t=CT[a['componentType']]; w=3*np.dtype(t).itemsize; o=28+n+v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride') or w; Q=Pn if t==np.float32 else np.clip(np.round(Pn),0,np.iinfo(t).max); Q=Q.astype(t)
    for i in range(len(Q)): b[o+i*st:o+i*st+w]=Q[i].tobytes()
    open(dst,'wb').write(b)
def face(P,U,I,B):
    """where things are on this head"""
    C=parts(P,I); H=B[I[:,0]]=='head'; F=dict(C=C); ids=[c for c in np.unique(C[H])]; n={c:(C==c).sum() for c in ids}; box={c:(P[I[C==c]].reshape(-1,3).min(0),P[I[C==c]].reshape(-1,3).max(0)) for c in ids}; F['skin']=max(ids,key=lambda c:n[c]*((box[c][0][1]<1.2)+.2)) if any(box[c][0][1]<1.2 for c in ids) else max(ids,key=lambda c:n[c]); return F,ids,n,box
def ray(P,I,x,y):
    """how far forward the skin is at this spot on the face"""
    A,B_,C=P[I[:,0]],P[I[:,1]],P[I[:,2]]; d=(B_[:,1]-C[:,1])*(A[:,0]-C[:,0])+(C[:,0]-B_[:,0])*(A[:,1]-C[:,1]); ok=np.abs(d)>1e-12; d=np.where(ok,d,1); u=((B_[:,1]-C[:,1])*(x-C[:,0])+(C[:,0]-B_[:,0])*(y-C[:,1]))/d; v=((C[:,1]-A[:,1])*(x-C[:,0])+(A[:,0]-C[:,0])*(y-C[:,1]))/d; w=1-u-v; m=ok&(u>=-.01)&(v>=-.01)&(w>=-.01); z=u*A[:,2]+v*B_[:,2]+w*C[:,2]; return z[m].max() if m.any() else None
def shape(P,U,N,I,B):
    F,ids,n,box=face(P,U,I,B); Q=P.copy(); eyes=[c for c in ids if n[c]==48 and .02<box[c][1][0]-box[c][0][0]<.04]; assert len(eyes)==2,(len(eyes)); ey=np.mean([(box[c][0][1]+box[c][1][1])/2 for c in eyes]); ez=np.mean([box[c][1][2] for c in eyes]); ex=np.mean([abs(box[c][0][0]+box[c][1][0])/2 for c in eyes]); cx=np.mean([(box[c][0][0]+box[c][1][0])/2 for c in eyes])
    brows=[c for c in ids if c not in eyes and c!=F['skin'] and 20<=n[c]<=60 and ey-.002<box[c][0][1]<ey+.02 and box[c][1][1]-box[c][0][1]<.022 and .03<box[c][1][0]-box[c][0][0]<.062 and box[c][1][2]>ez-.005 and (box[c][0][0]-cx)*(box[c][1][0]-cx)>0]; sk=I[F['C']==F['skin']]; head=sk[np.isin(B[sk[:,0]],('head',))]; moved=0
    for c in brows:
        v=np.unique(I[F['C']==c]); p=P[v]; lift=max(0,.0215-(p[:,1].mean()-ey)); t=np.clip((np.abs(p[:,0]-cx)-.010)/.045,0,1); mid=p[:,1].mean(); k1=np.polyfit(t,p[:,1]-mid,1); flat=(p[:,1]-mid)-np.polyval(k1,t); y=mid+flat*1.0+lift+.0030*np.sin(np.pi*np.clip(t*.85+.10,0,1))-.0016-.0022*t
        for i,a in enumerate(v):
            z0=ray(P,head,p[i,0],p[i,1]); z1=ray(P,head,p[i,0],y[i]); front=.0034
            Q[a]=(p[i,0],y[i],(z1+front) if z1 is not None else p[i,2]); moved=lift
    # corners of the mouth: a few millimetres up, and the cheeks go with them
    v=np.unique(head); p=P[v]; my=ey-.0675
    for s in(-1,1): r2=((p[:,0]-cx-s*.0255)/.013)**2+((p[:,1]-my)/.011)**2; k=np.exp(-r2)*(p[:,2]>ez-.03); Q[v,1]+=.0034*k; Q[v,0]+=s*.0012*k
    F.update(ey=ey,ez=ez,ex=ex,cx=cx,eyes=eyes,brows=brows,lift=moved); return Q,F
def paint(im,P,U,N,I,B,F,dark):
    n=im.shape[0]; T,W=raster(P,U,I,n); o=im.astype(np.float32).copy(); C=F['C']; has=T>=0; tt=np.maximum(T,0); skin=has&(C[tt]==F['skin']); hb=B[I[:,0]]=='head'
    c=o[skin]; u=np.median(c[c.sum(1)>60],axis=0); g=np.array([1,max(1,u[0]/u[1]/1.50),max(1,u[0]/u[2]/2.05)]); lum=(u*g*(.30,.59,.11)).sum(); g=g*(np.clip(74/lum,1,1.35) if lum<74 else 1)      # ACES and warm lamps push skin toward red: bring it back
    if dark==2: g=np.array([1.12,1.42,1.62])
    if g.max()>1.02: o[skin]=np.clip(c*g,0,255)
    # arms and legs are often separate pieces: bring each one to the same skin as the face
    want=u*g; lim=[]
    for q in np.unique(C[~hb]):
        if q==F['skin']: continue
        km=has&(C[tt]==q); d=o[km]; d=d[d.sum(1)>40]
        if g.max()<1.02 or np.isin(B[I[C==q]],('foot_l','foot_r','ball_l','ball_r')).mean()>.3: continue
        if len(d)<600 or not np.isin(B[I[C==q]],('hand_l','hand_r','lowerarm_l','lowerarm_r','upperarm_l','upperarm_r','thigh_l','thigh_r','calf_l','calf_r','foot_l','foot_r')).mean()>.5: continue
        v=np.median(d,axis=0); near=np.abs(v/v.sum()-u/u.sum()).max()<.075 and v[0]>v[1]*1.25 and v[1]>v[2]*1.02 and v.sum()<u.sum()*1.6 and v.sum()>u.sum()*.5
        lim.append((int(q),int((C==q).sum()),v.astype(int).tolist(),bool(near)))
        if near: o[km]=np.clip(o[km]*(want/v)*.97,0,255)
    paint.log=(want.astype(int).tolist(),lim)
    ids=np.unique(C[hb]); hair=[c for c in ids if c!=F['skin'] and c not in F['eyes'] and c not in F['brows'] and not ((C==c).sum()==24 and abs(P[I[C==c]].reshape(-1,3)[:,1].mean()-F['ey'])<.02)]; hs=np.isin(C,hair)&hb; k=has&hs[tt]
    hot=skin&hb[tt]&((W[...,1]>F['ey']+.030)|(W[...,2]<F['ez']-.065))
    if k.sum()>200:
        ks=np.argwhere(k); ks=ks[::max(1,len(ks)//9000)]; S=W[ks[:,0],ks[:,1]]; kc=im[ks[:,0],ks[:,1]].astype(np.float32); h=np.argwhere(hot); d,q=nearest(S,W[h[:,0],h[:,1]]); col=np.median(kc[q],axis=1)*.8; a=np.clip((.013-d)/.008,0,1)[:,None]; a=a*a*(3-2*a); o[h[:,0],h[:,1]]=o[h[:,0],h[:,1]]*(1-a)+col*a
    SK,c=skinlike(im,T,len(I)); SK&=C==F['skin']; H=inner(covered(P,N,I,SK),SK,P,I)&~hb; m=has&H[tt]; o[m]=(44,40,38); return np.clip(o,0,255).astype(np.uint8),int(m.sum()),[round(float(x),2) for x in g]
def brow_alpha(z,U,I,F):
    """eyebrows made of single hairs vanish a few steps away: make them one soft solid shape"""
    if z.mode!='RGBA': return z
    a=np.asarray(z).copy(); n=a.shape[0]; m=np.zeros((n,n),bool); T,_=raster(np.zeros((U.shape[0],3),np.float32),U,I[np.isin(F['C'],F['brows'])],n); m=T>=0; al=a[...,3].astype(int); g=al.copy()
    for dy in(-1,0,1):
        for dx in(-2,-1,0,1,2): g=np.maximum(g,np.roll(np.roll(al,dy,0),dx,1))
    k=m&(g>70); dark=np.median(a[m&(al>150)][:,:3],axis=0) if (m&(al>150)).any() else (30,22,18); a[k,:3]=dark; a[m,3]=np.where(g[m]>70,255,0); return Image.fromarray(a,'RGBA')
VEST={'operator':(.166,.853,1.365),'sawyer':(.184,.889,1.385)}      # armhole, hem, back of the neck (metres)
def vest_cut(z,P,U,I,F,B,n):
    """the vests were cut along the triangles, so their edges were ragged: trim them with smooth curves and sew on a dark edge"""
    if n not in VEST or z.mode!='RGBA': return z
    C=F['C']; q=[c for c in np.unique(C) if (C==c).sum()==700 and np.isin(B[I[C==c]],('spine_01','spine_02','spine_03')).mean()>.4]; assert len(q)==1,q
    P=(P-P.min(0))*(1.69/(P[:,1].max()-P[:,1].min())); ax,hem,back=VEST[n]; a=np.asarray(z).copy(); T,W=raster(P,U,I[C==q[0]],a.shape[0]); m=T>=0; X=P[I[C==q[0]]].reshape(-1,3); x=np.abs(W[...,0]-(X[:,0].min()+X[:,0].max())/2); y=W[...,1]; front=W[...,2]>np.median(X[:,2])
    arm=np.where(y>1.12,ax-x,9); low=y-hem; v=(x-.085*np.sqrt(np.clip((y-1.095)/.28,0,None)))*.93; v=np.where(front,np.where(y>1.085,v,9),(back+.05*(x/.085)**2)-y); d=np.minimum(np.minimum(arm,low),v)
    a[m&(d<0),3]=0; k=m&(d>-.03)&(d<.011); a[k,:3]=(a[k,:3]*.12+np.array([44,46,50])*.88).astype(np.uint8); return Image.fromarray(a,'RGBA')
def fit(P,X):
    """the other files hold the same points in other units: find the straight line between them"""
    k=[np.polyfit(P[:,a],X[:,a],1) for a in range(3)]; e=max(np.abs(np.polyval(k[a],P[:,a])-X[:,a]).max()/abs(k[a][0]) for a in range(3)); return k,e
if __name__=='__main__':
    names=sys.argv[1:] or ['buyer','clerk','elder','feller','grader','guest','joiner','maker','operator','sawyer','seller','shopper','trucker']
    for n in names:
        g0=keep(R+n+'.glb',K+'road_'+n+'.glb'); j,P,U,N,I=load(g0); B=np.array(bones(g0,j)); Q,F=shape(P,U,N,I,B); write(g0,R+n+'.glb',Q); r=[]
        for tag,f in(('mall',M+n+'.glb'),('get',G+n+'.glb')):
            s=keep(f,K+tag+'_'+n+'.glb'); X=load(s)[1]
            lo,hi=X.min(0),X.max(0); k=(hi-lo)/(P.max(0)-P.min(0)); Y=(X-lo)/k+P.min(0); mv=np.nonzero(np.abs(Q-P).max(1)>1e-6)[0]; near=np.nonzero((Y[:,1]>F['ey']-.12)&(Y[:,2]>F['ez']-.07))[0]; d,q=nearest(P,Y[near],1); e=d.max(); r.append('%s %.2f mm'%(tag,e*1000)); D=np.zeros_like(X); D[near]=(Q-P)[q[:,0]]*k; write(s,f,X+D) if e<.0012 else r.append('NOT WRITTEN')
        for tag,d in(('mall',M),('road',R)): im=np.asarray(Image.open(K+tag+'_'+n+'.clothes.webp').convert('RGB')); o,a,b=paint(im,P,U,N,I,B,F,DARK.get(n,0)); al=Image.open(K+tag+'_'+n+('.webp' if n=='joiner' else '.clothes.webp')); z=Image.fromarray(o); al.mode=='RGBA' and z.putalpha(al.getchannel('A')); z=vest_cut(brow_alpha(z,U,I,F),P,U,I,F,B,n); z.save(d+n+'.webp',quality=91,method=6,exact=True)
        o,a,b=paint(np.asarray(get(K+'get_'+n+'.glb').convert('RGB')),P,U,N,I,B,F,DARK.get(n,0)); z=Image.fromarray(o); al=get(K+('person-joiner.glb' if n=='joiner' else 'get_'+n+'.glb'),True).getchannel('A'); al.getextrema()[0]<255 and z.putalpha(al); z=vest_cut(brow_alpha(z,U,I,F),P,U,I,F,B,n); put(G+n+'.glb',z); print(n,'limbs',paint.log); print(n,'skin',b,z.mode,'brows',len(F['brows']),'lifted %.1f mm'%(F['lift']*1000),'cloth dots',a,'|',*r,os.path.getsize(M+n+'.webp')//1024,'KB',flush=True)
