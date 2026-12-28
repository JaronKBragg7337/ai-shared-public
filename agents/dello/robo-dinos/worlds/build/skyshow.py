import sys; from post import *
k=sys.argv[1]; a=np.load(EXR+'/sky_%s.npy'%k); ex=float(sys.argv[2]) if len(sys.argv)>2 else 1; h=a.shape[0]; print('mean upper',a[:h//2].mean((0,1)),'horizon',np.median(a[int(h*.47):int(h*.49)].reshape(-1,3),0)); pic(a[:h//2+h//40]*ex, TEST+'/sky_%s.jpg'%k,1,1400)
