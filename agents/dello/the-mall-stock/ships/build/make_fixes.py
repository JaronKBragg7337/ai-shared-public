# python build/make_fixes.py -> stock/fixes.json : the four remade things of the shop Liftoff, their old rows with new words
import json,os
B=os.path.dirname(os.path.abspath(__file__)); S=B+'/../'; old=json.load(open(B+'/../../../the-mall/stock/wheels.json',encoding='utf-8')); rows=old if isinstance(old,list) else old.get('items') or old.get('things')
new={
'space-earth-globe':dict(what="The whole Earth in your hands: NASA's Blue Marble picture, sharp from pole to pole, in a brass ring marked every ten degrees, on a turned walnut foot.",source='New globe and stand made for the mall. Map: NASA Blue Marble Next Generation (July, land and sea floor), public domain, from projects/map-briefing/vendor/earth_16k.jpg'),
'space-cargo-crate':dict(what="A cargo case that has been places: strapped down, stencilled 07, with a service port at each end and an oxygen and a nitrogen bottle riding along.",source='Rebuilt for the mall in the sizes and colours of industrial-prop.glb (Space You Land)'),
'space-habitat-model':dict(what="A tabletop outpost: lights on in the windows, a red pressure door, two tanks, solar panels and a radio mast, on its own patch of red ground.",source='Rebuilt for the mall in the sizes and colours of fortis-habitat.glb (Space You Land)'),
'space-gunship-model':dict(what="The Fortis on its display board: glass cockpit, sliding side doors, two fan engines and a red line down each side.",source='Rebuilt for the mall in the sizes and colours of fortis-gunship.glb (Space You Land)')}
out=[]
for r in rows:
    if r.get('id') in new:
        q=json.loads(json.dumps(r,ensure_ascii=False)); n=new[q['id']]; q['what']=n['what']; q['source']=n['source']
        for k,v in list(q.items()):
            if isinstance(v,str): q[k]=v.replace('\u2019',"'").replace('\u00e2\u20ac\u2122',"'").replace('\ufffd',"'")
        m=json.load(open(S+'site/mall/assets/meta/%s.json'%q['id'])) if os.path.exists(S+'site/mall/assets/meta/%s.json'%q['id']) else {}
        out.append(q); print(json.dumps(q,ensure_ascii=False)); print('   meta',m)
json.dump(out,open(S+'stock/fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(out))
