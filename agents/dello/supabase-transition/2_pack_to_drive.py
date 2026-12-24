"""Step 5: the part of the backup that can't be replaced (Necklace without the news files, code, Sapling results) as a few large
files in Google Drive, plus the old Qwen log. Never lists or walks Drive's folders beyond its own new one.
  python 2_pack_to_drive.py plan | go"""
import hashlib, json, os, shutil, sys, tarfile, time
from common import ROOT, OUT
DST = 'G:/My Drive/Heartbeat-keep-2026-12-22'; PART = 1.9e9; TMP = OUT + '/pack'
m = json.load(open(ROOT + '/state/offsite-backup-manifest.json', encoding='utf8')); jobs = []
for s in ('code', 'sapling', 'necklace'):
    root = m['sets'][s]['root']
    for p, q in m['sets'][s]['files'].items():
        a = p.replace('\\', '/')
        if s == 'necklace' and (a.startswith('NewsAudio/') or a.startswith('Content/NewsAudio/')): continue
        if isinstance(root, dict):
            k = a.split('/')[0]; src = root[k] + '/' + a[len(k) + 1:] if k in root else None
        else: src = root + '/' + a
        jobs.append((s, a, src, q['size']))
miss = [j for j in jobs if not j[2] or not os.path.exists(j[2])]
print(len(jobs), 'files', round(sum(j[3] for j in jobs) / 1e9, 2), 'GB; not on the MSI now:', len(miss), [j[1] for j in miss[:5]])
if sys.argv[1:] != ['go']: sys.exit()
os.makedirs(TMP, exist_ok=True); os.makedirs(DST, exist_ok=True); parts = [[]]; n = 0
for j in jobs:
    if j in miss: continue
    if n + j[3] > PART and parts[-1]: parts.append([]); n = 0
    parts[-1].append(j); n += j[3]
sums = {}
def put(f):
    h = hashlib.md5(); 
    with open(f, 'rb') as g:
        for c in iter(lambda: g.read(1 << 22), b''): h.update(c)
    d = DST + '/' + os.path.basename(f); shutil.copyfile(f, d); sums[os.path.basename(f)] = {'md5': h.hexdigest(), 'bytes': os.path.getsize(f)}
    print(time.strftime('%H:%M:%S'), os.path.basename(f), round(os.path.getsize(f) / 1e9, 2), 'GB handed to Drive', flush=True); json.dump(sums, open(TMP + '/sums.json', 'w'), indent=1); os.remove(f)
for i, L in enumerate(parts):
    f = TMP + '/keep-%02d.tar' % (i + 1)
    with tarfile.open(f + '.tmp', 'w') as t:
        for s, a, src, _ in L: t.add(src, arcname=s + '/' + a, recursive=False)
    os.replace(f + '.tmp', f); put(f)
json.dump(sums, open(TMP + '/sums.json', 'w'), indent=1); shutil.copyfile(TMP + '/sums.json', DST + '/sums.json'); print('DONE', len(sums), 'files. Now compare md5 with what Google itself reports, through the Drive connector.')
