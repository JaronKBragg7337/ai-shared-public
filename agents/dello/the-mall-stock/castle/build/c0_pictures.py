# pictures drawn for this aisle: a wicker weave and a page of writing (no real words, just a clerk's hand). python c0_pictures.py <folder>
import sys,os,math,random; import numpy as np; from PIL import Image,ImageDraw,ImageFilter
D=sys.argv[1]+'/made/'; os.makedirs(D,exist_ok=True)
N=512; n=4      # n stakes and 2*n rows a tile
y,x=np.mgrid[0:N,0:N]/N; H=np.zeros((N,N)); T=np.ones((N,N)); rng=np.random.default_rng(3)
for r in range(n*2):
    f=y*n*2-r; m=(f>=0)&(f<1); prof=np.sqrt(np.clip(1-(2*f-1)**2,0,1)); over=.5+.5*np.cos(x*n*math.tau/2*2+(r%2)*math.pi); h=prof*(.30+.70*over); H=np.where(m,h,H); T=np.where(m,rng.uniform(.8,1.15),T)
grain=np.array(Image.fromarray((rng.random((N,40))*255).astype(np.uint8)).resize((N,N),Image.BICUBIC))/255
L=np.clip((.16+.84*H)*T*(.80+.35*grain),0,1.2)
c=np.stack([L*.56,L*.40,L*.225],2); im=np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-6),1/2.4)-.055); Image.fromarray((im.clip(0,1)*255).astype(np.uint8)).save(D+'wicker.png')
R=random.Random(4); im=Image.new('RGB',(512,512),(226,209,168)); d=ImageDraw.Draw(im)
for i in range(900): X,Y=R.random()*512,R.random()*512; q=R.random()*10; k=R.randint(-6,5); d.ellipse((X-q,Y-q,X+q,Y+q),fill=(226+k,209+k,168+k))
im=im.filter(ImageFilter.GaussianBlur(5)); d=ImageDraw.Draw(im)
for r in range(15):
    Y=62+r*27; X=54+(74 if r<3 else 0); end=450-(R.random()*60 if r%5==4 else 0)
    while X<end:
        for k in range(R.randint(2,8)):
            h=R.choice([7,7,7,7,14,14,-6]); a=(52,34,24)
            if h>0: d.line((X,Y,X+1,Y-h),fill=a,width=2); d.line((X,Y,X+4,Y-6),fill=a,width=1); d.line((X+4,Y-7,X+5,Y),fill=a,width=2)
            else: d.line((X,Y-7,X-1,Y+6),fill=a,width=2); d.line((X,Y-7,X+5,Y-5),fill=a,width=2); d.line((X+5,Y-6,X+4,Y),fill=a,width=1)
            X+=8
        X+=9
d.rectangle((52,38,112,120),fill=(150,34,30)); d.rectangle((57,43,107,115),outline=(214,170,70),width=2); d.ellipse((66,56,98,100),outline=(236,214,150),width=7); d.line((82,48,82,110),fill=(236,214,150),width=5); im.save(D+'writing.png')
# a plaited rush mat: flat strands over and under, two by two
N=512; n=8; rng=np.random.default_rng(9); y,x=np.mgrid[0:N,0:N]/N; U=x*n; V=y*n; iu=U.astype(int); iv=V.astype(int); fu=U%1; fv=V%1; over=((iu+iv)%4<2); tone=rng.uniform(.75,1.15,(n,n))
g1=np.array(Image.fromarray((rng.random((8,256))*255).astype(np.uint8)).resize((N,N),Image.BICUBIC))/255; g2=np.array(Image.fromarray((rng.random((256,8))*255).astype(np.uint8)).resize((N,N),Image.BICUBIC))/255
a=np.where(over,np.sqrt(np.clip(1-(2*fv-1)**2*.95,0,1)),np.sqrt(np.clip(1-(2*fu-1)**2*.95,0,1))); g=np.where(over,g2,g1); L=(.12+.88*a**.8)*(.66+.5*g)*tone[iv%n,iu%n]
c=np.stack([L*.50,L*.42,L*.19],2); im=np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-6),1/2.4)-.055); Image.fromarray((im.clip(0,1)*255).astype(np.uint8)).save(D+'plait.png')
