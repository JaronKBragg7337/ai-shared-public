import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import bpy; from shapes import *; import violin as V, shapes as S
OUT='C:/Users/lilli/Projects/hb-render-dello/assets/workshop/'; os.makedirs(OUT,exist_ok=True)
V.violin(); see(S.PARTS,12,.12); print('TRIS',glb(S.PARTS,OUT+'violin_try.glb'),{p['m'] for p in S.PARTS})
