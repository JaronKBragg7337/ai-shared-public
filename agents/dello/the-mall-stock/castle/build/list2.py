# writes stock/castle2.json: the last Kingdom pieces (d1_last.py). Same words and shape as castle.json. Only things that are really made.   python list2.py
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/'); RE='rebuilt for The Mall at the size of the Kingdom piece %s; surfaces from Poly Haven (CC0)'
T=[('standing-cask','Standing ale cask','A full cask on a low stand, tapped, with a jug under the tap. Five chalk marks: five jugs drawn today.',RE%'cask','in the castle this cask lies on a cradle like the other one; here it stands'),
('chamber-fireplace','Chamber fireplace','The smaller fireplace from the bedchambers, with the royal arms on its hood and logs waiting on the hearth.',RE%'fireplace_chamber','the hood is cut at 2.9 metres; in the castle it runs up to the roof. The shield and the logs were added here.'),
('cup-shelf','Cup shelves','The buttery shelves: pewter cups, horn beakers, oak tankards and jugs for the whole hall.',RE%'shelves_cups',None),
('small-shelf',"The Chancellor's shelf",'Books, tied rolls, a money box, a candle and an inkhorn with its quill.',RE%'shelves_small',None),
('small-barrel','Small barrel','The guardroom barrel. It is also the table: somebody left a cup and two dice on it.',RE%'barrel_small','the cup and the dice were added here'),
('chancellors-bed',"The Chancellor's bed",'A narrow bed with a very good green velvet cover. He fell asleep over a letter again.',RE%'bed_chancellor','the letter and the book were added here'),
('report-table','Report table','Where the patrols report to the Marshal: a parchment, tally sticks, rolled letters and a candle.',RE%'table_reports',None),
('watch-table','Watch table','Bread, ale, a candle and two dice, to stay awake until morning.',RE%'table_watch',None),
('small-trough','Pig trough','A short trough cut from one log, with bran mash and kitchen scraps in it.',RE%'trough_small',None)]
out=[]
for k,name,what,src,note in T:
    id='kingdom-'+k; f=R+'/build/meta/%s.json'%id
    if not os.path.exists(f): print('not made yet:',id); continue
    m=json.load(open(f)); e={'id':id,'name':name,'shop':'castle','world':'Kingdom','what':what,'maker':'Heartbeat Observatory','license':'CC0 1.0','license_url':'https://creativecommons.org/publicdomain/zero/1.0/','source':src,'from':'Kingdom','from_url':'/lab/kingdom/','share':True,'big':max(m['size'])>3.0,'kind':'thing'}
    if note: e['note']=note
    out.append(e)
    for s in ('assets/shelf/%s.glb','assets/thumb/%s.webp','get/%s.glb','get/%s.usdz'):
        if not os.path.exists(R+'/site/mall/'+s%id): print('MISSING',s%id)
old={r['id'] for r in json.load(open(R+'/stock/castle.json',encoding='utf8'))}; assert not old&{e['id'] for e in out}; txt=json.dumps(out,indent=1,ensure_ascii=False); assert '\u2014' not in txt and '\u2013' not in txt
open(R+'/stock/castle2.json','w',encoding='utf8').write(txt); print(len(out),'rows'); [print(e['id'],json.load(open(R+'/build/meta/%s.json'%e['id']))) for e in out]
