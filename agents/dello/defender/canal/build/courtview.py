# out/courtview.png -> the game's a/house/view.webp. The part that would show the inside of our own front wing becomes the wing's stone wall, and the ground goes on to the bottom edge.
import numpy as np
from PIL import Image,ImageFilter
D='C:/Users/lilli/AI-Shared/agents/dello/defender/'; I=np.asarray(Image.open(D+'out/courtview.png').convert('RGB')).astype(np.float32); H,W=I.shape[:2]; O=I.copy()
g=int(H*(9.6+.96-.35)/12.6); band=I[g-70:g-4]                     # grass just above the last row of real ground
for y in range(g-4,H): O[y]=band[(y-g)%len(band) if ((y-g)//len(band))%2==0 else len(band)-1-(y-g)%len(band)]*max(.72,1-(y-g)/900)
x1=int(W*(13-9.4)/26)+2; T=Image.open(D+'site/lab/the-defender-3d/a/house/ashlar.webp').convert('RGB'); m=int(2.88*W/26); t=np.asarray(T.resize((m,m),Image.LANCZOS)).astype(np.float32); ref=I[int(H*.36):int(H*.41),x1+20:x1+120].mean((0,1)); w=np.zeros((H,x1,3),np.float32)
for y in range(H): w[y]=t[y%m][(np.arange(x1)-x1)%m]
w*=ref/t.mean((0,1)); top,bot=int(H*(9.6-8.9)/12.6),int(H*(9.6+.96)/12.6); O[top:bot,:x1]=w[top:bot]; O[:top,:x1]=I[:top,int(W*.3):int(W*.3)+x1]
# the wing's side wall is only built from 4 m up (the hall is behind the rest): carry its stone down to the ground
x2=int(W*.2175)
for x in range(x1,x2):
    f=(x-x1)/(x2-x1); y0=int(H*(.445+.028*f)); b=int(H*(.836-.047*f)); n=int(H*.155)
    for y in range(y0-3,b): k=(y-y0+3)//n; O[y,x]=I[y0-4-n+(y-y0+3)%n,x]*(1-.05*k)
O[bot:,:x2]=O[bot:,x2:2*x2]; q=int(H*.79); O[q:bot,x2-14:x2]=O[q:bot,x2:x2+14]
O=Image.fromarray(O.clip(0,255).astype(np.uint8)); O=O.resize((1536,744),Image.LANCZOS); O.save(D+'site/lab/the-defender-3d/a/house/view.webp',quality=82,method=6); O.save(D+'out/view.jpg',quality=88)
import os; print(os.path.getsize(D+'site/lab/the-defender-3d/a/house/view.webp')//1024,'KB')
