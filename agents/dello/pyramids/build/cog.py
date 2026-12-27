# read only the piece we need of a big public height map (REMA, Polar Geospatial Center, CC BY 4.0)
import struct,urllib.request,numpy as np,zlib,sys,json,concurrent.futures as F
class Cog:
    def __init__(s,url):
        s.u=url;s.head=s.get(0,1<<18);s.ifd=[]
        b=s.head;s.e='<' if b[:2]==b'II' else '>';big=struct.unpack(s.e+'H',b[2:4])[0]==43
        off=struct.unpack(s.e+('Q' if big else 'I'),b[8:16] if big else b[4:8])[0]
        T={1:'B',2:'c',3:'H',4:'I',5:'II',11:'f',12:'d',16:'Q'}
        while off:
            h=s.at(off,20000);n=struct.unpack(s.e+('Q' if big else 'H'),h[:8 if big else 2])[0];p=8 if big else 2;d={}
            for i in range(n):
                q=h[p:p+(20 if big else 12)];tag,ty=struct.unpack(s.e+'HH',q[:4]);c=struct.unpack(s.e+('Q' if big else 'I'),q[4:12] if big else q[4:8])[0];v=q[12:20] if big else q[8:12]
                f=T.get(ty);p+=20 if big else 12
                if not f: continue
                sz=struct.calcsize(s.e+f)*c;raw=v[:sz] if sz<=len(v) else s.at(struct.unpack(s.e+('Q' if big else 'I'),v)[0],sz)
                d[tag]=raw if ty==2 else struct.unpack(s.e+(f*c if len(f)==1 else 'I'*2*c),raw)
            s.ifd.append(d);off=struct.unpack(s.e+('Q' if big else 'I'),h[p:p+(8 if big else 4)])[0]
    def get(s,a,n): return urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':'bytes=%d-%d'%(a,a+n-1),'User-Agent':'pyramid-map/1.0'}),timeout=30).read()
    def at(s,a,n): return s.head[a:a+n] if a+n<=len(s.head) else s.get(a,n)
    def window(s,k,x0,y0,w,h):
        d=s.ifd[k];tw,th=d[322][0],d[323][0];W,H=d[256][0],d[257][0];nx=(W+tw-1)//tw;out=np.full((h,w),np.nan,'f4');pr=d.get(317,(1,))[0];cp=d[259][0]
        def one(t):
            i=t[1]*nx+t[0];n=d[325][i]
            if not n: return t,None
            r=lzw(s.get(d[324][i],n)) if cp==5 else zlib.decompress(s.get(d[324][i],n))
            if pr==3:
                a=np.frombuffer(r,'u1')[:tw*th*4].reshape(th,tw*4);a=np.cumsum(a,axis=1,dtype='u1').reshape(th,4,tw);return t,np.ascontiguousarray(a.transpose(0,2,1)).view('>f4').reshape(th,tw).astype('f4')
            a=np.frombuffer(r,s.e+'f4')[:tw*th].reshape(th,tw);return t,a
        ts=[(i,j) for j in range(max(0,y0//th),min((H-1)//th,(y0+h-1)//th)+1) for i in range(max(0,x0//tw),min(nx-1,(x0+w-1)//tw)+1)]
        with F.ThreadPoolExecutor(4) as ex:
            for (i,j),a in ex.map(one,ts):
                if a is None: continue
                X,Y=i*tw-x0,j*th-y0;sx,sy=max(0,-X),max(0,-Y);ex_,ey=min(tw,w-X),min(th,h-Y);out[Y+sy:Y+ey,X+sx:X+ex_]=a[sy:ey,sx:ex_]
        return out
def lzw(b):
    out=bytearray();tab=[bytes([i]) for i in range(256)]+[b'',b''];base=tab[:];bits=9;acc=0;nb=0;prev=None
    for c in b:
        acc=(acc<<8)|c;nb+=8
        while nb>=bits:
            k=(acc>>(nb-bits))&((1<<bits)-1);nb-=bits;acc&=(1<<nb)-1
            if k==256: tab=base[:];bits=9;prev=None;continue
            if k==257: return bytes(out)
            if prev is None: s=tab[k]
            else:
                s=tab[k] if k<len(tab) else prev+prev[:1];tab.append(prev+s[:1])
            out+=s;prev=s;l=len(tab)
            bits=12 if l>=2047 else 11 if l>=1023 else 10 if l>=511 else 9
    return bytes(out)
