# three lights, baked apart, saved as three grey pictures side by side in one file: sky | sun | lamps. The page puts them back together with today's colours.
import sys,glob,os,numpy as np; from PIL import Image
T,O=sys.argv[1:3]; RNG={'sky':1.0,'sun':1.0,'lamp':4.0}
def clean(a):
    n=a.shape[0]; p=np.pad(a,((1,1),(1,1)),mode='edge'); s=np.stack([p[1+i:1+i+n,1+j:1+j+n] for i in(-1,0,1) for j in(-1,0,1)]); m=np.median(s,0); w=np.exp(-((s-m)**2)/(.0004+.05*m**2)); return (s*w).sum(0)/w.sum(0)
for n in('hall','roof','low','up','out','ware','back'):
    im=[]
    for w in('sky','sun','lamp'):
        f=T+'/lm_%s_%s.npy'%(n,w)
        if not os.path.exists(f): im=None; break
        q=f[:-4]+'_q.npy'; ok=os.path.exists(q) and os.path.getmtime(q)>=os.path.getmtime(f); a=np.load(q if ok else f).astype(np.float32)@np.array([.30,.55,.15],np.float32); a=a if ok else clean(a); im.append((np.sqrt(np.clip(a/RNG[w],0,1))*255+.5).astype(np.uint8)[::-1])
    if im:
        for w,p in zip(('sky','sun','lamp'),im): Image.fromarray(p,'L').save(O+n+'_'+w+'.webp',quality=84,method=5)
        print('LIGHT',n,im[0].shape,[os.path.getsize(O+n+'_'+w+'.webp')//1024 for w in('sky','sun','lamp')],'KB')
