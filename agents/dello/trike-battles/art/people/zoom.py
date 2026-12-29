# close looks:  python zoom.py out.jpg who:clip:ph:bone:view:dist ...
import sys; from look import *
if __name__=='__main__':
    r=[]
    for a in sys.argv[2:]:
        who,clip,ph,bone,view,d=a.split(':'); G=Glb(SITE+who+'.glb'); t=G.world(clip,float(ph))[G.name[bone]][:3,3]; r.append(shot(G,tex(who),clip,float(ph),view,W=380,H=380,dist=float(d),target=tuple(t),who=who))
    grid([r[i:i+5] for i in range(0,len(r),5)],sys.argv[1])
