# joins a floor made by mall_level.py into the mall: its walls, shelves, signs and light points go into mall.json and probes.bin, its shapes and light pictures into assets/core.
#   python build/addfloor.py 3        (safe to run again: it first takes out what it put in before)
# The slots of the floors below keep their numbers, so nothing on a shelf moves.
import json,os,shutil,struct,sys,numpy as np
n=int(sys.argv[1]); H=os.path.dirname(os.path.abspath(__file__)); C=H+'/../site/mall/assets/core/'; W=os.environ.get('LEVEL_DIR',H+'/../../the-mall-l3/building/'); base=H+'/floors/'; os.makedirs(base,exist_ok=True)
# the mall as it was before this floor, kept once
for f in('mall.json','probes.bin'):
    if not os.path.exists(base+'before%d_%s'%(n,f)): shutil.copy2(C+f,base+'before%d_%s'%(n,f))
m=json.load(open(base+'before%d_mall.json'%n,encoding='utf8')); L=json.load(open(W+'level%d.json'%n)); UP=5.5
if n==3 and not any(q.get('tag')=='street' and q['x']==19.7 for q in m['slots']): m['slots'].append({'s':'hall','x':19.7,'y':48.75,'z':-.055,'h':90.0,'w':2.3,'d':5.75,'t':2.6,'tag':'street','on':'floor'})      # one more parking place on Main Street, for the van from Canal Street
if n==3:      # the full-size robots (12/28): Rex in the parking lot, Trike on Main Street, the Flyer over the fountain. Which one stands where: takel3.py
    for tag,x,y,z,h in(('lot',36.6,-51.4,-.05,216.),('lot',9.5,53.9,-.05,90.),('sky',0.,-.6,11.7,180.)): m['slots'].append({'s':'hall','x':x,'y':y,'z':z,'h':h,'w':3.2,'d':13.5,'t':6.5,'tag':tag,'on':'hang' if tag=='sky' else 'floor'})
if n==3: L['spots']['rex']=[41.6,-58.3,-.05,126.]
assert m.get('levels',2)==n-1,'floor %d goes on top of floor %d'%(n,n-1)
for k in('slots','seats','posts','signs','zones','esc','edges','solid'): m[k]=m[k]+L[k]
m['spots'].update(L['spots']); m['levels']=n; m.setdefault('open_',{})[str(n)]=L['hole']; m.setdefault('windows',{})[str(n)]=L['holes']
json.dump(m,open(C+'mall.json','w',encoding='utf8'),separators=(',',':'),ensure_ascii=False)
def rd(f):
    b=open(f,'rb').read(); a,s=struct.unpack('<II',b[:8]); return s,np.frombuffer(b,np.float32,a*3,8).reshape(-1,3),np.frombuffer(b,np.uint8,a*18,8+a*12).reshape(-1,18)
if os.path.exists(W+'probes%d.bin'%n):
    s0,p0,v0=rd(base+'before%d_probes.bin'%n); s1,p1,v1=rd(W+'probes%d.bin'%n); old=len(m['slots'])-s1
    # a few places were added by hand later and never got a light point of their own: give them the one the page would mix for them
    G={(round(a[0]/2.2),round(a[1]/2.2),int((a[2]+1.5)//5.5) if a[2]>4 else 0):i for i,a in enumerate(p0) if i>=s0}; hp,hv=[],[]
    for q in m['slots'][s0:old]:
        gx,gy=q['x']/2.2,q['y']/2.2; ix,iy=int(np.floor(gx)),int(np.floor(gy)); lv=int((q['z']+1.5)//5.5) if q['z']>4 and q['tag']!='sky' else 0; L=[(G.get((ix+a,iy+b,lv)),(gx-ix if a else 1-gx+ix)*(gy-iy if b else 1-gy+iy)+.02) for a in(0,1) for b in(0,1)]; L=[(i,w) for i,w in L if i is not None]; t=sum(w for _,w in L); assert L,q
        hp.append((q['x'],q['y'],q['z'])); hv.append(np.sqrt(sum((v0[i]/255.)**2*w for i,w in L)/t)*255)
    if hp: p0=np.concatenate([p0[:s0],np.array(hp,np.float32),p0[s0:]]); v0=np.concatenate([v0[:s0],np.array(hv).round().astype(np.uint8),v0[s0:]]); s0=old
    P=np.concatenate([p0[:s0],p1[:s1],p0[s0:],p1[s1:]]); V=np.concatenate([v0[:s0],v1[:s1],v0[s0:],v1[s1:]]); open(C+'probes.bin','wb').write(struct.pack('<II',len(P),s0+s1)+P.astype(np.float32).tobytes()+V.tobytes()); print('light points',len(P),'shelves',s0+s1)
for k in('h','x','l'):
    for e in('.glb','_sky.webp','_sun.webp','_lamp.webp'):
        f=W+'%s%d%s'%(k,n,e)
        if os.path.exists(f): shutil.copy2(f,C+os.path.basename(f))
print('floor',n,'joined:',{k:len(json.load(open(W+"level%d.json"%n))[k]) for k in('slots','seats','signs','zones','esc','solid')})
