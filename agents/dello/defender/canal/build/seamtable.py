# turns a measurement (seam.mjs, run while the table is all ones) into the SEAM table in canal.js. python seamtable.py in.json canal.js
import json,re,sys
R=json.load(open(sys.argv[1])); s=open(sys.argv[2],encoding='utf-8').read(); f=lambda v:('%.3f'%v).rstrip('0').rstrip('.').replace('0.','.',1) if v<1 else ('%.3f'%v).rstrip('0').rstrip('.')
rows=[]
for o in R:
    rows.append('['+f(o['t'])+','+','.join('['+','.join(f(min(6,h/max(m,1e-5))) for m,h in zip(o[n]['mine'],o[n]['house']))+']' for n in('walk','road','far','lawn'))+']')
a=s.index('const SEAM=['); b=s.index('];',a)+2; s=s[:a]+'const SEAM=['+','.join(rows)+'];'+s[b:]; open(sys.argv[2],'w',encoding='utf-8',newline='').write(s); print(len(rows),'rows')
