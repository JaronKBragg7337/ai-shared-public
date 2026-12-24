import sys,glob,os,numpy as np; from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); T=H+'/../out/lm/'; O=H+'/../stage/'; Q=int(sys.argv[1]) if len(sys.argv)>1 else 80; tot=0
for f in sorted(glob.glob(T+'lm_*.npy')):
    if f.endswith('_q.npy'): continue
    n,w=os.path.basename(f)[3:-4].split('_'); q=f[:-4]+'_q.npy'; a=np.load(q if os.path.exists(q) and os.path.getmtime(q)>=os.path.getmtime(f) else f).astype(np.float32).mean(2); a=np.nan_to_num(a); r=1. if w in('sky','sun') else 4.; p=(np.sqrt(np.clip(a/r,0,1))*255+.5).astype(np.uint8)[::-1]; Image.fromarray(p,'L').save(O+n+'_'+w+'.webp',quality=(Q if n in('near','room','shop') else Q-28 if w=='sun' else Q-22 if w=='sky' else Q-8),method=6); k=os.path.getsize(O+n+'_'+w+'.webp'); tot+=k; print(n,w,p.shape[0],k//1024,'KB')
print('total',tot//1024,'KB')
