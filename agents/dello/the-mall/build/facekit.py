import numpy as np,struct,json; from pglb import *
def bones(f,j):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; B=b[28+n:]; p=j['meshes'][0]['primitives'][0]['attributes']
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t=CT[a['componentType']]; c=NC[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); w=c*np.dtype(t).itemsize; st=v.get('byteStride') or w; r=np.frombuffer(B,np.uint8,count=st*(a['count']-1)+w,offset=o); return np.lib.stride_tricks.as_strided(r,(a['count'],w),(st,1)).copy().view(t)
    J,W=acc(p['JOINTS_0']),acc(p['WEIGHTS_0']); names=[j['nodes'][q].get('name') for q in j['skins'][0]['joints']]; return [names[k] for k in J[np.arange(len(J)),W.argmax(1)]]
def parts(P,I,eps=1e-4):
    """pieces that hang together"""
    _,w=np.unique(np.round(P/eps).astype(np.int64),axis=0,return_inverse=True); w=w.ravel(); par=np.arange(w.max()+1)
    def find(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for a,b,c in w[I]:
        ra,rb,rc=find(a),find(b),find(c); par[rb]=ra; par[find(c)]=ra
    r=np.array([find(a) for a in range(len(par))]); return r[w[I[:,0]]]
def body(f):
    j,P,U,N,I=load(f); S=1.69/(P[:,1].max()-P[:,1].min()) if P.max()>10 else 1.0; P=P*S; return j,P,U,N,I,np.array(bones(f,j))
if __name__=='__main__':
    import sys
    from PIL import Image
    for n in sys.argv[1:]:
        import os; f='../../the-road/site/road/assets/people/%s.glb'%n; f=f if os.path.exists(f) else '../site/mall/assets/people/%s.glb'%n
        j,P,U,N,I,B=body(f); im=np.asarray(Image.open('../before_1222pm/people/mall_%s.clothes.webp'%n).convert('RGB')).astype(float); C=parts(P,I); H=B[I[:,0]]=='head'; print(n,len(I),'head',H.sum()); ctr=P[I].mean(1); uc=(U[I].mean(1)*1024).astype(int).clip(0,1023)
        for c in np.unique(C[H]):
            m=C==c
            if m.sum()<4: continue
            q=P[I[m]].reshape(-1,3); print('  ',m.sum(),'x %.3f..%.3f y %.3f..%.3f z %.3f..%.3f'%(q[:,0].min(),q[:,0].max(),q[:,1].min(),q[:,1].max(),q[:,2].min(),q[:,2].max()),im[uc[m][:,1],uc[m][:,0]].mean(0).round().astype(int))
