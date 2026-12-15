"""Build private weekly drafts using only the two reviewed local generators.
Run python -B -X utf8 weekly.py. Does not send or publish anything.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
SOURCES={'austin':ROOT.parent/'austin-pilot'/'weekly'/'refresh_austin.py','sf':ROOT/'business'/'sf_weekly.py'}
def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
def issue(city, monday, base):
    target=base/city
    sunday=monday+dt.timedelta(days=6)
    expected=('Austin-interiors-'+str(monday)) if city=='austin' else ('SF-food-'+str(sunday))
    args=['--monday',str(monday)] if city=='austin' else ['--ending',str(sunday)]
    if target.exists():
        record=json.loads((target/'check.json').read_text(encoding='utf-8'))
        if record['week']!=str(monday) or record['city']!=city or set(record['files'])!={expected+'.csv',expected+'.html'} or not all(digest(target/f)==h for f,h in record['files'].items()):
            raise ValueError('Review changed files before regenerating. No replacement made.')
        return 'Already checked',record['rows']
    source=SOURCES[city]
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        public=Path(tmp)/'draft'
        public.mkdir()
        result=subprocess.run([sys.executable,'-B','-X','utf8',str(source)]+args,cwd=public,timeout=180,capture_output=True,text=True,encoding='utf-8')
        if result.returncode:
            if 'No matches.' in result.stderr: raise ValueError('No matches. Hold this issue.')
            raise ValueError('Source incomplete or script failed. Run the source check separately.')
        html=public/(expected+'.html')
        sheet=public/(expected+'.csv')
        if len(html.read_bytes())<1000 or '<script' in html.read_text(encoding='utf-8').lower():raise ValueError('HTML check failed')
        with sheet.open(encoding='utf-8-sig',newline='') as f:
            rows=list(csv.DictReader(f))
        if not rows:raise ValueError('Empty issue')
        if city=='austin':
            if len({r['Permit'] for r in rows})!=len(rows) or any(not str(monday)<=r['Issued']<=str(sunday) or int(r['Remodel sq ft'])<1500 or not r['Public record'].startswith('https://data.austintexas.gov/') for r in rows):raise ValueError('Austin date, link or deduplication check failed')
        else:
            latest=[r for r in rows if r['Window']=='Latest week']
            metrics={r['Metric']:int(r['Records']) for r in latest}
            combined=metrics['Catering and mobile food combined']
            if (any(r['From']!=str(monday) or r['Through']!=str(sunday) or r['Data as of']<=str(sunday) for r in latest)
                or combined!=metrics['Catering']+metrics['Mobile food']
                or combined+metrics['Other food services']!=metrics['Food-service location starts (722 prefix)']):raise ValueError('SF snapshot or metric check failed')
        audit=dict(city=city,week=str(monday),created_utc=utc(),state='internal draft',rows=len(rows),files={x.name:digest(x) for x in [html,sheet]})
        (public/'check.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
        public.rename(target)
        return 'Draft prepared',len(rows)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    today=dt.date.today()
    last=today-dt.timedelta(days=today.weekday()+7)
    p.add_argument('--monday',type=dt.date.fromisoformat,default=last)
    opt=p.parse_args()
    if opt.monday.weekday()!=0 or opt.monday>last:p.error('Use the Monday of a completed week.')
    base=ROOT/'issues'/str(opt.monday)
    base.mkdir(parents=True,exist_ok=True)
    failed=False
    for city in SOURCES:
        try:
            action,count=issue(city,opt.monday,base)
            print(str(opt.monday),city,action,count,'CSV rows')
        except Exception as exc:
            failed=True
            detail=str(exc) if type(exc) is ValueError else type(exc).__name__
            print(str(opt.monday),city,'HOLD',detail)
    return int(failed)
if __name__=='__main__':
    sys.exit(main())
