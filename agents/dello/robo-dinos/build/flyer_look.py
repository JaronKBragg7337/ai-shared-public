# look at the flyer in Blender: bash b.sh "flyer: look" flyer_look.py -- stand:0:t,glide:0:f [hidden groups] [level|flat] [big]
import sys; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build')
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
import json,kit; O='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/'; kit.CELLS.update(json.load(open(O+'tex/cells.json')))
import flyer_all; from kit import *; import look, rig as RG
from mathutils import Matrix
arg=sys.argv[sys.argv.index('--')+1:]; HIDE=(arg[1] if len(arg)>1 else 'lamps').split(','); lev=arg[2] if len(arg)>2 else '2'; big=len(arg)>3
FR,PIECES,J,MOV,INFO=flyer_all.make(); mirror_pist(); pk=pack(4096); R=RG.Rig(J,kit.PIST); ob=RG.armature(R); M=MOV(R)
def bind(g,sk):
    o=to_obj(g,None if sk else R.pos[g.bone],pk)
    if sk:
        vg={}
        for i,w in enumerate(g.w):
            for b,x in w: vg.setdefault((b,round(x,3)),[]).append(i)
        for (b,x),l in vg.items(): (o.vertex_groups.get(b) or o.vertex_groups.new(name=b)).add(l,x,'REPLACE')
        o.parent=ob; m=o.modifiers.new('a','ARMATURE'); m.object=ob
    else: o.parent=ob; o.parent_type='BONE'; o.parent_bone=g.bone; o.matrix_parent_inverse=Matrix.Translation((0,-.12,0))
    return o
for g,m in FR:
    for h in ([g,mirror(g)] if m else [g]): bind(h,True)
for g,b,gr,m in PIECES:
    for h in ([g,mirror(g)] if m else [g]): bind(h,False).hide_render=gr in HIDE or ('armour' in HIDE and gr not in('guns','saddle','jets'))
look.COL['skin']=(.03,.16,.19,.45,0); look.mats()
if lev!='flat': look.texmats('flyer',lev)
look.setup(*((1500,850,40) if big else (900,560,20)))
V={'t':((9.2,-10.8,3.1),(0,-1.0,2.45),43),'s':((15,-1.3,2.6),(0,-1.35,2.45),42),'f':((3.2,-12.5,2.0),(0,-.4,2.4),42),'b':((7.5,9.5,4.4),(0,-.4,2.1),42),'h':((2.9,-6.6,4.1),(.05,-3.55,4.02),46),'w':((5.6,-3.2,2.1),(.75,-.1,1.55),44),'k':((5,4.4,2.9),(.5,.1,1.6),40),'d':((2.4,3.0,5.0),(0,-.4,2.7),36),'p':((3.8,-3.8,3.7),(.1,-.6,2.55),42),'l':((3.2,-3.2,.8),(.7,-.1,.7),36),'o':((.2,-1.4,13),(0,-1.2,2),40),
 'S':((17,-1.2,6.6),(0,-1.2,6),40),'F':((5.2,-13.5,3.3),(.2,-.4,6.0),33),'B':((8,10,9.2),(0,-.2,6),32),'T':((1.5,3.8,19),(0,-1.1,6),38),'U':((2.6,-5.4,1.6),(1.6,-.2,6),24),'W':((4.6,3.4,8.8),(2.5,-.1,6),36),'G':((6.5,-10.5,6.3),(0,-.6,5.9),30),'V':((.3,-.6,-8),(0,-.6,6),34),
 'Q':((9,-10,3.0),(0,-.6,6),34),'q':((8,-9.5,3),(0,-1.2,2.4),46),'c':((7.6,-8.6,2.7),(0,-1.35,2.62),36),'E':((5.6,-10.4,2.3),(.42,-.75,5.95),37),'H':((3.4,-3.4,11.4),(.3,-.5,6),30),'I':((3.6,-5.2,14.5),(.1,-.75,6),30),
 'N':((16,-6,3.4),(0,-.8,3.4),28)}
for a in arg[0].split(','):
    c,t,v=a.split(':')
    if v not in V: print('SAY no view',v); continue
    RG.apply(R,ob,M[c][0](float(t)) if c!='rest' else R.world({})); bpy.context.view_layer.update(); look.shots([('fl_%s_%s_%s%s'%(c,t,v,'_'+lev if lev not in('2','flat') else ''),*V[v])],O)
