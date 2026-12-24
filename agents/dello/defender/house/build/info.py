# house.json for the page: where to stand, what stops you, seats, ranges. Also packs the round reflection pictures.
import json,os,numpy as np; from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/../'; LIVE=H+'../site/lab/the-defender-3d/a/house/'; O=H+'out/stage/'; P=json.load(open(H+'../plan.json')); W=json.load(open(H+'out/walk.json')); R=json.load(open(H+'out/range.json'))
for g in R:
    f=H+'out/e_%s.npy'%g
    if os.path.exists(f): x=np.maximum(np.load(f).astype(np.float32),0); m=8. if g!='front' else 4.; R[g]['env']=m; Image.fromarray((np.clip(x/m,0,1)**(1/3)*255+.5).astype(np.uint8)).save(O+'e_%s.webp'%g,quality=86,method=6)
    else: R[g]['env']=1
r=lambda v:round(v,4) if isinstance(v,float) else v; S=dict(P['seats']); jb=P['jury_box']; S['jury_box']=[[x,y,z,3.1416] for x,z in zip(jb['rows_x'],jb['rows_z']) for y in jb['seats_y']]; S['jury_room']=[[a,b,0,h] for a,b,h in P['jury_room']['chairs']]
pr=json.load(open(H+'out/probes.json')) if os.path.exists(H+'out/probes.json') else []
json.dump(dict(probes=pr,floor=[[r(v) for v in f] for f in W['floor']],solid=[[r(v) for v in s] for s in W['solid']],range=R,seats=S),open(O+'house.json','w'),separators=(',',':')); print('house.json',os.path.getsize(O+'house.json'),list(S)[:12]); t=0
import shutil,sys
BT=os.path.getmtime(H+'out/house.blend'); OLD=[f for f in os.listdir(O) if (f.endswith('.glb') or f.startswith('l_')) and os.path.getmtime(O+f)<BT]
if OLD: print('NOT SWAPPED, older than the shapes:',OLD)
HOLD=os.path.exists(H+'out/TRIAL')
if HOLD: print('NOT SWAPPED yet, the pictures are taken from the new files on the side; size below is the new one')
if 'swap' in sys.argv and not OLD and not HOLD:   # shapes, light and numbers belong together, so they change places together
    for f in os.listdir(O):
        if os.path.exists(LIVE+f): shutil.copy2(LIVE+f,H+'out/prev/'+f)
        shutil.copy2(O+f,LIVE+f)
O=LIVE
if HOLD: O=H+'out/stage/'; t+=sum(os.path.getsize(LIVE+f) for f in os.listdir(LIVE) if not os.path.exists(O+f))
for f in sorted(os.listdir(O)): n=os.path.getsize(O+f); t+=n; print('%-22s %5d KB'%(f,n//1024))
print('TOTAL',t//1024,'KB')
