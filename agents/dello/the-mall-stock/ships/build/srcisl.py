# python build/srcisl.py name x0 x1 z0 z1 [min]   pieces of a grabbed game file whose box touches the area (game metres: x right, y up, z back)
import json,struct,sys,os,numpy as np
def comp(I,N):
    r=np.arange(N)
    while 1:
        m=r[I].min(1); q=r.copy(); [np.minimum.at(q,I[:,k],m) for k in range(3)]; q=q[q]
        if (q==r).all(): break
        r=q
    return np.unique(r,return_inverse=True)[1].ravel()
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); b=open(H+'/src/%s.glb'%sys.argv[1],'rb').read(); x0,x1,z0,z1=map(float,sys.argv[2:6]); mn=float(sys.argv[6]) if len(sys.argv)>6 else .3
n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]
def g(i):
    a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); dt={5126:'f4',5123:'u2',5125:'u4',5121:'u1'}[a['componentType']]; c={'SCALAR':1,'VEC3':3,'VEC2':2,'VEC4':4}[a['type']]; return np.frombuffer(B,dt,a['count']*c,o).reshape(-1,c)
def mat(nd):
    if 'matrix' in nd: return np.array(nd['matrix']).reshape(4,4).T
    M=np.eye(4)
    if 'scale' in nd: M=<email>([*nd['scale'],1])
    if 'rotation' in nd: x,y,z,w=nd['rotation']; R=np.eye(4); R[:3,:3]=[[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]; M=R@M
    if 'translation' in nd: T=np.eye(4); T[:3,3]=nd['translation']; M=T@M
    return M
def walk(i,M):
    nd=j['nodes'][i]; M=M@mat(nd)
    if 'mesh' in nd:
        for q in j['meshes'][nd['mesh']]['primitives']:
            P=g(q['attributes']['POSITION']).astype(float); P=(np.c_[P,np.ones(len(P))]@M.T)[:,:3]; I=(g(q['indices']).ravel() if 'indices' in q else np.arange(len(P))).reshape(-1,3).astype(int); u,inv=np.unique(np.round(P,3),axis=0,return_inverse=True); I=inv.ravel()[I]; N=len(u); r=comp(I,N); m=r.max()+1; lo=np.full((m,3),1e9); hi=-lo; np.minimum.at(lo,r,u); np.maximum.at(hi,r,u); t=np.bincount(r[I[:,0]],minlength=m)
            for k in range(m):
                if hi[k,0]>x0 and lo[k,0]<x1 and hi[k,2]>z0 and lo[k,2]<z1 and (hi[k]-lo[k]).max()>mn: print(j['materials'][q.get('material',0)].get('name','')[:14],q.get('material'),np.round(lo[k],1).tolist(),np.round(hi[k],1).tolist(),t[k])
    for k in nd.get('children',[]): walk(k,M)
for r in j['scenes'][0]['nodes']: walk(r,np.eye(4))
