# does anybody bump into the upper bunk while waking up?   python bunk.py p0,p5       heights over the mattress; free: .80 inside, .70 where the blanket hangs (x -.46)
import sys; from look import *
if __name__=='__main__':
    for w in sys.argv[1].split(','):
        G=Glb(SITE+w+'.glb'); r=[]
        for i in range(0,32):
            V,_=G.pose('wake',i/31); a=V[V[:,0]>-.44]; b=V[(V[:,0]>-.50)&(V[:,0]<-.42)]; r.append('%d:%.2f/%.2f'%(i,a[:,1].max(),b[:,1].max() if len(b) else 0))
        print(w,' '.join(r))
