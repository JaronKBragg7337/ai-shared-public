# sizes of raw pieces without opening Blender: python build/glbbox.py name ...   (x right, z up, -y front, as after import)
import sys,json,struct,os; import numpy as np; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/src/'
def mat(n):
    if 'matrix' in n: return np.array(n['matrix'],float).reshape(4,4).T
    t=np.eye(4); q=n.get('rotation',[0,0,0,1]); x,y,z,w=q; r=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]); t[:3,:3]=r*np.array(n.get('scale',[1,1,1])); t[:3,3]=n.get('translation',[0,0,0]); return t
for f in sys.argv[1:]:
    full=f.startswith('+'); f=f.lstrip('+'); d=open(R+f+'.glb','rb').read(); L=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+L]); out=[]
    def go(i,M):
        n=j['nodes'][i]; M=M@mat(n)
        if 'mesh' in n:
            for p in j['meshes'][n['mesh']]['primitives']:
                a=j['accessors'][p['attributes']['POSITION']]; lo,hi=a['min'],a['max']; C=np.array([[ (lo,hi)[b>>k&1][k] for k in range(3)]+[1] for b in range(8)])@M.T; C=C[:,[0,2,1]]*[1,-1,1]; m=j['materials'][p['material']] if 'material' in p else {}; c=m.get('pbrMetallicRoughness',{}).get('baseColorFactor',[1,1,1,1]); out.append((n.get('name','?'),C.min(0),C.max(0),j['accessors'][p['indices']]['count']//3 if 'indices' in p else a['count']//3,[round(v,2) for v in c[:3]],'baseColorTexture' in m.get('pbrMetallicRoughness',{})))
        for c in n.get('children',[]): go(c,M)
    for r in j['scenes'][j.get('scene',0)]['nodes']: go(r,np.eye(4))
    lo=np.min([o[1] for o in out],0); hi=np.max([o[2] for o in out],0); print(f'{f}: size',(hi-lo).round(2).tolist(),'from',lo.round(2).tolist(),len(out),'pieces',sum(o[3] for o in out),'tris')
    if full:
        for o in out[:24]: print('   ',o[0][:26],o[1].round(2).tolist(),o[2].round(2).tolist(),o[3],o[4],'img' if o[5] else '')
