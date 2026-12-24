"""Turns data/*.txt (one line per missing asset) into missing.json + MISSING.md. Reads the sources, changes nothing outside this folder.
Line: id|name|file#node or file::function|triangles key|R/W/X|kind|note ; v=a,b ; inside=key ; site=/x/
  triangles key: empty = read it from the model file, @x = counted by count_code_built.mjs, #ash:x = counted by count_ashgrove.mjs"""
import json, os, re, struct, sys, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__)); J = lambda *a: '/'.join(a).replace('\\', '/')
ROOTS = {'P:': 'C:/Users/lilli/Projects/', 'S:': 'C:/Users/lilli/Projects/heartbeat-observatory/', 'A:': 'C:/Users/lilli/AI-Shared/', 'K:': 'C:/Users/lilli/AI-Shared/projects/accumulation-sort/clones/'}
def ex(p):
    return ROOTS[p[:2]] + p[2:] if p[:2] in ROOTS else p
S, K = ROOTS['S:'], ROOTS['K:']
CODE = json.load(open(HERE + '/data/counts_code.json', encoding='utf8')); ASH = json.load(open(HERE + '/data/counts_ashgrove.json', encoding='utf8'))
OURS = 'Heartbeat Observatory'
AG = 'AI-Shared/AGENTS.md: "Public by default, CC0"; world3/roofs/README.md line 83: "Everything here is CC0 like the rest of the site."'
# key: maker, license, download, question (None / 'paperwork' / 'blocks'), evidence, credit
L = {
 'kingdom': (OURS, 'CC0 1.0', 'yes', None, 'lab/kingdom/assets/CREDITS.md: objects and clothing ours, bodies from MakeHuman (CC0), surfaces from Poly Haven (CC0)'),
 'road': (OURS, 'CC0 1.0', 'yes', None, 'same file and license as the Road vehicles already in the mall (stock/wheels.json, CC0 1.0); ' + AG),
 'lastlight': (OURS, 'CC0 1.0', 'yes', None, 'games/last-light/assets/CREDITS.md: cars, tracks and people made by us; Poly Haven and MakeHuman parts are CC0. Banner names were made up by us and not checked against real brands'),
 'turkey': (OURS, 'CC0 1.0', 'yes', None, 'games/turkey-trouble/README.md lines 37-57: models ours, surfaces Poly Haven (CC0)'),
 'cafe': (OURS, 'CC0 1.0', 'yes', None, 'games/corner-cafe/CREDITS.txt: Poly Haven and MakeHuman parts CC0, the rest original'),
 'polyhaven': ('Poly Haven', 'CC0 1.0', 'yes', None, 'Poly Haven publishes everything under CC0 (polyhaven.com/license); named in the project credits'),
 'town': (OURS, 'CC0 1.0', 'yes', None, 'engine/hub/assets/README.md: town made by our own Blender script; surfaces ambientCG (CC0); ' + AG),
 'world2': (OURS, 'CC0 1.0', 'yes', None, 'world2/assets/README.md (one ambientCG surface, CC0), everything else drawn in our code; ' + AG),
 'ashgrove': (OURS, 'CC0 1.0', 'yes', None, 'world3/roofs/README.md line 83: "Everything here is CC0 like the rest of the site."'),
 'cosmos': (OURS, 'CC0 1.0', 'yes', None, 'games/the-cosmos/docs/PROVENANCE.md: everything in src/ is original; ' + AG),
 'site': (OURS, 'CC0 1.0', 'yes', None, 'built in our own page code, no outside model files; ' + AG),
 'sol': ('GPT-5.6 Sol, for Heartbeat Observatory', 'our own work; the district charter says only Sol may change it', 'unknown', 'blocks', 'chat-neighborhood/README.md lines 13-29 (each model owns what it built). Show and credit Sol; ask before handing out copies'),
 'codex': ('Codex, for Heartbeat Observatory', 'CC0 1.0', 'yes', None, 'games/tidemark-72/credits.txt and games/prism-court/credits.txt: custom models by Codex, Poly Haven CC0 surfaces, "No game art or characters were imported."'),
 'osm': ('OpenStreetMap contributors and USGS, built by ' + OURS, 'ODbL 1.0 (map data), USGS public domain', 'no', 'blocks', 'realcity/README.md lines 70-75. Visiting it is fine with credit; handing out the data brings ODbL share-alike rules'),
 'loft': (OURS, 'CC0 1.0', 'yes', None, 'built completely by our script AI-Shared/projects/homes/blender/loft.py; ' + AG),
 'metahuman': ('Epic MetaHuman presets, dressed and set up by ' + OURS, 'MetaHuman license: use allowed, handing out the files not established', 'unknown', 'blocks', 'homes/people/people.json line 1: "Epic MetaHuman presets (usable in any engine since the 2025 MetaHuman licence change)"'),
 'bedroom': (OURS + ', from an AI-made video', 'license not established', 'unknown', 'blocks', 'lab/bedroom-unified/AI-README.md says the man is AI-generated and lists the source frames, but gives no license for the video'),
 'kenney': ('Kenney (kenney.nl)', 'CC0 1.0', 'yes', None, 'Projects/hb-render/ASSETS.md lines 61-71: Kenney kits, CC0; same maker and license as the toys already in the mall'),
 'tree': (OURS, 'CC0 1.0', 'yes', 'paperwork', 'built by our own scripts (Projects/netlify-unwrapped/tree/build/*.py) with Poly Haven CC0 surfaces (room.py lines 21 and 713); no LICENSE file in that project'),
 'hbcore': (OURS, 'CC0 1.0', 'yes', None, 'Projects/hb-core/LICENSE (CC0)'),
 'tv': (OURS, 'CC0 1.0', 'yes', 'paperwork', 'made by our own scripts (heartbeat-tv meshgen.py, necklace-unreal news_studio.py, necklace-film rusty_anchor.py); no LICENSE file in those projects'),
 'tessera': (OURS, 'CC0 1.0', 'yes', None, 'tessera-worldkit/LICENSE-ASSETS and README badge: assets CC0-1.0'),
 'pirate': ('Jaron Bragg', 'Public Domain', 'yes', None, 'Pirate World README line 102: "Public Domain - Build the future in public."'),
 'nblicense': ('Jaron Bragg, built with Grok 4.5', 'CC0 (assets), 0BSD (code)', 'yes', None, 'SYL-Neighborhood/README.md line 66'),
 'freenb': ('Jaron Bragg', 'our own work, no LICENSE file', 'unknown', 'blocks', 'README lines 16 and 42-44: plans drawn in code, picture sheet generated; no license written down'),
 'obi': ('Open Building Institute', 'CC BY-SA 4.0', 'yes', 'paperwork', 'The-Free-Online-Neighborhood-/README.md lines 42-44. Needs credit, and any changed copy must carry the same license'),
 'vibe': ('Jaron Bragg', 'license not chosen yet', 'unknown', 'blocks', 'README licensing note: "No project-wide license has been selected yet."; docs/ASSET_PROVENANCE.md says the shapes are original'),
 'presim': ('Jaron Bragg with Codex', 'CC0 1.0', 'yes', 'paperwork', 'President-Sim/README.md line 44: "original procedural geometry"; on our site; no LICENSE file for the shapes'),
 'museum': ('ten AIs, one street each (the file name says which), for ' + OURS, 'CC0 1.0', 'yes', None, 'museum/index.html line 38: "Built by Heartbeat Observatory."; ' + AG),
 'rustfall': ('Jaron Bragg', 'shapes are our own work; license not established for four of the five picture sheets they wear', 'unknown', 'blocks', 'rustfall ROADMAP.md lines 7-22 and assets/atlases/ATLAS_INDUSTRIAL_SOURCES.json prove the industrial sheet is ambientCG CC0; the metal, terrain, structure and creature sheets have no source note. Repainting with Mall surfaces clears it'),
 'makehuman': ('MakeHuman community', 'CC0 1.0', 'yes', None, 'games/last-light/assets/CREDITS.md line 34: MakeHuman system assets pack, CC0'),
 'touch': (OURS + ' (Codex)', 'CC0 1.0', 'yes', 'paperwork', 'Projects/astra-touch-episode/work/CREDITS.md: pail and shapes made for the episode, wood from Poly Haven (CC0); scene paintings are AI-made, so keep them out of the download'),
}
MAKER = {'rustfall': 'Jaron Bragg', 'fable-survival': 'Claude Fable 5, for Jaron Bragg', 'rift-clash': 'Jaron Bragg', 'robot-evolution-lab': 'Jaron Bragg', 'the-necklace-show': 'Kimi K3 and the team, for Jaron Bragg'}
README = {'Air-Vehicles-': 'line 3: "original, non-weaponized aircraft visualisation"', 'origin-works': 'lines 31-34: "/src generates every object from those numbers"; sources listed in SOURCES.md', 'Circuit-Sim-3D-Mobile-Lab-v2': 'line 3: procedural scene; outside licenses in vendor/licenses/', 'the-necklace-show': 'lines 56-97: made from one prompt, CC0 surfaces with checksums'}
SITEG = {'rustfall': 'served on our site (games/rustfall); the repo has no LICENSE file or credits page, and its picture sheets have no source note', 'fable-survival': 'served on our site (games/fable-survival), commits by Claude Fable 5; no LICENSE file', 'rift-clash': 'README lines 9-10: "generated at runtime", "no binary art"; served on our site; no LICENSE file', 'robot-evolution-lab': 'README lines 28-38: Poly Haven CC0 surfaces, model "original project work"; served on our site; no LICENSE file'}
def lic(key):
    if key in L: m, l, d, q, e = L[key]; return dict(maker=m, license=l, download=d, license_question=q, license_evidence=e)
    kind, repo = key.split(':', 1)
    if kind in ('cc0repo', 'mitrepo'):
        f = K + repo + '/LICENSE'; t = open(f, encoding='utf8', errors='ignore').read(400); want = 'CC0' if kind == 'cc0repo' else 'MIT'
        assert want in t or ('Creative Commons' in t and want == 'CC0') or 'MIT License' in t, (repo, t[:80])
        return dict(maker='Jaron Bragg', license='CC0 1.0' if want == 'CC0' else 'MIT (keep the notice)', download='yes', license_question=None, license_evidence=repo + '/LICENSE (' + want + ')')
    if kind == 'sitegame': return dict(maker=MAKER[repo], license='CC0 1.0', download='yes', license_question='paperwork', license_evidence=SITEG[repo] + '; site rule: ' + AG)
    if kind == 'readme': return dict(maker=MAKER.get(repo, 'Jaron Bragg'), license='our own work, no LICENSE file yet', download='yes', license_question='paperwork', license_evidence=repo + '/README.md ' + README[repo])
    if kind == 'none': return dict(maker='Jaron Bragg (by the repo)', license='license not established', download='unknown', license_question='blocks', license_evidence=repo + ': no LICENSE file, no credits and no license line in the repo')
    raise KeyError(key)
def head(p):
    if p.endswith('.gltf'): return json.load(open(p, encoding='utf8'))
    with open(p, 'rb') as f:
        f.read(12); n, _ = struct.unpack('<II', f.read(8)); return json.loads(f.read(n))
cache = {}
def tris(p, node=None):
    j = cache.get(p) or cache.setdefault(p, head(p)); A = j.get('accessors', []); N = j['nodes']
    mt = lambda m: sum((A[q['indices']]['count'] if 'indices' in q else A[q['attributes']['POSITION']]['count']) // 3 for q in j['meshes'][m]['primitives'] if q.get('mode', 4) == 4)
    tot = lambda i: (mt(N[i]['mesh']) if 'mesh' in N[i] else 0) + sum(tot(c) for c in N[i].get('children', []))
    if node:
        hit = [i for i, n in enumerate(N) if n.get('name') == node]
        if not hit: raise ValueError('no node %s in %s' % (node, p))
        return tot(hit[0])
    return sum(tot(r) for r in j['scenes'][j.get('scene', 0)]['nodes'])
def fsize(p):
    if p.endswith('.gltf'):
        d = os.path.dirname(p); return sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs) if 'modkit' not in p.lower() and 'GLTF' not in p else os.path.getsize(p)
    return os.path.getsize(p)
QN = {'R': 'ready', 'W': 'needs work', 'X': 'too rough, rebuild'}
items, errs = [], []; world = None
for fn in sorted(glob.glob(HERE + '/data/[0-9]_*.txt')):
    for ln, line in enumerate(open(fn, encoding='utf8'), 1):
        line = line.rstrip('\n')
        if not line.strip(): continue
        if line.startswith('@world'):
            a = [x.strip() for x in line[7:].split(' | ')]; world, site, lk, base = a; tex = ''; continue
        if line.startswith('~'):
            k, v = line[1:].split('=', 1)
            if k == 'tex': tex = v
            elif k == 'lic': lk = v
            elif k == 'file': base = v
            continue
        f = line.split('|')
        try:
            if len(f) == 7: id_, name, src, tk, q, kind, note = f
            elif len(f) == 8: id_, name, src, fnm, tk, q, kind, note = f; src += '::' + fnm
            else: raise ValueError('%d fields' % len(f))
            parts = [p.strip() for p in note.split(' ; ')]; ext = dict(p.split('=', 1) for p in parts[1:] if '=' in p); note = parts[0]
            if note.startswith('; '): ext.update([note[2:].split('=', 1)]); note = ''
            p, node, func = src, None, None
            if '::' in p: p, func = p.split('::')
            elif '#' in p: p, node = p.split('#')
            path = ex(base + p); path = path if p else path.rstrip('/') if not re.search(r'\.\w+$', path) else path
            if p in ('src',) and not os.path.exists(path): path = ex(base).rstrip('/')
            if not os.path.exists(path):
                g = glob.glob(os.path.dirname(ex(base).rstrip('/') + '/x') + '/**/' + os.path.basename(p), recursive=True); g = [x for x in g if 'node_modules' not in x]
                if len(g) >= 1: path = g[0].replace('\\', '/')
                else: raise ValueError('no file ' + path)
            if os.path.isdir(path) and func:
                nm = func.split('.')[-1]; hits = []
                for r, ds, fs in os.walk(path):
                    ds[:] = [d for d in ds if d not in ('node_modules', '.git', 'dist', 'vendor', 'mobile')]
                    for x in fs:
                        if x.endswith(('.js', '.ts', '.tsx', '.mjs', '.html')) and re.search(r'(function|const|class)\s+' + re.escape(nm) + r'\b', open(os.path.join(r, x), encoding='utf8', errors='ignore').read()): hits.append(os.path.join(r, x).replace('\\', '/'))
                if not hits: raise ValueError('function %s not found under %s' % (nm, path))
                path = hits[0]
            line_no = alt = None
            if func:
                nm = func.split('.')[-1]; pat = re.compile(r'(function\*?|const|class|let)\s+' + re.escape(nm) + r'\b|\b\w+\.' + re.escape(nm) + r'\s*=|^\s+(private |public )?' + re.escape(nm) + r'\s*\(.*\{|\b' + re.escape(nm) + r'\s*:\s*(function|\()|\b' + re.escape(nm) + r'\s*=\s*\(')
                for i, t in enumerate(open(path, encoding='utf8', errors='ignore'), 1):
                    if pat.search(t): line_no = i; break
                line_no = line_no or alt
                if not line_no: raise ValueError('function %s not in %s' % (nm, path))
            model = path.lower().endswith(('.glb', '.gltf')); t = None; how = None
            if tk.startswith('@'): t = CODE[tk[1:]]['tris']; how = 'counted by running the game\'s own builder without a screen'
            elif tk.startswith('#ash:'): t = ASH[tk[5:]]; how = 'counted by running the town\'s own builder without a screen'
            elif tk.startswith('='): t = int(tk[1:]); how = 'highest of the detail levels stored in the file'
            elif path.endswith('.obj') and os.path.getsize(path) < 2e7: t = sum(len(l.split()) - 3 for l in open(path, encoding='utf8', errors='ignore') if l.startswith('f ')); how = 'faces counted in the file'
            elif model: t = tris(path, node); how = 'read from the model file'
            else: how = 'built in code, not counted' if not path.lower().endswith(('.blend', '.uasset', '.bin', '.fbx', '.obj')) else 'needs its own program to count'
            it = dict(id=id_, name=name, world=world, site_path=ext.get('site', site if site.startswith('/') and ' ' not in site else '/news/' if site.startswith('/news') else None), where_live=site, kind='world, not an item' if kind == 'world' else kind,
                      file=path, node=node, function=func, line=line_no, source_type='model file' if model or path.endswith(('.blend', '.uasset', '.bin', '.fbx', '.obj')) else 'built in code',
                      triangles=t, triangles_note=how, file_size_kb=round(fsize(path) / 1024) if (model or path.endswith(('.blend', '.bin', '.uasset', '.fbx', '.obj'))) else None, surface=tex, textured=not re.match(r'(plain|coloured|flat|cloth and skin|Unreal|printed)', tex), **lic(lk), quality=QN[q], note=note)
            if node and model: it['file_size_note'] = 'size of the whole file this piece sits in'
            if 'inside' in ext: it['triangles_inside'] = CODE[ext['inside']]['tris']
            if 'v' in ext:
                it['variants'] = [x.strip() for x in ext['v'].split(',')]
                if kind == 'world' and it['variants'][0].endswith('.glb'):
                    ps = [os.path.dirname(path) + '/' + x for x in it['variants']]; it['triangles'] = sum(tris(x) for x in ps); it['file_size_kb'] = round(sum(map(fsize, ps)) / 1024); it['triangles_note'] = 'all listed files together'
            heavy = 15000 if kind != 'world' else 10**9
            if t and t > heavy and q == 'R': it['quality'] = QN['W']; it['note'] = (note + '; ' if note else '') + 'slim to 14,000 triangles or less'
            it['quality_basis'] = 'triangles and surfaces read from the file or counted' if it['triangles'] else 'from reading the code only: not counted, not looked at on a screen'
            items.append(it)
        except Exception as e: errs.append('%s:%d %s -> %s: %s' % (os.path.basename(fn), ln, line[:50], type(e).__name__, str(e)[:170]))
mall = {i['id'] for i in json.load(open('C:/Users/lilli/AI-Shared/agents/dello/the-mall/site/mall/assets/stock.json', encoding='utf8'))['items']}
ids = [i['id'] for i in items]
for d, c in collections.Counter(ids).items():
    if c > 1: errs.append('double id ' + d)
errs += ['id already in mall: ' + i for i in ids if i in mall]
if errs: print('\n'.join(errs)); print(len(items), 'ok,', len(errs), 'problems')
if __name__ == '__main__' and not errs:
    import write_md; write_md.write(items, HERE, len(mall))
