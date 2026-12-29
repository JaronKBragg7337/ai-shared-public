# takes the finished things for level 3 into the mall and says where each one stands. python build/takel3.py
import json,os,shutil,glob
H=os.path.dirname(os.path.abspath(__file__)); N=H+'/../site/mall/'; I=H+'/../../the-mall-l3/items/'; n=0
rows=json.load(open(I+'stock/l3.json',encoding='utf8')); ids={q['id'] for q in rows}; ok=[]
for q in rows:
    i=q['id']; F=[I+'site/mall/assets/shelf/%s.glb'%i,I+'site/mall/assets/thumb/%s.webp'%i,I+'build/meta/%s.json'%i]+([I+'site/mall/get/%s.glb'%i] if q.get('share') else [])
    if not all(os.path.exists(f) for f in F): print('  not ready:',i,[f[-30:] for f in F if not os.path.exists(f)]); continue
    ok.append(q)
    for f in F+[I+'site/mall/get/%s.usdz'%i]:
        if not os.path.exists(f) or (f.endswith('.usdz') and not q.get('share')): continue
        b=H+'/meta/%s.json'%i if '/meta/' in f else N+f.split('/site/mall/')[1]
        if not os.path.exists(b) or os.path.getmtime(f)>os.path.getmtime(b)+1: shutil.copy2(f,b); n+=1
json.dump(ok,open(H+'/../stock/l3.json','w',encoding='utf8'),ensure_ascii=False,indent=1); have={q['id'] for q in ok}
P={'defender/judge':['court-judges-bench'],'defender/witness':['court-witness-stand'],'defender/jury':['court-jury-box'],'defender/clerk':['court-clerks-desk'],'defender/reporter':['court-reporters-desk'],'defender/table0':['court-counsel-table'],'defender/table1':['court-counsel-table'],
 'defender/chair':['court-counsel-chair']*4,'defender/lectern':['court-lectern'],'defender/bar':['court-bar-gate'],'defender/pew':['court-gallery-pew']*8,'defender/chandelier':['court-chandelier']*2,'defender/clock':['court-wall-clock'],'defender/evidence':['exhibit-photo-lineup','exhibit-case-folder','exhibit-lamp-tag','exhibit-phone'],
 'defender/evidence2':['court-gavel','exhibit-coin-bag','court-desk-lamp'],'defender/gavel':['court-gavel'],'defender/hallbench':['court-hall-bench'],'defender/rope':['court-rope-posts'],'defender/jacket':['exhibit-jacket'],'defender/judgechair':['court-judges-chair'],'defender/jurychair':['court-jury-chair'],'defender/counselchair':['court-counsel-chair'],
 'violin/bench':['violin-workbench'],'violin/onbench0':['violin-before-varnish'],'violin/onbench1':['violin-in-the-making'],'violin/onbench2':['violin-hand-planes'],'violin/onbench3':['violin-glue-pot'],'violin/stool':['violin-stool'],'violin/cabinet':['violin-cabinet'],'violin/oncabinet':['violin-gouges'],'violin/violins':['violin','violin-before-varnish','violin','violin'],
 'violin/cello':['violin-cello'],'violin/tools':['violin-varnish-jars','violin-in-the-making','violin-hand-planes'],'violin/lamp':['violin-shop-lamp']*2,'violin/hero':['violin'],'violin/drawing':['violin-drawing'],'prints/frame':[q['id'] for q in rows if q['id'].startswith('print-')],
 'studio/desk':['studio-anchor-desk'],'studio/chair':['studio-chair']*2,'studio/light':['studio-light']*2,'studio/screen':['studio-screen'],'studio/mug':['latte'],'studio/panels':['studio-lit-panels'],'studio/mug2':['latte'],
 'coins/case':['canal-coin-case']*2,'coins/window':['exhibit-coin-tray','exhibit-coin','exhibit-coin-bag','exhibit-coin','exhibit-key','exhibit-coin-tray'],'coins/wallcase':['canal-coin-wall-case'],'coins/desk':['canal-spectacles','exhibit-coin-tray'],'coins/keypad':['exhibit-alarm-keypad'],'coins/onsafe':['old-cash-register'],'coins/armchair':['canal-armchair'],'coins/readlamp':['canal-reading-lamp'],'coins/letterbox':['canal-letter-box'],'coins/streetlamp':['canal-street-lamp'],'next/roadclosed':['canal-road-closed'],'hall/street':['summit-pickup-charcoal','summit-farm-pickup','summit-sports-coupe','canal-van'],
 'robots/head':['robot-rex-head'],'robots/armor':['robot-armor-scrap','robot-armor-field','robot-armor-heavy'],'robots/model0':['robot-rex'],'robots/model1':['robot-trike'],'robots/model2':['robot-chat-rex'],'robots/foot':['robot-rex-foot'],'robots/crate':['yard-crate'],'robots/drone':['yard-drone'],'robots/barrel':['yard-barrel']*3,'robots/flyer':['robot-flyer'],'hall/lot':['robot-rex','robot-trike'],'hall/sky':['robot-flyer'],
 'cinema/popper':['cinema-popcorn-machine'],'cinema/snack':['popcorn']*3,'cinema/projector':['cinema-projector'],'cinema/seat':['cinema-seat'],
 **{'hall/planter-l3-%d'%i:['fern','snake-plant','fern'] for i in range(5)},'hall/under-l3':['monstera']*2}
known=have|{'summit-pickup-charcoal','summit-farm-pickup','summit-sports-coupe','latte','popcorn','old-cash-register','fern','snake-plant','monstera'}
extra=json.load(open(H+'/l3pins.json',encoding='utf8')) if os.path.exists(H+'/l3pins.json') else {}
p=json.load(open(H+'/pins.json',encoding='utf8')); p['slots']={k:v for k,v in p['slots'].items() if not k.startswith(('defender/','cinema/','coins/','next/','violin/','prints/','studio/','hall/planter-l3','hall/under-l3','robots/','hall/lot','hall/sky'))}
P.update(extra.get('slots',{}))
for k,v in P.items(): p['slots'][k]=[i if i in known else None for i in v] if k not in('prints/frame',) else [i for i in v if i in known]
for g in('scale','turn','pose','sit','face'):
    for k,v in extra.get(g,{}).items(): p[g][k]=v
home={}
for k,v in P.items():
    if not k.startswith('hall/'): [home.setdefault(i,k.split('/')[0]) for i in v]
for q in ok: q['shop']=home.get(q['id'],q['shop'])      # its card names the shop it really stands in
json.dump(ok,open(H+'/../stock/l3.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
json.dump(p,open(H+'/pins.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
print(len(ok),'things ready,',n,'files taken; waiting for',sorted({i for v in P.values() for i in v if i not in known}))
