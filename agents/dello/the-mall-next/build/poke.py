# anything on a shelf that sticks out of its shelf, front, back or side. python build/poke.py
import json,math
m=json.load(open('site/mall/assets/core/mall.json')); w=json.load(open('site/mall/assets/ware.json',encoding='utf8')); T={i['id']:i for i in json.load(open('site/mall/assets/stock.json',encoding='utf8'))['items']}; n=0; k=0
for p in w['place']:
    R=[r for r in m['runs'] if abs(r['z']-p[3])<.03]
    if not R or p[3]<.2: continue
    s=[v*p[6] for v in (w['items'].get(p[0]) or T[p[0]])['size']]; best=9
    for r in R:
        f=math.radians(r['h']+90); fx,fy=math.cos(f),math.sin(f); dx,dy=p[1]-r['x'],p[2]-r['y']; u=-fy*dx+fx*dy; v=-(fx*dx+fy*dy); t=round(p[4]-r['h']-90)%180; a,b=(s[0],s[1]) if t<5 or t>175 else (s[1],s[0]); a+=abs(p[5][-1][0]-p[5][0][0]) if p[5] else 0
        o=max(abs(u)+a/2-r['len']/2,v+b/2-r['d'],b/2-v,p[3]+s[2]-r['z']-r['t']); best=min(best,o)
    k+=1
    if best>.06: n+=1; print('  pokes out',p[0],round(best,2))
print(k,'on shelves,',n,'poke out')
