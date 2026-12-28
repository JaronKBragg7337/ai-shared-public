from trike_gear import *
import trike_moves
def make():
    torso(); neck(); tail(); head(); horns(); frill(); backleg(); foreleg(); carriage(); cargo(); saddle(); cannons(); lamps(); writing()
    info=dict(name='Trike',extras=['carriage','cargo','saddle','guns','lamps'],**{'with':['carriage']},length=9.2,height=6.1,seats=[s for s,_ in SEATS],seat_bone='cabin',seat_faces=[f for _,f in SEATS],saddle_seat=[0.,-.02,round(float(TORSO.at(ay(-.10),0.)[2])+.05+.305+.10,3)],saddle_bone='hips')
    return [(FL,True),(FC,False)],PIECES,J,trike_moves.moves,info
