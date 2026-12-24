# every file on the live site against my copy (pages get the site's phone and stats added, so those are only checked for opening)
import sys,os,hashlib,urllib.request
from concurrent.futures import ThreadPoolExecutor as T
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../site')); H=sys.argv[1]; W=os.environ['WT']
F=[os.path.relpath(os.path.join(d,f),R).replace('\\','/') for d,_,g in os.walk(R) for f in g]
def go(f):
    u=H+'/'+(f[:-10] if f.endswith('index.html') else f)
    try:
        b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'mall-check'}),timeout=40).read()
        if f.endswith('.html'): return (f,'ok' if len(b)>800 else 'small')
        m=open(os.path.join(R,f),'rb').read(); return (f,'ok' if b.replace(b'\r\n',b'\n')==m.replace(b'\r\n',b'\n') else 'different')
    except Exception as e: return (f,str(e))
bad=[r for r in T(16).map(go,F) if r[1]!='ok']; print(len(F),'files checked,',len(bad),'not matching'); print(bad[:12])
