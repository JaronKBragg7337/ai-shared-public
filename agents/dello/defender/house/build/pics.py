# baked light -> small pictures. Four greys per part (sky, morning sun, late sun, lamps), square-root coded, plus one small colour picture for the warm and green glow that oak and carpet throw around
import sys,os,json,numpy as np; from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/../'; T=H+'out/'; O=H+'out/stage/'; W=np.array([.30,.55,.15],np.float32); Q=int(os.environ.get('Q','82')); R=json.load(open(T+'range.json')) if os.path.exists(T+'range.json') else {}
MIX=dict(court=(5,5,2,1),hall=(4,4,2,1),front=(1,1,.5,.3),jury=(3,3,1,.6))
for g in(sys.argv[1].split(',') if len(sys.argv)>1 else('court','hall','front','jury')):
    if not os.path.exists(T+'lm_%s_sky.npy'%g): continue
    acc=0; R[g]={}; sz=[]
    for w,m in zip(('sky','a','b','lamp'),MIX[g]):
        f=T+'lm_%s_%s.npy'%(g,w); q=f[:-4]+'_q.npy'; a=np.load(q if os.path.exists(q) and os.path.getmtime(q)>=os.path.getmtime(f) else f).astype(np.float32); a=np.maximum(a,0); acc=acc+a*m; l=a@W; r=float(np.percentile(l,99.7)); r=max(r*1.15,.02); R[g][w]=round(r,4); im=Image.fromarray((np.sqrt(np.clip(l/r,0,1))*255+.5).astype(np.uint8)[::-1],'L'); p=O+'l_%s_%s.webp'%(g,w); im.save(p,quality=Q+(5 if g=='court' and w in('sky','lamp') else 3 if g=='hall' and w in('sky','lamp') else -17 if g=='front' else 0),method=6); sz.append(os.path.getsize(p)//1024)
    n=acc.shape[0]; q=2 if g=='court' else 4; c=acc.reshape(n//q,q,n//q,q,3).mean((1,3)); l=c@W; t=c/np.maximum(l,1e-4)[...,None]; md=np.median(t[l>1e-3],0); t[l<1e-4]=md; dv=t/md-1; t=md*(1+dv*np.minimum(1,.30/np.maximum(np.abs(dv).max(-1),1e-4))[...,None]); Image.fromarray((np.clip(t*.5,0,1)*255+.5).astype(np.uint8)[::-1]).save(O+'l_%s_tint.webp'%g,quality=84 if g=='court' else 93,method=6); sz.append(os.path.getsize(O+'l_%s_tint.webp'%g)//1024); print('LIGHT',g,n,R[g],sz,'KB',sum(sz))
json.dump(R,open(T+'range.json','w'))
