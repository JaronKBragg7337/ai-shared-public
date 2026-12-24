import json,struct,sys,numpy as np
R='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets/src/raw/'
for id in sys.argv[1:]:
    b=open(R+id+'.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]; print('==',id)
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t={5126:np.float32,5125:np.uint32,5123:np.uint16}[a['componentType']]; k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; return np.frombuffer(B,t,a['count']*k,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,k)
    H={}
    for m in j['meshes']:
        for p in m['primitives']:
            P=acc(p['attributes']['POSITION']); I=acc(p['indices']).ravel().reshape(-1,3) if 'indices' in p else np.arange(len(P)).reshape(-1,3); q=P[I]; g=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); A=np.linalg.norm(g,axis=1)/2; g/=np.maximum(np.linalg.norm(g,axis=1),1e-9)[:,None]; nm=j['materials'][p['material']]['name']
            up=abs(g[:,1])>.98
            for z,a in zip(q[up][:,:,1].mean(1),A[up]): H[round(float(z),1)]=H.get(round(float(z),1),0)+a
            w=abs(g[:,1])<.1; zz=q[w][:,:,1].min(1); aa=A[w]
            if aa.sum()>8: o=np.argsort(zz); c=np.cumsum(aa[o])/aa.sum(); print('  wall',nm,'%.0f m2'%aa.sum(),'low z',P[:,1].min().round(2),'5%%: %.2f  15%%: %.2f'%(zz[o][np.searchsorted(c,.05)],zz[o][np.searchsorted(c,.15)]))
    print('  flat',{k:round(v) for k,v in sorted(H.items()) if v>15 and k<4})
