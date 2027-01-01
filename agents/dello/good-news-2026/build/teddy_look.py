import sys, os; sys.path.insert(0, "C:/Users/lilli/AI-Shared/agents/dello/good-news-2026/build")
from teddy import *
start(); world('#C9B79B', .5); sheet(rect(-9, -4, 18, 14), '#B86F4A', (0, 2.5, 0), .05); sheet(rect(-9, -6, 18, 9), '#C9885E', (0, 0, -.03), .03, flat=True)
A = sitting((-1.05, 0, 0), 1.); lid_open(A, 1); B = side((.85, 0, 0), 1., face_=-1); lid_open(B, 1); g, z = gait(B, .13); [setattr(B[k], 'rotation_euler', v) for k, v in g.items()]; B['head'].rotation_euler = (0, .1, 0)
C = side((.9, .6, 1.75), .8, coyote='#A5764C', face_=-1); g, z = gait(C, .4); [setattr(C[k], 'rotation_euler', v) for k, v in g.items()]
D = side((-1.1, .6, 1.95), .8, face_=-1); lid_open(D, 1); g, z = gait(D, .62); [setattr(D[k], 'rotation_euler', v) for k, v in g.items()]
area((-4, -5, 6), (0, 0, 1), 700, 1.2, '#FFDCA8'); area((5, -6, 3), (0, 0, 1), 200, 4, '#BFD8F0'); cam = camera(50); film(cam, lambda t: dict(at=(0, -8.6, 1.5), to=(0, 0, 1.35)), .2); shoot('teddy', 1, cam, 64)
