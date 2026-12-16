"""Write the three site files and a Worker-only diff. Validate the diff against its base."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from tempfile import TemporaryDirectory
import difflib
import subprocess

root=Path(__file__).resolve().parents[1]
folder=root/'race-patch'
src=folder/'games/last-light'
files=sorted(p for p in src.rglob('*') if p.is_file())
assert [f.name for f in files]==['drive.mjs','index.html','net.mjs']
assert b'match-host' in (src/'index.html').read_bytes() and b'https://' in (src/'index.html').read_bytes()
assert b'canRejoin' in (src/'drive.mjs').read_bytes()
assert (src/'net.mjs').read_text(encoding='utf8')==(root/'clients/last-light-net.mjs').read_text(encoding='utf8')
archive=folder/'last-light-pages.zip'
with ZipFile(archive,'w',ZIP_DEFLATED) as out:
    for f in files:out.write(f,f.relative_to(folder).as_posix())
with ZipFile(archive) as zipped:
    assert zipped.testzip() is None
    for n in zipped.namelist():assert zipped.read(n)==(folder/n).read_bytes()

base=['src/index.js','wrangler.toml','test/worker.mjs']
added=['src/race-hub.js']+sorted(f.relative_to(root).as_posix()
                              for f in (root/'src/last-light').rglob('*') if f.is_file())
assert len(added)==10
def clean(b):
    return b.decode('utf8').replace('\r\n','\n')
def diff(name,old,new):
    a,b='a/'+name,'b/'+name
    result=['diff --git '+a+' '+b+'\n']
    if old is None:result+=['new file mode 100644\n']
    lines=difflib.unified_diff((old or '').splitlines(True),new.splitlines(True),
                               a if old is not None else '/dev/null',b)
    for line in lines:
        result.append(line)
        if not line.endswith('\n'):result.append('\n\\ No newline at end of file\n')
    return ''.join(result)

patch=folder/'last-light-worker.patch'
with TemporaryDirectory(prefix='last-light-patch-') as tmp:
    fixture=Path(tmp)
    changes=[]
    for name in base+added:
        old=None
        if name in base:
            old=clean(subprocess.check_output(['git','show','6364fe54:agents/codex-desk/rooms-worker/'+name],
                                              cwd=root,stderr=subprocess.DEVNULL))
            assert 'RaceHub' not in old,'Use the unmodified v1 base.'
            dest=fixture/name
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(old.encode('utf8'))
        changes.append(diff(name,old,clean((root/name).read_bytes())))
    patch.write_bytes(''.join(changes).encode('utf8'))
    subprocess.run(['git','apply','--check',str(patch)],cwd=tmp,check=True)
    subprocess.run(['git','apply','--whitespace=nowarn',str(patch)],cwd=tmp,check=True)
    for name in base+added:
        assert clean((fixture/name).read_bytes())==clean((root/name).read_bytes()),name
print('PASS three-file page ZIP and 13-file Worker diff, applied and compared in an empty temporary checkout')
