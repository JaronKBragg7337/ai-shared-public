# The Road's third white oak, made the same way as the first two (motors/build/m_trees.py, only read), but written to this folder
import sys,os; sys.dont_write_bytecode=True
H=os.path.dirname(os.path.abspath(__file__)); M=os.path.dirname(os.path.dirname(H))+'/motors/build'; sys.path[:]=[p for p in sys.path if os.path.abspath(p or '.')!=H]; sys.path.insert(0,M)
import shelf; R=os.path.dirname(H).replace('\\','/'); shelf.SITE=R+'/site/mall/'; shelf.META=R+'/build/meta/'
import m_trees as t; from w_common import run
run({'road-white-oak-short':t.tree('tree2',1/12,3.6,view=(-.9,-1.5,.35))})
