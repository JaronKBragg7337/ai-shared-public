# a plain tee under an open collar, fitted to the figure: it starts snug round the neck, spreads out like shoulders do, and stops just inside the shirt (12/23). Numbers only, no Blender needed.
import json,struct,math; import numpy as np
LLP='C:/Users/lilli/Projects/heartbeat-observatory/games/last-light/assets/props/people.glb'
TY={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1',5122:'<i2',5120:'i1'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def parts(node):
    """the figure's triangles by paint name; x right, y up, z towards the front, middle of the depth at 0"""
    b=open(LLP,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; d=json.loads(b[20:20+L]); o=28+L; R={}
    def acc(i):
        a=d['accessors'][i]; v=d['bufferViews'][a['bufferView']]; t=np.dtype(TY[a['componentType']]); n=NC[a['type']]; p=o+v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride') or t.itemsize*n
        q=np.lib.stride_tricks.as_strided(np.frombuffer(b,np.uint8,count=st*(a['count']-1)+t.itemsize*n,offset=p),(a['count'],t.itemsize*n),(st,1)).copy().view(t).reshape(-1,n).astype(float); return q/np.iinfo(t).max if a.get('normalized') else q
    q=next(q for q in d['nodes'] if q['name']==node); z=[]
    for p in d['meshes'][q['mesh']]['primitives']: X=acc(p['attributes']['POSITION'])*[-1,1,-1]; z.append(X[:,2]); R[d['materials'][p['material']]['name']]=X[acc(p['indices']).astype(int).ravel()].reshape(-1,3,3)
    z=np.concatenate(z); c=(z.min()+z.max())/2
    for k in R: R[k][...,2]-=c
    return R
def cut(P,y):
    a=P[:,:,1]-y; S=np.full((len(P),3,3),np.nan)
    for n,(i,j) in enumerate(((0,1),(1,2),(2,0))): m=a[:,i]*a[:,j]<0; t=a[m,i]/(a[m,i]-a[m,j]); S[m,n]=P[m,i]+(P[m,j]-P[m,i])*t[:,None]
    ok=(~np.isnan(S[:,:,0])).sum(1)==2; return np.array([s[~np.isnan(s[:,0])] for s in S[ok]]).reshape(-1,2,3)
def rays(P,y,cx,cz,A,far):
    """how far from the neck's middle the surface is in each direction; far = the last hit, else the first"""
    E=cut(P,y)-np.array([cx,y,cz]); out=np.full(len(A),np.nan)
    for n,a in enumerate(A):
        s,c=math.sin(a),math.cos(a); u=E[:,:,0]*c-E[:,:,2]*s; w=E[:,:,0]*s+E[:,:,2]*c; m=u[:,0]*u[:,1]<=0; q=u[m]; r=w[m][:,0]+(w[m][:,1]-w[m][:,0])*q[:,0]/(q[:,0]-q[:,1]+1e-12); r=r[(r>.012)&(r<.17)]
        if len(r): out[n]=r.max() if far else r.min()
    return out
def fill(r):
    ok=~np.isnan(r); n=len(r); i=np.arange(n)
    return r if ok.all() else np.interp(i,np.r_[i[ok]-n,i[ok],i[ok]+n],np.tile(r[ok],3)) if ok.any() else r
def rot(P,t,o): c,s=math.cos(math.radians(t)),math.sin(math.radians(t)); Q=P-o; return np.stack([Q[...,0],Q[...,1]*c-Q[...,2]*s,Q[...,1]*s+Q[...,2]*c],-1)+o
def tee(node,yf,yb,bot,cx,cz,tilt=0,slope=.85,n=44,m=12,off=.0028,skin='fixed',cloth='tint',only=False,neck_r=.066,R=None):
    """yf, yb = height of the neckline in front and behind; bot = where it ends inside the shirt. Gives rows of points from the neck down"""
    R=R or parts(node); o=np.array([cx,yf,cz]); S,C=(rot(R[k],-tilt,o) for k in (skin,cloth)); A=np.arange(n)/n*math.tau; top=yf+(yb-yf)*(1-np.cos(A))/2; sm=lambda r,k=1:r if k==0 else sm((np.roll(r,1)+2*r+np.roll(r,-1))/4,k-1)
    def at(P,H,far): return np.array([rays(P,h,cx,cz,A[i:i+1],far)[0] for i,h in enumerate(H)])
    rs=at(S,top,True); rs=np.where(rs>neck_r*1.45,np.nan,rs); rs=sm(fill(rs),2) if (~np.isnan(rs)).any() else np.full(n,neck_r); rows=[]; prev=rs+off
    rows.append((rs-.006,top+.0005)); rows.append((rs+off*.6,top+.0016)); rows.append((rs+off,top-.0006))
    for k in range(1,m+1):
        y=top-(top-bot)*(k/m)**1.25; rc=np.nanmin(np.stack([at(C,y+q,False) for q in (-.010,0,.010)]+[np.full(n,9.)]),0); rc[rc>8]=np.nan; gap=np.isnan(rc); f=fill(rc) if (~gap).any() else np.full(n,.17); f=np.min([np.roll(f,q) for q in (-2,-1,0,1,2)],0); r=rs+off+slope*(top-y); r=np.minimum(r,f-.0045); r=np.minimum(sm(r,2),f-.0045); sk=at(S,y,True); r0=fill(at(C,y,False)) if (~gap).any() else f; r=np.where(~np.isnan(sk)&(sk<.12)&(np.cos(A)>-.35),np.maximum(r,np.minimum(sk+.0022,r0-.0012)),r)
        r=np.where(gap&only,np.fmin(rs-.012,r),r); r=np.maximum(r,.02); rows.append((r,y))
    for k in range(len(rows)-2,2,-1):      # no ledge under the chin: come in at a slope
        r,y=rows[k]; r1,y1=rows[k+1]; lim=r1+1.2*(y-y1); sk=at(S,y,True); rows[k]=(np.where(np.isnan(sk),np.minimum(r,lim),r),y)
    V=np.array([np.stack([cx+np.sin(A)*r,y,cz+np.cos(A)*r],-1) for r,y in rows]); return rot(V,tilt,o)
def tris(V):
    a,b=V[:-1],V[1:]; r=lambda q:np.roll(q,-1,1); return np.concatenate([np.stack([a,b,r(b)],2).reshape(-1,3,3),np.stack([a,r(b),r(a)],2).reshape(-1,3,3)])
def inside(P,cx,cz,lo,reach=.17,off=.0006):
    """which cloth triangles near the neck need an inside, and that inside: the same triangles turned round, a hair further in"""
    c=P.mean(1); N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12; m=(c[:,1]>lo)&(np.hypot(c[:,0]-cx,c[:,2]-cz)<reach); return m,(P-N[:,None]*off)[m][:,::-1]
