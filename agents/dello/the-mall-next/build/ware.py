# Packs everything from the six helpers onto the warehouse's shelves and floor, by real size.
#   python build/ware.py [mall.json] [--try]        --try: made-up items and a report only, nothing written
# in : ../the-mall-stock/<job>/stock/*.json + build/meta/*.json, mall.json "runs" and "bays"
# out: site/mall/assets/ware.json {items, place:[[id,x,y,z,heading,copies|0,scale,pose]], solid:[...]}
import json,glob,os,re,sys,math,random
from credit_fix import fix
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H); C=R+'/site/mall/assets/'; TRY='--try' in sys.argv; A=[a for a in sys.argv[1:] if not a.startswith('--')]
info=json.load(open(A[0] if A else C+'core/mall.json',encoding='utf8')); RUN=[dict(r,h=r['h']+90) for r in info.get('runs',[])]; BAY=[dict(b,h=b['h']+90) for b in info.get('bays',[])]      # from here on h = the way the front faces
JOBS='castle ships inside streets fair motors'.split(); IT={}
_s=json.load(open(C+'stock.json',encoding='utf8')); _sl=info['slots']; SHOWN={i for p in _s['place'] for i in ([p[1]] if isinstance(p[1],str) else [])}|{f[1] for f in _s['free']}
# streaky roofs and smeared signs: these wait until they are made again
HOLD=set()
NO2=open(R+'/build/NO2').read().split() if os.path.exists(R+'/build/NO2') else []      # helpers whose second list is not finished yet
def items():
    for j in JOBS:
        B=R+'/../the-mall-stock/'+j; meta={os.path.basename(f)[:-5]:json.load(open(f)) for f in glob.glob(B+'/build/meta/*.json')}
        for f in sorted(g for g in glob.glob(B+'/stock/*.json') if not(g.endswith('2.json') and j in NO2)):
            if f.endswith(('fixes.json','moving.json')): continue      # better versions of things that already stand in the shops
            for q in json.load(open(f,encoding='utf8')):
                if q['id'] in HOLD: continue
                m=meta.get(q.get('model') or q['id'])
                if not m: print('  no model yet:',q['id']); continue
                q['size']=[round(v,3) for v in m['size']]; q['job']=j; q['ar']=1; q['shop']=q.get('shop') or j; q.setdefault('kind','thing')
                if q['shop'] not in JOBS+['backlot']:               # Christmas things stand in Seasons; the ones with no room there come here
                    if q['id'] in SHOWN: continue
                    q['shop']=j
                if q.get('spot')=='lot': q['shop']='backlot'
                if q['kind']=='ride' and not q.get('ride'): q['kind']='attraction'          # 'ride' in the mall = you can hop on it
                IT[q['id']]=q
if TRY:
    random.seed(4)
    for j in JOBS:
        for n in range(60):
            b=random.random(); s=[random.uniform(.12,.5) for _ in 'abc'] if b<.55 else [random.uniform(.5,1.3),random.uniform(.4,.8),random.uniform(.5,1.7)] if b<.85 else [random.uniform(1.5,2.6),random.uniform(1,2.6),random.uniform(1,3)]
            IT[f'{j}-{n}']=dict(id=f'{j}-{n}',shop=j,world='W%d'%(n//9),size=[round(v,3) for v in s],kind='thing')
    if not RUN:
        for a,j in enumerate(JOBS):
            ox=(a//2)*17; oy=(a%2)*16
            for r in range(6):
                for z,t in((.35,.62),(1.05,.62),(1.75,1.0)): RUN.append(dict(s=j,x=ox+2+r*2.4,y=oy+1+(r%2)*5,z=z,h=-90,len=2.4,d=.7,t=t))
            for r in range(6): BAY.append(dict(s=j,x=ox+2+r*2.6,y=oy+11,z=0,h=-90,w=2.4,d=2.6,t=4))
            BAY.append(dict(s=j,x=ox+8,y=oy+14.5,z=0,h=-90,w=7,d=3.6,t=5))
        for w,d in((12,12),(16,16),(28,14),(8,8),(5,5),(5,5)): BAY.append(dict(s='backlot',x=random.uniform(0,40),y=-30,z=0,h=-90,w=w,d=d,t=99))
else: items()
# what already stands in the shops belongs here too, next to the rest of its world, where there is room
AISLE={'/lab/kingdom/':'castle','/games/the-cosmos/':'ships','/lab/syl/':'ships','/games/corner-cafe/':'inside','/games/turkey-trouble/':'fair','/games/last-light/':'motors','/render/':'motors','/road/':'motors'}
for q in json.load(open(C+'stock.json',encoding='utf8'))['items']:
    a=next((v for k,v in AISLE.items() if (q.get('from_url') or '').startswith(k)),None)
    if a and q['id'] not in IT and q.get('kind') not in('person','link') and max(q['size'])<7: IT[q['id']]={**q,'shop':a,'world':q.get('from') or '','old':1}
# things made for a newer floor that are too big for any shop there: they stand here as a model, and the download is full size
_p=json.load(open(H+'/pins.json',encoding='utf8'))['slots']; _in={i for v in _p.values() for i in v if i}
for f in glob.glob(R+'/stock/l[0-9]*.json'):
    for q in json.load(open(f,encoding='utf8')):
        if q['id'] in _in or q['id'] in IT: continue
        m=json.load(open(H+'/meta/%s.json'%q['id'])); IT[q['id']]=dict(q,size=[round(v,3) for v in m['size']],ar=1,shop='fair',job='fair',world=q.get('from') or '',listed=1)
place=[]; solid=[]; left=[]; G=.10
YA=math.radians(info['ware']['a']-90) if 'ware' in info else 0
def yard(x,y): return round(x*math.cos(YA)-y*math.sin(YA),3),round(x*math.sin(YA)+y*math.cos(YA),3)
FAIR={'parkworks-carousel':(-10,102,0),'parkworks-coaster':(-29.9,102,0),'parkworks-sky-wheel':(-4.5,121,0),'cosmos-courier-real':(-24.7,121.2,90),'parkworks-drop-tower':(6.1,100.6,0),'parkworks-pirate-ship':(9.35,88.3,180)}
YB=[(-32.35,88.2,7.4,7.4),(-24.4,88.2,5,5),(4.7,110.4,5,5),(-34.7,112.6,5,4.6)]
if not TRY: BAY=[b for b in BAY if b['s']!='backlot']+[dict(s='backlot',x=yard(x,y)[0],y=yard(x,y)[1],z=-.05,h=info['ware']['a']+180,w=w,d=d,t=30) for x,y,w,d in YB]

def at(b,u,v):                                     # u along the front (right as you face it), v into the shelf, from the middle of the front edge
    a=math.radians(b['h']); fx,fy=math.cos(a),math.sin(a); return round(b['x']-fy*u-fx*v,3),round(b['y']+fx*u-fy*v,3)
def put(b,i,x,y,z,copies=0,k=1,turn=0): place.append([i,x,y,round(z,3),round(b['h']+turn,1),copies,k,IT[i].get('pose') or 0])
LIVE=re.compile(r'(^|-)(ox|ewe|sow|goat|hen|horse|dog|cat|cow|deer|crew|suit|robot|king|marshal|chancellor)(-|$)')
def live(q): return q.get('kind')=='person' or bool(LIVE.search(q['id'])) and 'model' not in q['id'] and max(q['size'])<3.6      # people and animals are never shrunk while there is floor
def big(q): w,d,h=q['size']; return max(w,d)>1.45 or h>1.25 or q.get('spot') in('floor','lot') or q.get('kind') in('person','ride','attraction')
def rows(b,Q,gap):                                 # rows of things on one piece of floor, tallest at the back
    out=[]; y=gap/2; Q=sorted(Q,key=lambda q:(-q['size'][2],-q['size'][1])); row=[]; w=0
    for q in Q:
        s=q['size']
        if row and w+s[0]+gap>b['w']: out.append(row); row=[]; w=0
        if s[0]+gap*.3>b['w']: return None
        row.append(q); w+=s[0]+gap
    if row: out.append(row)
    dep=[max(q['size'][1] for q in r)+gap for r in out]
    return (out,dep) if sum(dep)<=b['d']+gap*.6 and all(q['size'][2]<b['t'] for q in Q) else None
def floor(j,Q):
    B=[dict(b,has=[]) for b in BAY if b['s']==j]; gap=.38 if j!='backlot' else 1.3
    over=[]
    for q in sorted(Q,key=lambda q:(q.get('old',0),not live(q),-q.get('big1',0),-q['size'][0]*q['size'][1])):
        c=[]; T=[q]+([{**q,'size':[q['size'][1],q['size'][0],q['size'][2]],'turn':90}] if j=='backlot' or q['size'][1]>q['size'][0]*1.6 or q['size'][0]>q['size'][1]*1.6 and q.get('kind') in('vehicle','ship') else [])
        for n,b in enumerate(B):
          for m,q in enumerate(T):
            if rows(b,b['has']+[q],gap) is None: continue
            same=any(o.get('world')==q.get('world') for o in b['has']); area=b['w']*b['d']; c.append(((not b['has'])*area*.35+(0 if same or not b['has'] else 6)+area*.05+m*.5,n,m))
        if not c:
            if not q.get('old'): over.append(T[0])        # as it was, not the turned try
            continue
        _,n,m=min(c); B[n]['has'].append(T[m])
    for b in B:
        if not b['has']: continue
        rw,dep=rows(b,b['has'],gap); slack=max(0,b['d']-sum(dep))/len(rw); v=b['d']/2       # bays are given by their middle
        for r,dd in zip(rw,dep):
            v-=(dd+slack)/2; W=sum(q['size'][0] for q in r); g=(b['w']-W)/len(r); u=-b['w']/2
            for q in r:
                u+=g/2+q['size'][0]/2; x,y=at(b,u,v); put(b,q['id'],x,y,b['z'],turn=q.get('turn',0)); u+=q['size'][0]/2+g/2
            v-=(dd+slack)/2
    return over
def shelves(j,Q):
    K={}
    for r in RUN:
        if r['s']==j: K.setdefault((round(r['x'],2),round(r['y'],2),r['h']),[]).append(dict(r,has=[]))
    racks=[sorted(v,key=lambda r:r['z']) for v in K.values()]
    W={}
    for q in Q: W.setdefault(q.get('world') or '',[]).append(q)
    need=lambda L:sum(q['size'][0]+G for q in L); order=sorted(W,key=lambda w:-need(W[w])); total=sum(r['len'] for k in racks for r in k); use=need(Q)
    room=lambda r:r['len']-sum(q['size'][0]+G for q in r['has'])
    want=lambda r,q:abs(r['z']+q['size'][2]/2-(1.35 if max(q['size'])<.45 else .75))
    def go(L,racks,cap):                           # each world gets its own stretch of racks before anything overflows
        rest=[]
        for q in sorted(L,key=lambda q:(q.get('old',0),-q['size'][2]*q['size'][0])):
            w,d,h=q['size']; c=[(want(r,q)+(.0 if len(r['has'])<4 else .15),n,m) for n,k in enumerate(racks) for m,r in enumerate(k) if room(r)>=w+G and d<=r['d']*1.05 and h<=r['t']*.98 and (r['len']-room(r)+w+G)<=r['len']*cap]
            if c: _,n,m=min(c); racks[n][m]['has'].append(q)
            else: rest.append(q)
        return rest
    fill=min(1,use/max(total,.1)*1.35+.12); i=0; over=[]
    for w in order:
        n=max(1,math.ceil(need(W[w])/max(total*fill,.1)*len(racks)-.15)); over+=go(W[w],racks[i:i+n] or racks[-1:],1); i+=n
    over=go(over,racks,1)
    over=go([model(q,j) if not q.get('k') else q for q in over],racks,1)
    over=[dict(q,_o=(q['size'],q.get('k',1))) for q in over]
    for sc in(.85,.7,.55):                                                                 # still no room: the same thing as a smaller model, never under about half
        if over: over=go([dict(q,size=[v*sc for v in q['_o'][0]],k=round(q['_o'][1]*sc,3),one=1) for q in over],racks,1)
    for q in over:
        if not q.get('old'): left.append((j,q['id'],q['size'],'shelf'))
    for k in racks:
        for r in k:
            if not r['has']: continue
            L=r['has']; L=sorted(L,key=lambda q:q['size'][2]); L=L[::2]+L[1::2][::-1]      # tall in the middle
            spare=r['len']-sum(q['size'][0]+G for q in L); n={q['id']:1 for q in L}
            for q in sorted(L,key=lambda q:q['size'][0]):                                   # small things stand in twos and threes when there is room
                w=q['size'][0]
                while w<.55 and n[q['id']]<(4 if w<.3 else 3) and spare>w+.12*len(L) and q.get('one')is None and q.get('kind')!='person': n[q['id']]+=1; spare-=w*1.12
            g=max(0,spare)/len(L); u=-r['len']/2
            for q in L:
                w,d,h=q['size']; m=n[q['id']]; tw=w+(m-1)*w*1.12; u+=G/2+g/2+tw/2; x,y=at(r,u,max(d/2+.04,min(r['d']*.5,d/2+.10))); put(r,q['id'],x,y,r['z'],[[round((a-(m-1)/2)*w*1.12,3),0,0] for a in range(m)] if m>1 else 0,q.get('k',1),q.get('turn',0)); u+=tw/2+G/2+g/2
def model(q,j,cap=1.5):                                    # as big as it can be on a shelf, never more than one per shelf's length
    w,d,h=q['size']; t=90 if d>w*1.2 else 0; w,d=(d,w) if t else (w,d); k=min(1,cap/w,.62/d,.93/h); k=round(k,3) if k>.5 else round(1/math.ceil(1/k),3)
    return {**q,'size':[w*k,d*k,h*k],'k':k,'turn':t,'one':1,'model_of':j}
# the back lot takes the big rides, then the biggest things that belong outdoors and found no floor in their own district, at real size
RES={}
for j in JOBS:
    Q=[q for q in IT.values() if q['shop']==j]; R_=[r for r in RUN if r['s']==j]
    fits=lambda q:q.get('kind') not in('ride','attraction') and q.get('spot')!='lot' and any(q['size'][0]+G<=r['len'] and q['size'][1]<=r['d']*1.05 and q['size'][2]<=r['t']*.98 for r in R_)
    s=[q for q in Q if fits(q)]; f=[q for q in Q if q not in s]; RES[j]=(Q,R_,s,f,floor(j,f))
OUT=lambda q:q['job']!='inside' and q.get('kind') not in('food','furniture','model') and max(q['size'])>2.2 and not re.search('model$',q['id'])
for i,(x,y,t) in FAIR.items():
    if i in IT: X,Y=yard(x,y); place.append([i,X,Y,-.05,round((info['ware']['a']+180+t)%360,1),0,1,IT[i].get('pose') or 0])
own=[q for q in IT.values() if q['shop']=='backlot' and q['id'] not in FAIR]; ex=[q for j in JOBS for q in RES[j][4] if OUT(q)]; o=floor('backlot',[dict(q,big1=1) for q in own]+ex)
lo={q['id'] for q in o}; print(f"backlot  {len(own)} things and {len(ex)} from the districts; {len(own)-len([q for q in own if q['id'] in lo])}+{len(ex)-len([q for q in ex if q['id'] in lo])} at real size outside")
for j in JOBS:
    Q,R_,s,f,ov=RES[j]; gone={q['id'] for q in ex}-lo; o=[q for q in ov if q['id'] not in gone]+[q for q in own if q['id'] in lo and q['job']==j]; n0,l0=len(place),len(left)
    for cap,old in[(c,o_) for c in(1.5,1.2,1.0,.8,.62,.5) for o_ in(1,0)]:      # second copies of shop things give way before anything has to shrink
        del place[n0:]; del left[l0:]; m=[model(q,j,cap) for q in o]; s_=[q for q in s if old or not q.get('old')]; shelves(j,s_+m)
        if len(left)==l0: break
    s=s_
    print(f"{j:8} {len(Q):3} things ({len([q for q in Q if q.get('old')])} from the shops): {len(f)-len(ov)} on the floor, {len(s)} on shelves, {len(m)} as models up to {cap} m · shelf {sum(q['size'][0]+G for q in s+m):.0f} of {sum(r['len'] for r in R_):.0f} m")
for l in left: print('  NO ROOM',l)
# nothing may stand inside something else: neighbours that would touch are made a little smaller
def touch():
    P=[(p,IT[p[0]]['size']) for p in place]; L=[]
    for a in range(len(P)):
        for b in range(a+1,len(P)):
            (p,s),(q,t)=P[a],P[b]
            if abs(p[3]-q[3])>.05 or p[5] or q[5] or math.hypot(p[1]-q[1],p[2]-q[2])>6 or abs((p[4]-q[4]+45)%90-45)>1: continue
            s=[v*p[6] for v in s]; t=[v*q[6] for v in t]; a1=math.radians(p[4]); dx,dy=q[1]-p[1],q[2]-p[2]; u=abs(-math.sin(a1)*dx+math.cos(a1)*dy); v=abs(math.cos(a1)*dx+math.sin(a1)*dy)
            if abs((p[4]-q[4])%180-90)<1: t=[t[1],t[0],t[2]]
            if u<(s[0]+t[0])/2-.02 and v<(s[1]+t[1])/2-.02 and max(p[6],q[6])<=1 and p[3]>.2: L.append((p,q))
    return L
for _ in range(4):
    for p,q in touch(): p[6]=round(p[6]*.96,3); q[6]=round(q[6]*.96,3)
bad=0; P=[(p,IT[p[0]]['size']) for p in place]
for a in range(len(P)):
    for b in range(a+1,len(P)):
        (p,s),(q,t)=P[a],P[b]
        if abs(p[3]-q[3])>.05: continue
        s=[v*p[6] for v in s]; t=[v*q[6] for v in t]; n=lambda p,s:s[0]+(abs(p[5][-1][0]-p[5][0][0]) if p[5] and s is not t0 else 0); t0=t
        a1=math.radians(p[4]); dx,dy=q[1]-p[1],q[2]-p[2]; u=abs(-math.sin(a1)*dx+math.cos(a1)*dy); v=abs(math.cos(a1)*dx+math.sin(a1)*dy)
        if abs((p[4]-q[4])%180-90)<1: t=[t[1],t[0],t[2]]
        if (abs((p[4]-q[4])%180)<1 or abs((p[4]-q[4])%180-90)<1) and u<(n(p,s)+n(q,t))/2-.03 and v<(s[1]+t[1])/2-.03: bad+=1; print('  OVERLAP',p[0],q[0],'by',round(min((n(p,s)+n(q,t))/2-u,(s[1]+t[1])/2-v),2),'at',p[1:5],q[1:5]) if bad<9 else 0
print('placed',len(place),'of',len(IT),'· overlaps',bad)
if not TRY:
    keep='id name world shop what maker license license_url source notice from from_url share note ar kind size glow ride bb sit play screen spin swing scale big also'.split()
    for g,q in json.load(open('build/also.json' if os.path.exists('build/also.json') else os.path.dirname(os.path.abspath(__file__))+'/also.json',encoding='utf8')).items():      # 'Also used in' (P-0240)
        for i in q['ids']:
            if i in IT and not IT[i].get('old'): IT[i].setdefault('also',[]).append([g,q['url']])
    for q in IT.values():
        fix(q)
        if not str(q.get('source')).startswith('http'): q.pop('source',None)      # only links are for visitors
    json.dump(dict(items={i:{k:v for k,v in q.items() if k in keep and v not in(None,'')} for i,q in IT.items() if not q.get('old') and not q.get('listed')},place=place),open(C+'ware.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':')); print(os.path.getsize(C+'ware.json')//1024,'KB')
