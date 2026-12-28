"""Near and Far, every morning, by itself. Windows task "HB Near and Far" (4:35 AM).
   python daily.py                 today, when the main news is out (never before it, never beside it)
   python daily.py 2026-12-27 --now    a chosen day, right away        --no-push  make and test it, don't put it up
Private: the page is unlinked and hidden from search. Nothing here touches the Vex and Joe show. If any step fails, yesterday's show stays up
and Claude gets a mail that says which step and why. Log: out/daily.log"""
import datetime as dt, json, os, re, subprocess, sys, time, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\', '/'); B = R + '/build'; AI = 'C:/Users/lilli/AI-Shared'; sys.path.insert(0, AI + '/tools')
import news_window as NW
a = [x for x in sys.argv[1:] if not x.startswith('--')]; D = a[0] if a else dt.date.today().isoformat(); NOW, PUSH = '--now' in sys.argv, '--no-push' not in sys.argv
O = '%s/out/%s' % (R, D); os.makedirs(O, exist_ok=True); W = os.path.join(os.environ.get('TEMP', 'C:/Windows/Temp'), 'near-and-far', D).replace('\\', '/'); SITE = R + '/site/news/near-and-far'; WT = 'C:/Users/lilli/Projects/hb-site-near-and-far'; URL = 'https://www.heartbeatobservatory.com/news/near-and-far/'
VPY = 'C:/Users/lilli/Projects/necklace-voices/.venv/Scripts/python.exe'; PY = 'C:/Users/lilli/scoop/apps/python312/current/python.exe'; BASH = 'C:/Program Files/Git/bin/bash.exe'; HIDE = 0x08000000; T0 = time.time()
def log(*q):
    s = '%s %s | %s' % (dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), D, ' '.join(map(str, q))); print(s, flush=True); open(R + '/out/daily.log', 'a', encoding='utf8').write(s + '\n')
def mail(subject, body): subprocess.run([PY, AI + '/tools/mailbox.py', 'send', '--from', 'dello', '--to', 'claude', '--subject', subject, '--body', body], cwd=AI, capture_output=True, creationflags=HIDE)
class Stop(Exception): pass
def step(name, cmd, minutes, heavy=False, env=None, tries=1):
    if heavy: cmd = [BASH, AI + '/agents/dello/defender/build/heavy.sh', 'near and far: ' + name] + cmd
    for k in range(tries):
        t = time.time(); f = '%s/log_%s.txt' % (O, name.replace(' ', '_'))
        with open(f, 'w', encoding='utf8') as h: p = subprocess.Popen(cmd, cwd=B, stdout=h, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, env=dict(os.environ, PYTHONIOENCODING='utf8', PYTHONUTF8='1', **(env or {})), creationflags=HIDE)
        try: c = p.wait(minutes * 60 + (780 if heavy else 0))
        except subprocess.TimeoutExpired: subprocess.run(['taskkill', '/PID', str(p.pid), '/T', '/F'], capture_output=True, creationflags=HIDE); c = 'too slow'
        w = [x for x in open(f, encoding='utf8', errors='replace').read().splitlines() if x.strip() and 'Warning' not in x]; log('%s: %s in %.0f s | %s' % (name, 'done' if c == 0 else 'ENDED WITH %s' % c, time.time() - t, (w[-1] if w else '')[:260]))
        if c == 0: time.sleep(6 if heavy else 0); return '\n'.join(w)
    raise Stop('%s: %s' % (name, ' / '.join(w[-3:])[:900]))
def main():
    if not NOW:          # the main news always goes first
        while dt.datetime.now().strftime('%H:%M') < '08:15' and not NW.published_today(): time.sleep(60)
        log('the main news is %s' % ('out' if NW.published_today() else 'late; starting anyway, it is past 8:15'))
    if not os.path.exists('C:/Users/lilli/Projects/watch/local/%s.json' % D): raise Stop('the local desk has no file for today (watch/local/%s.json)' % D)
    if not os.path.exists('%s/show/%s.json' % (R, D)): step('materials', [PY, 'prep.py', D, W], 3); step('script', [PY, '-u', 'write.py', D, W], 110)
    S = json.load(open('%s/show/%s.json' % (R, D), encoding='utf8'))
    os.makedirs('%s/shows/%s' % (SITE, D), exist_ok=True); vj, sj = O + '/voice.json', '%s/show/%s.json' % (R, D)
    if not (os.path.exists(vj) and os.path.getmtime(vj) > os.path.getmtime(sj)): step('voices', [VPY, 'voice.py', D], 25, heavy=True, env={'CUDA_VISIBLE_DEVICES': '', 'HF_HUB_OFFLINE': '1'}, tries=2)
    step('mouths', [VPY, 'lips.py', D], 8); step('director', [PY, 'direct.py', D], 4); step('maps', [PY, 'map.py', D], 5)
    step('pictures', ['node', 'day_art.mjs', D], 6, heavy=True, tries=2); step('pack pictures', [PY, 'day_pack.py', D], 5); step('music and sound', [VPY, 'music.py', D], 8)
    day = json.load(open('%s/shows/%s/day.json' % (SITE, D), encoding='utf8')); assert 420 < day['length'] < 840, 'the show is %.0f seconds long' % day['length']
    head = [s['title'] for s in S['segments'] if s['part'] not in ('open', 'weather', 'check', 'talk', 'close')]; lp = SITE + '/shows/list.json'; L = [x for x in (json.load(open(lp, encoding='utf8')) if os.path.exists(lp) else []) if x['date'] != D]; L.append(dict(date=D, about='. '.join(head[:4]) + '.')); L.sort(key=lambda x: x['date'], reverse=True); json.dump(L, open(lp, 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    fx = R + '/show/corrections.json'; fixes = json.load(open(fx, encoding='utf8')) if os.path.exists(fx) else []
    for x in fixes: x['aired'] = x.get('aired') or D
    if fixes: json.dump([dict(about=x['about'], text=x['text']) for x in fixes], open(SITE + '/shows/corrections.json', 'w', encoding='utf8'), ensure_ascii=False)
    old = open(SITE + '/shows/latest.json', encoding='utf8').read(); json.dump({'date': max(D, json.loads(old)['date'])}, open(SITE + '/shows/latest.json', 'w'))
    try:
        srv = subprocess.Popen(['node', 'serve.mjs'], cwd=B, env=dict(os.environ, PORT='8792'), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=HIDE); time.sleep(2)
        try: t = step('test', ['node', 'play.mjs', 'webkit', 'phone', '20'], 8, heavy=True, env={'AT': 'http://127.0.0.1:8792', 'DAY': D}, tries=2)
        finally: srv.terminate()
        if 'no errors' not in t: raise Stop('the page test: ' + t[t.find('PROBLEMS'):][:900])
        if PUSH: step('put it up', [BASH, 'push_day.sh', D, 'Near and Far: ' + D], 12, tries=2)
    except Exception: open(SITE + '/shows/latest.json', 'w', encoding='utf8').write(old); raise
    if PUSH and fixes: json.dump(fixes, open(fx, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    mins = (time.time() - T0) / 60; log('%s, %d:%02d long, %.0f minutes of work' % ('LIVE (private)' if PUSH else 'READY, not put up', *divmod(int(day['length']), 60), mins))
    if PUSH: mail('Near and Far for %s is up (private)' % D, 'Watch: %s?show=%s (the plain address %s always has the newest day; "Other days" is under the stories).\n%d:%02d long, %d stories: %s.\n%s%s\nWritten by Sonnet 5.6, read by Codex Luna as the careful teacher before the voices were made%s. The page test at phone size passed. Nobody has watched it yet.' % (URL, D, URL, *divmod(int(day['length']), 60), len(head), '; '.join(head), 'Feeds down this morning, said on air and on the page: ' + '; '.join('%s (%s)' % (d['feed'], d['town']) for d in S.get('down', [])) if S.get('down') else 'Every town\'s feeds worked.', '', ' (cut: %s)' % ', '.join(S['checked']['cut']) if S.get('checked', {}).get('cut') else ''))
if __name__ == '__main__':
    try: main()
    except Exception as e:
        log('STOPPED: %s: %s' % (type(e).__name__, e)); 
        if PUSH: mail('Near and Far for %s did NOT go up' % D, 'It stopped at: %s\nThe last good show stays up, and the main news was not touched. Log: agents/dello/near-and-far/out/daily.log' % str(e)[:1500])
        sys.exit(1)
