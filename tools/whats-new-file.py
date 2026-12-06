"""whats-new-file.py - files a scout's reply as its note (used by tools/whats-new.sh, 12/5/2026).
  python tools/whats-new-file.py <reply file> <note path> text|json
Keeps the reply from its first "BUZZ:" line on (an AI often writes a line of preamble first). If there is no BUZZ line,
it adds "BUZZ: none" on top, so a note never buzzes by accident. json = Grok's --output-format json (the "text" field).
Exit 1 = nothing usable, no note written.
"""
import json, sys

src, dest, mode = sys.argv[1:4]
try:
    t = open(src, encoding="utf-8", errors="replace").read()
    if mode == "json":
        t = json.loads(t).get("text") or ""
except Exception:
    sys.exit(1)
if not t.strip():
    sys.exit(1)
lines = t.replace("\r\n", "\n").split("\n")
i = next((k for k, l in enumerate(lines) if l.strip().startswith("BUZZ:")), None)
body = "\n".join(l if k != i else l.strip() for k, l in enumerate(lines))
body = "\n".join(body.split("\n")[i:]) if i is not None else "BUZZ: none\n\n" + t
with open(dest, "w", encoding="utf-8", newline="\n") as f:
    f.write(body.strip() + "\n")
