"""Step 1: copies only. Every table except the old Qwen log, and every file except the MSI backup, to C:/Users/lilli/Backups.
Changes nothing on Supabase. Safe to run again: finished pieces are skipped.   python 1_save_first.py [tables|files]"""
import gzip, os, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from common import *
what = sys.argv[1:] or ['tables', 'files']; SKIP = {'qwen_events'}; bad = []
if 'tables' in what:
    spec, _ = call('/rest/v1/'); D = spec['definitions']; os.makedirs(OUT + '/tables', exist_ok=True); tot = 0
    views = {p.strip('/') for p, v in spec['paths'].items() if set(v) & {'get'} and not set(v) & {'post'}}
    for t in sorted(D):
        if t in SKIP or t in views: continue
        props = D[t].get('properties', {}); pk = [c for c, q in props.items() if '<pk/>' in (q.get('description') or '')] or list(props)[:1]; f = OUT + '/tables/' + t + '.jsonl.gz'
        if os.path.exists(f): continue
        try:
            n, off = 0, 0
            with gzip.open(f + '.tmp', 'wt', encoding='utf8') as g:
                while True:
                    d, h = call('/rest/v1/%s?select=*&order=%s&limit=1000&offset=%d' % (t, urllib.parse.quote(','.join(pk)), off), head={'Prefer': 'count=exact'})
                    want = int((h.get('Content-Range') or '/0').split('/')[1] or 0)
                    for r in d: g.write(json.dumps(r, ensure_ascii=False) + '\n')
                    n += len(d); off += len(d)
                    if not d or n >= want: break
            os.replace(f + '.tmp', f); tot += n
            if n < want: bad.append('%s %d of %d' % (t, n, want))
        except Exception as e: bad.append(t + ': ' + str(e))
    print('tables', len(os.listdir(OUT + '/tables')), 'rows this run', tot)
if 'files' in what:
    bs, _ = call('/storage/v1/bucket'); jobs = []
    for b in bs:
        if b['id'] == 'msi-backups': continue
        jobs += [(b['id'], n, s) for n, s in listing(b['id'])]
    def one(j):
        b, n, s = j; f = os.path.join(OUT, 'files', b, *n.split('/'))
        if os.path.exists(f) and os.path.getsize(f) == s: return 0
        os.makedirs(os.path.dirname(f), exist_ok=True)
        try:
            r = call('/storage/v1/object/%s/%s' % (b, urllib.parse.quote(n)), raw=True, timeout=600)
            with open(f + '.tmp', 'wb') as g:
                while True:
                    c = r.read(1 << 20)
                    if not c: break
                    g.write(c)
            if os.path.getsize(f + '.tmp') != s: raise RuntimeError('size differs')
            os.replace(f + '.tmp', f); return s
        except Exception as e: bad.append('%s/%s: %s' % (b, n, e)); return 0
    with ThreadPoolExecutor(4) as ex: got = sum(ex.map(one, jobs))
    print('files', len(jobs), 'expected MB', round(sum(j[2] for j in jobs) / 1e6), 'fetched now MB', round(got / 1e6))
print('PROBLEMS', len(bad), bad[:20]) if bad else print('all good')
