import json,struct,numpy as np
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def tris(f):
    """triangles of a take-home file, in our own axes (x right, y back, z up)"""
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); o=20+n+8; R=[]
    for m in j['meshes']:
        for p in m['primitives']:
            def acc(i): a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t=np.dtype(CT[a['componentType']]); c=NC[a['type']]; return np.ndarray((a['count'],c),t,b,o+v.get('byteOffset',0)+a.get('byteOffset',0),(v.get('byteStride',t.itemsize*c),t.itemsize)).astype(float)
            P=acc(p['attributes']['POSITION']); I=acc(p['indices']).astype(int).reshape(-1,3); R.append(P[I])
    T=np.vstack(R); return np.stack([T[...,0],-T[...,2],T[...,1]],-1)
