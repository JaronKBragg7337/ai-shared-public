# makes the walk-around files lighter without touching the look: the roughness/metal picture is stored at half size, the colour picture a little tighter when a file is heavy. Skips files already done.
import json,struct,glob,io,os,sys; from PIL import Image
S='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets/'; ids=sys.argv[1:]; tot=[0,0]
def limit(sz): return 60 if max(sz)<.9 else 90 if max(sz)<2.6 else 200
for f in sorted(glob.glob(S+'site/mall/assets/shelf/*.glb')):
    id=os.path.basename(f)[:-4]
    if ids and id not in ids: continue
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[20+n+8:]
    if j['asset'].get('extras',{}).get('light'): continue
    V=[bytes(B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]) for v in j['bufferViews']]; src=lambda t:(lambda q:q.get('source',q.get('extensions',{}).get('EXT_texture_webp',{}).get('source')))(j['textures'][t['index']]); mr=set(); col=set()
    for m in j.get('materials',[]):
        p=m.get('pbrMetallicRoughness',{}); 'metallicRoughnessTexture' in p and mr.add(src(p['metallicRoughnessTexture'])); 'baseColorTexture' in p and col.add(src(p['baseColorTexture'])); 'occlusionTexture' in m and mr.add(src(m['occlusionTexture']))
    md=json.load(open(S+'build/meta/%s.json'%id)); heavy=len(b)/1024>limit(md['size'])
    for i,q in enumerate(j['images']):
        im=Image.open(io.BytesIO(V[q['bufferView']])); o=io.BytesIO()
        if i in mr and i not in col: im=im.convert('RGB'); im.resize((max(128,im.width//2),max(128,im.height//2)),Image.LANCZOS).save(o,'WEBP',quality=72,method=6)
        elif i in col and heavy: im.save(o,'WEBP',quality=74,alpha_quality=80,method=6)
        else: continue
        if o.tell()<len(V[q['bufferView']]): V[q['bufferView']]=o.getvalue(); q['mimeType']='image/webp'
    out=bytearray()
    for v,d in zip(j['bufferViews'],V): out+=b'\0'*((-len(out))%4); v['byteOffset']=len(out); v['byteLength']=len(d); out+=d
    out+=b'\0'*((-len(out))%4); j['buffers'][0]['byteLength']=len(out); j['asset'].setdefault('extras',{})['light']=1; J=json.dumps(j,separators=(',',':')).encode(); J+=b' '*((-len(J))%4)
    open(f,'wb').write(struct.pack('<III',0x46546C67,2,28+len(J)+len(out))+struct.pack('<II',len(J),0x4E4F534A)+J+struct.pack('<II',len(out),0x004E4942)+bytes(out)); k=round(os.path.getsize(f)/1024); tot[0]+=len(b)/1024; tot[1]+=k; md['shelf_kb']=k; json.dump(md,open(S+'build/meta/%s.json'%id,'w'))
    if len(b)/1024>120: print(id,round(len(b)/1024),'->',k)
print('all: %d -> %d KB'%tuple(tot))
