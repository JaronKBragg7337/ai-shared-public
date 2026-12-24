import numpy as np
AZ = [0, 14, 28, 40, 49, 55, 62, 70, 80, 88, 104, 112, 122, 140, 180]
HL = dict(nora=[.545, .55, .575, .54, .45, .35, .22, .07, -.05, .30, .32, -.02, -.42, -.62, -.66], miles=[.54, .555, .60, .575, .47, .35, .19, .00, -.25, .26, .28, -.02, -.40, -.58, -.62])
def azi(P, C): return np.degrees(np.arctan2(np.abs(P[..., 0]), -(P[..., 1] - C[1])))
def edge(P, who, C, E, H): x, y, z = np.abs(P[..., 0]) + .013 * (P[..., 0] > 0), P[..., 1], P[..., 2]; w = .030 * np.sin(z * 190 + x * 95) + .022 * np.sin(y * 310 - z * 120 + 1.3) + .016 * np.sin(x * 520 + y * 260 + z * 410); return (z - E[2]) / H - np.interp(azi(P, C), AZ, HL[who]) + w * (azi(P, C) < 92)          # a real hairline wanders a little
