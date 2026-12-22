"""Read the dated Indiana originals. Publish a new edition only after checking new evidence."""
from pathlib import Path
from datetime import datetime, timezone
import json, re, subprocess, os
from urllib.parse import quote
APP=Path(__file__).resolve().parent
D=APP.parent
R=D/'evidence'
S=Path('C:/Users/lilli/Projects/heartbeat-observatory/powermap')
P=Path(os.environ.get('POWER_OUTPUT', D/'release-1.1/powermap/indiana/income-tax'))
P.mkdir(exist_ok=True,parents=True)
ROOT='https://powermap.heartbeatobservatory.com/indiana/income-tax/'
ASOF='December 20, 2026'
VERSION='1.1'
CLAIM='Indiana’s individual income tax rate is already 3.15% this year.'
NOTICE='For education only. This is not legal advice.'
SCOPE='Indiana • Full-year resident • Tax year starts January 1 • State tax only'
def gettxt(f,n=0,e=0):
 return subprocess.run(['pdftotext','-enc','UTF-8','-layout']+(['-f',str(n),'-l',str(e or n)] if n else [])+[str(f),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace')
def parse_votes(p):
 t=gettxt(p,1).replace('\r','')
 result={}
 for m in re.finditer(r'(?ms)^([YNE][ A-Z]+) - (\d+)[ \t]*\n(.*?)(?=^[YNE][ A-Z]+ - |\Z)',t):
  lab,n,group=m.groups()
  entries=[w.strip() for w in re.split(r'\s{2,}|\n',group.strip()) if w.strip() and not w.strip().startswith('v. 1.1')]
  key=''.join(lab.split()).title().replace('Notvoting','Not voting')
  assert len(entries)==int(n), (p.name,key,n,len(entries))
  result[key]=sorted(entries)
 return result
sources={}
def add(k,title,detail,url,file=None):
 assert k not in sources and url.startswith('https://')
 path=D/file if file else None
 if path:assert path.is_file(),path
 fetched=datetime.fromtimestamp(path.stat().st_mtime,timezone.utc).isoformat(timespec='seconds') if path else None
 sources[k]=dict(id=len(sources)+1,title=title,detail=detail,url=url,fetched=fetched)
def url(name):return (R/(name+'.url')).read_text(encoding='utf8').strip()
iga='https://iga.in.gov/'
base={22:iga+'pdf-documents/122/2022/house/bills/HB1002/HB1002',23:iga+'pdf-documents/123/2023/house/bills/HB1001/HB1001',25:iga+'pdf-documents/124/2025/senate/bills/SB0451/SB0451'}
add('law22','2022 • House Enrolled Act 1002','Public Law 138-2022, §4, p. 3. IC 6-3-2-1(b)(3) and (4). Effective July 1, 2022.',base[22]+'.04.ENRS.pdf#page=3','votes22/HB1002.04.ENRS.pdf')
add('law23','2023 • House Enrolled Act 1001','Public Law 201-2023, §95, pp. 140-142. IC 6-3-2-1(a)(5) to (8). Effective January 1, 2024.',url('act23.pdf')+'#page=142','evidence/act23.pdf')
add('law25','2025 • Senate Enrolled Act 451','Public Law 80-2025, §1, pp. 1-2. IC 6-3-2-1(b)(7) and (8). Effective July 1, 2025.',url('act25.pdf')+'#page=2','evidence/act25.pdf')
add('scope23','2023 • First year covered','HEA 1001, §296, p. 259. Applicability of §95 to years starting after December 31, 2023.',url('act23.pdf')+'#page=259','evidence/act23.pdf')
add('law13','2013 • House Enrolled Act 1001','§82, p. 157. IC 6-3-2-1(a)(3). Effective July 1, 2013. First calendar year at 3.23% was 2017.','https://www.in.gov/sba/files/AP_2013_0_0_1_HEA_1001.pdf#page=157','forms/HEA-1001-2013.pdf')
add('term','Indiana Code • Taxable year','2022 edition. IC 6-3-1-16. Title 6, article 3, chapter 1, section 16.',iga+'ic/2022/Title_6.html#6-3-1-16','evidence/term.html')
add('power','Indiana Constitution • Taxing power','2026 edition. Article 10, §8, p. 31. Income tax authority added in 1932.',url('constitution.pdf')+'#page=31','evidence/constitution.pdf')
add('note22','Revenue Department • 2022 laws','2022 Legislative Synopsis, p. 64. HEA 1002, individual income tax.',url('dor22.pdf')+'#page=64','evidence/dor22.pdf')
add('march','Revenue Department • Earlier schedule','Income Tax Information Bulletin 3, March 2023 edition, p. 3. Rates for 2023 and 2024.',url('bulletin.pdf')+'#page=3','evidence/bulletin.pdf')
add('note23','Revenue Department • 2023 laws','2023 Legislative Synopsis, p. 60. HEA 1001, revised rate schedule.',url('dor23.pdf')+'#page=60','evidence/dor23.pdf')
add('dor','Indiana Department of Revenue','Rates, fees and penalties. Individual income tax, checked December 20, 2026. This page can change.',url('dor.html'),'evidence/dor.html')
add('budget','State Budget Agency • Calendar years','State Budget Committee presentation, December 18, 2026, p. 6. Individual income tax rates.','https://www.in.gov/sba/files/2.%20Presentation%20to%20the%20State%20Budget%20Committee%20-%20December%2018,%202026.pdf#page=6','forms/SBA-forecast-2026-12-18.pdf')
for i,num in enumerate([15386,15790,16344,16914,17294]):
 y=2022+i
 add('f'+str(y),f'{y} • Indiana IT-40',f'Full-year return. State Form 154, R{21+i}, September {y} revision, p. 1, lines 7 to 9.','https://forms.in.gov/Download.aspx?id='+str(num)+'#page=1',f'forms/IT-40-{y}.pdf')
add('ey','EY • Tax Alert 2025-0991','May 6, 2025, second paragraph on acceleration. Secondary account, disputed for 2026.',url('ey.html'),'evidence/ey.html')
add('kip','Kiplinger • Indiana tax guide','Updated February 24, 2026. Indiana income taxes section, disputed for 2025.',url('kip.html'),'evidence/kip.html')
add('draft22','2022 • House Bill 1002 as introduced','January 4, cover and §22, PDF p. 25 (printed p. 24). Compare the 2024 proposal.',base[22]+'.01.INTR.pdf#page=25','votes22/HB1002.01.INTR.pdf')
add('brown','Rep. Tim Brown • House release','January 21, 2022. Brown’s description of the proposed cut, opening paragraphs.',url('brown.html'),'evidence/brown.html')
add('draft23','2023 • House Bill 1001 as introduced','January 12, cover. Authors and first reading of the budget bill.',base[23]+'.01.INTR.pdf#page=1','votes-later/HB1001.01.INTR.pdf')
add('draft25','2025 • Senate Bill 451 as amended','March 27 House committee print, cover. First reading and amendment dates.',base[25]+'.03.COMH.pdf#page=1','votes-later/SB0451.03.COMH.pdf')
votes={}
for y,ch,n,jpage,date,tally in [
 (22,'Senate',374,2667,'March 9',[50,0,0,0]),(22,'House',400,1197,'March 9',[82,17,1,0]),
 (23,'House',565,2143,'April 28',[70,27,3,0]),(23,'Senate',538,4387,'April 28',[39,10,0,1]),
 (25,'House',347,1930,'April 1',[74,18,5,3]),(25,'Senate',354,4115,'April 7',[48,0,1,1])]:
 tag=str(n)
 folder='votes22' if y==22 else 'votes-later'
 bill=base[y].split('/')[-1]
 f=f'{bill}.{n}_{ch[0]}.pdf'
 journal=str(2000+y)+('-Combined-Journals.pdf' if y!=25 else '-Journals-of-the-House-and-Senate.pdf')
 day=date+', '+str(2000+y)
 motion='Conference report 1' if y!=25 else ('Third reading, amended bill' if ch=='House' else 'Concurrence in House changes')
 groups=parse_votes(D/folder/f)
 assert [len(groups[k]) for k in ['Yea','Nay','Excused','Not voting']]==tally
 assert sum(tally)==(100 if ch=='House' else 50)
 add('v'+tag,f'{ch} roll {n} • {bill}',f'{day}. {motion}. Individual votes, p. 1.',base[y].rsplit('/',1)[0]+'/rollcalls/'+f,folder+'/'+f)
 add('j'+tag,f'{2000+y} • {ch} journal',f'{day}. Roll {n}, combined journals, PDF p. {jpage}.',iga+'publications/combined_journal/'+journal+'#page='+str(jpage),folder+'/'+journal)
 votes.setdefault(y,[]).append(dict(tag=tag,ch=ch,date=day,motion=motion,groups=groups,tally=tally))
for y,name,day,bill in [(22,'Eric Holcomb','March 15','HEA 1002'),(23,'Eric Holcomb','May 4','HEA 1001'),(25,'Mike Braun','April 16','SEA 451')]:
 watch='https://www.in.gov/gov/newsroom/2026-bill-watch/2025-bill-watch/' if y==25 else url(f'gov{y}.html')
 add('gov'+str(y),f'Governor {name} • {2000+y} Bill Watch',f'{bill} row. Signed {day}, {2000+y}.',watch,f'evidence/gov{y}.html' if (R/f'gov{y}.html').exists() else None)

add('small','2022 • Taxable year, PDF','IC 6-3-1-16, chapter 1, p. 19. Smaller alternative to the web edition.',iga+'ic/2022/Title_6/Article_3/Chapter_1.pdf#page=19','votes22/Chapter_1.pdf')
add('newterm','2026 • Taxable year, PDF','IC 6-3-1-16, chapter 1, p. 25. Same calendar-year rule.',url('term26.pdf')+'#page=25','evidence/term26.pdf')
add('code','2026 • Indiana Code, rate schedule','IC 6-3-2-1(b)(3) to (8), chapter 2, p. 2. Compare the enacted amendments.',url('rates26.pdf')+'#page=2','evidence/rates26.pdf')
