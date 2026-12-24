# Four of The Road's people wear shirts with somebody's printed mark. In the mall nothing carries a mark, so the print is taken off (the shirt itself stays as it was).
#   python people_plain_shirts.py <folder with the 1024 pngs> <folder for the clean pngs>
import sys,os,numpy as np; from PIL import Image
SRC,DST=sys.argv[1:3]; OUT=os.path.dirname(os.path.abspath(__file__))+'/../site/mall/assets/people/'
BOX={'clerk':[(684,222,773,311)],'guest':[(606,848,701,947)],'shopper':[(218,196,304,287),(112,374,204,402)],'elder':[(30,292,108,352),(97,345,168,388),(190,343,219,397),(539,170,585,226),(822,684,866,711)]}
for n in 'feller operator trucker sawyer grader joiner maker seller clerk shopper guest elder buyer'.split():
    im=np.asarray(Image.open(SRC+'/'+n+'.png').convert('RGBA')).astype(np.float32).copy()
    for x0,y0,x1,y1 in BOX.get(n,[]):
        a=im[y0:y1,x0:x1,:3]; r,g,b=a[...,0],a[...,1],a[...,2]; lum=a.mean(2); shirt=(b>r+70)&(b>110); m=~shirt&(((r>b+30)&(r>150)&(g<175))|((abs(r-b)<62)&(r>70)&(lum<200)&(lum>70))); q=m.copy()
        for _ in range(3): p=np.pad(q,1); q=p[1:-1,1:-1]|p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]
        m=q&(lum>25); known=shirt&~m; f=np.where(known[...,None],a,0); med=np.median(a[known],0); left=m.copy()
        for _ in range(60):
            if not left.any(): break
            F=np.pad(f,((1,1),(1,1),(0,0))); K=np.pad(known.astype(np.float32),1); s=sum(F[1+i:F.shape[0]-1+i,1+j:F.shape[1]-1+j] for i in(-1,0,1) for j in(-1,0,1)); c=sum(K[1+i:K.shape[0]-1+i,1+j:K.shape[1]-1+j] for i in(-1,0,1) for j in(-1,0,1)); nw=left&(c>0); f[nw]=s[nw]/c[nw][:,None]; known|=nw; left&=~nw
        rng=np.random.default_rng(3); f[left]=med; a[m]=np.clip(f[m]+rng.normal(0,2.2,(int(m.sum()),1)),0,255)
    o=Image.fromarray(im.astype(np.uint8)); o.save(DST+'/road_'+n+'.png')
    if n in BOX: o.save(OUT+n+'.webp',quality=82,method=6); print(n,'plain shirt',os.path.getsize(OUT+n+'.webp')//1024,'KB')
