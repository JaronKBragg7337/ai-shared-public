from f_park import *
def mv(o,test,d,sc=None):
    for q in o:
        if test(q.name): q.data.transform(q.matrix_world); q.matrix_world=Matrix.Identity(4); q.data.transform(T_(*d))
def board(o,name,post=None,th=.05):
    """a painted sign becomes a real board with a frame, not a picture in the air"""
    for q in list(o):
        if name in q.name:
            P=np.array([tuple(<email>) for v in q.data.vertices]); lo,hi=P.min(0),P.max(0); c=(lo+hi)/2; k=K('signboard'); k.set(mat='w_steelDark'); k.box(c[0],hi[1]+th/2+.004,lo[2]-.035,hi[0]-lo[0]+.07,th,hi[2]-lo[2]+.07,.008)
            if post is not None:
                for s in(1,-1): k.box(c[0]+s*(hi[0]-lo[0])*.36,hi[1]+th/2+.004,post,.05,.05,lo[2]-post,0)
            o.append(k.build(smooth=False))
def ice(o): mv(o,lambda n:'scoop' in n and 'sign' not in n or 'waffle' in n,(0,0,-.31)); mv(o,lambda n:'sign decal' in n,(0,0,.17)); board(o,'sign decal')
def lemon(o): mv(o,lambda n:n.startswith(('citrus medallion','lemon segment')),(0,-.10,.98)); mv(o,lambda n:'sign decal' in n,(0,-.20,.40)); board(o,'sign decal')
def burger(o):
    q=next(q for q in o if 'sign' in q.data.materials[0].name); P=np.array([tuple(<email>) for v in q.data.vertices]); print('NOTE burger sign',P.min(0),P.max(0)); T=max(float((<email>).z) for x in o if 'roof' in x.name and 'vent' not in x.name for v in x.data.vertices); mv(o,lambda n:n==q.name,(0,-P.max(0)[1]-1.62,T+.22-P.min(0)[2])); board(o,q.name,T-.25)
def aid(o):
    """the first aid sign in the green and white that signs for first aid use"""
    seen=set()
    for q in o:
        m=q.data.materials[0]
        if 'cross' in q.name.lower() or ('sign' in m.name and m.name not in seen):
            if 'sign' in m.name:
                seen.add(m.name); im=next(n for n in m.node_tree.nodes if n.type=='TEX_IMAGE').image; a=np.array(im.pixels[:],np.float32).reshape(-1,4); red=np.clip((a[:,0]-np.maximum(a[:,1],a[:,2]))/.45,0,1)[:,None]; a[:,:3]=a[:,:3]*(1-red)+np.array([.05,.42,.24])*red; im.pixels=a.ravel().tolist(); im.update(); im.pack()
            else: q.data.materials[0]=bpy.data.materials['w_paintGreen'] if bpy.data.materials.get('w_paintGreen') else bpy.data.materials[paint('w_paintGreen',(.03,.24,.12),.4,.5,(.3,.27,.23),.01,.12,5,dirt=.38)]
if __name__=='__main__': run({'parkworks-burger-stand':whole('createBurgerKiosk',burger),'parkworks-lemonade-stand':whole('createLemonadeStand',lemon),'parkworks-ice-cream-cart':whole('createIceCreamCart',ice),'parkworks-pizza-kitchen':whole('createPizzaKitchen'),
 'parkworks-restroom':whole('createRestroom'),'parkworks-first-aid':whole('createFirstAid',aid),'parkworks-information-booth':whole('createInformationBooth'),'parkworks-maintenance-hut':whole('createMaintenanceHut'),
 'parkworks-cash-machine':whole('createCashMachine',**SM),'parkworks-park-bench':whole('createBench',**SM),'parkworks-trash-bin':whole('createTrashBin',**SM),'parkworks-park-gate':whole('createParkGate')})
