from evidence import *
from datetime import date
def record(iso,rate,law,place,excerpt,then,after,refs,extra):
 day=date.fromisoformat(iso)
 return dict(iso=iso,year=day.year,day=f'{day:%B} {day.day}, {day.year}',short=f'{day:%b} {day.day}',rate=rate,verdict='True' if rate=='3.15%' else 'False',law=law,place=place,excerpt=excerpt,then=then,after=after,refs=refs.split(),extra=extra.split(),form='f'+str(day.year))
rows=[
 record('2022-07-01','3.23%','law22','HEA 1002 §4 · p. 3 · (b)(3)','before January 1, 2023, three and twenty-three hundredths percent (3.23%).',
 'The law took effect July 1. The tax year had already begun on January 1, so it kept the old rate. The cut was for years starting after December 31, 2022.',
 'The 2022 return still used 3.23%, even if filed in 2023. The next law changed 2024 without reopening 2022.','law22 law13','f2022 scope23'),
 record('2023-01-01','3.15%','law22','HEA 1002 §4 · p. 3 · (b)(4)','after December 31, 2022, and before January 1, 2025, three and fifteen hundredths percent (3.15%).',
 'The first qualifying year began that morning. Under the law then in force, 2024 was scheduled for the same rate.',
 'The March bulletin still showed both years at 3.15%. The law signed May 4, 2023 changed only future years, starting with 3.05% in 2024.','law22','march gov23 law23 scope23'),
 record('2024-01-01','3.05%','law23','HEA 1001 §95 · pp. 141-142 · (a)(5)','before January 1, 2025, three and five-hundredths percent (3.05%).',
 'The new budget law replaced the earlier 3.15% schedule. Its rate section took effect January 1 and covered years starting after December 31, 2023.',
 'The 2024 return and the December 2026 budget table confirm 3.05%. The older bulletin described a schedule that changed.','law23 scope23 law22','f2024 budget march'),
 record('2025-01-01','3.00%','law23','HEA 1001 §95 · p. 142 · (a)(6)','before January 1, 2026, three percent (3%).',
 'The 2023 budget law set three percent for the year beginning that day. The 3.05% period had ended.',
 'The act signed April 16, 2025 kept 3.00% for 2025. The return confirms it, despite a later guide giving the previous year’s rate.','law23 scope23','gov25 law25 f2025 kip'),
 record('2026-01-01','2.95%','law25','SEA 451 §1 · p. 2 · (b)(7)','before January 1, 2027, two and ninety-five hundredths percent (2.95%).',
 'The 2023 law scheduled 2.95%. The 2025 act kept that rate for 2026. A May 2025 alert put the next cut a year too early.',
 'The 2026 return and the December 18 budget table confirm the rate. Neither is needed to decide what the law said in January.','law23 law25 ey','f2026 budget'),
 record('2026-12-20','2.95%','law25','SEA 451 §1 · p. 2 · (b)(7)','before January 1, 2027, two and ninety-five hundredths percent (2.95%).',
 'The state rate is 2.95% for 2026. The next cut to 2.90% is scheduled for January 1, 2027. It hasn’t started yet.',
 'This is the latest check. No later evidence is included. The 2027 rate is still a future change.','law25 code budget','law25')]
bills=[
 (22,'The first cut','House Bill 1002',
 'Rep. Tim Brown’s bill was first read January 4, 2022. He described the proposal publicly on January 21. His draft proposed 3.15% in 2023 and 3.10% in 2024. The final compromise kept 3.15% for both years.',
 'draft22 brown law22','The final votes were just after midnight on March 9 during the March 8 sitting.',
 'Gov. Eric Holcomb signed March 15, 2022. Section 4 took effect July 1. The first lower calendar-year rate began January 1, 2023.','gov22 law22 note22'),
 (23,'A new schedule','House Bill 1001',
 'Rep. Jeffrey Thompson led the budget bill, first read January 12, 2023. The final budget set a faster series of cuts. Bill authorship alone cannot tell us who wrote each line.',
 'draft23 law23','Both chambers accepted the final conference report on April 28.',
 'Gov. Eric Holcomb signed May 4, 2023. Sections 95 and 296 made the new schedule apply from January 1, 2024. The first three calendar years were 3.05%, 3.00% and 2.95%.','gov23 law23 scope23 note23'),
 (25,'The next cut stays in 2027','Senate Bill 451',
 'Sen. Travis Holdman’s bill was first read January 13, 2025. The Senate committee amended it January 21. The House committee amended it March 27. The final law kept the 2026 and 2027 rates.',
 'draft25 law23 law25','The House passed the amended bill. The Senate then accepted the changes.',
 'Gov. Mike Braun signed April 16, 2025. Section 1 took effect July 1. It retained 2.95% for 2026 and 2.90% for 2027. Later conditional cuts are outside this check.','gov25 law25 code')]
notes=[
 ('Why July meant January','The effective date tells us when the law took force. The rate clause asks when the tax year began. July 1, 2022 changed the rule in the book. January 1, 2023 was the first start date that qualified.','law13 law22 note22'),
 ('Why the old bulletin looks right','In March 2023 the revenue department still showed 3.15% for 2024. That was the schedule when it wrote the bulletin. A law signed May 4 replaced it before 2024 began.','march gov23 scope23 law23'),
 ('Was 2025 really 3.05%?','Kiplinger’s guide, updated February 24, 2026, gives 3.05% for 2025. That was the 2024 rate. The budget act, the revenue department and the 2025 return agree on 3.00%.','kip law23 note23 f2025'),
 ('Did 2.90% arrive in 2026?','EY’s May 6, 2025 alert says the cut moved to 2026. In the signed act, paragraph (7) keeps 2.95% for 2026. Paragraph (8) starts 2.90% after December 31, 2026. The state’s current code and rate page agree.','ey law25 code dor')]
term='Indiana generally follows the tax year on the federal return. If no federal return is filed, the calendar year applies. The filing date does not decide the rate.'
scope='This check covers the state rate on Indiana adjusted gross income for a full-year resident with a January 1 start. County tax, credits, withholding, nonresidents and other tax periods are outside the example.'
gap='A retroactive amendment or a binding court order covering these years could change the answer. We checked the acts, code, votes and state guidance. We did not search every court docket or archive. First posting dates for the returns remain unverified.'
agreement='One chain of Indiana laws sets the rates. The revenue department and State Budget Agency separately show how the state uses that schedule. They rely on the same law. We counted one legal basis per answer. We recorded no blind votes by AI models.'
credits='Built by Kite (Astra 6.3). Claude coordinated the work. Vex reviewed the plan.'
demo=dict(original='The 2025 state rate was 3.05%.', corrected='The 2025 state rate was 3.00%.',draft='2026-12-20T09:00:00-05:00',detected='2026-12-20T09:05:00-05:00',fixed='2026-12-20T09:17:00-05:00',refs=['law23','f2025'])
minutes=int((datetime.fromisoformat(demo['fixed'])-datetime.fromisoformat(demo['detected'])).total_seconds()/60)
def proof(r):
 # Never infer a missing dated clause from a later form or another year.
 text=r.get('excerpt','')
 if not (text and r.get('place') and sources.get(r.get('law'),{}).get('url')):return False
 value=re.search(r'\(([0-9.]+)%\)',text)
 return bool(value and f'{float(value[1]):.2f}%'==r['rate'] and r['verdict']==('True' if r['rate']=='3.15%' else 'False'))
def roll_text(v):
 return ', '.join(f'{n} {lab}' for n,lab in zip(v['tally'],('yes','no','excused','not voting')) if n or lab in ('yes','no'))
