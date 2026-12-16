from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from hashlib import sha256
import json
root=Path(__file__).resolve().parent.parent
def make(name,items):
 dst=root/name
 with ZipFile(dst,'w',compression=ZIP_DEFLATED,compresslevel=7) as z:
  for f in sorted(set(items)):
   path=(root/f).resolve()
   assert path.is_file() and path.is_relative_to(root)
   z.write(path,f)
 with ZipFile(dst) as z:
  assert len(z.namelist())==len(set(items)) and z.testzip() is None
  for path in z.namelist():
   assert sha256(z.read(path)).digest()==sha256((root/path).read_bytes()).digest()
 print(name,len(set(items)),dst.stat().st_size,sha256(dst.read_bytes()).hexdigest()[:16])
client=[f.relative_to(root).as_posix() for f in (root/'public').rglob('*') if f.is_file()]
assert 'public/preview.js' not in client and 'public/preview.html' not in client
assert not any('/.' in f for f in client)
assert b'window.testing' not in (root/'public/game.js').read_bytes()
assert b'window.testing' not in (root/'Tidemark-72.html').read_bytes()
assert all((root/f).read_bytes()==(root/'public/index.html').read_bytes() for f in client if f.endswith('/index.html'))
assert len([f for f in client if f.endswith('index.html')])==29
assert len([f for f in client if f.startswith('public/assets/')])==13
print('site bytes',sum((root/p).stat().st_size for p in client))
src=['package.json','package-lock.json','README.md','PLAN.md','build.mjs','crew.js','forge.js','hall.js','hands.js','main.js','network.js','stage.js','visual.js','ws-LICENSE.txt','server.mjs','agent.mjs','.gitignore']
evidence=['qa/'+n for n in ['serve.py','endurance.py','airplane.py','friends.py','modes.py','replay.py','promo.py','shots.py','touch.py','ferry.py','agent.mjs','rules.mjs','rooms.mjs','run-host.mjs','rules.log','endurance.json','package.py']]
shots=['studio-menu-390','studio-credits-390','studio-pause-390','studio-clip','r4-menu','r4-tall','r4-opening','r4-busy','r4-small','d3-modes','d3-rooms','d3-sides','d3-west','d3-east','d3-swap','dm3-west','cq0-sides','cq0-east','br2-boarding','br2-coast','br2-late','v5-3-run','v5-2-spawn','final-two','final-left','final-clay','final-flat','endurance']
shots+=['finaloff-'+b+'-'+str(i) for b in ['webkit','chromium'] for i in range(4)]
make('Tidemark-72-site.zip',client)
make('Tidemark-72-review.zip',client+src+evidence+['Tidemark-72.html','Tidemark-72.mp4']+['shots/'+s+'.png' for s in shots])
