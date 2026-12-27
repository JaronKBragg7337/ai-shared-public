import sys,collections;sys.path.insert(0,'../../build');from geo import *
O=load('osm.json','osm2.json','osm3.json');R={k:rect(e) for k,e in O.items()}
def show(b,flt=lambda r,e:True):
    for k,e in sorted(O.items(),key=lambda z:-R[z[0]]['la']):
        r=R[k]
        if b[0]<r['la']<b[2] and b[1]<r['lo']<b[3] and flt(r,e): print('%s|%s|%.5f,%.5f|%.0fx%.0f r%.0f f%.2f|%s'%(k,(e['tags'].get('name:en') or e['tags'].get('name','-'))[:34],r['la'],r['lo'],r['w'],r['d'],r['r'],r['fill'],e['tags'].get('height','')))
print('# EGYPT');show((22,24,32,37))
print('# NURI');show((18.55,31.90,18.58,31.93),lambda r,e:r['w']>9)
print('# KURRU');show((18.40,31.76,18.415,31.78))
print('# BARKAL squares');show((18.525,31.815,18.545,31.830),lambda r,e:7<r['w']<30 and .8<r['w']/max(r['d'],.1)<1.25 and r['fill']>.9 and r['lo']<31.8255)
L=[r for r in R.values() if 16.928<r['la']<16.95 and 33.735<r['lo']<33.765]
print('# MEROE',len(L),collections.Counter((round(r['la'],3),round(r['lo'],3)) for r in L).most_common(12)); print(sorted(round(r['w']) for r in L))
