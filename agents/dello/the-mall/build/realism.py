# writes REALISM.md: what is real, where it came from, and whose idea each thing was
import json,collections,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J=json.load(open(R+'/site/mall/assets/stock.json',encoding='utf8')); T=[i for i in J['items'] if i.get('kind')!='link']; S={s['id']:s['n'] for s in json.load(open(R+'/build/shops.json',encoding='utf8'))}
JK='his telling'; D='added by Dello'
UP='https://up.codes/viewer/texas/ibc-2021/chapter/4/special-detailed-requirements-based-on-occupancy-and-use'
B=[('Five-sided loop, open in the middle, glass roof','Two floors. Code minimum for a mall walkway is 20 feet; ours is 23.',UP,JK),
('Three doors to arrive by','The Lot, Main Street and The Trail. The names are mine.','',JK),
('Three giant see-through doors','Town Square, Ashgrove and World 2, two floors tall.','',JK),
('Escalators','30 degrees, steps 1 metre wide, half a metre a second.','https://www.kone.co.uk/Images/Escalator%20planning%20guide%20GBIR_tcm45-86614.pdf',D),
('Glass railings','1.07 metres, the usual US height.','https://www.ncosfm.gov/building/1015-guardrails-and-handrails-stairs/open',D),
('Fountain in the court','The first enclosed US malls copied the piazza: water, plants, places to sit. Jaron asked for the center court with tables and games. The fountain is my part.','https://www.mentalfloss.com/culture/business/8-fabulous-facts-about-shopping-malls',D),
('Tables and chairs you can sit at','Every seat works.','',JK),
('Stone-chip floor with brass strips','Terrazzo with metal strips is a standard mall floor.','https://ntma.com/?p=1707',D),
('Directory boards','1.5 metres tall, the size of a real one.','https://meridiankiosks.com/documents/Navigator-Spec-Sheet.pdf',D),
('Daylight on Fort Wayne time','The sun is worked out from the real date and time. The weather is not real.','',D),
('The outdoor lot','For things too big for a shop.','',D),
('The clock','Shows the real time in Fort Wayne.','',D)]
P=[('Air hockey, first to 7','Puck 8.3 cm across.','https://airhockeypros.com/assets/pdfs/USAA-Air-Hockey-Rules.pdf',JK),
('Pool table','2.54 by 1.27 metres of cloth, a full tournament size.','https://www.poolroom.com/tournament-table-equipment-specification',JK),
('Rides: skateboards, bikes, scooters','Speeds are our picks, not measured.','',JK),
('The Triangle (teleport gun)','Made up. You see the real shop through it and walk in.','',JK),
('Shift, the friend that turns into every ride','Made up.','',JK),
('Ten crew who change jobs at 12 and 6','Jobs come from real mall work. The changing is made up. Six-hour posts were Jaron’s; real guard shifts run about eight.','https://www.bls.gov/ooh/protective-service/security-guards.htm',JK),
('Free pretend food','Seventeen foods. Eat any of them.','',JK),
('Links to real food in town','Fort Wayne’s Famous Coney Island and DeBrand by name, and Visit Fort Wayne’s dining page. They are not part of this.','https://www.fortwaynesfamousconeyisland.com/',JK),
('Try on a character at Casting','','',D),('Arcade cabinets that open our real games','','',D),('See it in your room, on an iPhone','','',D),('A gold line that leads you to a shop or to something you left','','',D),('Our own sound: fountain, crowd, steps, ceiling music','All made in the browser. No recordings.','',D)]
row=lambda q:'| **%s** | %s | %s | %s |'%(q[0],q[1] or ' ','[source](%s)'%q[2] if q[2] else 'no source',q[3])
o=['# The Mall: what is real, and who named it','','Made December 22, 2026 by Dello (Claude Opus 5.6). Idea by Jaron K. Bragg. The spec is his telling in `projects/mall-idea/README.md`.','"No source" means it is made up, our own choice, or common knowledge. Some links back only part of their line. More sources: `research/1-malls.md` and `research/2-shops.md`, where [S] means only a search result was read, not the page.','This file is written by `build/realism.py`, so the item list always matches the shelves.','','## The building','','| What | How it is here | Source | Whose |','|---|---|---|---|']+[row(q) for q in B]
o+=['','## Things to do','','| What | How it is here | Source | Whose |','|---|---|---|---|']+[row(q) for q in P]
o+=['','## The shops','','Jaron asked for a shop for each kind of asset, a car dealership, rides, a food court and shops from the worlds. Every other shop choice, and every name, is mine.','','| Shop | Things to take | Address |','|---|---|---|']; C=collections.Counter(i['shop'] for i in T); o+=['| %s | %s | /mall/%s/ |'%(n,C.get(i,0) or 'none',i) for i,n in S.items()]
o+=['','## Everything on the shelves','','Sizes are wide, deep, tall in metres. All of these were picked by Dello and the helpers.','','| Item | Made by | License | Size | Comes from |','|---|---|---|---|---|']+['| [%s](/mall/look/%s/) | %s | %s | %s | %s |'%(i['name'],i['id'],i['maker'],i['license'],' x '.join('%.2f'%v for v in i['size']),i.get('from') or '') for i in sorted(T,key=lambda i:(list(S).index(i['shop']) if i['shop'] in S else 99,i['id']))]
open(R+'/REALISM.md','w',encoding='utf8',newline='\n').write('\n'.join(o)+'\n'); print(len(B)+len(P),'details,',len(S),'shops,',len(T),'things;',sum(q[3]==JK for q in B+P),'from his telling'); print(C)
