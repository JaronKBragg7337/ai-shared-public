from f_common import *
import glob
for f in sorted(glob.glob(SRC+'pw_*.glb')):
    n=os.path.basename(f)[:-4]
    if '--' in sys.argv and sys.argv[sys.argv.index('--')+1:] and n not in sys.argv: continue
    reset(); o=load(f); raw(o,n,samples=12,res=480,view=(-.9,1.5,.6) if 0 else (-.9,-1.5,.6))
