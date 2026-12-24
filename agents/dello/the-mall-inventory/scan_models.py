"""Read-only: list every 3D model file under the roots, hash it, read glb/gltf JSON header. Output: scratch json."""
import os,sys,json,struct,hashlib
OUT=sys.argv[1]
ROOTS=[r'C:\Users\lilli\Projects',r'C:\Users\lilli\AI-Shared\projects',r'C:\Users\lilli\AI-Shared\agents']
EXT={'.glb','.gltf','.fbx','.obj','.blend','.splat','.ply','.usdz','.usda','.usdc','.usd','.vrm','.stl','.3mf','.dae','.uasset','.umap','.ksplat','.spz','.sog','.glb.gz'}
SKIP={'node_modules','.git','.venv','venv','__pycache__','.next','dist-cache','.cache','Intermediate','DerivedDataCache','Binaries'}
def glb(p):
    with open(p,'rb') as f:
        h=f.read(12)
        if h[:4]!=b'glTF': return None
        n,t=struct.unpack('<II',f.read(8))
        return json.loads(f.read(n))
def info(j):
    acc=j.get('accessors',[]); tot=0; meshes=[]
    for m in j.get('meshes',[]):
        t=0
        for p in m.get('primitives',[]):
            mode=p.get('mode',4)
            c=acc[p['indices']]['count'] if 'indices' in p else (acc[p['attributes']['POSITION']]['count'] if 'POSITION' in p.get('attributes',{}) else 0)
            t+= c//3 if mode==4 else (max(c-2,0) if mode in(5,6) else 0)
        meshes.append([m.get('name',''),t]); tot+=t
    # instance-aware
    inst=0
    for n in j.get('nodes',[]):
        if 'mesh' in n: inst+=meshes[n['mesh']][1]
    return dict(tris=tot,tris_inst=inst,meshes=meshes,nodes=[n.get('name','') for n in j.get('nodes',[])],
      images=len(j.get('images',[])),textures=len(j.get('textures',[])),mats=[m.get('name','') for m in j.get('materials',[])],
      anims=[a.get('name','') for a in j.get('animations',[])],skins=len(j.get('skins',[])),gen=j.get('asset',{}),ext=j.get('extensionsUsed',[]))
res=[]
for r in ROOTS:
    for d,ds,fs in os.walk(r):
        ds[:]=[x for x in ds if x not in SKIP and not x.startswith('worlds')]
        for f in fs:
            e=os.path.splitext(f)[1].lower()
            if e in EXT:
                p=os.path.join(d,f)
                try:
                    s=os.path.getsize(p); h=hashlib.md5()
                    with open(p,'rb') as fh:
                        for b in iter(lambda:fh.read(1<<20),b''): h.update(b)
                    o=dict(path=p,ext=e,size=s,md5=h.hexdigest())
                    if e=='.glb':
                        try:o['info']=info(glb(p))
                        except Exception as x:o['err']=repr(x)
                    if e=='.gltf':
                        try:o['info']=info(json.load(open(p,encoding='utf8')))
                        except Exception as x:o['err']=repr(x)
                    res.append(o)
                except Exception as x: res.append(dict(path=p,ext=e,err=repr(x)))
json.dump(res,open(OUT,'w'))
print(len(res))
from collections import Counter
print(Counter(o['ext'] for o in res)); print('unique',len({o.get('md5') for o in res}))
