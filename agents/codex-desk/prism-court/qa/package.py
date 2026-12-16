import hashlib,zipfile
from pathlib import Path
files=list(Path('public').rglob('*'))+list(Path('qa').glob('*.py'))+list(Path('qa').glob('*.test.mjs'))
files += [Path(name) for name in ('README.md','PLAN.md','build.mjs','main.js','model.js','view.js','court.js','package.json','package-lock.json','server.mjs','ws-LICENSE.txt','Prism-Court.html','Prism-Court.mp4','qa/endurance-result.json')]
files += [Path('shots',name+'.png') for name in ('final-menu','final-390','final-lit','low-live','far-angle','studio-menu-390','studio-credits-390','studio-pause-390','studio-clip')]
dest=Path('Prism-Court-review.zip')
files=sorted(f for f in files if not f.is_dir() and f.name!='probe.py')
assert all(f.exists() for f in files)
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in files:z.write(f,'prism-court/'+f.as_posix())
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 for f in files:
  assert z.read('prism-court/'+f.as_posix())==f.read_bytes()
 print('Package verified',len(z.namelist()),'files',dest.stat().st_size,'bytes')
