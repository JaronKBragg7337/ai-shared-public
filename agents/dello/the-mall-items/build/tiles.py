# floor and wall pictures made here with numbers: terrazzo, marble, tiles, carpet, snow. All repeat cleanly.
import numpy as np; from PIL import Image; O='../site/mall/assets/tex/'; N=1024; rs=np.random.RandomState(7)
def noise(n,sc,oct=5,seed=0):
    r=np.random.RandomState(seed); out=np.zeros((n,n)); a=1; f=sc
    for _ in range(oct):
        g=r.rand(f,f); x=np.arange(n)/n*f; i=x.astype(int); t=x-i; t=t*t*(3-2*t); A=g[np.ix_(i%f,i%f)]; B=g[np.ix_(i%f,(i+1)%f)]; C=g[np.ix_((i+1)%f,i%f)]; D=g[np.ix_((i+1)%f,(i+1)%f)]; out+=a*((A*(1-t)[None]+B*t[None])*(1-t)[:,None]+(C*(1-t)[None]+D*t[None])*t[:,None]); a*=.5; f*=2
    return (out-out.min())/(out.max()-out.min())
def save(a,n,q=82): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(O+n+'.webp',quality=q,method=6)
# terrazzo: stone chips set in cream cement, ground flat
Y,X=np.mgrid[0:N,0:N].astype(np.float32); d1=np.full((N,N),1e9); d2=d1.copy(); idx=np.zeros((N,N),int); M=2600; P=rs.rand(M,2)*N; W=rs.rand(M)**2.2*13+1.5; an=rs.rand(M)*3.14; el=rs.rand(M)*.8+1
base=np.stack([np.full((N,N),c) for c in(.80,.755,.67)],2)+(noise(N,64,3,1)[...,None]-.5)*.05; pal=np.array([(.93,.90,.84),(.55,.50,.43),(.30,.33,.30),(.72,.56,.40),(.86,.80,.70),(.44,.36,.29),(.62,.63,.58),(.20,.24,.22)]); pr=[.24,.16,.10,.12,.18,.08,.08,.04]; col=pal[rs.choice(8,M,p=pr)]*(rs.rand(M,1)*.18+.9); occ=np.zeros((N,N),bool)
for i in np.argsort(-W):
    r=int(W[i]*2.2)+2; cx,cy=P[i]; xs=np.arange(int(cx)-r,int(cx)+r+1); ys=np.arange(int(cy)-r,int(cy)+r+1); gx,gy=np.meshgrid(xs-cx,ys-cy); k=rs.randint(4,8); m=np.ones_like(gx,bool); c,s=np.cos(an[i]),np.sin(an[i]); u,v=(gx*c+gy*s)/el[i],(-gx*s+gy*c)*el[i]
    for j in range(k): a=(j+rs.rand()*.6)/k*6.283; m&=(u*np.cos(a)+v*np.sin(a))<W[i]*(.62+.38*rs.rand())
    iy,ix=np.ix_(ys%N,xs%N); o=occ[iy,ix]
    if (o&m).sum()>m.sum()*.12: continue
    m&=~o; occ[iy,ix]|=m; t=base[iy,ix]; t[m]=col[i]; base[iy,ix]=t
save(base,'terrazzo',84)
n1=noise(N,3,6,2); n2=noise(N,4,6,3); v=np.abs(np.sin((X/N*2+Y/N*1)*3.14159*2+(n1-.5)*9)); v2=np.abs(np.sin((X/N*1-Y/N*3)*3.14159*2+(n2-.5)*12)); ve=np.exp(-v*16)*.55*n2+np.exp(-v2*26)*.35*n1; m=np.stack([.90-ve*.42,.885-ve*.42,.86-ve*.38],2)-(n2[...,None]-.5)*.07; save(m,'marble')
g=8; T=N//g; tx,ty=X%T,Y%T; e=np.minimum(np.minimum(tx,T-1-tx),np.minimum(ty,T-1-ty)); r=np.random.RandomState(4).rand(g,g)[(Y//T).astype(int),(X//T).astype(int)]; b=np.clip((e-2)/3,0,1)[...,None]; t=np.stack([.86+r*.05,.83+r*.05,.76+r*.05],2)*(1+(noise(N,32,3,6)[...,None]-.5)*.05)*b+np.array([.52,.48,.42])*(1-b); save(t,'tiles')
c=.78+rs.rand(N,N)*.22; c=(c+np.roll(c,1,0)+np.roll(c,1,1))/3; c=c*(1+.08*np.sin(X/N*6.283*64)); save(np.repeat((c*(.9+.2*noise(N,16,3,8)))[...,None],3,2),'carpet',70)
s=noise(N,5,7,9); save(np.stack([.86+s*.10,.88+s*.10,.92+s*.08],2),'snow',74)
import os; print({f:os.path.getsize(O+f+'.webp')//1024 for f in('terrazzo','marble','tiles','carpet','snow')})
