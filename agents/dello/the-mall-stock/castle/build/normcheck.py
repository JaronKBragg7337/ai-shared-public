# python normcheck.py files.glb...  : how far the stored shading directions lean away from the flat faces they belong to (a big flat board that leans shows grey, glassy patches)
import json,struct,sys,os,numpy as np
def rd(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[20+n+8:]
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); t={5126:np.float32,5123:np.uint16,5125:np.uint32,5121:np.uint8}[a['componentType']]; c={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']]; return np.frombuffer(B,t,a['count']*c,o).reshape(-1,c)
    return [(acc(p['attributes']['POSITION']),acc(p['attributes']['NORMAL']),acc(p['indices']).reshape(-1,3).astype(int)) for m in j['meshes'] for p in m['primitives']]
def lean(f):
    W=0;S=0;bad=[]
    for P,N,I in rd(f):
        q=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]); L=np.linalg.norm(q,axis=1); ok=L>1e-12; I=I[ok]; g=q[ok]/L[ok][:,None]; a=L[ok]/2; d=np.degrees(np.arccos(np.clip((N[I]*g[:,None]).sum(2),-1,1))).max(1); W+=a.sum(); S+=a[d>25].sum(); k=np.argsort(-a*(d>25))[:4]; bad+=[(round(float(a[i]),4),round(float(d[i])),P[I[i]].mean(0).round(2).tolist()) for i in k if d[i]>25]
    return S/W,sorted(bad,reverse=True)[:4]
if __name__=='__main__':
    R=[(lean(f),os.path.basename(f)) for f in sys.argv[1:]]
    for (s,b),n in sorted(R,key=lambda r:-r[0][0]): print('%5.1f%% of the surface leans over 25 degrees'%(s*100),n,b[:3])
