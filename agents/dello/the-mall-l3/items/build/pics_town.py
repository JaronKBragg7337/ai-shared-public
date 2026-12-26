# pictures for the Canal Street buildings: old painted wall signs on brick, silo concrete, a checker floor, bark, leaves.   python pics_town.py <tmp>
import sys,json,numpy as np; from PIL import Image,ImageDraw,ImageFilter
T=sys.argv[1]+'/'; TX='C:/Users/lilli/AI-Shared/agents/dello/defender/canal/tex/'; WEB='C:/Users/lilli/AI-Shared/agents/dello/defender/site/lab/the-defender-3d/a/canal/'; r=np.random.default_rng(5)
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); srg=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,1e-6,None)**(1/2.4)-.055)
save=lambda a,n:Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(T+n)
def noise(w,h,fx,fy,o=1): 
    a=np.zeros((h,w),np.float32); s=0
    for k in range(o): g=Image.fromarray((r.random((max(2,int(fy*2**k)),max(2,int(fx*2**k))))*255).astype(np.uint8)).resize((w,h),Image.BICUBIC); a+=np.asarray(g,np.float32)/255/2**k; s+=1/2**k
    return a/s
more=Image.open(TX+'more.png').convert('RGBA'); MR=json.load(open(TX+'more.json'))['R']
def ghost(n,name,x0,x1,z0,z1,tint,tile=1.15,W=1600,k=1.15):
    """an old painted sign soaked into the bricks it was painted on"""
    H=round(W*(z1-z0)/(x1-x0)); b=lin(np.asarray(Image.open(WEB+'brick.webp').convert('RGB'),np.float32)/255); h,w=b.shape[:2]; X=((x0+(np.arange(W)+.5)/W*(x1-x0))/tile%1*w).astype(int); Z=((1-(z1-(np.arange(H)+.5)/H*(z1-z0))/tile%1)*h).astype(int)%h; wall=b[Z][:,X]*np.array(tint)
    x,y,ww,hh=MR[n]; g=np.asarray(more.crop((x,y,x+ww,y+hh)).resize((W,H),Image.LANCZOS),np.float32)/255; m=wall.mean(2,keepdims=True)/wall.mean(); a=np.clip(g[...,3:]*.95,0,1)*np.clip(.55+.5*m,0,1); col=lin(g[...,:3])*2.1*(.55+.5*m); save(srg(wall*(1-a)+col*a),name)
ghost('ghost2','ghost_hotel.png',5.3,13.0,1.35,3.6,(.82,.47,.41))
# silo concrete: poured in rings about a metre high, with rain streaks. 4 m wide, 8 m tall, wraps round
W,H=1024,2048; a=.52+.10*(noise(W,H,6,10,5)-.5)+.05*(noise(W,H,200,400,2)-.5); st=noise(W,H,90,2,2); st=np.clip((st-.55)*3,0,1); fall=np.linspace(0,1,H)[:,None]; a-=.10*st*(.35+.65*noise(W,H,8,3,2))
for i in range(8): y=int((i+.5)*H/8); d=np.abs(np.arange(H)-y)[:,None]; a-=.13*np.exp(-(d/2.2)**2); a-=.045*np.exp(-np.clip(np.arange(H)-y,0,None)/45.)[:,None]*(np.arange(H)[:,None]>=y)*noise(W,H,40,1); a+=.02*r.normal()*(np.floor((np.arange(H)[:,None]+H/16)/(H/8))==i+.0)
k=64; w=np.linspace(0,1,k)[None,:]; a[:,:k]=a[:,:k]*w+a[:,-k:][:,::-1]*(1-w); save(np.stack([a*1.03,a*.985,a*.90],-1),'silo.png')
# plain wall concrete, 4 m square, in board marks
n=1024; a=.60+.09*(noise(n,n,5,5,5)-.5)+.04*(noise(n,n,300,300)-.5); 
for i in range(4): y=int((i+.5)*n/4); a[y-1:y+2]-=.09; x=int((i+.5)*n/4); a[:,x-1:x+1]-=.05
st=np.clip((noise(n,n,70,2,2)-.55)*3,0,1); a-=.07*st; save(np.stack([a*1.03,a*.97,a*.85],-1),'elev.png')
# checker floor for the barber, 1.2 m square, 4 x 4 tiles
n=512; g=(np.indices((n,n))//(n//4)).sum(0)%2; v=noise(n,n,30,30,3)-.5; a=np.where(g[...,None]==1,np.array([.80,.77,.70]),np.array([.16,.15,.15]))+v[...,None]*.05; e=(np.arange(n)%(n//4)); ln=(e<2)|(e>n//4-3); a[ln]*=.7; a[:,ln]*=.7; save(a,'checker.png')
# warm shop boards, 1.2 m, eight boards
a=np.zeros((n,n,3)); bw=n//8
for i in range(8): c=np.array([.40,.25,.145])*(.86+.28*r.random()); g=noise(bw,n,4,60,3).T if False else np.asarray(Image.fromarray((noise(n,bw,5,14,3)*255).astype(np.uint8)),np.float32)/255; a[i*bw:(i+1)*bw]=c*(.78+.44*g[...,None]); a[i*bw:i*bw+2]*=.45
save(a,'boards.png')
# bark
n=512; b=noise(n,n,60,7,3); c=noise(n,n,24,5,3); a=.25+.42*b-.22*np.clip((c-.52)*5,0,1); save(np.stack([a*1.0,a*.88,a*.74],-1),'bark_t.png')
for p in('ghost_hotel','silo','elev','checker','boards','bark_t'): print(p,Image.open(T+p+'.png').size)
s=Image.new('RGB',(1500,900),(40,40,40)); s.paste(Image.open(T+'ghost_hotel.png').resize((1000,292)),(0,0)); s.paste(Image.open(T+'silo.png').resize((300,600)),(0,300)); s.paste(Image.open(T+'elev.png').resize((300,300)),(310,300)); s.paste(Image.open(T+'checker.png').resize((280,280)),(620,300)); s.paste(Image.open(T+'boards.png').resize((280,280)),(910,300)); s.paste(Image.open(T+'bark_t.png').resize((280,280)),(1200,300)); s.paste(Image.open(WEB+'walk.webp').resize((280,280)),(310,610)); s.paste(Image.open(WEB+'ashlar.webp').resize((280,280)),(620,610)); s.paste(Image.open(WEB+'brick.webp').resize((280,280)),(910,610)); s.paste(Image.open(WEB+'asphalt.webp').resize((280,280)),(1200,610)); s.save(T+'v_town.jpg',quality=88)

# bark_t is then blended with itself shifted by half (a crossfade) so it repeats up the trunk without a ring; done once by hand in tree run t12
