# export and page-like pictures in one turn in the line. blender ... --python first.py -- v=...
import sys, os, runpy; D_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D_)
runpy.run_path(D_ + '/export.py', run_name='__main__')
runpy.run_path(D_ + '/check.py', run_name='__main__')
