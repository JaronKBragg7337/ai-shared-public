# read a person model: positions, uv, triangles, and rasterise the clothing picture back to places on the body
import json,struct,numpy as np
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def load(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t=CT[a['componentType']]; c=NC[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride') or c*np.dtype(t).itemsize
        r=np.frombuffer(B,np.uint8,count=st*(a['count']-1)+c*np.dtype(t).itemsize,offset=o); q=np.lib.stride_tricks.as_strided(r,(a['count'],c*np.dtype(t).itemsize),(st,1)).copy().view(t).astype(np.float32)
        if a.get('normalized'): q/=np.iinfo(t).max
        return q
    p=j['meshes'][0]['primitives'][0]; P=acc(p['attributes']['POSITION']); U=acc(p['attributes']['TEXCOORD_0']); N=acc(p['attributes']['NORMAL'])[:,:3]; I=acc(p['indices']).astype(int).reshape(-1,3)
    return j,P,U,N,I
def raster(P,U,I,n):
    """for every dot of the picture: which triangle it belongs to, and where that is on the body"""
    T=-np.ones((n,n),int); W=np.zeros((n,n,3),np.float32)
    for t,(a,b,c) in enumerate(I):
        q=U[[a,b,c]]*n-.5; lo=np.floor(q.min(0)).astype(int)-1; hi=np.ceil(q.max(0)).astype(int)+2; lo=np.maximum(lo,0); hi=np.minimum(hi,n)
        if (hi<=lo).any(): continue
        X,Y=np.meshgrid(np.arange(lo[0],hi[0]),np.arange(lo[1],hi[1])); d=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
        if abs(d)<1e-9: continue
        u=((q[1,1]-q[2,1])*(X-q[2,0])+(q[2,0]-q[1,0])*(Y-q[2,1]))/d; v=((q[2,1]-q[0,1])*(X-q[2,0])+(q[0,0]-q[2,0])*(Y-q[2,1]))/d; w=1-u-v; e=-.75/max(1,np.sqrt(abs(d))); m=(u>=e)&(v>=e)&(w>=e)
        ys,xs=Y[m],X[m]; old=T[ys,xs]>=0; ins=(u[m]>=0)&(v[m]>=0)&(w[m]>=0); k=ins|~old; ys,xs=ys[k],xs[k]; T[ys,xs]=t; W[ys,xs]=u[m][k][:,None]*P[a]+v[m][k][:,None]*P[b]+w[m][k][:,None]*P[c]
    return T,W
