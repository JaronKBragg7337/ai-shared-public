# what the second copy adds for each place: which drifting piece it sits on, and how fast the ground moves (mm a year east, north)
import json,numpy as np,cv2,pickle,urllib.request,io,concurrent.futures as cf
OUT='C:/Users/lilli/AI-Shared/agents/dello/pyramids/site/lab/pyramids/explore/'
d=json.load(open('C:/Users/lilli/AI-Shared/agents/dello/pyramids/site/lab/pyramids/data.json',encoding='utf8')); P=d['list']+d['old']
ids=cv2.imread('plates/ids.png',0); H,W=ids.shape; grp,Q,T=pickle.load(open('plates/grp.pkl','rb')); pb=json.load(open('pb.json'))
as_=np.radians(1/3.6e6)  # thousandths of an arc second
I={'AM':(-.131,-.551,.837),'AN':(-.269,-.312,.678),'AR':(1.129,-.146,1.438),'AU':(1.487,1.175,1.223),'CA':(.207,-1.422,.726),'EU':(-.085,-.519,.753),'IN':(1.137,.013,1.444),'NZ':(-.327,-1.561,1.605),'NA':(.045,-.666,-.098),'AF':(.090,-.585,.717),'PA':(-.404,1.021,-2.154),'SA':(-.261,-.282,-.157),'SO':(-.081,-.719,.864)}  # ITRF2020 plate motion model
M={'SU':(50.06,-95.02,.337),'YA':(63.03,-116.62,.334),'AS':(19.43,122.87,.124),'AP':(-6.58,-83.98,.488),'AT':(40.11,26.66,1.210),'ND':(17.73,-122.68,.116),'ON':(36.12,137.92,2.539),'TO':(25.87,4.48,8.942)}  # NNR-MORVEL56 (lat, lon, degrees per million years)
w={k:np.array(v)*as_ for k,v in I.items()}
for k,(la,lo,r) in M.items(): a,o=np.radians([la,lo]); w[k]=np.array([np.cos(a)*np.cos(o),np.cos(a)*np.sin(o),np.sin(a)])*np.radians(r)/1e6
def inside(x,y,R):
    c=False
    for i in range(len(R)):
        a,b=R[i-1],R[i]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
ex={}; no=[]
for p in P:
    k=next(f['properties']['Code'] for f in pb['features'] if any(inside(p['lo'],p['la'],q[0]) for q in ([f['geometry']['coordinates']] if f['geometry']['type']=='Polygon' else f['geometry']['coordinates'])))
    a,o=np.radians([p['la'],p['lo']]); r=6371000*np.array([np.cos(a)*np.cos(o),np.cos(a)*np.sin(o),np.sin(a)]); v=np.cross(w[k],r)*1000; e=v@[-np.sin(o),np.cos(o),0]; n=v@[-np.sin(a)*np.cos(o),-np.sin(a)*np.sin(o),np.cos(a)]
    x=int((p['lo']+180)/360*W)%W; y=int((90-p['la'])/180*H); g=int(ids[y,x])
    if not g:
        for rr in range(2,14,2):
            s=ids[y-rr:y+rr+1,max(0,x-rr):x+rr+1]; s=s[s>0]
            if len(s): g=int(np.bincount(s).argmax()); break
    if not g: no.append(p['id'])
    ex[p['id']]=[g,round(float(e),1),round(float(n),1)]
print('no continent under',no); 
for i in ('khufu','antarctic','yonaguni','shasta','tikal1','sun','o-easter-island-statues','taharqa'): print(i,ex.get(i))
# the drifting pieces: 2 degree squares, one row per square and piece
N=180;c=W//N; cells=[]
for j in range(N//2):
    for i in range(N):
        s=ids[int(j*W/N):int(np.ceil((j+1)*W/N)),int(i*W/N):int(np.ceil((i+1)*W/N))]
        for g in np.unique(s):
            if g: cells+= [i,j,int(g)]
np.array(cells,np.uint8).tofile(OUT+'img/cells.bin'); print('squares',len(cells)//3)
mv=json.load(open('plates/move.json')); json.dump({'places':ex,'T':mv['T'],'move':[[a,q] for _,a,q in mv['g']]},open(OUT+'extra.json','w'),separators=(',',':'))
cv2.imwrite(OUT+'img/pieces.png',ids,[cv2.IMWRITE_PNG_COMPRESSION,9])
# low land that isn't ocean (Caspian, Dead Sea), so the ice age doesn't paint it
def tile(a):
    x,y=a; return x,y,cv2.imdecode(np.frombuffer(urllib.request.urlopen(urllib.request.Request(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/4/{x}/{y}.png',headers={'User-Agent':'pyramid-map/1.0'}),timeout=40).read(),np.uint8),cv2.IMREAD_COLOR)
E=np.zeros((4096,4096),np.float32)
with cf.ThreadPoolExecutor(16) as X:
    for x,y,im in X.map(tile,[(x,y) for x in range(16) for y in range(16)]): im=im.astype(np.float32); E[y*256:y*256+256,x*256:x*256+256]=im[:,:,2]*256+im[:,:,1]+im[:,:,0]/256-32768
la=np.radians(90-(np.arange(1024)+.5)/1024*180); my=(.5-np.log((1+np.sin(la))/(1-np.sin(la)))/(4*np.pi))*4096; mx=(np.arange(2048)+.5)*2
Z=cv2.remap(E,np.broadcast_to(mx[None].astype(np.float32),(1024,2048)).copy(),np.clip(np.broadcast_to(my[:,None].astype(np.float32),(1024,2048)),0,4095).copy(),cv2.INTER_LINEAR)
n,lab=cv2.connectedComponents((Z<0).astype(np.uint8),connectivity=8); big=np.bincount(lab[Z<0].ravel()).argmax(); inland=((Z<0)&(lab!=big)&(np.abs(la)[:,None]<np.radians(66))).astype(np.uint8)*255; inland=cv2.dilate(inland,np.ones((3,3),np.uint8)); print('inland share',(inland>0).mean())
age=cv2.imread('ice/age.png',0); cv2.imwrite(OUT+'img/ice.png',np.dstack([np.zeros_like(age),inland,age]),[cv2.IMWRITE_PNG_COMPRESSION,9])
LANDS={'Africa':(4,21),'Europe':(50,18),'Asia':(62,100),'India':(21,78),'Australia':(-25,134),'Antarctica':(-80,70),'North America':(48,-100),'South America':(-10,-57),'Greenland':(72,-40),'Arabia':(23,46),'Mexico':(23.5,-102),'China':(31,110),'Madagascar':(-19,46.7)}
f=OUT+'extra.json'; j=json.load(open(f)); j['lands']={k:[la,lo,int(ids[int((90-la)/180*H),int((lo+180)/360*W)])] for k,(la,lo) in LANDS.items()}; print(j['lands']); json.dump(j,open(f,'w'),separators=(',',':'))
