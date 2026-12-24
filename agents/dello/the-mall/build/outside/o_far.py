# fartrees2.webp: four of our own trees as flat pictures (1024 x 512)     treeline.webp: a whole wood, seen from far away (2048 x 256, joins up left to right)
import os,random,numpy as np; from PIL import Image,ImageFilter; HERE=os.path.dirname(os.path.abspath(__file__)); W=HERE+'/../../work/'; T=HERE+'/../../site/mall/assets/tex/'
I=[Image.open(W+'imp%d.png'%i).convert('RGBA') for i in range(4)]
def blur(q,r):
    for _ in range(2):
        for ax in(0,1): p=np.concatenate([np.zeros_like(np.take(q,[0],ax)),np.cumsum(np.pad(q,[(r,r) if k==ax else (0,0) for k in range(3)]),ax)],ax); n=q.shape[ax]; q=(np.take(p,np.arange(n)+2*r+1,ax)-np.take(p,np.arange(n),ax))/(2*r+1)
    return q
def bleed(im):
    """colour runs out past the edge of each needle, so no dark rim shows"""
    a=np.asarray(im,np.float32)/255; c,al=a[...,:3],a[...,3:]; o=c*al; w=al.copy(); acc,wa=o.copy(),w.copy()
    for r in(2,5,12,30): f=lambda q:blur(q,r); k=f(w); fill=f(o)/np.maximum(k,1e-5); acc=np.where(wa>.02,acc,fill); wa=np.maximum(wa,(k>.004)*.03)
    return Image.fromarray((np.concatenate([np.clip(np.where(al>.5,c,acc),0,1),al],2)*255).astype(np.uint8),'RGBA')
S=Image.new('RGBA',(1024,512))
for i,im in enumerate(I): im=bleed(im).resize((256,512),Image.LANCZOS); S.paste(im,(i*256,0))
S.save(T+'fartrees2.webp',quality=62,method=6); print('fartrees2',os.path.getsize(T+'fartrees2.webp')//1024,'KB')
R=random.Random(5); L=Image.new('RGBA',(2048,256)); 
for row,(n,h0,h1,k) in enumerate(((150,120,215,1.18),(170,95,175,1.0),(190,60,130,.84))):
    for _ in range(n):
        t=I[R.choices((0,1,2,3),(3,3,4,4))[0]]; h=int(R.uniform(h0,h1)); q=t.resize((int(h*.62),h),Image.LANCZOS); a=np.asarray(q,np.float32); a[...,:3]*=k*R.uniform(.88,1.08); a[...,3]=np.clip(a[...,3]*1.5,0,255); q=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA'); x=R.randrange(2048)
        for dx in(-2048,0,2048):
            if -q.width<x+dx<2048: L.alpha_composite(q,(max(0,x+dx),256-h),(max(0,-(x+dx)),0))
a=np.asarray(L).copy(); a[-46:,:,3]=np.maximum(a[-46:,:,3],np.linspace(0,255,46)[:,None]); b=np.asarray(L.filter(ImageFilter.GaussianBlur(5)),np.float32); m=a[...,3:]<60; a[...,:3]=np.where(m,np.clip(b[...,:3]*255/np.maximum(b[...,3:],8),0,255),a[...,:3]); L=Image.fromarray(a,'RGBA'); L.save(T+'treeline.webp',quality=70,method=6); print('treeline',os.path.getsize(T+'treeline.webp')//1024,'KB')
P=Image.new('RGB',(2048,770),(150,170,200)); P.paste(S,(0,0),S); P.paste(L,(0,514),L); P.save(W+'far.jpg')
