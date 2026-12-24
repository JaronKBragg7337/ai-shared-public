# checks every thing in the list: files there, glb opens, weights by kind   (python build/check.py)
import json,os,struct
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; L=json.load(open(H+'stock/ships.json',encoding='utf-8')); L=L if isinstance(L,list) else L['items']; tot=0; R=[]
for x in L:
    i=x['id']; m=json.load(open(H+'build/meta/%s.json'%i)); p=[H+'site/mall/assets/shelf/%s.glb'%i,H+'site/mall/assets/thumb/%s.webp'%i,H+'site/mall/get/%s.glb'%i,H+'site/mall/get/%s.usdz'%i]; miss=[q for q in p if not os.path.exists(q) or os.path.getsize(q)<500]
    b=open(p[0],'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); ok=b[:4]==b'glTF' and struct.unpack('<I',b[8:12])[0]==len(b); kb=len(b)/1024; tot+=kb; s=m['size']; names=[q.get('name') for q in j['nodes']]; sp=x.get('spin'); bad=[]
    if miss: bad.append('missing '+str(miss))
    if not ok: bad.append('broken')
    if sp and sp['part'] not in names: bad.append('no part '+sp['part'])
    big=max(s); lim=300 if i=='cosmos-courier-real' else 220 if x['kind'] in('vehicle','ride','building','person') or big>2 else 90 if big>.9 else 60
    if kb>lim: bad.append('%d KB over %d'%(kb,lim))
    if m['tris']>12000: bad.append('%d tris'%m['tris'])
    if big>14 and x.get('spot')!='lot' : bad.append('long %.1f'%big)
    if bad: print(i,bad)
    R.append((round(kb),i,m['tris'],[round(v,2) for v in s]))
print(len(L),'things, all shelf files',round(tot/1024,1),'MB'); print('biggest',sorted(R)[-14:])
