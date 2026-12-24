# shared bits for wheels' shop scripts
import sys,os,time,math,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shelf import *
S='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/mall_wheels/src/'
RD='C:/Users/lilli/AI-Shared/agents/dello/the-road/site/road/assets/props/props.glb'
def meshes(obs): return [o for o in obs if o.type=='MESH']
def family(root): return [o for o in [root,*root.children_recursive] if o.type=='MESH']
def flatten(obs,M=Matrix.Identity(4)):
    """unparent, keeping where each thing is, then move all by M"""
    bpy.context.view_layer.update(); W=[o.matrix_world.copy() for o in obs]
    for o in obs: o.parent=None
    for o,w in zip(obs,W): o.matrix_world=M@w
    bpy.context.view_layer.update(); return obs
def turn(obs,deg): return flatten(obs,Matrix.Rotation(math.radians(deg),4,'Z'))
def join(obs,name):
    for o in obs:
        for md in list(o.modifiers): o.modifiers.remove(md)
        if o.data.users>1: o.data=o.data.copy()
        L=o.data.uv_layers          # one uv layer, one name, or joined pieces lose their pictures
        if L:
            keep=next((u for u in L if u.active_render),L[0]).name
            while len(L)>1: L.remove(next(u for u in L if u.name!=keep))
            L[0].name='uv'
        o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4)
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        if o: o.select_set(False)
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
    if len(obs)>1: bpy.ops.object.join()
    j=bpy.context.view_layer.objects.active; j.name=name; return j
def centre_of(o):
    P=np.array([tuple(o.matrix_world@Vector(c)) for c in o.bound_box]); return Vector((P.min(0)+P.max(0))/2)
def car_parts(obs,wheels):
    """body = everything that is not a wheel; wheels = list of [meshes] per wheel (origin = the first one's origin)"""
    bpy.context.view_layer.update()
    W=[]
    for g in wheels:
        at=g[0].matrix_world.to_translation().copy(); j=join(g,'w%d'%len(W)); j.data.transform(Matrix.Translation(-at)); j.location=at; W.append(j)
    bpy.context.view_layer.update()
    body=join([o for o in obs if not any(o in g for g in wheels)],'body')
    ys=[]
    for w in sorted(W,key=lambda w:w.location.y):
        if not ys or w.location.y-ys[-1]>.3: ys.append(w.location.y)
    used={}; cx=(min(w.location.x for w in W)+max(w.location.x for w in W))/2 if W else 0
    for i,w in enumerate(W): w.name='tmp_w%d'%i
    for w in W:
        a=min(range(len(ys)),key=lambda i:abs(ys[i]-w.location.y))
        # front axle 'f', rearmost 'r', the ones between 3, 4 ...
        k='f' if a==0 else 'r' if a==len(ys)-1 else str(a+2)
        dx=w.location.x-cx; side='' if abs(dx)<.15 else 'l' if dx>0 else 'r'; n='wheel_%s%s'%(k,side)     # no l/r: one piece for the whole axle
        used[n]=used.get(n,0)+1; w.name=n if used[n]==1 else n+str(used[n])
    bpy.context.view_layer.update(); return [body,*W]
def sheet(ids,out):
    _py("""
import sys; from PIL import Image,ImageDraw
d,out,*ids=sys.argv[1:]; n=len(ids); c=min(5,n); r=(n+c-1)//c; S=Image.new('RGB',(c*400,r*420),(40,36,32)); D=ImageDraw.Draw(S)
for i,k in enumerate(ids):
    try: S.paste(Image.open(d+k+'.webp').resize((400,400)),(i%c*400,i//c*420))
    except Exception as e: print(k,e)
    D.text((i%c*400+8,i//c*420+404),k,fill=(255,240,220))
S.save(out,quality=85)
""",SITE+'assets/thumb/',out,*ids)
def run(items):
    """items: {id: function}; pick some on the command line after --"""
    want=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    for id,fn in items.items():
        if want and id not in want: continue
        t=time.time()
        try: reset(); fn(id)
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAILED',id,e)
        print('TOOK',id,round(time.time()-t,1),flush=True)
