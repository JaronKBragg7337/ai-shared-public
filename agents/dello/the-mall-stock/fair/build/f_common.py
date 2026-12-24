# shared by the f_*.py scripts (helper "fair")
import os,sys,time,math,json,random
os.environ.setdefault('MALL_TMP','C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_fair')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from w_common import *
from shelf import _py
SRC=os.path.dirname(HERE)+'/src/'; TREE='C:/Users/lilli/Projects/netlify-unwrapped/tree/public/'; SITEG='C:/Users/lilli/Projects/heartbeat-observatory/games/'
AMB='C:/Users/lilli/AI-Shared/projects/accumulation-sort/clones/parkworks-tycoon/public/'
def only(path,names):
    A=load(path); names=[names] if isinstance(names,str) else names; obs=[o for o in A if o.name.split('.')[0] in names]
    flatten(obs); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in obs]; return obs
def raw(obs,name,view=(-.9,-1.5,.75),res=640,samples=24):
    gpu(); 
    if not bpy.context.scene.world: bpy.context.scene.world=bpy.data.worlds.new('w')
    picture(TMP+'/raw_%s.webp'%name,obs,view,res,samples)
def tile(names,out,cols=4,s=420,d=None):
    d=d or TMP+'/raw_'
    _py("""
import sys,os; from PIL import Image,ImageDraw
d,out,c,s,*ids=sys.argv[1:]; c=int(c); s=int(s); n=len(ids); c=min(c,n); r=(n+c-1)//c; S=Image.new('RGB',(c*s,r*(s+18)),(40,36,32)); D=ImageDraw.Draw(S)
for i,k in enumerate(ids):
    try: S.paste(Image.open(d+k+'.webp').resize((s,s)),(i%c*s,i//c*(s+18)))
    except Exception as e: print(k,e)
    D.text((i%c*s+8,i//c*(s+18)+s+3),k,fill=(255,240,220))
S.save(out,quality=88)
""",d,out,cols,s,*names)
def shadeauto(o,ang=40):
    """smooth where the surface is round, crisp at real edges"""
    act(o); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(ang))
def weld(o,d=1e-4):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=d); bm.to_mesh(o.data); bm.free(); return o
def bevel(o,w,seg=2,ang=35):
    m=o.modifiers.new('b','BEVEL'); m.width=w; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=math.radians(ang); m.harden_normals=False; act(o); bpy.ops.object.modifier_apply(modifier='b'); return o
