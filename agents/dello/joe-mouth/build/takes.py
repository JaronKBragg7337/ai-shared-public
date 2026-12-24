# one more take of every Joe line, keeping the voice maker's own time for every sound -> out/takes.npz + takes.json (so the shapes can be tuned without making voices again)
import sys, json, os, time, numpy as np, soundfile as sf; from kokoro import KPipeline
D = sys.argv[1]; O = sys.argv[2]; J = lambda f: json.load(open(D + '/' + f, encoding='utf8')); plan, SEG = J('plan.json'), J('script.json')['segments']; st = J('settings.json').get('joe', {}); t0 = time.time()
kp = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M'); T, S = {}, {}
for l in plan['lines']:
    if l['who'] != 'joe': continue
    P, snd, off = [], [], 0.
    for r in kp(SEG[l['seg']]['lines'][l['line']]['text'], voice='am_onyx', speed=float(st.get('speed', .97))):
        a = r.audio.cpu().numpy(); d = r.output.pred_dur.cpu().numpy(); ph = [c for c in r.phonemes if kp.model.vocab.get(c) is not None]; assert len(d) == len(ph) + 2; u = len(a) / 24000 / d.sum(); e = np.cumsum(d) * u
        for i, c in enumerate(ph): P.append([round(off + e[i], 4), round(off + e[i + 1], 4), c])
        snd.append(a); off += len(a) / 24000
    T[l['file']] = P; S[l['file']] = np.concatenate(snd); w = sf.info(D + '/' + l['file']).duration; print(l['file'], 'take %.3f s, heard %.3f s, apart %+.0f ms' % (off, w, (w - off) * 1000))
json.dump(T, open(O + '/takes.json', 'w', encoding='utf8'), ensure_ascii=False); np.savez(O + '/takes.npz', **S); print('%.0f s' % (time.time() - t0))
