import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
for n in sys.argv[sys.argv.index('--')+1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); A=load(SRC+n+'.glb'); lo,hi=bounds(A); print('DBG ==',n,[round(v,2) for v in lo],[round(v,2) for v in hi],len(A),'pieces',sum(tris(o) for o in A),'tris')
    for o in A[:60]: a,b=bounds([o]); print('DBG  ',o.name,[round(v,2) for v in a],[round(v,2) for v in b],tris(o),[m.name for m in o.data.materials if m][:4],'img' if any(m and m.node_tree and any(x.type=='TEX_IMAGE' for x in m.node_tree.nodes) for m in o.data.materials) else '')
