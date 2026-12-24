# islands of a finished thing, no Blender: python build/isl.py id [min size]     sizes in the thing's own metres, x right, y back (Blender's way), z up
import sys,json,struct,os,numpy as np
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/site/mall/get/'; b=open(sys.argv[1] if '/' in sys.argv[1] else H+sys.argv[1]+'.glb','rb').read(); mn=float(sys.argv[2]) if len(sys.argv)>2 else 0
n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]
def g(i):
    a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); dt={5126:'f4',5123:'u2',5125:'u4',5121:'u1'}[a['componentType']]; c={'SCALAR':1,'VEC3':3,'VEC2':2,'VEC4':4}[a['type']]; return np.frombuffer(B,dt,a['count']*c,o).reshape(-1,c)
for m in j['meshes']:
    for q in m['primitives']:
        P=g(q['attributes']['POSITION']); I=g(q['indices']).ravel().reshape(-1,3).astype(int); u,inv=np.unique(np.round(P,4),axis=0,return_inverse=True); inv=inv.ravel(); I=inv[I]; p=np.arange(len(u))
        def f(a):
            while p[a]!=a: p[a]=p[p[a]]; a=p[a]
            return a
        for t in I: a,b2,c=map(f,t); p[b2]=a; p[f(c)]=a
        r=np.array([f(a) for a in range(len(u))]); out=[]
        for k in np.unique(r):
            w=u[r==k]; w=np.stack([w[:,0],-w[:,2],w[:,1]],1); lo,hi=w.min(0),w.max(0); 
            if (hi-lo).max()>=mn: out.append((float((hi-lo).max()),np.round(lo,3).tolist(),np.round(hi,3).tolist(),int((r[I[:,0]]==k).sum())))
        for o in sorted(out,key=lambda o:-o[0]): print(round(o[0],2),o[1],o[2],o[3])
