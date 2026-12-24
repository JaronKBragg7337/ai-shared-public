import json,re,collections,subprocess,concurrent.futures as cf
from urllib.parse import urlsplit
R=[json.loads(l) for l in open('sweep.jsonl',encoding='utf8')]; on=collections.defaultdict(list)
for d in R:
    for l in d.get('links',[]):
        if l.startswith('http'): on[l].append(d['u'])
def chk(u):
    a=['curl','-sL','-m','15','-o','NUL','-w','%{http_code} %{url_effective}','-A','Mozilla/5.0 (iPhone; CPU iPhone OS 19_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/19.0 Mobile/15E148 Safari/604.1','-r','0-2000',u]
    o=subprocess.run(a,capture_output=True,text=True).stdout.split(' ',1); return u,o[0],o[-1]
own=[u for u in on if 'heartbeatobservatory.com' in urlsplit(u).netloc]; ext=[u for u in on if u not in own]
seen=collections.Counter(); pick=[]
for u in sorted(ext):
    h=urlsplit(u).netloc; seen[h]+=1
    if seen[h]<=12: pick.append(u)
print('own',len(own),'outside',len(ext),'checking outside',len(pick))
with cf.ThreadPoolExecutor(10) as ex: res=list(ex.map(chk,own+pick))
json.dump(res,open('links.json','w'))
for u,c,e in res:
    if c not in ('200','206'): print(c,u[:130],'<-',', '.join(sorted(set(on[u]))[:3]))
