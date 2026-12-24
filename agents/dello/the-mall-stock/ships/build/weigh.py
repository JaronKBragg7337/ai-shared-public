# what a shelf file is made of: python build/weigh.py id ...
import json,struct,sys,os
for i in sys.argv[1:]:
    b=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../site/mall/assets/shelf/%s.glb'%i),'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); im=[j['bufferViews'][m['bufferView']]['byteLength']//1024 for m in j.get('images',[])]; print(i,len(b)//1024,'KB pictures',im,'shape',len(b)//1024-sum(im))
