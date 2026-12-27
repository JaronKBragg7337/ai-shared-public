# ice outlines (Gowan 2021, CC BY 4.0) -> one picture: how long ago each spot lost its ice
import re,numpy as np,cv2,time
W,H=2048,1024; T=[0,2500,5000,7500,10000,12500,15000,17500,20000]; S=4  # drawn 4 times bigger, then made smaller
def rings(p):
    out=[];cur=[];hole=False;lab=[]
    for l in open(p,encoding='latin1'):
        if l[0]=='>':
            if len(cur)>2: out.append((cur,hole))
            cur=[];hole=False
        elif l[0]=='#':
            if '@H' in l: hole=True
            if '@P' in l: hole=False
        else:
            a=l.split(); 
            if len(a)>1: cur.append((float(a[0]),float(a[1])))
    if len(cur)>2: out.append((cur,hole))
    return out
D=[]
for t in T:
    m=np.zeros((H*2,W*2),np.uint8); n=0
    for reg in ('North_America','Eurasia','Antarctica','Patagonia'):
        R=rings(f'ice/m/{reg}_{t}.gmt'); n+=len(R)
        if reg=='Antarctica':  # polar: draw in a flat view from below the pole, then unroll
            q=np.zeros((4096,4096),np.uint8); k=4096/2/45
            for hole in (False,True):
                for r,h in R:
                    if h!=hole: continue
                    a=np.array(r); rr=(a[:,1]+90)*k; x=2048+rr*np.sin(np.radians(a[:,0])); y=2048+rr*np.cos(np.radians(a[:,0])); cv2.fillPoly(q,[np.round(np.c_[x,y]*16).astype(np.int32)],0 if h else 255,shift=4)
            q[2048-60:2048+60,2048-60:2048+60]=255
            la=90-(np.arange(H*2)+.5)/(H*2)*180; lo=(np.arange(W*2)+.5)/(W*2)*360-180; rr=np.minimum(44.9,la+90)*k; X=2048+rr[:,None]*np.sin(np.radians(lo))[None]; Y=2048+rr[:,None]*np.cos(np.radians(lo))[None]
            u=cv2.remap(q,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR); u[la>-46]=0; m=np.maximum(m,u)
        else:
            for hole in (False,True):
                for r,h in R:
                    if h!=hole: continue
                    a=np.array(r); x=(a[:,0]+180)/360*W*2; y=(90-a[:,1])/180*H*2; cv2.fillPoly(m,[np.round(np.c_[x,y]*16).astype(np.int32)],0 if h else 255,shift=4)
    b=(m>127).astype(np.uint8); d=cv2.distanceTransform(b,cv2.DIST_L2,5)-cv2.distanceTransform(1-b,cv2.DIST_L2,5); D.append(cv2.resize(d.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)); print(t,n,f'{(b*np.cos(np.radians(90-(np.arange(H*2)+.5)/(H*2)*180))[:,None]).sum()*510.1e6/(b.shape[0]*b.shape[1])*np.pi/2/1e6:.1f} million km2')
D=np.array(D); np.save('ice/sdf.npy',D.astype(np.float16)); age=np.full((H,W),255,np.float32)  # 0..200 = 0..20,000 years ago
for k in range(len(T)-1,0,-1):
    a,b=D[k-1],D[k]; on=(b>0)&(a<=0); f=np.clip((0-a)/np.maximum(1e-6,b-a),0,1); age=np.where(on,(T[k-1]+(T[k]-T[k-1])*f)/100,age); age=np.where((a>0),0 if k==1 else np.minimum(age,T[k-1]/100),age)
cv2.imwrite('ice/age.png',np.clip(np.round(age),0,255).astype(np.uint8)); print(np.histogram(age,bins=[0,1,25,50,75,100,125,150,175,201,256])[0])
v=cv2.applyColorMap(255-np.clip(age*1.2,0,255).astype(np.uint8),cv2.COLORMAP_VIRIDIS); v[age>200]=(60,40,20); cv2.imwrite('ice/show.png',v)
