# python -I shrink.py in.glb out.glb [maxtex] : same model, smaller numbers (positions 16 bit, directions and weights 8 bit). Opens in three.js without a decoder.
import json,struct,sys,io
import numpy as np
b=open(sys.argv[1],'rb').read(); n=struct.unpack('<I',b[12:16])[0]; d=json.loads(b[20:20+n]); B=b[20+n+8:]
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def get(i):
    a=d['accessors'][i]; v=d['bufferViews'][a['bufferView']]; t=CT[a['componentType']]; c=NC[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); s=v.get('byteStride',0); w=np.dtype(t).itemsize*c
    if s and s!=w: return np.frombuffer(np.lib.stride_tricks.as_strided(np.frombuffer(B,np.uint8,offset=o)[:(a['count']-1)*s+w],(a['count'],w) if 0 else (a['count'],w),(s,1)).copy().tobytes(),t).reshape(-1,c)
    return np.frombuffer(B,t,a['count']*c,o).reshape(-1,c)
out=bytearray(); views=[]; acc=[]; seen={}
def put(a,ty,norm=False,mm=False,target=None):
    k=a.shape[1]; w=a.dtype.itemsize*k; pad=(-w)%4; raw=a.tobytes() if not pad or target==34963 else np.hstack([a.view(np.uint8).reshape(len(a),w),np.zeros((len(a),pad),np.uint8)]).tobytes()
    while len(out)%4: out.append(0)
    v={'buffer':0,'byteOffset':len(out),'byteLength':len(raw)}
    if target: v['target']=target
    if pad and target!=34963: v['byteStride']=w+pad
    out.extend(raw); views.append(v); q={'bufferView':len(views)-1,'componentType':[c for c in CT if CT[c]==a.dtype][0],'count':len(a),'type':ty}
    if norm: q['normalized']=True
    if mm: q['min']=a.min(0).tolist(); q['max']=a.max(0).tolist()
    acc.append(q); return len(acc)-1
ibm={}
for nd in d['nodes']:
    if 'mesh' not in nd: continue
    sk=d['skins'][nd['skin']] if 'skin' in nd else None
    for p in d['meshes'][nd['mesh']]['primitives']:
        A=p['attributes']; N={}
        for k,i in A.items():
            a=get(i)
            if k=='POSITION' and sk:
                lo=a.min(0); s=float((a.max(0)-lo).max())/65535; q=np.round((a-lo)/s).astype(np.uint16); N[k]=put(q,'VEC3',False,True,34962); M=get(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1).astype(np.float64); T=np.diag([s,s,s,1.]); T[:3,3]=lo; ibm[nd['skin']]=(M@T).transpose(0,2,1).reshape(-1,16).astype(np.float32)
            elif k in('NORMAL','TANGENT'): N[k]=put(np.round(a*127).clip(-127,127).astype(np.int8),d['accessors'][i]['type'],True,False,34962)
            elif k.startswith('JOINTS'): N[k]=put(a.astype(np.uint8),'VEC4',False,False,34962)
            elif k.startswith('WEIGHTS'): w=np.round(a*255).astype(int); m=w.argmax(1); w[np.arange(len(w)),m]+=255-w.sum(1); N[k]=put(w.clip(0,255).astype(np.uint8),'VEC4',True,False,34962)
            elif k.startswith('TEXCOORD') and a.min()>=0 and a.max()<=1: N[k]=put(np.round(a*65535).astype(np.uint16),'VEC2',True,False,34962)
            else: N[k]=put(a.copy(),d['accessors'][i]['type'],d['accessors'][i].get('normalized',False),False,34962); print('kept',k,a.dtype,a.min(),a.max())
        p['attributes']=N; ix=get(p['indices']); p['indices']=put(ix.astype(np.uint16 if ix.max()<65535 else np.uint32),'SCALAR',False,False,34963)
for i,s in enumerate(d['skins']): s['inverseBindMatrices']=put(ibm.get(i,get(s['inverseBindMatrices'])),'MAT4')
for a in d['animations']:
    for s in a['samplers']:
        for k in('input','output'):
            i=s[k]
            if i not in seen:
                v=get(i); ty=d['accessors'][i]['type']; key=v.tobytes()+ty.encode(); 
                if key not in seen: seen[key]=put(np.round(v*32767).astype(np.int16) if ty=='VEC4' else v.copy(),ty,ty=='VEC4',k=='input')
                seen[i]=seen[key]
            s[k]=seen[i]
from PIL import Image
mx=int(sys.argv[3]) if len(sys.argv)>3 else 4096
for im in d['images']:
    v=d['bufferViews'][im['bufferView']]; r=B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]; I=Image.open(io.BytesIO(r)); print('picture',I.size,len(r))
    if max(I.size)>mx: I=I.resize((mx,mx*I.size[1]//I.size[0]),Image.LANCZOS); f=io.BytesIO(); I.convert('RGB').save(f,'JPEG',quality=88); r=f.getvalue(); im['mimeType']='image/jpeg'
    while len(out)%4: out.append(0)
    views.append({'buffer':0,'byteOffset':len(out),'byteLength':len(r)}); out.extend(r); im['bufferView']=len(views)-1
d['bufferViews']=views; d['accessors']=acc; d['buffers']=[{'byteLength':len(out)}]; e=set(d.get('extensionsUsed',[]))|{'KHR_mesh_quantization'}; d['extensionsUsed']=sorted(e); d['extensionsRequired']=['KHR_mesh_quantization']
j=json.dumps(d,separators=(',',':')).encode(); j+=b' '*((-len(j))%4); out+=b'\0'*((-len(out))%4)
open(sys.argv[2],'wb').write(struct.pack('<III',0x46546C67,2,28+len(j)+len(out))+struct.pack('<II',len(j),0x4E4F534A)+j+struct.pack('<II',len(out),0x004E4942)+bytes(out)); print('size',len(b),'->',28+len(j)+len(out))
