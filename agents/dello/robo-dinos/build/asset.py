# One clean file per robot: shape, joints, moves, paint and all, no background. python asset.py rex [level]
import sys, json, struct, io, os, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
H='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/'; O=H+'out/'; T=O+'tex/'; who=sys.argv[1]; lv=sys.argv[2] if len(sys.argv)>2 else '2'; info=json.load(open(O+who+'_info.json')); d=open(O+who+'_raw.glb','rb').read()
n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); b=d[20+n+8:]
drop={p for p,q in info['pieces'].items() if q['group'] in info['extras'] and q['group'] not in info['with']}; dead={i for i,x in enumerate(j['nodes']) if x.get('name') in drop}; print('left off:',sorted({info['pieces'][p]['group'] for p in drop}))
for x in j['nodes']:
    if 'children' in x: x['children']=[c for c in x['children'] if c not in dead]; x['children'] or x.pop('children')
for i in dead: j['nodes'][i].pop('mesh',None)
for sc in j['scenes']: sc['nodes']=[c for c in sc['nodes'] if c not in dead]
use={x['mesh'] for x in j['nodes'] if 'mesh' in x}; acc=[]
def A(i):
    if i not in acc: acc.append(i)
    return acc.index(i)
mm=sorted(use); j['meshes']=[j['meshes'][i] for i in mm]
for x in j['nodes']:
    if 'mesh' in x: x['mesh']=mm.index(x['mesh'])
for m in j['meshes']:
    for p in m['primitives']: p['attributes']={k:A(v) for k,v in p['attributes'].items()}; p['indices']=A(p['indices'])
for s in j.get('skins',[]): s['inverseBindMatrices']=A(s['inverseBindMatrices'])
for a in j.get('animations',[]):
    for s in a['samplers']: s['input']=A(s['input']); s['output']=A(s['output'])
out=bytearray(); bv=[]
def put(x): 
    while len(out)%4: out.append(0)
    o=len(out); out.extend(x); bv.append(dict(buffer=0,byteOffset=o,byteLength=len(x))); return len(bv)-1
NA=[]; CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; role={}
for m in j['meshes']:
    for p in m['primitives']:
        for k,v in p['attributes'].items(): role[v]=k
def slim(i,a,raw):
    '''colours, bone numbers and bone weights fit in one byte each. plain glTF, nothing special needed to read it'''
    k=role.get(i,''); t=CT[a['componentType']]
    if k=='COLOR_0' and t!=np.uint8: x=np.frombuffer(raw,t).reshape(a['count'],-1).astype(np.float64)/(1. if t==np.float32 else np.iinfo(t).max); a.update(componentType=5121,normalized=True); a.pop('min',None); a.pop('max',None); return (np.clip(x,0,1)*255+.5).astype(np.uint8).tobytes()
    if k=='JOINTS_0' and t==np.uint16: x=np.frombuffer(raw,t); 
    else: x=None
    if x is not None and x.max()<256: a.update(componentType=5121); return x.astype(np.uint8).tobytes()
    if k=='WEIGHTS_0' and t==np.float32: x=np.frombuffer(raw,t).reshape(-1,4); q=np.floor(x*255+.5).astype(int); q[np.arange(len(q)),q.argmax(1)]+=255-q.sum(1); a.update(componentType=5121,normalized=True); return q.astype(np.uint8).tobytes()
    return raw
for n_,i in enumerate(acc): 
    a=dict(j['accessors'][i]); v=j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0); assert 'byteStride' not in v; q=put(slim(n_,a,b[o:o+v['byteLength']])); [bv[q].update({k:v[k]}) for k in('target',) if k in v]; a['bufferView']=q; NA.append(a)
j['accessors']=NA; imgs=[]; tex=[]
def img(im,q=90):
    f=io.BytesIO(); im.convert('RGB').save(f,'JPEG',quality=q); k=put(f.getvalue()); imgs.append(dict(bufferView=k,mimeType='image/jpeg')); tex.append(dict(source=len(imgs)-1,sampler=0)); return len(tex)-1
def png(im): f=io.BytesIO(); im.save(f,'PNG',optimize=True); k=put(f.getvalue()); imgs.append(dict(bufferView=k,mimeType='image/png')); tex.append(dict(source=len(imgs)-1,sampler=0)); return len(tex)-1
S=lambda im,s: im.resize((s,s),Image.LANCZOS); D=H+'site/lab/robo-dino-look/assets/dinos/'; TX={}
def tile(k): 
    if k not in TX: TX[k]=[img(Image.open(T+k+x+'.jpg')) for x in('_a','_o','_n')]
    return TX[k]
def mat(name,c=(1,1,1),r=1,m=0,t=None,k=1,**e):
    o=dict(name=name,pbrMetallicRoughness=dict(baseColorFactor=[*c,1],roughnessFactor=r,metallicFactor=m)); 
    if t: a,q,n_=tile(t); o['pbrMetallicRoughness'].update(baseColorTexture=dict(index=a),metallicRoughnessTexture=dict(index=q)); o['normalTexture']=dict(index=n_,scale=k)
    o.update(e); return o
def make(n):
    if n=='skin':
        a=img(S(Image.open(D+'%s_a%s.webp'%(who,lv)),4096),88); q=img(S(Image.open(D+'%s_o%s.webp'%(who,lv)),2048),88); k=img(S(Image.open(D+'%s_n.webp'%who),4096),90); return dict(name='armour',pbrMetallicRoughness=dict(baseColorTexture=dict(index=a),metallicRoughnessTexture=dict(index=q),roughnessFactor=1,metallicFactor=1),normalTexture=dict(index=k),occlusionTexture=dict(index=q))
    return {'steel':lambda:mat(n,(.46,.46,.47),.62,1,'metal',.7),'dark':lambda:mat(n,(.23,.23,.25),.78,1,'metal',.7),'chrome':lambda:mat(n,(.86,.86,.88),.20,1,'metal',.2),'rubber':lambda:mat(n,(.035,.035,.037),.8,0,'metal',.6),'inner':lambda:mat(n,(.78,.80,.74),.72,0,'inner',.8),'brass':lambda:mat(n,(.78,.54,.22),.5,1,'metal',.6),'paint':lambda:mat(n,(1,1,1),.66,0,'inner',.5),'cloth':lambda:mat(n,(1,1,1),1,0,'cloth',doubleSided=True),'wood':lambda:mat(n,(1,1,1),1,0,'wood',.8),
     'glow':lambda:mat(n,(.02,.005,0),.5,0,emissiveFactor=[1,.36,.05],extensions={'KHR_materials_emissive_strength':dict(emissiveStrength=7)}),'glow2':lambda:mat(n,(.02,.02,.02),.5,0,emissiveFactor=[.8,.93,1],extensions={'KHR_materials_emissive_strength':dict(emissiveStrength=4.5)}),'glass':lambda:mat(n,(.02,.03,.04),.06,0),'screen':lambda:mat(n,(0,0,0),.25,0,emissiveFactor=[1,1,1],emissiveTexture=dict(index=img(Image.open(T+'screens.jpg')))),
     'decal':lambda:dict(name=n,pbrMetallicRoughness=dict(baseColorTexture=dict(index=png(Image.open(T+'decals.png'))),roughnessFactor=.6,metallicFactor=0),alphaMode='BLEND')}[n]()
used=[]; 
for m in j['meshes']:
    for p in m['primitives']:
        nm=j['materials'][p['material']]['name'].split('.')[0]
        if nm not in used: used.append(nm)
        p['material']=used.index(nm)
j['materials']=[make(n) for n in used]; j['images']=imgs; j['textures']=tex; j['samplers']=[dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=10497)]; j['bufferViews']=bv
if any('extensions' in m for m in j['materials']): j['extensionsUsed']=sorted(set(j.get('extensionsUsed',[]))|{'KHR_materials_emissive_strength'})
j['asset']['copyright']='CC0. Made by Heartbeat Observatory, Fort Wayne, Indiana. heartbeatobservatory.com'; j['asset']['extras']=dict(moves={k:v['speed'] for k,v in info['clips'].items()})
while len(out)%4: out.append(0)
j['buffers']=[dict(byteLength=len(out))]; J=json.dumps(j,separators=(',',':')).encode(); J+=b' '*(-len(J)%4); f=D+who+'.glb'; open(f,'wb').write(struct.pack('<4sII',b'glTF',2,12+8+len(J)+8+len(out))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(out),b'BIN\0')+out); print('one file',who,round(os.path.getsize(f)/1e6,1),'MB',len(j['animations']),'moves',len(j['meshes']),'pieces')
