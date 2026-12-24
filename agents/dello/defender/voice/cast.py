"""Voices for The Defender: every person their own. Only the voice maker's own free voices, mixed; never Joe's or Vex's.
   A voice here = timbre mix + how they speak (rhythm) mix + size of the throat (resample) + speed.
   First number half of a Kokoro voice is the sound, the second half is the rhythm and melody."""
import numpy as np, torch, glob, os
D = glob.glob(os.path.expanduser('~/.cache/huggingface/hub/models--hexgrad--Kokoro-82M/snapshots/*/voices'))[0]
V = {k: torch.load(f'{D}/{n}.pt', weights_only=True) for k, n in dict(H='af_heart', M='am_michael', D='bm_daniel', G='bm_george').items()}
# sound mix, rhythm mix, throat (over 1 = smaller, higher), speed.   Women = H plus differences between men, so the voice stays a woman's
def mix(m): return sum(V[k] * w for k, w in m.items())
CAST = {
 'judge':      (dict(H=1, G=.45, M=-.45), dict(H=.6, G=.4), .93, .96), 'partner': (dict(H=1, D=.30, G=-.30), dict(H=1.05, M=-.05), 1.0, 1.05), 'dolores': (dict(H=1, G=.7, D=-.7), dict(H=.5, G=.5), .97, .86), 'voss': (dict(H=1, M=.5, G=-.5), dict(H=.55, M=.45), .92, 1.05), 'guard': (dict(H=1, M=.4, D=-.4), dict(H=.8, M=.2), .96, 1.08), 'helper': (dict(H=1), dict(H=1), 1.04, 1.05),
 'prosecutor': (dict(M=.55, G=.45), dict(M=.7, G=.3), .95, 1.0), 'client': (dict(M=.85, H=.15), dict(M=.8, H=.2), 1.07, 1.0), 'clerk': (dict(D=.7, M=.3), dict(M=.7, D=.3), 1.0, 1.0), 'bailiff': (dict(M=1.15, D=-.15), dict(M=1), .90, .98), 'pruitt': (dict(M=1.2, G=-.2), dict(M=1), 1.03, 1.03), 'walter': (dict(G=.75, M=.25), dict(G=.6, M=.4), .94, .88), 'farrow': (dict(M=.6, D=.4), dict(M=.8, D=.2), 1.05, 1.08), 'grant': (dict(M=1.35, D=-.35), dict(M=.9, H=.1), .99, 1.07), 'okoro': (dict(G=.35, M=.65), dict(M=.6, G=.4), .88, .95),
 'you_a': (dict(H=1, D=-.35, M=.35), dict(H=.9, M=.1), .985, 1.03), 'you_b': (dict(M=1.1, G=-.1), dict(M=1), .98, 1.02),
 'j1': (dict(H=1, G=.3, D=-.3), dict(H=.8, M=.2), .95, 1.03), 'j2': (dict(M=.8, G=.2), dict(M=1), .87, .97), 'j3': (dict(H=1, M=-.4, D=.4), dict(H=.7, D=.3), 1.03, 1.08), 'j4': (dict(M=.5, G=.5), dict(M=.8, G=.2), .90, .90), 'j5': (dict(H=1.1, G=-.1), dict(H=1.1, G=-.1), 1.08, 1.08), 'j6': (dict(M=.7, D=.3), dict(M=1), .95, 1.05), 'j7': (dict(H=1, D=.5, M=-.5), dict(H=.6, D=.4), .97, .95), 'j8': (dict(M=1.3, G=-.3), dict(M=1), .91, 1.03), 'j9': (dict(H=1, G=.55, M=-.55), dict(H=.5, D=.5), 1.01, .87), 'j10': (dict(M=.8, H=.2), dict(M=.9, H=.1), 1.05, 1.10), 'j11': (dict(H=1, M=.6, D=-.6), dict(H=.7, M=.3), .93, .97), 'j12': (dict(D=.5, M=.5), dict(M=1), .93, 1.0), 'j13': (dict(H=1, D=.45, G=.1, M=-.55), dict(H=.8, G=.2), 1.04, 1.0), 'j14': (dict(M=1.1, D=.35, G=-.45), dict(M=1), .905, 1.0), 'j15': (dict(H=1, M=.25, G=-.25), dict(H=1, M=.0), 1.01, 1.10), 'j16': (dict(M=.9, D=.1), dict(M=.8, G=.2), .88, .89) }
def style(who):
    a, b, throat, sp = CAST[who]; A, B = mix(a), mix(b); s = torch.cat([A[..., :128], B[..., 128:]], -1); return s, throat, sp
