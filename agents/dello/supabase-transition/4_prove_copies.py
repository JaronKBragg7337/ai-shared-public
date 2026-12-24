"""Makes the list of cloud-backup files that have a checked second copy on the MSI. Copies down what the MSI no longer has. Deletes nothing.
  here   hash the current news files on the MSI and match them with the cloud names (a cloud name IS the file's sha256)
  down   bring the cloud-only old versions to the MSI and check each one's sha256; stops if the disk gets under 70 GB free
Result: C:/Users/lilli/Backups/supabase-2026-12-22/proof/*.json   {sha256: where the MSI copy is}"""
import hashlib, json, os, shutil, sys, threading, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from common import *
P = OUT + '/proof'; os.makedirs(P, exist_ok=True); m = json.load(open(ROOT + '/state/offsite-backup-manifest.json', encoding='utf8'))
def sha(f):
    h = hashlib.sha256()
    with open(f, 'rb') as g:
        for c in iter(lambda: g.read(1 << 22), b''): h.update(c)
    return h.hexdigest()
def src(s, p):
    a = p.replace('\\', '/'); r = m['sets'][s]['root']
    return r[a.split('/')[0]] + '/' + a.split('/', 1)[1] if isinstance(r, dict) else r + '/' + a
if sys.argv[1] == 'here':
    J = [(q['sha256'], src(s, p)) for s in m['sets'] for p, q in m['sets'][s]['files'].items()]; ok, no = {}, []
    def one(j):
        try: return j, sha(j[1]) == j[0]
        except OSError: return j, False
    with ThreadPoolExecutor(8) as ex:
        for j, good in ex.map(one, J): ok.__setitem__(*j) if good else no.append(j)
    no = [j for j in no if j[0] not in ok]; json.dump(ok, open(P + '/here.json', 'w')); print('same on the MSI', len(ok), 'changed or gone since', len(no), [j[1][-50:] for j in no[:6]])
else:   # down small | down big: two halves side by side, split at 1 MB
    half = sys.argv[2]; here = json.load(open(P + '/here.json')); B = OUT + '/old'; f0 = P + '/down-%s.json' % half; ok = json.load(open(f0)) if os.path.exists(f0) else {}; bad = []; stop = threading.Event(); lock = threading.Lock(); n = [0, 0]
    with ThreadPoolExecutor(8) as ex: files = [x for L in ex.map(lambda i: listing('msi-backups', 'blobs/%02x' % i), range(256)) for x in L]
    G = {}
    for name, s in files: G.setdefault(name.split('/')[-1].split('.')[0], []).append((name, s))
    todo = sorted((h for h in G if h not in here and h not in ok and (sum(x[1] for x in G[h]) >= 1e6) == (half == 'big')), key=lambda h: sum(x[1] for x in G[h])); print('cloud-only', len(todo), round(sum(x[1] for h in todo for x in G[h]) / 1e9, 2), 'GB', flush=True)
    def get(h):
        if stop.is_set(): return
        if shutil.disk_usage('C:/').free < 70e9: stop.set(); return
        d = B + '/' + h[:2]; os.makedirs(d, exist_ok=True); f = d + '/' + h; k = hashlib.sha256()
        if os.path.exists(f) and sha(f) == h:
            with lock: ok[h] = f
            return
        try:
            with open(f + '.tmp', 'wb') as g:
                for name, s in sorted(G[h]):
                    r = call('/storage/v1/object/msi-backups/' + urllib.parse.quote(name), raw=True, timeout=300)
                    while True:
                        c = r.read(1 << 20)
                        if not c: break
                        g.write(c); k.update(c)
            if k.hexdigest() != h: raise RuntimeError('hash differs')
            os.replace(f + '.tmp', f)
            with lock:
                ok[h] = f; n[0] += 1; n[1] += os.path.getsize(f)
                if n[0] % (400 if half == 'big' else 4000) == 0: json.dump(ok, open(f0, 'w')); print(n[0], round(n[1] / 1e9, 2), 'GB', time.strftime('%H:%M:%S'), flush=True)
        except Exception as e: bad.append((h, str(e)))
    with ThreadPoolExecutor(12 if half == 'big' else 48) as ex: list(ex.map(get, todo))
    json.dump(ok, open(f0, 'w')); print('copied and hash-checked', len(ok), round(n[1] / 1e9, 2), 'GB; problems', len(bad), bad[:4], '| stopped for disk' if stop.is_set() else '')
