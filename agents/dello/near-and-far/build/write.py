"""Steps 2 and 3 of a day: Sonnet 5.6 writes the script, this file checks everything a machine can check, and a different company's AI (Codex Luna)
reads it like a careful teacher with the sources in hand. Problems go back to the writer once or twice. A story that still has a problem is cut.
   python write.py <date> <work folder>          -> show/<date>.json and exit 0, or exit 1 and nothing is made that day
   python write.py <date> <work folder> --check  -> only the machine checks on show/<date>.json"""
import json, os, re, sys, time, html, subprocess, urllib.request, concurrent.futures as cf
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D, W = sys.argv[1], sys.argv[2]; F = W + '/%s.json' % D
sys.path.insert(0, 'C:/Users/lilli/AI-Shared/tools'); import team_ask as TA          # runs the other AIs and handles their sign-ins itself
NAMES = json.load(open(W + '/names.json')); DOWN = json.load(open(W + '/down.json')); T0 = time.time()
say = lambda *a: print('%5.0f s ' % (time.time() - T0), *a, flush=True)
ORDER = ['open', 'weather', 'fortwayne', 'wabash', 'clinton', 'austin', 'good', 'science', 'science2', 'animals', 'world', 'check', 'talk', 'close']; NEAR = dict(fortwayne='Fort Wayne', wabash='Wabash', clinton='Clinton', austin='Austin'); PART = dict(open='open', weather='weather', good='good', science='science', science2='science', animals='animals', world='world', check='check', talk='talk', close='close', **{k: 'near' for k in NEAR}); MUST = ['open', 'weather', 'close']
HARD = re.compile(r"\b(kill\w*|murder\w*|shoot(ing|er)s?|shot dead|gun(s|fire|man|men)?|rifle|bomb\w*|missile\w*|air ?strike\w*|war(s|time)?|warfare|troops|terror\w*|hostage\w*|suicid\w*|rape\w*|sexual\w*|assault\w*|stab(bed|bing)|abus(e|ed|ive)|corpse|bloody|cocaine|opioid\w*|marijuana|cannabis|beer|wine|liquor|vodka|whiskey|casino\w*|gambl\w*|porn\w*|nude|damn|hell|crap|kids|alien(s)?|vex|robot (host|anchor)s?|heartbeat news|stay tuned|after the break|sponsor\w*)\b", re.I)          # never on this show
SOFT = re.compile(r"\b(dead|death\w*|die[ds]?|dying|injur\w*|wound\w*|victim\w*|arrest\w*|police|crash\w*|disease\w*|cancer|weapon\w*|attack\w*|threat\w*|crisis|lawsuit\w*|trump|democrat\w*|republican\w*|drug\w*|alcohol|fatal\w*|grief|funeral)\b", re.I)          # the teacher looks at each of these
WHY = re.compile(r"(why (these|those|our) (four )?towns|because (we|our|the show|someone)[^.]{0,40}(live|lives|lived|grew up|from)[^.]{0,20}(there|here)|our home ?towns?|family in)", re.I)

def fetch(u):
    try:
        q = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (compatible; near-and-far/1.0)', 'Accept': 'text/html,application/json;q=0.9,*/*;q=0.5'})
        with urllib.request.urlopen(q, timeout=25) as r: b = r.read(1500000); c = r.status
        t = b.decode('utf8', 'replace'); t = re.sub(r'(?is)<(script|style|noscript|svg|nav|footer)\b.*?</\1>', ' ', t); t = html.unescape(re.sub(r'(?s)<[^>]+>', ' ', t)); return c, re.sub(r'\s+', ' ', t).strip()
    except urllib.error.HTTPError as e: return e.code, ''
    except Exception as e: return 0, str(e)[:80]
PAGES = {}
def pages(S):
    want = sorted({x['url'] for s in S['segments'] for x in s.get('sources', []) if x.get('url', '').startswith('http')} - set(PAGES))
    with cf.ThreadPoolExecutor(8) as ex: PAGES.update(zip(want, ex.map(fetch, want)))

def machine(S):          # everything that has one right answer
    P = []; bad = lambda seg, m: P.append((seg, m)); G = S.get('segments') or []; ids = [s.get('id') for s in G]
    if S.get('date') != D: bad('', 'date must be ' + D)
    if len(set(ids)) != len(ids): bad('', 'a segment id is used twice')
    for i in ids:
        if i not in ORDER: bad(i, 'unknown segment id; use only ' + ', '.join(ORDER))
    for m in MUST:
        if m not in ids: bad('', 'the segment "%s" is missing' % m)
    near = [i for i in ids if i in NEAR]; rest = [i for i in ids if i in ORDER and i not in NEAR]
    if len(near) < 2: bad('', 'at least two towns need a story')
    if [i for i in ORDER if i in rest] != rest: bad('', 'segments are out of order')
    if near and ids[2:2 + len(near)] != near: bad('', 'the town segments come right after weather')
    n = sum(len(l['text'].split()) for s in G for l in s.get('lines', []))
    if not 1180 <= n <= 1640: bad('', 'the whole show is %d words; it should be 1,350 to 1,500' % n)
    for s in G:
        i = s.get('id'); L = s.get('lines') or []; C = s.get('screen') or []
        if s.get('part') != PART.get(i): bad(i, 'part should be "%s"' % PART.get(i))
        if (s.get('town') or None) != NEAR.get(i): bad(i, 'town should be %s' % json.dumps(NEAR.get(i)))
        if len(s.get('title', '')) > 36 or not s.get('title'): bad(i, 'title must be 1 to 34 characters: ' + s.get('title', ''))
        if len(s.get('kicker', '')) > 32 or not s.get('kicker') or re.search('[·|/]', s.get('kicker', '')): bad(i, 'kicker must be under 30 characters, plain words')
        if s.get('status') not in ('observed', 'claim', 'mixed'): bad(i, 'status must be observed, claim or mixed')
        if len(L) < 2: bad(i, 'needs at least two lines')
        if i == 'open' and [l.get('who') for l in L] != ['nora', 'miles', 'nora']: bad(i, 'open is exactly three lines: nora, miles, nora')
        if i == 'weather' and len(L) < 5: bad(i, 'weather needs a line for each town (0 to 3) and line 4 about the next days')
        if i == 'weather':
            for k, t in enumerate(NEAR.values()):
                if k < len(L) and t not in L[k]['text']: bad(i, 'line %d must be about %s' % (k, t))
        for k, l in enumerate(L):
            t = l.get('text', ''); w = '%s line %d' % (i, k)
            if l.get('who') not in ('nora', 'miles'): bad(i, w + ': who must be nora or miles')
            if len(t.split()) > 58 or not t.strip(): bad(i, w + ': %d words; keep every turn under 55' % len(t.split()))
            if re.search(r'\d', t): bad(i, w + ': write numbers as words, no digits: ' + ' '.join(re.findall(r'\S*\d\S*', t)[:4]))
            if re.search(r'[—–\[\]{}<>*_#]|https?:', t): bad(i, w + ': use plain sentences, no dashes, brackets, marks or links')
        spoken = ' '.join(l.get('text', '') for l in L) + ' ' + s.get('title', '') + ' ' + json.dumps(C)
        for m in HARD.finditer(spoken): bad(i, 'the word "%s" can not be on this show; rewrite or replace the story' % m[0])
        if WHY.search(spoken): bad(i, 'never say or hint why these towns')
        at = [c.get('at') for c in C]
        if len(set(at)) != len(at): bad(i, 'two screen cards on the same line')
        if len(C) > (0 if i in ('talk', 'close') else 1 if i == 'open' else 3): bad(i, 'too many screen cards')
        if i == 'open' and not (len(C) == 1 and C[0].get('kind') == 'facts' and C[0].get('at') == 1 and 3 <= len(C[0].get('points', [])) <= 4): bad(i, 'open needs exactly one facts card at line 1 with four points')
        if i == 'weather' and not (C and C[0].get('kind') == 'weather' and C[0].get('at') == 0 and [t.get('name') for t in C[0].get('towns', [])] == list(NEAR.values())): bad(i, 'weather needs its weather card at line 0 with Fort Wayne, Wabash, Clinton, Austin in that order')
        for c in C:
            k = c.get('kind'); a = c.get('at')
            if not isinstance(a, int) or not 0 <= a < len(L): bad(i, 'card "at" must be one of the line numbers 0 to %d' % (len(L) - 1)); continue
            if i != 'open' and not str(c.get('src', '')).strip(): bad(i, 'every card needs src')
            if len(str(c.get('src', ''))) > 40: bad(i, 'src must be under 40 characters')
            if k == 'number':
                if not re.search(r'\d', str(c.get('big', ''))) or len(str(c.get('big', ''))) > 13: bad(i, 'number: big needs digits and at most 13 characters')
                if len(c.get('small', '')) > 64 or not c.get('small'): bad(i, 'number: small must be 1 to 60 characters')
                if not re.search(r'(?<![a-z])' + re.escape(str(c.get('say', '~~')).lower()) + r'(?![a-z])', L[a]['text'].lower()): bad(i, 'number: "say" must be a word spoken in line %d' % a)
            elif k == 'facts':
                if not 1 <= len(c.get('points', [])) <= 4 or any(len(p) > 36 for p in c.get('points', [])) or len(c.get('title', '')) > 26: bad(i, 'facts: title under 24 characters, points under 32')
            elif k == 'compare':
                if not 2 <= len(c.get('items', [])) <= 5 or any(not isinstance(x.get('value'), (int, float)) or x['value'] < 0 or len(x.get('label', '')) > 16 for x in c.get('items', [])) or not c.get('unit'): bad(i, 'compare: 2 to 5 items with plain positive numbers, short labels, and a unit')
            elif k == 'timeline':
                if not 2 <= len(c.get('points', [])) <= 4 or any(len(str(x.get('when', ''))) > 10 or len(x.get('what', '')) > 32 for x in c.get('points', [])): bad(i, 'timeline: 3 points, when under 9 characters, what under 28')
            elif k == 'map':
                q = c.get('pins', [])
                if len(q) != 1 or not all(isinstance(q[0].get(z), (int, float)) for z in ('lat', 'lon')) or abs(q[0]['lat']) > 80 or len(q[0].get('label', '')) > 20 or len(c.get('title', '')) > 26: bad(i, 'map: one pin with label, lat, lon; short title')
            elif k == 'weather':
                if i != 'weather' or not c.get('day') or any(t.get('sky') not in ('sun', 'partly', 'cloud', 'rain', 'storm', 'snow', 'ice', 'fog', 'wind') or not isinstance(t.get('hi'), int) or not isinstance(t.get('lo'), int) or len(t.get('words', '')) > 19 for t in c.get('towns', [])): bad(i, 'weather card: day, hi and lo as whole numbers, sky from the list, words under 17 characters')
            else: bad(i, 'unknown card kind ' + str(k))
        if sum(c.get('kind') == 'map' for c in C) > 1: bad(i, 'one map at most')
        if i != 'weather':
            p = s.get('picture') or {}; th = p.get('things') or []
            if p.get('place') not in NAMES['places']: bad(i, 'picture place "%s" is not in the list' % p.get('place'))
            if not 1 <= len(th) <= 3 or any(t not in NAMES['things'] for t in th): bad(i, 'picture things must be 1 to 3 names from the list; not found: ' + ', '.join(t for t in th if t not in NAMES['things']))
            if p.get('ground') and p['ground'] not in NAMES['grounds'] or p.get('extra') and p['extra'] not in NAMES['extras']: bad(i, 'picture ground or extra is not in the list')
        if i not in ('open', 'talk', 'close'):
            src = s.get('sources') or []
            if not src: bad(i, 'needs a source link')
            for x in src:
                u = x.get('url', '')
                if not u.startswith('http') or 'news.google' in u or not x.get('name'): bad(i, 'bad source link or no name: ' + u[:80]); continue
                c, t = PAGES.get(u, (0, ''))
                if c in (404, 410) or c == 0: bad(i, 'this source did not open (%s): %s' % (c or t, u))
        if i in NEAR:          # the right town: on 12/23 a library in Clinton, Iowa got in (found 12/27). At least one source page has to say the right state
            tx = [PAGES.get(x.get('url'), (0, ''))[1] for x in s.get('sources') or []]; st = r'\bTexas\b|, TX\b|KXAN|KUT\b|KVUE' if i == 'austin' else r'\bIndiana\b|, Ind\.|, IN\b|Hoosier|\b(260|765|812|930)[)\-. ]{1,2}\d{3}'
            if any(tx) and not any(re.search(st, t) for t in tx): bad(i, 'none of the source pages says it is %s, %s. Towns share names: open the page and make sure it is the right state, or use another story' % (NEAR[i], 'Texas' if i == 'austin' else 'Indiana'))
            for x, t in zip(s.get('sources') or [], tx):
                if i != 'austin' and re.search(r'\bIowa\b|, IA\b|\b(563|319)[)\-. ]{1,2}\d{3}', t) and not re.search(st, t): bad(i, 'this page is about a town in another state: ' + x['url'])
        if not s.get('facts') and i not in ('open', 'talk', 'close'): bad(i, 'list the facts')
    if len(S.get('questions') or []) != 3 or any(not q.get('q') or not q.get('a') for q in S.get('questions') or []): bad('', 'three questions with answers')
    if not 3 <= len(S.get('words_to_know') or []) <= 5: bad('', 'three to five words to know')
    if DOWN and not re.search(r"couldn't (reach|open|load)|could not|wasn't available|was down|not available|didn't load", ' '.join(l['text'] for s in G if s['id'] in ('weather', 'check') for l in s['lines']), re.I): bad('weather', 'say on air which feed could not be reached this morning: ' + '; '.join('%s (%s)' % (d['feed'], d['town']) for d in DOWN))
    return P

def excerpt(t, facts):          # the parts of a long page that matter for these facts
    if len(t) <= 5200: return t
    ks = {w.lower() for f in facts for w in re.findall(r"[A-Za-z]{5,}|\d[\d,.]*", f)}; step = 400; sc = sorted(((sum(k in t[a:a + step].lower() for k in ks), -a) for a in range(0, min(len(t), 90000), step)), reverse=True)[:11]; return ' ... '.join(t[-a:-a + step] for _, a in sorted(sc, key=lambda q: -q[1]))
def teacher(S, tag):
    o = ["You are two people in one: a careful middle-school teacher deciding whether to play this ten-minute news show in class, and a fact checker with the sources in hand.",
         "Read every spoken line and card. Do not use any tools or open any files; everything you need is here. Answer with ONE JSON object and nothing else:",
         '{"school": [{"id": "segment id", "line": 0, "problem": "what and why"}], "facts": [{"id": "segment id", "line": 0, "problem": "what the line says, what the source says", "serious": true}], "verdict": "one sentence"}',
         "school: list anything a teacher would have to stop and explain or apologise for: violence, crime, deaths, injuries, abuse, war, drugs, alcohol, adult themes, frightening framing, party politics or taking a side, selling something, a private person's name, any student's or child's name, talking down, or any hint of WHY these four towns were chosen. An ordinary mention that is calm and useful (a safety tip, a closed road, a public official doing their job) is fine: do not list it.",
         "places: the four towns are Fort Wayne, Wabash and Clinton in INDIANA and Austin in TEXAS. Towns share names (there is a Clinton in Iowa, Illinois, Mississippi and more). If a source page is about a town of the same name in another state, or never shows which state it is, list it under facts with serious=true.",
         "facts: list a line only if the source text below contradicts it, or if it states a specific number, name, date, quote or cause that is not in the source text. Mark serious=true if a viewer would be told something wrong. If a source page has no text here, say so once for that segment with serious=false. Do not list wording you would merely prefer. Today is %s." % D, "If there is nothing to list, use empty lists."]
    fx = R + '/show/corrections.json'; fx = [x['text'] for x in json.load(open(fx, encoding='utf8')) if x.get('aired') in (None, D)] if os.path.exists(fx) else []
    if fx: o += ['Corrections of an EARLIER show, confirmed by us, are read in the segment "check". Do not list those lines: ' + ' / '.join(fx)]
    o += ['']
    for s in S['segments']:
        o += ['=== SEGMENT %s: %s (%s)' % (s['id'], s['title'], s['status'])] + ['%d %s: %s' % (k, l['who'], l['text']) for k, l in enumerate(s['lines'])] + ['cards: ' + json.dumps(s.get('screen', []), ensure_ascii=False)]
        w = sorted({m[0].lower() for m in SOFT.finditer(' '.join(l['text'] for l in s['lines']))}); o += ['look twice at: ' + ', '.join(w)] if w else []
        for x in s.get('sources', []): c, t = PAGES.get(x['url'], (0, '')); o += ['--- source: %s %s (opened: %s)' % (x['name'], x['url'], c), excerpt(t, s.get('facts', [])) or '(no text could be read by the machine)']
    pf, of = '%s/teacher_%s.txt' % (W, tag), '%s/teacher_%s_answer.txt' % (W, tag); open(pf, 'w', encoding='utf8').write('\n'.join(o))
    for tr in range(2):
        TA.main('codex-luna', pf, of); a = open(of, encoding='utf8', errors='replace').read(); m = re.search(r'\{.*\}', a, re.S)
        try: j = json.loads(m[0]); assert isinstance(j['school'], list) and isinstance(j['facts'], list); return j
        except Exception: say('the teacher gave no usable answer, asking again' if not tr else 'no usable answer twice: ' + a[-200:])
    return None

def writer(prompt, tag, minutes):
    exe = TA.CLAUDE if os.path.exists(TA.CLAUDE) else 'claude'; env = dict(os.environ, CLAUDE_CODE_OAUTH_TOKEN=TA.key('CLAUDE_CODE_OAUTH_TOKEN')); env.pop('CLAUDECODE', None); env.pop('CLAUDE_CODE_ENTRYPOINT', None)
    for m in ('claude-sonnet-5-6', 'claude-sonnet-5-5'):
        try: a = TA.run([exe, '-p', '--model', m, '--permission-mode', 'acceptEdits', '--allowedTools', 'Read,Write,Edit,WebSearch,WebFetch', '--max-turns', '120'], prompt, env=env, timeout=minutes * 60, cwd=W)
        except subprocess.TimeoutExpired: a = 'took longer than %d minutes' % minutes
        open('%s/writer_%s.txt' % (W, tag), 'w', encoding='utf8').write(a); say('writer (%s): %s' % (m, a[-240:].replace('\n', ' ')))
        if not re.search(r'model.{0,80}(not.found|not.available|invalid|unknown|does not exist|not supported)', a, re.I): return
def load():
    try: return json.load(open(F, encoding='utf-8-sig')), None
    except Exception as e: return None, str(e)[:200]
def tidy(S):          # small things that are safe to put right without asking
    for s in S.get('segments', []):
        for l in s.get('lines', []): l['text'] = re.sub(r'\s*[—–]\s*', ', ', l.get('text', '')).replace('’', "'").replace('“', '"').replace('”', '"').strip()
        for c in s.get('screen', []): c['src'] = re.sub(r'^(U\.?S\.? )?NWS$', 'National Weather Service', c.get('src') or '')
    return S

if __name__ == '__main__':
    if '--check' in sys.argv:
        S = json.load(open(R + '/show/%s.json' % D, encoding='utf8')); pages(S); [print(*p) for p in machine(S)]; sys.exit(0)
    if not os.path.exists(F): writer("You are writing today's episode (%s) of a school-safe daily news show. Read WRITER.md (the rules, all of them) and then materials.md in this folder. Choose the stories, open every source page you use yourself (WebFetch; WebSearch to find pages), then write the finished file %s.json in this folder, exactly in the shape WRITER.md gives. Check it once against the rules: segment ids and order, 1,350 to 1,500 spoken words, no digits in spoken lines, card lengths, picture names from the lists. Then stop. Your final message: one line with the word count." % (D, D), 'first', 25)
    S, err = load(); need = []; cutn = []
    for turn in range(6):
        if S is None:
            if turn >= 2: say('NO SCRIPT: ' + err); sys.exit(1)
            writer('The file %s.json in this folder is missing or is not valid JSON (%s). Read WRITER.md and materials.md, then write or repair it.' % (D, err), 'repair%d' % turn, 20); S, err = load(); continue
        S = tidy(S); pages(S); P = machine(S); say('machine check: %d to fix' % len(P)); need = ['%s: %s' % p if p[0] else p[1] for p in P]; T = None; school = []; facts = []
        if len(P) < 12:
            T = teacher(S, str(turn)) 
            if T is None: say('NO TEACHER CHECK: not going out unchecked'); sys.exit(1)
            school = T['school']; facts = [f for f in T['facts'] if f.get('serious')]; say('teacher: %d school notes, %d wrong facts, %d small. %s' % (len(school), len(facts), len(T['facts']) - len(facts), T.get('verdict', '')))
            need += ['%s line %s: NOT RIGHT FOR SCHOOL: %s' % (x.get('id'), x.get('line'), x.get('problem')) for x in school] + ['%s line %s: FACT: %s' % (x.get('id'), x.get('line'), x.get('problem')) for x in T['facts']]
        if T is not None and not P and not school and not facts: break
        if turn == 5 or (turn == 4 and T is not None):          # enough talking: cut what still has a problem
            gone = {p[0] for p in P} | {x.get('id') for x in school + facts}; 
            if '' in gone or gone & set(MUST): say('CAN NOT GO OUT, a part it can not do without still has a problem: ' + '; '.join(need)[:900]); sys.exit(1)
            S['segments'] = [s for s in S['segments'] if s['id'] not in gone]; cutn = sorted(gone); say('cut: ' + ', '.join(cutn)); P = machine(S)
            if P: say('CAN NOT GO OUT after the cut: ' + '; '.join(p[1] for p in P)[:700]); sys.exit(1)
            break
        open(W + '/fix.md', 'w', encoding='utf8').write('# Please fix these in %s.json\n' % D + '\n'.join('- ' + x for x in need) + '\n'); json.dump(S, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        writer('The checks found problems in %s.json (the list is in fix.md). WRITER.md has the rules and materials.md the leads. Fix every one of them in the file: correct the line from the source, or replace the whole story with a better one whose page you open yourself. Change nothing else. Then stop.' % D, 'fix%d' % turn, 15); S, err = load()
    S['words'] = sum(len(l['text'].split()) for s in S['segments'] for l in s['lines']); S['down'] = DOWN; S['checked'] = dict(writer='Claude Sonnet 5.6', teacher='Codex (GPT-6 Luna)', cut=cutn, notes=[x for x in (T or {}).get('facts', []) if not x.get('serious')])
    json.dump(S, open(R + '/show/%s.json' % D, 'w', encoding='utf8'), ensure_ascii=False, indent=1); say('SCRIPT READY: %d segments, %d words' % (len(S['segments']), S['words']))
