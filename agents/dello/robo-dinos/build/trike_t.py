# quick looks at the robot Triceratops.  trike_t.py -- clip:time:view[,...] [w h spp] [hide=a,b] [lv=2|0] [vis=armour..]
import sys, json; HERE='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/'; sys.path.insert(0,HERE+'build')
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
import kit; kit.CELLS.update(json.load(open(HERE+'out/tex/cells.json')))
import look, rig as RG, trike_all; from trike_all import *
from mathutils import Matrix
arg=sys.argv[sys.argv.index('--')+1:]; opt=dict(a.split('=') for a in arg[1:] if '=' in a); W,Hh,SP=[int(x) for x in opt.get('size','900x530x20').split('x')]
_,_,_,MV,INFO=trike_all.make(); ON=opt.get('with',','.join(INFO['with'])).split(','); HIDE=[e for e in INFO['extras'] if e not in ON]+opt.get('hide','').split(',')
kit.mirror_pist(); pk=pack(4096); print('SAY PIXELS PER METRE',round(pk[0]) if pk else None,'islands',len(ISL)); R=RG.Rig(J,kit.PIST); ob=RG.armature(R); cnt={}
def bind(g,sk,gr):
    o=to_obj(g,None if sk else R.pos[g.bone],pk); cnt[gr]=cnt.get(gr,0)+sum(len(p.vertices)-2 for p in o.data.polygons)
    if sk:
        vg={}
        for i,w in enumerate(g.w):
            for b,x in w: vg.setdefault((b,round(x,3)),[]).append(i)
        for (b,x),l in vg.items(): (o.vertex_groups.get(b) or o.vertex_groups.new(name=b)).add(l,x,'REPLACE')
        o.parent=ob; m=o.modifiers.new('a','ARMATURE'); m.object=ob
    else: o.parent=ob; o.parent_type='BONE'; o.parent_bone=g.bone; o.matrix_parent_inverse=Matrix.Translation((0,-.12,0))
    return o
for g in (FL,mirror(FL),FC): bind(g,True,'frame').hide_render='frame' in HIDE
for g,b,gr,m in PIECES:
    for h in ([g,mirror(g)] if m else [g]): bind(h,False,gr).hide_render=gr in HIDE or ('armour' in HIDE and gr not in INFO['extras'])
ex=INFO['extras']; print('SAY tris: frame',cnt['frame'],'armour',sum(v for k,v in cnt.items() if k!='frame' and k not in ex),'extras',{k:v for k,v in cnt.items() if k in ex},'all',{k:v for k,v in cnt.items() if k not in ex})
import os; lv=opt.get('lv','2'); look.mats(); (look.texmats('trike',lv) if lv!='0' and os.path.exists(HERE+'out/tex/trike_a%s.png'%lv) else None); look.setup(W,Hh,SP)
V={'P':((9.8,-11.3,2.3),(.25,-.2,2.95),41),'W':((17.5,-2.6,2.5),(0,.12,2.92),46),'E':((3.7,-7.6,2.2),(.12,-3.05,2.12),47),'s':((15.5,-.2,2.5),(0,.35,2.35),42),'S':((15.5,-.2,2.2),(0,.35,1.75),50),'t':((8.6,-9.2,3.0),(0,-.1,2.15),44),'T':((9.6,-10.6,3.6),(.1,.2,2.75),42),'f':((1.8,-12.5,2.4),(0,-1,2.1),46),'h':((3.1,-7.4,2.7),(.05,-3.0,2.15),48),'H':((4.6,-4.6,2.5),(.2,-3.0,2.15),50),'b':((6.0,9.4,5.2),(0,.4,2.3),42),'u':((4.8,-5.2,.35),(0,-.2,1.8),28),'a':((5.5,-5.0,9.5),(0,.2,2.6),40),'F':((3.6,-4.8,1.0),(.95,-1.4,1.1),46),'L':((5.6,-1.2,1.5),(.9,1.2,1.3),42),'k':((2.4,1.2,3.9),(0,-2.2,2.6),40),'c':((6.0,-3.6,5.4),(0,.45,4.2),42),'C':((4.2,5.6,5.0),(0,.6,4.2),40),'i':((.0,-.45,5.05),(0,2.2,4.1),22),'l':((5.6,.4,2.6),(.9,.1,2.6),36),'d':((0.01,.3,12),(0,.3,2),40),'e':((1.9,-5.6,2.2),(.3,-3.0,2.2),70),'g':((-9,-7.5,1.2),(0,.1,2.6),42)}
MOV=MV(R) if MV else None; O=HERE+'out/'
for a in arg[0].split(','):
    c,t,v=a.split(':')
    if MOV: RG.apply(R,ob,MOV[c][0](float(t))); bpy.context.view_layer.update()
    look.shots([('t_%s_%s_%s'%(c,t,v)+('_lv'+lv if lv!='2' else '')+('_'+opt['with'].split(',')[0] if 'with' in opt else ''),*V[v])],O)
