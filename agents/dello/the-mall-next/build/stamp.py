# writes who made it, the license and its page inside each download, so the credit survives after somebody saves it. python build/stamp.py [--all]   Without --all only files the live mall does not have yet (old files would only fatten the site's history).
import glob,json,os,struct,sys
H=os.path.dirname(os.path.abspath(__file__)); G=H+'/../site/mall/get/'; C=H+'/../site/mall/assets/'; LIVE=H+'/../../the-mall/site/mall/get/'
MIT=open(H+'/../site/mall/vendor/three/LICENSE',encoding='utf8').read(); MIT=MIT[MIT.index('Permission is hereby'):MIT.index('---- fflate')].strip()
A={q['id']:q for q in json.load(open(C+'stock.json',encoding='utf8'))['items']}; A.update({k:dict(v,id=k) for k,v in json.load(open(C+'ware.json',encoding='utf8'))['items'].items()}); n=k=0
for f in sorted(glob.glob(G+'*.glb')):
    i=os.path.basename(f)[:-4]; q=A.get(i)
    if not q or '--all' not in sys.argv and os.path.exists(LIVE+i+'.glb') and i!='space-jupiter-globe': continue
    t=(q.get('notice') or '%s. %s.'%(q['maker'],q['license']))+' From The Mall: https://heartbeatobservatory.com/mall/look/%s/'%i
    b=open(f,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; d=json.loads(b[20:20+L]); a=d.setdefault('asset',{}); x=dict(a.get('extras') or {}); 
    if q['license']=='MIT': x['license']=q['notice'].split(' MIT License')[0]+'\n\n'+MIT
    if a.get('copyright')==t and a.get('extras',{})==x: k+=1; continue
    a['copyright']=t
    if x: a['extras']=x
    j=json.dumps(d,ensure_ascii=False,separators=(',',':')).encode('utf8'); j+=b' '*(-len(j)%4); r=b[20+L:]; o=struct.pack('<4sII',b'glTF',2,20+len(j)+len(r))+struct.pack('<I4s',len(j),b'JSON')+j+r; open(f,'wb').write(o); n+=1
print('stamped',n,'already right',k)
