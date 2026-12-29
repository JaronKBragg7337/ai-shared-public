# From shapes to plain triangle lists, a place for every surface on the light sheet, and the .glb writer. Numpy only.
import numpy as np, math, json, struct, os, io, ctypes, time
try: from PIL import Image
except ImportError: Image=None
HERE=os.path.dirname(os.path.abspath(__file__)); DLL='C:/Program Files/Blender Foundation/Blender 5.1/5.1/scripts/addons_core/io_scene_gltf2/extern_draco.dll'
nrm=lambda v: v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
class Flat: pass
def flatten(G):
    """every triangle corner on its own: pos, nor, uv0, uv1 in metres, island, colour, glow, den; per triangle: which shape, which face"""
    P=[];Nn=[];U0=[];U1=[];IS=[];TI=[];GL=[];DE=[];OB=[];FA=[]; names=list(G); isl=0; fa=0
    for oi,n in enumerate(names):
        g=G[n]
        for p in g.P:
            V=p['V']; F=p['F']; fn=np.zeros((len(F),3))
            for i,f in enumerate(F): q=V[list(f)]; r=np.roll(q,-1,0); fn[i]=np.cross(q,r).sum(0)*.5
            ar=np.linalg.norm(fn,axis=1); un=fn/np.maximum(ar,1e-14)[:,None]; at={}
            for i,f in enumerate(F):
                for v in f: at.setdefault(v,[]).append(i)
            cs=math.cos(math.radians(p['sm'])); d=(p['den']*g.den); im={}
            for i,f in enumerate(F):
                if ar[i]<1e-11: fa+=1; continue
                cn=[]
                for v in f:
                    L=at[v]; 
                    if len(L)==1: cn.append(un[i]); continue
                    w=un[L]@un[i]>=cs; cn.append(nrm((fn[L]*w[:,None]).sum(0)))
                k=(p['isl'][i]); k=im.setdefault(k,isl+len(im)); u0,u1=p['U0'][i],p['U1'][i]
                for j in range(1,len(f)-1):
                    t=(0,j,j+1); 
                    P.append(V[[f[q] for q in t]]); Nn.append([cn[q] for q in t]); U0.append(u0[list(t)]); U1.append(u1[list(t)]); IS.append(k); TI.append(p['tint']); GL.append(p['glow']); DE.append(d); OB.append(oi); FA.append(fa)
                fa+=1
            isl+=len(im)
    M=Flat(); M.names=names; M.org=[np.array(G[n].o) for n in names]; M.P=np.array(P); M.N=np.array(Nn); M.U0=np.array(U0); M.Um=np.array(U1); M.isl=np.array(IS); M.tint=np.clip(np.array(TI),0,1); M.glow=np.array(GL); M.den=np.array(DE); M.ob=np.array(OB); M.face=np.array(FA); return M
def keep(M,k):
    for a in('P','N','U0','Um','isl','tint','glow','den','ob','face'): setattr(M,a,getattr(M,a)[k])
    if hasattr(M,'U1'): M.U1=M.U1[k]
def lightsheet(M,size=2048,pad=2,mn=2.0):
    """gives every island a rectangle. M.U1 = 0..1 with v down"""
    u,inv=np.unique(M.isl,return_inverse=True); n=len(u); lo=np.full((n,2),1e9); hi=-lo; den=np.zeros(n)
    for c in range(3): np.minimum.at(lo,inv,M.Um[:,c]); np.maximum.at(hi,inv,M.Um[:,c])
    np.maximum.at(den,inv,M.den); sz=np.maximum(hi-lo,1e-5); rot=sz[:,1]>sz[:,0]; w=np.where(rot,sz[:,1],sz[:,0])*den; h=np.where(rot,sz[:,0],sz[:,1])*den
    def fit(k):
        w1=np.clip(np.ceil(w*k),mn,size-8); h1=np.clip(np.ceil(h*k),mn,size-8); pd=np.where(h1<6,1,pad); W=w1+2*pd; H=h1+2*pd; o=np.lexsort((-W,-H)); X=np.zeros(n); Y=np.zeros(n); SH=[]   # shelves: y, height, used width. Thin strips get a thinner rim
        y=0
        for i in o:
            for s in SH:
                if H[i]<=s[1] and s[2]+W[i]<=size and H[i]>=s[1]*.62-3: X[i]=s[2]; Y[i]=s[0]; s[2]+=W[i]; break
            else:
                if y+H[i]>size:
                    for s in SH:
                        if H[i]<=s[1] and s[2]+W[i]<=size: X[i]=s[2]; Y[i]=s[0]; s[2]+=W[i]; break
                    else: return None
                    continue
                SH.append([y,H[i],W[i]]); X[i]=0; Y[i]=y; y+=H[i]
        return X,Y,W,H,pd
    a,b=10.,400.; best=None
    for _ in range(9):
        m=(a+b)/2; r=fit(m)
        if r: best=(m,r); a=m
        else: b=m
    k,(X,Y,W,H,pd)=best; q=(M.Um-lo[inv][:,None])/sz[inv][:,None]; q=np.where(rot[inv][:,None,None],q[...,::-1],q); wh=np.c_[W-2*pd,H-2*pd][inv][:,None]; M.U1=(np.c_[X,Y][inv][:,None]+pd[inv][:,None,None]+.5+q*np.maximum(wh-1,0))/size; M.k=k; M.rect=(X,Y,W,H,inv); return k
def save(M,f): np.savez_compressed(f,names=np.array(M.names),org=np.array(M.org),**{a:getattr(M,a) for a in('P','N','U0','U1','isl','tint','glow','den','ob','face')})
def load(f):
    z=np.load(f); M=Flat(); M.names=[str(x) for x in z['names']]; M.org=z['org']; [setattr(M,a,z[a]) for a in('P','N','U0','U1','isl','tint','glow','den','ob','face')]; return M
# ---- glb -------------------------------------------------------------------------------------------------------------
_d=None
def dll():
    global _d
    if _d is None:
        from ctypes import c_void_p,c_uint32,c_uint64,c_size_t,c_char_p,c_bool,c_uint8; d=ctypes.cdll.LoadLibrary(DLL); d.encoderCreate.restype=c_void_p; d.encoderCreate.argtypes=[c_uint32]; d.encoderRelease.argtypes=[c_void_p]; d.encoderSetCompressionLevel.argtypes=[c_void_p,c_uint32]; d.encoderSetQuantizationBits.argtypes=[c_void_p]+[c_uint32]*5; d.encoderSetIndices.argtypes=[c_void_p,c_size_t,c_uint32,c_void_p]; d.encoderSetAttribute.restype=c_uint32; d.encoderSetAttribute.argtypes=[c_void_p,c_char_p,c_size_t,c_char_p,c_void_p,c_bool]; d.encoderEncode.restype=c_bool; d.encoderEncode.argtypes=[c_void_p,c_uint8]; d.encoderGetEncodedVertexCount.restype=c_uint32; d.encoderGetEncodedVertexCount.argtypes=[c_void_p]; d.encoderGetEncodedIndexCount.restype=c_uint32; d.encoderGetEncodedIndexCount.argtypes=[c_void_p]; d.encoderGetByteLength.restype=c_uint64; d.encoderGetByteLength.argtypes=[c_void_p]; d.encoderCopy.argtypes=[c_void_p,c_void_p]; _d=d
    return _d
PG=lambda v: np.stack([v[...,0],v[...,2],-v[...,1]],-1)      # Blender axes -> page axes
class Glb:
    def __init__(s): s.j=dict(asset=dict(version='2.0',generator='Heartbeat Observatory house kit'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],accessors=[],bufferViews=[],materials=[],textures=[],images=[],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=33071,wrapT=33071)]); s.b=bytearray(); s.ex=set()
    def view(s,d):
        while len(s.b)%4: s.b.append(0)
        s.j['bufferViews'].append(dict(buffer=0,byteOffset=len(s.b),byteLength=len(d))); s.b+=d; return len(s.j['bufferViews'])-1
    def image(s,im,q=84,name='',lossless=False): f=io.BytesIO(); im.save(f,'WEBP',quality=q,method=6,lossless=lossless,exact=True); s.j['images'].append(dict(mimeType='image/webp',name=name,bufferView=s.view(f.getvalue()))); s.j['textures'].append(dict(sampler=0,extensions=dict(EXT_texture_webp=dict(source=len(s.j['images'])-1)))); s.ex.add('EXT_texture_webp'); print('  picture',name,im.size,len(f.getvalue())//1024,'KB'); return len(s.j['textures'])-1
    def material(s,**k): s.j['materials'].append(k); return len(s.j['materials'])-1
    def mesh(s,name,P,N,mat,U0=None,U1=None,C=None,parent=None,at=(0,0,0),bits=(14,9,13)):
        """corner lists (n,3,..) in Blender axes, already relative to at. Welds equal corners"""
        nd=dict(name=name); o=PG(np.asarray(at,float)); 
        if np.abs(o).max()>1e-9: nd['translation']=[round(float(x),5) for x in o]
        if P is not None and len(P):
            p=PG(P).reshape(-1,3).astype(np.float32); n=PG(N).reshape(-1,3).astype(np.float32); cols=[np.round(p*4000).astype(np.int64),np.round(n*100).astype(np.int64)]; at_=[('POSITION',p,5126,'VEC3',False),('NORMAL',n,5126,'VEC3',False)]
            if U0 is not None: u=U0.reshape(-1,2).astype(np.float32); cols.append(np.round(u*16384).astype(np.int64)); at_.append(('TEXCOORD_0',u,5126,'VEC2',False))
            if U1 is not None: u=U1.reshape(-1,2).astype(np.float32); cols.append(np.round(u*16384).astype(np.int64)); at_.append(('TEXCOORD_%d'%(1 if U0 is not None else 0),u,5126,'VEC2',False))
            if C is not None: c=np.round(np.clip(C,0,1)*255).astype(np.uint8).reshape(-1,3); c=np.c_[c,np.full(len(c),255,np.uint8)]; cols.append(c.astype(np.int64)); at_.append(('COLOR_0',c,5121,'VEC4',True))
            K=np.concatenate(cols,1); _,first,inv=np.unique(K,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1); T=inv.reshape(-1,3); T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]; ix=T.reshape(-1).astype(np.uint32); d=dll(); e=d.encoderCreate(len(first)); ids={}; keepb=[]
            for nm,a,ct,ty,nz in at_: b=np.ascontiguousarray(a[first]).tobytes(); keepb.append(b); ids[nm]=d.encoderSetAttribute(e,nm.encode(),ct,ty.encode(),b,nz)
            ib=ix.tobytes(); d.encoderSetIndices(e,5125,len(ix),ib); d.encoderSetCompressionLevel(e,7); d.encoderSetQuantizationBits(e,bits[0],bits[1],bits[2],8,12); assert d.encoderEncode(e,0),name; L=d.encoderGetByteLength(e); buf=ctypes.create_string_buffer(L); d.encoderCopy(e,buf); nv,ni=d.encoderGetEncodedVertexCount(e),d.encoderGetEncodedIndexCount(e); d.encoderRelease(e); bv=s.view(buf.raw); s.ex.add('KHR_draco_mesh_compression'); A={}
            for nm,a,ct,ty,nz in at_:
                acc=dict(componentType=ct,count=nv,type=ty)
                if nz: acc['normalized']=True
                if nm=='POSITION': acc['min']=[float(x) for x in a.min(0)]; acc['max']=[float(x) for x in a.max(0)]
                s.j['accessors'].append(acc); A[nm]=len(s.j['accessors'])-1
            s.j['accessors'].append(dict(componentType=5125,count=ni,type='SCALAR')); s.j['meshes'].append(dict(name=name,primitives=[dict(attributes=A,indices=len(s.j['accessors'])-1,material=mat,mode=4,extensions=dict(KHR_draco_mesh_compression=dict(bufferView=bv,attributes=ids)))])); nd['mesh']=len(s.j['meshes'])-1
        s.j['nodes'].append(nd); i=len(s.j['nodes'])-1
        if parent is None: s.j['scenes'][0]['nodes'].append(i)
        else: s.j['nodes'][parent].setdefault('children',[]).append(i)
        return i
    def write(s,f,extras=None):
        for k in('images','textures','materials','meshes','accessors'):
            if not s.j[k]: del s.j[k]
        s.j['extensionsUsed']=sorted(s.ex); s.j['extensionsRequired']=sorted(s.ex); s.j['buffers']=[dict(byteLength=len(s.b))]
        if extras: s.j['asset']['extras']=extras
        t=json.dumps(s.j,separators=(',',':')).encode(); t+=b' '*(-len(t)%4); b=bytes(s.b)+b'\0'*(-len(s.b)%4); s.j['buffers'][0]['byteLength']=len(s.b); open(f,'wb').write(struct.pack('<III',0x46546C67,2,12+8+len(t)+8+len(b))+struct.pack('<II',len(t),0x4E4F534A)+t+struct.pack('<II',len(b),0x004E4942)+b); print('wrote',f,round((28+len(t)+len(b))/1e6,2),'MB')
