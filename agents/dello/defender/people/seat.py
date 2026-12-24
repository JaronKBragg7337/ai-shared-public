# do hips touch the seat, feet the floor?   python seat.py clip ids
import sys,json,subprocess,numpy as np
clip,ids=sys.argv[1],sys.argv[2].split(','); seat=float(sys.argv[3]) if len(sys.argv)>3 else .45
json.dump([dict(id=i,q=dict(c=clip,seat=seat),run=20) for i in ids],open('out/_s.json','w')); subprocess.run(['node','posedump.mjs','out/_s.bin','@out/_s.json'],check=True,stdout=subprocess.DEVNULL)
J=json.load(open('out/_s.bin.json')); raw=open('out/_s.bin','rb').read()
for h in J:
    P=np.frombuffer(raw,'f4',h['n']*3,h['p']).reshape(-1,3); b=h['bones']; pe=np.array(b['pelvis']); kn=np.array(b['calf_l'])
    m=(np.abs(P[:,0])<.19)&(P[:,2]>pe[2]-.17)&(P[:,2]<pe[2]+.12); lo=P[m][:,1]; ft=P[(P[:,2]>kn[2]-.12)&(P[:,1]<.2)]
    print('%-10s hips low %.3f (seat %.2f) at z %.2f  back %.2f  feet low %.3f  knee %.2f  head top %.2f'%(h['id'],np.percentile(lo,.3),seat,P[m][lo.argmin(),2],P[m][:,2].min(),ft[:,1].min(),kn[1],P[:,1].max()))
