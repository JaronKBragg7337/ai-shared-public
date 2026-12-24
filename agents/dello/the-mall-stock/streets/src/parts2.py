import json,struct,sys,numpy as np
S='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets/site/mall/get/'
SC={'ashgrove-town-hall-model':14,'ashgrove-fire-station-model':14,'ashgrove-chapel-model':16}
for id in sys.argv[1:]:
    b=open(S+id+'.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]; s=SC.get(id,12); print('==',id,s)
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t={5126:np.float32,5125:np.uint32,5123:np.uint16}[a['componentType']]; k={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']]; return np.frombuffer(B,t,a['count']*k,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,k)
    p=j['meshes'][0]['primitives'][0]; P=acc(p['attributes']['POSITION'])*s; P=np.stack([P[:,0],-P[:,2],P[:,1]-.052*s],1); I=acc(p['indices']).ravel().reshape(-1,3); u,inv=np.unique(np.round(P,3),axis=0,return_inverse=True); inv=inv.ravel(); par=list(range(len(u)))
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for t in inv[I]: a=f(t[0]); par[f(t[1])]=a; par[f(t[2])]=f(a)
    r=np.array([f(i) for i in range(len(u))]); L=[]
    for k in np.unique(r):
        q=u[r==k]; lo,hi=q.min(0),q.max(0); L.append((lo,hi,len(q)))
    al=np.array([l[0] for l in L]).min(0),np.array([l[1] for l in L]).max(0); print(' all',al[0].round(2),al[1].round(2),len(L))
    H=[l for l in L if l[1][2]>2.4 and l[0][2]<1.5 and (l[1]-l[0])[0]>3 and (l[1]-l[0])[1]>3]; H=max(H,key=lambda l:np.prod((l[1]-l[0])[:2])); print('  WALLS',H[0].round(2),H[1].round(2)); a,b=H[0],H[1]
    for lo,hi,c in sorted(L,key=lambda l:l[0][2]):
        if lo[2]<-.09: continue
        if (hi[0]<a[0]+.02 or lo[0]>b[0]-.02 or hi[1]<a[1]+.02 or lo[1]>b[1]-.02) and max(hi-lo)>.12: print('  x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f n%d'%(lo[0],hi[0],lo[1],hi[1],lo[2],hi[2],c))
