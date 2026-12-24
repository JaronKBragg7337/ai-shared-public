import json,struct,sys,numpy as np
S='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets/site/mall/get/'
for id in sys.argv[1:]:
    b=open(S+id+'.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]; print('==',id)
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t={5126:np.float32,5125:np.uint32,5123:np.uint16}[a['componentType']]; k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; return np.frombuffer(B,t,a['count']*k,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,k)
    for m in j['meshes']:
        p=m['primitives'][0]; P=acc(p['attributes']['POSITION']); I=acc(p['indices']).ravel().reshape(-1,3); u,inv=np.unique(np.round(P,4),axis=0,return_inverse=True); inv=inv.ravel(); par=list(range(len(u)))
        def f(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        for t in inv[I]: a=f(t[0]); par[f(t[1])]=a; par[f(t[2])]=f(a)
        r=np.array([f(i) for i in range(len(u))])
        for k in np.unique(r): q=u[r==k]; lo,hi=q.min(0),q.max(0); print(' x %.2f..%.2f  y(front -) %.2f..%.2f  z %.2f..%.2f  n%d'%(lo[0],hi[0],-hi[2],-lo[2],lo[1],hi[1],len(q)))
