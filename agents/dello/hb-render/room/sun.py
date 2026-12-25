import numpy as np,sys
def hdr(p):
    b=open(p,'rb').read(); i=b.index(b'\n\n')+2; j=b.index(b'\n',i); r=b[i:j].split(); H,W=int(r[1]),int(r[3]); d=np.frombuffer(b,np.uint8)[j+1:]; o=np.zeros((H,W,4),np.uint8); k=0
    for y in range(H):
        k+=4
        for c in range(4):
            x=0
            while x<W:
                n=int(d[k]); k+=1
                if n>128: o[y,x:x+n-128,c]=d[k]; k+=1; x+=n-128
                else: o[y,x:x+n,c]=d[k:k+n]; k+=n; x+=n
    return o[...,:3]*np.ldexp(1.,o[...,3].astype(int)-136)[...,None]
for n in sys.argv[1:]:
    a=hdr('assets/hdri/'+n+'.hdr'); H,W=a.shape[:2]; L=a@[.2126,.7152,.0722]; y,x=np.unravel_index(L.argmax(),L.shape); th=(y+.5)/H*np.pi; dw=2*np.pi*np.pi/W/H*np.sin((np.arange(H)+.5)/H*np.pi)[:,None]; m=L>L.max()*.1; up=np.cos((np.arange(H)+.5)/H*np.pi)[:,None]
    sky=(a*(dw*(up>0)*~m)[...,None]).sum((0,1))/(2*np.pi); sun=(a*(dw*m)[...,None]).sum((0,1)); print(n,W,H,'sun u',round((x+.5)/W,4),'elev',round(90-np.degrees(th),1),'peak',int(L.max()),'sun irradiance',sun.round(2),'mean sky',sky.round(3))
