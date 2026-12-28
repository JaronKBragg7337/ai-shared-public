# rough strips of a move: python trike_strip.py walk:S:8 run:S:8 ...  (clip : view : how many moments) -> out/d_strip_<clip>_<view>.jpg
import subprocess, sys; from PIL import Image; O='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/'; D=dict(stand=6,walk=1.6,run=20/24,charge=.6,kneel=2.5,roar=3,fire=2.4,hurt=1.2); LOOP=('stand','walk','run','charge')
for a in sys.argv[1:]:
    if '=' in a: continue
    c,v,n=a.split(':'); n=int(n); ts=[round(D[c]*i/(n if c in LOOP else n-1),3) for i in range(n)]; subprocess.run([sys.executable,'trike_dry.py',','.join('%s:%s:%s'%(c,t,v) for t in ts),'det=.5','size=640x400']+[x for x in sys.argv[1:] if '=' in x],stdout=subprocess.DEVNULL)
    w=Image.new('RGB',(640*(n//2),800))
    for i,t in enumerate(ts): f=O+'d_%s_%s_%s.jpg'%(c,t,v); w.paste(Image.open(f),(640*(i%(n//2)),400*(i//(n//2))))
    w=w.resize((w.width*3//4,w.height*3//4)); w.save(O+'d_strip_%s_%s.jpg'%(c,v),quality=85)
    import os; [os.remove(O+'d_%s_%s_%s.jpg'%(c,t,v)) for t in ts]
