# the watching eye, seen from the front, painted in code: python f_eyepic.py
import numpy as np,random,math
from PIL import Image,ImageDraw,ImageFilter
T='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_fair/'; N=1536; r=random.Random(5)
im=Image.new('RGB',(N,N),(226,212,186)); d=ImageDraw.Draw(im,'RGBA'); c=N/2; R=N/2
# blood vessels run in from the back towards the iris and fork
def vein(a,rad,w,al,m=0):
    while rad>.40*R and w>.5:
        x,y=c+rad*math.cos(a),c+rad*math.sin(a); m=m*.86+r.gauss(0,.0052); a2=a+m; rad2=rad-r.uniform(6,11); d.line((x,y,c+rad2*math.cos(a2),c+rad2*math.sin(a2)),fill=(150+r.randrange(40),24,20,al),width=max(1,int(w))); a,rad=a2,rad2; w*=.991
        if r.random()<.032: vein(a,rad,w*.65,al,r.choice((-1,1))*.017)
for i in range(120): vein(r.uniform(0,math.tau),R*1.0,r.uniform(2,8),r.randrange(90,200))
im=im.filter(ImageFilter.GaussianBlur(1.0)); A=np.asarray(im).astype(float)/255
y,x=np.mgrid[0:N,0:N]; X=(x-c)/R; Y=(y-c)/R; q=np.hypot(X,Y); t=np.arctan2(Y,X); A*=(1-.35*np.clip((q-.55)/.45,0,1)**1.5)[...,None]
rg=np.random.RandomState(3); f=np.zeros_like(q)
for k,am in((23,.30),(61,.24),(97,.20),(151,.16),(233,.12)): f+=am*np.sin(t*k+rg.uniform(0,6)+np.sin(q*14+rg.uniform(0,6))*1.2)
I=.40; u=q/I; col=np.stack([.92-.34*u+.16*f,.30+.26*np.exp(-((u-.42)/.16)**2)+.10*f-.16*u,.03+.05*np.exp(-((u-.42)/.16)**2)],-1)*(1-.78*np.clip((u-.80)/.20,0,1)**1.4)[...,None]; m=np.clip((1-u)/.03,0,1)[...,None]; A=A*(1-m)+np.clip(col,0,1)*m
A*=1-.45*np.exp(-((u-1.02)/.05)**2)[...,None]
# slit pupil
s=np.hypot(X/.085,Y/.33); p=np.clip((1.06-s)/.08,0,1)[...,None]; e=np.exp(-((s-1.12)/.13)**2)[...,None]*m; A=A*(1-.55*e)+np.array([1,.62,.12])*.55*e; A=A*(1-p)+np.array([.012,.004,.004])*p
Image.fromarray((np.clip(A,0,1)*255).astype('uint8')).save(T+'eye.png')
G=np.clip(m*(1-p),0,1)*A; Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(T+'eye_glow.png')
