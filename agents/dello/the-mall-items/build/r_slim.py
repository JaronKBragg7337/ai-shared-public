# Makes a finished shelf copy lighter for phones by re-packing its pictures. Touches only assets/shelf/<id>.glb, never the download.
# python r_slim.py id [c=quality[@size]] [orm=quality[@size]] [e=quality[@size]] [glass=alpha]
import sys,os,json,struct,io; from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))
def slim(id,glass=None,**q):
    p=H+'/../site/mall/assets/shelf/%s.glb'%id; d=open(p,'rb').read(); a=len(d); n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); b0=20+n+8; bv=j['bufferViews']; data=[d[b0+b.get('byteOffset',0):b0+b.get('byteOffset',0)+b['byteLength']] for b in bv]
    for im in j['images']:
        k=im['name'].replace(id+'_','').split('_')[0]
        if k in q: ql,_,sz=str(q[k]).partition('@'); g=Image.open(io.BytesIO(data[im['bufferView']])); g=g.convert('RGB') if (glass or g.mode!='RGBA') else g; g=g.resize((int(sz),)*2,Image.LANCZOS) if sz and int(sz)<g.width else g; o=io.BytesIO(); g.save(o,'WEBP',quality=int(ql),method=6); data[im['bufferView']]=o.getvalue() if len(o.getvalue())<len(data[im['bufferView']]) else data[im['bufferView']]
    if glass:   # one see-through material for the glass pieces, plain solid for the rest
        m=j['materials'][0]; m.pop('alphaMode',None); s=json.loads(json.dumps(m)); s['name']=m['name']+'_glass'; s['alphaMode']='BLEND'; s['pbrMetallicRoughness']['baseColorFactor']=[1,1,1,float(glass)]; j['materials']=[m,s]
        for nd in j['nodes']:
            if 'mesh' in nd: [r.__setitem__('material',1 if nd['name'].startswith('glass') else 0) for r in j['meshes'][nd['mesh']]['primitives']]
    out=b''
    for b,x in zip(bv,data): b['byteOffset']=len(out); b['byteLength']=len(x); out+=x+b'\0'*(-len(x)%4)
    j['buffers'][0]['byteLength']=len(out); J=json.dumps(j,separators=(',',':')).encode(); J+=b' '*(-len(J)%4); r=struct.pack('<4sII',b'glTF',2,28+len(J)+len(out))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(out),b'BIN\0')+out; open(p,'wb').write(r)
    mt=H+'/meta/%s.json'%id; md=json.load(open(mt)); md['shelf_kb']=round(len(r)/1024); json.dump(md,open(mt,'w')); print(id,round(a/1024),'->',round(len(r)/1024),'KB'); return len(r)
if __name__=='__main__': slim(sys.argv[1],**dict(x.split('=') for x in sys.argv[2:]))
