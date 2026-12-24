# lists the loose pieces of a raw house: python src/pieces.py h-B08 [deg]   (Blender axes, front to -Y, middle at 0)
import sys,json,struct,numpy as np
f='src/raw/%s.glb'%sys.argv[1]; deg=float(sys.argv[2]) if len(sys.argv)>2 else 0; b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); o=28+n
def acc(i):
    a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}[a['componentType']]; c={'SCALAR':1,'VEC3':3,'VEC2':2,'VEC4':4}[a['type']]; st=v.get('byteStride'); off=o+v.get('byteOffset',0)+a.get('byteOffset',0)
    if st and st!=np.dtype(t).itemsize*c: return np.stack([np.frombuffer(b,t,c,off+st*q) for q in range(a['count'])])
    return np.frombuffer(b,t,a['count']*c,off).reshape(-1,c)
def mat(nd):
    if 'matrix' in nd: return np.array(nd['matrix']).reshape(4,4).T
    M=np.eye(4); x,y,z,w=nd.get('rotation',[0,0,0,1]); R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]); M[:3,:3]=R*np.array(nd.get('scale',[1,1,1])); M[:3,3]=nd.get('translation',[0,0,0]); return M
P=[]; 
def go(i,M):
    nd=j['nodes'][i]; M=M@mat(nd)
    if 'mesh' in nd:
        for p in j['meshes'][nd['mesh']]['primitives']:
            v=acc(p['attributes']['POSITION']); v=(M[:3,:3]@v.T).T+M[:3,3]; v=np.stack([v[:,0],-v[:,2],v[:,1]],1); a=np.radians(deg); v=np.stack([v[:,0]*np.cos(a)-v[:,1]*np.sin(a),v[:,0]*np.sin(a)+v[:,1]*np.cos(a),v[:,2]],1); I=acc(p['indices']).reshape(-1,3) if 'indices' in p else np.arange(len(v)).reshape(-1,3); P.append((v,I,j['materials'][p['material']].get('name','?') if 'material' in p else '-'))
    [go(c,M) for c in nd.get('children',[])]
[go(i,np.eye(4)) for i in j['scenes'][j.get('scene',0)]['nodes']]
par={}
def fd(a):
    while par[a]!=a: par[a]=par[par[a]]; a=par[a]
    return a
A=[]
for v,I,m in P:
    K=[(m,)+tuple(q) for q in np.round(v,3)]
    for t in I:
        ks=[K[q] for q in t]; [par.setdefault(k,k) for k in ks]; a=fd(ks[0])
        for k in ks[1:]: par[fd(k)]=a
G={}
for k in par: G.setdefault(fd(k),[]).append(k)
import re; al=np.concatenate([v for v,_,m in P if not re.search('leaf|bark',m)]); al=al[al[:,2]>=(float(sys.argv[4]) if len(sys.argv)>4 else -9)]; lo,hi=al.min(0),al.max(0); c=np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,0]); print('SIZE',(hi-lo).round(2),'low',lo[2].round(2),'pieces',len(G))
R=[]
for g in G.values(): q=np.array([k[1:] for k in g])-c; R.append((q.min(0),q.max(0),g[0][0],len(g)))
R.sort(key=lambda r:-np.prod(np.sort(r[1]-r[0])[1:]))
for a,b_,m,k in R[:int(sys.argv[3]) if len(sys.argv)>3 else 60]: print(m[:16].ljust(16),k,'x',a[0].round(2),b_[0].round(2),'y',a[1].round(2),b_[1].round(2),'z',a[2].round(2),b_[2].round(2))
