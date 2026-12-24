# the packed files as the page sees them, any view, no browser:  python views.py out.png '[["prosecutor","stand",yaw,dist,"head"|y], ...]' cols W H
import sys,json,subprocess; from prev import posed,HERE
out,js,cols,W,H=sys.argv[1],json.loads(sys.argv[2]),*[int(x) for x in sys.argv[3:6]]; L={x['id']:x for x in json.load(open(HERE+'../site/lab/the-defender-3d/a/people/list.json'))}; J,V=[],[]
for i,c,yaw,d,y in js:
    J.append(dict(id=i,q=dict(c=c,ph=.4),run=20)); V.append((yaw,.08,d,(0,L[i]['tall']-.09 if y=='head' else y,0),[]))
json.dump(J,open(HERE+'out/_p.json','w')); r=subprocess.run(['node','posedump.mjs','out/_p.bin','@out/_p.json'],capture_output=True,text=True,cwd=HERE); r.returncode and print(r.stderr[-800:]); posed(HERE+'out/_p.bin',V,out,cols,W,H)
