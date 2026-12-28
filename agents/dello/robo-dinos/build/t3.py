import sys; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build')
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
import json,kit; kit.CELLS.update(json.load(open('C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/tex/cells.json')))
from rex_gear import *; import look, rig as RG, rex_moves, rex_all
from mathutils import Matrix
arg=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
rex_all.make(); HIDE=(arg[2] if len(arg)>2 else 'lamps,horns,club,blade,saddle,carriage,cargo').split(',')
kit.mirror_pist(); pk=pack(4096); R=RG.Rig(J,kit.PIST); ob=RG.armature(R); M=rex_moves.moves(R)
def bind(g,sk):
    o=to_obj(g,None if sk else R.pos[g.bone],pk)
    if sk:
        vg={}; 
        for i,w in enumerate(g.w):
            for b,x in w: vg.setdefault((b,round(x,3)),[]).append(i)
        for (b,x),l in vg.items(): (o.vertex_groups.get(b) or o.vertex_groups.new(name=b)).add(l,x,'REPLACE')
        o.parent=ob; m=o.modifiers.new('a','ARMATURE'); m.object=ob
    else: o.parent=ob; o.parent_type='BONE'; o.parent_bone=g.bone; o.matrix_parent_inverse=Matrix.Translation((0,-.12,0))
    return o
for g in (FL,mirror(FL),FC): bind(g,True)
for g,b,gr,m in PIECES:
    for h in ([g,mirror(g)] if m else [g]): bind(h,False).hide_render=gr in HIDE
look.mats(); look.texmats('rex',arg[3] if len(arg)>3 else '2'); look.setup(*((1500,850,32) if len(arg)>1 else (900,560,20)))
O='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/'
V={'i':((.4,-7.2,2.0),(0,-1.6,1.9),32),'u':((5.5,-5.5,.5),(0,-.5,2.6),24),'b':((7,-6,1.6),(.6,-1.0,1.9),40),'s':((16,-1.5,2.6),(0,-.6,2.6),42),'f':((3.5,-14,2.4),(0,-1.0,2.6),42),'t':((10,-10,3.2),(0,-.8,2.5),40),'w':((1.2,-12.0,2.0),(0,-1.5,1.7),46),'h':((3.2,-8,5),(0,-4.5,4.8),45)}
for a in arg[0].split(','):
    c,t,v=a.split(':'); fn,dur,_,_=M[c]; RG.apply(R,ob,fn(float(t))); bpy.context.view_layer.update(); look.shots([('p_%s_%s_%s'%(c,t,v),*V[v])],O)
