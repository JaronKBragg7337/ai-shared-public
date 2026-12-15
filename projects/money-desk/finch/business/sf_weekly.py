"""Build a weekly food-service registration brief and aggregate CSV.
Python 3.9+ standard library. Run 'py sf_weekly.py' from the working folder.
To reproduce a week, add --ending 2026-12-13 (Sunday). Data can be revised.
The program uses public read-only queries. It never sends messages or orders.
"""
import argparse
import csv
import html
import json
import time
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen

DATA = "https://data.sfgov.org/d/g8m3-pdis"
API = "https://data.sfgov.org/resource/g8m3-pdis.json"
META = "https://data.sfgov.org/api/views/g8m3-pdis.json"
LICENSE = "https://opendatacommons.org/licenses/pddl/1-0/"
FIELDS = {"location_start_date", "self_reported_naics_code",
          "neighborhoods_analysis_boundaries", "data_as_of"}
D = timedelta
ESC = html.escape

def url(params):
    return API + '?' + urlencode(params, safe='$', quote_via=quote)

def get(params):
    request = Request(url(params), headers={'User-Agent':'SF-Weekly-Report/1.0'})
    for i in range(3):
        try:
            with urlopen(request, timeout=35) as f:
                records = json.load(f)
            break
        except (OSError, ValueError):
            if i == 2:
                raise
            time.sleep(2**i)
    if not isinstance(records, list) or not records or len(records) >= 50000:
        raise ValueError('Unexpected or incomplete DataSF response. No brief published.')
    if any(set(r) - FIELDS for r in records):
        raise ValueError('Unexpected DataSF columns. No brief published.')
    return records

def day(s):
    return date.fromisoformat(s[:10])

def window(end):
    # Compare the last complete week to the preceding 28 days in one snapshot.
    where = ("city = 'San Francisco' AND location_start_date >= '" + str(end-D(days=34)) +
             "' AND location_start_date < '" + str(end+D(days=1)) +
             "' AND location_end_date IS NULL AND self_reported_naics_code LIKE '722%'")
    return {"$select":"location_start_date,self_reported_naics_code,neighborhoods_analysis_boundaries,data_as_of",
            "$where":where, "$limit":50000}

def part(count, total):
    return f'{count/total:.0%}' if total else 'n/a'

def dates(first, last):
    stem = first.strftime('%b %d') if first.year == last.year else first.strftime('%b %d, %Y')
    return stem + ' – ' + last.strftime('%b %d, %Y')

def analyze(records, end):
    snapshots = {day(r['data_as_of']) for r in records}
    if len(snapshots) != 1 or min(snapshots) <= end:
        raise ValueError('The requested week lacks a complete source snapshot. Retry after refresh.')
    grouped = []
    for r in records:
        start = day(r['location_start_date'])
        code = r['self_reported_naics_code']
        if not code.startswith('722') or not end-D(days=34) <= start <= end:
            raise ValueError('Unexpected source result. Check the date and category filters.')
        segment = {'722320':'Catering','722330':'Mobile food'}.get(code,'Other food services')
        grouped.append((start,segment,r.get('neighborhoods_analysis_boundaries') or ''))
    periods = []
    for title, begin, finish in [('Latest week',end-D(days=6),end),
                                 ('Prior four weeks',end-D(days=34),end-D(days=7)),
                                 ('Rolling four weeks',end-D(days=27),end)]:
        rows = [(d,c,n) for d,c,n in grouped if begin <= d <= finish]
        if not rows:
            raise ValueError('No records in one window. Check the city feed before using it.')
        counts = Counter(c for _,c,_ in rows)
        selected = [(d,n) for d,c,n in rows if c in ('Catering','Mobile food')]
        areas = Counter(n for _,n in selected if n)
        common = sorted(((n,v) for n,v in areas.items() if v>=3), key=lambda x:(-x[1],x[0]))
        dates_count = Counter(d for d,_ in selected)
        peak = sorted(dates_count.items(), key=lambda x:(-x[1],x[0]))[:1]
        periods.append(dict(title=title,first=begin,last=finish,counts=counts,volume=len(rows),
                            both=len(selected),areas=common,peak=peak))
    return periods, snapshots.pop()

def as_csv(path, periods, snapshot):
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['Window','From','Through','Metric','Records','Data as of','Source','License'])
        for p in periods:
            def add(label,count):
                w.writerow([p['title'],p['first'],p['last'],label,count,snapshot,DATA,'ODC PDDL 1.0'])
            add('Food-service location starts (722 prefix)',p['volume'])
            add('Catering and mobile food combined',p['both'])
            for c in ('Catering','Mobile food','Other food services'):
                add(c,p['counts'][c])
            for name,n in p['areas'] if p['title']=='Rolling four weeks' else []:
                add('Catering and mobile food in '+name,n)

STYLE = """
@page{size:letter;margin:0}
*{box-sizing:border-box}body{font:14px Arial,sans-serif;background:#e5eae7;color:#213533;margin:0;line-height:1.43}
main{max-width:816px;margin:15px auto;padding:44px 49px;background:#fffefa}
header{border-top:5px solid #184b45;padding-top:11px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:5px;color:#184b45}
header,b.k{font-size:11px;letter-spacing:1.3px;text-transform:uppercase;font-weight:bold}
h1{font:700 38px/1.1 Georgia,serif;letter-spacing:-1.1px;margin:21px 0 9px;color:#173f3a}
h2{font:700 20px Georgia,serif;margin:22px 0 9px}p{margin:6px 0}
.sub{font-size:15px;color:#465752}article{border-top:1px solid #b8c8c1;padding:12px 0 5px;margin-top:10px}
.row{display:flex;align-items:baseline;justify-content:space-between;gap:8px}
.row strong{font-size:16px}.row span{font-size:12px;color:#4c5858}.row em{font-size:20px;font-weight:bold;font-style:normal;color:#184b45}
.bar{display:flex;height:13px;background:#e1e8e4;margin:5px 0}.bar i{background:#196859}
.meta{color:#52615f;font-size:12px}.alert{padding:11px 15px;background:#ffeed6;border-left:4px solid #bf5e2b;margin:14px 0;font-size:13px}
.test{background:#e7f3ed;padding:16px 20px;margin-top:19px}.test h2{margin-top:0;color:#16443c}.test p{font-size:13px}
footer{border-top:1px solid #a8b8b1;margin-top:22px;padding-top:6px;font-size:11px;color:#445b56}a{color:#086152}
@media (max-width:640px){main{margin:0;padding:22px}h1{font-size:30px}.row{align-items:flex-start}.row span{display:block}.row em{min-width:68px;text-align:right}}
@media print{body{background:white;print-color-adjust:exact;-webkit-print-color-adjust:exact}main{margin:0;min-height:1055px}}
"""

def render(periods, snapshot):
    cur, base, roll = periods
    def chart(p):
        count = p['both']
        all_ = p['volume']
        c = p['counts']
        return f"""<article><div class="row"><div><strong>{p['title']}</strong> &nbsp;
        <span>{dates(p['first'],p['last'])}</span></div><em>{part(count,all_)}</em></div>
        <div class="bar"><i style="width:{100*count/all_:.2f}%"></i></div>
        <div class="meta">{count} of {all_} food-service location starts &nbsp; · &nbsp;
        {c['Catering']} catering &nbsp; + &nbsp; {c['Mobile food']} mobile food</div></article>"""
    if cur['peak'] and cur['peak'][0][1]>=3:
        date_,n = cur['peak'][0]
        caveat = f"{n} of {cur['both']} catering and mobile food records share a start date of {date_:%b %d}. Check the next release before assuming this mix will persist."
    else:
        caveat = "A few filings can shift the weekly percentage. Check the next release before changing inventory."
    areas = ', '.join(f"{ESC(n)} ({v})" for n,v in roll['areas'][:4]) or 'No neighborhood reached three records'
    if roll['areas']:
        areas = "The highest neighborhood counts for these two categories were " + areas
    lead = f"Catering and mobile food accounted for {cur['both']} of {cur['volume']} registrations"
    if cur['both']/cur['volume'] > base['both']/base['volume'] and cur['both']>=5:
        action = "Test a small packaging bundle"
        offer = "Show a food tray, compatible lid and carry bag as one sample kit. Compare it with your usual individual items using inventory you already have."
    else:
        action = "Check repeat demand before expanding the range"
        offer = "Compare your current tray and lid bundle with a smaller pack size. Use existing stock and keep prices comparable."
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>SF food-service registrations | {cur['last']}</title><style>{STYLE}</style><body><main>
    <header><span>San Francisco &nbsp; / &nbsp; Food packaging weekly</span><span>{dates(cur['first'],cur['last'])}</span></header>
    <h1>{lead}</h1><p class="sub">San Francisco listed {cur['volume']} food-service locations with start dates this week. Those dates can differ from the day a business opened or filed its paperwork.</p>
    <h2>Share of food-service registrations by location start date</h2>
    {chart(cur)}{chart(base)}
    <div class="alert"><b>Timing matters.</b> {caveat}</div>
    <h2>Neighborhoods to watch</h2>
    <p>Of {roll['volume']} food-service starts, {roll['both']} were catering or mobile food. {areas}.</p>
    <div class="meta">{dates(roll['first'],roll['last'])} &nbsp; · &nbsp; Up to four neighborhoods with at least three records each.</div>
    <div class="test"><h2>{action}</h2><p>{offer}</p>
    <p><b>Run it for one week.</b> Compare equal groups of existing, opted-in customers. Track quote requests per 100 recipients and gross profit per order. Repeat the test before buying additional stock.</p></div>
    <footer><p><b>How to read this.</b> Each row represents a San Francisco business location with no recorded end date and a self-reported NAICS code starting with 722. Catering uses 722320 and mobile food uses 722330. Start dates fall within the windows above. Registrations can be revised or filed late. Multiple records can belong to one business. A registration does not establish active trade, buyer intent or a delivery address.</p>
    <p><b>Source.</b> City and County of San Francisco, Office of the Treasurer &amp; Tax Collector. <a href="{DATA}">Registered Business Locations</a>, as of {snapshot}. <a href="{META}">Metadata</a> &nbsp; · &nbsp; <a href="{LICENSE}">Open Data Commons PDDL 1.0</a></p></footer>
    </main></body></html>"""

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ending',type=date.fromisoformat,help='Sunday, YYYY-MM-DD')
    end=parser.parse_args().ending
    snapshot=day(get({'$select':'data_as_of','$limit':1})[0]['data_as_of'])
    recent=snapshot-D(days=snapshot.weekday()+1)
    end=end or recent
    if end.weekday()!=6 or end>recent:
        parser.error(f'Use a Sunday on or before {recent}.')
    periods,asof=analyze(get(window(end)),end)
    out=Path('SF-food-'+str(end))
    out.with_suffix('.html').write_text(render(periods,asof),encoding='utf-8')
    as_csv(out.with_suffix('.csv'),periods,asof)
    print(f'Wrote {out}.html and {out}.csv in the current folder. City data as of {asof}.')
if __name__=='__main__':
    main()
