from rex_gear import *
import rex_moves
def make():
    torso(); neck(); head(); tail(); leg(); arm(); pod(); ramp(); cannons(); lamps(); fins(); horns(); club(); blade(); saddle(); carriage(); cargo(); writing()
    info=dict(name='Rex',extras=['guns','lamps','fins','horns','club','blade','saddle','carriage','cargo'],**{'with':['guns','fins']},length=12.6,height=5.8,chest='hips',pilot=dict(at=[0,-1.60,3.30],rest=[0,.10,3.62],bone='hips'),way=dict(out=10.5,foot=5.35,top=2.75,turn=2.05,y=1.30),ride=dict(at=[0,.02,TOP(0.)+.34],rest=[0,.10,3.62],bone='hips'),seats=[dict(at=[x,y,TOP(-.45)+.93],rest=[0,.10,3.62],bone='hips',face=f) for x,y,f in((-.45,.86,0),(.42,.86,0),(-.42,-.80,math.pi),(.40,-.80,math.pi))])
    return [(FL,True),(FC,False)],PIECES,J,rex_moves.moves,info
