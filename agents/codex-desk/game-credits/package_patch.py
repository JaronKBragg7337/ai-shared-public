"""Pack only the web deployment files. No raw captures or test bundles."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

here=Path(__file__).resolve().parent
patch=here/"patch"
files=[p for p in patch.rglob("*") if p.is_file()]
assert len(files)==36
for slug,count in [("prism-court",1),("tidemark-72",29)]:
    folder=patch/"games"/slug
    entry=(folder/"index.html").read_bytes()
    pages=list(folder.rglob("index.html"))
    assert len(pages)==count and all(p.read_bytes()==entry for p in pages)
    for term in ["match-host","Jaron K. Bragg","Heartbeat Observatory LLC","Fort Wayne, Indiana",
                 "Codex","Claude","Poly Haven","https://heartbeatobservatory.com/"]:
        assert term.encode() in entry
    assert b".studio-link" in (folder/"style.css").read_bytes()
    assert b"Jaron K. Bragg" in (folder/"credits.txt").read_bytes()
    js=(folder/"game.js").read_bytes()
    assert b"match-host" in js and b"studioLink" in js and b"creditRoll" in js
    assert b"window.testing" not in js and b"window.sampleEnd" not in js
archive=here/"game-credits-site.zip"
with ZipFile(archive,"w",ZIP_DEFLATED,compresslevel=7) as z:
    for p in sorted(files):
        assert p.name in {"index.html","game.js","style.css","credits.txt"}
        z.write(p,p.relative_to(patch).as_posix())
with ZipFile(archive) as z:
    assert len(z.namelist())==36 and z.testzip() is None
    assert all(z.read(n)==(patch/n).read_bytes() for n in z.namelist())
print("PASS",archive.name,len(files),"files",archive.stat().st_size,"bytes")
