# the mall's copies of the four people with safety glasses: clear lenses in the shop picture and in the download
import sys,os,io,json,struct,shutil
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../../the-road/build')); from lensfix import fix
S=os.path.join(H,'../site/mall/'); K=os.path.join(H,'../before_glasses/'); os.makedirs(K,exist_ok=True)
for who in['clerk','grader','joiner','maker']:
    p=S+f'assets/people/{who}.webp'; k=K+who+'.webp'
    if not os.path.exists(k): shutil.copy2(p,k)
    im,n=fix(Image.open(k),who); im.save(p,quality=84,method=6,exact=True)
    g=S+f'get/person-{who}.glb'; k2=K+f'person-{who}.glb'
    if not os.path.exists(k2): shutil.copy2(g,k2)
    b=open(k2,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+L]); d=b[28+L:]; out=[]; pos=0; info=''
    col=set()
    for m in j['materials']:
        t=m.get('pbrMetallicRoughness',{}).get('baseColorTexture')
        if t: q=j['textures'][t['index']]; col.add(q.get('source',next(iter(q.get('extensions',{'x':{'source':None}}).values()))['source']))
    views={im_['bufferView']:i for i,im_ in enumerate(j['images'])}
    for i,v in enumerate(j['bufferViews']):
        o=v.get('byteOffset',0); c=d[o:o+v['byteLength']]
        if i in views and views[i] in col:
            a=Image.open(io.BytesIO(c)); fmt=a.format; assert a.size==(1024,1024) or a.size[0]==a.size[1],a.size
            r,n2=fix(a,who); q=io.BytesIO()
            if fmt=='PNG': r.quantize(256,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.FLOYDSTEINBERG).save(q,'PNG',optimize=True)
            else: r.save(q,fmt,quality=86,**({'exact':True} if fmt=='WEBP' else {}))
            info=f'{fmt} {a.size} {len(c)}->{q.tell()} clear {n2}'; c=q.getvalue()
        pos+=(-pos)%4; out.append((pos,c)); v['byteOffset']=pos; v['byteLength']=len(c); pos+=len(c)
    B=bytearray(pos+(-pos)%4)
    for o,c in out: B[o:o+len(c)]=c
    j['buffers'][0]['byteLength']=len(B); J=json.dumps(j,separators=(',',':')).encode(); J+=b' '*((-len(J))%4)
    open(g,'wb').write(b'glTF'+struct.pack('<II',2,28+len(J)+len(B))+struct.pack('<I',len(J))+b'JSON'+J+struct.pack('<I',len(B))+b'BIN\0'+bytes(B)); print(who,n,'|',info)
