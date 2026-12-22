from build import *
from pypdf import PdfReader
from html.parser import HTMLParser
from collections import Counter
def clean(t):return ' '.join(t.split())
def packed(t):return ''.join(t.split())
paths={'law22':(D/'votes22/HB1002.04.ENRS.pdf',3,3),'law23':(R/'act23.pdf',141,142),'law25':(R/'act25.pdf',2,2)}
laws={k:clean(gettxt(*args)).replace(' HEA 1001 \u2014 CC 1 141 ',' ') for k,args in paths.items()}
assert [r['rate'] for r in rows]==['3.23%','3.15%','3.05%','3.00%','2.95%','2.95%']
assert [r['verdict'] for r in rows]==['False','True']+['False']*4
assert len(sources)==51
for r in rows:
 assert r['excerpt'] in laws[r['law']],r['day']
 form=clean(gettxt(D/'forms'/('IT-40-'+str(r['year'])+'.pdf'),1))
 assert re.search(r'8[.]\s*State adjusted gross income tax.*?7 by '+re.escape(r['rate'].replace('3.00%','3%')),form,re.I),r['year']
 assert proof(r)
 assert not proof(r|{'rate':'0.00%'})
 missing=r|{'excerpt':''}
 assert 'Unknown' in answer(missing) and 'class="verdict' not in answer(missing)
print('PASS all six rates, exact clauses and line 8. Missing or mismatched text blocks the conclusion.')
for y,rolls in votes.items():
 folder=D/('votes22' if y==22 else 'votes-later')
 journal=next(folder.glob(f'{2000+y}-*.pdf'))
 for v in rolls:
  n=v['tag']
  page=int(sources['j'+n]['url'].split('=')[-1])
  a=packed(gettxt(next(folder.glob('*.'+n+'_?.pdf'))));b=packed(gettxt(journal,page))
  assert a==b and 'RollCall'+n in a,n
  assert all(packed(label) in b for g in v['groups'].values() for label in g)
assert sum(sum(v['tally']) for lst in votes.values() for v in lst)==450
print('PASS six entire roll sheets match journal pages, 450 recorded positions including excused and not voting.')
page=(P/'index.html').read_text(encoding='utf8')
snapshot=json.loads((P/'edition-2026-12-20-v1-1.json').read_text(encoding='utf8'))
assert snapshot['corrections']==[] and snapshot['simulation_only']==demo and minutes==12
assert 'No published corrections' in page and all(word in page for word in [demo['original'],demo['corrected'],'12 minutes','9:17','9:05','9:00'])
assert '3.15%' in clean(gettxt(R/'bulletin.pdf',3)) and '3.05%' in laws['law23']
assert 'applies to taxable years beginning after December 31, 2023' in clean(gettxt(R/'act23.pdf',259))
assert sources['march']['url'] in page and sources['scope23']['url'] in page
assert '\u2014' not in page
class Inspect(HTMLParser):
 def __init__(self):
  super().__init__();self.ids=[];self.anchors=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if 'href' in a:self.anchors.append(a['href'])
i=Inspect();i.feed(page)
assert len(i.ids)==len(set(i.ids))
for a in i.anchors:
 if a.startswith('#'):assert a[1:] in i.ids
 elif not a.startswith(('https://','mailto:','/')):assert (P/a).is_file() or (D/'live-v1'/a).is_file()
for item in sources.values():assert item['url'] in i.anchors
print('PASS public history and simulated change timestamps, superseded law separate from test, all internal destinations.')
urls=set(s['url'] for s in sources.values())
for r in rows:
 pdf=P/('brief-'+r['iso']+'-v1-1.pdf')
 reader=PdfReader(pdf)
 assert len(reader.pages)==14
 t=clean(gettxt(pdf));top=clean(gettxt(pdf,1))
 assert '\u2014' not in t and all(w in top for w in [r['day'].upper(),r['verdict'],r['rate'],NOTICE,'Exported','Version 1.1','Evidence as of December 20, 2026','Correction history'])
 assert all(w in t for w in [z['day'] for z in rows]+['Knowable then','Learned after','12 minutes','3.15%','2.95%','2027','EY','Kiplinger'])
 dest=set()
 for n,pg in enumerate(reader.pages):
  for obj in pg.get('/Annots',[]):
   a=obj.get_object()
   if '/A' in a:
    u=a['/A']['/URI'];dest.add(u)
    assert u in urls or u in [ROOT,ROOT+'#corrections',ROOT+'#test-original',ROOT+'#test-corrected',ROOT+'#estimate',ROOT+'brief-2026-12-20-v1.pdf',ROOT+'edition-2026-12-20-v1.json']
    x,y,x1,y1=a['/Rect']
    assert x>24 and x1<588 and y>54 and y1<749
  if n==0:assert ROOT+'#corrections' in dest and ROOT in dest
 assert urls<=dest
 assert all('['+str(s['id'])+']' in t for s in sources.values())
 assert all(key in t for key in ['$4.31','$112.00','$1,180.00','$289.6','3.5%','General Fund','January 1, 2027'])
 print('PASS',pdf.name,len(reader.pages),'pages, all',len(urls),'sources, links inside print margins')

for col,k,pg in [(1,'HB1002',4),(2,'HB1001',17)]:
 t=clean(gettxt(next(D.glob('*/fiscal*/'+k+'*FN001.pdf')),pg))
 for row in losses:
  a=row[col]
  value='($'+format(a/10,'.1f')+')' if a else '$0.0'
  assert str(row[0])+' '+value in t,(k,row[0])
assert 'between $150 M to $200 M annually' in clean(gettxt(next(D.glob('*/fiscal*/SB0451*FN001.pdf')),1))
assert '(137.2) (289.6)' in clean(gettxt(R/'sba23note.pdf',1))
assert '$108.5' in clean(gettxt(next(D.glob('*/fiscal*/HB1002*FN001.pdf')),2))
assert 'R48 / 01-27' in clean(gettxt(R/'dn-current.pdf',1))
assert calc(4000000,26)[-1]==(118000,11200,431)
assert calc(4000000,26)[1]==(126000,3200,123)
print('PASS 16 legislative estimates, budget figures, conditional range, pension transfer, next withholding notice and 2022 comparisons')
