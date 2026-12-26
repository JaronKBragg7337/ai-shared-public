"""python cmp.py old new   compares pictures and lays them side by side"""
import sys,glob,os,numpy as np; from PIL import Image
D='C:/Users/lilli/AI-Shared/agents/dello/hb-render/site/out/'; a,b=sys.argv[1:3]; L=[]
for p in sorted(glob.glob(D+a+'/*.png')):
    n=os.path.basename(p); q=D+b+'/'+n
    if 'page' in n or not os.path.exists(q): continue
    A,B=(Image.open(x).convert('RGB') for x in(p,q)); d=np.abs(np.asarray(A,int)-np.asarray(B.resize(A.size),int)); print(f'{n:16s} pixels that differ {100*(d.max(2)>0).mean():6.2f}%  by more than 8: {100*(d.max(2)>8).mean():5.2f}%  average {d.mean():.3f}  brightness {np.asarray(A).mean():.1f} -> {np.asarray(B).mean():.1f}'); L.append((A,B))
S=Image.new('RGB',(2*404*2,231*((len(L)+1)//2)))
for i,(A,B) in enumerate(L):
    for k,I in enumerate((A,B)): S.paste(I.resize((402,226)),((i%2)*808+k*403,(i//2)*230))
S.save(D+f'{a}_{b}.jpg',quality=88)
