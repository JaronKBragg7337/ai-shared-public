# exr/tw_ground.npy, tw_pad.npy -> next/ground.jpg, ground_s.jpg, pad.jpg, pad_s.jpg, slab.png. python gpost.py ground|pad
import sys, os, json, numpy as np; from PIL import Image; H = 'C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/town'; sys.path.insert(0, 'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/build'); from post import enc, half
e = json.load(open('C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/exr/plain_state.json'))['exposure']; O = H + '/next'; os.makedirs(O, exist_ok=True)
for n in sys.argv[1:]:
    a = np.load('%s/exr/tw_%s.npy' % (H, n)).astype(np.float32) * e; print(n, a.shape, 'mean', a.mean((0, 1))); Image.fromarray(enc(a)).save('%s/%s.jpg' % (O, n), quality=88, subsampling=0); Image.fromarray(enc(half(a) if a.shape[0] == 4096 else a)).save('%s/%s_s.jpg' % (O, n), quality=88, subsampling=0); print({f: os.path.getsize(O + '/' + f) // 1024 for f in os.listdir(O) if f.startswith(n)})
Image.open(H + '/exr/slab.png').save(O + '/slab.png')
