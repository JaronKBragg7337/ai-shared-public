# finds holes: draws a finished item from many sides without the graphics card and marks where the first thing you meet is the back of a face
#   python holes.py [ids...]  -> prints the worst ones, looks/holes_<n>.jpg shows them in red
import sys,glob,os,math,numpy as np; from PIL import Image,ImageDraw; from glbtri import tris
ids=sys.argv[1:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob('../site/mall/get/*.glb'))]; R=420; out=[]
VW=[(a,e) for e in(12,42) for a in range(0,360,45)]
def view(T,az,el):
    a,e=math.radians(az),math.radians(el); f=np.array([-math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e)]); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f); c=(T.reshape(-1,3).max(0)+T.reshape(-1,3).min(0))/2; Q=T-c; X=Q@r; Y=Q@u; Z=Q@f; s=(R-10)/max(np.ptp(X),np.ptp(Y)); X=X*s+R/2; Y=R/2-Y*s; N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); back=(N@f)>0; zb=np.full((R,R),1e9); bk=np.zeros((R,R),bool); lum=np.zeros((R,R)); nn=N/(np.linalg.norm(N,axis=1)[:,None]+1e-20); lm=.35+.6*np.abs(<email>([.3,-.5,.8]))
    d=(X[:,1]-X[:,0])*(Y[:,2]-Y[:,0])-(X[:,2]-X[:,0])*(Y[:,1]-Y[:,0]); x0=np.clip(np.floor(X.min(1)).astype(int),0,R-1); x1=np.clip(np.ceil(X.max(1)).astype(int),0,R-1); y0=np.clip(np.floor(Y.min(1)).astype(int),0,R-1); y1=np.clip(np.ceil(Y.max(1)).astype(int),0,R-1)
    for i in np.flatnonzero(np.abs(d)>1e-3):
        gx=np.arange(x0[i],x1[i]+1)+.0; gy=(np.arange(y0[i],y1[i]+1)+.0)[:,None]; w1=((gx-X[i,0])*(Y[i,2]-Y[i,0])-(X[i,2]-X[i,0])*(gy-Y[i,0]))/d[i]; w2=((X[i,1]-X[i,0])*(gy-Y[i,0])-(gx-X[i,0])*(Y[i,1]-Y[i,0]))/d[i]; m=(w1>=-1e-6)&(w2>=-1e-6)&(w1+w2<=1+1e-6)
        if not m.any(): continue
        z=Z[i,0]+w1*(Z[i,1]-Z[i,0])+w2*(Z[i,2]-Z[i,0]); S=np.s_[y0[i]:y1[i]+1,x0[i]:x1[i]+1]; k=m&(z<zb[S]-1e-6); zb[S]=np.where(k,z,zb[S]); bk[S]=np.where(k,back[i],bk[S]); lum[S]=np.where(k,lm[i],lum[S])
    seen=zb<1e8; g=(lum*200).astype(np.uint8); im=np.stack([g,g,g],2); im[~seen]=(28,28,30); im[bk&seen]=(255,40,30); return im,(bk&seen).sum(),seen.sum()
for n in ids:
    T=tris('../site/mall/get/%s.glb'%n); V=[view(T,a,e) for a,e in VW]; fr=[b/max(s,1) for _,b,s in V]; k=int(np.argmax(fr)); out.append((max(fr),n,VW[k],V[k][0],sum(q[1] for q in V)/sum(q[2] for q in V))); print('%-26s worst %.2f%% at %s  average %.2f%%'%(n,100*max(fr),VW[k],100*out[-1][4]),flush=True)
out.sort(key=lambda q:-q[0]); out=[q for q in out if q[0]>.0015]
for p in range(0,len(out),20):
    S=Image.new('RGB',(5*(R+6),4*(R+24)),(12,12,12)); d=ImageDraw.Draw(S)
    for i,(w,n,v,im,_) in enumerate(out[p:p+20]): x,y=i%5*(R+6),i//5*(R+24); S.paste(Image.fromarray(im),(x,y)); d.text((x+4,y+R+4),'%s %s %.1f%%'%(n,v,w*100),fill=(255,255,255))
    S.save('../looks/holes_%d.jpg'%(p//20+1),quality=88)
