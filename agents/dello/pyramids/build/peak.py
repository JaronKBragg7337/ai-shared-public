import sys;sys.path.insert(0,'../../build');from cog import *
import math
X,Y=-1080909.06,152702.82
c=Cog('https://pgc-opendata-dems.s3.us-west-2.amazonaws.com/rema/mosaics/v2.0/10m/32_20/32_20_10m_v2.0_dem.tif')
for d in c.ifd: print(d[256],d[257],d.get(322),d[259],d.get(317),d.get(33550,'')[:2] if 33550 in d else '',d.get(33922,'')[3:5] if 33922 in d else '')
d=c.ifd[0];px=d[33550][0];x0,y0=d[33922][3],d[33922][4];cx,cy=(X-x0)/px,(y0-Y)/px;print('px',px,'at',cx,cy)
n=600;a=c.window(0,int(cx-n),int(cy-n),2*n,2*n);a[a<-9000]=np.nan;print(np.nanmin(a),np.nanmax(a),np.isnan(a).mean());np.save('peak10.npy',a);json.dump(dict(px=px,cx=cx-int(cx-n),cy=cy-int(cy-n)),open('peak10.json','w'))
from PIL import Image
g=np.gradient(np.nan_to_num(a,nan=np.nanmin(a)),px);l=np.array([-.6,-.5,.62]);nz=1/np.sqrt(g[0]**2+g[1]**2+1);sh=np.clip((-g[1]*l[0]-g[0]*l[1]+l[2])*nz,0,1)
Image.fromarray((sh*255).astype('u1')).save('peak10.png')
