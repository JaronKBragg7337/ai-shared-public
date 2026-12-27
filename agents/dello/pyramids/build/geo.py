import json,math
def load(*fs):
    O={}
    for f in fs:
        for e in json.load(open(f,encoding='utf8'))['elements']: O[e['type'][0]+str(e['id'])]=e
    return O
def ring(e):
    if e['type']=='way': return [(p['lat'],p['lon']) for p in e.get('geometry',[]) if p]
    if e['type']=='relation': return [(p['lat'],p['lon']) for m in e.get('members',[]) if m.get('role') in('outer','outline','') for p in m.get('geometry',[]) or [] if p]
    return [(e['lat'],e['lon'])]
def rect(e):
    # smallest rectangle around the outline: middle, width, depth (m), turn from north (deg, clockwise, 0-90)
    P=ring(e)
    if not P: b=e['bounds'];P=[(b['minlat'],b['minlon']),(b['minlat'],b['maxlon']),(b['maxlat'],b['maxlon']),(b['maxlat'],b['minlon'])]
    la0=sum(p[0] for p in P)/len(P);lo0=sum(p[1] for p in P)/len(P);kx=111320*math.cos(math.radians(la0));ky=110950
    Q=[((o-lo0)*kx,(a-la0)*ky) for a,o in P]
    if len(Q)<3: return dict(la=la0,lo=lo0,w=0,d=0,r=0,fill=0)
    best=None
    for t in range(0,180):
        a=math.radians(t/2);c,s=math.cos(a),math.sin(a);X=[x*c-y*s for x,y in Q];Y=[x*s+y*c for x,y in Q];w,d=max(X)-min(X),max(Y)-min(Y)
        if best is None or w*d<best[0]-1e-6: best=(w*d,t/2,w,d,(max(X)+min(X))/2,(max(Y)+min(Y))/2)
    A,t,w,d,mx,my=best;a=math.radians(t);c,s=math.cos(a),math.sin(a);x=mx*c+my*s;y=-mx*s+my*c
    ar=abs(sum(Q[i][0]*Q[(i+1)%len(Q)][1]-Q[(i+1)%len(Q)][0]*Q[i][1] for i in range(len(Q))))/2
    return dict(la=la0+y/ky,lo=lo0+x/kx,w=w,d=d,r=t,fill=ar/A if A else 0)
