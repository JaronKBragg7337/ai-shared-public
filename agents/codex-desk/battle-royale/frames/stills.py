from pathlib import Path
from math import pi
import sys
path=Path(__file__).resolve().parent
for name in ['studio','crew','district']:
 exec((path/(name+'.py')).read_text(encoding='utf-8'))
light((-5,-2,5.6),(0,0,0),4.2,4,'ffcd9e','SUN')
light((1.55,-1.6,3.28),(-.5,0,1.35),86,2.5,'cde4ff')
light((-2.1,1.6,2.66),(-.5,0,1.36),330,1.24,'ffb762')
light((2.4,.8,1.46),(-.45,0,1.39),93,1.9,'8addff')
if 'crew' in sys.argv:
 crew((-.46,0,0),.55)
 kite((.381,-.073,1.462),-.38,.91)
 box((0,1,-.125),(14,11,.25),wet)
 box((0,3,2.4),(12,.32,5.2),ash)
 wallmark(.19,2.665,1.992,3.92)
 pipewall(2,2.54,0,3.87);pipewall(-3.4,2.54,0,3.87)
 for i in [-1,1]:
  fan(i*1.52,2.36,2.37,.41);shutters(i*4.27,2.82,1.53,1.44,3.2)
  box((i*1.09,.93,1.49),(.048,.067,2.19),teal if i>0 else lit)
  for j in range(4):box((i*.98,1.87,1.21+j*.14),(.283,.078,.068),ink)
 light((-.18,1.1,2.49),(.28,2.8,1.68),134,1.43,'ffc27e')
 shoot('01-crew',(.27,-2.96,1.55),(-.1,0,1.436),51,4.1,(-.22,-.095,1.41))
else:
 floodgate()
 mist()
 crew((-.89,.37,0),pi+.21)
 crew((1.52,7.21,1.389),pi-.31,tarp,'24',False)
 kite((.915,1.62,1.71),-1.8,1.14)
 kite((-1.7,7.82,2.42),1.25,.93,blaze)
 if 'cross' in sys.argv:shoot('02-crossing',(-.33,-1.62,1.685),(-.04,8.67,2.58),21,6.4,(-.51,1.35,1.35))
 if 'air' in sys.argv:
  nw.nodes['Background'].inputs[1].default_value=.84
  shoot('03-district',(-8.9,-12.7,11),(1,13.52,5.26),24,0)
