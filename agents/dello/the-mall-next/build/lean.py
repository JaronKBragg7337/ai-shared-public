# makes a download lighter without anybody seeing it: the pictures inside are saved again a little tighter. python build/lean.py [--dry]
import glob,io,json,os,struct,sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); G=H+'/../site/mall/get/'
def lean(f,out=None):
    b=open(f,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; d=json.loads(b[20:20+L]); B=b[20+L+8:]
    if d.get('asset',{}).get('extras',{}).get('lean')==2: return f,len(b),len(b),0
    sz=[max((a.get('max') or [0]*3)[k] for a in d['accessors'] if a.get('type')=='VEC3' and a.get('max'))-min((a.get('min') or [0]*3)[k] for a in d['accessors'] if a.get('type')=='VEC3' and a.get('min')) for k in range(3)]; large=max(sz)>3      # a ship or a house keeps sharper pictures than a cup
    role={}
    for m in d.get('materials',[]):
        p=m.get('pbrMetallicRoughness',{})
        for k,r in((p.get('baseColorTexture'),'c'),(p.get('metallicRoughnessTexture'),'r'),(m.get('normalTexture'),'n'),(m.get('occlusionTexture'),'r'),(m.get('emissiveTexture'),'c')):
            if k: role[d['textures'][k['index']].get('source',0)]=r
    new={}; big=0
    for i,q in enumerate(d.get('images',[])):
        v=d['bufferViews'][q['bufferView']]; raw=B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]; im=Image.open(io.BytesIO(raw)); r=role.get(i,'c'); big=max(big,*im.size)
        cap=({'c':2048,'n':1024,'r':1024} if large else {'c':1024,'n':1024,'r':512})[r]; alpha=im.mode in('RGBA','LA','P') and im.convert('RGBA').getextrema()[3][0]<255
        o=io.BytesIO(); w=im.convert('RGBA' if alpha else 'RGB')
        if max(w.size)>cap: s=cap/max(w.size); w=w.resize((max(1,round(w.width*s)),max(1,round(w.height*s))),Image.LANCZOS)
        if alpha: w.save(o,'PNG',optimize=True); mt='image/png'
        else: w.save(o,'JPEG',quality={'c':84,'n':82,'r':76}[r],optimize=True,progressive=True,subsampling=0 if r=='n' else 2); mt='image/jpeg'
        if o.tell()<len(raw)*.95: new[q['bufferView']]=o.getvalue(); q['mimeType']=mt
    out_=bytearray()
    for i,v in enumerate(d['bufferViews']):
        p=new.get(i) or B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]
        while len(out_)%4: out_.append(0)
        v['byteOffset']=len(out_); v['byteLength']=len(p); out_+=p
    while len(out_)%4: out_.append(0)
    d['buffers'][0]['byteLength']=len(out_); d['asset'].setdefault('extras',{})['lean']=2
    j=json.dumps(d,separators=(',',':'),ensure_ascii=False).encode(); j+=b' '*(-len(j)%4)
    r=struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(out_))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(out_),b'BIN\0')+bytes(out_)
    if out!='dry':
        t=os.path.getmtime(f); open(out or f,'wb').write(r)
        if not out: os.utime(f,(t,t))
    return f,len(b),len(r),big
if __name__=='__main__':
    ids=[a for a in sys.argv[1:] if not a.startswith('--')]; ware=json.load(open(H+'/../site/mall/assets/ware.json',encoding='utf8'))['items'] if not ids else None
    F=[G+i+'.glb' for i in(ids or ware) if os.path.exists(G+i+'.glb')]
    with ProcessPoolExecutor(6) as ex: R=list(ex.map(lean,F,['dry' if '--dry' in sys.argv else None]*len(F)))
    print(len(R),'files',round(sum(r[1] for r in R)/1e6),'>',round(sum(r[2] for r in R)/1e6),'MB; biggest pictures',sorted({r[3] for r in R}))
    for r in sorted(R,key=lambda r:-r[2])[:8]: print(os.path.basename(r[0]),round(r[1]/1e6,2),round(r[2]/1e6,2))
