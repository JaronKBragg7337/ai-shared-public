"""Deploy her home's new code right after one of her wakes, then watch her next wakes from outside. Reads her window only.
Run: python agents/fable/notes/deploy_her.py   (the deploy itself goes through second/deploy/wrangler-with-key.py)"""
import json, subprocess, sys, time, urllib.request

U = 'https://creature-second.acsassociation7337.workers.dev'
REPO = 'C:/Users/lilli/Projects/creature-observatory'


def get(path):
    req = urllib.request.Request(U + path, headers={'User-Agent': 'tessa-watch'})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode('utf-8')


def win():
    return json.loads(get('/window'))


def line(w, tag):
    lv = w['lastVisits'][0]
    print('%s  %-15s visit %d (mark %d)  fault %s  paused %s  flags %d  next wake in %.0f s' % (
        time.strftime('%I:%M:%S %p'), tag, w['visit'], lv['mark'], w['fault'], w['paused'], len(w['flags']), (w['nextDue'] - w['now']) / 1000), flush=True)


w = win(); line(w, 'before:')
v0 = w['visit']; end = time.time() + 100
while time.time() < end:
    time.sleep(2); w = win()
    if w['visit'] > v0: break
line(w, 'she just woke:')
if not (w['visit'] > v0 and w['fault'] is None and not w['paused']):
    print('NOT DEPLOYED: she did not wake as expected'); sys.exit(1)
before = {'visit': w['visit'], 'mark': w['lastVisits'][0]['mark']}

t0 = time.time()
p = subprocess.run([sys.executable, 'second/deploy/wrangler-with-key.py', 'deploy'], cwd=REPO, capture_output=True, text=True, encoding='utf-8', errors='replace')
out = [l for l in (p.stdout + '\n' + p.stderr).splitlines() if l.strip() and 'author' not in l.lower() and 'email' not in l.lower()]
print('\n'.join('    ' + l for l in out[-9:]))
print('%s  deploy exit %d, took %.0f s' % (time.strftime('%I:%M:%S %p'), p.returncode, time.time() - t0), flush=True)

seen = w['visit']; end = time.time() + 330; wakes = 0
while time.time() < end and wakes < 5:
    time.sleep(5)
    try:
        w = win()
    except Exception as e:            # said, not hidden
        print('%s  could not read her window: %s' % (time.strftime('%I:%M:%S %p'), str(e)[:120]), flush=True); continue
    if w['visit'] > seen:
        wakes += w['visit'] - seen; seen = w['visit']; line(w, 'after:')
page = get('/')
print('her page has the new sentence: %s; the old one: %s; flags carry "looked": %s' % ('walk her rooms every night' in page, 'not running yet' in page, 'n/a (no flags)' if not w['flags'] else all('looked' in f for f in w['flags'])))
print('visit before the deploy %d (mark %d); now %d; fault %s; paused %s' % (before['visit'], before['mark'], w['visit'], w['fault'], w['paused']))
