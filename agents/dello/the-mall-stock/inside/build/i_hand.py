# big pictures of the three finished people, to cut close looks from
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; import i_cafex
for id in ('cafe-guest-woman','cafe-guest-man','cafe-cook'):
    reset(); gpu(); stdmats(); obs=[o for o in THINGS[id][0]() if o.type=='MESH']; rk_materials(); shot(TMP+'/pp_'+id+'.jpg',obs,(-.45,-1.6,.18),.62,res=1700,samples=32)
print('BAD []')
