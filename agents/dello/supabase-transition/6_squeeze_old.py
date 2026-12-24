"""Makes the old backup versions smaller without losing a byte. Every file is rebuilt from the small form and its sha256 checked BEFORE the loose copy goes.
  (voices venv python) 6_squeeze_old.py wav            sound files -> old/xx/<sha>.fz  (FLAC inside, header and tail kept exactly)
  6_squeeze_old.py pack <magic hex> <name>             files that start with these bytes -> old-packs/<name>-NN.7z
  6_squeeze_old.py restore <sha256> <out file>
Never touched: the live files, the newest memory.db, and any file the current cloud backup still names (Claude's last cleanup checks those)."""
import sys, os, io, json, hashlib, struct, subprocess, time, shutil
from concurrent.futures import ProcessPoolExecutor
P = 'C:/Users/lilli/Backups/supabase-2026-12-22/'; K = P + 'old-packs/'
def sha(b): return hashlib.sha256(b).hexdigest()
def split(b):      # wav -> header, samples, tail, format
    i = 12; fmt = None
    while i + 8 <= len(b):
        k, n = b[i:i + 4], struct.unpack('<I', b[i + 4:i + 8])[0]
        if k == b'fmt ': fmt = struct.unpack('<HHIIHH', b[i + 8:i + 24])
        if k == b'data': n = min(n, len(b) - i - 8); return b[:i + 8], b[i + 8:i + 8 + n], b[i + 8 + n:], fmt
        i += 8 + n + (n & 1)
    return None
def unfz(b):
    import soundfile as sf, numpy as np
    a, t, w = struct.unpack('<III', b[5:17]); o = 17; head = b[o:o + a]; tail = b[o + a:o + a + t]; x, _ = sf.read(io.BytesIO(b[o + a + t:]), dtype='int16' if w == 16 else 'int32', always_2d=True)
    if w == 16: d = x.astype('<i2').tobytes()
    else: d = (x >> 8).astype('<i4').reshape(-1).view('u1').reshape(-1, 4)[:, :3].tobytes()
    return head + d + tail
def one(j):
    import soundfile as sf, numpy as np
    h, f = j
    try:
        b = open(f, 'rb').read(); s = split(b)
        if not s or not s[3] or s[3][0] not in (1, 0xFFFE) or s[3][5] not in (16, 24) or not s[1]: return h, 0, 'other kind of sound'
        head, d, tail, (_, ch, sr, _, _, w) = s
        if len(d) % (ch * w // 8): return h, 0, 'odd length'
        if w == 16: x = np.frombuffer(d, '<i2').reshape(-1, ch)
        else: q = np.zeros((len(d) // 3, 4), 'u1'); q[:, 1:] = np.frombuffer(d, 'u1').reshape(-1, 3); x = q.reshape(-1).view('<i4').reshape(-1, ch)
        o = io.BytesIO(); sf.write(o, x, sr, format='FLAC', subtype='PCM_%d' % w); z = b'HBFZ1' + struct.pack('<III', len(head), len(tail), w) + head + tail + o.getvalue()
        with open(f + '.fz.tmp', 'wb') as g: g.write(z); g.flush(); os.fsync(g.fileno())
        if sha(unfz(open(f + '.fz.tmp', 'rb').read())) != h: os.remove(f + '.fz.tmp'); return h, 0, 'does not rebuild'
        os.replace(f + '.fz.tmp', f + '.fz'); os.remove(f); return h, len(b) - len(z), 'ok'
    except Exception as e: return h, 0, type(e).__name__ + ' ' + str(e)[:60]
def rehash(j): return j[0], hashlib.sha256(open(j[1], 'rb').read()).hexdigest() == j[0]
def todo(magic):
    m = json.load(open('C:/Users/lilli/AI-Shared/state/offsite-backup-manifest.json', encoding='utf8')); keep = {q['sha256'] for s in m['sets'].values() for q in s['files'].values()}; D = {}
    for f in ('down-big', 'down-small'): D.update(json.load(open(P + 'proof/%s.json' % f)))
    L = []; held = 0
    for h, f in D.items():
        if not os.path.exists(f): continue
        with open(f, 'rb') as g: b = g.read(8)
        if b.startswith(magic):
            if h in keep: held += 1
            else: L.append((h, f, os.path.getsize(f)))
    print('to squeeze', len(L), round(sum(x[2] for x in L) / 1e9, 2), 'GB; left alone because the current backup names them', held, flush=True); return L
if __name__ == '__main__':
    t0 = time.time(); c = sys.argv[1]
    if c == 'restore':
        f = P + 'old/%s/%s' % (sys.argv[2][:2], sys.argv[2])
        if os.path.exists(f): b = open(f, 'rb').read()
        elif os.path.exists(f + '.fz'): b = unfz(open(f + '.fz', 'rb').read())
        else: b = subprocess.run(['7z', 'x', '-so', K + json.load(open(K + 'index.json'))[sys.argv[2]], sys.argv[2]], capture_output=True, check=True).stdout
        assert sha(b) == sys.argv[2]; open(sys.argv[3], 'wb').write(b); print('restored', len(b))
    elif c == 'wav':
        L = todo(b'RIFF'); L = L[:int(sys.argv[2])] if len(sys.argv) > 2 else L; saved = n = 0; why = {}
        with ProcessPoolExecutor(18) as ex:
            for h, s, r in ex.map(one, [x[:2] for x in L], chunksize=12): saved += s; n += r == 'ok'; why[r] = why.get(r, 0) + 1
        print('squeezed', n, 'of', len(L), 'saved', round(saved / 1e9, 2), 'GB', why, round(time.time() - t0), 's')
    elif c == 'pack':
        os.makedirs(K, exist_ok=True); X = json.load(open(K + 'index.json')) if os.path.exists(K + 'index.json') else {}; L = sorted(todo(bytes.fromhex(sys.argv[2])), key=lambda x: x[2]); lim = int(sys.argv[4]) if len(sys.argv) > 4 else 99; G = []; z = 9e99
        for x in L:
            if z > 2.2e9: G.append([]); z = 0
            G[-1].append(x); z += x[2]
        saved = 0
        for k, g in enumerate(G[:lim]):
            a = K + '%s-%02d.7z' % (sys.argv[3], k); l = K + 'list.txt'; T = K + 'check'; shutil.rmtree(T, ignore_errors=True)
            if os.path.exists(a): sys.exit('already there: ' + a)
            open(l, 'w').write('\n'.join(x[1].replace('/', '\\') for x in g)); subprocess.run(['7z', 'a', '-t7z', '-mx=3', '-m0=lzma2:d=64m', '-mmt=12', '-ms=on', '-bso0', '-bsp0', a, '@' + l], check=True)
            subprocess.run(['7z', 'e', '-bso0', '-bsp0', '-y', '-o' + T, a], check=True)
            with ProcessPoolExecutor(12) as ex: good = {h for h, ok in ex.map(rehash, [(x[0], T + '/' + x[0]) for x in g], chunksize=16) if ok}
            shutil.rmtree(T); s = sum(x[2] for x in g) - os.path.getsize(a)
            if len(good) != len(g): os.remove(a); print('pack', k, 'does not rebuild, loose files kept', len(g) - len(good)); continue
            X.update({x[0]: os.path.basename(a) for x in g}); json.dump(X, open(K + 'index.json.tmp', 'w')); os.replace(K + 'index.json.tmp', K + 'index.json')
            for x in g: os.remove(x[1])
            saved += s; print('pack', k, len(g), 'files', round(sum(x[2] for x in g) / 1e9, 2), 'GB ->', round(os.path.getsize(a) / 1e9, 2), 'GB', round(time.time() - t0), 's', flush=True)
        print('saved', round(saved / 1e9, 2), 'GB')
