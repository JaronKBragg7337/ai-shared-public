# what a listening program hears in each sample, and how each voice moves
import sys, numpy as np
import soundfile as sf
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=6, local_files_only=True)
for v in sys.argv[1:]:
    x, r = sf.read(f'samples/{v}.wav'); x = x if x.ndim == 1 else x.mean(1); f = []
    for i in range(0, len(x) - 2048, 480):
        y = x[i:i+2048]; y = y - y.mean()
        if np.sqrt((y**2).mean()) < .02: continue
        c = np.correlate(y, y, 'full')[2047:]; a, b = r // 400, r // 65; k = a + int(np.argmax(c[a:b]))
        if c[k] > .5 * c[0]: f.append(r / k)
    f = np.array(f); st = 12 * np.log2(f / np.median(f)); t = ' '.join(s.text.strip() for s in m.transcribe(np.interp(np.arange(0, len(x) / r, 1 / 16000), np.arange(len(x)) / r, x).astype('float32'), beam_size=1)[0])
    print(f'{v:11s} pitch {np.median(f):4.0f} Hz  movement {np.percentile(st,90)-np.percentile(st,10):4.1f} semitones  loudness {np.sqrt((x**2).mean()):.3f}  peak {abs(x).max():.2f} | {t}')
