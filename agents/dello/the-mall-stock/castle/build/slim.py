# slim.py [ids...]: makes finished shelf files lighter without touching how they look. The roughness/metal picture carries a third
# channel nothing reads (set flat), and the empty space between pieces is filled softly instead of black. Marked, so it runs once per file.
import sys,os,io,json,struct,glob
import numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); S=H+'/../site/mall/assets/shelf/'
def fill(a,m):
    A=[(a*m,m)]
    while min(A[-1][1].shape[:2])>2 and not A[-1][1].shape[0]%2: x,w=A[-1]; f=lambda t:(t[::2,::2]+t[1::2,::2]+t[::2,1::2]+t[1::2,1::2])/4; A.append((f(x),f(w)))
    x,w=A[-1]; g=x.sum((0,1))/max(1e-6,w.sum()); o=np.where(w>1e-4,x/np.maximum(w,1e-4),g)
    for x,w in A[-2::-1]: u=np.repeat(np.repeat(o,2,0),2,1); u=(u+np.roll(u,1,0)+np.roll(u,1,1)+np.roll(np.roll(u,1,0),1,1))/4; o=np.where(w>1e-4,x/np.maximum(w,1e-4),u); 
    return o
tot=[0,0]
for f in sorted(glob.glob(S+'*.glb')):
    id=os.path.basename(f)[:-4]
    if len(sys.argv)>1 and id not in sys.argv[1:]: continue
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[20+n+8:]
    if j['asset'].get('extras',{}).get('slim')==2 or (len(b)<80000 and j['asset'].get('extras',{}).get('slim')): continue
    mr={j['textures'][m['pbrMetallicRoughness']['metallicRoughnessTexture']['index']] ['extensions']['EXT_texture_webp']['source'] if 'extensions' in j['textures'][m['pbrMetallicRoughness']['metallicRoughnessTexture']['index']] else j['textures'][m['pbrMetallicRoughness']['metallicRoughnessTexture']['index']]['source'] for m in j['materials'] if 'metallicRoughnessTexture' in m.get('pbrMetallicRoughness',{})}
    if any('occlusionTexture' in m for m in j['materials']): print('occlusion used, left alone',id); continue
    part=[bytearray(B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]) for v in j['bufferViews']]; mask=None
    for k in mr: a=np.asarray(Image.open(io.BytesIO(bytes(part[j['images'][k]['bufferView']]))).convert('RGB')).astype(float); mask=(a[...,1]>7)[...,None].astype(float)
    if mask is None: continue
    for k,i in enumerate(j['images']):
        im=Image.open(io.BytesIO(bytes(part[i['bufferView']]))); 
        if im.mode!='RGB' or im.size!=mask.shape[1::-1]: continue
        a=np.asarray(im).astype(float)
        if a.mean()<3: continue
        if k in mr: a[...,0]=255
        a=fill(a,mask) if j['asset'].get('extras',{}).get('slim')!=1 else a; o=io.BytesIO(); I=Image.fromarray(np.clip(a+.5,0,255).astype(np.uint8)); I=I.resize((I.size[0]//2,)*2,Image.BOX) if k in mr and len(b)>80000 and I.size[0]>=320 else I; I.save(o,'WEBP',quality=80 if k in mr else 83,method=6); d=o.getvalue()
        if len(d)<len(part[i['bufferView']]): part[i['bufferView']]=bytearray(d)
    out=bytearray()
    for v,p in zip(j['bufferViews'],part): out+=b'\0'*(-len(out)%4); v['byteOffset']=len(out); v['byteLength']=len(p); out+=p
    out+=b'\0'*(-len(out)%4); j['buffers'][0]['byteLength']=len(out); j['asset'].setdefault('extras',{})['slim']=2; js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
    g=struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(out))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(out),0x004E4942)+bytes(out); open(f,'wb').write(g); tot[0]+=len(b); tot[1]+=len(g)
    mf=H+'/meta/%s.json'%id
    if os.path.exists(mf):
        q=json.load(open(mf)); 
        for key in ('shelf_kb',): 
            if key in q: q[key]=round(len(g)/1024)
        json.dump(q,open(mf,'w'))
    if len(b)>90000: print(id,len(b)//1024,'->',len(g)//1024)
print('total KB',tot[0]//1024,'->',tot[1]//1024)
