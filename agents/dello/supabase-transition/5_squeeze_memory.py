"""Shrinks the old versions of Sapling's memory.db without losing a byte: they share almost all their 4 KB pages, so each page is kept once.
  python 5_squeeze_memory.py pack      writes C:/Users/lilli/Backups/supabase-2026-12-22/old-memory/{pages.bin.xz,index.json}, rebuilds every version from it, checks sha256, and only then removes the loose copy
  python 5_squeeze_memory.py restore <sha256> <out file>
The live memory.db and the newest old version are never touched."""
import sys, os, json, hashlib, lzma, numpy as np
P = 'C:/Users/lilli/Backups/supabase-2026-12-22/'; O = P + 'old-memory/'; os.makedirs(O, exist_ok=True); Z = 4096
if sys.argv[1] == 'restore':
    X = json.load(open(O + 'index.json')); v = X[sys.argv[2]]; ix = np.frombuffer(lzma.open(O + sys.argv[2] + '.idx.xz').read(), '<u4'); pg = np.frombuffer(lzma.open(O + 'pages.bin.xz').read(), 'u1').reshape(-1, Z); d = pg[ix].tobytes()[:v['size']]; assert hashlib.sha256(d).hexdigest() == sys.argv[2]; open(sys.argv[3], 'wb').write(d); print('restored', len(d)); sys.exit()
big = json.load(open(P + 'proof/down-big.json')); L = []
for h, f in big.items():
    if os.path.exists(f) and os.path.getsize(f) > 5e7:
        with open(f, 'rb') as g:
            if g.read(16) == b'SQLite format 3\0': L.append((os.path.getmtime(f), os.path.getsize(f), h, f))
L.sort(key=lambda x: x[1]); print(len(L), 'databases', round(sum(x[1] for x in L) / 1e9, 2), 'GB; smallest', L[0][1] if L else 0, 'largest', L[-1][1] if L else 0)
if sys.argv[1] == 'list': [print(x[1], x[2][:12]) for x in L]; sys.exit()
newest = L[-1]; L = L[:-1]; seen, X, n = {}, {}, 0          # the database only grows, so the largest is the newest: it stays loose
with lzma.open(O + 'pages.bin.xz', 'wb', preset=1) as out:
    for _, size, h, f in L:
        ix = []
        with open(f, 'rb') as g:
            while True:
                b = g.read(Z)
                if not b: break
                if len(b) < Z: b += b'\0' * (Z - len(b))
                k = hashlib.blake2b(b, digest_size=16).digest(); i = seen.get(k)
                if i is None: i = seen[k] = n; n += 1; out.write(b)
                ix.append(i)
        with lzma.open(O + h + '.idx.xz', 'wb', preset=1) as q: q.write(np.array(ix, '<u4').tobytes())
        X[h] = dict(size=size); print(h[:12], size, 'pages so far', n, flush=True)
json.dump(X, open(O + 'index.json', 'w')); pg = np.frombuffer(lzma.open(O + 'pages.bin.xz').read(), 'u1').reshape(-1, Z); good = []
for _, size, h, f in L:
    ix = np.frombuffer(lzma.open(O + h + '.idx.xz').read(), '<u4'); k = hashlib.sha256(); left = size
    for a in range(0, len(ix), 20000): c = pg[ix[a:a + 20000]].tobytes()[:left]; left -= len(c); k.update(c)
    if k.hexdigest() == h: good.append(f)
    else: print('DOES NOT MATCH, kept loose:', h)
print('rebuilt and matched', len(good), 'of', len(L))
for f in good: os.remove(f)
print('now', round(sum(os.path.getsize(O + x) for x in os.listdir(O)) / 1e9, 2), 'GB instead of', round(sum(x[1] for x in L) / 1e9, 2), '| newest kept loose', newest[2])
