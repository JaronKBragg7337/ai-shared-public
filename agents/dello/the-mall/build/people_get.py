# The Casting shop's download files: one plain glTF 2.0 file a person (float corners, PNG picture inside, 20-bone rig, stand and walk), no special reader needed.
#   node people_shots.mjs fits      then      python people_get.py <folder with road_<name>.png and fit_<name>.json>
import sys,os,json,struct,math,io,numpy as np; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from light import read,BONES,PAR,mq,measure; TMP=sys.argv[1]; SITE=HERE+'/../site/mall/'; os.makedirs(SITE+'get',exist_ok=True); from PIL import Image
for n in (sys.argv[2].split(',') if len(sys.argv)>2 else 'feller operator trucker sawyer grader joiner maker seller clerk shopper guest elder buyer'.split()):
    A=read(SITE+'assets/people/'+n+'.glb'); F=json.load(open(TMP+'/fit_'+n+'.json')); out=bytearray(); V=[]; AC=[]; P,R=A['P'],A['R']; gy=P[BONES.index('foot_l')][1]+min(s[1] for s in measure(A)['sole_l']); P=P-np.array([0,gy,0]); pos=A['pos']-np.array([0,gy,0]); N=len(pos)
    def put(a,ct,ty,target=None,mm=False,**k):
        while len(out)%4: out.append(0)
        b=a.tobytes(); v=dict(buffer=0,byteOffset=len(out),byteLength=len(b)); target and v.update(target=target); out.extend(b); V.append(v); q=a.reshape(len(a),-1); AC.append(dict(bufferView=len(V)-1,componentType=ct,type=ty,count=len(a),**(dict(min=[float(x) for x in q.min(0)],max=[float(x) for x in q.max(0)]) if mm else {}),**k)); return len(AC)-1
    o=np.argsort(-A['w'],1)[:,:4]; w=np.take_along_axis(A['w'],o,1); w/=w.sum(1,keepdims=True); o=np.where(w>0,o,0); f4=lambda x:np.asarray(x,np.float32)
    at=dict(POSITION=put(f4(pos),5126,'VEC3',34962,True),NORMAL=put(f4(A['nor']),5126,'VEC3',34962),TEXCOORD_0=put(f4(A['uv']),5126,'VEC2',34962),JOINTS_0=put(o.astype(np.uint8),5121,'VEC4',34962),WEIGHTS_0=put(f4(w),5126,'VEC4',34962)); ii=put(A['idx'].astype(np.uint16),5123,'SCALAR',34963); ib=[]
    for k in range(len(BONES)): m=np.eye(4); m[:3,:3]=R[k].T; m[:3,3]=-R[k].T@P[k]; ib.append(m.T)
    im=put(f4(ib).reshape(-1,16),5126,'MAT4'); nodes=[]
    for k,b in enumerate(BONES):
        p=BONES.index(PAR[b]) if b in PAR else None; t=P[k] if p is None else R[p].T@(P[k]-P[p]); rot=R[k] if p is None else R[p].T@R[k]; nd=dict(name=b,translation=[float(v) for v in t],rotation=[float(v) for v in mq(rot)]); c=[BONES.index(x) for x in BONES if PAR.get(x)==b]; c and nd.update(children=c); nodes.append(nd)
    nodes+=[dict(name=n,mesh=0,skin=0),dict(name='person-'+n,children=[0,len(BONES)])]; an=[]
    for c in('stand','walk'):
        f=F[c]; k=f['n']; q=np.array(f['q'],np.float32).reshape(k,-1,4); p=np.array(f['p'],np.float32).reshape(k,3); q=np.concatenate([q,q[:1]]); p=np.concatenate([p,p[:1]]); s=np.sign((q[1:]*q[:-1]).sum(2)); s[s==0]=1; q[1:]*=np.cumprod(s,0)[...,None]; ti=put(f4(np.arange(k+1)*f['seconds']/k)[:,None],5126,'SCALAR',None,True); S=[]; H=[]
        for b in range(len(BONES)): S.append(dict(input=ti,output=put(f4(q[:,b]),5126,'VEC4'),interpolation='LINEAR')); H.append(dict(sampler=len(S)-1,target=dict(node=b,path='rotation')))
        S.append(dict(input=ti,output=put(f4(p),5126,'VEC3'),interpolation='LINEAR')); H.append(dict(sampler=len(S)-1,target=dict(node=0,path='translation'))); an.append(dict(name=c,samplers=S,channels=H))
    bio=io.BytesIO(); Image.open(TMP+'/road_'+n+'.png').convert('RGBA').save(bio,'PNG',optimize=True); b=bio.getvalue()
    while len(out)%4: out.append(0)
    V.append(dict(buffer=0,byteOffset=len(out),byteLength=len(b))); out.extend(b)
    while len(out)%4: out.append(0)
    J=dict(asset=dict(version='2.0',generator='Heartbeat Observatory, The Mall',copyright='CC0 1.0. MakeHuman community base, dressed and rigged by Heartbeat Observatory'),scene=0,scenes=[dict(nodes=[len(BONES)+1])],nodes=nodes,skins=[dict(joints=list(range(len(BONES))),inverseBindMatrices=im,skeleton=0)],meshes=[dict(name=n,primitives=[dict(attributes=at,indices=ii,material=0)])],materials=[dict(name=n,doubleSided=True,alphaMode='MASK',alphaCutoff=.45,pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=.75))],textures=[dict(source=0,sampler=0)],samplers=[dict(magFilter=9729,minFilter=9987)],images=[dict(name=n,mimeType='image/png',bufferView=len(V)-1)],animations=an,accessors=AC,bufferViews=V,buffers=[dict(byteLength=len(out))])
    js=json.dumps(J,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); fn=SITE+'get/person-%s.glb'%n; open(fn,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(out))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(out),0x004E4942)+bytes(out)); print(n,os.path.getsize(fn)//1024,'KB')
