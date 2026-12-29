"""Step 9 (Dello, 12/27, asked by Claude after Jaron's rule: a thing kept on the MSI only needs to be in one other place): what was taken off Supabase tonight,
packed into a few large files in Google Drive. Copies only, deletes nothing but its own packing file. Never lists or walks Drive's folders beyond its own new one.
  python 9_second_copy.py plan | go"""
import hashlib, json, os, shutil, sys, tarfile, time
SRC = 'C:/Users/lilli/Backups/supabase-2026-12-22/files'; DST = 'G:/My Drive/Heartbeat-keep-2026-12-27'; TMP = 'C:/Users/lilli/Backups/supabase-2026-12-22/pack'; PART = 1.5e9
jobs = []
for s in ('sapling-archive', 'news-video'):
    for r, _, fs in os.walk(SRC + '/' + s):
        for f in sorted(fs): p = os.path.join(r, f).replace('\\', '/'); jobs.append((s, p[len(SRC) + 1:], p, os.path.getsize(p)))
for s in ('sapling-archive', 'news-video'): L = [j for j in jobs if j[0] == s]; print(s, len(L), 'files', round(sum(j[3] for j in L) / 1e9, 2), 'GB')
print('free on C:', round(shutil.disk_usage('C:/').free / 1e9), 'GB; Drive there:', os.path.isdir('G:/My Drive'), round(shutil.disk_usage('G:/').free / 1e9), 'GB free')
if sys.argv[1:] != ['go']: sys.exit()
os.makedirs(TMP, exist_ok=True); os.makedirs(DST, exist_ok=True); sums = {}
for s in ('sapling-archive', 'news-video'):
    parts = [[]]; n = 0
    for j in [j for j in jobs if j[0] == s]:
        if n + j[3] > PART and parts[-1]: parts.append([]); n = 0
        parts[-1].append(j); n += j[3]
    for i, L in enumerate(parts):
        f = TMP + '/%s-%02d.tar' % (s, i + 1); h = hashlib.md5()
        with tarfile.open(f, 'w') as t:
            for _, a, p, _ in L: t.add(p, arcname=a, recursive=False)
        with open(f, 'rb') as g:
            for c in iter(lambda: g.read(1 << 22), b''): h.update(c)
        with tarfile.open(f) as t: assert len(t.getnames()) == len(L)
        shutil.copyfile(f, DST + '/' + os.path.basename(f)); sums[os.path.basename(f)] = {'md5': h.hexdigest(), 'bytes': os.path.getsize(f), 'files': [a for _, a, _, _ in L]}
        print(time.strftime('%H:%M:%S'), os.path.basename(f), len(L), 'files', round(os.path.getsize(f) / 1e9, 2), 'GB handed to Drive', h.hexdigest(), flush=True); os.remove(f)
json.dump(sums, open(SRC + '/../second-copy-2026-12-27.json', 'w'), indent=1); shutil.copyfile(SRC + '/../second-copy-2026-12-27.json', DST + '/contents.json'); print('DONE. Now compare md5 with what Google reports, through the Drive connector.')
