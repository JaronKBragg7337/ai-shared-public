# finds pieces whose picture is stretched one way (the "streaky" look). CPU only. python build/stretch.py [folder of .glb]   -> worst first: how many times longer than wide a texel is, over most of the surface
import glob,json,os,struct,sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); T={5126:('<f4',4),5123:('<u2',2),5125:('<u4',4),5121:('u1',1),5122:('<i2',2),5120:('i1',1)}; N={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def one(f):
    b=open(f,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; d=json.loads(b[20:20+L]); o=28+L; S=[];W=[];D=[]
    def acc(i):
        a=d['accessors'][i]; v=d['bufferViews'][a['bufferView']]; t,z=T[a['componentType']]; n=N[a['type']]; p=o+v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride') or z*n
        r=np.frombuffer(b,np.uint8,count=st*(a['count']-1)+z*n,offset=p); r=np.lib.stride_tricks.as_strided(r,(a['count'],z*n),(st,1)).copy().view(t).reshape(-1,n).astype('f8')
        return r/{5123:65535,5121:255,5122:32767,5120:127}.get(a['componentType'],1) if a.get('normalized') else r
    for m in d.get('meshes',[]):
        for p in m['primitives']:
            if p.get('mode',4)!=4 or 'TEXCOORD_0' not in p['attributes'] or 'POSITION' not in p['attributes'] or p.get('extensions',{}).get('KHR_draco_mesh_compression'): continue
            mat=d.get('materials',[{}])[p.get('material',0)] if d.get('materials') else {}
            t=mat.get('pbrMetallicRoughness',{}).get('baseColorTexture')
            if not t: continue
            X=acc(p['attributes']['POSITION']); U=acc(p['attributes']['TEXCOORD_0']); I=acc(p['indices']).astype(int).ravel() if 'indices' in p else np.arange(len(X)); I=I[:len(I)//3*3].reshape(-1,3)
            a,e=X[I[:,1]]-X[I[:,0]],X[I[:,2]]-X[I[:,0]]; l=np.linalg.norm(a,axis=1)+1e-12; x=a/l[:,None]; ex=(e*x).sum(1); ey=np.linalg.norm(e-ex[:,None]*x,axis=1); A=l*ey/2; ok=A>1e-9
            u,v=U[I[:,1]]-U[I[:,0]],U[I[:,2]]-U[I[:,0]]; 
            with np.errstate(all='ignore'):
                J=np.stack([np.stack([u[:,0]/l,(v[:,0]-u[:,0]*ex/l)/ey],1),np.stack([u[:,1]/l,(v[:,1]-u[:,1]*ex/l)/ey],1)],1)
            ok&=np.isfinite(J).all((1,2)); s=np.linalg.svd(J[ok],compute_uv=False); S.append(s[:,0]/np.maximum(s[:,1],1e-9)); W.append(A[ok])
            vals,vecs=np.linalg.eigh(J[ok]@J[ok].transpose(0,2,1)); D.append(np.abs(vecs[:,1,1]))      # 1 = long way is up and down in the picture, for everything alike = the whole picture is squashed
    if not S: return None
    S,W,D=map(np.concatenate,(S,W,D)); k=np.argsort(S); c=np.cumsum(W[k])/W.sum(); return os.path.basename(f)[:-4],round(float(S[k][np.searchsorted(c,.5)]),2),round(float(S[k][min(len(k)-1,np.searchsorted(c,.8))]),2),round(float((D*W).sum()/W.sum()),2)
if __name__=='__main__':
    F=sorted(glob.glob((sys.argv[1] if len(sys.argv)>1 else H+'/../site/mall/get')+'/*.glb'))
    with ProcessPoolExecutor(4) as x: R=[r for r in x.map(one,F,chunksize=16) if r]
    R.sort(key=lambda r:-r[1]); json.dump(R,open(H+'/stretch.json','w')); print('with a picture',len(R),'| over 1.5:',sum(r[1]>1.5 for r in R),'| over 2:',sum(r[1]>2 for r in R),'| over 3:',sum(r[1]>3 for r in R)); [print(*r) for r in R[:70]]
