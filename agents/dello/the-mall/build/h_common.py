# shared by the h_*.py scripts (helper "home"): pull files out of the site repo read-only, contact sheets
import os,sys,subprocess,json,time
os.environ.setdefault('MALL_TMP','C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/mall_home')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shelf import *
REPO='C:/Users/lilli/Projects/heartbeat-observatory'; SRC=os.environ['MALL_TMP']+'/src/'
_LS=None
def ls(prefix):
    global _LS
    if _LS is None: _LS=subprocess.run(['git','-C',REPO,'ls-tree','-r','origin/main','--name-only'],capture_output=True,text=True,check=True).stdout.split('\n')
    return [p for p in _LS if p.startswith(prefix)]
def pull(path):
    f=SRC+path
    if not os.path.exists(f):
        os.makedirs(os.path.dirname(f),exist_ok=True)
        data=subprocess.run(['git','-C',REPO,'show','origin/main:'+path],capture_output=True,check=True).stdout; open(f,'wb').write(data)
    return f
