from f_common import *
N=[]
def R(path,names,tag,**k): reset(); o=only(path,names); raw(o,tag,**k); N.append(tag)
R(TREE+'santa/sleigh.glb',['sleigh','sleigh_lantern'],'sleigh',view=(-1.5,-1,.6)); R(TREE+'santa/sleigh.glb',['reindeer'],'reindeer',view=(-1.5,-.9,.3))
for t in ('train','bear','doll','rocket','blocks','boat'): R(TREE+'northpole/hall.glb','toy_'+t,'toy_'+t)
R(TREE+'assets/world.glb',['big_tree','tree_ornaments','tree_star'],'bigtree',view=(-.9,-1.5,.2))
R(TREE+'assets/world.glb',['present_p%02d'%i for i in range(1,13)],'presents',view=(-.5,-1.5,1.3))
R(SITEG+'turkey-trouble/assets/world.glb',['windmill','windmill_wheel'],'windmill')
tile(N,TMP+'/raw1.jpg')
