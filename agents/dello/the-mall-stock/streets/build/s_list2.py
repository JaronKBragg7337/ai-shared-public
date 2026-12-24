# writes stock/streets2.json: the pieces of the second round, one entry for every id that has a finished file (streets.json stays as it is; the baked-again houses keep their rows there)
import json,os; S='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets/'; CC='https://creativecommons.org/publicdomain/zero/1.0/'; R=[]
def a(id,name,what,world,url,source,kind='thing',lic=('CC0 1.0',CC),maker='Heartbeat Observatory',share=True,big=False,**k): R.append(dict(id=id,name=name,shop='streets',world=world,what=what,maker=maker,license=lic[0],license_url=lic[1],source=source,**{'from':world},from_url=url,share=share,big=big,kind=kind,**k))
TOWN='Taken out of the running town of Ashgrove (heartbeat-observatory/world3/town), new surfaces for The Mall'
H=lambda id,name,what,n: a(id,name+', model',what,'Ashgrove','/world3/',TOWN,'building',scale='1:%d'%n)
H('ashgrove-library-model','Ashgrove Library','The town library from Ashgrove, with white columns on its porch. It stands on a walnut base.',12)
H('ashgrove-clinic-model','Ashgrove Clinic','The small clinic with white boards from Ashgrove, on a walnut base.',12)
H('ashgrove-schoolhouse-model','Ashgrove Schoolhouse','The brick school from Ashgrove with a bell tower on its roof, on a walnut base.',16)
H('ashgrove-general-store-model','Ashgrove General Store','The brick corner store from Ashgrove with a red awning over the door, on a walnut base.',12)
H('ashgrove-post-office-model','Ashgrove Post Office','The flat-roofed post office from Ashgrove, on a walnut base.',12)
W2=lambda id,name,what,fn='shelfUnit',f='shops.js',**k: a(id,name,what,'World 2','/world2/','Rebuilt for The Mall from heartbeat-observatory/world2/%s (%s)'%(f,fn),**k)
W2('shelf-of-books','Book shelf','Five boards of books from the book shop in World 2. Every title is made up.')
W2('shelf-of-records','Record shelf','Records from the record shop in World 2, some packed tight and some facing you. Every sleeve is made up.')
W2('shelf-of-cups-and-plates','Cups and plates','Mugs on hooks, painted plates in a rack, and stacks of bowls from the pottery shop in World 2.')
W2('shelf-of-folded-clothes','Folded clothes','Jeans, knitted sweaters, T-shirts and shirts from the outfitters in World 2, folded and stacked.')
W2('tv-house-screen','TV house screen','The big screen from the front of the TV house in World 2, made a third of its size. It is showing the film channel.','the TV house',f='city.js',scale='1:3',screen=[[-1.30,None,.62],[1.30,None,.62],[1.30,None,1.92],[-1.30,None,1.92]])
a('ashgrove-street-lamp','Tall street lamp','The street lamp that lines the roads of Ashgrove, nearly five metres tall.','Ashgrove','/world3/','Rebuilt for The Mall from heartbeat-observatory/world3/town/render/props.js (P.lamp)',big=True)
a('tessera-parts-tray','Tessera kit, tray of parts','The walls, floors, roof panels, stairs and doors of our Tessera building kit, laid out on a walnut tray. Every part fits the next.','Tessera building kit',None,'Taken from tessera-worldkit/build/meshes, new surfaces for The Mall',scale='1:16')
a('training-sliding-door','Training sliding door','The steel door to Bay 01 in the Training Grounds, slid part of the way open.','Vibe Coding Training Grounds',None,'Rebuilt for The Mall from vibecoding-training-grounds-/src/world/entityVisuals.ts (doorVisual)',lic=('Not chosen yet',''),maker='Jaron Bragg',share=False,note='Its world has no license chosen yet, so look but no download for now.')
O=[]
for r in R:
    p=S+'site/mall/assets/shelf/%s.glb'%r['id']
    if not os.path.exists(p): print('not made yet:',r['id']); continue
    m=json.load(open(S+'build/meta/%s.json'%r['id'])); big=r['big'] or max(m['size'][:2])>3
    if big!=r['big']: print('big?',r['id'],m['size'])
    r['big']=big
    if 'screen' in r: y=m.get('screen_y',-.1225); r['screen']=[[x,y,z] for x,_,z in r['screen']]
    if any('\u2014' in str(v) or '\u2013' in str(v) for v in r.values()): print('LONG DASH',r['id'])
    O.append(r)
json.dump(O,open(S+'stock/streets2.json','w',encoding='utf8',newline='\n'),indent=1,ensure_ascii=False); print(len(O),'rows')
