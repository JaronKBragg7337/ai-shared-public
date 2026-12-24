import sys,json,struct
for id in sys.argv[1:]:
    b=open('../site/mall/assets/shelf/%s.glb'%id,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); V=j['bufferViews']; im={i['bufferView'] for i in j.get('images',[])}
    pr=j['meshes'][0]['primitives'][0]; print(id,'total',len(b)//1024,'shape',sum(v['byteLength'] for k,v in enumerate(V) if k not in im)//1024,'pictures',[V[i['bufferView']]['byteLength']//1024 for i in j.get('images',[])],'verts',j['accessors'][pr['attributes']['POSITION']]['count'],'tris',j['accessors'][pr['indices']]['count']//3)
