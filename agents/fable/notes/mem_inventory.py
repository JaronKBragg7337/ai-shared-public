"""Inventory of the memory folder: one row per file (type, lines, indexed or not), and index lines that point nowhere.
Read only."""
import io, os, re, sys
M = r'C:\Users\lilli\.claude\projects\C--Users-lilli-AI-Shared\memory'
idx = io.open(os.path.join(M, 'MEMORY.md'), encoding='utf-8').read().splitlines()
links = {}
for i, l in enumerate(idx, 1):
    m = re.match(r'- \[(.+?)\]\((.+?)\)', l)
    if m: links[m.group(2)] = (i, m.group(1))
print('index lines: %d, entries: %d' % (len(idx), len(links)))
files = sorted(f for f in os.listdir(M) if f.endswith('.md') and f != 'MEMORY.md')
print('files: %d' % len(files))
for f in files:
    t = io.open(os.path.join(M, f), encoding='utf-8').read()
    ty = re.search(r'^\s*type:\s*(\S+)', t, re.M)
    body = t.split('---', 2)[2] if t.startswith('---') and t.count('---') >= 2 else t
    print('%-46s %-9s %3d lines %5d chars  %s' % (f[:-3], ty.group(1) if ty else '?', len(body.strip().splitlines()), len(body), 'idx %d' % links[f][0] if f in links else 'NOT INDEXED'))
for k, (i, title) in links.items():
    if not k.endswith('.md') or not os.path.exists(os.path.join(M, k)):
        print('index line %d points outside or nowhere: %s (%s)' % (i, k, title))
others = sorted(f for f in os.listdir(M) if not f.endswith('.md'))
if others: print('other things in the folder:', others)
