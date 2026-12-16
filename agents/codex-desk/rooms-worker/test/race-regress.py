"""Upstream scripts run in the isolated 91-file release fixture, never in race-team."""
import subprocess
import sys
from pathlib import Path
from time import monotonic

root=Path(__file__).resolve().parent/'output/last-light'
assert (root/'server.mjs').exists()
fail=[]
for test in sys.argv[1:]:
    name,*args=test.split()
    assert Path(name).name==name and name.endswith(('.mjs','.py'))
    cmd=['node'] if name.endswith('.mjs') else [sys.executable,'-B']
    started=monotonic()
    run=subprocess.run(cmd+['experiments/'+name]+args,cwd=root,capture_output=True,timeout=240)
    if run.returncode:
        fail.append(name)
        (root/'shots'/(name+'.err')).write_bytes(run.stderr[-3500:])
    print('PASS' if not run.returncode else 'HOLD',test,round(monotonic()-started,1),flush=True)
sys.exit(int(bool(fail)))
