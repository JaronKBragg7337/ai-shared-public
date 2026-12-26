# the cabin picture with calmer greens and softer light, for the print
import sys,numpy as np; from PIL import Image
c=Image.open('C:/Users/lilli/Projects/hb-render/out/hbcore-cabin-v2-landscape.png').convert('RGB'); W,H=c.size; a=np.asarray(c,float)/255; h=np.asarray(c.convert('HSV'),float)/255
g=np.clip(1-np.abs(h[...,0]-.29)/.12,0,1)*h[...,1]; L=(a@[.3,.6,.1])[...,None]; b=a+(L*np.array([1.06,1.,.72])-a)*(.62*np.minimum(g*2,1))[...,None]; b=b**.80*np.array([1.03,.985,.93]); b=b*(1-.24*np.clip((L-.62)/.3,0,1)); y,x=np.mgrid[:H,:W]; v=1-.13*(((x-W/2)/(W/2))**2+((y-H*.53)/(H/2))**2)[...,None]
Image.fromarray((np.clip(b*v,0,1)*255).astype(np.uint8)).save(sys.argv[1]+'/cabin_calm.png')
