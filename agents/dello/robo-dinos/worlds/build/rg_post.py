# ground.npy -> ground.jpg and ground_s.jpg; range.json. python rg_post.py ground|json|sheet out names...
import sys, os, json, numpy as np; from PIL import Image; from post import enc, half, EXR, TEST, ROOT, aces
O = ROOT + '/test/range_next'; os.makedirs(O, exist_ok=True); do = sys.argv[1]
if do == 'ground':
    e = json.load(open(EXR + '/plain_state.json'))['exposure']; a = np.load(EXR + '/range_ground.npy').astype(np.float32) * e; g = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0; a *= g; print('ground', a.shape, 'mean', a.mean((0, 1)), 'edge ring', a[:40].mean((0, 1)))
    Image.fromarray(enc(a)).save(O + '/ground.jpg', quality=91, subsampling=0); Image.fromarray(enc(half(a) if a.shape[0] == 4096 else a)).save(O + '/ground_s.jpg', quality=89, subsampling=0); print({f: os.path.getsize(O + '/' + f) // 1024 for f in os.listdir(O)})
if do == 'pad': e = json.load(open(EXR + '/plain_state.json'))['exposure']; a = np.load(EXR + '/range_pad.npy').astype(np.float32) * e; Image.fromarray(enc(a)).save(O + '/pad.jpg', quality=88, subsampling=0); Image.fromarray(enc(half(a))).save(O + '/pad_s.jpg', quality=88, subsampling=0); print('pad', a.mean((0, 1)), os.path.getsize(O + '/pad.jpg') // 1024, os.path.getsize(O + '/pad_s.jpg') // 1024)
if do == 'json': import rg_layout; o = rg_layout.page_json(O + '/range.json'); print(len(o['solids']), 'solids', len(o['props']), 'props', o['spots'])
if do == 'sheet':
    ex = float(sys.argv[3]); N = sys.argv[4:]; c = 2; w = 960; im = [Image.fromarray((aces(np.load('%s/range_%s.npy' % (EXR, n)), ex) * 255 + .5).astype(np.uint8)) for n in N]; h = round(im[0].height * w / im[0].width); s = Image.new('RGB', (c * w if len(N) > 1 else w, (len(N) + 1) // 2 * h)); [s.paste(m.resize((w, h), 1), (i % 2 * w, i // 2 * h)) for i, m in enumerate(im)]; s.save(TEST + '/' + sys.argv[2], quality=88)
