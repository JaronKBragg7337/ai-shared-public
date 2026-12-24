# all motions on one body, drawn without a browser:  python poses.py out.png id clips [frac,frac] [yaw,yaw]
import sys,json,subprocess,numpy as np; from prev import posed,HERE
out,ids,clips=sys.argv[1:4]; fr=[float(x) for x in(sys.argv[4] if len(sys.argv)>4 else '0.3').split(',')]; ya=[float(x) for x in(sys.argv[5] if len(sys.argv)>5 else '0.5').split(',')]; J,Vw=[],[]
for i in ids.split(','):
    for c in clips.split(','):
        for f in fr:
            for y in ya:
                s=c.startswith(('sit','rise','type_s')); J.append(dict(id=i,q=dict(c=c,ph=f),run=20)); bx=[(-3,-.02,-3,3,0,3)]
                if s: bx+=[(-.23,0,-.23,.23,.45,.20)]
                if c.startswith('sit_table'): bx+=[(-.6,.71,.24,.6,.75,.95)]
                if c=='type_steno': bx+=[(-.13,.68,.34,.13,.735,.52)]
                Vw.append((y,.12,3.3 if s else 4.0,(0,.72 if s else .92,.1),bx))
json.dump(J,open(HERE+'out/_p.json','w')); print(subprocess.run(['node','posedump.mjs','out/_p.bin','@out/_p.json'],capture_output=True,text=True,cwd=HERE)); posed(HERE+'out/_p.bin',Vw,out,8,300,400)
