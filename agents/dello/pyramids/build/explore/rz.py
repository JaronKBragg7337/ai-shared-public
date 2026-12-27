import urllib.request,zipfile,io,sys
class R(io.RawIOBase):
    def __init__(s,u):
        s.u=u;s.p=0; r=urllib.request.Request(u,method='HEAD',headers={'User-Agent':'pyramid-map/1.0'}); q=urllib.request.urlopen(r,timeout=40); s.n=int(q.headers['Content-Length']); s.a=q.headers.get('Accept-Ranges'); s.c={}
    def seekable(s): return True
    def readable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def tell(s): return s.p
    def read(s,n=-1):
        if n<0: n=s.n-s.p
        if n==0: return b''
        e=min(s.n,s.p+n)-1
        if e<s.p: return b''
        B=1<<20
        if n<=B:
            k=s.p//B; out=b''
            while len(out)<e-s.p+1:
                if k not in s.c: s.c[k]=s.get(k*B,min(s.n,(k+1)*B)-1)
                o=max(0,s.p-k*B); out+=s.c[k][o:]; k+=1
            out=out[:e-s.p+1]
        else: out=s.get(s.p,e)
        s.p+=len(out); return out
    def get(s,a,b): return urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':f'bytes={a}-{b}','User-Agent':'pyramid-map/1.0'}),timeout=90).read()
