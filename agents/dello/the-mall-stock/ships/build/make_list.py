# writes stock/ships.json from this table: only things whose shelf file and picture exist get in
import json,os; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; CC='https://creativecommons.org/publicdomain/zero/1.0/'
W={'cos':('The Cosmos','/games/the-cosmos/'),'rkt':('Heartbeat Rocket','/games/rocket/'),'tv':('Heartbeat TV and news','/news/'),'mec':('Robot Evolution Lab','/lab/robot-evolution-lab/'),'ori':('Origin Works',None),'syl':('Space You Land','/lab/syl/'),'tch':('Touch episode','/tv/')}
T=json.load(open(R+'build/things.json',encoding='utf-8')); L=[]; miss=[]
for t in T:
    id,name,w,kind,src,what,*x=t; x=x[0] if x else {}; world,url=W[w]
    if not os.path.exists(R+f'site/mall/assets/shelf/{id}.glb') or not os.path.exists(R+f'site/mall/assets/thumb/{id}.webp'): miss.append(id); continue
    m=json.load(open(R+f'build/meta/{id}.json')); s=m['size']
    mit=w=='syl'; e=dict(id=id,name=name,shop='ships',world=world,what=what,maker=x.pop('maker','Jaron Bragg' if w in('syl','ori','mec') else 'Heartbeat Observatory'),license='MIT' if mit else 'CC0 1.0',license_url='https://opensource.org/license/mit' if mit else CC,source=src)
    e['from']=world
    if url: e['from_url']=url
    e.update(share=x.pop('share',True),big=max(s)>3); e['kind']=kind; e.update(x); L.append(e)
json.dump(L,open(R+'stock/ships.json','w',encoding='utf-8'),indent=1,ensure_ascii=False); print(len(L),'in the list; not made yet:',*miss)
