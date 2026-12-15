"""Generate a weekly, independent commercial remodel brief for Austin.
Run python3 refresh_austin.py for the last complete Monday-Sunday week or
python3 refresh_austin.py --monday 2026-12-07 for a specific week.
Uses Python 3 standard library. Open the HTML to print to PDF, or add --pdf
if Playwright and Chromium or Chrome are installed. No credentials, posting, or email.
The source is revised over time, so a rerun can return different results.
"""
import argparse, csv, re, json, shutil, time
from pathlib import Path
from urllib.parse import urlencode, quote
from urllib.request import urlopen, Request
from datetime import date, timedelta, datetime, timezone
from html import escape

SOURCE='https://data.austintexas.gov/d/3syk-w9eu'
TERMS='https://data.austintexas.gov/stories/s/ranj-cccq'
API='https://data.austintexas.gov/resource/3syk-w9eu.json'
FIELD='permit_number,permit_class_mapped,permittype,permit_location,issue_date,status_current,work_class,description,remodel_repair_sqft,original_zip,project_id'
def link(args):
    return API+'?'+urlencode(args,safe='$',quote_via=quote)

def fetch(start):
    where=("permit_class_mapped = 'Commercial' AND permittype = 'BP' "
           f"AND issue_date >= '{start}' AND issue_date < '{start+timedelta(days=7)}'")
    url=link({'$select':FIELD,'$where':where,'$limit':10000})
    for attempt in range(3):
        try:
            with urlopen(Request(url,headers={'User-Agent':'Austin-Permit-Summary/1.0'}),timeout=45) as f:
                rows=json.load(f)
            break
        except (OSError,ValueError):
            if attempt==2: raise
            time.sleep(2**attempt)
    if not rows or not isinstance(rows,list) or len(rows)>=10000:
        raise SystemExit("Missing or incomplete data. Check the City of Austin portal before publishing.")
    return rows

# Only summarize project characteristics. Do not copy raw narratives, personal
# identifiers, names, phone numbers or private contact details into the brief.
signals=[
 ('library','Library','Confirm work zones and public access hours.'),
 ('medical office','Medical office','Check room boundaries and facility cleaning procedures.'),
 ('testing/r&d','Office and lab','Clarify which equipment and work surfaces are excluded.'),
 ('pilates','Pilates studio','Check flooring care and mirror requirements.'),
 ('restaurant','Restaurant','Separate construction cleanup from food-service sanitation.'),
 ('retail','Retail','Confirm storefront glazing and fixture work.'),
 ('manuf','Manufacturing','Clarify exclusion zones for equipment.'),
 ('millwork','Fit-out with millwork','Check finish protection and fine dust removal.'),
 ('demising wall','Suite partition','Verify corridor boundaries and adjoining permits.'),
 ('office','Office','Confirm access hours and floor finishes.'),
 ('shell','Shell fit-out','Check final handover dates and staging.'),
 ('interior','Interior remodel','Confirm the work area and handover dates.')]
def analyze(rows,minimum=1500,zips=()):
    out={}
    for a in rows:
        text=a.get('description','').lower()
        area=int(float(a.get('remodel_repair_sqft') or '0'))
        if zips and a.get('original_zip') not in zips: continue
        if (a.get('status_current')!='Active' or a.get('work_class')!='Remodel'
            or area<minimum or 'interior' not in text or 'demo' in text): continue
        if not a.get('permit_location') or not a.get('project_id'): continue
        category,note=next((c,n) for term,c,n in signals if term in text)
        out[a['project_id']]={'Permit':a['permit_number'],'Issued':a['issue_date'][:10],
            'Site':a['permit_location'],'ZIP':a.get('original_zip','n/a'),
            'Scope tag':category,'Remodel sq ft':area,'Scoping check':note,
            'Public record':link({'$select':FIELD,'project_id':a['project_id']})}
    return sorted(out.values(),key=lambda r:(-r['Remodel sq ft'],r['Permit']))

def save_csv(p, items, today):
    if not items: raise SystemExit('No matches. Review the current source before publishing. No files were created. Do not reuse earlier files.')
    extra={'Retrieved UTC':str(today),'Source':'City of Austin, Austin Development Services, Issued Construction Permits',
           'Data terms':TERMS,'Use':'Market research only. Do not re-identify or contact individuals in city data.'}
    def safe(x): return "'"+x if isinstance(x,str) and x.lstrip().startswith(('=','-','+','@')) else x
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(items[0])+list(extra))
        w.writeheader()
        for row in items: w.writerow({k:safe(v) for k,v in {**row,**extra}.items()})

CSS="""
@page{size:letter;margin:0}
*{box-sizing:border-box}html{background:#edf0ef;color:#152f36;font:13px "Open Sans",Arial,sans-serif}
body{margin:0}.paper{width:816px;min-height:1056px;margin:auto;background:#fff;padding:45px 43px 36px;display:flex;flex-direction:column;break-after:page}
.paper:last-child{break-after:auto}header,.stats,.rail{display:flex;justify-content:space-between;align-items:center}
header{border-top:5px solid #193841;padding-top:12px;color:#11655b;font-size:11px;font-weight:700;letter-spacing:1.45px;text-transform:uppercase}
h1{letter-spacing:-1.1px;font-size:33px;line-height:1.17;margin:23px 0 6px}
p{margin:0;line-height:1.55}.sub{color:#486167;font-size:13px}.stats{margin:21px 0;background:#13383c;color:white;padding:15px 19px}
.stats div{flex:1;padding-left:18px;border-left:1px solid #567071;font-size:11px;color:#c8e5dd}
.stats div:first-child{padding-left:0;border:0}.stats b{display:block;font-size:24px;color:white;line-height:1.3;margin-bottom:2px}
.rail{margin-bottom:7px}.rail b{font-size:15px}.rail small{font-size:11px;color:#486167}
table{border-collapse:collapse;width:100%;font-size:11.3px}td,th{padding:8px 4px;text-align:left;border-bottom:1px solid #dee6e2}
th{font-size:10px;letter-spacing:.9px;color:#466069;text-transform:uppercase;background:#eff3f1}
td:last-child,th:last-child{text-align:right;font-weight:700}td:first-child{white-space:nowrap}
td:nth-child(3){max-width:276px;font-size:10.6px}a{color:#076d62;text-decoration:underline;text-underline-offset:2px}
.call{border-left:4px solid #d18238;background:#fff6e9;padding:12px 16px;font-size:12px;margin:19px 0 16px}
.call b{display:block;font-size:13px;margin-bottom:3px}
footer{font-size:10.5px;color:#425e65;margin-top:auto}
footer p{margin-top:6px}footer p:first-child{border-top:1px solid #c2d0ce;padding-top:10px}
@media print{html{background:white;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
@media screen{.paper{margin:12px auto;box-shadow:0 2px 12px #17373718}}
"""
def report(data,n,start,today,minimum=1500,selection=()):
    zip_text='Included ZIP codes: '+', '.join(selection)+'. ' if selection else ''
    end=start+timedelta(days=6)
    timeframe=start.strftime('%b %d')+' – '+end.strftime('%b %d, %Y')
    if start.year!=end.year: timeframe=str(start)+' – '+str(end)
    area=sum(r['Remodel sq ft'] for r in data)
    zips={r['ZIP'] for r in data if r['ZIP']!='n/a'}
    pages=[data[i:i+13] for i in range(0,len(data),13)]
    html=f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Austin commercial interiors | {timeframe}</title><style>{CSS}</style><body>'
    for i,part in enumerate(pages,1):
        lines=''
        for r in part:
            date_=date.fromisoformat(r["Issued"]).strftime('%b %d')
            lines+=f'''<tr><td><a href="{escape(r['Public record'])}">{escape(r['Permit'])}</a></td><td>{date_}</td>
            <td>{escape(r['Site'])}</td><td>{escape(r['ZIP'])}</td><td>{r['Scope tag']}</td><td>{r['Remodel sq ft']:,}</td></tr>'''
        major=part[0]
        suggestions=f"{escape(major['Scope tag'])} · {escape(major['Site'])}"
        message=major['Scoping check']+" The CSV includes a scoping check for every permit."
        clusters={}
        for r in part: clusters.setdefault(r['Site'].split(' UNIT ')[0],[]).append(r)
        site,group=max(clusters.items(),key=lambda pair:len(pair[1]))
        if len(group)>1:
            suggestions=f"Multiple permits at {escape(site)}"
            message=f"{len(group)} records total {sum(a['Remodel sq ft'] for a in group):,} sq ft here. Verify whether the scopes overlap before estimating cleaning hours. The CSV includes a scoping check for each permit."
        html+=f'''<section class="paper"><header><span>Austin, TX &nbsp; / &nbsp; Weekly permit review</span><span>{timeframe} &nbsp; · &nbsp; {i} / {len(pages)}</span></header>
        <h1>Commercial interior remodels</h1><p class="sub">A weekly view of local construction activity for post-construction cleaning teams.</p>
        <div class="stats"><div><b>{n:,}</b>Commercial permits screened</div><div><b>{len(data):,}</b>Matching remodel permits</div><div><b>{area:,}</b>Reported remodel sq ft</div><div><b>{len(zips)}</b>ZIP codes represented</div></div>
        <div class="rail"><b>Projects by reported area</b><small>Permit numbers link to city records</small></div>
        <table><thead><tr><th>Permit</th><th>Issued</th><th>Site</th><th>ZIP</th><th>Scope</th><th>Sq ft</th></tr></thead><tbody>{lines}</tbody></table>
        <div class="call"><b>{suggestions}</b><p>{message}</p></div>
        <footer><p><b>Selection.</b> City commercial building permits issued in the week shown, active at retrieval, with work class Remodel and at least {minimum:,} reported remodel sq ft. {zip_text}Descriptions must include “interior” and exclude “demo”. Records need a site and project ID. One row per project ID. Scope labels are inferred from permit text.</p>
        <p><b>Use.</b> These permits show construction activity. They do not establish open bids, timing, cleanable floor area or buyer intent. City data can change. Do not re-identify or contact individuals represented in city data.</p>
        <p><b>Source.</b> City of Austin, Austin Development Services, <a href="{SOURCE}">Issued Construction Permits</a>. Retrieved {today} UTC. &nbsp; <a href="{TERMS}">Open data terms</a></p></footer></section>'''
    return html+'</body></html>'

def main():
    p=argparse.ArgumentParser(description=__doc__)
    last=date.today()-timedelta(days=date.today().weekday()+7)
    p.add_argument('--monday',type=date.fromisoformat,default=last)
    p.add_argument('--pdf',action='store_true')
    p.add_argument('--zip',dest='zips',action='append',default=[],help='Include a five-digit ZIP. Repeat for additional ZIPs.')
    p.add_argument('--minimum',type=int,default=1500,help='Minimum reported remodel area in square feet.')
    args=p.parse_args()
    if args.minimum<1 or args.minimum>99999999: p.error('Invalid area.')
    if not all(re.fullmatch('[0-9]{5}',z) for z in args.zips): p.error('Invalid ZIP.')
    args.zips=sorted(set(args.zips))
    if args.monday.weekday()!=0: p.error('Use a Monday as the start date.')
    if args.monday>last: p.error('Use a completed calendar week.')
    week=args.monday
    raw=fetch(week)
    data=analyze(raw,args.minimum,args.zips)
    today=datetime.now(timezone.utc).date()
    suffix='-min'+str(args.minimum) if args.minimum!=1500 else ''
    if args.zips: suffix+='-'+'-'.join(args.zips)
    if len(suffix)>150: p.error('Too many ZIP codes for one filename. Generate separate reports.')
    path=Path('Austin-interiors-'+str(week)+suffix)
    save_csv(path.with_suffix('.csv'),data,today)
    html=path.with_suffix('.html')
    html.write_text(report(data,len(raw),week,today,args.minimum,args.zips),encoding='utf-8')
    print(f'{len(data)} matches from {len(raw)} commercial permit records. Wrote {path}.csv and {path}.html')
    if args.pdf:
        browser=next((shutil.which(b) for b in ('chromium','chromium-browser','google-chrome','chrome') if shutil.which(b)),None)
        if not browser: raise SystemExit('Open the HTML and print to PDF. No Chrome or Chromium found.')
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise SystemExit('Open the HTML and print to PDF. Playwright is unavailable.')
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=browser)
            page=b.new_page()
            page.set_content(html.read_text(encoding="utf-8"))
            page.pdf(path=str(path.with_suffix('.pdf')),print_background=True,prefer_css_page_size=True)
            b.close()
if __name__=='__main__':main()
