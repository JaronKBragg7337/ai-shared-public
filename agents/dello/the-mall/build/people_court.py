# The Defender's people, made ready for the mall: our bodies (defender/people/out) -> assets/people/<n>.glb + .webp in the mall's own format.
#   python people_court.py [names]        then people_fits.mjs, people_get.py, people_thumbs_court.py (see NEW-FLOOR.md)
import sys,os,json,time,numpy as np; HERE=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); sys.path.insert(0,HERE)
import light; from PIL import Image
SRC=HERE+'/../../defender/people/out/'; DST=HERE+'/../site/mall/assets/people/'; TMP='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/mall_people/'; os.makedirs(TMP,exist_ok=True)
CAST={'court-judge':'judge','court-bailiff':'bailiff','court-reporter':'reporter','court-clerk':'clerk','court-prosecutor':'prosecutor','court-defense':'partner','court-detective':'voss','court-guard':'guard','coin-dealer':'walter','canal-neighbor':'dolores'}
ax=lambda a:np.stack([a[...,0],a[...,2],-a[...,1]],-1)
def shade(sheet,U,F,ao,skip):
    """the soft shadow under chins, in sleeves and collars lives on the points in the game; here it is painted into the picture, once"""
    N=sheet.shape[0]; T=np.ones((N,N),'f4'); W=np.zeros((N,N),bool)
    for t in np.where(~skip)[0]:
        u=U[t]*[N,-N]+[0,N]; lo=np.maximum(np.floor(u.min(0)).astype(int)-1,0); hi=np.minimum(np.ceil(u.max(0)).astype(int)+2,N)
        if (hi<=lo).any(): continue
        x,y=np.meshgrid(np.arange(lo[0],hi[0])+.5,np.arange(lo[1],hi[1])+.5); a,b,c=u; d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-9: continue
        w0=((b[1]-c[1])*(x-c[0])+(c[0]-b[0])*(y-c[1]))/d; w1=((c[1]-a[1])*(x-c[0])+(a[0]-c[0])*(y-c[1]))/d; w2=1-w0-w1; e=1.2/max(np.sqrt(abs(d)),1); m=(w0>-e)&(w1>-e)&(w2>-e); inn=(w0>=0)&(w1>=0)&(w2>=0); q=np.clip(w0*ao[F[t,0]]+w1*ao[F[t,1]]+w2*ao[F[t,2]],0,1); s=(slice(lo[1],hi[1]),slice(lo[0],hi[0])); put=inn|(m&~W[s]); T[s][put]=q[put]; W[s]|=inn
    o=sheet.copy(); lin=(sheet[...,:3]/255.)**2.2*T[...,None]; o[...,:3]=np.clip(lin**(1/2.2)*255+.5,0,255); return o
def one(n):
    t0=time.time(); s=CAST[n]; Z=dict(np.load(SRC+s+'.npz',allow_pickle=False)); J=json.load(open(SRC+s+'.json')); assert J['bones']==light.BONES; V,Nn,P=ax(Z['V'].astype('f8')),ax(Z['N'].astype('f8')),ax(Z['J'].astype('f8')); F=Z['F'].astype(int); U=Z['U'].astype('f8'); wt=Z['W'].astype('f8')
    fl=V[(wt[:,[light.BONES.index('foot_l'),light.BONES.index('foot_r')]].sum(1)>.5)][:,1].min(); V[:,1]-=fl; P[:,1]-=fl
    sys.path.insert(1,HERE+'/../../defender/people'); import skin; from cast import CAST as WHO; mat=Z['mat'].astype(int); ao=skin.softer(s,WHO[s],Z,J,V,F,wt,Nn,mat,Z['ao'].astype('f8'))      # the game's own small repairs: sleeves, trouser ends, smudges
    if s=='clerk': k=(Z['own']==14)&(np.abs(V[:,0])<.11)&(V[:,1]>.98)&(V[:,1]<1.40)&(V[:,2]>.05); V[k,2]-=.018; print('  clerk: old shirt pushed back under the new one,',int(k.sum()),'points, front at',V[k,2].max().round(3))
    fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); fn/=np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-12); cn=Nn[F]; hd=Z['hard'][Z['own'][F[:,0]]]; cn[hd]=fn[hd][:,None]
    vi=F.reshape(-1); cn=cn.reshape(-1,3); uv=U.reshape(-1,2); key=np.c_[vi,np.round(uv*8191).astype(int),np.round(cn*60).astype(int)*np.repeat(hd,3)[:,None]]; _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); w=wt[vi[ix]]; w/=w.sum(1,keepdims=True)
    im=np.asarray(Image.open(SRC+s+'_sheet.png').convert('RGBA')); flat=np.array([J['srcs'][k]=='flat' for k in Z['src']]); im=Image.fromarray(shade(im,U,F,ao,flat))
    # which way up is the picture? the mall reads v from the top
    im.size[0]!=1024 and (im:=im.resize((1024,1024),Image.LANCZOS)); im.save(TMP+'road_%s.png'%n); im.save(DST+n+'.webp',quality=84,alpha_quality=70,method=6,exact=True)
    A=dict(pos=V[vi[ix]],nor=cn[ix],uv=np.c_[uv[ix][:,0],1-uv[ix][:,1]],w=w,idx=inv.reshape(-1),P=P,R=np.stack([np.eye(3)]*20)); r=light.write(A,DST+n+'.glb'); print(n,'points %d triangles %d'%r[:2],r[2]//1024,'KB +',os.path.getsize(DST+n+'.webp')//1024,'KB picture','tall',light.measure(A)['tall'],'%.0fs'%(time.time()-t0))
    return P
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor; L=sys.argv[1].split(',') if len(sys.argv)>1 else list(CAST)
    with ProcessPoolExecutor(4) as X: R=list(X.map(one,L))
    ref=json.load(open(DST+'moves.json'))['ref']['P']; print('arm, mall :',[ [round(q,2) for q in ref[k]] for k in(7,8,9)]); print('arm, court:',[[round(float(q),2) for q in R[0][k]] for k in(7,8,9)])
