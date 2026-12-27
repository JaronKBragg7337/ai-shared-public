import struct,numpy as np,cv2,json,urllib.request,re,gzip,collections
W,H=4096,2048
b=open('plates/x/ContinentalPolygons/Global_PresentDay_ContPolygons_2019_v1.dbf','rb').read(); n,h,r=struct.unpack('<IHH',b[4:12])
rec=[(int(b[h+k*r+1:h+k*r+10]),float(b[h+k*r+10:h+k*r+34]),b[h+k*r+58:h+k*r+138].decode('latin1').strip()) for k in range(n)]
s=open('plates/x/ContinentalPolygons/Global_PresentDay_ContPolygons_2019_v1.shp','rb').read(); p=100; G=[]
while p<len(s):
    _,L=struct.unpack('>II',s[p:p+8]); q=p+8; t,=struct.unpack('<i',s[q:q+4]); np_,nt=struct.unpack('<ii',s[q+36:q+44]); parts=list(struct.unpack(f'<{np_}i',s[q+44:q+44+4*np_]))+[nt]; pts=np.frombuffer(s[q+44+4*np_:q+44+4*np_+16*nt],'<f8').reshape(-1,2); G.append([pts[parts[i]:parts[i+1]] for i in range(np_)]); p+=8+L*2
print(len(G),n)
area=collections.Counter(); w=np.cos(np.radians(90-(np.arange(H)+.5)/H*180))
T=list(range(0,201,10)); R={}; import os,pickle
pids=sorted({r[0] for r in rec})
if os.path.exists('plates/poles.pkl'): R=pickle.load(open('plates/poles.pkl','rb'))
else:
    for a in range(0,len(pids),40):
        u=f"https://gws.gplates.org/rotation/get_euler_pole_and_angle?times={','.join(map(str,T))}&pids={','.join(map(str,pids[a:a+40]))}&model=MULLER2019"; d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'pyramid-map/1.0'}),timeout=60))
        for t,o in d.items():
            for pid,v in o.items(): R[(int(pid),int(float(t)))]=v
    pickle.dump(R,open('plates/poles.pkl','wb'))
def quat(v):
    lo,la,an=[np.radians(x) for x in v]; c=np.cos(la); ax=np.array([c*np.cos(lo),np.sin(la),-c*np.sin(lo)]); return np.array([*(ax*np.sin(an/2)),np.cos(an/2)])  # same axes as geo.js: x, up, -z
Q={p:np.array([quat(R[(p,t)]) for t in T]) for p in pids}
for p in Q:
    for k in range(1,len(T)):
        if Q[p][k]@Q[p][k-1]<0: Q[p][k]*=-1
def rot(q,v): x=q[:3]; w=q[3]; return v+2*np.cross(x,np.cross(x,v)+w*v)
def mid(i): 
    g=np.concatenate(G[i]); la=np.radians(g[:,1]); lo=np.radians(g[:,0]); m=np.c_[np.cos(la)*np.cos(lo),np.sin(la),-np.cos(la)*np.sin(lo)].mean(0); return m/np.linalg.norm(m)
order=sorted(range(n),key=lambda i:-sum(abs(cv2.contourArea(g.astype(np.float32))) for g in G[i])); grp=[]; of={}
for i in order:  # pieces that move together (within 60 km the whole way) share one motion
    pid,age,nm=rec[i]; age=999 if age>200 else int(age); m=mid(i); hit=None
    for k,(p2,a2) in enumerate(grp):
        if abs(a2-age)>(8 if age<200 else 0): continue
        if max(np.arccos(np.clip(rot(Q[pid][j],m)@rot(Q[p2][j],m),-1,1)) for j in range(len(T)) if T[j]<=age)*6371<60: hit=k; break
    if hit is None: grp.append((pid,age)); hit=len(grp)-1
    of[i]=hit+1
print('motions',len(grp)); assert len(grp)<255
ids=np.zeros((H,W),np.uint8)
def draw(m,g,v):
    lo=np.degrees(np.unwrap(np.radians(g[:,0]))); la=g[:,1]
    if abs(lo[-1]-lo[0])>300: s_=-90 if la.mean()<0 else 90; lo=np.r_[lo,lo[-1],lo[0]]; la=np.r_[la,s_,s_]
    for k in (-360,0,360): cv2.fillPoly(m,[np.round(np.c_[(lo+k+180)/360*W,(90-la)/180*H]*16).astype(np.int32)],int(v),shift=4)
for i in order:
    for g in G[i]: draw(ids,g,of[i])
out=[[p,a,[round(float(x),5) for x in Q[p].ravel()]] for p,a in grp]; key={(p,a):k+1 for k,(p,a) in enumerate(grp)}; pickle.dump((grp,Q,T),open('plates/grp.pkl','wb'))
w=np.cos(np.radians(90-(np.arange(H)+.5)/H*180)); print('share of Earth',1-((ids==0).sum(1)@w)/w.sum()/W, 'used',len(np.unique(ids))-1)
v=rot(Q[701][10],np.array([np.cos(np.radians(29.979))*np.cos(np.radians(31.134)),np.sin(np.radians(29.979)),-np.cos(np.radians(29.979))*np.sin(np.radians(31.134))])); print('Giza 100 Ma',np.degrees(np.arctan2(-v[2],v[0])),np.degrees(np.arcsin(v[1])))
cv2.imwrite('plates/ids.png',ids,[cv2.IMWRITE_PNG_COMPRESSION,9]); json.dump({'T':T,'g':out},open('plates/move.json','w'),separators=(',',':'))
json.dump({'groups':[[k[0],k[1],v] for k,v in key.items()]},open('plates/key.json','w'))
rng=np.random.default_rng(4); pal=rng.integers(60,255,(256,3)).astype(np.uint8); pal[0]=(60,30,10); cv2.imwrite('plates/show.png',cv2.resize(pal[ids],(1600,800),interpolation=cv2.INTER_NEAREST))
print([ (rec[i][2],rec[i][0],rec[i][1]) for i in order[:12]])
