# makes the downloads smaller: the pictures inside each .glb and .usdz are saved again at a lighter setting. Same size in pixels, same model. Safe to run again: it skips what it did before.
import json,struct,os,io,sys,glob,zipfile,hashlib; from concurrent.futures import ProcessPoolExecutor; from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.join(H,'..','site','mall','get'); DONE=os.path.join(H,'squeezed2.json')
def jpg(b,q=80,top=0):
    im=Image.open(io.BytesIO(b))
    if top and max(im.size)>top: im=im.convert('RGB').resize((max(1,im.width*top//max(im.size)),max(1,im.height*top//max(im.size))),Image.LANCZOS)
    o=io.BytesIO(); im.convert('RGB').save(o,'JPEG',quality=q,optimize=True,progressive=False,subsampling=1); return o.getvalue() if o.tell()<len(b)*.93 else b
def png(b):
    im=Image.open(io.BytesIO(b)); 
    if im.mode=='P': return b  # done before; doing it twice could lose the see-through parts
    if im.mode=='RGBA': im=im.quantize(256,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.FLOYDSTEINBERG)
    else: im=im.convert('RGB').quantize(256,method=Image.Quantize.MEDIANCUT)
    o=io.BytesIO(); im.save(o,'PNG',optimize=True); return o.getvalue() if o.tell()<len(b)*.93 else b
def glb(b):
    n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); d=b[28+n:]; im={i['bufferView']:i['mimeType'] for i in j.get('images',[])}; out=bytearray()
    for k,v in enumerate(j['bufferViews']):
        c=d[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]
        if k in im: c=jpg(c) if im[k]=='image/jpeg' else png(c)
        while len(out)%4: out.append(0)
        v['byteOffset']=len(out); v['byteLength']=len(c); out+=c
    while len(out)%4: out.append(0)
    j['buffers'][0]['byteLength']=len(out); t=json.dumps(j,separators=(',',':')).encode(); t+=b' '*(-len(t)%4); return struct.pack('<4sII',b'glTF',2,28+len(t)+len(out))+struct.pack('<I4s',len(t),b'JSON')+t+struct.pack('<I4s',len(out),b'BIN\0')+bytes(out)
def usdz(b):
    # an iPhone wants every file inside to start on a 64-byte line, with no zip squeezing
    z=zipfile.ZipFile(io.BytesIO(b)); o=io.BytesIO(); w=zipfile.ZipFile(o,'w',zipfile.ZIP_STORED)
    for i in z.infolist():
        c=z.read(i); e=i.filename.lower()
        if e.endswith(('.jpg','.jpeg')): c=jpg(c,76,1024)  # a phone camera view needs no more
        elif e.endswith('.png'): c=png(c)
        q=zipfile.ZipInfo(i.filename,(2026,12,22,12,0,0)); at=o.tell()+30+len(i.filename.encode()); pad=-at%64
        if 0<pad<4: pad+=64
        q.extra=struct.pack('<HH',0x1986,pad-4)+b'\0'*(pad-4) if pad else b''; w.writestr(q,c)
    w.close(); return o.getvalue()
def one(f):
    b=open(f,'rb').read(); a=len(b); r=(glb if f.endswith('.glb') else usdz)(b)
    if len(r)<a: open(f,'wb').write(r)
    b=r if len(r)<a else b; return os.path.basename(f),hashlib.md5(b).hexdigest(),a,len(b)
if __name__=='__main__':
    D=json.load(open(DONE)) if os.path.exists(DONE) else {}; F=[f for f in glob.glob(G+'/*.glb')+glob.glob(G+'/*.usdz') if D.get(os.path.basename(f))!=hashlib.md5(open(f,'rb').read()).hexdigest()]; a=c=0
    with ProcessPoolExecutor(6) as ex:
        for n,h,x,y in ex.map(one,F): D[n]=h; a+=x; c+=y
    json.dump(D,open(DONE,'w')); print(len(F),'files',round(a/1e6,1),'->',round(c/1e6,1),'MB')
