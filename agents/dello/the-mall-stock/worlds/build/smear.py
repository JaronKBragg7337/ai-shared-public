# smear check on named finished files, read-only use of the mall's own checker: python smear.py a.glb b.glb
import sys,importlib.util as u
s=u.spec_from_file_location('st','C:/Users/lilli/AI-Shared/agents/dello/the-mall-next/build/stretch.py'); sys.dont_write_bytecode=True; m=u.module_from_spec(s); s.loader.exec_module(m)
for f in sys.argv[1:]: r=m.one(f); print(r, '' if not r or r[1]<=1.5 else '<-- OVER 1.5')
