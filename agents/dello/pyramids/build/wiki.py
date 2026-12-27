# facts only (sizes, dates, places): the wording on our cards is our own
import json,sys,urllib.request,urllib.parse,concurrent.futures as F
def api(**k):
    k.update(format='json',formatversion=2); r=urllib.request.Request('https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(k),headers={'User-Agent':'pyramid-map/1.0'}); return json.load(urllib.request.urlopen(r,timeout=25))
P=['List of Egyptian pyramids','List of Mesoamerican pyramids','Nubian pyramids','Chinese pyramids','List of pyramid mausoleums in North America','Ziggurat','List of largest monoliths','Pyramid','List of tallest pyramids','Pyramids of Meroë','Mausoleum of the First Qin Emperor','Triadic pyramid','List of the oldest buildings in the world','Lepsius list of pyramids']
def one(t):
    try:
        d=api(action='query',prop='revisions|coordinates',rvprop='content',rvslots='main',titles=t,redirects=1)['query']['pages'][0]
        return t,d.get('title'),(d.get('revisions') or [{}])[0].get('slots',{}).get('main',{}).get('content','')
    except Exception as e: return t,None,str(e)
with F.ThreadPoolExecutor(3) as x: R=list(x.map(one,P))
json.dump({a:[b,c] for a,b,c in R},open('lists.json','w',encoding='utf8'))
for a,b,c in R: print(a,'->',b,len(c),c.count('{{coord'),c.count('\n|-'))
