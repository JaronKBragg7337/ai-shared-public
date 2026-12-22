from ripple import *
from html import escape as esc
import sys
def asset(f): return (APP/f).read_text(encoding='utf8')
def ext(k,label,cl='action',**kw):
 s=sources[k]
 return f'<a class="{cl}" href="{esc(s["url"])}" aria-label="{esc(label+" · "+s["title"])}" title="{esc(s["title"]+" · "+s["detail"])}">{esc(label)}</a>'
def refs(keys):
 if type(keys)==str:keys=keys.split()
 return ' '.join(ext(k,'['+str(sources[k]['id'])+']','cite') for k in keys)
def para(t,keys):return '<p>'+esc(t)+' '+refs(keys)+'</p>'
def point(t,description,keys):return f'<div class="point"><h3>{esc(t)}</h3>{para(description,keys)}</div>'
def source(k):
 s=sources[k]
 return f'<a class="source" id="source-{s["id"]}" href="{esc(s["url"])}"><b>[{s["id"]}] {esc(s["title"])} ↗</b><small>{esc(s["detail"])}</small></a>'
# Use the site's published questions mailbox. Build a draft only and never put personal details into the template.
address=re.search(r'href="mailto:([^"?]+)"',(S.parent/'privacy'/'index.html').read_text(encoding='utf8')).group(1)
assert re.fullmatch(r'[\w.+-]+@[\w.-]+',address)
def report(r):
 body='Power Map, Indiana income tax\n'+ROOT+'#'+r['iso']+'\nEdition '+VERSION+' • '+r['day']+'\n\nWhat is wrong?\n\nWhich public source should we check? Include its date, page or section.\n\nPlease leave out personal and tax details.'
 return '<a href="mailto:'+esc(address)+'?subject='+quote('Power Map correction | '+r['day'])+'&amp;body='+quote(body,safe='')+'">Report an error</a>'
def button_date(r):return f'<a href="#{r["iso"]}" aria-label="{r["day"]}">{r["short"]}<b>{r["year"]}</b></a>'
def cview(r,title,mark=False):
 rate=r['rate'] if proof(r) else 'Unknown'
 verdict=r['verdict'] if proof(r) else 'Unknown'
 if mark:rate='<mark>'+rate+'</mark>'
 return f'<div><div class="eyetag">{title}</div><small>{r["day"]}</small><b>{rate}</b>{verdict} {refs([r["law"]])}</div>'
def payoff():
 examples=calc(4000000,26)
 rows_html=''
 for i,(r,(tax,delta,pay)) in enumerate(zip(rows,examples)):
  width=round((basis[0]-basis[i])*100/(basis[0]-basis[-1]),2)
  rows_html+=f'''<li data-points="{basis[i]}">
   <div class="payrow"><span><strong>{r["day"]}</strong> · {r["rate"]} {refs(r["law"])}</span><span><b data-tax>{money(tax)}</b> state tax</span></div>
   <div class="track" aria-hidden="true"><span style="width:{width}%"></span></div>
   <span class="fine" data-change>{money(delta)} less per year · {money(pay)} less per check</span>
  </li>'''
 table=''.join(f'<tr><th scope="row">{fy}</th><td>{a/10:,.1f}</td><td>{b/10:,.1f}</td></tr>' for fy,a,b in losses)
 return f'''<aside id="impact" aria-labelledby="why-title">
 <h2 id="why-title">What is this, and what does it change?</h2>
 <p>Indiana takes a flat share of your taxable income. <strong>3.15% means $3.15 per $100.</strong> That was a cut from 3.23% in 2022. The rate fell each year through 2026. County tax still applies separately. {refs('code f2026')}</p>
 <p class="example"><b>Estimate</b> · On $40,000 of taxable income, the state tax fell from $1,292 in 2022 to $1,180 in 2026. That’s <strong>$112 less a year</strong>, about $4.31 per check over 26 checks. {refs('code')}</p>
 <details id="estimate" class="more">
 <summary>Try an income and compare paychecks</summary>
 <p class="fine">Estimate only · This example uses the taxable amount on line 7, which can be less than your salary. {refs('f2026')}</p>
 <div id="inputs" hidden>
 <label for="annual">Yearly Indiana taxable income ($)</label>
 <input type="text" id="annual" value="40,000" inputmode="decimal" autocomplete="off" spellcheck="false" aria-describedby="inputHelp problem" maxlength="24">
 <div class="presets" aria-label="Example taxable incomes">
 <button data-income="25000">$25,000</button><button data-income="40000">$40,000</button><button data-income="60000">$60,000</button>
 </div>
 <label for="checks">Paychecks per year</label>
 <select id="checks"><option value="52">Weekly · 52</option><option value="26" selected>Every two weeks · 26</option><option value="24">Twice a month · 24</option><option value="12">Monthly · 12</option></select>
 <p class="fine" id="inputHelp">Calculated here in your browser. No income is sent or saved by the calculator.</p>
 <p id="problem" role="alert" hidden></p>
 </div>
 <div id="numbers">
 <div id="pay-result" role="status" aria-live="polite" aria-atomic="true"><b id="pay-big">$112.00 less per year</b><span id="pay-small">$4.31 less per check · 2026 compared with 2022</span></div>
 <h3 class="kicker">State tax and savings from 2022</h3>
 <p id="amount-line" class="fine">$40,000.00 taxable income · 26 checks per year</p>
 <p class="fine">Longer bars mean more dollars saved per year. Both 2026 dates use the same annual rate.</p>
 <ol class="paylist">{rows_html}</ol>
 </div>
 <p class="fine">{limits} {refs('f2026 payroll')}</p>
 <p class="fine">{method}</p>
 <p class="fine">The dated PDFs use the fixed $40,000 example with 26 checks.</p>
 </details>
 <details class="more" id="ripple">
 <summary>Follow the money through the state</summary>
 <div class="branches">{''.join(f'<div class="piece"><h3>{t}</h3>{para(desc,k)}</div>' for t,desc,k in flow)}</div>
 <h3 class="point">How much less did the state expect?</h3>
 <p>Indiana’s Legislative Services Agency estimated <strong>$87.4 million less</strong> in the General Fund in fiscal 2023 from the first rate cut. These are estimates compared with the rules each bill replaced. They do not measure actual collections. {refs('fn22 fn23')}</p>
 {para('For the 2022 law, analysts assumed all later revenue and pension tests would pass. The 2023 law replaced that schedule.',estimates[0][2])}
 {para('In 2023, lawmakers accelerated the cuts. '+estimates[1][1],estimates[1][2])}
 <table class="fiscal"><caption>Estimated annual reduction in state revenue<br>Millions of dollars · Individual rate only</caption>
 <thead><tr><th scope="col">Fiscal year</th><th scope="col">2022 law<br>{refs('fn22')}</th><th scope="col">2023 law<br>{refs('fn23')}</th></tr></thead><tbody>{table}</tbody></table>
 <p class="fine">A zero means no additional loss in that estimate. The 2022 column preserves the original forecast even after the law changed.</p>
 {''.join(point(*d) for d in estimates[2:])}
 <h3 class="point">Where else did money move?</h3>
 {''.join(para(d,k) for _,d,k in funding)}
 <p>None of these records ties the cut to a specific loss of services.</p>
 <div class="links"><a href="#challenge">Compare the two state estimates ↓</a></div>
 </details>
 </aside>'''

def answer(r):
 key=r['iso']
 valid=proof(r)
 latest=rows[-1]
 if not valid:
  return f'<article class="record" id="{key}"><div class="answer"><h2>{r["day"]} · Unknown</h2><p>Missing dated text for {r["place"]}. We cannot test this year against a different version.</p></div><div class="links">{report(r)}<a href="#corrections">Correction history</a></div></article>'
 prev,now=(r,latest) if r!=latest else (rows[1],latest)
 diff=prev['rate']!=now['rate']
 return f'''<article class="record" id="{key}" aria-label="Answer for {r['day']}">
 <div class="answer">
 <h2><time datetime="{key}">{r['day']}</time><span class="verdict {r['verdict'].lower()}">{r['verdict']}</span></h2>
 <div class="measure"><strong class="number">{r['rate']}</strong><span>Indiana state rate</span></div>
 <h3 class="eyetag">Knowable then</h3>
 {para(r['then'],r['refs'])}
 <p class="locator">{r['place']}</p>
 <div class="pair"><button class="action" hidden aria-controls="exact-{key}" aria-expanded="false">Exact words</button>{ext(r["law"],'Official copy ↗')}</div>
 <div id="exact-{key}" class="quoted">
 <p class="fine">Excerpt · Indiana Code 6-3-2-1 · {r['place']}</p>
 <blockquote>“{esc(r["excerpt"])}”</blockquote>
 <p class="fine">This paragraph covers a year starting January 1, {r['year']}. Read it with the start date in the same paragraph. {refs([r['law']])}</p>
 </div>
 <h3 class="kicker">Learned after</h3>
 {para(r['after'],r['extra'])}
 <div class="timeview" aria-label="Then and now">
 {cview(prev,'Then')}{cview(now,'Now',diff)}
 </div>
 <p class="fine">{"Same rate on both dates." if not diff else "The highlighted rate changed."} “Now” means the latest check.</p>
 <div class="links">{ext('small','Tax year definition · p. 19 ↗','')}{ext(r['form'],str(r['year'])+' return · line 8 ↗','')}</div>
 </div>
 <div class="rail"><a class="action primary" href="brief-{key}-v1-1.pdf">↓ &nbsp; PDF · all six dates</a><a href="#challenge">What am I missing?</a></div>
 <div class="links">{report(r)}<a href="#corrections">Correction history</a></div></article>'''
def roll(v):
 tag=v['tag']
 names=''.join(f'<p><strong>{label} ({len(names)})</strong> · '+ ' · '.join(esc(t) for t in names)+'</p>' for label,names in v['groups'].items() if names)
 return f'''<div class="ballot">
 <strong>{v["ch"]} {tag}</strong> · {v["date"]}<br>{v["motion"]} {refs(['v'+tag,'j'+tag])}
 <p>{roll_text(v)}</p>
 <details><summary>Who voted in {v['ch']} roll {tag}?</summary>{names}
 <div class="links">{ext('v'+tag,'Roll call ↗','')}{ext('j'+tag,'Journal page ↗','')}</div></details>
 </div>'''
def bill(y,h,b,t,k,mid,end,e):
 return f'''<div class="piece"><div class="kicker">20{y} · {b}</div><h3>{h}</h3>
 {para(t,k)}{para(mid,['v'+v['tag'] for v in votes[y]])}
 {''.join(roll(v) for v in votes[y])}{para(end,e)}
 <div class="links">{ext('draft'+str(y),'Bill print ↗','')}{ext('gov'+str(y),'Signature record ↗','')}{ext('law'+str(y),'Enrolled act ↗','')}</div></div>'''
def fixture(key,label,word,time):
 return f'<div class="demo" id="{key}"><strong>{label} · {time} ET</strong><p>“{demo[word]}”</p><p class="fine">Test only · December 20, 2026</p></div>'
def render():
 return f'''<!-- hb:no-phone --><!-- hb:no-editor -->
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#faf6eb">
<meta name="power-edition" content="in-income-tax-2026-12-20-v{VERSION}">
<title>Indiana income tax by year | Power Map | Heartbeat Observatory</title>
<meta name="description" content="When did Indiana’s income tax fall to 3.15%? Check six dates against the acts, votes and state returns. Evidence as of December 20, 2026.">
<link rel="canonical" href="{ROOT}">
<style>{asset('style.css')}</style>
</head>
<body>
<a href="#main" class="skip">Skip to the claim</a>
<header><div class="mast">
<a class="brand" href="/" aria-label="Power Map home">
<svg width="32" height="32" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 30h30M5 26h26M7 23h22M6 15h24M10 15a8 8 0 0 1 16 0M18 7V2l5 1.5L18 5M9 18v5m6-5v5m6-5v5m6-5v5"/><path d="M1 11l4 1m-1-7 4 3m27 3-4 1m1-7-4 3"/></svg>
Power Map</a>
<button id="mode" hidden><svg width="17" height="17" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="10" cy="10" r="8"/><path d="M10 2v16a8 8 0 0 0 0-16" fill="currentColor"/></svg><span>Dark</span></button></div></header>
<main id="main">
<p class="eyebrow">Indiana &nbsp; / &nbsp; Reader claim</p>
<h1>“{CLAIM.replace('3.15%','<em>3.15%</em>')}”</h1>
<p class="notice">Full-year Indiana resident · State tax only<br>{NOTICE}</p>
<p class="printonly">{SCOPE}. Evidence as of {ASOF}. Version {VERSION}.<br>{ROOT}#corrections</p>
{payoff()}
<div class="caption" id="picker"><strong>Choose a date</strong><span>Checked Dec 20, 2026</span></div>
<nav class="dates" aria-label="Date of the claim">{''.join(button_date(r) for r in rows)}</nav>
<p class="visuallyhidden" id="status" role="status"></p>
<noscript>All six dated answers and excerpts appear below.</noscript>
{''.join(answer(r) for r in rows)}
<p class="fine">Full-year resident · January 1 start · Excludes county tax. {refs('term code')}</p>
<nav class="jump" aria-label="Explore this check"><a href="#law">Tax year</a><a href="#votes">Who voted</a><a href="#agreement">Agreement</a><a href="#sources">Sources</a></nav>
<section id="law"><p class="kicker">Reading the law</p><h2>When did the cut count?</h2>
{para(scope,'code f2026')}
{para(term,'term small newterm')}
<blockquote>“the taxable year of such taxpayer as shown on his return” {refs('term')}</blockquote>
<div class="links">{ext('term','Official definition ↗','')}{ext('small','Smaller PDF · p. 19 ↗','')}</div>
{''.join(point(*n) for n in notes[:2])}
<h3 class="kicker">Check the state returns</h3>
<p>The Indiana Department of Revenue (DOR) puts the state calculation on line 8. Compare line 7 for income and line 9 for county tax. The year on the return matters, even if it was filed later.</p>
{''.join(ext(r['form'],str(r['year'])+' IT-40 · line 8 · '+r['rate']+' ↗','resource') for r in rows[:5])}
<p class="fine">Each form shows a September revision. The first posting dates are unknown. We used laws already public for the January checks. {refs('budget')}</p>
</section>
<section id="votes"><p class="kicker">From proposal to law</p>
<h2>Who made the decision?</h2>
{para('Indiana’s constitution lets the General Assembly set income tax rates. The earlier 2013 act set the 3.23% baseline. Here are the three later measures behind the dates above.','power law13 code')}
<p>These are votes on whole bills. A yes vote alone does not tell us why a member voted that way. The claim is a reader example.</p>
<p class="fine">Expand a roll call for the names as printed. Each links to the vote sheet and the combined journal.</p>
{''.join(bill(*b) for b in bills)}
</section>
<section id="challenge"><p class="kicker">Check the strongest objections</p><h2>What am I missing?</h2>
{''.join(point(*n) for n in questions+notes[2:])}
{point('What could change this?',gap,'law22 law23 law25 code')}
<div class="links">{report(rows[-1])}<a href="#corrections">Correction history</a></div>
</section>
<section id="agreement"><p class="kicker">Evidence behind every date</p><h2>Where agreement comes from</h2>
{para(agreement,'law22 law23 law25 dor budget')}
<p>Repeated summaries count once. A court ruling or an amendment would need a fresh check of its scope and dates. The two disputed summaries above do not change the law.</p>
<div class="links">{ext('code','2026 code · p. 2 ↗','')}{ext('budget','Budget table · p. 6 ↗','')}</div>
</section>
<section id="corrections"><p class="kicker">Public history · Version {VERSION}</p>
<h2>Corrections and updates</h2>
<p>Updated {ASOF}. Version 1.1 adds the income comparison, state estimates and budget records. No published corrections. <a class="tablelink" href="edition-2026-12-20-v1-1.json">Dated data and source links</a></p><div class="links"><a href="edition-2026-12-20-v1.json">First edition data · Dec 20</a><a href="brief-2026-12-20-v1.pdf">First edition brief</a></div>
<div class="links">{report(rows[-1])}<a href="#main">Choose a different date</a></div>
<p class="fine">Opens a draft email. Include a public source, date and page. Leave out private details.</p>
{point('A change in the law','The March 2023 bulletin recorded 3.15% for 2024. On May 4 a new law replaced that schedule with 3.05% for 2024. We keep both dated records.','march gov23 law23 scope23')}
<div class="links">{ext('march','March bulletin ↗','')}{ext('law23','Replacement law ↗','')}</div>
<div class="rule"><h3>Correction test only</h3>
<p>This example uses a simulated clock. Neither test version was published as a finding. At 9:05 a.m. ET a comparison with the budget act caught the previous year’s rate copied into 2025. The test fix took {minutes} minutes. {refs(demo['refs'])}</p>
<div class="links"><a href="#test-original">Test original</a><a href="#test-corrected">Test correction</a></div>
{fixture('test-original','Test original','original','9:00 a.m.')}{fixture('test-corrected','Test correction','corrected','9:17 a.m.')}
</div>
</section>
<section id="sources"><p class="kicker">Evidence as of {ASOF}</p><h2>Sources and page numbers</h2>
<p class="fine">Numbers beside a finding open the original. Page numbers count PDF pages, including the cover. If a phone ignores the page link, use the locator below. Some state forms download directly.</p>
{''.join(source(k) for k in sources)}
</section>
</main>
<footer>
<b>Heartbeat Observatory</b>
<p class="fine">{credits}</p>
<p class="fine">Evidence as of {ASOF} · Version {VERSION}</p>
<button id="refresh" hidden>Check for a newer edition</button>
<p class="fine" role="status" id="refreshState"></p>
<div class="links"><a href="#main">Back to the claim ↑</a><a href="/">Power Map</a><a href="https://heartbeatobservatory.com/">Observatory home</a></div>
</footer>
<script>{asset('record.js')}</script>
</body></html>'''
def build():
 assert len(rows)==6 and all(proof(r) for r in rows), 'Missing text or locator. Hold release and retain last checked edition.'
 output=render()
 assert '\u2014' not in output
 snapshot=dict(version=VERSION,as_of='2026-12-20',jurisdiction='Indiana',claim=CLAIM,scope=scope,notice=NOTICE,record=ROOT,answers=rows,sources=sources,decisions=bills,roll_calls=votes,notes=notes,corrections=[],simulation_only=demo,previous_record='edition-2026-12-20-v1.json',update='Income example, fiscal estimates, withholding and budget context added.',comparison=dict(reference=2022,annual_income_example=40000,periods=26,basis_points=basis,method=method,caveats=limits,personal_inputs_recorded=False,flow=flow),general_fund=dict(units='tenths of a million dollars less than the baseline for that estimate',columns=['fiscal year','2022 law','2023 law'],figures=losses,assumptions=estimates,budget=funding,open_questions=questions))
 (P/'edition-2026-12-20-v1-1.json').write_text(json.dumps(snapshot,indent=2,ensure_ascii=False)+'\n',encoding='utf8',newline='\n')
 (P/'index.html').write_text(output,encoding='utf8',newline='\n')
 print('Page',len(output),'characters,',len(sources),'records')
if __name__=='__main__':build()
