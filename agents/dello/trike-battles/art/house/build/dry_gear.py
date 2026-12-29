# quick look at gear and loot without Blender: python dry_gear.py loot|gear
import sys, copy, numpy as np, hk, gear; from PIL import Image; import dry
what=sys.argv[1]; G=gear.loot_all() if what=='loot' else gear.gear_all(); T=dry.HERE+'/../tex/'+what[0]; im=Image.open(T+'col.png').convert('RGB'); dry.at=np.asarray(im.resize((2048,2048),Image.LANCZOS))/255.; dry.sm_=np.asarray(im.resize((512,512),Image.BOX))/255.
print({n:g.tris() for n,g in G.items()},sum(g.tris() for g in G.values())); O=dry.HERE+'/../out/'
def off(g,o,m=None): q=copy.copy(g); q.P=[dict(p,V=(p['V']@m.T if m is not None else p['V'])+np.array(o)) for p in g.P]; return q
def row(names,cam,to,lens,out,size=(1500,520),step=1.4,m=None,y=0.):
    S={}
    for i,n in enumerate(names):
        for q in n: S[q]=off(G[q],((i-(len(names)-1)/2)*step,y,0),m)
    dry.shot(S,'x','',O+out,size=size,V_=(cam,to,lens))
if __name__=='__main__':
    if what=='loot':
        row([['crate'],['toolbox'],['cells'],['safe']],(.9,-4.2,1.9),(0,0,.45),42,'l1.jpg',step=1.15); row([['crate_open'],['toolbox_open'],['cells_open'],['safe_open']],(.9,-4.2,2.1),(0,0,.45),42,'l2.jpg',step=1.15); row([['haul'],['bag'],['scrap'],['part'],['cell']],(.2,-3.2,1.6),(-.1,-.1,.2),36,'l3.jpg',step=.9)
    else:
        row([['thumper%d'%k,'th%d_turn'%k,'th%d_tilt'%k] for k in(1,2,3)],(1.6,-3.8,1.7),(0,0,.45),42,'g1.jpg',step=1.4); R=hk.rz(180); row([['pack1'],['pack2'],['pack3'],['wrench']],(-.35,-1.9,.35),(0,0,0.),46,'g2.jpg',step=.62,m=R); row([['pack1'],['pack2'],['pack3'],['wrench']],(1.0,-1.7,.5),(0,0,0.),46,'g3.jpg',step=.62)
