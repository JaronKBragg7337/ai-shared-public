"""Nightly copy of every Supabase table to this PC (the Free plan has no backups of its own). Reads only, changes nothing there.
python 7_nightly_tables.py          about a minute; prints one line; exit code 1 if any table failed
C:/Users/lilli/Backups/supabase-nightly/<date>/<table>.jsonl.gz   one row per line
C:/Users/lilli/Backups/supabase-nightly/grow/<table>.jsonl.gz     big logs that only get new rows: tonight's new rows are added at the end
Data comes compressed and the logs only fetch new rows, so a night stays small (Free allows 5 GB of downloads a month).
A log is fetched whole again on the 1st, and any night its row count doesn't add up (rows changed or removed).
Keeps 30 nights and the 1st of each month. Older nights are only removed after a night with no problems.
Rows can be private: this folder is outside every git repo. Keep it there."""
import gzip, os, re, shutil, sys, time, datetime, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from common import *
import common
ROOTD = 'C:/Users/lilli/Backups/supabase-nightly'; GROW = {'fly_school': 'id', 'fly_ground': 'id'}; SKIP = {'qwen_events'}
day = datetime.date.today().isoformat(); T0 = time.time(); wire = [0]; bad = []; rows = [0]; notes = []
os.makedirs(ROOTD + '/' + day, exist_ok=True); os.makedirs(ROOTD + '/grow', exist_ok=True)
def get(path, head=None):
    r = call(path, head={'Accept-Encoding': 'gzip', **(head or {})}, raw=True); b = r.read(); wire[0] += len(b)
    return json.loads(gzip.decompress(b) if r.headers.get('Content-Encoding') == 'gzip' else b), r.headers
def count(t, col): return int(get('/rest/v1/%s?select=%s&limit=1' % (t, col), {'Prefer': 'count=exact'})[1]['Content-Range'].split('/')[1])
def lines(f):
    with gzip.open(f, 'rt', encoding='utf8') as g: return sum(1 for _ in g)
def whole(t, pk, f):
    """fetch a table page by page into f; a page starts after the last one, and the row count must match before f is replaced"""
    want, n = None, 0
    with gzip.open(f + '.tmp', 'wt', encoding='utf8') as g:
        while True:
            d, h = get('/rest/v1/%s?select=*&order=%s&limit=1000&offset=%d' % (t, urllib.parse.quote(','.join(pk)), n), {'Prefer': 'count=exact'} if want is None else None)
            if want is None: want = int((h.get('Content-Range') or '/0').split('/')[1] or 0)
            for r in d: g.write(json.dumps(r, ensure_ascii=False) + '\n')
            n += len(d)
            if not d or n >= want: break
    if n < want or lines(f + '.tmp') != n: raise RuntimeError('%d of %d rows' % (n, want))
    os.replace(f + '.tmp', f); rows[0] += n
def grow(t, col):
    f = ROOTD + '/grow/' + t + '.jsonl.gz'
    if not os.path.exists(f) or day.endswith('-01'): whole(t, [col], f); notes.append(t + ' whole'); return
    have, last = 0, -1
    with gzip.open(f, 'rt', encoding='utf8') as g:
        for l in g: have += 1; last = max(last, json.loads(l)[col])
    new = []
    while True:
        d, _ = get('/rest/v1/%s?select=*&%s=gt.%d&order=%s&limit=1000' % (t, col, last, col)); new += d
        if len(d) < 1000: break
        last = d[-1][col]
    if abs(count(t, col) - have - len(new)) > 50: whole(t, [col], f); notes.append(t + ' whole (count was off)'); return      # a few rows can arrive while this runs
    if new:
        shutil.copyfile(f, f + '.tmp')
        with gzip.open(f + '.tmp', 'at', encoding='utf8') as g:
            for r in new: g.write(json.dumps(r, ensure_ascii=False) + '\n')
        if lines(f + '.tmp') != have + len(new): raise RuntimeError('adding rows did not work')
        os.replace(f + '.tmp', f)
    rows[0] += len(new); notes.append('%s +%d' % (t, len(new)))
spec, _ = get('/rest/v1/'); D = spec['definitions']
views = {p.strip('/') for p, v in spec['paths'].items() if 'get' in v and 'post' not in v}
def one(t):
    try:
        P = D[t].get('properties', {}); pk = [c for c, q in P.items() if '<pk/>' in (q.get('description') or '')] or list(P)[:1]
        if t in GROW: grow(t, GROW[t])
        else: whole(t, pk, '%s/%s/%s.jsonl.gz' % (ROOTD, day, t))
    except Exception as e: bad.append('%s: %s' % (t, e))
todo = [t for t in sorted(D) if t not in SKIP and t not in views]
with ThreadPoolExecutor(4) as ex: list(ex.map(one, todo))
if not todo: bad.append('no tables were listed')
gone = []
if not bad:
    old = sorted(d for d in os.listdir(ROOTD) if re.fullmatch(r'\d{4}-\d\d-\d\d', d) and not d.endswith('-01'))[:-30]
    for d in old: shutil.rmtree(ROOTD + '/' + d); gone.append(d)
size = sum(os.path.getsize('%s/%s/%s' % (ROOTD, day, f)) for f in os.listdir(ROOTD + '/' + day))
out = {'day': day, 'finished': datetime.datetime.now().isoformat(timespec='seconds'), 'ok': not bad, 'tables': len(todo), 'rows_fetched': rows[0], 'downloaded_mb': round(wire[0] / 1e6, 1), 'folder_mb': round(size / 1e6, 1), 'seconds': round(time.time() - T0), 'logs': notes, 'problems': bad, 'removed_nights': gone}
json.dump(out, open(ROOTD + '/last-run.json', 'w'), indent=1); print(json.dumps(out)); sys.exit(1 if bad else 0)
