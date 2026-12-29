"""Step 8 (Claude Code, 12/27/2026, on Jaron's explicit yes 11:19 PM): free Supabase Free storage.
  sapling   remove every sapling-archive file that has a same-size copy on the MSI (Backups/supabase-2026-12-22/files/sapling-archive)
  news      remove news-video .mp4 files older than 3 days that have a same-size copy on the MSI (12/22 backup or the news-show folders)
DELETES FOR GOOD on Supabase, so it only counts unless told --really. A file with no same-size MSI copy is never touched.
Jaron: "Id honestly change it to the last 3 days. We can go back to 7 when we get the sub again." """
import os, sys, datetime, glob
from common import *
mode = sys.argv[1] if len(sys.argv) > 1 else ''
def local_index(roots):
    idx = {}
    for r in roots:
        for p in glob.glob(r + '/**/*', recursive=True):
            if os.path.isfile(p): idx.setdefault(os.path.basename(p), []).append((p, os.path.getsize(p)))
    return idx
if mode == 'sapling':
    bucket = 'sapling-archive'; files = listing(bucket); base = OUT + '/files/sapling-archive'
    ok = [(n, s) for n, s in files if os.path.exists(base + '/' + n) and os.path.getsize(base + '/' + n) == s]
elif mode == 'news':
    bucket = 'news-video'; files = listing(bucket)
    cut = (datetime.date.today() - datetime.timedelta(days=3)).isoformat()
    idx = local_index([OUT + '/files/news-video', ROOT + '/projects/news-show', 'C:/Users/lilli/media'])
    old = [(n, s) for n, s in files if n.endswith('.mp4') and n.split('/')[-1][:10] < cut]
    ok = [(n, s) for n, s in old if any(sz == s for _, sz in idx.get(n.split('/')[-1], []))]
    print('mp4 older than', cut, ':', len(old), round(sum(s for _, s in old) / 1e9, 2), 'GB; with a same-size MSI copy:', len(ok))
elif mode == 'copyold':
    # 12/27: old social clips (Oct-Nov) and dated mp4s older than 3 days with NO MSI copy yet: download first, check size, then they count
    bucket = 'news-video'; files = listing(bucket); cut = (datetime.date.today() - datetime.timedelta(days=3)).isoformat()
    dest = OUT + '/files/news-video'
    want = [(n, s) for n, s in files if n.endswith('.mp4') and (n.startswith('social/') or n.split('/')[-1][:10] < cut)]
    ok = []
    for n, s in want:
        p = dest + '/' + n
        if not (os.path.exists(p) and os.path.getsize(p) == s):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            r = call('/storage/v1/object/' + bucket + '/' + urllib.parse.quote(n), raw=True, timeout=300); open(p, 'wb').write(r.read())
        if os.path.getsize(p) == s: ok.append((n, s))
        else: print('size mismatch, left alone:', n)
else: sys.exit(__doc__)
left = [x for x in files if x not in set(ok)]
print(bucket, 'in cloud', len(files), round(sum(s for _, s in files) / 1e9, 2), 'GB | delete', len(ok), round(sum(s for _, s in ok) / 1e9, 2), 'GB | stays', len(left), round(sum(s for _, s in left) / 1e9, 2), 'GB')
if '--really' not in sys.argv: print('Only counted. Nothing was deleted.'); sys.exit()
for i in range(0, len(ok), 500): call('/storage/v1/object/' + bucket, 'DELETE', {'prefixes': [n for n, _ in ok[i:i + 500]]}); print('deleted', min(i + 500, len(ok)), flush=True)
