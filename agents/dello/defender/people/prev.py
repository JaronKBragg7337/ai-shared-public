# A quick look without the graphics card: draws bodies from out/*.npz + out/*_sheet.png with a plain sun and sky.   python prev.py out.png ids views cols [face]    views: full,face,side,back,close,mouth
import sys,json,numpy as np; from PIL import Image; HERE=__file__.replace('\\','/').rsplit('/',1)[0]+'/'
def lin(a): return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
def aces(c): c=c*.6; a=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14); return np.where(np.clip(a,0,1)<=.0031308,np.clip(a,0,1)*12.92,1.055*np.clip(a,1e-6,1)**(1/2.4)-.055)
VW=dict(full=(0,.0,3.6,None),half=(0,.0,1.9,.42),face=(0,.02,1.0,.13),side=(1.1,.02,1.0,.13),back=(2.6,.05,1.2,.16),close=(.25,.02,.50,.12),mouth=(0,0,.24,.17))
def tex(id): a=np.asarray(Image.open(HERE+'out/'+id+'_sheet.png').convert('RGBA'),'f4')/255; return np.dstack([lin(a[...,:3]),a[...,3]])
def draw(id,view,W=400,H=520,face={}):
    Z=np.load(HERE+'out/'+id+'.npz'); J=json.load(open(HERE+'out/'+id+'.json')); V=Z['V'].copy()
    for k,w in face.items(): V+=Z['M'][J['morph'].index(k)]*w
    yaw,pit,d,dz=VW[view]; ax=lambda a:np.stack([a[...,0],a[...,2],-a[...,1]],-1); return mesh(ax(V),Z['F'],Z['U'],Z['mat'],Z['ao'],tex(id),yaw,pit,d,np.array([0,J['top']/2+.02 if dz is None else J['top']-dz,0 if dz is None else .02]),W,H,face.get('open',0),nv=Z['V'].shape[0])
def mesh(P,F,U,mt,ao,T,yaw,pit,d,t,W=400,H=520,open_=0,nv=None,boxes=(),bg=(.91,.885,.83)):
    # soft light needs points that share a place to share a slope
    key=np.unique(np.round(P*2e4).astype(np.int64),axis=0,return_inverse=True)[1].reshape(-1); f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); N=np.zeros((key.max()+1,3)); [np.add.at(N,key[F[:,i]],f) for i in range(3)]; N=N[key]; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); ao=ao.copy(); ao[mt==2]=.45+.4*min(1,open_); ao[mt==3]=.3; ao[mt==1]=.8
    col=None
    if boxes:          # chairs, tables, floor: plain painted blocks
        n0=T.shape[0]; q=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; Ps,Fs,Ns=[P],[F],[N]; Us=[U]; ms=[mt]; aa=[ao]
        for (x0,y0,z0,x1,y1,z1) in boxes:
            c=np.array([[x,y,z] for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]); o=sum(map(len,Ps))
            for fa in q: v=c[list(fa)]; n=np.cross(v[1]-v[0],v[2]-v[0]); n=n/np.linalg.norm(n); n=n if n@(v.mean(0)-c.mean(0))>0 else -n; o=sum(map(len,Ps)); Ps.append(v); Ns.append(np.tile(n,(4,1))); Fs.append(np.array([[o,o+1,o+2],[o,o+2,o+3]])); Us.append(np.full((4,2),-1.)); ms.append(np.full(4,9)); aa.append(np.full(4,.9))
        P,F,N,mt,ao=np.concatenate(Ps),np.concatenate(Fs),np.concatenate(Ns),np.concatenate(ms),np.concatenate(aa); U=np.concatenate([x if x.ndim==2 else x for x in Us])
    fw=np.array([np.sin(yaw)*np.cos(pit),np.sin(pit),np.cos(yaw)*np.cos(pit)]); eye=t+fw*d; r=np.cross([0,1,0],fw); r/=np.linalg.norm(r); u=np.cross(fw,r); q=P-eye; x,y,z=q@r,q@u,-(q@fw); fo=H/2/np.tan(np.radians(19)); zz_=np.maximum(z,1e-3); sx=W/2+x/zz_*fo; sy=H/2-y/zz_*fo; img=np.tile(lin(np.array(bg)),(H,W,1)); zb=np.full((H,W),1e9); L=np.array([-.55,.75,.62]); L=L/np.linalg.norm(L); n_=T.shape[0]
    nl=np.clip(N@L,0,1); hem=.5+.5*N[:,1]; A=ao[:,None]; Lt=(nl[:,None]*np.array([1,.86,.68])*2.4*(.45+.55*A)+(hem[:,None]*np.array([1,.905,.75])+(1-hem[:,None])*np.array([.35,.21,.107]))*2.0*A)*.95/np.pi*1.05
    X=np.stack([sx,sy],-1)[F]; lo=np.maximum(np.floor(X.min(1)).astype(int),0); hi=np.minimum(np.ceil(X.max(1)).astype(int)+1,[W,H]); ok=((hi-lo)>0).all(1)&(z[F]>.05).all(1)
    for i in np.where(ok)[0]:
        a,b,c=X[i]; x0,y0=lo[i]; x1,y1=hi[i]; D=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(D)<1e-6: continue
        gx=np.arange(x0,x1)+.5; gy=(np.arange(y0,y1)+.5)[:,None]; w1=((gx-a[0])*(c[1]-a[1])-(c[0]-a[0])*(gy-a[1]))/D; w2=((b[0]-a[0])*(gy-a[1])-(gx-a[0])*(b[1]-a[1]))/D; w0=1-w1-w2; m=(w0>=-1e-4)&(w1>=-1e-4)&(w2>=-1e-4)
        if not m.any(): continue
        fz=z[F[i]]; iz=w0/fz[0]+w1/fz[1]+w2/fz[2]; zz=1/iz; m&=zz<zb[y0:y1,x0:x1]
        if not m.any(): continue
        wx=np.stack([w0/fz[0],w1/fz[1],w2/fz[2]],-1)[m]*zz[m][:,None]; ui=U[i] if U.ndim==3 else U[F[i]]
        if mt[F[i,0]]==9: tx=np.tile([.40,.19,.055,1.],(len(wx),1)); k=np.ones(len(wx),bool)
        else: uv=wx@ui; tx=T[np.clip(((1-uv[:,1])*n_).astype(int),0,n_-1),np.clip((uv[:,0]*n_).astype(int),0,n_-1)]; k=tx[:,3]>.42
        if not k.any(): continue
        yy,xx=np.where(m); yy,xx=yy[k]+y0,xx[k]+x0; zb[yy,xx]=zz[m][k]; img[yy,xx]=tx[k,:3]*(wx[k]@Lt[F[i]])*np.pi*.62
    return aces(img*1.12)
def posed(bin_,views,out,cols,W=360,H=480):
    """views: one (yaw,pit,dist,(x,y,z),boxes) for each body in the file"""
    J=json.load(open(bin_+'.json')); raw=open(bin_,'rb').read(); big=[]
    for h,(yaw,pit,d,t,bx) in zip(J,views):
        g=lambda k,ty,c,w:np.frombuffer(raw,ty,c*w,h[k]).reshape(c,w); P=g('p','f4',h['n'],3).astype(float); U=g('u','f4',h['n'],2).copy(); U[:,1]=1-U[:,1]; a=g('a','u1',h['n'],2); big.append(mesh(P,g('i','u4',h['t'],3).astype(int),U,a[:,0].astype(int),a[:,1]/248.,tex(h['id']),yaw,pit,d,np.array(t,float),W,H,h['open'],boxes=bx))
    R=-(-len(big)//cols); S=np.zeros((R*H,cols*W,3)); 
    for k,b in enumerate(big): S[k//cols*H:k//cols*H+H,k%cols*W:k%cols*W+W]=b
    Image.fromarray((S*255).astype('u1')).save(out)
if __name__=='__main__':
    out,ids,views,cols=sys.argv[1:5]; fc=json.loads(sys.argv[5]) if len(sys.argv)>5 else [{}]; big=[draw(i,v,face=f) for i in ids.split(',') for v in views.split(',') for f in fc]; C=int(cols); R=-(-len(big)//C); S=np.zeros((R*520,C*400,3)); 
    for k,b in enumerate(big): S[k//C*520:k//C*520+520,k%C*400:k%C*400+400]=b
    Image.fromarray((S*255).astype('u1')).save(out)
