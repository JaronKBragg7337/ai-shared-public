# writes stock/inside2.json: the last inside pieces (j_seam2.py, j_more.py). Same words and shape as inside.json. Only things that are really made.   python build/makelist2.py
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/'); HO='Heartbeat Observatory'
W={'cafe':('Corner Cafe','/games/corner-cafe/',HO,"built in the cafe's own code (js/), taken out of the running game and finished"),'seam':('Seam Room','/lab/seam-room/',HO,"rebuilt for The Mall at the size and in the colours of the room's own code"),
 'print':('3D Printer','/3DPrinterAsset/',HO,"built in the page's own code (3DPrinterAsset), taken out of the running page"),'museum':('Rainy Main Street museum','/museum/','',"built after the street's own code (museum/), finished for The Mall")}
AI=lambda who:dict(maker=who+', for Heartbeat Observatory'); RB=dict(source="rebuilt for The Mall after the page's own code (3DPrinterAsset)")
T=[('seam','seam-workbench','Maple workbench','A joiner\'s bench with a vise, a tool board and a log set down on it. The label says to put one there.','thing',{}),
('seam','seam-saw-horse','Saw horse','Four splayed legs and a beam with years of saw cuts across its top.','thing',{}),
('seam','seam-shop-stool','Workshop stool','A round maple seat on three black steel legs.','thing',{}),
('seam','seam-floor-lamp','Brass floor lamp','A brass pole on an iron foot, with a warm cloth shade and a pull chain.','thing',{}),
('seam','seam-french-door-fridge','French-door fridge','Two steel doors over a freezer drawer, built in under a cream cupboard.','thing',{}),
('seam','seam-plate-shelf','Plate shelf','Six plates, three bowls and two mugs on a walnut shelf with iron brackets.','thing',{}),
('museum','museum-midnight-sedan','Midnight blue sedan','The dark blue car parked across from the diner, all its lights off, on the rainy Main Street that Fable 5.2 made.','vehicle',AI('Fable 5.2')),
('museum','museum-slate-sedan','Slate green sedan','A short square car with full chrome bumpers, parked on the rainy Main Street that Astra made.','vehicle',AI('Astra')),
('museum','museum-curved-arm-lamp','Curved-arm street lamp','A tall blue-black pole that bends out over the road, from the rainy Main Street that Sonnet made.','thing',AI('Sonnet')),
('museum','museum-square-head-lamp','Square-headed street lamp','A plain dark pole with a square box of warm light on its arm, from the rainy Main Street that Grok made.','thing',AI('Grok')),
('cafe','cafe-twin-fryer','Twin-basket fryer','Two baskets at once: one down in the oil, one hung up to drain.','thing',{}),
('cafe','cafe-two-group-espresso','Two-group espresso machine','The machine that puts lattes on the menu in Corner Cafe. A milk jug waits under the steam wand.','thing',{}),
('cafe','cafe-prep-counter','Starter prep station','The steel table every new cafe opens with: a board, a bowl, a knife and a crate of potatoes.','thing',dict(maker=HO+'; the chopping board by Poly Haven',source="built in the cafe's own code (js/) and finished; the chopping board is Poly Haven, model wooden_cutting_board (CC0)")),
('print','printed-curved-wall','Printed curved wall','A quarter-round wall, one bead of clay on top of another.','building',{}),
('print','printed-gable','Printed gable','The pointed top of a house wall, laid up in layers.','building',{}),
('print','printed-wheel','Printed wheel','Tyre, rim, hub and six spokes in one print, still on its two printed feet.','thing',RB),
('print','printed-thruster','Printed thruster','A steel chamber, a dark bell and a brass mounting ring. The part list says it is for a vehicle; nobody has said which one.','thing',RB),
('print','printed-wing','Printed wing','A wing in seven panels, each one shorter than the last.','thing',RB)]
out=[]
for w,id,name,what,kind,k in T:
    f=R+'/build/meta/%s.json'%id
    if not os.path.exists(f): print('not made yet:',id); continue
    m=json.load(open(f)); wn,url,mk,src=W[w]; e={'id':id,'name':name,'shop':'inside','world':wn,'what':what,'maker':k.get('maker',mk),'license':'CC0 1.0','license_url':'https://creativecommons.org/publicdomain/zero/1.0/','source':k.get('source',src),'from':wn,'from_url':url,'share':True,'big':max(m['size'])>3.0,'kind':kind}
    if 'note' in k: e['note']=k['note']
    out.append(e)
    for s in ('assets/shelf/%s.glb','assets/thumb/%s.webp','get/%s.glb','get/%s.usdz'):
        if not os.path.exists(R+'/site/mall/'+s%id): print('MISSING',s%id)
old={r['id'] for r in json.load(open(R+'/stock/inside.json',encoding='utf8'))}; assert not old&{e['id'] for e in out}; txt=json.dumps(out,indent=1,ensure_ascii=False); assert '\u2014' not in txt and '\u2013' not in txt
open(R+'/stock/inside2.json','w',encoding='utf8').write(txt); print(len(out),'rows'); [print(e['id'],json.load(open(R+'/build/meta/%s.json'%e['id']))) for e in out]
