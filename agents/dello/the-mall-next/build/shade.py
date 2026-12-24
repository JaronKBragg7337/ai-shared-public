# finds pieces with scrambled shading: big flat triangles whose stored light directions lean away from the surface, or directions with no length. CPU only. python build/shade.py [folder]
import glob,json,os,struct,sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); T={5126:('<f4',4),5123:('<u2',2),5125:('<u4',4),5121:('u1',1),5122:('<i2',2),5120:('i1',1)}; N={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def one(f):
    b=open(f,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; d=json.loads(b[20:20+L]); o=28+L; tot=lean=0; nil=0; big=0
    def acc(i):
        a=d['accessors'][i]; v=d['bufferViews'][a['bufferView']]; t,z=T[a['componentType']]; n=N[a['type']]; p=o+v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride') or z*n
        return np.lib.stride_tricks.as_strided(np.frombuffer(b,np.uint8,count=st*(a['count']-1)+z*n,offset=p),(a['count'],z*n),(st,1)).copy().view(t).reshape(-1,n).astype('f8')
    for m in d.get('meshes',[]):
        for p in m['primitives']:
            if 'NORMAL' not in p['attributes'] or p.get('mode',4)!=4 or 'KHR_draco_mesh_compression' in p.get('extensions',{}): continue
            X=acc(p['attributes']['POSITION']); M=acc(p['attributes']['NORMAL']); I=acc(p['indices']).astype(int).ravel() if 'indices' in p else np.arange(len(X)); I=I[:len(I)//3*3].reshape(-1,3)
            l=np.linalg.norm(M,axis=1); nil+=int((~np.isfinite(l)|(l<.5)).sum()); D=np.linalg.norm(X.max(0)-X.min(0))
            c=np.cross(X[I[:,1]]-X[I[:,0]],X[I[:,2]]-X[I[:,0]]); A=np.linalg.norm(c,axis=1)/2; u=c/(2*A[:,None]+1e-20); n=np.nan_to_num(M)/(l[:,None]+1e-12); n=np.nan_to_num(n)
            # what the direction should be: every face around the same point that turns less than 45 degrees from this one, big faces counting more
            _,W=np.unique(np.round(X/D*4000).astype(int),axis=0,return_inverse=True); W=W.ravel(); C=W[I].ravel(); F=np.repeat(np.arange(len(I)),3); k=np.argsort(C,kind='stable'); C,F=C[k],F[k]; st=np.r_[0,np.flatnonzero(np.diff(C))+1]; cnt=np.diff(np.r_[st,len(C)]); G=np.zeros((len(C),3))
            for m_ in range(int(min(cnt.max(),24))):      # the m-th neighbour round every point
                j=np.repeat(st,cnt)+m_; ok=m_<np.repeat(cnt,cnt); j=np.where(ok,j,0); fj=F[j]; w=(ok&((u[fj]*u[F]).sum(1)>.7))*A[fj]; G+=u[fj]*w[:,None]
            G/=np.linalg.norm(G,axis=1,keepdims=True)+1e-20; S=np.empty_like(G); S[k]=G; S=S.reshape(-1,3,3); dv=(n[I]*S).sum(2).min(1); g=A>(.04*D)**2/2; tot+=A.sum(); fl=(S*u[:,None]).sum(2).min(1)>.998; lean+=A[g&fl&((n[I]*u[:,None]).sum(2).min(1)<.94)].sum()
    return os.path.basename(f)[:-4],round(float(lean/tot),3) if tot else 0,nil
if __name__=='__main__':
    F=sorted(glob.glob((sys.argv[1] if len(sys.argv)>1 else H+'/../site/mall/get')+'/*.glb'))
    with ProcessPoolExecutor(4) as x: R=list(x.map(one,F,chunksize=16))
    R.sort(key=lambda r:-r[1]); print('leaning'); [print(*r) for r in R[:60] if r[1]>.01]; print('no length'); [print(*r) for r in sorted(R,key=lambda r:-r[2])[:40] if r[2]]
