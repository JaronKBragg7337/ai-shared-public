# Little portraits, 160 x 160, head and shoulders on warm cream:  python thumbs.py [ids]   ->  a/thumb/<id>.webp   (skin.py also calls this after painting a juror)
import sys,os,json,numpy as np; sys.dont_write_bytecode=True; from PIL import Image; from prev import mesh,tex,HERE
D=HERE+'../site/lab/the-defender-3d/a/thumb/'; S=640
def one(id):
    os.makedirs(D,exist_ok=True)
    if os.path.getmtime(HERE+'out/'+id+'_sheet.png')<os.path.getmtime(HERE+'out/'+id+'.npz'): print('NO PORTRAIT',id,'body is newer than its picture, paint first'); return
    Z=np.load(HERE+'out/'+id+'.npz'); J=json.load(open(HERE+'out/'+id+'.json')); V=Z['V'].copy(); V+=Z['M'][J['morph'].index('smile')]*.22; W=Z['W']; B=J['bones']; ax=lambda a:np.stack([a[...,0],a[...,2],-a[...,1]],-1); P=ax(V); JP=ax(Z['J'])
    for s,sg in(('_l',-1),('_r',1)):          # let the arms hang
        c=JP[B.index('upperarm'+s)]; w=sum(W[:,B.index(b+s)] for b in('upperarm','lowerarm','hand'))[:,None]; a=np.radians(38)*sg*w; q=P-c; co,si=np.cos(a[:,0]),np.sin(a[:,0]); P=c+np.stack([q[:,0]*co-q[:,1]*si,q[:,0]*si+q[:,1]*co,q[:,2]],-1)
    im=mesh(P,Z['F'],Z['U'],Z['mat'],Z['ao'],tex(id),.22,.03,DIST,np.array([0,J['top']-DOWN,.02]),S,S,0,bg=(.93,.87,.77)); im=Image.fromarray((im*255+.5).astype('u1')).resize((160,160),Image.LANCZOS)
    for q in range(88,40,-4):
        im.save(D+id+'.new.webp',quality=q,method=6)
        if os.path.getsize(D+id+'.new.webp')<5400: break
    os.replace(D+id+'.new.webp',D+id+'.webp'); print(id,'portrait',os.path.getsize(D+id+'.webp'),q)
DIST,DOWN=.56,.135
if __name__=='__main__':
    for i in sys.argv[1].split(',') if len(sys.argv)>1 else ['j%d'%i for i in range(1,17)]+['you_a','you_b']: one(i)
