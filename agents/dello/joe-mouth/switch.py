"""Joe's new mouth, on or off.   python switch.py on | off | state
on    1. the page files go to the live site (they do nothing until a day's file has "mouth" in it) and are checked there, byte for byte
      2. the night's day.py is copied to before/, then night/day.py and night/mouth.py take its place
off   makes the file projects/news-show/MOUTH-OFF: the next show is made the old way. Nothing is removed. "on" again renames that file.
A show that is already up can go back too: python drawn/day.py <NewsAudio/date> <folder> --old-mouth, then publish_video.py --drawn-only <folder>
It does nothing between 3:40 and 8:15 AM, when the news is being made."""
import sys, os, subprocess, shutil, time, urllib.request, hashlib
R = os.path.dirname(os.path.abspath(__file__)); A = os.path.abspath(R + '/../../..'); N = A + '/projects/news-show/pipeline/drawn'; OFF = A + '/projects/news-show/MOUTH-OFF'; W = os.environ.get('SITE_TREE', 'C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-news'); LIVE = 'https://heartbeatobservatory.com/news/drawn/'; F = ['player.js', 'js/room.js', 'js/people.js']
lf = lambda b: b.replace(b'\r\n', b'\n'); rd = lambda p: lf(open(p, 'rb').read()); do = sys.argv[1] if len(sys.argv) > 1 else 'state'
def git(*a): r = subprocess.run(['git', '-C', W, *a], capture_output=True, text=True, encoding='utf8'); assert r.returncode == 0, (a, r.stderr[-400:]); return r.stdout.strip()
def live(f):
    try: return lf(urllib.request.urlopen(urllib.request.Request(LIVE + f + '?t=%d' % time.time(), headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read())
    except Exception as e: return repr(e).encode()
def state():
    print('night step:', 'the new one' if os.path.exists(N + '/mouth.py') and rd(N + '/day.py') == rd(R + '/night/day.py') and rd(N + '/mouth.py') == rd(R + '/night/mouth.py') else 'the old one', '| off file:', os.path.exists(OFF), '| live page files:', ', '.join('%s %s' % (f, 'new' if live(f) == rd(W + '/news/drawn/' + f) else 'not the new one') for f in F))
t = time.localtime(); h = t.tm_hour + t.tm_min / 60
if do != 'state' and 3.66 < h < 8.25: sys.exit('The news is being made right now (3:40 to 8:15 AM). Nothing was changed.')
if do == 'on':
    git('fetch', '-q', 'origin')
    if git('status', '--porcelain', '--', 'news/drawn'): git('add', 'news/drawn'); git('commit', '-q', '-m', "News: Joe's mouth can follow the true time of every sound (sleeps until a day's file has it)\n\nCo-Authored-By: Claude Opus 5.6 <<email>>")
    if git('rev-list', 'origin/main..HEAD'): git('rebase', '-q', 'origin/main'); print('page files:', git('diff', '--stat', 'origin/main', 'HEAD')); git('push', 'origin', 'HEAD:main'); print('sent to the site', git('log', '--oneline', '-1'))
    for i in range(40):
        if all(live(f) == rd(W + '/news/drawn/' + f) for f in F): print('live after about %d s' % (i * 10)); break
        time.sleep(10)
    else: sys.exit('The site does not show the new page files yet. The night step was NOT changed, so tonight runs the old way. Try again.')
    os.makedirs(R + '/before', exist_ok=True)
    for f in ('day.py', 'README.md'):
        if not os.path.exists(R + '/before/' + f): shutil.copy2(N + '/' + f, R + '/before/' + f)
    for f in ('mouth.py', 'day.py', 'README.md'): shutil.copyfile(R + '/night/' + f, N + '/' + f)
    if os.path.exists(OFF): os.replace(OFF, OFF + '-was')
if do == 'off': open(OFF, 'w').write('Joe talks the old way (guessed timing) while this file is here. Made by switch.py %s\n' % time.strftime('%Y-%m-%d %H:%M')); print('off: the next show is made the old way')
state()
