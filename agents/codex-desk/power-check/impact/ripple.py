"""The five rate examples and six date checks share the same integer rates."""
from content import *
FISCAL=["https://iga.in.gov/pdf-documents/122/2022/house/bills/HB1002/fiscal-notes/HB1002.04.ENRS.FN001.pdf","https://iga.in.gov/pdf-documents/123/2023/house/bills/HB1001/fiscal-notes/HB1001.06.ENRS.FN001.pdf","https://iga.in.gov/pdf-documents/124/2025/senate/bills/SB0451/fiscal-notes/SB0451.04.ENRH.FN001.pdf"]
for i,(tag,folder,detail) in enumerate([
 ('HB 1002','votes22/fiscal','March 11, 2022. Enrolled version, p. 4. Personal rate only. The later cuts were conditional.'),
 ('HB 1001','votes-later/fiscal23','May 1, 2023. Enrolled version, pp. 16-17. General Fund table and earlier-law assumption.'),
 ('SB 451','forms/fiscal25','April 8, 2025. Enrolled version, pp. 1-2. Potential annual effect per qualifying step.')]):
 k=['fn22','fn23','fn25'][i]
 add(k,'Legislative Services Agency • '+tag,detail,FISCAL[i]+'#page='+str([4,17,1][i]),folder+'/'+FISCAL[i].split('/')[-1])
add('transfers','HB 1002 • Reserve transfer','March 11, 2022. Enrolled fiscal statement, p. 2. General Fund and pre-1996 teachers’ retirement account.',FISCAL[0]+'#page=2','votes22/fiscal/HB1002.04.ENRS.FN001.pdf')
add('sba23','State Budget Agency • Budget notes','June 2023 as-passed estimates. Notes to Statements, p. 1, note 2. Sections 95, 110, 233 and 262.',url('sba23note.pdf')+'#page=1','evidence/sba23note.pdf')
add('letter','State Budget Agency • Reserves','Budget director’s letter, June 12, 2023, p. 1. Combined balances and purpose.',url('letter23.pdf')+'#page=1','evidence/letter23.pdf')
add('fy','State Budget Agency • Budget process','Opening paragraph, fiscal year dates. Checked December 20, 2026.',url('statebudget.html'),'evidence/statebudget.html')
add('payroll','Revenue Department • Withholding','Withholding Income, opening paragraphs for employers. Checked December 20, 2026.',url('business.html'),'evidence/business.html')
add('dn','Revenue Department • Employer tables','Notice 1, R48, pp. 1-3. Effective January 1, 2027. Future example of the two calculations. This file changes.',url('dn-current.pdf')+'#page=3','evidence/dn-current.pdf')
add('test','SEA 451 • Future revenue test','2025 enrolled act, §1(b)(9), p. 2 and §1(e), pp. 6-7. First test in 2028.',url('act25.pdf')+'#page=6','evidence/act25.pdf')
# Tenths of millions, as printed by LSA. Columns use different baselines.
losses=[[2023+i,a,b] for i,(a,b) in enumerate(zip([874,1815,2475,3182,4579,6080,7692,9421],[0,1169,2458,3193,3317,2753,1427,0]))]
basis=[int(r['rate'].replace('.','').replace('%','')) for r in rows]
def calc(cents,periods):
 tax=[(cents*bp+5000)//10000 for bp in basis]
 return [(cost,tax[0]-cost,(tax[0]-cost+periods//2)//periods) for cost in tax]
def money(n):
 return f'${n//100:,}.{n%100:02d}'
summary='Indiana taxes a flat share of the income left after state adjustments. At 3.15%, that is $3.15 per $100. The rate fell from 3.23% in 2022 to 3.15% in 2023 and kept falling each year through 2026. County tax still applies separately.'
method='Use the same taxable income each year. Multiply by the state rate, round to cents, then subtract that tax from the 2022 amount. Divide the annual difference by the number of checks and round to cents.'
limits='This estimate starts at IT-40 line 7. It skips exemptions, deductions, credits and county tax. Gross pay can differ from taxable income. Your paycheck and refund can differ from this illustration.'
flow=[
 ('You','On Indiana’s IT-40, line 7 is the income used for state tax. Line 8 applies the rate. County tax is separate on line 9.','f2026 code'),
 ('Your employer','Employers withhold both taxes. Payroll tables account for allowances, so paychecks can differ from our estimate. The next table starts January 1, 2027.','payroll dn'),
 ('The state','A lower rate means less revenue than the same income would produce under the older rate. Indiana compares laws by fiscal year, July 1 through June 30. Total collections can still rise if incomes grow.','fn22 fn23 fy')]
estimates=[
 ('2022 law','The original estimate assumed all later revenue and pension tests would pass. The 2023 law replaced that schedule.','fn22 note23'),
 ('2023 law','The new estimate measured the extra cut against the earlier schedule, assuming its tests would have passed. The two columns have different starting points. Never add them.','fn23'),
 ('2025 law','This law kept the 2026 and 2027 rates. The first possible added loss is in fiscal 2030. At 2025 revenue levels, analysts estimated $150 million to $200 million less per year for each qualifying cut of 0.05 percentage points.','law25 fn25'),
 ('What triggers a cut?','For the first step, the budget agency checks in 2028 whether General Fund revenue grew at least 3.5% in each fiscal year from 2025 through 2028 and the 2029 forecast meets the same test. The outcome is still open.','law25 test')]
funding=[
 ('A transfer within the state','In 2022, analysts estimated that a transfer cap would leave $108.5 million more in the General Fund in fiscal 2023 and send that much less to the teachers’ pre-1996 retirement account than previously expected. Moving money between accounts creates no new state revenue.','transfers'),
 ('Other budget changes','For fiscal 2024 and 2025, the budget showed annual General Fund gains of $2.2 million from cigarette tax distributions, $2 million from fireworks fees and $10.7 million from court fees. The budget director described reserves as protection in a downturn.','sba23 letter')]
questions=[
 ('Why do two state estimates differ?','For fiscal 2024 and 2025, legislative analysts estimated $116.9 million and $245.8 million less. The budget agency put the same rate provision at $137.2 million and $289.6 million less. We found no explanation reconciling the figures. We keep both estimates separate.','fn23 sba23'),
 ('What paid for the cut?','The records show transfers, other revenue and reserves. We found no dollar-for-dollar replacement tied to this rate cut or proof that it caused a particular program to lose funding. That would take a budget record linking the two.','transfers sba23 letter')]
