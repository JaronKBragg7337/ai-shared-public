import numpy as np, gzip, os, json, struct, io, subprocess, sys
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/site/lab/newsroom-test/assets/'; os.makedirs(A + 'walls', exist_ok=True); N = 'C:/Users/lilli/Projects/necklace-unreal/'; D = N + 'NewsAudio/2026-12-22/'
a = np.load(R + '/out/light.npy').astype('f4'); a = np.clip(a, 0, 1); Image.fromarray((a ** .25 * 255 + .5).astype('u1')).save(A + 'light.webp', quality=88, method=6)
for w in ('joe', 'alien'):
    if os.path.exists(A + w + '.bin'): open(A + w + '.dat', 'wb').write(gzip.compress(open(A + w + '.bin', 'rb').read(), 9)); os.makedirs(R + '/out', exist_ok=True); os.replace(A + w + '.bin', R + '/out/' + w + '.bin')
# Vex: same model, pictures as webp
b = open(N + 'SetSource/Vex/vex.glb', 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]; out = bytearray(); views = []
print(j['images'], j['materials'][2], j.get('textures')); img = {i['bufferView']: k for k, i in enumerate(j['images'])}
for i, v in enumerate(j['bufferViews']):
    d = B[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]
    if i in img: im = Image.open(io.BytesIO(d)); print(im.size, im.mode); im = im.convert('RGB'); im = im.resize((min(2048, im.width),) * 2, Image.LANCZOS); f = io.BytesIO(); im.save(f, 'WEBP', quality=88, method=6); d = f.getvalue(); j['images'][img[i]]['mimeType'] = 'image/webp'
    while len(out) % 4: out.append(0)
    w = dict(v); w['byteOffset'] = len(out); w['byteLength'] = len(d); views.append(w); out += d
j['bufferViews'] = views; j['buffers'][0]['byteLength'] = len(out)
for t in j['textures']: s = t.pop('source', t.get('extensions', {}).get('EXT_texture_webp', {}).get('source')); t['extensions'] = {'EXT_texture_webp': {'source': s}}
j['extensionsUsed'] = list(set(j.get('extensionsUsed', []) + ['EXT_texture_webp'])); h = json.dumps(j, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); out += b'\0' * (-len(out) % 4); open(A + 'vex.glb', 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(h) + len(out)) + struct.pack('<II', len(h), 0x4E4F534A) + h + struct.pack('<II', len(out), 0x004E4942) + bytes(out))
s = json.load(open(R + '/site/lab/newsroom-test/show.json', encoding='utf8'))
for g in s['segments']: Image.open(D + 'walls/%02d.png' % g['wall']).convert('RGB').resize((1680, 720), Image.LANCZOS).save(A + 'walls/%02d.webp' % g['wall'], quality=82, method=6)
Image.open('C:/Users/lilli/AI-Shared/projects/news-show/blender/monitor.png').convert('RGB').resize((512, 830)).save(A + 'monitor.webp', quality=82)
if not os.path.exists(A + 'voices.m4a'): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(s['from_']), '-t', str(s['to'] - s['from_']), '-i', D + 'episode.wav', '-ac', '1', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', A + 'voices.m4a'], check=True)
if not os.path.exists(R + '/out/unreal.mp4'): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(s['from_']), '-t', str(s['to'] - s['from_']), '-i', 'C:/Users/lilli/Backups/supabase-2026-12-22/files/news-video/2026-12-22.mp4', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-c:a', 'copy', '-movflags', '+faststart', R + '/out/unreal.mp4'], check=True)
t = 0
for r, _, F in os.walk(A):
    for f in F: z = os.path.getsize(r + '/' + f); t += z; print(f, z)
print('TOTAL', t / 1e6)
