# sealed concrete, pale and warm, out of our own concrete picture: brighter, softer, with a few trowel clouds
import numpy as np,sys
from PIL import Image,ImageFilter
R=np.random.default_rng(9); a=(np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((512,512),1))/255.)**2.2; g=a.mean(2); lo=np.asarray(Image.fromarray((g/g.max()*255).astype('u1')).filter(ImageFilter.GaussianBlur(60)))/255*g.max(); f=np.roll(g,(256,256),(0,1)); g=np.asarray(Image.fromarray((np.clip(g/g.max(),0,1)*255).astype('u1')).filter(ImageFilter.UnsharpMask(3,160,0)))/255*g.max(); d=np.clip(g/np.maximum(lo,1e-4),.45,1.6)**1.25
n=np.zeros((512,512))
for o in range(4):
    k=2**(o+2); t=R.random((k,k)); t=np.pad(t,((0,1),(0,1)),'wrap'); y=np.linspace(0,k,512,endpoint=False); i=y.astype(int); u=y-i; u=u*u*(3-2*u); A=t[i][:,i]*(1-u)[None]+t[i][:,i+1]*u[None]; Bq=t[i+1][:,i]*(1-u)[None]+t[i+1][:,i+1]*u[None]; n+=(A*(1-u)[:,None]+Bq*u[:,None])/2**o
n=(n-n.min())/(n.max()-n.min()); c=np.array([.455,.425,.375])[None,None]*(.50+.50*d[...,None])*(.80+.36*n[...,None])*(1+.05*(R.random((512,512,1))-.5)); print('mean',c.mean((0,1)).round(3)); Image.fromarray((np.clip(c,0,1)**(1/2.2)*255).astype('u1')).save(sys.argv[2],quality=84,method=6)
