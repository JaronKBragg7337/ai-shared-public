# Every spot in the house, in one place. Blender numbers here (x, y, z up); house.json is written in page axes (x, z, -y).
import json, math, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','..','..','site','lab','trike-battles','a','house')
D=5.20                                  # deck top
RX,RY0,RY1=1.95,.20,3.20                # the room, inside
LEV={'h1':dict(gun=(0,1.15,8.30),pipe=(1.62,2.86,8.95),top=8.95),'h2':dict(gun=(0,1.15,8.75),pipe=(1.62,2.86,9.35),top=9.35),'h3':dict(gun=(0,1.15,9.05),pipe=(1.62,2.86,9.65),top=10.1)}
def pg(p): return [round(p[0],3),round(p[2],3)+0.,round(-p[1],3)+0.]
def box(name,x0,x1,y0,y1,z0,z1): return dict(name=name,min=[x0,round(D+z0,3),-y1],max=[x1,round(D+z1,3),-y0])
def main():
    T=lambda d: round(math.radians(d),4)
    j=dict(about='The house on the Trike. Page axes (x right, y up, z toward the viewer), metres, origin = the Trike on the ground, the Trike faces +z. turn 0 faces +z, turn pi/2 faces +x. Sizes are final (the 1.5 is already in).',
      deck=dict(y=D,min=[-2.4,-4.3],max=[2.4,.9],note='x and z of the whole floor'),
      room=dict(min=[-RX,D,-RY1],max=[RX,D+2.35,-RY0]),
      balcony=dict(min=[-2.4,-.2],max=[2.4,.9]), porch=dict(min=[-2.4,-4.3],max=[2.4,-3.2]),
      doors=dict(front=dict(at=pg((0,RY0,D)),width=.95,height=2.05),back=dict(at=pg((0,RY1,D)),width=.95,height=2.05)),
      path=dict(min=[-.5,-4.3],max=[.5,.9],note='always clear, except the driver seat in front (go round it)'),
      seat=dict(hips=pg((0,-.25,5.72)),turn=0,stand=pg((.62,.02,D)),levers=dict(L=pg((.34,-.62,D+.42)),R=pg((-.34,-.62,D+.42))),hands=dict(L=pg((.34,-.60,D+.92)),R=pg((-.34,-.60,D+.92)))),
      bunk=dict(lie=pg((1.5,1.3,D+.50)),head=pg((1.5,2.13,D+.56)),feet=pg((1.5,.45,D+.50)),stand=pg((.80,1.3,D)),stand_turn=T(-90),note='lying on the back, head toward the back of the Trike'),
      bunk_up=dict(lie=pg((1.5,1.3,D+1.52)),head=pg((1.5,2.13,D+1.58))),
      bench=dict(at=pg((-1.6,.95,D+.90)),stand=pg((-.98,.95,D)),turn=T(-90)),
      chest=dict(at=pg((-1.45,2.70,D)),stand=pg((-.72,2.70,D)),turn=T(-90),lid=dict(node='lid',axis='z',open=T(72),note='lid.rotation.z from 0 (shut) to this (open). More than this and it goes into the wall')),
      stove=dict(at=pg((1.50,2.78,D)),fire=pg((1.24,2.78,D+.36)),stand=pg((.80,2.70,D)),turn=T(90)),
      lamp=dict(hook=pg((0,1.70,D+2.22)),light=pg((0,1.70,D+1.80)),color=[1.0,.62,.30],note='the light on walls and things is already in the glowing picture; a small PointLight here is only for people'),
      ladders=[dict(node='ladder_L',top=pg((2.05,4.3,D)),bottom=pg((2.05,4.3,.15)),turn=0),dict(node='ladder_R',top=pg((-2.05,4.3,D)),bottom=pg((-2.05,4.3,.15)),turn=0)],
      ladder_on=[pg((2.05,3.85,D)),pg((-2.05,3.85,D))],
      trophies=[pg((-1.80,y,D+1.80)) for y in(.42,.77,1.13,1.48)],
      flags=[dict(node='flag',at=pg((2.385,4.285,D+3.15))),dict(node='flag2',at=pg((-2.385,4.285,D+3.15)))],
      levels={k:dict(show=[k+'_wall_f',k+'_wall_b',k+'_wall_l',k+'_wall_r',k+'_roof'],thumper=pg(v['gun']),gunner=pg((0,v['gun'][1]+.80,v['gun'][2])),smoke=pg(v['pipe']),top=v['top']) for k,v in LEV.items()},
      hide_inside=dict(always='_roof',wall_f='camera in front (z > -0.2)',wall_b='camera behind (z < -3.2)',wall_l='camera at x > 1.95 (the Trike\'s own left)',wall_r='camera at x < -1.95'),
      solids=[box('wall_f1',-2.05,-.475,.12,.20,0,2.35),box('wall_f2',.475,2.05,.12,.20,0,2.35),box('wall_b1',-2.05,-.475,3.20,3.28,0,2.35),box('wall_b2',.475,2.05,3.20,3.28,0,2.35),box('wall_l',1.95,2.05,.12,3.28,0,2.35),box('wall_r',-2.05,-1.95,.12,3.28,0,2.35),
        box('bunks',1.04,1.95,.24,2.34,0,1.75),box('stove',1.16,1.95,2.42,3.20,0,1.0),box('bench',-1.95,-1.28,.28,1.62,0,.92),box('chest',-1.90,-1.02,2.14,3.18,0,.82),box('seat',-.32,.32,-.50,.02,0,1.1),box('levers',-.45,.45,-.86,-.50,0,.95),
        box('rail_f',-2.4,2.4,-.9,-.84,0,.95),box('rail_l',2.34,2.4,-.9,4.3,0,.95),box('rail_r',-2.4,-2.34,-.9,4.3,0,.95),box('rail_b',-1.78,1.78,4.24,4.3,0,.95)],
      camera=dict(drive=dict(at=pg((0,8.5,10.8)),look=pg((0,-4.0,4.6)),note='behind and above, over the roof'),driver_eyes=pg((0,-.28,6.44)),inside=dict(at=pg((-2.6,-1.6,10.2)),look=pg((.1,1.8,5.9)),fov=42,note='roof and near walls hidden'),wake=dict(at=pg((-1.2,.9,7.0)),look=pg((1.5,1.5,5.8)))),
      bones=dict(cradle='hips',rest='cabin'),
      gear=dict(ram='head',note='gear.glb node names say the bone after the @'))
    os.makedirs(OUT,exist_ok=True); json.dump(j,open(os.path.join(OUT,'house.json'),'w'),indent=1)
if __name__=='__main__': main()
