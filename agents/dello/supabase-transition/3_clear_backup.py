"""Steps 4 and 7: remove files from the cloud backup bucket. DELETES FOR GOOD, so it only counts unless told --really.
  leftovers   everything except what can't be replaced (keeps Necklace without news, code, Sapling results, and the manifests)
  rest        what is left; only after the Drive copy is checked (needs pack/drive-checked.txt)
Never touches a file whose sha256 is not in proof/*.json (a checked copy on the MSI), whatever the mode.
Only the seat that holds Jaron's own yes runs --really."""
import json, sys
from common import *
mode = sys.argv[1]; m = json.load(open(ROOT + '/state/offsite-backup-manifest.json', encoding='utf8')); keep = set()
if mode == 'leftovers':
    for s in ('code', 'sapling', 'necklace'):
        for p, q in m['sets'][s]['files'].items():
            a = p.replace('\\', '/')
            if s == 'necklace' and (a.startswith('NewsAudio/') or a.startswith('Content/NewsAudio/')): continue
            keep.add(q['sha256'])
elif mode == 'rest':
    if not os.path.exists(OUT + '/pack/drive-checked.txt'): sys.exit('The Drive copy has not been checked yet.')
else: sys.exit(__doc__)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(8) as ex: files = [x for L in ex.map(lambda i: listing('msi-backups', 'blobs/%02x' % i), range(256)) for x in L]
proof = {}
for f in ('here', 'down-small', 'down-big'):
    if os.path.exists(OUT + '/proof/%s.json' % f): proof.update({h: p for h, p in json.load(open(OUT + '/proof/%s.json' % f)).items() if os.path.exists(p)})
K = lambda n: n.split('/')[-1].split('.')[0]
left = [(n, s) for n, s in files if K(n) not in keep and K(n) not in proof]
print('no checked copy, so left alone:', len(left), round(sum(s for _, s in left) / 1e9, 2), 'GB')
gone = [(n, s) for n, s in files if K(n) not in keep and K(n) in proof]; G = set(gone); stay = [x for x in files if x not in G]
have = {n.split('/')[-1].split('.')[0] for n, _ in stay}
print('in the cloud', len(files), round(sum(s for _, s in files) / 1e9, 2), 'GB | delete', len(gone), round(sum(s for _, s in gone) / 1e9, 2), 'GB | stays', len(stay), round(sum(s for _, s in stay) / 1e9, 2), 'GB | keepers missing from the cloud', len(keep - have))
if '--really' not in sys.argv: print('Only counted. Nothing was deleted.'); sys.exit()
for i in range(0, len(gone), 500): call('/storage/v1/object/msi-backups', 'DELETE', {'prefixes': [n for n, _ in gone[i:i + 500]]}); print('deleted', min(i + 500, len(gone)), flush=True)
