# one-off: does the script step work when Windows starts it by itself? Writes a second script for 12/27, keeps it as out/trial.json, puts the aired one back
import sys, os, shutil, json; B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); os.chdir(B); sys.argv = ['daily.py', '2026-12-27', '--now', '--no-push']; import daily as d; W = os.environ['TEMP'] + '/near-and-far/trial'; A = d.R + '/show/2026-12-27.json'; keep = d.R + '/out/2026-12-27/aired.json'
os.replace(A, d.R + '/out/2026-12-27/aside.json')
try:
    d.step('trial materials', [d.PY, 'prep.py', '2026-12-27', W], 3); d.step('trial script', [d.PY, '-u', 'write.py', '2026-12-27', W], 60); shutil.copy2(A, d.R + '/out/trial.json'); d.log('TRIAL OK')
except Exception as e: d.log('TRIAL STOPPED', e)
finally: shutil.copy2(keep, A)
