from content import *
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from xml.sax.saxutils import escape,quoteattr
import math
for font,filename in [('Body','arial'),('Bold','arialbd'),('Book','georgia'),('BookB','georgiab'),('BookI','georgiai')]:
 pdfmetrics.registerFont(TTFont(font,'C:/Windows/Fonts/'+filename+'.ttf'))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold',italic='Body',boldItalic='Bold')
pdfmetrics.registerFontFamily('Book',normal='Book',bold='BookB',italic='BookI',boldItalic='BookB')
ink='#252119'
muted='#514b42'
ochre='#754717'
line='#cbbfa8'
wt='#faf5e9'
W,H=letter
x=43
full=W-2*x
N=6+math.ceil(len(sources)/11)
# Leave the checked date independent of the export date.
now=datetime.now().astimezone()
stamp=now.strftime('%b %d, %Y, %H:%M %z')
def link(u,t):return '<link href='+quoteattr(u)+' color="'+ochre+'"><u>'+escape(t)+'</u></link>'
def cite(keys):
 if isinstance(keys,str):keys=keys.split()
 return ' '.join(link(sources[k]['url'],'['+str(sources[k]['id'])+']') for k in keys)
class PDF:
 def __init__(self,r):
  self.r=r
  self.num=0
  self.c=canvas.Canvas(str(P/('brief-'+r['iso']+'-v1.pdf')),pagesize=letter,pageCompression=1)
  self.c.setTitle('Indiana income tax | '+r['day']+' | Power Map v'+VERSION)
  self.c.setAuthor('Heartbeat Observatory • Kite (Astra 6.3)')
  self.depth=[]
 def fixed(self,t,left,y,font='Body',size=11,color=ink,right=False):
  c=self.c;c.setFont(font,size);c.setFillColor(HexColor(color))
  (c.drawRightString if right else c.drawString)(left,y,t)
 def rule(self,at=None):
  self.c.setStrokeColor(HexColor(line));self.c.setLineWidth(.65);self.c.line(x,at or self.y,W-x,at or self.y)
 def p(self,t,size=13,leading=17,font='Body',color=ink,gap=8,keys=None):
  if keys:t+=' <font size="10.5">'+cite(keys)+'</font>'
  obj=Paragraph(t,ParagraphStyle('text',fontName=font,fontSize=size,leading=leading,textColor=HexColor(color),splitLongWords=0))
  w,h=obj.wrap(full,1000)
  self.y-=h
  obj.drawOn(self.c,x,self.y)
  self.y-=gap
 def note(self,t,keys=None):self.p(t,11.4,14.5,'Body',muted,7,keys)
 def label(self,t):self.p(t,12,15,'Bold',ochre,4)
 def h(self,t):self.p(t,17,21,'BookB',ink,6)
 def start(self,label,heading):
  self.num+=1
  self.fixed('Power Map',x,747,'BookB',17)
  self.fixed('INDIANA    /    '+label.upper(),W-x,747,'Bold',10.5,ochre,True)
  self.rule(733)
  self.y=718
  self.p(heading,24,29,'Book',ink,12)
  self.rule(54)
  self.fixed('Heartbeat Observatory    /    Dec 20, 2026    /    Version '+VERSION,x,36,'Body',10,muted)
  self.fixed(str(self.num)+'  /  '+str(N),W-x,36,'Bold',10,ink,True)
 def finish(self):
  self.depth.append(round(self.y));self.c.showPage()
 def first(self):
  r=self.r
  self.start('Dated check','Indiana’s individual income tax')
  self.p(NOTICE,12,15,'Bold',ochre,10)
  self.p('Reader claim  /  “'+CLAIM+'”',16,20,'Book',ink,13)
  self.label('SELECTED DATE   /   '+r['day'].upper())
  self.p(r['verdict']+'   ·   '+r['rate']+' state rate',26,32,'BookB',ink,9,r['law'])
  self.p('<b>Knowable then.</b> '+r['then'],keys=r['refs'])
  self.p('<b>Learned after.</b> '+r['after'],keys=r['extra'])
  self.p('<b>Now, December 20, 2026.</b> False at 2.95%. The scheduled 2.90% rate starts January 1, 2027.',keys='law25 code')
  self.note(scope,'term code')
  self.y-=4
  self.rule()
  self.y-=9
  self.label('ALL SIX CHECKS   /   INDIANA STATE RATE')
  for j,other in enumerate(rows):
   y=self.y-14
   if other==r:
    self.c.setFillColor(HexColor(wt));self.c.rect(x-4,y-4,full+8,22,stroke=0,fill=1)
   self.fixed(other['day'],x,y,'Bold' if other==r else 'Body',12)
   self.fixed(other['rate'],x+187,y,'Bold',12)
   self.fixed(other['verdict'],x+260,y,'Body',12)
   self.fixed(other['place'].split(' ·')[0]+'   ['+str(sources[other['law']]['id'])+']',x+337,y,'Body',11,ochre)
   self.c.linkURL(sources[other['law']]['url'],(x+332,y-3,W-x,y+13),relative=0)
   self.y-=22
  self.y-=5
  self.rule()
  self.y-=10
  self.p('Evidence as of '+ASOF+'    /    Version '+VERSION,11.5,14,'Bold',ink,4)
  self.note('Exported '+stamp+'    •    Numbered links open original records.')
  self.p(link(ROOT,'Current record')+'    /    '+link(ROOT+'#corrections','Correction history'),12,15,'Bold',ochre,3)
  self.note(ROOT.removeprefix('https://')+'#corrections')
  self.finish()
 def dates(self,i):
  self.start('Law then and now','The first cut and the new budget' if not i else 'Which year gets the next cut?')
  for r in rows[i:i+3]:
   self.h(r['day']+'    /    '+r['rate']+'    /    '+r['verdict'])
   self.p('<b>Knowable then.</b> '+r['then'],12.5,16,keys=r['refs'])
   self.p('<b>Learned after.</b> '+r['after'],12.5,16,keys=r['extra'])
   self.p('“'+r['excerpt']+'”',13,16,'BookI',ink,5,r['law'])
   self.note(r['place']+'    /    '+link(sources[r['form']]['url'],str(r['year'])+' IT-40, line 8')+' '+cite(r['form']))
   self.rule();self.y-=12
  self.note('Compared with December 20, 2026, the claim is false at 2.95%. Each excerpt is part of a tax-year clause. See the linked act for its full date range.','law25')
  self.finish()
 def action(self):
  self.start('Who acted','From proposal to law')
  self.note('The General Assembly sets the state rate. The 2013 act set the baseline at 3.23%. The reader claim is hypothetical. We attribute it to no official.','power law13')
  for y,h,b,t,k,mid,end,e in bills:
   self.h(f'20{y}   /   {b}')
   self.p(t,12,15,keys=k)
   self.p(mid,11,13,'Body',muted,5,['v'+v['tag'] for v in votes[y]])
   for v in votes[y]:
    self.p(f"<b>{v['date'].split(',')[0]} · {v['ch']} {v['tag']}</b> · {roll_text(v)}",11.5,14,'Body',ink,5,['v'+v['tag'],'j'+v['tag']])
   self.p(end,12,15,keys=e)
   self.y-=1
  self.note('Votes cover whole bills. The links give members’ names and the journal page.')
  self.finish()
 def challenge(self):
  self.start('Challenges','What am I missing?')
  for t,description,keys in notes:
   self.h(t)
   self.p(description,13,17,gap=15,keys=keys)
  self.h('Where agreement comes from')
  self.p(agreement,keys='law22 law23 law25 dor budget')
  self.p(gap,keys='code')
  self.finish()
 def history(self):
  self.start('Scope and corrections','What the evidence covers')
  self.h('Which year counts?')
  self.p(term,keys='term small newterm')
  self.p('A 2022 return filed in 2023 still used 3.23%. Line 7 shows Indiana adjusted gross income, line 8 calculates state tax, and line 9 covers county tax. Credits and the final amount owed are separate questions.',keys='law22 f2022')
  self.p('September revisions on the five returns do not tell us when they were first posted. We used the dated legislation for the January answers and the returns as a later check.',keys='f2022 f2023 f2024 f2025 f2026')
  self.h('Correction history')
  self.p('First edition, December 20, 2026. No published corrections. The new law replacing the old bulletin’s schedule was an update to the law. Both originals remain linked.',keys='march law23 scope23')
  self.label('SIMULATED TEST ONLY   /   DECEMBER 20, 2026, EASTERN TIME')
  self.p('The example below tests how we would correct a copied rate. Neither version was published as a finding.')
  self.p(link(ROOT+'#test-original','9:00 a.m. · Test original')+'    “'+demo['original']+'”')
  self.p('9:05 a.m. · Checking the law and state return reveals that the draft copied the prior year’s rate.',keys=demo['refs'])
  self.p(link(ROOT+'#test-corrected','9:17 a.m. · Test correction')+'    “'+demo['corrected']+'”')
  self.p('Time from detection to correction in the test was '+str(minutes)+' minutes.')
  self.note(link(ROOT+'#corrections','See corrections or report an error')+'    •    Include a public source, date and page.')
  self.note(credits)
  self.finish()
 def refs(self,i):
  self.start('Source directory','Original records and cross-checks')
  self.note('Tap a title to open the source. Page numbers count from the PDF cover. All links checked December 20, 2026. Forms may download directly.')
  for s in list(sources.values())[i:i+11]:
   self.p(link(s['url'],'['+str(s['id'])+']  '+s['title']),12.2,15,'Bold',ink,3)
   self.p(escape(s['detail']),11.7,14,'Body',muted,10)
  self.finish()
 def run(self):
  self.first();self.dates(0);self.dates(3);self.action();self.challenge();self.history()
  for i in range(0,len(sources),11):self.refs(i)
  assert self.num==N
  print(self.r['iso'],self.depth)
  self.c.save()
  assert min(self.depth)>54
if __name__=='__main__':
 assert all(proof(r) for r in rows)
 for row in rows:PDF(row).run()
