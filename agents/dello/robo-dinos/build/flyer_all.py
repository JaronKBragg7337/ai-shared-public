from flyer_gear import *
import flyer_moves
def make():
    torso(); neck(); head(); crest(); tail(); arm(); ribs(); skin(); wingarmour(); leg(); jets(); cannons(); lamps(); saddle(); writing()
    info=dict(name='Flyer',extras=['guns','saddle','lamps'],**{'with':['guns','saddle']},length=6.7,height=5.3,span=10.6,ride=dict(at=[round(float(x),3) for x in SEAT],rest=[round(float(x),3) for x in P('hips')],bone='hips'),chest='hips')
    info['seat']=dict(pos=info['ride']['at'],bone='hips')
    return [(FL,True),(FC,False)],PIECES,J,flyer_moves.moves,info
