# Opens finished shelf copies again, exactly as the mall will get them, and takes pictures. blender -b --python r_check.py -- id id
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from r_lib import *
from shelf import load
fs=[]
for id in sys.argv[sys.argv.index('--')+1:]:
    reset(); gpu(); obs=load(SITE+'assets/shelf/%s.glb'%id); print('NOTE',id,T3(obs),sorted(o.name for o in obs),[tuple(round(v,3) for v in o.matrix_world.translation) for o in obs][:8])
    f=TMP+'/ck_%s.webp'%id; shot(f,obs,(-.8,-1.5,.38),1.5,res=760,samples=40,dark=.2); fs.append(f)
montage(fs,TMP+'/st.jpg',2)
