import f_park, sys
from f_park import *
import f_park as P_
fin=P_.finish
def spy(id,obs,**k):
    print('NOTE ##',id)
    for o in sorted(obs,key=lambda q:q.name):
        V=np.array([tuple(<email>) for v in o.data.vertices]); a,b=V.min(0),V.max(0); print('NOTE',o.name[:46],'|',' '.join('%.2f..%.2f'%(x,y) for x,y in zip(a,b)),'|',o.data.materials[0].name if o.data.materials else '')
P_.finish=spy
import f_park1 as F1
F=dict(b=('createBurgerKiosk',F1.burger),l=('createLemonadeStand',F1.lemon),i=('createIceCreamCart',F1.ice),p=('createPizzaKitchen',),r=('createRestroom',),a=('createFirstAid',F1.aid),n=('createInformationBooth',),h=('createMaintenanceHut',),c=('createCashMachine',))
run({k:whole(*v) for k,v in F.items()})
