# puts every finished thing on a shelf: stock/*.json + build/meta -> site/mall/assets/stock.json
import json,glob,os,re,sys
from credit_fix import fix
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H); C=R+'/site/mall/assets/'; info=json.load(open(C+'core/mall.json' if len(sys.argv)<2 else sys.argv[1],encoding='utf8')); S=info['slots']
IT={}
for f in sorted(glob.glob(R+'/stock/*.json')):
    for q in json.load(open(f,encoding='utf8')): IT[q['id']]=q
meta={os.path.basename(f)[:-5]:json.load(open(f)) for f in glob.glob(H+'/meta/*.json')}
def guess(i):
    sh='home'
    for a,b in(('road-','road'),('summit','cars'),('kingdom','kingdom'),('track','track'),('toy','toys'),('skate','skate'),('scooter','scooters'),('food','food')):
        if i.startswith(a): sh=b
    if re.search('bike|bmx',i): sh='bikes'
    if i.startswith('cruiser'): sh='skate'
    if i.startswith('triangle'): sh='triangle'
    if i.startswith('friend'): sh='friend'
    if re.search('plant|fern|monstera|cactus|succulent|tree$|pot$|planter|watering|poinsettia',i) and not i.startswith('toy') and not i.startswith('skate'): sh='garden'
    return dict(id=i,name=i.replace('-',' ').capitalize(),shop=sh,what='',maker='Heartbeat Observatory',license='CC0',share=True,kind='ride' if sh in('bikes','scooters') or i.startswith('skateboard') or i.startswith('cruiser') else 'thing')
# warehouse pieces have their own real rows (maker, license, look-only); ware.py lists them. Never guess those: a guess says "CC0, free to download"
WARE={q['id'] for f in glob.glob(R+'/../the-mall-stock/*/stock/*.json') for q in json.load(open(f,encoding='utf8')) if isinstance(q,dict) and 'id' in q}
for i in meta:
    if i not in IT and i not in WARE and not re.match(r'rig|tmp|test',i): IT[i]=guess(i); print('  guessed, needs a real row:',i)
FOOD='apple cheeseburger cherry-pie cinnamon-roll coney-dog fries latte lemonade milkshake pizza-slice popcorn ramen-bowl soft-pretzel soft-serve-cone sprinkle-donut sushi-set taco'.split()
for i in FOOD+['food-tray']:
    if i in IT and i in meta: IT[i]['shop']='food'; IT[i]['kind']='thing' if i=='food-tray' else 'food'
for i in('air-hockey-table','pool-table','pool-cue','pool-balls','arcade-midnight','arcade-sunrise','claw-machine'):
    if i in IT: IT[i]['shop']='arcade'
IT={i:q for i,q in IT.items() if (q.get('model') or i) in meta or q.get('kind') in('person',)}
for i,q in IT.items(): q['size']=[round(v,3) for v in(meta[q.get('model') or i]['size'] if (q.get('model') or i) in meta else q.get('size',[.5,.4,1.75]))]
NOTES=json.load(open(H+'/notes.json')) if os.path.exists(H+'/notes.json') else {}
for i,n in NOTES.items():
    if i not in IT: continue
    for k in('ride','bb','steer_origin','eyes'):
        if k in n and k not in IT[i]: IT[i][k]=n[k]
    if 'surface_z' in n: IT[i]['play']=dict(width=n['surface'][0],length=n['surface'][1],height=n['surface_z'])
    if isinstance(n.get('screen'),dict): c=n['screen']; IT[i]['screen']=[c['bottom_left'],c['bottom_right'],c['top_right'],c['top_left']]
PIN=json.load(open(H+'/pins.json',encoding='utf8')) if os.path.exists(H+'/pins.json') else {}
OUT={f[1] for f in json.load(open(H+'/free.json'))} if os.path.exists(H+'/free.json') else set()   # these stand outside
SIT=PIN.get('sit',{}); 
for i,z in SIT.items():
    if i in IT: IT[i]['sit']=z
place=[]; used=set(); by={}
for k,s in enumerate(S): by.setdefault((s['s'],s['tag']),[]).append(k)
def fit(i,s,slack=1.05): w,d,h=IT[i]['size']; return w<=s['w']*slack and d<=max(s['d'],.1)*1.25 and h<=s['t']*1.12
def copies(i,s,one=False):
    w,d,h=IT[i]['size']; n=1 if one else max(1,min(8 if w<.2 else 4,int(s['w']/(w*1.22)))); m=1 if one or w>.35 else max(1,min(2,int(s['d']/(d*1.35)))); p=s['w']/n*.98 if n>1 else 0; p=min(p,w*1.7); q=min(s['d']/m*.95,d*1.6) if m>1 else 0
    if (meta.get(i) or {}).get('tris',0)>2000 and n*m>4: n,m=(4,1) if n>=4 else (n,1); p=min(s['w']/n*.98,w*1.7) if n>1 else 0; q=0
    return [[round((a-(n-1)/2)*p,3),round((b-(m-1)/2)*q,3),0] for b in range(m) for a in range(n)]
SC=PIN.get('scale',{}); DROP=set(PIN.get('drop',[]))
for i in DROP: IT.pop(i,None)
def put(k,i,one=False):
    z=SC.get(S[k]['s']+'/'+S[k]['tag'],SC.get(i)); c=[copies(i,S[k])] if not one and len(copies(i,S[k]))>1 else []; tn=PIN.get('turn',{}).get(S[k]['s']+'/'+S[k]['tag'],PIN.get('turn',{}).get(i)); po=PIN.get('pose',{}).get(S[k]['s']+'/'+S[k]['tag']); po=po if po and (S[k]['s']!='surfaces' or i.startswith('sample')) else 0; e=[k,i]+(c or [None])+[z or 1,tn or 0,po]
    for d in(0,0,1,None):
        if e[-1]==d and len(e)>2: e.pop()
    place.append(e); used.add(i)
for key,ids in PIN.get('slots',{}).items():
    sh,tag=key.split('/'); ks=by.get((sh,tag),[]); ids=[i for i in ids if i in IT or i is None]
    if not ks: print('no slot',key); continue
    for n,k in enumerate(ks):
        if n<len(ids) or PIN.get('repeat',{}).get(key,False):
            if ids:
                i=ids[n%len(ids)]
                if i: put(k,i,True)
    by[(sh,tag)]=[]
TILL=[i for i in('old-cash-register',) if i in IT]
for (sh,tag),ks in by.items():
    if not ks or sh=='hall': continue
    if tag=='till' and TILL: [put(k,TILL[0],True) for k in ks[:1 if sh!='food' else 9]]; continue
    if tag not in('','counter','bench','swatch','maker','makersmall'): continue
    pool=[i for i,q in IT.items() if q['shop']==sh and not q.get('prize') and (q.get('kind') not in('ride','vehicle','person') or tag=='')]; pool=[i for i in PIN.get('order',{}).get(sh,[]) if i in pool]+[i for i in pool if i not in PIN.get('order',{}).get(sh,[])]
    ex=[i for i in PIN.get('extra',{}).get(sh,[]) if i in IT]; pool+=[i for i in ex if i not in pool]
    if tag=='counter': pool=[i for i in pool if max(IT[i]['size'])<.45][:1]
    if not pool: continue
    pool=sorted(pool,key=lambda i:i in used); n=0
    for k in ks:
        for t in range(len(pool)):
            i=pool[(n+t)%len(pool)]
            if fit(i,S[k]): put(k,i); n=(n+t+1); break
# anything that never got a place takes the spot of something shown more than once, lying down along the shelf if that is the only way
LAY=PIN.get('lay',[]); from collections import Counter
for i,q in IT.items():
    if i in used or i in OUT or q.get('kind')=='person' or q.get('prize') or i in PIN.get('unshelved',[]): continue
    w,d,h=q['size']; n=Counter(e[1] for e in place); best=None
    for j,e in enumerate(place):
        s=S[e[0]]
        if s['s']!=q['shop'] or s['tag']!='' or n[e[1]]<2: continue
        for t in(0,90):
            W,D=(d,w) if t else (w,d)
            if W<=s['w']*1.02 and D<=max(s['d'],.1)*1.05 and h<=s['t']*1.02:
                v=(n[e[1]],-abs(s['w']-W)-(.5 if t else 0))
                if best is None or v>best[0]: best=(v,j,t)
    if best: _,j,t=best; place[j]=[place[j][0],i]+([None,1,t] if t else []); used.add(i)
print(len(IT),'things,',len(place),'of',len(S),'places filled; never shown:',[i for i in IT if i not in used and IT[i].get('kind')!='person'][:60])
empty={}; f={p[0] for p in place}
for k,s in enumerate(S):
    if k not in f: empty[s['s']+'/'+s['tag']]=empty.get(s['s']+'/'+s['tag'],0)+1
print('empty',empty)
for i,t in {**PIN.get('turn',{}),**PIN.get('face',{})}.items():   # face: the model was built looking the other way
    if i in IT: IT[i]['turn']=t
FREE=json.load(open(H+'/free.json')) if os.path.exists(H+'/free.json') else []
for i,q in IT.items():      # no ready-made iPhone file for this one? then the phone makes it itself (js/room.js)
    if q.get('share') and q.get('kind')!='person' and not os.path.exists(R+'/site/mall/get/%s.usdz'%(q.get('model') or i)) and os.path.exists(R+'/site/mall/get/%s.glb'%(q.get('model') or i)): q['ar']=1
for g,q in json.load(open(H+'/also.json',encoding='utf8')).items():      # a thing of ours that a game uses again: no second copy, one line on its card (P-0240)
    for i in q['ids']:
        if i in IT: IT[i].setdefault('also',[]).append([g,q['url']])      # the rest are in the warehouse: ware.py does those
for q in IT.values(): fix(q)
json.dump(dict(items=list(IT.values()),place=place,free=[f for f in FREE if f[1] in IT]),open(C+'stock.json','w',encoding='utf8'),separators=(',',':'),ensure_ascii=False)
