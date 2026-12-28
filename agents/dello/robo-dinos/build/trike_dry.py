# builds the whole robot in plain Python (no Blender, no graphics card): finds mistakes, counts triangles, checks the paint sheet, and draws rough pictures.
# python trike_dry.py [clip:time:view,...] [hide=a,b] [with=a,b] [size=WxH] [det=1|.5]
import sys, types, time; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build'); import numpy as np
from matplotlib.tri import Triangulation
class Vec(tuple):
    def __new__(c,p): return tuple.__new__(c,p)
    x=property(lambda s:s[0]); y=property(lambda s:s[1])
def cdt(pts,ed,_,__,eps):
    P=np.array([(p[0],p[1]) for p in pts]); key={}; ov=[]; idx=[]
    for i,p in enumerate(P):
        k=(round(p[0],6),round(p[1],6))
        if k in key: ov[key[k]].append(i)
        else: key[k]=len(ov); ov.append([i]); idx.append(i)
    Q=P[idx]; T=Triangulation(Q[:,0],Q[:,1]).triangles; return [Vec(q) for q in Q],[],[tuple(int(i) for i in t) for t in T],ov,[],[]
m=types.ModuleType('mathutils'); m.Vector=Vec; m.Matrix=object; g_=types.ModuleType('mathutils.geometry'); g_.delaunay_2d_cdt=cdt; sys.modules.update({'bpy':types.ModuleType('bpy'),'mathutils':m,'mathutils.geometry':g_})
import json, math, kit; kit.CELLS.update(json.load(open('C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/tex/cells.json')))
arg=sys.argv[1:]; opt=dict(a.split('=') for a in arg if '=' in a); shots=[a for a in arg if '=' not in a]; kit.DET=float(opt.get('det','1')); t0=time.time()
import trike_all, rig as RG; from trike_all import *
_,_,_,MV,INFO=trike_all.make(); kit.mirror_pist(); pk=pack(4096); ex=INFO['extras']; cnt={}
for g in (FL,mirror(FL),FC): cnt['frame']=cnt.get('frame',0)+sum(len(f[0])-2 for f in g.f)
for g,b,gr,mir in PIECES: cnt[gr]=cnt.get(gr,0)+(2 if mir else 1)*sum(len(f[0])-2 for f in g.f)
ar=sum(i['w']*i['h'] for i in ISL); print('px per metre',round(pk[0]),'islands',len(ISL),'area',round(ar,1),'| frame',cnt['frame'],'armour',sum(v for k,v in cnt.items() if k!='frame' and k not in ex),'total',sum(v for k,v in cnt.items() if k not in ex),'| extras',{k:v for k,v in cnt.items() if k in ex},'|',{k:v for k,v in cnt.items() if k not in ex},round(time.time()-t0,1),'s')
if 'parts' in opt: print({g.name:sum(len(f[0])-2 for f in g.f) for g,b,gr,m in PIECES if gr in opt['parts'].split(',')})
bad=[g.name for g in [FL,FC]+[p[0] for p in PIECES] if any(not np.isfinite(v).all() for v in g.v)]; print('bad numbers in',bad) if bad else None
bones={b for g in [FL,mirror(FL),FC] for w in g.w for b,_ in w}|{x[0].bone for x in PIECES}; know=set(J)|{x[0] for x in kit.PIST}|{x[3] for x in kit.PIST}; print('unknown bones',bones-know) if bones-know else None
if shots:
    from PIL import Image, ImageDraw
    exec([l for l in open(sys.path[0]+'/trike_t.py') if l.startswith('V={')][0]); R=RG.Rig(J,kit.PIST); M=MV(R) if MV else None; W_,H_=[int(x) for x in opt.get('size','1100x640').split('x')]; ON=opt.get('with',','.join(INFO['with'])).split(','); HIDE=[e for e in ex if e not in ON]+opt.get('hide','').split(',')
    COL=np.array([(198,120,50),(150,150,155),(58,58,62),(225,225,230),(28,28,30),(170,175,160),(200,150,70),(190,190,185),(255,190,70),(230,245,255),(10,10,14),(240,240,230),(200,190,170),(170,110,60),(60,120,140)],float)/255
    GS=[(g,True) for g in (FL,mirror(FL),FC) if 'frame' not in HIDE]+[(h,False) for g,b,gr,mir in PIECES if gr not in HIDE and not('armour' in HIDE and gr not in ex) for h in ([g,mirror(g)] if mir else [g])]
    for a in shots[0].split(','):
        c,t,v=a.split(':'); W=M[c][0](float(t)) if M else {n:(np.eye(3),R.P[n]) for n in R.P}; po=dict(R.P)
        for x in kit.PIST: po[x[0]]=x[2]; po[x[3]]=x[5]
        cam,to,lens=V[v]; cam=np.array(cam,float); f=nrm(np.array(to,float)-cam); r=nrm(np.cross(f,(0,0,1))); u=np.cross(r,f); k=lens/36*W_; polys=[]
        for g,sk in GS:
            X=np.concatenate(g.v); 
            if sk:
                Y=np.zeros_like(X); by={}
                for i,w in enumerate(g.w):
                    for b,q in w: by.setdefault(b,([],[])); by[b][0].append(i); by[b][1].append(q)
                for b,(i,q) in by.items(): Rb,tb=W[b]; Y[i]+=((X[i]-po[b])@Rb.T+tb)*np.array(q)[:,None]
            else: Rb,tb=W[g.bone]; Y=(X-po[g.bone])@Rb.T+tb
            D=Y-cam; z=D@f; sx=W_/2+D@r/np.maximum(z,.05)*k; sy=H_/2-D@u/np.maximum(z,.05)*k
            for q in g.f:
                i=list(q[0]); 
                if z[i].min()<.1: continue
                A2=sum(sx[i[j-1]]*sy[i[j]]-sx[i[j]]*sy[i[j-1]] for j in range(len(i)))
                if A2>=0: continue   # faces turned away
                p0,p1,p2=Y[i[0]],Y[i[1]],Y[i[-1]]; n=np.cross(p1-p0,p2-p0); n=n/(np.linalg.norm(n)+1e-12); l=.30+.55*max(0,float(n@(.45,-.55,.70)))+.20*max(0,float(n@(-.7,-.3,.3))); cc=np.clip(COL[q[1]]*np.array(q[3])**.45*l*(1.5 if q[1] in(8,9) else 1),0,1)*255; polys.append((float(z[i].mean()),[(sx[j],sy[j]) for j in i],tuple(int(e) for e in cc)))
        polys.sort(key=lambda p:-p[0]); im=Image.new('RGB',(W_,H_),(120,124,130)); d=ImageDraw.Draw(im)
        
        for k_ in range(-6,7):   # a grid on the ground, 1 m squares
            for a_,b_ in(((k_,-6,0),(k_,6,0)),((-6,k_,0),(6,k_,0))):
                a_,b_=np.array(a_,float)-cam,np.array(b_,float)-cam; za,zb=a_@f,b_@f
                if za<.3 or zb<.3: continue
                d.line([(W_/2+a_@r/za*k,H_/2-a_@u/za*k),(W_/2+b_@r/zb*k,H_/2-b_@u/zb*k)],fill=(100,104,110))
        for p in polys: d.polygon(p[1],fill=p[2])
        im.save('C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/d_%s_%s_%s.jpg'%(c,t,v),quality=88); print('drew',c,t,v,len(polys),round(time.time()-t0,1),'s')
