# pictures of raw .glb files, unbaked: blender -b --python look.py -- out.jpg [-v x,y,z] a.glb b.glb ...
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *
a=sys.argv[sys.argv.index('--')+1:]; out=a.pop(0); v=(-.9,-1.5,.75)
if a[0]=='-v': a.pop(0); v=tuple(map(float,a.pop(0).split(',')))
looks([(os.path.basename(f)[:-4],lambda f=f:load(f)) for f in a],out,v)
