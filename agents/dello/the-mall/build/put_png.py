# swap the picture inside a downloadable person model
import json,struct,io; from PIL import Image
def put(fn,im):
    b=open(fn,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]; v=j['images'][0]['bufferView']; bv=j['bufferViews'][v]; assert v==len(j['bufferViews'])-1; bio=io.BytesIO(); (im.quantize(256,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.FLOYDSTEINBERG) if im.mode=='RGBA' else im.convert('RGB').quantize(256,dither=Image.Dither.FLOYDSTEINBERG)).save(bio,'PNG',optimize=True); p=bio.getvalue(); B=B[:bv['byteOffset']]+p; B+=b'\0'*(-len(B)%4); bv['byteLength']=len(p); j['buffers'][0]['byteLength']=len(B); js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
    open(fn,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(B))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(B),0x004E4942)+B)
def get(fn,alpha=False):
    b=open(fn,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]; bv=j['bufferViews'][j['images'][0]['bufferView']]; return Image.open(io.BytesIO(B[bv['byteOffset']:bv['byteOffset']+bv['byteLength']])).convert('RGBA' if alpha else 'RGB')
