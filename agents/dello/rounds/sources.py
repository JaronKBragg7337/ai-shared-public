"""Do the news show's source links open?  python sources.py <days>   reads news/episodes, asks each address once, changes nothing"""
import json,glob,os,re,subprocess,sys,collections,concurrent.futures as cf
W='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-truck/news/episodes/'; A='Mozilla/5.0 (iPhone; CPU iPhone OS 19_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/19.0 Mobile/15E148 Safari/604.1'
F=sorted(f for f in glob.glob(W+'20*.json') if re.search(r'\d{4}-\d\d-\d\d\.json$',f))[-int(sys.argv[1]):]; use=collections.defaultdict(list); bad=[]
for f in F:
    d=json.load(open(f,encoding='utf8'))
    for s in d.get('segments',[]):
        n=[x for x in (s.get('sources') or []) if x.get('url')]
        for x in n: use[x['url']].append((os.path.basename(f)[:10],s.get('id'),x.get('name'),len(n)))
def g(u):
    if not re.match(r'https?://\S+$',u): return u,'not an address',''
    o=subprocess.run(['curl','-sL','-m','18','-A',A,'-r','0-60000','-w','\n%{http_code} %{url_effective}',u],capture_output=True).stdout.decode('utf8','replace'); t=re.search(r'<title[^>]*>([^<]{0,90})',o); return u,o.rsplit('\n',1)[1][:3],(t.group(1).strip() if t else '')
with cf.ThreadPoolExecutor(12) as ex: R=list(ex.map(g,use))
json.dump(R,open('sources.json','w')); print(len(F),'shows',F[0][-15:-5],'to',F[-1][-15:-5],'|',len(R),'different source links |',dict(collections.Counter(c for _,c,_ in R)))
for u,c,t in R:
    if c in('404','410','000','not an address'): print(c,use[u][0][0],use[u][0][1],'(only source)' if use[u][0][3]==1 else 'of %d'%use[u][0][3],u[:140])
