# coordinates (facts, from Wikipedia/Wikidata) for well-known places by title
import json,sys,urllib.request,urllib.parse
def api(**k):
    k.update(format='json',formatversion=2); r=urllib.request.Request('https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(k),headers={'User-Agent':'pyramid-map/1.0'}); return json.load(urllib.request.urlopen(r,timeout=25))
T=[l.strip() for l in open(sys.argv[1],encoding='utf8') if l.strip()]; out={}
for i in range(0,len(T),45):
    q=api(action='query',prop='coordinates|pageprops',ppprop='wikibase_item',titles='|'.join(T[i:i+45]),redirects=1,colimit=500)['query']
    m={}
    for k in ('normalized','redirects'):
        for x in q.get(k,[]): m[x['from']]=x['to']
    P={p['title']:p for p in q['pages']}
    for t in T[i:i+45]:
        u=t
        while u in m: u=m[u]
        p=P.get(u,{});c=(p.get('coordinates') or [{}])[0]; out[t]=[u,c.get('lat'),c.get('lon'),p.get('pageprops',{}).get('wikibase_item'),p.get('missing',False)]
json.dump(out,open(sys.argv[2],'w',encoding='utf8'),ensure_ascii=False,indent=0)
print(len(out),'asked; no place for:',[k for k,v in out.items() if v[1] is None])
