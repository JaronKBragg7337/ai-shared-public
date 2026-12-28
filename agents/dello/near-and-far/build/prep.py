"""Step 1 of a day: everything the writer may use, in one file.   python prep.py <date> <work folder>
   From watch/local/<date>.json (four towns, only school = ok) and watch/wire/<date>.md (headlines that pass the same school-safe filter)."""
import json, os, re, sys, glob, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D, W = sys.argv[1], sys.argv[2]; os.makedirs(W, exist_ok=True); WATCH = 'C:/Users/lilli/Projects/watch'
sys.path.insert(0, WATCH + '/collectors'); import local_desk as LD
L = json.load(open('%s/local/%s.json' % (WATCH, D), encoding='utf8')); o = ['# Materials for %s' % D, 'Collected %s. Headlines are leads, not facts: open the page before you use anything.' % L['made'], '']
down = [(f['town'], f['feed'], f['kind']) for f in L['feeds'] if not f['ok']]
o += ['## Feeds that were down this morning', *(['- %s: %s (%s)' % x for x in down] or ['- none'])]; json.dump([dict(town=t.split(',')[0], feed=f, kind=k) for t, f, k in down], open(W + '/down.json', 'w'))
for t in L['towns']:
    o += ['', '## %s' % t['town'], '### Weather: National Weather Service, source page %s' % t['weather'].get('link', ''), *['- %s (%s): %s F, %s' % (f['name'], f['start'][:10], f['temperature'], f['detail']) for f in t['weather'].get('forecast', [])]]
    o += ['- ALERT: ' + (a.get('headline') or a.get('event') or str(a)[:200]) for a in t['weather'].get('alerts', [])]
    ok = [x for x in t['news'] if x['school'] == 'ok' and x.get('about_town')]; rest = [x for x in t['news'] if x['school'] == 'ok' and not x.get('about_town')]
    o += ['### News about the town', *['- %s | %s | %s | %s' % (x['title'], x['source'], x['time'][:16], x['link'] if 'news.google' not in x['link'] else 'search for the page') for x in ok[:26]]]
    if len(ok) < 12: o += ['### Nearby or unsure (read first)', *['- %s | %s | %s | %s' % (x['title'], x['source'], x['time'][:16], x['link'] if 'news.google' not in x['link'] else 'search for the page') for x in rest[:14]]]
    ev = [x for x in t.get('events', []) if x.get('school', 'ok') == 'ok']; o += ['### Events', *(['- %s | %s | %s | %s' % (x['title'], x.get('source', ''), str(x.get('time', x.get('start', '')))[:16], x.get('link', '')) for x in ev[:14]] or ['- none listed'])]
o += ['', '## Good news, science and nature leads', *['- [%s] %s | %s | %s' % (x['category'], x['title'], x['source'], x['link'] if 'news.google' not in x['link'] else 'search for the page') for x in L['good_news']]]
seen = set(); far = []
for back in (0, 1):          # the wire's headlines, today first, only what the school-safe filter lets through
    from datetime import date, timedelta; q = '%s/wire/%s.md' % (WATCH, (date.fromisoformat(D) - timedelta(back)).isoformat())
    if not os.path.exists(q): continue
    for ln in open(q, encoding='utf8'):
        m = re.match(r'- \[[^\]]*\] \[(\w+)\] (?:\[[^\]]*\] )*(.+?) — (.+?) — (https?://\S+)', ln)
        if not m or 'Stock Price' in ln: continue
        ti = m[2].strip(); k = re.sub(r'\W', '', ti.lower())[:60]
        if k in seen or not re.search('[a-z]{3}', ti): continue
        seen.add(k); r = LD.label(ti); r = r if isinstance(r, tuple) else (r, '')
        if r[0] == 'ok': far.append('- %s | %s | %s' % (ti, m[3], m[4] if 'news.google' not in m[4] else 'search for the page'))
o += ['', '## The wide world: headlines that passed the word filter (still read each one first)', *far[:110]]
old = sorted(glob.glob(R + '/show/20*.json'))[-7:]; o += ['', '## Already aired in the last days (do not repeat unless something is new)']
for f in old:
    d = json.load(open(f, encoding='utf8'))
    if d['date'] >= D: continue
    o += ['- %s: %s' % (d['date'], s['title'] + ' (' + (s['sources'][0]['url'] if s['sources'] else '') + ')') for s in d['segments'] if s['part'] not in ('open', 'weather', 'check', 'talk', 'close')]
fx = R + '/show/corrections.json'; c = [x for x in (json.load(open(fx, encoding='utf8')) if os.path.exists(fx) else []) if not x.get('aired') or x['aired'] == D]; o += ['', '## Corrections to read on air today', *(['- %s' % x['text'] for x in c] or ['- none'])]
n = json.loads(subprocess.run(['node', '-e', "import('./scenes.mjs').then(m=>console.log(JSON.stringify(m.names())))"], cwd=R + '/build', capture_output=True, text=True, creationflags=0x08000000).stdout)
o += ['', '## Pictures you can ask for', 'places: ' + ', '.join(n['places']), 'things: ' + ', '.join(n['things']), 'extra: ' + ', '.join(n['extras']), 'ground: ' + ', '.join(n['grounds'])]; json.dump(n, open(W + '/names.json', 'w'))
open(W + '/materials.md', 'w', encoding='utf8').write('\n'.join(o) + '\n'); open(W + '/WRITER.md', 'w', encoding='utf8').write(open(R + '/show/WRITER.md', encoding='utf8').read()); print('materials: %d lines, %d wide-world leads, feeds down: %d' % (len(o), len(far), len(down)))
