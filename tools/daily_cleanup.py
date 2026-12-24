#!/usr/bin/env python3
"""
daily_cleanup.py - the MSI's daily cleanup (Mon 11/30/2026, Claude Code). Rulebook: projects/msi-cleanup/RULES.md.

Why it exists (Jaron, 11/30): we build every day, so leftovers pile up every day. Clear only what "was just the process of
making it", only when deleting it "doesn't actually do anything", and protect the news. Plan as we go.

How it decides: an item is deleted only if it matches one rule (R1-R17) AND that rule's proof passes at that moment.
Everything else stays. The NEVER list wins over every rule. Unknown, unreadable, timed out = keep.

    python tools/daily_cleanup.py                       DRY RUN (the default): lists every candidate, deletes nothing
    python tools/daily_cleanup.py --apply               deletes only candidates whose proof passes right then
    python tools/daily_cleanup.py --news-guard          2 AM check (dry): would it make 100 GB free before the news?
    python tools/daily_cleanup.py --news-guard --apply  the real 2 AM check: deeper rules, then one phone buzz if still short
    python tools/daily_cleanup.py --test                builds a fake folder tree in the temp folder and proves the safety rules
    python tools/daily_cleanup.py --only R1,R14         only some rules

Tasks: "HB Daily Cleanup" 12:30 PM (--apply), "HB News Disk Guard" 2:00 AM (--apply --news-guard).
Writes: projects/msi-cleanup/last-dry-run.md (dry runs), state/disk-plan.md (every run), state/cleanup-log.md (every deletion),
state/cleanup-rules-seen.json (a rule's first run is a dry run; it goes live the next day), state/cleanup-listed.json (every item
waits one day on the list before it can be deleted), state/cleanup-show-checks.json (full play-through checks of the news shows),
state/disk-history.json.

Hard limits built in (no human approval step): at most 150 GB per run; one item over 40 GB is skipped and listed; background
priority, kept off the MSI's bad core; 5 minutes per step, 45 minutes per run; never stops or starts a program or task;
refuses links (junctions/symlinks), short (8.3) names and odd names, and any path with sapling, creature, tessa, OneDrive,
Downloads, Documents, Desktop, .claude, .secrets or .env in it (one exception: R17, exact duplicates, may look in Videos,
Downloads, Documents, Music and a Pictures folder OneDrive does not back up, and one copy always stays); checks the NEVER list
against everything INSIDE a folder too;
refuses anything open by another program; waits while the news is running; one run at a time. Standard library only.
It never reads .env files or ~/.secrets, except the one NTFY_TOPIC line, read inside the news guard right before a buzz and never printed.
"""
import argparse
import csv
import ctypes
import datetime as dt
import email.utils
import fnmatch
import hashlib
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

GIB = 1024 ** 3
MB = 1024 ** 2
DAY = 86400.0
STEP_SECONDS = 300          # 5 minutes per step
RUN_SECONDS = 45 * 60       # 45 minutes per run
MAX_RUN_BYTES = 150 * GIB   # one run frees at most 150 GB
MAX_ITEM_BYTES = 40 * GIB   # a single item over 40 GB is skipped and listed
GUARD_NEED_GB = 100.0       # the news render needs ~86 GB at its peak; keep 100 free
MAIN_CHAT = '6cacb0b9'
FABLE_CHAT = '92210a7d'

REFUSED_WORDS = ('sapling', 'creature', 'tessa', 'onedrive', 'downloads', 'documents', 'desktop', '.claude', '.secrets', '.env')
# checked against everything INSIDE a candidate folder (git copies excepted: their tracked files are on GitHub)
CONTENT_WORDS = ('sapling', 'creature', 'tessa', 'onedrive', '.secrets', '.claude/projects', '.claude/uploads', '.claude/voice')
PIC_RE = re.compile(r'\d+\.(png|jpe?g|exr|tga)$', re.I)
DATE_RE = re.compile(r'^(\d{4})-(\d{2})-(\d{2})$')
LOCKFILES = ('package-lock.json', 'npm-shrinkwrap.json', 'yarn.lock', 'pnpm-lock.yaml', 'bun.lockb', 'bun.lock')
NOTE_EXT = {'.md', '.txt', '.json', '.py', '.mjs', '.js', '.ps1'}
CODE_EXT = {'.py', '.ps1', '.psm1', '.mjs', '.js', '.cjs', '.ts', '.bat', '.cmd', '.sh', '.json', '.toml', '.yaml', '.yml', '.ini', '.cfg'}
REAL_CODE_EXT = {'.py', '.ps1', '.psm1', '.mjs', '.js', '.cjs', '.ts', '.bat', '.cmd', '.sh'}
# results, not notes: a git copy holding any of these outside git is kept until someone copies them out on purpose
RESULT_EXT = {'.png', '.jpg', '.jpeg', '.webp', '.gif', '.bmp', '.tif', '.tiff', '.exr', '.tga', '.heic', '.mp4', '.mov', '.webm', '.mkv',
              '.avi', '.wav', '.mp3', '.flac', '.ogg', '.m4a', '.aac', '.glb', '.gltf', '.fbx', '.obj', '.blend', '.usd', '.usdz', '.usda',
              '.ply', '.pdf', '.psd', '.kra', '.uasset', '.umap'}
VIDEO_EXT = ('.mp4', '.mov', '.webm', '.mkv')
FINISHED_EXT = VIDEO_EXT + ('.png', '.jpg', '.jpeg', '.webp', '.glb', '.gltf', '.html')
REBUILD_DIRS = ('node_modules', 'dist', '.next', 'target', '__pycache__', '.venv', '.cache', '.chrome')
# the news is running while any of these is: the daily sweep waits, R1/R2/R3 never touch a news day
NEWS_BUSY = ('run_rendered_news.ps1', 'episode_render.py', 'make_vertical.py', 'publish_video.py', 'social_daily.py', 'run_news.ps1')
# scoop apps whose --version is safe to run (command-line tools; a GUI app may open a window)
VERSION_OK = {'codex', 'python312', 'python', 'python313', 'git', 'nodejs', 'nodejs-lts', 'uv', 'ffmpeg', 'gh', 'pnpm', 'deno', 'bun',
              'go', 'jq', 'ripgrep', 'fd', 'rustup', 'cmake', 'ninja', '7zip', 'curl', 'wget', 'yt-dlp', 'grok', 'kimi'}
R4_SUBS = ('work', 'pre-driftfix', 'stills', 'pv')   # plus any folder starting with "test". Not renders\: scene videos are inputs (R5/DONE-OLD)
LISTED_WAIT_HOURS = 20      # an item must have been on an earlier list this long (same size within 10%) before it is deleted
DECODE_MAX_PER_RUN = 60     # full play-through checks of news shows per run (about 15 s each; cached after)
DECODE_BUDGET = 12 * 60     # seconds of play-through checks per run
KEEP_NEWS_DAYS = 14         # NEVER #3: the last 14 news days are never touched (the site keeps 14 shows)

TITLES = {
    'R1': 'Old news-day pieces', 'R2': "Unreal's copy of old news days", 'R3': 'Picture frames of a finished video',
    'R4': 'TV episode making-of folders', 'R5': 'Scratch of finished builds (DONE line)',
    'R6': 'Extra working copies of the website code', 'R7': 'Second copies of a GitHub repo',
    'R8': 'Downloaded helper code that one command rebuilds', 'R9': 'Download copies the tools keep',
    'R10': 'Installers for programs already installed', 'R11': 'Old program versions left after an update',
    'R12': 'One-off AI model downloads', 'R13': 'Old test browsers nothing asks for', 'R14': "Windows' throwaway files",
    'R15': "Unreal's old crash backups and logs", 'R16': "Google Drive's set-aside copies",
    'R17': 'Exact duplicates (one copy stays)',
}
# R17 runs last: a copy that stays must not be inside something an earlier rule clears in the same run.
# Not in the news guard: personal folders are only touched by the daytime sweep.
DAILY_STEPS = [('R14', {}), ('R3', {}), ('R1', {}), ('R2', {}), ('R4', {}), ('R5', {}), ('R6', {}), ('R7', {}), ('R8', {}),
               ('R16', {}), ('R9', {}), ('R10', {}), ('R11', {}), ('R12', {}), ('R13', {}), ('R15', {}), ('R17', {})]
GUARD_STEPS = [('R14', {'part': 'integrity'}), ('R14', {'part': 'temp'}), ('R3', {'part': 'news'}), ('R1', {'part': 'chrome'}),
               ('R5', {}), ('R9', {}), ('R10', {'part': 'ollama'}), ('R1', {'part': 'pieces'}), ('R6', {}), ('R8', {}),
               ('R2', {}), ('R3', {'part': 'other'}), ('R4', {}), ('R7', {}), ('R12', {})]
# items that may go without a day on the list first: a tool's own clear command, a crashed test's leftovers, throwaway browsers
NO_LIST_WAIT = {('R9', None), ('R11', 'cmd'), ('R14', 'integrity'), ('R1', 'chrome')}
STATIC_WAITING = [
    "TV episodes' audio\\ and voices\\ folders (about 4 GB): waiting on the TV lane - is a fix ever cut from these tracks?",
    "Hunyuan3D-2mini and the .rembg model (about 8 GB): waiting on the Fourth Piece owner - does the person step run again here?",
    "hb-vision\\.venv (5.8 GB): waiting on one line in hb-vision's README (the torch install step); then rule R8 can take it.",
    "Drone-truck looks not picked (about 2.6 GB): waiting on Jaron's pick; then delete inside the Unreal editor.",
    "Content\\LoftPeople and the old Jalen copies (about 2.6 GB): Unreal Reference Viewer check first, then delete inside the editor.",
    "Google Drive's broken copies and recent logs (about 2 GB): kept while the MSI data hunt is open.",
    ".venvs\\nvidia-ai (5.2 GB, 6/4): not mapped yet.",
    "Old news days keep their voices, wall pictures and phone cuts (about 23 GB) until the finished shows "
    "(Saved\\MovieRenders\\Ep_*.mp4) have a copy off the MSI: add them to tools/offsite_backup.py; then R1 clears them by itself.",
    "TV episodes' renders\\ folders (scene videos, e.g. Pioneer): inputs of finish.py, not making-of; each needs a DONE-OLD line.",
    "Website worktrees holding pictures that are not in git (ho-crew, ho-cargo, ho-voices QA photos): copy them out or clear them on purpose.",
    "Old projects' frames and making-of (about 30 GB: Renders\\*\\frames, Turkey trailer work, LoftPeople exports, first-day studio "
    "frames, the Necklace shot frames): each needs one DONE-OLD line in projects/msi-cleanup/DONE-OLD.md after its product is checked live.",
    "Ep01_Shot003 has no finished mp4 yet: make the mp4 from its frames first, then it can get a DONE-OLD line.",
]


class StepTimeout(Exception):
    pass


# ----------------------------------------------------------------------------------------------------------------- config
class Cfg:
    def __init__(self, home):
        self.home = os.path.abspath(home)
        j = os.path.join
        self.ai = j(self.home, 'AI-Shared')
        self.projects = j(self.home, 'Projects')
        self.renders = j(self.home, 'Renders')
        self.local = j(self.home, 'AppData', 'Local')
        self.temp = j(self.local, 'Temp')
        self.neck = j(self.projects, 'necklace-unreal')
        self.site = j(self.projects, 'heartbeat-observatory')
        self.state = j(self.ai, 'state')
        self.cleanup_dir = j(self.ai, 'projects', 'msi-cleanup')
        self.log_md = j(self.state, 'cleanup-log.md')
        self.plan_md = j(self.state, 'disk-plan.md')
        self.dry_md = j(self.cleanup_dir, 'last-dry-run.md')
        self.seen_json = j(self.state, 'cleanup-rules-seen.json')
        self.r2_json = j(self.state, 'cleanup-r2-trial.json')
        self.history_json = j(self.state, 'disk-history.json')
        self.buzz_json = j(self.state, 'cleanup-guard-buzz.json')
        self.listed_json = j(self.state, 'cleanup-listed.json')
        self.showcheck_json = j(self.state, 'cleanup-show-checks.json')
        self.lock_path = j(self.state, 'cleanup.lock')
        self.offsite_manifest = j(self.state, 'offsite-backup-manifest.json')
        self.timeline = j(self.state, 'timeline.md')
        self.saved = j(self.cleanup_dir, 'saved')
        self.build_areas = [self.projects, self.renders, j(self.ai, 'projects'), j(self.ai, 'scratch'), j(self.home, '.codex', 'local-builds')]
        self.live_site = 'https://heartbeatobservatory.com'
        self.drive = os.path.splitdrive(self.home)[0] + '\\' if os.name == 'nt' else '/'
        self.show_min = 10 * MB        # a finished news show is over 10 MB
        self.video_min = 1 * MB        # any other finished video is over 1 MB
        self.dup_min = 50 * MB         # R17 only looks at files of 50 MB or more
        self.pictures_target = None    # R17: where Windows keeps Pictures (None = read it from the registry; tests set it)
        self._r17_roots = None
        self.test = False
        self.ignore_clock = False      # tests only
        self.network = True            # live URL checks and git fetch
        self.script_path = os.path.abspath(__file__)


def norm(p):
    """Lower case, forward slashes, no \\\\?\\ prefix, no trailing slash: for comparing paths as text."""
    s = str(p)
    if s.startswith('\\\\?\\'):
        s = s[4:]
    return s.replace('\\', '/').lower().rstrip('/')


def xp(p):
    """Extended-length path for Windows calls (long node_modules paths)."""
    s = os.path.abspath(str(p))
    if os.name != 'nt' or s.startswith('\\\\?\\'):
        return s
    if s.startswith('\\\\'):
        return '\\\\?\\UNC\\' + s[2:]
    return '\\\\?\\' + s


def plain(p):
    s = str(p)
    return s[4:] if s.startswith('\\\\?\\') else s


def under(p, root, strict=True):
    a, b = norm(p), norm(root)
    return a.startswith(b + '/') or (not strict and a == b)


def gb(n):
    return f'{n / GIB:.2f} GB'


def now_ts():
    return time.time()


def age_days(ts):
    return (now_ts() - ts) / DAY if ts else 0.0


def fmt_time(t=None):
    d = dt.datetime.fromtimestamp(t or now_ts())
    return d.strftime('%Y-%m-%d ') + d.strftime('%I:%M %p').lstrip('0')


def run_cmd(args, timeout=60, cwd=None, env=None):
    try:
        r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout,
                           cwd=cwd, env=env, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        return r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return -9, '', 'timed out'
    except OSError as e:
        return -1, '', str(e)


GIT_ENV = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_TERMINAL_PROMPT='0')


def git(repo, *args, timeout=60):
    return run_cmd(['git', '-c', 'core.quotepath=off', '-C', str(repo), *args], timeout=timeout, env=GIT_ENV)


# ------------------------------------------------------------------------------------------------ links, scans, in-use
REPARSE = 0x400


def entry_link_state(e):
    """True = a link (junction/symlink), False = a real file or folder, None = cannot tell (the caller keeps the item)."""
    try:
        if e.is_symlink() or e.is_junction():
            return True
        st = e.stat(follow_symlinks=False)
        return bool(getattr(st, 'st_file_attributes', 0) & REPARSE)
    except OSError:
        return None


def entry_is_link(e):
    """For walks that only need 'do not follow': cannot tell = treat as a link (never followed)."""
    return entry_link_state(e) is not False


def parse_day(y, m, d):
    """A real calendar day, or None (a folder named 2026-11-31 is not a news day)."""
    try:
        return dt.date(int(y), int(m), int(d))
    except (ValueError, TypeError):
        return None


def safe_mtime(p):
    try:
        return os.path.getmtime(p)
    except OSError:
        return 0.0


def odd_name(p):
    """A path part that ends in a dot or a space: Windows reads it as a different name, so the item is kept."""
    for part in re.split(r'[\\/]+', plain(str(p))):
        if part and part not in ('.', '..') and (part.endswith('.') or part.endswith(' ')):
            return part
    return None


def stat_newest(s):
    """When a file last changed OR arrived here (a copy or unzip keeps the old change time; the arrival time is new)."""
    return max(s.st_mtime, getattr(s, 'st_birthtime', 0) or 0)


SCAN_GUARD = None   # set by Run.step: called for every file and folder inside a candidate (the NEVER list looks inside)


def path_is_link(p):
    try:
        st = os.lstat(xp(p))
    except OSError:
        return False
    if stat.S_ISLNK(st.st_mode) or bool(getattr(st, 'st_file_attributes', 0) & REPARSE):
        return True
    try:
        return os.path.isjunction(xp(p))
    except (AttributeError, OSError):
        return False


def link_on_the_way(p, stop):
    """Is the path itself, or any folder between `stop` and it, a junction or symlink?"""
    p = os.path.abspath(str(p))
    stop_n = norm(stop)
    cur = p
    while True:
        if norm(cur) == stop_n or len(norm(cur)) <= len(stop_n):
            return None
        if path_is_link(cur):
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            return None
        cur = parent


def is_secret_name(name):
    n = name.lower()
    if n.startswith('.env') or n.endswith('.env') or n in ('id_rsa', 'id_ed25519', 'id_ecdsa', 'credentials.json', '.netrc', '.npmrc', '.pypirc'):
        return True
    if n.endswith(('.pfx', '.p12', '.key', '.ppk')):
        return True
    if n.endswith('.pem') and ('key' in n or 'private' in n):
        return True
    return False


class Scan:
    __slots__ = ('size', 'newest', 'atime', 'nfiles', 'has_link', 'has_secret', 'has_git', 'errors', 'is_link', 'missing', 'is_dir',
                 'never')

    def __init__(self):
        self.size = 0; self.newest = 0.0; self.atime = 0.0; self.nfiles = 0
        self.has_link = self.has_secret = self.has_git = self.is_link = self.missing = self.is_dir = False
        self.errors = 0
        self.never = ''


def scan(path, deadline=None, newest_skip=(), prune=(), guard=True):
    """Size, newest change (or arrival), links/secrets/git inside. Never follows a link. newest_skip: folder names whose files
    don't count for 'newest' (still counted for size). prune: folder names not entered at all. guard: run SCAN_GUARD (the
    NEVER list) on every file and folder inside; the first hit is kept in .never and the candidate is refused."""
    r = Scan()
    p = xp(path)
    g = SCAN_GUARD if guard else None
    try:
        st = os.lstat(p)
    except OSError:
        r.missing = True
        return r
    if path_is_link(path):
        r.is_link = r.has_link = True
        return r
    if not stat.S_ISDIR(st.st_mode):
        r.size, r.newest, r.atime, r.nfiles = st.st_size, stat_newest(st), st.st_atime, 1
        r.has_secret = is_secret_name(os.path.basename(p))
        return r
    r.is_dir = True
    own_mtime = st.st_mtime
    stack = [(p, False)]
    n = 0
    newest_skip = {x.lower() for x in newest_skip}
    prune = {x.lower() for x in prune}
    while stack:
        d, skip = stack.pop()
        try:
            it = os.scandir(d)
        except OSError:
            r.errors += 1
            continue
        with it:
            for e in it:
                n += 1
                if deadline and n % 2000 == 0 and time.monotonic() > deadline:
                    raise StepTimeout()
                name = e.name.lower()
                ls = entry_link_state(e)
                if ls is None:          # cannot tell what it is = cannot prove it: the candidate is kept
                    r.errors += 1
                    continue
                if ls:
                    r.has_link = True
                    continue
                if is_secret_name(name):
                    r.has_secret = True
                if g is not None and not r.never:
                    why = g(e.path)
                    if why:
                        r.never = f'{plain(e.path)}: {why}'
                try:
                    if e.is_dir(follow_symlinks=False):
                        if name == '.git':
                            r.has_git = True
                        if name in prune:
                            continue
                        stack.append((e.path, skip or name in newest_skip))
                    else:
                        s = e.stat(follow_symlinks=False)
                        r.size += s.st_size
                        r.nfiles += 1
                        if name == '.git':
                            r.has_git = True
                        t = stat_newest(s)
                        if not skip and t > r.newest:
                            r.newest = t
                        if s.st_atime > r.atime:
                            r.atime = s.st_atime
                except OSError:
                    r.errors += 1
    if r.newest == 0.0:
        r.newest = own_mtime
    return r


if os.name == 'nt':
    from ctypes import wintypes
    _k32 = ctypes.WinDLL('kernel32', use_last_error=True)
    _CreateFileW = _k32.CreateFileW
    _CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
    _CreateFileW.restype = wintypes.HANDLE
    _CloseHandle = _k32.CloseHandle
    _INVALID = wintypes.HANDLE(-1).value


def file_in_use(p):
    """Try to open the file with no sharing at all. Another program holding it open makes that fail. Any failure = in use."""
    if os.name != 'nt':
        return None
    h = _CreateFileW(xp(p), 0x80000000, 0, None, 3, 0x00200000 | 0x80, None)   # GENERIC_READ, share 0, OPEN_EXISTING, OPEN_REPARSE_POINT
    if h == _INVALID or h is None:
        err = ctypes.get_last_error()
        return {32: 'another program has it open', 33: 'another program has it locked', 5: 'Windows refused access'}.get(err, f'Windows error {err}')
    _CloseHandle(h)
    return None


def set_background_priority():
    """Below-normal priority, and off logical cores 10+11 (the MSI's bad core, state/msi-data-hunt.md)."""
    if os.name != 'nt':
        return
    try:
        k = ctypes.windll.kernel32
        h = k.GetCurrentProcess()
        k.SetPriorityClass(h, 0x4000)   # BELOW_NORMAL_PRIORITY_CLASS
        proc_mask, sys_mask = ctypes.c_size_t(), ctypes.c_size_t()
        if k.GetProcessAffinityMask(h, ctypes.byref(proc_mask), ctypes.byref(sys_mask)):
            m = sys_mask.value & 0xFFFFF3FF
            if m:
                k.SetProcessAffinityMask(h, ctypes.c_size_t(m))
    except Exception:
        pass


def free_bytes(cfg):
    return shutil.disk_usage(cfg.drive).free


# --------------------------------------------------------------------------------------------------------- candidates
class Cand:
    def __init__(self, rule, what, paths, kind='paths', scan_r=None, prove=None, needles=(), code_only=False, save=None,
                 exempt_24h=False, allow_git=False, min_quiet=0.0, cmd=None, repo=None, blockers=(), note=''):
        self.rule = rule
        self.what = what
        self.odd = next((o for o in (odd_name(p) for p in paths) if o), None)   # checked before abspath drops the dot/space
        self.paths = [os.path.abspath(str(p)) for p in paths]
        self.kind = kind
        self.part = None          # which part of a rule found it (R1 'chrome', R14 'integrity', ...)
        self.local_root = None    # the project folder whose own scripts are searched for this folder's name (hidden users)
        self.local_checks = None  # which folders to look for there (default: the item itself)
        self.size0 = 0            # size at find time (the delete-time check compares)
        self.size = 0
        self.newest = 0.0
        self.scans = []
        self.prove_fn = prove
        self.needles = [n.lower().replace('\\', '/') for n in needles if n]
        self.code_only = code_only
        self.save = save
        self.exempt_24h = exempt_24h
        self.allow_git = allow_git
        self.min_quiet = min_quiet
        self.cmd = cmd
        self.repo = repo
        self.blockers = blockers
        self.note = note
        self.status = 'new'
        self.reason = ''
        self.proof = ''
        self.freed = 0
        self.on_deleted = None
        if scan_r is not None:
            self.add_scan(scan_r)

    def add_scan(self, s):
        self.scans.append(s)
        self.size += s.size
        self.size0 += s.size
        self.newest = max(self.newest, s.newest)

    def key(self):
        return self.rule + ':' + norm(self.paths[0]) if self.paths else self.rule + ':' + self.what

    def set(self, status, reason):
        self.status, self.reason = status, reason
        return self


# ------------------------------------------------------------------------------------------------------------- the run
class Run:
    def __init__(self, cfg, apply=False, guard=False, only=None, out=print):
        self.cfg = cfg
        self.apply = apply
        self.guard = guard
        self.only = only
        self.out = out
        self.t0 = time.monotonic()
        self.today = dt.date.today()
        self.cands = []
        self.planned = {}        # path -> size: deleted (apply) or would be deleted (dry), for overlap checks
        self.planned_bytes = 0
        self.freed = 0
        self.notes = []          # waiting items found this run (for disk-plan.md)
        self.step_notes = []
        self._procs = None
        self._procs_at = 0.0
        self._tasks = None
        self._walk = None
        self._site = None
        self._corpus = None
        self._show = {}
        self._urls = {}
        self._fetched = {}
        self._installed = None
        self.seen = self._load_json(cfg.seen_json, {})
        self.seen_changed = False
        self.pretend_free = None
        self.guard_line = ''
        self.current_rule = None
        self.needed = []         # folders kept because a script uses them: a bigger item holding one is kept too
        self.listed_before = self._load_json(cfg.listed_json, {})   # key -> {'t': first listed, 'size': size then, 'seen': last listed}
        self.listed = dict(self.listed_before)
        self.showchecks = self._load_json(cfg.showcheck_json, {})
        self.showchecks_changed = False
        self.decodes = 0
        self.decode_secs = 0.0
        self._offsite = None
        self._newest_show = None
        self.lock_fd = None
        self._hashes = {}        # R17: path -> ((size, change time), sha256), so one run reads each file once
        self._r17_tracked = None
        self.proving_at_delete = False   # True while delete() re-runs a proof (R17 reads both copies again then)

    # ---- small state files
    @staticmethod
    def _load_json(p, default):
        try:
            with open(p, encoding='utf-8') as f:
                return json.load(f)
        except (OSError, ValueError):
            return default

    @staticmethod
    def _save_json(p, data):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        tmp = p + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=1)
        os.replace(tmp, p)

    def rule_live(self, rule):
        first = self.seen.get(rule)
        return bool(first) and first < self.today.isoformat()

    def mark_seen(self, rule):
        if not self.seen.get(rule):
            self.seen[rule] = self.today.isoformat()
            self.seen_changed = True

    def run_time_left(self):
        return RUN_SECONDS - (time.monotonic() - self.t0)

    # ---- processes and tasks
    def procs(self, fresh=False):
        if self._procs is None or now_ts() - self._procs_at > (15 if fresh else 60):
            rc, out, _ = run_cmd(['powershell', '-NoProfile', '-NonInteractive', '-Command',
                                  'Get-CimInstance Win32_Process | Select-Object ProcessId,Name,ExecutablePath,CommandLine,CreationDate | ConvertTo-Json -Compress'],
                                 timeout=90)
            rows = []
            if rc == 0 and out.strip():
                try:
                    data = json.loads(out)
                    if isinstance(data, dict):
                        data = [data]
                    me = os.getpid()
                    for d in data:
                        if d.get('ProcessId') == me:
                            continue
                        created = 0.0
                        m = re.search(r'/Date\((\d+)', str(d.get('CreationDate') or ''))
                        if m:
                            created = int(m.group(1)) / 1000.0
                        rows.append({'pid': d.get('ProcessId'), 'name': (d.get('Name') or '').lower(),
                                     'exe': norm(d.get('ExecutablePath') or ''), 'cmd': norm(d.get('CommandLine') or ''), 'created': created})
                except ValueError:
                    rows = None
            else:
                rows = None
            self._procs = rows
            self._procs_at = now_ts()
        return self._procs

    def proc_using(self, path):
        """A running program whose program file or command line names this path. None list = cannot check = in use."""
        rows = self.procs()
        if rows is None:
            return 'could not list the running programs'
        n = norm(path)
        for r in rows:
            if (r['exe'] and (r['exe'] == n or r['exe'].startswith(n + '/'))) or (n in r['cmd']):
                return f"{r['name']} (process {r['pid']}) names it"
        return None

    def proc_named(self, *needles, name=None):
        rows = self.procs()
        if rows is None:
            return 'could not list the running programs'
        for r in rows:
            if name and (r['name'] == name or fnmatch.fnmatch(r['name'], name)):
                return f"{r['name']} (process {r['pid']}) is running"
            for nd in needles:
                if nd and nd.lower() in r['cmd']:
                    return f"{r['name']} (process {r['pid']}) is running ({nd})"
        return None

    def unreal_running(self):
        return self.proc_named(name='unrealeditor*')

    def blocker(self, b):
        """'name:x.exe' = a program with that name runs; 'recent:text' = a command line with that text started in the last
        30 minutes (an npx still installing; a long-running npx server started hours ago runs from its own folder); else any
        command line with that text."""
        if b.startswith('name:'):
            return self.proc_named(name=b[5:])
        if b.startswith('recent:'):
            rows = self.procs()
            if rows is None:
                return 'could not list the running programs'
            for r in rows:
                if b[7:].lower() in r['cmd'] and (not r['created'] or now_ts() - r['created'] < 1800):
                    return f"{r['name']} (process {r['pid']}) started recently ({b[7:]})"
            return None
        return self.proc_named(b)

    def news_busy(self):
        """The news is still being made or published right now (any of its scripts or Unreal runs), or it is before noon and
        today's show is not there yet. Returns why, or None."""
        if self.cfg.test:
            return getattr(self.cfg, 'fake_news_busy', None)
        u = self.proc_named(*NEWS_BUSY) or self.unreal_running()
        if u:
            return u
        if self.cfg.ignore_clock:
            return None
        mp4 = os.path.join(self.cfg.neck, 'Saved', 'MovieRenders', f'Ep_{self.today.strftime("%Y%m%d")}.mp4')
        try:
            has_show = os.path.getsize(mp4) > self.cfg.show_min
        except OSError:
            has_show = False
        if not has_show and dt.datetime.now().hour < 12 and os.path.isdir(self.cfg.neck):
            return "today's news show is not finished yet (the render may retry until noon)"
        return None

    def newest_show_day(self):
        """The newest day with a finished show file. A news folder newer than this is never treated as old (a wrong clock)."""
        if self._newest_show is None:
            best = dt.date.min
            mr = os.path.join(self.cfg.neck, 'Saved', 'MovieRenders')
            try:
                for f in os.listdir(mr):
                    m = re.fullmatch(r'Ep_(\d{4})(\d{2})(\d{2})\.mp4', f)
                    d = parse_day(*m.groups()) if m else None
                    if d and d > best:
                        best = d
            except OSError:
                pass
            self._newest_show = best
        return self._newest_show

    def tasks_text(self):
        if self._tasks is None:
            rc, out, _ = run_cmd(['schtasks', '/query', '/fo', 'csv', '/v'], timeout=90)
            if rc != 0:
                self._tasks = False
            else:
                parts = []
                for row in csv.reader(io.StringIO(out)):
                    if len(row) > 9 and row[0] != 'HostName':
                        parts.append(' '.join(row[8:10]))
                        parts.append(' '.join(x for x in row if '\\' in x or '/' in x))
                self._tasks = norm(' \n'.join(parts))
        return self._tasks

    # ---- refusals: the NEVER list wins
    def refuse(self, p, c):
        cfg = self.cfg
        a = os.path.abspath(str(p))
        n = norm(a)
        h = norm(cfg.home)
        if not n.startswith(h + '/'):
            return 'outside the user folder'
        rel = n[len(h) + 1:]
        if rel.count('/') < 1:
            return 'too close to the top of the user folder'
        for w in (R17_REFUSED_WORDS if c.rule == 'R17' else REFUSED_WORDS):
            if w in n:
                return f'the path contains "{w}" (never touched)'
        if c.rule == 'R17':
            why = r17_never(self, a)
            if why:
                return why
        lk = link_on_the_way(a, cfg.home)
        if lk:
            return f'goes through a link ({plain(lk)}): links are never followed'
        if any(re.search(r'~\d', part) for part in rel.split('/')):
            return 'the path uses a short (8.3) name: never followed (the NEVER list reads real names)'
        odd = odd_name(p)
        if odd:
            return f'odd name "{odd}" (ends in a dot or a space): kept'
        try:
            real = os.path.realpath(a)
        except (OSError, ValueError):
            return 'could not read its real name: kept'
        if norm(real) != n:
            return f'the path is written differently from its real name ({plain(real)}): never followed'
        never = never_reason(rel, c.rule, self)
        if never:
            return never
        roots = RULE_ROOTS[c.rule](cfg)
        if not any(under(a, r, strict=(c.rule != 'R9')) for r in roots):   # R9's places are the cache folders themselves
            return 'outside the places this rule may look'
        if norm(a) in self.done_products():
            return 'named as a finished product in a DONE line'
        return None

    # ---- lazy shared helpers
    def walk(self):
        if self._walk is None:
            t = time.monotonic()
            self._walk = BuildWalk(self)
            self.out(f'  (build-area search: {time.monotonic() - t:.0f} s, {len(self._walk.frames)} frame folders, '
                     f'{len(self._walk.deps)} helper-code folders, {len(self._walk.clones)} copies)')
        return self._walk

    def site(self):
        if self._site is None:
            self._site = SiteIndex(self)
        return self._site

    def done_lines(self):
        return self.walk().done_lines()

    def done_products(self):
        if self._walk is None or self._walk.done is None:
            return set()
        out = set()
        for d in self._walk.done:
            for p in d['paths']:
                out.add(norm(p))
        return out

    def fetch(self, repo):
        if repo not in self._fetched:
            if not self.cfg.network:
                self._fetched[repo] = False
            else:
                rc, _, err = git(repo, 'fetch', 'origin', '--quiet', timeout=120)
                self._fetched[repo] = (rc == 0)
        return self._fetched[repo]

    def url_ok(self, url):
        if url in self._urls:
            return self._urls[url]
        ok = False
        if self.cfg.network:
            for method, headers in (('HEAD', {}), ('GET', {'Range': 'bytes=0-0'})):
                try:
                    req = urllib.request.Request(url, method=method, headers=dict(headers, **{'User-Agent': 'hb-daily-cleanup/1.0'}))
                    with urllib.request.urlopen(req, timeout=20) as r:
                        ok = r.status == 200 or (method == 'GET' and r.status == 206)
                    break
                except urllib.error.HTTPError as e:
                    if e.code in (403, 405, 501) and method == 'HEAD':
                        continue
                    break
                except Exception:
                    break
        self._urls[url] = ok
        return ok

    def show_check(self, d):
        """The news show of day d: Ep_<YYYYMMDD>.mp4 over 10 MB whose length is at least 90% of plan.json frames / fps."""
        if d in self._show:
            return self._show[d]
        cfg = self.cfg
        tag = d.strftime('%Y%m%d')
        mp4 = os.path.join(cfg.neck, 'Saved', 'MovieRenders', f'Ep_{tag}.mp4')
        day = os.path.join(cfg.neck, 'NewsAudio', d.isoformat())
        res = (False, '')
        try:
            size = os.path.getsize(mp4)
        except OSError:
            res = (False, f'no finished show file Ep_{tag}.mp4')
        else:
            if size <= cfg.show_min:
                res = (False, f'the show file is only {size / MB:.1f} MB')
            elif not (os.path.isfile(os.path.join(day, 'script.json')) and os.path.isfile(os.path.join(day, 'plan.json'))):
                res = (False, 'script.json or plan.json is missing from the day folder')
            else:
                try:
                    with open(os.path.join(day, 'plan.json'), encoding='utf-8') as f:
                        plan = json.load(f)
                    want = float(plan.get('frames')) / float(plan.get('fps') or 24)
                except Exception:
                    want = None
                secs = media_seconds(mp4)
                if want is None:
                    res = (False, 'could not read the show length from plan.json')
                elif secs is None:
                    res = (False, 'ffprobe could not read the show file')
                elif secs < 0.9 * want:
                    res = (False, f'the show is {secs:.0f} s, shorter than 90% of the planned {want:.0f} s')
                else:
                    res = (True, f'show Ep_{tag}.mp4 is {size / MB:.0f} MB and {secs / 60:.1f} min (plan {want / 60:.1f} min)')
        if res[0]:   # the length in the file's index survives damage later in the file: play it through once (cached)
            ok, why = self.show_decoded(mp4)
            res = (ok, res[1] + '; ' + why) if ok else (False, why)
        self._show[d] = res
        return res

    def show_decoded(self, mp4):
        """A full play-through of the file with ffmpeg (every frame decoded, no error). Cached by size + change time."""
        try:
            st = os.stat(mp4)
        except OSError:
            return False, f'{os.path.basename(mp4)} is missing'
        name = os.path.basename(mp4)
        hit = self.showchecks.get(name)
        if hit and hit.get('size') == st.st_size and abs(float(hit.get('mtime', 0)) - st.st_mtime) < 0.01:
            return (True, 'it played through with no errors') if hit.get('ok') else (False, f'{name} did not play through cleanly ({hit.get("err", "")[:80]})')
        if self.decodes >= DECODE_MAX_PER_RUN or self.decode_secs >= DECODE_BUDGET:
            return False, f'the full play-through check of {name} waits for a later run ({DECODE_MAX_PER_RUN} per run)'
        ff = ffprobe_path()
        ffm = os.path.join(os.path.dirname(ff), 'ffmpeg.exe' if os.name == 'nt' else 'ffmpeg') if ff else ''
        if not ffm or not os.path.isfile(ffm):
            ffm = shutil.which('ffmpeg') or ''
        if not ffm:
            return False, 'ffmpeg is not here, so the show could not be played through'
        t = time.monotonic()
        rc, out, err = run_cmd([ffm, '-nostdin', '-v', 'error', '-xerror', '-i', mp4, '-map', '0', '-f', 'null', '-'], timeout=900)
        self.decodes += 1
        self.decode_secs += time.monotonic() - t
        ok = rc == 0 and not err.strip()
        self.showchecks[name] = {'size': st.st_size, 'mtime': st.st_mtime, 'ok': ok, 'err': (err or '').strip()[:300], 'at': fmt_time()}
        self.showchecks_changed = True
        return (True, 'it played through with no errors') if ok else (False, f'{name} did not play through cleanly ({(err or "timed out").strip()[:80]})')

    def show_offsite(self, d):
        """The off-MSI backup holds this day's show file: its manifest lists Ep_<date>.mp4 at the same size and change time,
        and the upload is complete. Until the backup covers the shows, R1/R2 keep what could film the day again."""
        # 12/23/2026: the off-MSI backup bucket was emptied for Supabase Free and the backup task is off, but its manifest
        # still says 84 shows are backed up. Fail closed: no show counts as copied off the MSI until a real backup exists again.
        return False, 'the off-MSI backup was emptied 12/22-23 (Supabase Free); no show has a copy off the MSI'
        if self._offsite is None:
            self._offsite = {}
            m = self._load_json(self.cfg.offsite_manifest, {})
            blobs = m.get('blobs', {}) if isinstance(m, dict) else {}
            for sname, s in (m.get('sets', {}) if isinstance(m, dict) else {}).items():
                for rel, e in (s.get('files', {}) if isinstance(s, dict) else {}).items():
                    base = rel.replace('\\', '/').rsplit('/', 1)[-1]
                    if re.fullmatch(r'Ep_\d{8}\.mp4', base, re.I) and isinstance(e, dict):
                        if blobs.get(e.get('sha256'), {}).get('complete'):
                            self._offsite[base.lower()] = e
        tag = d.strftime('%Y%m%d')
        mp4 = os.path.join(self.cfg.neck, 'Saved', 'MovieRenders', f'Ep_{tag}.mp4')
        e = self._offsite.get(f'ep_{tag}.mp4')
        if not e:
            return False, f'Ep_{tag}.mp4 has no copy off the MSI yet'
        try:
            st = os.stat(mp4)
        except OSError:
            return False, f'Ep_{tag}.mp4 is missing'
        if e.get('src_size', e.get('size')) != st.st_size or abs(float(e.get('src_mtime', e.get('mtime', 0))) - st.st_mtime) >= 0.01:
            return False, f'the off-MSI copy of Ep_{tag}.mp4 is not the same file'
        return True, 'the show has a full copy off the MSI'

    def installed_apps(self):
        if self._installed is None:
            apps = []
            try:
                import winreg
                for hive, key in ((winreg.HKEY_CURRENT_USER, r'Software\Microsoft\Windows\CurrentVersion\Uninstall'),
                                  (winreg.HKEY_LOCAL_MACHINE, r'Software\Microsoft\Windows\CurrentVersion\Uninstall'),
                                  (winreg.HKEY_LOCAL_MACHINE, r'Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall')):
                    try:
                        k = winreg.OpenKey(hive, key)
                    except OSError:
                        continue
                    i = 0
                    while True:
                        try:
                            sub = winreg.EnumKey(k, i)
                        except OSError:
                            break
                        i += 1
                        try:
                            sk = winreg.OpenKey(k, sub)
                            name = winreg.QueryValueEx(sk, 'DisplayName')[0]
                            try:
                                ver = winreg.QueryValueEx(sk, 'DisplayVersion')[0]
                            except OSError:
                                ver = ''
                            apps.append((str(name), str(ver)))
                        except OSError:
                            pass
            except ImportError:
                pass
            self._installed = apps
        return self._installed

    # ---- hidden users: no script names the path
    def corpus(self, deadline):
        if self._corpus is None:
            t = time.monotonic()
            self._corpus = build_corpus(self.cfg, deadline)
            self.out(f'  (script search: read {len(self._corpus)} files, {sum(len(x[2]) for x in self._corpus) / MB:.0f} MB, {time.monotonic() - t:.0f} s)')
        return self._corpus

    def hidden_users(self, cands):
        need = [c for c in cands if c.status == 'delete' and c.needles]
        if not need:
            return
        try:
            corpus = self.corpus(time.monotonic() + STEP_SECONDS)
        except StepTimeout:
            for c in need:
                c.set('keep', 'could not finish the "does any script use it" search in time')
            return
        for c in need:
            own = [norm(p) for p in c.paths]
            bneedles = [(nd, nd.encode('utf-8')) for nd in c.needles]
            # a path built from pieces: "accumulation-sort" / "work", os.path.join(D, 'phobos-ep6', 'frames')
            pieces = []
            for nd in c.needles:
                parts = [x for x in nd.split('/') if x]
                if len(parts) >= 2:
                    a, b = parts[-2].encode('utf-8'), parts[-1].encode('utf-8')
                    rx = re.compile(rb'(?<![\w.-])' + re.escape(a) + rb'["\']\s*(?:/|,|\+)\s*[rbfu]?["\']' + re.escape(b) + rb'(?![\w.-])')
                    pieces.append((nd, a, b, rx))
            # the project's own scripts naming the folder from inside the project ('work/tiers.json', "pil", W0 / "renders")
            local = []
            checks = c.local_checks if c.local_checks is not None else c.paths[:1]
            if c.local_root and not c.proof.startswith('DONE '):   # a builder's DONE line wins
                root_n = norm(c.local_root)
                names = set()
                for t in checks:
                    if not under(t, c.local_root):
                        continue
                    rel = os.path.relpath(t, c.local_root).replace('\\', '/').lower()
                    # the path from the project down counts in any script or config; the bare folder name only in real code
                    # (a data file like PROPOSED-tiers.json names every repo in quotes without reading its folder)
                    names |= {(rel, '/' not in rel), (rel.rsplit('/', 1)[-1], True)}
                local = [(root_n, n_, code_only_, local_name_rx(n_, code_only_)) for n_, code_only_ in names if len(n_) >= 3]
            hit = None
            for path_n, is_md, text in corpus:
                if is_md and c.code_only:
                    continue
                if any(path_n.startswith(o + '/') for o in own):
                    continue
                for nd, bnd in bneedles:
                    if bnd in text:
                        hit = (path_n, nd)
                        break
                if not hit:
                    for nd, a, b, rx in pieces:
                        if a in text and b in text and rx.search(text):
                            hit = (path_n, nd + ' (written in pieces)')
                            break
                if not hit and local and not is_md:
                    for root_n, n_, code_only_, rx in local:
                        if code_only_ and os.path.splitext(path_n)[1] not in REAL_CODE_EXT:
                            continue
                        if path_n.startswith(root_n + '/') and rx.search(text):
                            hit = (path_n, n_ + ' (from inside its own project)')
                            break
                if hit:
                    break
            if hit:
                c.set('keep', f'a script or project note names it ("{hit[1]}" in {hit[0]})')
                self.needed.extend(own)
            else:
                c.proof += '; no script or project note names it'

    # ---- one step = one rule
    def step(self, rule, opts, deep):
        if self.only and rule not in self.only:
            return []
        if self.run_time_left() <= 0:
            self.step_notes.append(f'{rule}: skipped, the run reached its 45-minute limit')
            return []
        if rule in WALK_RULES and not (rule == 'R3' and opts.get('part') == 'news'):
            self.walk()      # the shared build-area search has its own 5-minute limit
        deadline = time.monotonic() + min(STEP_SECONDS, max(5, self.run_time_left()))
        cands = []
        global SCAN_GUARD
        self.current_rule = rule
        SCAN_GUARD = self.content_guard(rule)
        try:
            try:
                for c in FINDERS[rule](self, deep, opts, deadline):
                    if c.part is None:
                        c.part = opts.get('part')
                    cands.append(c)
            except StepTimeout:
                self.step_notes.append(f'{rule}: the search ran past 5 minutes; what it found stays this run')
                for c in cands:
                    c.set('keep', 'the search ran past 5 minutes: kept until it can finish')
                self.cands.extend(cands)
                return cands
            except Exception as e:   # one surprise keeps this rule's items; the run goes on
                self.step_notes.append(f'{rule}: the search hit an error ({type(e).__name__}: {e}); its items stay this run')
                self.log_error(f'{rule} search error: {type(e).__name__}: {e}')
                for c in cands:
                    c.set('keep', f'the search hit an error: {type(e).__name__}')
                self.cands.extend(cands)
                return cands
            self.mark_seen(rule)
            for c in cands:
                if c.status == 'new':
                    try:
                        self.evaluate(c)
                    except StepTimeout:
                        c.set('keep', 'the proof ran past 5 minutes')
                    except Exception as e:   # a proof that errors = keep
                        c.set('keep', f'could not prove: {type(e).__name__}: {e}')
            try:
                self.hidden_users(cands)
            except Exception as e:
                for c in cands:
                    if c.status == 'delete':
                        c.set('keep', f'the "does any script use it" search hit an error: {type(e).__name__}')
            self._step_delete(rule, cands, deadline)
        finally:
            SCAN_GUARD = None
            self.current_rule = None
        self.cands.extend(cands)
        return cands

    def content_guard(self, rule):
        """Called for every file and folder INSIDE a candidate: the NEVER list, the never-touched words, DONE products."""
        h = norm(self.cfg.home)
        hl = len(h) + 1
        products = self.done_products()
        git_copy = rule in ('R6', 'R7')        # tracked files of a git copy are on GitHub; its folders may be named anything
        tool_cmd = rule in ('R9', 'R11')       # a tool's own clear command inside its own cache

        def g(path):
            n = norm(path)
            if not n.startswith(h + '/'):
                return 'outside the user folder'
            if n in products:
                return 'a finished product named in a DONE line'
            rel = n[hl:]
            if not (git_copy or tool_cmd):
                for w in CONTENT_WORDS:
                    if w in rel:
                        return f'"{w}" is never touched'
            return never_reason(rel, rule, self)
        return g

    def _step_delete(self, rule, cands, deadline):
        for c in sorted(cands, key=lambda c: -c.size):
            if c.status != 'delete':
                continue
            if any(under(p, q, strict=False) for p in c.paths for q in self.planned):
                c.set('covered', 'already inside another item on this list')
                continue
            inside = next((nd for nd in self.needed for p in c.paths if under(nd, p, strict=False)), None)
            if inside:
                c.set('keep', f'it holds {inside}, which a script uses (kept by an earlier rule)')
                continue
            if not self.apply:   # an earlier item inside this one is already counted
                inner = sum(sz for q, sz in self.planned.items() if any(under(q, p) for p in c.paths))
                if inner:
                    c.size = max(0, c.size - inner)
                    c.note = (c.note + '; ' if c.note else '') + f'size shown without {gb(inner)} already listed inside it'
            if c.size > MAX_ITEM_BYTES:
                c.set('wait', 'over 40 GB in one piece: listed for the main seat, not deleted by the sweep')
                self.notes.append(f'{c.what} ({gb(c.size)}) is over 40 GB in one piece: an AI should look at it.')
                continue
            if self.planned_bytes + c.size > MAX_RUN_BYTES:
                c.set('wait', 'waits for the next run (150 GB per run limit)')
                continue
            if not self.rule_live(rule):
                c.note = (c.note + '; ' if c.note else '') + 'new rule: its first day is list-only, it goes live tomorrow'
                if self.apply:
                    c.set('wait', 'new rule: its first day is list-only, it goes live tomorrow')
                    continue
            lw = self.list_wait(c)
            if lw:
                c.note = (c.note + '; ' if c.note else '') + lw
                if self.apply:
                    c.set('wait', lw)
                    continue
            if self.apply:
                clock = self.clock_ok(rule)
                if clock:
                    c.set('wait', clock)
                    continue
                if self.run_time_left() <= 0 or time.monotonic() > deadline + 600:
                    c.set('wait', 'the run reached its time limit; next run')
                    continue
                try:
                    self.delete(c)
                except Exception as e:   # one surprise keeps this item; the run goes on
                    c.set('failed' if c.freed else 'keep', f'error while deleting: {type(e).__name__}: {e}')
                    self.log_error(f'{c.what}: error while deleting: {type(e).__name__}: {e}')
                if c.status == 'deleted':
                    for p in c.paths:
                        self.planned[p] = 0
                    self.planned_bytes += c.freed
                    if c.on_deleted:
                        try:
                            c.on_deleted(self)
                        except Exception as e:
                            self.log_error(f'{c.what}: after-delete note failed: {type(e).__name__}: {e}')
            else:
                for i, p in enumerate(c.paths):
                    self.planned[p] = c.size if i == 0 else 0
                self.planned_bytes += c.size

    def list_wait(self, c):
        """The per-item list day: an item is deleted only if an earlier run listed it at least 20 hours ago at a size within
        10% of now. Things that just appeared (frames copied in with old dates, a scratch named an hour ago) get one full day
        on the list first. Records the item. Returns a reason to wait, or None."""
        key = c.key()
        now = now_ts()
        prev = self.listed_before.get(key)
        size = c.size0 or c.size
        same = bool(prev) and abs(size - float(prev.get('size', -1))) <= 0.10 * max(size, float(prev.get('size', 0)), 1)
        if same:
            self.listed[key] = dict(prev, seen=now)
        else:
            self.listed[key] = {'t': now, 'size': size, 'seen': now, 'what': c.what[:120]}
        exempt = (c.rule, c.part) in NO_LIST_WAIT or (c.rule, 'cmd') in NO_LIST_WAIT and c.kind == 'cmd' \
            or (self.guard and c.rule == 'R3' and c.part == 'news')
        if exempt:
            return None
        if not same:
            return 'first time on the list at this size: it waits one day before it can be cleared'
        hours = (now - float(prev.get('t', now))) / 3600
        if hours < LISTED_WAIT_HOURS:
            return f'on the list {hours:.0f} hours; it waits {LISTED_WAIT_HOURS} hours before it can be cleared'
        return None

    def evaluate(self, c):
        if c.odd:
            return c.set('refused', f'odd name "{c.odd}" (ends in a dot or a space): Windows would read it as another name, so it is kept')
        for p in c.paths:
            why = self.refuse(p, c)
            if why:
                return c.set('refused', why)
        for s in c.scans:
            if s.is_link:
                return c.set('refused', 'it is a link (junction or shortcut): links are never followed')
            if s.never:
                return c.set('refused', f'it holds something on the NEVER list: {s.never}')
            if s.has_secret and c.kind != 'cmd':   # a tool clearing its own download cache (public packages' test keys) is fine
                return c.set('refused', 'it holds a secrets file (.env or a key file)')
            if s.has_git and not c.allow_git and c.kind != 'cmd':   # uv keeps git checkouts in its own cache
                return c.set('refused', 'it holds a git folder')
            if s.has_link and (c.kind == 'worktree' or c.rule == 'R7'):   # git, not this script, would remove it
                return c.set('refused', 'it holds a link (junction or shortcut); a git copy with a link inside is not removed')
            if s.errors:
                return c.set('keep', f'could not read {s.errors} things inside it')
        if all(s.missing for s in c.scans) and c.kind == 'paths' and c.scans:
            return c.set('keep', 'it is already gone')
        if c.kind == 'paths':
            for p in c.paths:
                if os.path.isfile(xp(p)) and not path_is_link(p):
                    u = file_in_use(p)
                    if u:
                        return c.set('keep', f'in use: {os.path.basename(p)}: {u}')
        if not c.exempt_24h and c.newest and age_days(c.newest) < 1.0:
            return c.set('keep', 'changed in the last day')
        if c.min_quiet and c.newest and age_days(c.newest) < c.min_quiet:
            return c.set('keep', f'still changing: newest file is {age_days(c.newest):.1f} days old, the rule waits {c.min_quiet:g}')
        ok, text = c.prove_fn(self) if c.prove_fn else (False, 'no proof step')
        c.proof = text
        if not ok:
            return c.set('keep', text)
        return c.set('delete', text)

    def clock_ok(self, rule):
        """Run windows (RULES.md 'When it runs'). Returns a reason to wait, or None."""
        if self.cfg.ignore_clock:
            return None
        t = dt.datetime.now().time()
        mins = t.hour * 60 + t.minute
        guard_window = 1 * 60 + 50 <= mins < 3 * 60 + 30
        day_window = 9 * 60 <= mins < 21 * 60 + 30
        if self.guard and guard_window:
            if rule == 'R2' and mins >= 3 * 60 + 15:
                return "Unreal's files only before 3:15 AM in the news guard (Unreal opens at 3:50)"
            return None
        if rule in ('R2', 'R15') and not (9 * 60 <= mins < 21 * 60):
            return 'Unreal files only 9 AM-9 PM (or inside the news guard)'
        if day_window:
            return None
        return 'outside the cleanup hours (never 9:30 PM-9 AM, except the news guard 1:50-3:30 AM)'

    # ---- deleting
    def delete(self, c):
        self.proving_at_delete = True
        try:
            ok, text = c.prove_fn(self) if c.prove_fn else (False, 'no proof step')
        finally:
            self.proving_at_delete = False
        if not ok:
            return c.set('keep', 'proof failed at delete time: ' + text)
        c.proof = text
        for p in c.paths:
            why = self.refuse(p, c)
            if why:
                return c.set('refused', why)
        self.procs(fresh=True)
        for p in (c.paths if c.kind != 'cmd' else []):
            u = self.proc_using(p)
            if u:
                return c.set('keep', f'in use: {u}')
        if c.blockers:
            for b in c.blockers:
                u = self.blocker(b)
                if u:
                    return c.set('keep', f'in use: {u}')
        if c.kind == 'paths':
            self._delete_paths(c)
        elif c.kind == 'worktree':
            self._delete_worktree(c)
        elif c.kind == 'cmd':
            self._run_tool(c)
        if c.status == 'deleted':
            self.freed += c.freed
            self.log_deletion(c)

    def _restore(self, renamed):
        bad = []
        for orig, t in renamed:
            try:
                os.rename(xp(t), xp(orig))
            except OSError as e:
                bad.append(f'{plain(t)} ({e.strerror or e})')
        if bad:
            self.log_error('could not rename back: ' + '; '.join(bad) + ' - an AI should rename these back by hand')
        return bad

    def _still_quiet(self, c, renamed, files):
        """Right after the rename (no program can reach the folder by its name now): look again. Changed inside the rule's
        quiet time, or grown over 1% since it was listed = rename it back and keep it."""
        quiet = max(0.0 if c.exempt_24h else 1.0, c.min_quiet)
        total, newest = 0, 0.0
        for _, t in renamed:
            s = scan(t, newest_skip=('.git',) if c.allow_git else (), guard=False)
            if s.errors or s.missing:
                return 'could not read it again right before deleting'
            total += s.size
            newest = max(newest, s.newest)
        for p in files:
            try:
                st = os.lstat(xp(p))
            except OSError:
                return 'could not read it again right before deleting'
            total += st.st_size
            newest = max(newest, stat_newest(st))
        if quiet and newest and age_days(newest) < quiet:
            return f'changed while being checked (newest file {age_days(newest):.1f} days old)'
        if c.size0 and total > c.size0 * 1.01 + MB:
            return f'it grew while being checked ({gb(c.size0)} -> {gb(total)})'
        return None

    def _delete_paths(self, c):
        stamp = dt.datetime.now().strftime('%H%M%S')
        renamed = []   # (original, temporary)
        files = []
        for p in c.paths:
            if not os.path.lexists(xp(p)):
                continue
            if os.path.isdir(xp(p)) and not path_is_link(p):
                tmp = p + f'.hb-cleanup-{stamp}'
                try:
                    os.rename(xp(p), xp(tmp))
                    renamed.append((p, tmp))
                except OSError as e:
                    self._restore(renamed)
                    return c.set('keep', f'in use: Windows refused to rename {os.path.basename(p)} ({e.strerror or e})')
            else:
                u = file_in_use(p)
                if u:
                    self._restore(renamed)
                    return c.set('keep', f'in use: {os.path.basename(p)}: {u}')
                files.append(p)
        try:   # nothing is deleted yet: any surprise here renames everything back
            why = self._still_quiet(c, renamed, files)
            if why:
                self._restore(renamed)
                return c.set('keep', why)
            for orig, t in renamed:
                if c.save == 'notes':
                    ok, why = save_notes(self.cfg, t, orig, c.rule, self.today)
                elif c.save == 'untracked':
                    ok, why, keep_list = untracked_report(t)
                    if ok:
                        ok, why = save_untracked(self.cfg, t, orig, c.rule, self.today, keep_list)
                else:
                    ok, why = True, ''
                if not ok:
                    self._restore(renamed)
                    return c.set('keep', 'could not save its notes first: ' + why)
        except Exception as e:
            self._restore(renamed)
            return c.set('keep', f'error before deleting (renamed back): {type(e).__name__}: {e}')
        freed, errs = 0, []
        for p in files:
            try:
                sz = os.lstat(xp(p)).st_size
                remove_file(p)
                freed += sz
            except OSError as e:
                errs.append(f'{os.path.basename(p)}: {e.strerror or e}')
        for orig, t in renamed:
            f, e2 = remove_tree(t)
            freed += f
            errs.extend(e2[:3])
            if e2:
                errs.append(f'the rest is left in {plain(t)}')
        c.freed = freed
        if errs:
            c.set('deleted' if freed else 'failed', 'partly deleted: ' + '; '.join(errs[:4]))
        else:
            c.set('deleted', 'deleted')

    def _delete_worktree(self, c):
        wt = c.paths[0]
        tmp = wt + '.hb-cleanup-check'
        try:   # the rename test: Windows refuses it if anything inside is open
            os.rename(xp(wt), xp(tmp))
            os.rename(xp(tmp), xp(wt))
        except OSError as e:
            if os.path.exists(xp(tmp)) and not os.path.exists(xp(wt)):
                try:
                    os.rename(xp(tmp), xp(wt))
                except OSError:
                    pass
            return c.set('keep', f'in use: Windows refused to rename it ({e.strerror or e})')
        s = scan(wt, newest_skip=('.git',), guard=False)
        quiet = max(1.0, c.min_quiet)
        if s.errors or (s.newest and age_days(s.newest) < quiet) or (c.size0 and s.size > c.size0 * 1.01 + MB):
            return c.set('keep', 'changed while being checked')
        ok, why, keep_list = untracked_report(wt)
        if not ok:
            return c.set('keep', why)
        ok, why = save_untracked(self.cfg, wt, wt, c.rule, self.today, keep_list)
        if not ok:
            return c.set('keep', 'could not save its notes first: ' + why)
        before = c.size
        rc, out, err = git(c.repo, 'worktree', 'remove', '--force', wt, timeout=300)
        git(c.repo, 'worktree', 'prune', timeout=60)
        if rc != 0:
            return c.set('failed', f'git worktree remove failed: {(err or out).strip()[:200]}')
        left = scan(wt).size if os.path.exists(xp(wt)) else 0
        c.freed = max(0, before - left)
        c.set('deleted', 'removed with git worktree remove')

    def _run_tool(self, c):
        before = sum(scan(p).size for p in c.paths)
        rc, out, err = run_cmd(c.cmd, timeout=300)
        after = sum(scan(p).size for p in c.paths)
        c.freed = max(0, before - after)
        if rc != 0:
            return c.set('failed' if not c.freed else 'deleted', f'the tool said: {(err or out).strip()[:200]}')
        c.set('deleted', f'cleared by its own command ({" ".join(c.cmd[-4:])})')

    # ---- logs
    def log_deletion(self, c):
        os.makedirs(os.path.dirname(self.cfg.log_md), exist_ok=True)
        new = not os.path.exists(self.cfg.log_md)
        with open(self.cfg.log_md, 'a', encoding='utf-8') as f:
            if new:
                f.write('# Cleanup log (tools/daily_cleanup.py)\n\nEvery deletion, newest at the bottom. Rules: projects/msi-cleanup/RULES.md.\n\n'
                        '| When | Path | Size | Rule | Proof |\n|---|---|---|---|---|\n')
            paths = '<br>'.join(plain(p) for p in c.paths[:6]) + (f'<br>(+{len(c.paths) - 6} more)' if len(c.paths) > 6 else '')
            proof = (c.proof + ('' if c.reason == 'deleted' else f' [{c.reason}]')).replace('|', '/')
            f.write(f'| {fmt_time()} | {paths} | {gb(c.freed)} | {c.rule} {TITLES[c.rule]} | {proof} |\n')

    def log_line(self, text):
        os.makedirs(os.path.dirname(self.cfg.log_md), exist_ok=True)
        new = not os.path.exists(self.cfg.log_md)
        with open(self.cfg.log_md, 'a', encoding='utf-8') as f:
            if new:
                f.write('# Cleanup log (tools/daily_cleanup.py)\n\nEvery deletion, newest at the bottom. Rules: projects/msi-cleanup/RULES.md.\n\n'
                        '| When | Path | Size | Rule | Proof |\n|---|---|---|---|---|\n')
            f.write(f'| {fmt_time()} | (run) | | | {text} |\n')

    def log_error(self, text):
        self.step_notes.append('error: ' + text)
        if self.apply:
            try:
                self.log_line('ERROR ' + text.replace('|', '/'))
            except OSError:
                pass


# ----------------------------------------------------------------------------------------------------------- NEVER list
NEVER_EXACT = {   # these folders themselves are never a candidate (things inside them may be, by their own rule)
    'projects/necklace-unreal': 'the news studio project', 'projects/necklace-unreal/saved': "the news studio's Saved folder",
    'projects/necklace-unreal/saved/movierenders': 'the folder of the finished news shows',
    'projects/necklace-unreal/newsaudio': 'the news days folder', 'projects/necklace-unreal/content/newsaudio': "Unreal's news days folder",
    'projects/necklace-unreal/content/cinematics': "Unreal's news sequences", 'projects/turkey-work': 'holds the finished Turkey clip',
    'projects/turkey-work/trailer': 'holds the finished Turkey clip',
}
_NEVER_FIXED = None


def never_reason(rel, rule, run):
    """rel: path below the user folder, lower case, forward slashes. Returns why it is never touched, or None.
    Called for every candidate AND for every file and folder inside one (Run.content_guard)."""
    global _NEVER_FIXED
    if _NEVER_FIXED is None:
        _NEVER_FIXED = _never_fixed()
    m = _NEVER_FIXED[0].match(rel)
    if m and not (rule == 'R17' and m.group(1) in R17_PERSONAL):   # R17 may look in personal folders: one copy always stays
        return f'never touched: {_NEVER_FIXED[1][m.group(1)]}'
    if rel in NEVER_EXACT:
        return f'never touched: {NEVER_EXACT[rel]}'
    if rule != 'R6' and re.fullmatch(r'(?:projects|renders)/[^/]+|\.codex/local-builds/[^/]+', rel):
        return 'never touched: a whole project folder (only parts inside a project are cleared)'
    today = run.today.isoformat()
    top = rel.split('/')[0]
    if top.startswith('.kimi'):
        return "never touched: Kimi's memory"
    if rel.endswith('.vhdx') or fnmatch.fnmatch(rel, '.codex/thread_history_*.sqlite'):
        return 'never touched: a disk image or history file that its app manages'
    if fnmatch.fnmatch(rel, 'scoop/apps/*/current') or fnmatch.fnmatch(rel, 'scoop/apps/*/current/*'):
        return 'never touched: the current version of a program'
    if rel.startswith('projects/necklace-unreal/'):
        if fnmatch.fnmatch(rel, 'projects/necklace-unreal/saved/movierenders/ep_*.mp4'):
            return 'never touched: a finished news show (the MSI has the only full-quality copy)'
        if rel.count('/') == 2 and rel.endswith('.uproject'):
            return 'never touched: the news studio project file'
        if rel.startswith('projects/necklace-unreal/content'):
            ok = rule == 'R2' and (re.fullmatch(r'projects/necklace-unreal/content/newsaudio/e\d{8}(/.*)?', rel)
                                   or re.fullmatch(r'projects/necklace-unreal/content/cinematics/ep_\d{8}\.uasset', rel))
            if not ok:
                return "never touched: the news studio's Unreal content"
        if rel.startswith('projects/necklace-unreal/newsaudio/'):
            parts = rel.split('/')
            if len(parts) >= 4:
                if parts[3] == today:
                    return "never touched: today's news folder"
                dm = DATE_RE.match(parts[3])
                d = parse_day(*dm.groups()) if dm else None
                chrome = len(parts) >= 5 and parts[4] == '.chrome'   # the voice maker's throwaway browser (R1 special)
                if d and not chrome and (d > run.today or (run.today - d).days <= KEEP_NEWS_DAYS):
                    return f'never touched: one of the last {KEEP_NEWS_DAYS} news days'
            if len(parts) >= 5 and (parts[4] in ('script.json', 'plan.json', 'settings.json', 'poster.jpg') or parts[4].startswith('manifest_')
                                    or parts[4].endswith('.log')):
                return "never touched: a news day's kept small files"
    if rel.startswith('ai-shared'):
        if not (rel.startswith('ai-shared/projects/') and rel.count('/') >= 3) and not (rel.startswith('ai-shared/scratch/') and rel.count('/') >= 2):
            return 'never touched: AI-Shared itself (tools, state, the repo) outside the build areas'
    if rel.endswith('/release/bundle') or '/release/bundle/' in rel:
        return 'never touched: finished installers (target\\release\\bundle)'
    if re.fullmatch(r'ai-shared/projects/[^/]+/[^/]+/out(/.*)?', rel) or re.fullmatch(r'ai-shared/projects/[^/]+/[^/]+/(script\.json|sources\.md)', rel):
        return "never touched: a TV episode's finished output or script"
    if rel == 'projects/turkey-work/trailer/turkey-trouble-clip.mp4' or fnmatch.fnmatch(rel, 'ai-shared/projects/heartbeat-tv/mirror-post/*.mp4'):
        return 'never touched: a finished video'
    if rel.startswith('$recycle.bin') or '/$recycle.bin' in rel:
        return 'never touched: the Recycle Bin is the owner\'s choice'
    return None


def _never_fixed():
    fixed = [
        ('projects/necklace-unreal/config', 'the news studio settings'),
        ('projects/necklace-unreal/setsource', 'source files of the live news studio'),
        ('projects/necklace-voices', "Joe's voice maker (the news uses it every morning)"),
        ('projects/heartbeat-observatory', 'the website itself (it deploys from here)'),
        ('projects/hb-render', 'a live tool'), ('projects/hb-core', 'a live tool'),
        ('projects/hb-vision/out', 'results of the video-to-3D work'), ('projects/hb-vision/bake', 'results of the video-to-3D work'),
        ('fly-lab', 'paused on purpose (only copy)'), ('ai-shared/projects/fly-brain', 'paused on purpose'),
        ('ai-shared/projects/music', "Jaron's music"), ('ai-shared/projects/news-show', 'the news machine'),
        ('ai-shared/projects/msi-cleanup', "the cleanup's own notes"), ('ai-shared/transcripts', "the AIs' memory"),
        ('appdata/local/unrealengine/common/zen', 'makes the news render fast'),
        ('appdata/local/unrealengine/common/deriveddatacache', 'makes the news render fast'),
        ('appdata/local/nvidia/dxcache', 'makes the news render fast'), ('appdata/local/nvidia/glcache', 'graphics driver cache'),
        ('appdata/local/nvidia/optixcache', 'graphics driver cache'),
        ('.cache/huggingface/hub/models--hexgrad--kokoro-82m', "Joe's voice for the daily news"),
        ('.cache/huggingface/hub/models--resembleai--chatterbox', 'the Necklace cast voices'),
        ('.cache/huggingface/hub/models--systran--faster-whisper-small.en', 'TV voice checks'),
        ('.cache/huggingface/hub/models--systran--faster-whisper-base.en', 'TV voice checks'),
        ('.ollama', 'the local models (qwen writes the news paper book)'),
        ('pictures', 'personal files'), ('videos', 'personal files'), ('music', 'personal files'), ('iclouddrive', 'personal files'),
        ('icloud drive', 'personal files'), ('syl/data.db', 'personal data'),
        ('.codex/sessions', "Codex's memory"), ('.grok/sessions', "Grok's memory"),
        ('.codex/runtime/unfinished-island', '138 scripts load Playwright from it'), ('.cache/puppeteer', "Desktop Commander's browser"),
        ('source/zeus-ai', 'holds work not on GitHub'), ('scoop/persist', "programs' kept settings"), ('.venvs', 'shared Python setups'),
        ('appdata/local/claude-data', 'the Claude app manages it'), ('appdata/local/docker', 'Docker manages it'),
        ('appdata/local/wsl', 'Linux disk (WSL manages it)'), ('appdata/local/kimi-desktop-updater/pending', 'the next Kimi update'),
        ('appdata/local/temp/claude', 'a live Claude store'), ('appdata/local/epicgameslauncher', "Epic's own files"),
        ('appdata/local/package cache', "Visual Studio's files"), ('appdata/roaming', "programs' own settings"),
    ]
    fixed.sort(key=lambda x: -len(x[0]))
    rx = re.compile('^(' + '|'.join(re.escape(pre) for pre, _ in fixed) + ')(?:/|$)')
    return rx, dict(fixed)


def _bp(cfg):
    return list(cfg.build_areas)


RULE_ROOTS = {
    'R1': lambda cfg: [os.path.join(cfg.neck, 'NewsAudio')],
    'R2': lambda cfg: [os.path.join(cfg.neck, 'Content', 'NewsAudio'), os.path.join(cfg.neck, 'Content', 'Cinematics')],
    'R3': lambda cfg: _bp(cfg) + [os.path.join(cfg.neck, 'Saved', 'MovieRenders')],
    'R4': lambda cfg: [os.path.join(cfg.ai, 'projects')],
    'R5': _bp, 'R6': _bp, 'R8': _bp,
    'R7': lambda cfg: [os.path.join(cfg.ai, 'projects'), os.path.join(cfg.ai, 'scratch')],
    'R9': lambda cfg: [os.path.join(cfg.local, 'npm-cache', '_cacache'), os.path.join(cfg.local, 'uv', 'cache'),
                       os.path.join(cfg.local, 'pnpm-cache'), os.path.join(cfg.local, 'pnpm', 'store'), os.path.join(cfg.local, 'pip', 'cache'),
                       os.path.join(cfg.home, 'scoop', 'cache')],
    'R10': lambda cfg: [os.path.join(cfg.local, 'kimi-desktop-updater'), os.path.join(cfg.local, 'Ollama', 'updates_v2')],
    'R11': lambda cfg: [os.path.join(cfg.home, 'scoop', 'apps'), os.path.join(cfg.home, '.grok', 'downloads'), os.path.join(cfg.home, '.grok', 'bin'),
                        os.path.join(cfg.home, '.codex', '.sandbox-bin'), os.path.join(cfg.home, '.cache', 'codex-runtimes')],
    'R12': lambda cfg: [os.path.join(cfg.home, '.cache', 'huggingface', 'hub')],
    'R13': lambda cfg: [os.path.join(cfg.local, 'ms-playwright')],
    'R14': lambda cfg: [cfg.temp],
    'R15': lambda cfg: [os.path.join(cfg.neck, 'Saved', x) for x in ('Autosaves', 'Crashes', 'Logs')],
    'R16': lambda cfg: [os.path.join(cfg.local, 'Google', 'DriveFS', 'lost_and_found'), os.path.join(cfg.local, 'Google', 'DriveFS', 'Logs')],
    'R17': lambda cfg: r17_roots(cfg),
}


# ------------------------------------------------------------------------------------------------------ file helpers
def remove_file(p):
    try:
        os.unlink(xp(p))
    except PermissionError:
        os.chmod(xp(p), stat.S_IWRITE)
        os.unlink(xp(p))


def remove_tree(top):
    """Delete a real folder. Links inside are removed as links; what they point at is never touched."""
    freed, errs = 0, []
    top = xp(top)
    stack = [(top, False)]
    order = []
    while stack:
        d, done = stack.pop()
        if done:
            order.append(d)
            continue
        stack.append((d, True))
        try:
            with os.scandir(d) as it:
                entries = list(it)
        except OSError as e:
            errs.append(f'{plain(d)}: {e.strerror or e}')
            continue
        for e in entries:
            try:
                ls = entry_link_state(e)
                if ls is None:   # cannot tell what it is: left alone (the folder stays, with a note)
                    errs.append(f'{plain(e.path)}: could not tell what it is, left alone')
                    continue
                if ls:
                    try:
                        if e.is_dir(follow_symlinks=False) or os.path.isdir(e.path):
                            os.rmdir(e.path)        # removes the junction itself, never its target
                        else:
                            os.unlink(e.path)
                    except OSError:
                        os.unlink(e.path)
                elif e.is_dir(follow_symlinks=False):
                    stack.append((e.path, False))
                else:
                    sz = e.stat(follow_symlinks=False).st_size
                    remove_file(e.path)
                    freed += sz
            except OSError as ex:
                errs.append(f'{plain(e.path)}: {ex.strerror or ex}')
    for d in order:
        try:
            os.rmdir(d)
        except OSError as ex:
            errs.append(f'{plain(d)}: {ex.strerror or ex}')
    return freed, errs


def saved_dest(cfg, orig, rule, today):
    """saved/<date>/<rule>-<8 letters from the full path>-<name>: two folders with the same name never overwrite each other."""
    h = hashlib.sha1(norm(orig).encode('utf-8')).hexdigest()[:8]
    base = os.path.join(cfg.saved, today.isoformat(), f'{rule}-{h}-{os.path.basename(plain(orig).rstrip(chr(92) + "/"))}')
    dest, i = base, 2
    while os.path.exists(dest):
        dest, i = f'{base}-{i}', i + 1
    return dest


def save_notes(cfg, folder, orig, rule, today):
    """Copy small notes and code (.md .txt .json .py .mjs .js .ps1, under 1 MB each, 20 MB per folder) before a folder goes.
    Returns (ok, why). A copy that fails = not ok (the folder is kept)."""
    dest = saved_dest(cfg, orig, rule, today)
    total = 0
    try:
        for dp, dns, fns in os.walk(xp(folder)):
            dns[:] = [d for d in dns if d.lower() not in ('node_modules', '.git', '.venv', '__pycache__')]
            for fn in fns:
                if os.path.splitext(fn)[1].lower() not in NOTE_EXT:
                    continue
                src = os.path.join(dp, fn)
                try:
                    sz = os.lstat(src).st_size
                except OSError:
                    continue
                if sz >= MB or total + sz > 20 * MB or is_secret_name(fn):
                    continue
                rel = os.path.relpath(src, xp(folder))
                out = os.path.join(dest, rel)
                os.makedirs(os.path.dirname(xp(out)), exist_ok=True)
                shutil.copy2(src, xp(out))
                total += sz
        _gitignore_saved(cfg)
    except OSError as e:
        return False, f'{e.strerror or e}'
    return True, f'{total / MB:.1f} MB of notes saved'


def in_browser_profile(repo, rel, cache):
    """Inside a throwaway browser profile (a folder with 'chrome' or 'profile' in its name that holds 'Local State' or 'Default')."""
    parts = rel.replace('\\', '/').split('/')
    for i in range(len(parts) - 1):
        low = parts[i].lower()
        if 'chrome' in low or 'profile' in low or 'chromium' in low:
            key = '/'.join(parts[:i + 1])
            if key not in cache:
                d = os.path.join(repo, *parts[:i + 1])
                cache[key] = os.path.isfile(xp(os.path.join(d, 'Local State'))) or os.path.isdir(xp(os.path.join(d, 'Default')))
            if cache[key]:
                return True
    return False


def untracked_report(repo):
    """Everything git does not track in a git copy (untracked AND ignored), except rebuildable folders (node_modules, dist ...)
    and throwaway browser profiles. Pictures, videos, sound, 3D and anything over 1 MB = keep the copy (results, not notes).
    The rest (small notes, under 20 MB in all) is saved first. Returns (ok, why, list of files to save)."""
    rc, out, _ = git(repo, 'ls-files', '--others', '-z', timeout=180)
    if rc != 0:
        return False, 'could not list its files that are not in git', []
    save, total, blockers, cache = [], 0, [], {}
    for rel in [x for x in out.split('\0') if x]:
        low = '/' + rel.lower().replace('\\', '/')
        if rel.endswith('/'):
            blockers.append(rel)   # a folder git cannot see into (another git copy inside)
            continue
        if any(f'/{d}/' in low for d in REBUILD_DIRS) or in_browser_profile(repo, rel, cache):
            continue
        try:
            sz = os.lstat(xp(os.path.join(repo, rel))).st_size
        except OSError:
            return False, f'could not read {rel[:80]}', []
        if os.path.splitext(rel)[1].lower() in RESULT_EXT or sz >= MB:
            blockers.append(rel)
            continue
        if is_secret_name(os.path.basename(rel)):
            continue
        save.append(rel)
        total += sz
    if blockers:
        return False, (f'it holds {len(blockers)} files that are not in git and are results, not small notes (e.g. {blockers[0][:90]}): '
                       'copy them out or clear them on purpose first'), []
    if total > 20 * MB:
        return False, f'it holds {total / MB:.0f} MB of small files that are not in git (more than the 20 MB the cleanup saves)', []
    return True, f'{len(save)} small files not in git get saved first', save


def save_untracked(cfg, repo, orig, rule, today, files):
    """Before a git copy goes: copy the files untracked_report listed. Returns (ok, why); any failed copy = not ok."""
    dest = saved_dest(cfg, orig, rule, today)
    total = 0
    try:
        for rel in files:
            src = os.path.join(repo, rel)
            outp = os.path.join(dest, rel)
            os.makedirs(os.path.dirname(xp(outp)), exist_ok=True)
            shutil.copy2(xp(src), xp(outp))
            total += os.lstat(xp(src)).st_size
        if files:
            _gitignore_saved(cfg)
    except OSError as e:
        return False, f'{e.strerror or e}'
    return True, f'{len(files)} files ({total / MB:.1f} MB) saved'


def _gitignore_saved(cfg):
    gi = os.path.join(cfg.saved, '.gitignore')
    if not os.path.exists(gi):
        os.makedirs(cfg.saved, exist_ok=True)
        with open(gi, 'w', encoding='utf-8') as f:
            f.write('# kept on the MSI only, never pushed\n*\n')


_FFPROBE = None


def ffprobe_path():
    global _FFPROBE
    if _FFPROBE is None:
        _FFPROBE = shutil.which('ffprobe') or ''
        if not _FFPROBE:
            base = os.path.join(os.path.expanduser('~'), 'AppData', 'Local', 'Microsoft', 'WinGet', 'Packages')
            try:
                for d in os.listdir(base):
                    if d.lower().startswith('gyan.ffmpeg'):
                        for dp, dns, fns in os.walk(os.path.join(base, d)):
                            if 'ffprobe.exe' in fns:
                                _FFPROBE = os.path.join(dp, 'ffprobe.exe')
                                break
            except OSError:
                pass
    return _FFPROBE


def media_seconds(p):
    ff = ffprobe_path()
    if not ff:
        return None
    rc, out, _ = run_cmd([ff, '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=nw=1:nk=1', str(p)], timeout=60)
    try:
        return float(out.strip().splitlines()[0]) if rc == 0 else None
    except (ValueError, IndexError):
        return None


def file_hashes(p):
    """SHA-256 and the git blob id, in one read."""
    size = os.path.getsize(xp(p))
    h256 = hashlib.sha256()
    h1 = hashlib.sha1()
    h1.update(b'blob %d\0' % size)
    with open(xp(p), 'rb') as f:
        for chunk in iter(lambda: f.read(4 * MB), b''):
            h256.update(chunk)
            h1.update(chunk)
    return h256.hexdigest(), h1.hexdigest()


def product_check(run, path, scratch=None):
    """A local product: exists and over 0 bytes; a video over 1 MB and ffprobe reads a length; in the site repo it must be
    tracked and pushed (present at origin/main and unchanged). A folder product must hold at least one finished file
    (video, picture, .glb, .html) OUTSIDE the scratch folder, and counts only what is outside the scratch."""
    cfg = run.cfg
    if not os.path.exists(xp(path)):
        return False, f'{plain(path)} does not exist'
    if os.path.isdir(xp(path)):
        size, finished = 0, None
        sn = norm(scratch) if scratch else None
        for dp, dns, fns in os.walk(xp(path)):
            if sn:
                dns[:] = [d for d in dns if norm(os.path.join(dp, d)) != sn and not under(os.path.join(dp, d), scratch)]
            dns[:] = [d for d in dns if not path_is_link(os.path.join(dp, d))]
            for fn in fns:
                try:
                    sz = os.lstat(os.path.join(dp, fn)).st_size
                except OSError:
                    continue
                size += sz
                if finished is None and sz > 0 and fn.lower().endswith(FINISHED_EXT):
                    finished = fn
        if size <= 0:
            return False, f'{plain(path)} is empty (outside the scratch folder)'
        if not finished:
            return False, f'{plain(path)} holds no finished file (video, picture, .glb, .html) outside the scratch folder'
        return True, f'{plain(path)} exists ({gb(size)} outside the scratch, e.g. {finished})'
    size = os.path.getsize(xp(path))
    if size <= 0:
        return False, f'{plain(path)} is empty'
    if path.lower().endswith(('.mp4', '.mov', '.webm', '.mkv')):
        if size <= cfg.video_min:
            return False, f'{plain(path)} is under 1 MB'
        secs = media_seconds(path)
        if not secs or secs <= 0:
            return False, f'ffprobe could not read a length from {os.path.basename(path)}'
    if under(path, cfg.site):
        rel = os.path.relpath(path, cfg.site).replace('\\', '/')
        si = run.site()
        if rel.lower() not in si.files_lower:
            return False, f'{rel} is not pushed to GitHub (not in origin/main)'
        rc, out, _ = git(cfg.site, 'status', '--porcelain', '--', rel)
        if rc != 0 or out.strip():
            return False, f'{rel} has unsaved changes in the site copy'
    return True, f'{os.path.basename(path)} exists ({size / MB:.1f} MB)'


# ---------------------------------------------------------------------------------------------- the site's git index
class SiteIndex:
    """What GitHub has (origin/main of the website repo): every file with its blob id and size, and when tv files were first added."""

    def __init__(self, run):
        self.ok = False
        self.files = {}          # rel path -> (blob id, size)
        self.files_lower = {}
        self.by_size = {}
        self.tv_by_name = {}     # basename lower -> rel path
        self.first_added = {}    # rel path -> unix time
        self.why = ''
        cfg = run.cfg
        if not os.path.isdir(os.path.join(cfg.site, '.git')):
            self.why = 'the website repo is not here'
            return
        run.fetch(cfg.site)
        rc, out, err = git(cfg.site, 'ls-tree', '-r', '-l', 'origin/main', timeout=120)
        if rc != 0:
            self.why = 'could not read origin/main of the website repo'
            return
        for line in out.splitlines():
            try:
                meta, rel = line.split('\t', 1)
                mode, typ, sha, size = meta.split()
            except ValueError:
                continue
            if typ != 'blob':
                continue
            size = int(size) if size.isdigit() else -1
            self.files[rel] = (sha, size)
            self.files_lower[rel.lower()] = rel
            if rel.lower().endswith('.mp4'):
                self.by_size.setdefault(size, []).append(rel)
            if rel.lower().startswith('tv/'):
                self.tv_by_name[os.path.basename(rel).lower()] = rel
        rc, out, _ = git(cfg.site, 'log', 'origin/main', '--diff-filter=A', '--format=@@%ct', '--name-only', '--', 'tv/', timeout=120)
        if rc == 0:
            t = None
            for line in out.splitlines():
                if line.startswith('@@'):
                    t = int(line[2:])
                elif line.strip() and t:
                    self.first_added[line.strip()] = t   # log is newest first; the last write is the oldest add
        self.ok = True


# ------------------------------------------------------------------------------------------ one walk of the build areas
class BuildWalk:
    """One pass over the build areas: frame folders, helper-code folders, _scratch, DONE.md, clones, videos, big files."""
    PRUNE = {'.git', 'node_modules', '.venv', 'venv', '__pycache__', 'site-packages', 'deriveddatacache', 'intermediate', '.chrome'}

    def __init__(self, run):
        self.run = run
        cfg = run.cfg
        self.frames = []      # (dir, nfiles, npics)
        self.deps = []        # (project dir, kind, dep dir)
        self.scratch = []
        self.done_files = []
        self.clones = []      # dirs with a .git folder under AI-Shared projects/scratch
        self.repos = []       # dirs with a .git folder under Projects
        self.videos = []      # (path, size)
        self.big = {}         # (name lower, size) -> [paths]   files over 10 MB
        self.episodes = []    # AI-Shared/projects/<channel>/<episode> with script.json
        self.done = None
        self.timed_out = False
        deadline = time.monotonic() + STEP_SECONDS
        skip_exact = {norm(cfg.site), norm(cfg.cleanup_dir), norm(os.path.join(cfg.ai, 'projects', 'music')),
                      norm(os.path.join(cfg.ai, 'projects', 'news-show')), norm(os.path.join(cfg.ai, 'projects', 'fly-brain'))}
        neck_skip = {norm(os.path.join(cfg.neck, x)) for x in ('Content', 'Saved', 'NewsAudio', 'SetSource', 'Config', 'Intermediate', 'Binaries')}
        n = 0
        try:
            for area in cfg.build_areas:
                if not os.path.isdir(area):
                    continue
                in_ai = under(area, cfg.ai)
                stack = [(xp(area), 0)]
                while stack:
                    d, depth = stack.pop()
                    try:
                        with os.scandir(d) as it:
                            entries = list(it)
                    except OSError:
                        continue
                    names_f, names_d = {}, {}
                    npics = nfiles = 0
                    for e in entries:
                        n += 1
                        if n % 5000 == 0 and time.monotonic() > deadline:
                            raise StepTimeout()
                        if entry_is_link(e):
                            continue
                        try:
                            isdir = e.is_dir(follow_symlinks=False)
                        except OSError:
                            continue
                        if isdir:
                            names_d[e.name.lower()] = e.path
                        else:
                            names_f[e.name.lower()] = e
                            nfiles += 1
                            if PIC_RE.search(e.name):
                                npics += 1
                    dn = norm(d)
                    if nfiles >= 300:
                        self.frames.append((plain(d), nfiles, npics))
                    if 'done.md' in names_f and depth <= 3 and '/accumulation-sort' not in dn \
                            and not (in_ai and '.git' in names_d):   # never a cloned repo's own DONE.md (other people's text)
                        self.done_files.append(plain(names_f['done.md'].path))
                    if in_ai and depth == 2 and 'script.json' in names_f and under(d, os.path.join(cfg.ai, 'projects')):
                        self.episodes.append(plain(d))
                    for fname, e in names_f.items():
                        if fname.endswith('.mp4') or fname.endswith('.wav') or fname.endswith('.tflite') or fname.endswith('.mov'):
                            try:
                                sz = e.stat(follow_symlinks=False).st_size
                            except OSError:
                                continue
                            if fname.endswith('.mp4') and sz >= MB:
                                self.videos.append((plain(e.path), sz))
                            if sz > 10 * MB:
                                self.big.setdefault((fname, sz), []).append(plain(e.path))
                    if 'node_modules' in names_d and 'package.json' in names_f and any(l in names_f for l in LOCKFILES):
                        self.deps.append((plain(d), 'node', plain(names_d['node_modules'])))
                    if 'target' in names_d and 'cargo.toml' in names_f and 'cargo.lock' in names_f:
                        self.deps.append((plain(d), 'cargo', plain(names_d['target'])))
                    if '.venv' in names_d and ('requirements.txt' in names_f or 'pyproject.toml' in names_f):
                        self.deps.append((plain(d), 'venv', plain(names_d['.venv'])))
                    if '.git' in names_d and depth >= 1:
                        if in_ai:
                            # R7 looks only at copies below a project (projects\<x>\...\<clone>) or anywhere in scratch
                            if depth >= 2 or under(area, os.path.join(cfg.ai, 'scratch'), strict=False):
                                self.clones.append(plain(d))
                            continue      # a whole clone is one item for R7
                        self.repos.append(plain(d))
                    if depth >= 8:
                        continue
                    for name, sub in names_d.items():
                        sn = norm(sub)
                        if name in self.PRUNE or name.startswith('.hb-cleanup') or '.hb-cleanup-' in name or sn in skip_exact or sn in neck_skip:
                            continue
                        if name == '_scratch':
                            self.scratch.append(plain(sub))
                            continue
                        if name == 'target' and 'cargo.toml' in names_f:
                            continue
                        if any(w in sn for w in REFUSED_WORDS):
                            continue
                        stack.append((sub, depth + 1))
        except StepTimeout:
            self.timed_out = True

    def done_lines(self):
        if self.done is None:
            self.done = []
            cfg = self.run.cfg
            files = list(self.done_files)
            old = os.path.join(cfg.cleanup_dir, 'DONE-OLD.md')
            if os.path.isfile(old):
                files.append(old)
            for f in files:
                try:
                    with open(f, encoding='utf-8', errors='replace') as fh:
                        lines = fh.read().splitlines()
                except OSError:
                    continue
                fence = False
                for line in lines:
                    if line.lstrip().startswith('```'):
                        fence = not fence
                        continue
                    if fence or '<' in line or '>' in line:   # examples and templates never count
                        continue
                    d = parse_done(line, os.path.dirname(f) if f != old else None, cfg)
                    if not d or not d['by'].strip():
                        continue
                    d['file'] = f
                    d['why_not'] = done_scratch_problem(d, f, old)
                    self.done.append(d)
        return self.done


def done_scratch_problem(d, f, old):
    """Why this DONE line's scratch: may not be cleared (or ''). In a project's DONE.md the scratch must be a folder named
    _scratch... inside that same project folder; DONE-OLD.md (written by the main seat) may name other folders."""
    sc = d.get('scratch')
    if not sc:
        return 'the DONE line names no scratch folder'
    own = os.path.dirname(f)
    if under(own, sc, strict=False):
        return 'the scratch folder is the project itself (or holds it)'
    if f == old:
        return ''
    if not os.path.basename(sc).lower().startswith('_scratch') or not under(sc, own):
        return 'the DONE line names a folder that is not a _scratch folder inside its own project: for its lane to fix'
    return ''


def parse_done(line, base, cfg):
    """DONE <YYYY-MM-DD> | product: <path and/or live URL> | scratch: <folder> | by: <AI>"""
    m = re.match(r'^\s*[-*]?\s*DONE\s+(\d{4}-\d{2}-\d{2})\s*\|(.*)$', line)
    if not m:
        return None
    try:
        when = dt.date.fromisoformat(m.group(1))
    except ValueError:
        return None
    fields = {}
    for part in m.group(2).split('|'):
        if ':' in part:
            k, v = part.split(':', 1)
            fields[k.strip().lower()] = v.strip()
    prod = fields.get('product', '')
    urls = [u.rstrip('),.;') for u in re.findall(r'https?://\S+', prod)]
    rest = re.sub(r'https?://\S+', ' ', prod)
    rest = re.sub(r'\([^)]*\)', ' ', rest)
    paths = []
    for tok in re.split(r'\s+and\s+|[,;]|\s{2,}', rest):
        tok = tok.strip().strip('`"\'')
        if not tok or not ('/' in tok or '\\' in tok or '.' in tok):
            continue
        p = resolve_rel(tok, base, cfg)
        if p:
            paths.append(p)
    scratch = fields.get('scratch', '').strip().strip('`"\'')
    scratch_p = resolve_rel(scratch, base, cfg, must_exist=False) if scratch else None
    return {'date': when, 'urls': urls, 'paths': paths, 'scratch': scratch_p, 'by': fields.get('by', ''), 'line': line.strip()}


def resolve_rel(tok, base, cfg, must_exist=True):
    if re.search(r'~\d', tok) or odd_name(tok):   # short (8.3) names and odd names are never followed
        return None
    if os.path.isabs(tok):
        return os.path.abspath(tok)
    bases = ([base] if base else []) + [cfg.projects, cfg.ai, cfg.home]
    for b in bases:
        p = os.path.abspath(os.path.join(b, tok))
        if os.path.exists(xp(p)):
            return p
    return os.path.abspath(os.path.join(bases[0], tok))


def done_check(run, d, scratch=None):
    """Every product the DONE line names passes the product check (and is not inside the scratch folder)."""
    if not d['paths'] and not d['urls']:
        return False, 'the DONE line names no product'
    for p in d['paths']:
        if scratch and under(p, scratch, strict=False):
            return False, 'the product is inside the scratch folder'
        ok, why = product_check(run, p, scratch)
        if not ok:
            return False, why
    for u in d['urls']:
        if not run.url_ok(u):
            return False, f'{u} does not answer 200'
    return True, 'DONE ' + d['date'].isoformat() + ': product checked (' + ', '.join([os.path.basename(p) for p in d['paths']] + d['urls']) + ')'


# --------------------------------------------------------------------------------------------- hidden-users corpus
def local_name_rx(name, bare):
    """How a project's own script names one of its folders. A path from the project down ('work/pil') anywhere it is quoted
    or followed by a slash. A bare folder name only where it is used as a path: 'work/tiers.json', './work', D / "work",
    os.path.join(W0, "pil", ...), "work" / "x" (a dictionary key or a list of names is not a path)."""
    n = re.escape(name.encode('utf-8'))
    if not bare:
        return re.compile(rb'(?<![\w.-])' + n + rb'(?=["\'/])')
    return re.compile(rb'(?:["\']|["\']\.{1,2}/)' + n + rb'/'
                      rb'|(?:/|\w,)[ \t]*[rbfu]?["\']' + n + rb'["\'](?![ \t]*:)'
                      rb'|["\']' + n + rb'["\']\s*/'
                      rb'|["\']\.{1,2}/' + n + rb'["\']')


def build_corpus(cfg, deadline):
    """Code (and AI-Shared/projects/**/*.md) that could name a path. Lower case, forward slashes."""
    out = []
    skip_dirs = {'.git', 'node_modules', '.venv', 'venv', '__pycache__', 'site-packages', 'content', 'saved', 'intermediate',
                 'deriveddatacache', 'binaries', 'takes', 'frames', 'checkpoints', '.chrome', 'dist', 'target', 'clones', 'clones-b',
                 'data', 'results'}
    me = norm(cfg.script_path)
    n = 0
    for root, is_ai in ((cfg.ai, True), (cfg.projects, False)):
        if not os.path.isdir(root):
            continue
        for dp, dns, fns in os.walk(root):
            rel = norm(dp)[len(norm(root)):]
            if is_ai and (rel.startswith('/transcripts') or rel.startswith('/state') or rel.startswith('/projects/msi-cleanup')):
                dns[:] = []
                continue
            dns[:] = [d for d in dns if d.lower() not in skip_dirs and not d.lower().startswith('.venv') and '.hb-cleanup-' not in d.lower()
                      and not any(w in d.lower() for w in ('creature', 'tessa'))]
            for fn in fns:
                ext = os.path.splitext(fn)[1].lower()
                is_md = ext == '.md'
                if is_md:
                    if not (is_ai and rel.startswith('/projects')):
                        continue
                elif ext not in CODE_EXT:
                    continue
                p = os.path.join(dp, fn)
                if norm(p) == me or is_secret_name(fn):
                    continue
                try:
                    sz = os.path.getsize(p)
                    if sz > (131072 if ext == '.json' else MB):
                        continue
                    with open(p, 'rb') as f:
                        text = f.read().lower().replace(b'\\\\', b'/').replace(b'\\', b'/')   # bytes: fast; paths are ASCII
                except OSError:
                    continue
                out.append((norm(p), is_md, text))
                n += 1
                if n % 500 == 0 and time.monotonic() > deadline:
                    raise StepTimeout()
    return out


def rel_needle(run, p, levels=None):
    """A path as scripts would write it: from the project folder down (e.g. cosmos-work/video/c2/takes)."""
    cfg = run.cfg
    a = os.path.abspath(p)
    for area in sorted(cfg.build_areas + [cfg.neck], key=len, reverse=True):
        if under(a, area):
            rel = os.path.relpath(a, area).replace('\\', '/').lower()
            if rel.count('/') == 0:   # a project folder itself: add the area's name for context
                rel = os.path.basename(area).lower() + '/' + rel
            return rel
    return norm(a)


# ================================================================================================================ RULES
def find_r1(run, deep, opts, deadline):
    """R1. Old news-day pieces (older than 14 days, the guard too: NEVER #3) + the throwaway .chrome profile of any day but
    today (1 day). Until the day's finished show has a copy off the MSI, only the dry folder goes (voices made again from script.json);
    the voices, wall pictures and phone cuts stay, because with them the day can be filmed again if the show file is damaged."""
    cfg = run.cfg
    na = os.path.join(cfg.neck, 'NewsAudio')
    if not os.path.isdir(na):
        return
    part = opts.get('part')
    keep_days = KEEP_NEWS_DAYS
    newest_show = run.newest_show_day()
    for name in sorted(os.listdir(na)):
        m = DATE_RE.match(name)
        d = parse_day(*m.groups()) if m else None
        if not d or d >= run.today:
            continue
        day = os.path.join(na, name)
        if path_is_link(day):
            yield Cand('R1', f'News {name}: day folder', [day], scan_r=scan(day)).set('refused', 'the day folder is a link')
            continue
        ch = os.path.join(day, '.chrome')
        if part in (None, 'chrome') and os.path.isdir(xp(ch)):
            def prove_chrome(run):
                rows = run.procs()
                if rows is None:
                    return False, 'could not list the running programs'
                for r in rows:
                    if r['name'] == 'chrome.exe' and 'newsaudio' in r['cmd']:
                        return False, f"a news Chrome is running (process {r['pid']})"
                return True, 'throwaway browser profile from the voice maker; no news Chrome is running'
            c = Cand('R1', f'News {name}: throwaway Chrome profile (.chrome)', [ch], scan_r=scan(ch, deadline), prove=prove_chrome, min_quiet=1.0)
            c.part = 'chrome'
            yield c
        if part == 'chrome':
            continue
        if (run.today - d).days <= keep_days or d > newest_show:
            continue
        offsite_ok, offsite_why = run.show_offsite(d)
        paths = []
        try:
            entries = list(os.scandir(xp(day)))
        except OSError:
            continue
        for e in entries:
            low = e.name.lower()
            if entry_link_state(e) is not False:
                continue
            if low == 'dry':
                paths.append(plain(e.path))
            elif offsite_ok and ((low.endswith('.wav') and e.is_file(follow_symlinks=False)) or low in ('walls', 'vertical')):
                paths.append(plain(e.path))
        if not paths:
            continue
        what = (f'News {name}: voices, wall pictures and phone cuts' if offsite_ok else
                f'News {name}: dry voice takes (voices, wall pictures and phone cuts wait for an off-MSI copy of the show)')
        c = Cand('R1', what, paths)
        c.part = 'pieces'
        for p in paths:
            c.add_scan(scan(p, deadline))

        def prove_pieces(run, d=d, offsite_ok=offsite_ok):
            busy = run.news_busy()
            if busy:
                return False, f'the news is running ({busy})'
            ok, why = run.show_check(d)
            if not ok:
                return False, why
            if offsite_ok:
                ok2, why2 = run.show_offsite(d)
                if not ok2:
                    return False, why2
                return True, why + '; ' + why2
            return True, why
        c.prove_fn = prove_pieces
        yield c


def find_r2(run, deep, opts, deadline):
    """R2. Unreal's per-day copy of old news days: Content/NewsAudio/E<date> + Content/Cinematics/Ep_<date>.uasset, together."""
    cfg = run.cfg
    cna = os.path.join(cfg.neck, 'Content', 'NewsAudio')
    cin = os.path.join(cfg.neck, 'Content', 'Cinematics')
    if not os.path.isdir(cna):
        return
    keep_days = 7 if deep else 14
    trial = run._load_json(cfg.r2_json, {})
    eligible = []
    newest_show = run.newest_show_day()
    for name in sorted(os.listdir(cna)):
        m = re.fullmatch(r'E(\d{4})(\d{2})(\d{2})', name)
        d = parse_day(*m.groups()) if m else None
        if not d or (run.today - d).days <= keep_days or d > newest_show:
            continue
        folder = os.path.join(cna, name)
        seq = os.path.join(cin, f'Ep_{d.strftime("%Y%m%d")}.uasset')
        paths = [folder] + ([seq] if os.path.isfile(xp(seq)) else [])
        c = Cand('R2', f"Unreal's copy of news day {d.isoformat()} (E{d.strftime('%Y%m%d')} + its sequence)", paths)
        for p in paths:
            c.add_scan(scan(p, deadline))

        def prove(run, d=d):
            busy = run.news_busy()
            if busy:
                return False, f'the news is running ({busy})'
            ok, why = run.show_check(d)
            if not ok:
                return False, why
            ok2, why2 = run.show_offsite(d)   # with the Unreal copy gone, the day can only be filmed again from scratch
            if not ok2:
                return False, why2
            u = run.unreal_running()
            if u:
                return False, f'Unreal is open ({u})'
            return True, why + '; ' + why2 + '; Unreal is closed'
        c.prove_fn = prove
        eligible.append(c)
    # first time: one day only, then wait for the next morning's render to prove it
    status = trial.get('status')
    if status != 'passed' and eligible:
        if not trial:
            first = eligible[0]
            for c in eligible[1:]:
                c.set('wait', 'waiting for the one-day test (the oldest day goes first, then the next render must prove it)')
            first.note = 'the one-day test: only this day goes first; the next render must prove it before the rest'
            tag = re.search(r'E(\d{8})', first.what).group(1)

            def record(run, tag=tag):   # written only after the day really was deleted
                run._save_json(cfg.r2_json, {'tag': tag, 'deleted_at': now_ts(), 'deleted': fmt_time(), 'status': 'testing'})
            first.on_deleted = record
        else:
            verdict = r2_trial_verdict(run, trial)
            if verdict == 'passed':
                trial['status'] = 'passed'
                if run.apply:
                    run._save_json(cfg.r2_json, trial)
            else:
                for c in eligible:
                    c.set('wait', verdict)
                if verdict.startswith('the one-day test showed'):
                    run.notes.append(f'R2 one-day test: {verdict}. An AI should look at the Unreal log before more days go.')
    for c in eligible:
        yield c


def r2_trial_verdict(run, trial):
    cfg = run.cfg
    t = float(trial.get('deleted_at') or 0)
    tag = trial.get('tag', '')
    deleted_day = dt.date.fromtimestamp(t) if t else run.today
    show = None
    mr = os.path.join(cfg.neck, 'Saved', 'MovieRenders')
    try:
        for f in os.listdir(mr):
            m = re.fullmatch(r'Ep_(\d{4})(\d{2})(\d{2})\.mp4', f)
            d = parse_day(*m.groups()) if m else None
            if d:
                if d > deleted_day and os.path.getsize(os.path.join(mr, f)) > cfg.show_min:
                    show = f
    except OSError:
        pass
    if not show:
        return "waiting for tomorrow morning's render to prove the one-day test"
    bad = re.compile(r'(failed to load|missing|can\'t find|cannot find|couldn\'t find|not found|unable to load)', re.I)
    logs = os.path.join(cfg.neck, 'Saved', 'Logs')
    try:
        for f in os.listdir(logs):
            p = os.path.join(logs, f)
            if not f.lower().endswith('.log') or os.path.getmtime(p) < t:
                continue
            with open(p, encoding='utf-8', errors='replace') as fh:
                for line in fh:
                    if tag and tag in line and bad.search(line):
                        return f'the one-day test showed a missing-asset line in {f}: {line.strip()[:160]}'
    except OSError:
        return 'could not read the Unreal logs to prove the one-day test'
    return 'passed'


def find_r3(run, deep, opts, deadline):
    """R3. Picture-frame folders of a finished video. Only plain frame folders (no subfolders, no other big files)."""
    cfg = run.cfg
    part = opts.get('part')
    mr = os.path.join(cfg.neck, 'Saved', 'MovieRenders')
    if part in (None, 'news') and os.path.isdir(mr):
        newest_show = run.newest_show_day()
        for name in sorted(os.listdir(mr)):
            p = os.path.join(mr, name)
            if not os.path.isdir(xp(p)):
                continue
            m = re.fullmatch(r'Ep_(\d{4})(\d{2})(\d{2})', name)
            d = parse_day(*m.groups()) if m else None
            if not d or d >= run.today:
                continue
            nfiles, npics, nsub, big_other, _ = count_pics(p)
            if nfiles < 300 or npics < 0.9 * nfiles:
                continue
            s = scan(p, deadline)
            tag = d.strftime('%Y%m%d')
            mp4 = os.path.join(mr, f'Ep_{tag}.mp4')
            has_show = os.path.isfile(mp4) and os.path.getsize(mp4) > cfg.show_min

            def prove(run, d=d, tag=tag, mp4=mp4, newest_show=newest_show):
                busy = run.news_busy()
                if busy:
                    return False, f'the news is running ({busy})'
                if os.path.isfile(mp4) and os.path.getsize(mp4) > cfg.show_min:
                    ok, why = run.show_check(d)   # plan length + a full play-through: a half-finished encode keeps its frames
                    return (True, 'news frames: ' + why) if ok else (False, 'the show file is there but did not pass: ' + why)
                if d >= newest_show:
                    return False, 'no show file, and the day is not older than the newest finished show'
                day = os.path.join(cfg.neck, 'NewsAudio', d.isoformat())
                need = [os.path.join(day, 'episode.wav'), os.path.join(day, 'plan.json'), os.path.join(day, 'script.json'),
                        os.path.join(cfg.neck, 'Content', 'NewsAudio', 'E' + tag)]
                missing = [os.path.basename(x) for x in need if not os.path.exists(xp(x))]
                if missing:
                    return False, 'no show file, and the day cannot be filmed again (missing ' + ', '.join(missing) + ')'
                return True, 'no show file, but the day can be filmed again from its pieces'
            quiet = 1.0 if has_show else (1.0 if deep else 2.0)
            c = Cand('R3', f'News frames {name} ({nfiles} pictures)', [p], scan_r=s, prove=prove, min_quiet=quiet)
            c.part = 'news'
            if nsub or big_other:
                c.set('keep', 'the frame folder also holds subfolders or other big files: only plain frame folders are cleared')
            yield c
    if part == 'news':
        return
    w = run.walk()
    if w.timed_out:
        run.step_notes.append('R3/R8/R5: the build-area search ran past 5 minutes; some folders were not looked at')
    frames = [f for f in w.frames if f[1] >= 300 and f[2] >= 0.9 * f[1]]
    # MovieRenders non-news folders too
    if os.path.isdir(mr):
        for name in os.listdir(mr):
            p = os.path.join(mr, name)
            if os.path.isdir(xp(p)) and not re.fullmatch(r'Ep_\d{8}', name):
                nf, npc, _, _, _ = count_pics(p)
                if nf >= 300 and npc >= 0.9 * nf:
                    frames.append((p, nf, npc))
    frame_dirs = [f[0] for f in frames]
    for p, nf, npc in frames:
        if any(under(p, q) for q in frame_dirs if q != p):
            continue   # inside a bigger frame folder
        s = scan(p, deadline)
        proj, kind = r3_project(run, p)
        nf, npc, nsub, big_other, njpg = count_pics(p)

        def prove(run, p=p, proj=proj, kind=kind, npc=npc, njpg=njpg):
            for d in run.done_lines():
                sc = d.get('scratch')
                if sc and not d.get('why_not') and under(p, sc, strict=False):
                    return done_check(run, d, sc)
            if kind != 'plain':
                return False, ('no DONE line names it' + ('' if kind == 'unreal' else ' (its project is a git copy)'))
            if njpg >= 0.5 * npc:
                return False, 'JPEG pictures (they could be phone photos): cleared only with a DONE line'
            si = run.site()
            if not si.ok:
                return False, 'no DONE line names it, and ' + (si.why or 'the website repo could not be read')
            for vp, vs in run.walk().videos:
                if not under(vp, proj) or any(under(vp, q) for q in frame_dirs):
                    continue
                for rel in si.by_size.get(vs, []):
                    sha256, blob = file_hashes(vp)
                    if si.files[rel][0] != blob:
                        continue
                    local = os.path.join(cfg.site, rel)
                    if not os.path.isfile(local) or file_hashes(local)[0] != sha256:
                        continue
                    rc, out, _ = git(cfg.site, 'status', '--porcelain', '--', rel)
                    if rc != 0 or out.strip():
                        continue
                    secs = media_seconds(vp)   # the pictures must be this video's frames: count within 5% of its length
                    fps = next((f for f in (24, 25, 30, 60) if secs and abs(npc - secs * f) <= 0.05 * secs * f), None)
                    if not fps:
                        continue
                    return True, (f'the finished video {os.path.basename(vp)} is on GitHub byte for byte as {rel} (same size and SHA-256), '
                                  f'and its length matches the {npc} pictures at {fps} fps')
            return False, 'no DONE line names it, and no finished video of its project (with a matching length) is on the site byte for byte'
        c = Cand('R3', f'Frames {rel_needle(run, p)} ({nf} pictures)', [p], scan_r=s, prove=prove, min_quiet=2.0 if deep else 7.0,
                 needles=[rel_needle(run, p)], save='notes')
        c.part = 'other'
        c.local_root = proj
        if nsub or big_other:
            c.set('keep', 'the frame folder also holds subfolders or other big files: only plain frame folders are cleared')
        yield c


def count_pics(p):
    """Top level of a folder: files, numbered pictures, subfolders, non-picture files over 1 MB, JPEG pictures."""
    nf = npc = nsub = big = njpg = 0
    try:
        with os.scandir(xp(p)) as it:
            for e in it:
                try:
                    if e.is_dir(follow_symlinks=False):
                        nsub += 1
                    elif e.is_file(follow_symlinks=False):
                        nf += 1
                        if PIC_RE.search(e.name):
                            npc += 1
                            if e.name.lower().endswith(('.jpg', '.jpeg')):
                                njpg += 1
                        elif e.stat(follow_symlinks=False).st_size >= MB:
                            big += 1
                    else:
                        nsub += 1   # a link or something else: not a plain frame folder
                except OSError:
                    nsub += 1
    except OSError:
        pass
    return nf, npc, nsub, big, njpg


def r3_project(run, p):
    """The project a frame folder belongs to: its episode folder (script.json) if any, else the build area's top folder."""
    cfg = run.cfg
    if under(p, cfg.neck, strict=False):
        return cfg.neck, 'unreal'
    for area in cfg.build_areas:
        if under(p, area):
            rel = os.path.relpath(p, area).split(os.sep)
            top = os.path.join(area, rel[0])
            cur = os.path.dirname(p)
            while under(cur, top, strict=False) and norm(cur) != norm(area):
                if os.path.isfile(os.path.join(cur, 'script.json')):
                    top = cur
                    break
                cur = os.path.dirname(cur)
            if os.path.exists(os.path.join(top, '.git')):
                return top, 'git'
            return top, 'plain'
    return os.path.dirname(p), 'plain'


def find_r4(run, deep, opts, deadline):
    """R4. TV episode making-of folders, 14 days after the episode went live."""
    cfg = run.cfg
    w = run.walk()
    eps = set(w.episodes)
    tv = os.path.join(cfg.ai, 'projects', 'heartbeat-tv')
    if os.path.isdir(tv):
        for name in os.listdir(tv):
            if os.path.isfile(os.path.join(tv, name, 'script.json')):
                eps.add(os.path.join(tv, name))
    wait = 7 if deep else 14
    for ep in sorted(eps):
        try:
            subs = [e for e in os.scandir(xp(ep)) if e.is_dir(follow_symlinks=False) and not entry_is_link(e)]
        except OSError:
            continue
        targets = [plain(e.path) for e in subs if e.name.lower() in R4_SUBS or e.name.lower().startswith('test')]
        if not targets:
            continue

        def main_video(run, ep=ep):
            """The episode's main video: the biggest mp4 at the top of the episode folder or in out\\ that is not a short,
            vertical or teaser cut. Cached per episode. Returns (path, size, seconds) or None."""
            key = 'r4-main:' + norm(ep)
            if key not in run._urls:
                mp4s = []
                for folder in (ep, os.path.join(ep, 'out')):
                    try:
                        for f in os.listdir(xp(folder)):
                            fp = os.path.join(folder, f)
                            low = f.lower()
                            if low.endswith('.mp4') and os.path.isfile(xp(fp)) and not any(w in low for w in ('short', 'vertical', 'tall', 'teaser', 'promo', 'clip')):
                                mp4s.append((os.path.getsize(xp(fp)), fp))
                    except OSError:
                        pass
                if mp4s:
                    size, fp = max(mp4s)
                    run._urls[key] = (fp, size, media_seconds(fp))
                else:
                    run._urls[key] = None
            return run._urls[key]

        def prove(run, ep=ep, main_video=main_video):
            si = run.site()
            if not si.ok:
                return False, si.why or 'the website repo could not be read'
            mv = main_video(run)
            if not mv:
                return False, 'no finished episode video in the episode folder or out\\'
            fp, size, _ = mv
            blob = file_hashes(fp)[1]
            rel = next((r for r in si.by_size.get(size, []) if r.lower().startswith('tv/') and si.files[r][0] == blob), None)
            if not rel:
                return False, f'the main episode video {os.path.basename(fp)} is not on the site byte for byte (same size and git id)'
            url = cfg.live_site + '/' + rel
            if not run.url_ok(url):
                return False, f'{rel} does not answer 200 on the live site'
            added = si.first_added.get(rel)
            if not added:
                return False, f'could not tell when {rel} first went up'
            days = age_days(added)
            if days < wait:
                return False, f'{rel} went up {days:.0f} days ago; the rule waits {wait}'
            return True, f'the main episode video {os.path.basename(fp)} is on GitHub byte for byte and live ({rel}, 200), up {days:.0f} days'

        def masters(run, t, main_video=main_video):
            """A video inside the making-of folder that is bigger than the kept final and about as long: a better master.
            Those are the TV lane's call (like audio\\ and voices\\), so the folder waits."""
            mv = main_video(run)
            if not mv or not mv[2]:
                return None
            for dp, dns, fns in os.walk(xp(t)):
                for fn in fns:
                    if fn.lower().endswith(VIDEO_EXT):
                        fp = os.path.join(dp, fn)
                        try:
                            sz = os.lstat(fp).st_size
                        except OSError:
                            continue
                        if sz > mv[1]:
                            secs = media_seconds(fp)
                            if secs and secs >= 0.9 * mv[2]:
                                return plain(fp)
            return None
        for t in targets:
            s = scan(t, deadline)
            ch = os.path.basename(os.path.dirname(ep)).lower()
            c = Cand('R4', f'TV making-of {ch}/{os.path.basename(ep)}/{os.path.basename(t)}', [t], scan_r=s, prove=prove,
                     min_quiet=float(wait), needles=[f'{ch}/{os.path.basename(ep).lower()}/{os.path.basename(t).lower()}'], save='notes')
            c.local_root = ep   # a frame folder inside that the episode's own script uses (work\pil) keeps the whole folder
            c.local_checks = [f for f, _, _ in run.walk().frames if under(f, t)]
            if s.size > 20 * MB:
                m = masters(run, t)
                if m:
                    c.set('wait', f'holds a master video better than the kept final ({os.path.basename(m)}): waiting on the TV lane')
            yield c


def find_r5(run, deep, opts, deadline):
    """R5. DONE scratch: the build wrote where the finished thing lives; the sweep proves it, waits 3 days, clears the scratch."""
    cfg = run.cfg
    w = run.walk()
    dones = run.done_lines()
    wait = 1 if deep else 3
    named = set()
    for d in dones:
        sc = d.get('scratch')
        if not sc:
            continue
        named.add(norm(sc))
        if not os.path.exists(xp(sc)):
            continue
        s = scan(sc, deadline)
        if d.get('why_not'):
            c = Cand('R5', f'DONE line names {rel_needle(run, sc)}', [sc], scan_r=s).set('keep', d['why_not'])
            run.notes.append(f'{plain(d["file"])}: "{d["line"][:120]}" - {d["why_not"]}.')
            yield c
            continue

        def prove(run, d=d, sc=sc, s=s):
            if not any(under(sc, a) for a in cfg.build_areas):
                return False, 'the scratch folder is not inside a build area'
            if (run.today - d['date']).days < wait:
                return False, f"finished {d['date'].isoformat()}; the rule waits {wait} days"
            end_of_done_day = dt.datetime.combine(d['date'], dt.time(23, 59, 59)).timestamp()
            if s.newest > end_of_done_day:
                return False, 'something in the scratch folder changed after the DONE date'
            if s.has_git:
                return False, 'the scratch folder has a .git inside'
            return done_check(run, d, sc)
        yield Cand('R5', f'DONE scratch {rel_needle(run, sc)}', [sc], scan_r=s, prove=prove, needles=[rel_needle(run, sc)], save='notes')
    for sc in w.scratch:
        if norm(sc) in named:
            continue
        s = scan(sc, deadline)
        c = Cand('R5', f'Scratch without a DONE line {rel_needle(run, sc)}', [sc], scan_r=s).set('keep', 'no DONE line names it yet')
        if s.newest and age_days(s.newest) > 30:
            run.notes.append(f'"Unfinished?" {plain(sc)} ({gb(s.size)}) has been quiet 30+ days with no DONE line: for its lane to look at.')
        yield c


def find_r6(run, deep, opts, deadline):
    """R6. Finished extra working copies (git worktrees) of the website code and other repos in Projects."""
    cfg = run.cfg
    repos = []
    if os.path.isdir(os.path.join(cfg.site, '.git')):
        repos.append(cfg.site)
    for r in run.walk().repos:
        if norm(r) != norm(cfg.site) and os.path.isdir(os.path.join(r, '.git')):
            repos.append(r)
    wait = 3 if deep else 14
    seen = set()
    for repo in repos:
        rc, out, _ = git(repo, 'worktree', 'list', '--porcelain', timeout=60)
        if rc != 0:
            continue
        blocks = [b for b in out.strip().split('\n\n') if b.strip()]
        for b in blocks[1:]:
            info = {}
            for line in b.splitlines():
                k, _, v = line.partition(' ')
                info[k] = v
            wt = os.path.abspath(info.get('worktree', ''))
            if not wt or norm(wt) in seen:
                continue
            seen.add(norm(wt))
            if not os.path.isdir(xp(wt)) or not any(under(wt, a) for a in cfg.build_areas):
                continue
            s = scan(wt, deadline, newest_skip=('.git',))
            if 'locked' in info:
                yield Cand('R6', f'Worktree {os.path.basename(wt)}', [wt], kind='worktree', scan_r=s, repo=repo, allow_git=True).set('keep', 'locked by git')
                continue

            def prove(run, wt=wt, repo=repo):
                if not run.fetch(repo):
                    return False, 'git fetch origin did not work'
                rc, out, err = git(wt, 'status', '--porcelain', '--untracked-files=no', timeout=120)
                if rc != 0:
                    return False, 'git status failed'
                if out.strip():
                    return False, f'it has unsaved changes ({len(out.strip().splitlines())} changed files)'
                rc, _, _ = git(wt, 'merge-base', '--is-ancestor', 'HEAD', 'origin/main', timeout=60)
                if rc != 0:
                    return False, 'its last commit is not in main on GitHub'
                ok, why, _ = untracked_report(wt)   # untracked AND ignored files: results are kept, small notes saved first
                if not ok:
                    return False, why
                return True, f'every commit is in main on GitHub; no unsaved changes; {why}'
            yield Cand('R6', f'Worktree {os.path.basename(wt)} (extra copy of {os.path.basename(repo)})', [wt], kind='worktree', scan_r=s,
                       repo=repo, prove=prove, allow_git=True, min_quiet=float(wait), save='untracked', code_only=True,
                       needles=[norm(wt), 'projects/' + os.path.basename(wt).lower() + '/'])


def origin_url(repo):
    rc, out, _ = git(repo, 'remote', 'get-url', 'origin', timeout=20)
    if rc != 0:
        return ''
    u = out.strip().lower()
    u = re.sub(r'^git@([^:]+):', r'\1/', u)
    u = re.sub(r'^[a-z+]+://([^@/]+@)?', '', u)
    return u.rstrip('/').removesuffix('.git')


def pushed_check(run, repo):
    """Every commit of the copy (all branches, tags and HEAD, even a detached HEAD) is on GitHub NOW. Nothing is downloaded:
    each tip is either one of GitHub's own branch or tag tips (git ls-remote), inside a local copy of a GitHub branch that
    GitHub still has at the same commit, or GitHub itself says it is inside its default branch (gh api compare). A branch
    deleted on GitHub does not count. Returns (ok, why)."""
    if not run.cfg.network:
        return False, 'no network check in this run'
    rc, out, _ = git(repo, 'ls-remote', 'origin', timeout=90)
    if rc != 0:
        return False, 'could not ask GitHub what it has (git ls-remote)'
    remote = {}
    for line in out.splitlines():
        if '\t' in line:
            sha, ref = line.split('\t', 1)
            remote[ref] = sha
    remote_shas = set(remote.values())
    rc, out, _ = git(repo, 'for-each-ref', '--format=%(objectname) %(*objectname) %(refname)', 'refs/heads/', 'refs/tags/', 'refs/remotes/', timeout=60)
    if rc != 0:
        return False, 'could not read its branches'
    tips, live = set(), []
    for line in out.splitlines():
        parts = line.split(' ')
        if len(parts) < 3:
            continue
        sha, peeled, ref = parts[0], parts[1], parts[-1]
        if ref.startswith('refs/remotes/'):
            if sha in remote_shas and not ref.endswith('/HEAD'):
                live.append(ref)
        else:
            tips.add(peeled or sha)
    rc, head, _ = git(repo, 'rev-parse', '--verify', '-q', 'HEAD', timeout=30)
    if rc == 0 and head.strip():
        tips.add(head.strip())
    unknown = [t for t in tips if t not in remote_shas]
    if unknown and live:
        rc, out, _ = git(repo, 'rev-list', '-n', '200', *unknown, '--not', *live, timeout=120)
        if rc == 0:
            left = set(out.split())
            unknown = [t for t in unknown if t in left]
    if not unknown:
        return True, 'every commit is on GitHub now (checked with git ls-remote)'
    m = re.match(r'github\.com/([^/]+)/([^/]+)$', origin_url(repo))
    gh = shutil.which('gh')
    default = remote.get('HEAD')
    if not (m and gh and default):
        return False, 'it has commits GitHub may not have (could not ask GitHub)'
    for t in unknown[:10]:
        rc, out, _ = run_cmd([gh, 'api', f'repos/{m.group(1)}/{m.group(2)}/compare/{t}...{default}', '--jq', '.status'], timeout=60)
        if rc != 0 or out.strip() not in ('ahead', 'identical'):
            return False, f'commit {t[:8]} is not in GitHub\'s main branch (GitHub says: {out.strip() or "no answer"})'
    if len(unknown) > 10:
        return False, 'too many commits to check with GitHub'
    return True, "every commit is on GitHub now (its old commits are inside GitHub's main branch, checked with GitHub)"


def find_r7(run, deep, opts, deadline):
    """R7. Second full copies of a GitHub repo (in AI-Shared projects/scratch) whose main copy stays. The reading library
    (accumulation-sort\\clones\\) holds the main copies: nothing directly in it is ever a candidate (its scripts read every
    folder there)."""
    cfg = run.cfg
    site_url = origin_url(cfg.site) if os.path.isdir(os.path.join(cfg.site, '.git')) else ''
    lib = os.path.join(cfg.ai, 'projects', 'accumulation-sort', 'clones')
    lib_by_url = {}
    if os.path.isdir(lib):
        for name in os.listdir(lib):
            p = os.path.join(lib, name)
            if os.path.isdir(os.path.join(p, '.git')):
                u = origin_url(p)
                if u:
                    lib_by_url.setdefault(u, p)
    wait = 14 if deep else 30
    for clone in run.walk().clones:
        if norm(os.path.dirname(clone)) == norm(lib):
            continue   # a main copy of the reading library
        u = origin_url(clone)
        if not u:
            continue
        main = None
        if site_url and u == site_url:
            main = cfg.site
        elif u in lib_by_url and norm(lib_by_url[u]) != norm(clone):
            main = lib_by_url[u]
        if not main or norm(main) == norm(clone):
            continue
        s = scan(clone, deadline, newest_skip=('.git',))

        def prove(run, clone=clone, main=main):
            if not os.path.isdir(os.path.join(main, '.git')):
                return False, 'the main copy is missing'
            rc, out, _ = git(clone, 'status', '--porcelain', '--untracked-files=no', timeout=120)
            if rc != 0 or out.strip():
                return False, 'it has unsaved changes'
            rc, out, _ = git(clone, 'stash', 'list', timeout=30)
            if rc != 0 or out.strip():
                return False, 'it has stashed work'
            ok, why = pushed_check(run, clone)
            if not ok:
                return False, why
            ok, why2, _ = untracked_report(clone)
            if not ok:
                return False, why2
            rc, head, _ = git(clone, 'rev-parse', 'HEAD', timeout=30)
            rc2, _, _ = git(main, 'merge-base', '--is-ancestor', head.strip(), 'HEAD', timeout=30) if rc == 0 and head.strip() else (1, '', '')
            same = (f'the main copy {plain(main)} has the same history' if rc2 == 0 else
                    f'the main copy {plain(main)} is older, GitHub has the rest')
            return True, f'{why}; {same}; {why2}'
        c = Cand('R7', f'Second copy {rel_needle(run, clone)} (main copy: {os.path.basename(main)})', [clone], scan_r=s, prove=prove,
                 allow_git=True, min_quiet=float(wait), save='untracked', code_only=True, needles=[rel_needle(run, clone)])
        for a in (os.path.join(cfg.ai, 'projects'), os.path.join(cfg.ai, 'scratch')):
            if under(clone, a):
                c.local_root = os.path.join(a, os.path.relpath(clone, a).split(os.sep)[0])   # its project's own scripts
        yield c


def find_r8(run, deep, opts, deadline):
    """R8. node_modules / Rust target / .venv that one command rebuilds."""
    cfg = run.cfg
    for proj, kind, dep in run.walk().deps:
        if kind == 'venv' and deep:
            continue
        wait = 60 if kind == 'venv' else (14 if deep else 30)
        if kind == 'cargo':
            paths = []
            try:
                for e in os.scandir(xp(dep)):
                    if e.name.lower() == 'release' and e.is_dir(follow_symlinks=False):
                        for e2 in os.scandir(e.path):
                            if e2.name.lower() != 'bundle':
                                paths.append(plain(e2.path))
                    else:
                        paths.append(plain(e.path))
            except OSError:
                continue
            what = f'Rust build leftovers {rel_needle(run, dep)} (keeps release\\bundle)'
        else:
            paths = [dep]
            what = f"{'node_modules' if kind == 'node' else 'Python .venv'} {rel_needle(run, dep)}"
        if not paths:
            continue
        c = Cand('R8', what, paths, needles=[rel_needle(run, dep)])
        for p in paths:
            c.add_scan(scan(p, deadline))

        def prove(run, proj=proj, kind=kind, dep=dep, wait=wait):
            ps = scan(proj, deadline + 120, prune=('node_modules', 'target', '.venv', '.git'))
            if ps.newest and age_days(ps.newest) < wait:
                return False, f'the project itself changed {age_days(ps.newest):.0f} days ago; the rule waits {wait}'
            tt = run.tasks_text()
            if tt is False:
                return False, 'could not read the scheduled tasks'
            if norm(proj) in tt:
                return False, 'a scheduled task names the project'
            if kind == 'venv':
                ok, why = venv_rebuildable(proj, dep)
                if not ok:
                    return False, why
            how = {'node': 'npm install', 'cargo': 'cargo build', 'venv': 'pip install -r'}[kind]
            return True, f'the project has been quiet {age_days(ps.newest):.0f} days; "{how}" puts it back'
        c.prove_fn = prove
        yield c


def venv_rebuildable(proj, venv):
    """Every package folder over 100 MB inside the .venv is named in requirements/pyproject or a README 'Rebuild' section."""
    text = ''
    for f in ('requirements.txt', 'pyproject.toml'):
        try:
            text += open(os.path.join(proj, f), encoding='utf-8', errors='replace').read().lower()
        except OSError:
            pass
    for f in ('README.md', 'readme.md', 'README.txt'):
        try:
            r = open(os.path.join(proj, f), encoding='utf-8', errors='replace').read()
            m = re.search(r'#+\s*rebuild[^\n]*\n(.*?)(?=\n#|\Z)', r, re.I | re.S)
            if m:
                text += m.group(1).lower()
        except OSError:
            pass
    text = text.replace('-', '_')
    sp = os.path.join(venv, 'Lib', 'site-packages')
    if not os.path.isdir(sp):
        sp = next((os.path.join(venv, 'lib', d, 'site-packages') for d in (os.listdir(os.path.join(venv, 'lib')) if os.path.isdir(os.path.join(venv, 'lib')) else [])), sp)
    try:
        for e in os.scandir(sp):
            if e.is_dir(follow_symlinks=False) and not e.name.endswith(('.dist-info', '.egg-info')) and e.name != '__pycache__':
                s = scan(e.path)
                if s.size > 100 * MB and e.name.lower().replace('-', '_') not in text:
                    return False, f'the big package "{e.name}" ({gb(s.size)}) is not in its rebuild steps'
    except OSError:
        return False, 'could not read the .venv packages'
    return True, 'every big package is in the rebuild steps'


def find_r9(run, deep, opts, deadline):
    """R9. Download copies the tools keep, cleared by each tool's own command (Sundays, over 5 GB, or deep)."""
    cfg = run.cfg
    sunday = run.today.weekday() == 6
    scoop_cmd = os.path.join(cfg.home, 'scoop', 'shims', 'scoop.cmd')
    tools = [
        ('npm', os.path.join(cfg.local, 'npm-cache', '_cacache'), ['cmd', '/c', 'npm', 'cache', 'clean', '--force'] if shutil.which('npm') else None,
         ('npm-cli.js', 'recent:npx-cli.js', 'wrangler', 'npm-cache/_cacache', 'name:npm.exe')),
        ('uv', os.path.join(cfg.local, 'uv', 'cache'), [shutil.which('uv'), 'cache', 'prune'] if shutil.which('uv') else None,
         ('name:uv.exe', 'name:uvx.exe')),
        ('pnpm', os.path.join(cfg.local, 'pnpm', 'store'), ['cmd', '/c', 'pnpm', 'store', 'prune'] if shutil.which('pnpm') else None,
         ('pnpm', 'name:pnpm.exe')),
        ('pip', os.path.join(cfg.local, 'pip', 'cache'), [sys.executable, '-m', 'pip', 'cache', 'purge'],
         (' -m pip', 'name:pip.exe', 'name:pip3.exe')),
        ('scoop', os.path.join(cfg.home, 'scoop', 'cache'), ['cmd', '/c', scoop_cmd, 'cache', 'rm', '*'] if os.path.isfile(scoop_cmd) else None,
         ('scoop.ps1',)),
    ]
    for name, path, cmd, blockers in tools:
        if not os.path.isdir(xp(path)):
            continue
        s = scan(path, deadline)
        c = Cand('R9', f'{name} download cache', [path], kind='cmd', scan_r=s, cmd=cmd, blockers=blockers, exempt_24h=True)
        if not cmd:
            yield c.set('keep', f'{name} is not installed here, so its own clear command cannot run')
            continue
        if not (sunday or deep or s.size > 5 * GIB):
            yield c.set('keep', 'only on Sundays, or when the cache is over 5 GB')
            continue

        def prove(run, name=name, blockers=blockers):
            for b in blockers:
                u = run.blocker(b)
                if u:
                    return False, f'{name} is working right now ({u})'
            return True, f"{name}'s own command clears it; the tool downloads again what it needs"
        c.prove_fn = prove
        yield c


def vtuple(v):
    nums = re.findall(r'\d+', v or '')
    return tuple(int(x) for x in nums[:4]) if nums else None


def file_version(p):
    rc, out, _ = run_cmd(['powershell', '-NoProfile', '-NonInteractive', '-Command',
                          f"(Get-Item -LiteralPath '{p}').VersionInfo.ProductVersion"], timeout=30)
    return out.strip() if rc == 0 else ''


def find_r10(run, deep, opts, deadline):
    """R10. Installers for programs that are already installed (R10 never touches Downloads; only R17's exact duplicates do)."""
    cfg = run.cfg
    part = opts.get('part')
    k = os.path.join(cfg.local, 'kimi-desktop-updater', 'installer.exe')
    if part is None and os.path.isfile(xp(k)):
        def prove_kimi(run):
            iv = vtuple(file_version(k))
            if not iv:
                return False, "could not read the installer's version"
            inst = [vtuple(v) for n, v in run.installed_apps() if 'kimi' in n.lower() and vtuple(v)]
            if not inst or max(inst) < iv:
                return False, 'Kimi is not installed at that version or newer'
            return True, 'Kimi is installed at the same or a newer version'
        yield Cand('R10', 'Old Kimi installer (kimi-desktop-updater\\installer.exe)', [k], scan_r=scan(k), prove=prove_kimi)
    if deep or part == 'ollama':
        upd = os.path.join(cfg.local, 'Ollama', 'updates_v2')
        if os.path.isdir(upd):
            for d in os.listdir(upd):
                f = os.path.join(upd, d, 'OllamaSetup.exe')
                if os.path.isfile(xp(f)):
                    def prove_ollama(run):
                        if not any('ollama' in n.lower() for n, v in run.installed_apps()):
                            return False, 'Ollama does not show as installed'
                        return True, 'deep clean only: Ollama is installed and downloads this update again by itself'
                    yield Cand('R10', 'Pending Ollama update installer', [f], scan_r=scan(f), prove=prove_ollama, exempt_24h=True)


def find_r11(run, deep, opts, deadline):
    """R11. Old program versions left after an update (scoop cleanup, Grok, Codex runners and runtimes)."""
    cfg = run.cfg
    apps = os.path.join(cfg.home, 'scoop', 'apps')
    scoop_cmd = os.path.join(cfg.home, 'scoop', 'shims', 'scoop.cmd')
    shims = os.path.join(cfg.home, 'scoop', 'shims')
    if os.path.isdir(apps):
        for app in sorted(os.listdir(apps)):
            ad = os.path.join(apps, app)
            cur = os.path.join(ad, 'current')
            if not os.path.isdir(ad) or not os.path.lexists(cur):
                continue
            try:
                target = os.path.basename(os.path.normpath(plain(os.readlink(cur))))
            except OSError:
                continue
            olds = [os.path.join(ad, v) for v in os.listdir(ad) if v.lower() not in ('current', target.lower()) and os.path.isdir(os.path.join(ad, v))]
            if not olds:
                continue
            c = Cand('R11', f'scoop: {len(olds)} old versions of {app} (current {target})', olds, kind='cmd',
                     cmd=['cmd', '/c', scoop_cmd, 'cleanup', app] if os.path.isfile(scoop_cmd) else None, exempt_24h=True,
                     blockers=('scoop.ps1',))
            for o in olds:
                c.add_scan(scan(o, deadline))
            try:
                born = os.stat(os.path.join(ad, target)).st_birthtime
            except (OSError, AttributeError):
                born = os.path.getmtime(os.path.join(ad, target))

            def prove(run, app=app, born=born, olds=olds, c=c):
                if not c.cmd:
                    return False, 'scoop is not installed here'
                if age_days(born) < 7:
                    return False, f'the current version arrived {age_days(born):.1f} days ago; old ones wait 7 days'
                for o in olds:
                    u = run.proc_using(o)
                    if u:
                        return False, f'an old version is running ({u})'
                curdir = os.path.join(ad, target)
                try:   # the current version is really there: its folder holds the program (.exe at the top or in bin\)
                    exes = [f for sub in ('', 'bin') if os.path.isdir(os.path.join(curdir, sub))
                            for f in os.listdir(os.path.join(curdir, sub)) if f.lower().endswith('.exe')]
                except OSError:
                    exes = []
                if app.lower() not in VERSION_OK:   # never start a program that may open a window just to "prove" it
                    if not exes:
                        return False, f'the current {app} folder holds no program file'
                    return True, f'the current {app} is in place ({target}, {len(exes)} program files); scoop removes the old ones'
                shim = next((os.path.join(shims, app + x) for x in ('.exe', '.cmd', '.ps1') if os.path.isfile(os.path.join(shims, app + x))), None)
                if not shim:
                    return False, f'could not find {app} to check that the current version runs'
                rc, out, err = run_cmd(['cmd', '/c', shim, '--version'], timeout=30)
                if rc != 0:
                    return False, f'the current {app} did not answer --version'
                return True, f'the current {app} runs ({(out or err).strip().splitlines()[0][:40] if (out or err).strip() else "ok"}); scoop removes the old ones'
            c.prove_fn = prove
            yield c
    gb_dir = os.path.join(cfg.home, '.grok', 'bin')
    gd = os.path.join(cfg.home, '.grok', 'downloads')
    grok = os.path.join(gb_dir, 'grok.exe')
    if os.path.isfile(grok):
        cur_ver = None
        rc, out, err = run_cmd([grok, '--version'], timeout=30)
        if rc == 0:
            cur_ver = vtuple(out or err)
        try:
            grok_age = age_days(os.path.getmtime(grok))
        except OSError:
            grok_age = 0
        h_cur = h_old = None
        olds = []
        if os.path.isdir(gb_dir):
            olds = [os.path.join(gb_dir, f) for f in os.listdir(gb_dir) if f.lower().endswith('.old')]
        downloads = [os.path.join(gd, f) for f in os.listdir(gd)] if os.path.isdir(gd) else []
        for f in olds + downloads:
            if not os.path.isfile(xp(f)):
                continue

            def prove(run, f=f):
                nonlocal h_cur, h_old
                if not cur_ver:
                    return False, 'the installed grok did not answer --version'
                if grok_age < 7:
                    return False, f'the current grok arrived {grok_age:.1f} days ago; old copies wait 7 days'
                if f.lower().endswith('.old'):
                    return True, 'the old grok kept after an update; the current one runs'
                if h_cur is None:
                    h_cur = file_hashes(grok)[0]
                    oldp = os.path.join(gb_dir, 'grok.exe.old')
                    h_old = file_hashes(oldp)[0] if os.path.isfile(oldp) else ''
                h = file_hashes(f)[0]
                if h == h_cur:
                    return True, 'the same file as the installed grok.exe (SHA-256)'
                if h_old and h == h_old:
                    return True, 'the same file as grok.exe.old (SHA-256)'
                v = vtuple(os.path.basename(f))
                if v and v < cur_ver:
                    return True, f'an older version ({".".join(map(str, v))}) than the installed one'
                return False, 'could not prove it is an old copy'
            yield Cand('R11', f'Old Grok copy {os.path.relpath(f, os.path.join(cfg.home, ".grok"))}', [f], scan_r=scan(f), prove=prove)
    sb = os.path.join(cfg.home, '.codex', '.sandbox-bin')
    codex = os.path.join(sb, 'codex.exe')
    if os.path.isdir(sb):
        runners = sorted([os.path.join(sb, f) for f in os.listdir(sb) if f.lower().startswith('codex-command-runner-') and f.lower().endswith('.exe')],
                         key=safe_mtime, reverse=True)
        codex_ok = None
        for i, f in enumerate(runners[2:], start=2):
            newer_t = safe_mtime(runners[i - 1])

            def prove(run, newer_t=newer_t):
                nonlocal codex_ok
                if codex_ok is None:
                    rc, _, _ = run_cmd([codex, '--version'], timeout=30) if os.path.isfile(codex) else (1, '', '')
                    codex_ok = rc == 0
                if not codex_ok:
                    return False, 'the current codex did not answer --version'
                if age_days(newer_t) < 7:
                    return False, 'a newer runner arrived less than 7 days ago'
                return True, 'an old Codex runner; the newest two stay and codex runs'
            yield Cand('R11', f'Old Codex runner {os.path.basename(f)}', [f], scan_r=scan(f), prove=prove)
    rt = os.path.join(cfg.home, '.cache', 'codex-runtimes')
    curr = os.path.join(rt, 'codex-primary-runtime')
    if os.path.isdir(rt) and os.path.isdir(curr):
        try:
            cur_age = age_days(os.stat(curr).st_birthtime)
        except (OSError, AttributeError):
            cur_age = age_days(os.path.getmtime(curr))
        for d in os.listdir(rt):
            if '.previous-' in d:
                p = os.path.join(rt, d)

                def prove(run):
                    if cur_age < 7:
                        return False, 'the current Codex runtime arrived less than 7 days ago'
                    return True, 'an old copy of the Codex runtime; the current one stays'
                yield Cand('R11', f'Old Codex runtime {d[:40]}', [p], scan_r=scan(p, deadline), prove=prove)


def find_r12(run, deep, opts, deadline):
    """R12. One-off AI model downloads no script uses (30 days since last opened, deep 14)."""
    cfg = run.cfg
    hub = os.path.join(cfg.home, '.cache', 'huggingface', 'hub')
    if not os.path.isdir(hub):
        return
    wait = 14 if deep else 30
    for d in sorted(os.listdir(hub)):
        if not d.startswith('models--'):
            continue
        org, _, name = d[len('models--'):].partition('--')
        p = os.path.join(hub, d)
        s = scan(p, deadline)

        def prove(run, s=s, wait=wait):
            last = max(s.atime, s.newest)
            if age_days(last) < wait:
                return False, f'last opened {age_days(last):.0f} days ago; the rule waits {wait}'
            return True, f'last opened {age_days(last):.0f} days ago; it downloads itself again if a script ever asks'
        yield Cand('R12', f'AI model {org}/{name}', [p], scan_r=s, prove=prove, needles=[f'{org}/{name}'.lower(), d.lower(), name.lower()])


def find_r13(run, deep, opts, deadline):
    """R13. Old Playwright test browsers that no installed Playwright asks for (stricter than the rulebook: ANY install asking keeps it)."""
    cfg = run.cfg
    pw = os.path.join(cfg.local, 'ms-playwright')
    if not os.path.isdir(pw):
        return
    by_browser = {}
    for d in os.listdir(pw):
        m = re.fullmatch(r'(.+)-(\d+)', d)
        if m and os.path.isdir(os.path.join(pw, d)):
            by_browser.setdefault(m.group(1), []).append((int(m.group(2)), d))
    asked, complete = playwright_asks(cfg, deadline)
    for br, revs in by_browser.items():
        newest = max(r for r, _ in revs)
        for rev, d in revs:
            p = os.path.join(pw, d)
            if rev == newest:
                continue
            s = scan(p, deadline)

            def prove(run, br=br, rev=rev, s=s):
                if not complete:
                    return False, 'could not finish the search for Playwright installs'
                who = asked.get((br, rev))
                if who:
                    return False, f'a Playwright install still asks for it ({plain(who)[:80]})'
                if age_days(max(s.atime, s.newest)) < 60:
                    return False, f'opened {age_days(max(s.atime, s.newest)):.0f} days ago; the rule waits 60'
                return True, 'no Playwright install asks for this version; npx playwright install brings it back'
            yield Cand('R13', f'Old test browser {d}', [p], scan_r=s, prove=prove)


def playwright_asks(cfg, deadline):
    """Which browser revisions the Playwright installs on this machine ask for (their browsers.json)."""
    asked = {}
    roots = [cfg.ai, cfg.projects, os.path.join(cfg.home, '.codex'), os.path.join(cfg.local, 'CodexRuntime'),
             os.path.join(cfg.local, 'npm-cache', '_npx'), os.path.join(cfg.home, 'AppData', 'Roaming', 'npm'),
             os.path.join(cfg.home, 'Claude active'), os.path.join(cfg.home, 'source'), os.path.join(cfg.home, '.agent-browser')]
    try:
        for name in os.listdir(cfg.home):
            p = os.path.join(cfg.home, name)
            if os.path.isdir(p) and name.lower() not in ('appdata', 'projects', 'ai-shared', '.codex', 'onedrive', 'documents', 'downloads',
                                                          'desktop', 'pictures', 'videos', 'music', '.cache', 'scoop', '.ollama') \
                    and not any(w in name.lower() for w in REFUSED_WORDS) and p not in roots:
                roots.append(p)
    except OSError:
        pass
    skip = {'.git', '__pycache__', 'content', 'saved', 'takes', 'frames', 'data', 'results', 'checkpoints', 'deriveddatacache'}
    complete = True
    n = 0

    def read(bj, where):
        try:
            with open(bj, encoding='utf-8') as f:
                for b in json.load(f).get('browsers', []):
                    if b.get('revision'):
                        name, rev = b['name'].replace('-', '_'), int(b['revision'])
                        asked.setdefault((name, rev), where)
                        asked.setdefault((b['name'], rev), where)
                        if name == 'chromium':      # the headless shell ships with the same revision
                            asked.setdefault(('chromium_headless_shell', rev), where)
        except (OSError, ValueError, TypeError, KeyError):
            pass
    for root in roots:
        if not os.path.isdir(root):
            continue
        for dp, dns, fns in os.walk(root):
            n += 1
            if n % 500 == 0 and time.monotonic() > deadline:
                return asked, False
            if dp.count(os.sep) - root.count(os.sep) > 8:
                dns[:] = []
                continue
            low = os.path.basename(dp).lower()
            if low == 'node_modules':
                for sub in ('playwright-core', os.path.join('playwright', 'node_modules', 'playwright-core'),
                            os.path.join('@playwright', 'test', 'node_modules', 'playwright-core')):
                    bj = os.path.join(dp, sub, 'browsers.json')
                    if os.path.isfile(bj):
                        read(bj, os.path.join(dp, sub))
                pn = os.path.join(dp, '.pnpm')
                if os.path.isdir(pn):
                    for x in os.listdir(pn):
                        if x.startswith('playwright-core@'):
                            bj = os.path.join(pn, x, 'node_modules', 'playwright-core', 'browsers.json')
                            if os.path.isfile(bj):
                                read(bj, bj)
                dns[:] = []
                continue
            if low == 'site-packages':
                bj = os.path.join(dp, 'playwright', 'driver', 'package', 'browsers.json')
                if os.path.isfile(bj):
                    read(bj, bj)
                dns[:] = []
                continue
            dns[:] = [d for d in dns if d.lower() not in skip and not any(w in d.lower() for w in ('sapling', 'creature', 'tessa'))]
    return asked, complete


def find_r14(run, deep, opts, deadline):
    """R14. Windows' throwaway files (Temp, 2 days, deep 1; never Temp\\claude) and the Integrity Test's leftovers."""
    cfg = run.cfg
    part = opts.get('part')
    T = cfg.temp
    if not os.path.isdir(T):
        return
    integ = os.path.join(T, 'hb-integrity')
    if part in (None, 'integrity') and os.path.isdir(xp(integ)) and not path_is_link(integ):
        for name in os.listdir(integ):
            if not name.lower().startswith('run-'):
                continue
            p = os.path.join(integ, name)

            def prove(run):
                u = run.proc_named('integrity_test.py')
                if u:
                    return False, f'the Integrity Test is running ({u})'
                return True, 'leftover of an Integrity Test run; no test is running'
            c = Cand('R14', f'Integrity Test leftovers {name}', [p], scan_r=scan(p, deadline), prove=prove, exempt_24h=True)
            c.part = 'integrity'
            yield c
    if part == 'integrity':
        return
    wait = 1.0 if deep else 2.0
    for name in sorted(os.listdir(T)):
        low = name.lower()
        if low in ('claude', 'hb-integrity') or '.hb-cleanup-' in low or low.startswith('hb-cleanup-test-'):
            continue
        p = os.path.join(T, name)
        s = scan(p, deadline)

        def prove(run, wait=wait):
            return True, f'a throwaway file, quiet {wait:g}+ days (not-in-use is checked right before deleting)'
        # a script that writes or reads this exact name in Temp keeps it (e.g. run_news.ps1's heartbeat-news-run.log)
        needles = [] if (re.fullmatch(r'[0-9a-f-]{36}\.tmp|\.tmp\w+|msi-\d{8}-\d{4}\.log', low) or len(low) < 5) else [low]
        yield Cand('R14', f'Temp item {name}', [p], scan_r=s, prove=prove, min_quiet=wait, needles=needles)


def find_r15(run, deep, opts, deadline):
    """R15. Unreal's old crash backups and logs (30 days; keep the newest 10 logs; Unreal must be closed)."""
    cfg = run.cfg
    saved = os.path.join(cfg.neck, 'Saved')

    def prove(run):
        u = run.unreal_running()
        if u:
            return False, f'Unreal is open ({u})'
        return True, 'an old Unreal crash backup or log; Unreal is closed'
    for sub in ('Autosaves', 'Crashes'):
        d = os.path.join(saved, sub)
        if os.path.isdir(xp(d)) and not path_is_link(d):
            for name in os.listdir(d):
                p = os.path.join(d, name)
                yield Cand('R15', f"Unreal {'autosave' if sub == 'Autosaves' else 'crash report'} {name}", [p], scan_r=scan(p, deadline), prove=prove, min_quiet=30.0)
    logs = os.path.join(saved, 'Logs')
    if os.path.isdir(logs):
        files = sorted([os.path.join(logs, f) for f in os.listdir(logs) if f.lower().endswith('.log')], key=safe_mtime, reverse=True)
        for p in files[10:]:
            yield Cand('R15', f'Old Unreal log {os.path.basename(p)}', [p], scan_r=scan(p), prove=prove, min_quiet=30.0)


def find_r16(run, deep, opts, deadline):
    """R16. Google Drive's set-aside copies (an exact twin stays elsewhere) and old Drive logs."""
    cfg = run.cfg
    dfs = os.path.join(cfg.local, 'Google', 'DriveFS')
    laf = os.path.join(dfs, 'lost_and_found')
    hunt_open = True   # unreadable or unclear = still open (its logs are evidence); only a line "Status: closed" closes it
    try:
        with open(os.path.join(cfg.state, 'msi-data-hunt.md'), encoding='utf-8', errors='replace') as fh:
            hunt_open = not re.search(r'^\s*\**status:?\**:?\s*closed\b', fh.read(20000), re.I | re.M)
    except OSError:
        hunt_open = True
    if os.path.isdir(laf):
        for dp, dns, fns in os.walk(laf):
            for fn in fns:
                p = os.path.join(dp, fn)
                try:
                    sz = os.path.getsize(p)
                except OSError:
                    continue
                if sz <= 10 * MB:
                    continue

                def prove(run, p=p, fn=fn, sz=sz):
                    twins = list(run.walk().big.get((fn.lower(), sz), []))
                    na = os.path.join(cfg.neck, 'NewsAudio')
                    if os.path.isdir(na):
                        for day in os.listdir(na):
                            for q in (os.path.join(na, day, fn), os.path.join(na, day, 'vertical', fn)):
                                if os.path.isfile(q) and os.path.getsize(q) == sz:
                                    twins.append(q)
                    twins = [t for t in twins if not under(t, laf) and not under(t, cfg.temp)
                             and not any(under(t, q, strict=False) for q in run.planned)]
                    if not twins:
                        return False, 'no exact copy found in a kept place (or that copy is being cleared this run)'
                    mine = file_hashes(p)[0]
                    for t in twins:
                        if file_hashes(t)[0] == mine:
                            return True, f'an exact copy (same size and SHA-256) stays at {plain(t)}'
                    return False, 'same-name files differ'
                yield Cand('R16', f'Drive set-aside copy {fn}', [p], scan_r=scan(p), prove=prove)
    logs = os.path.join(dfs, 'Logs')
    if os.path.isdir(logs):
        files = sorted([os.path.join(logs, f) for f in os.listdir(logs) if f.lower().endswith('.txt')], key=safe_mtime, reverse=True)
        hunt_from = dt.datetime(2026, 10, 9).timestamp()
        for p in files[5:]:
            mt = safe_mtime(p)
            c = Cand('R16', f'Old Drive log {os.path.basename(p)}', [p], scan_r=scan(p), min_quiet=60.0,
                     prove=lambda run: (True, 'an old Google Drive log; Drive does not read old logs'))
            if hunt_open and mt >= hunt_from:
                c.set('keep', 'kept while the MSI data hunt is open (logs from 10/9 on are evidence)')
            yield c


# ------------------------------------------------------------------------------------------------- R17 exact duplicates
# Jaron, Mon 11/30/2026 12:50 PM: "any doubles can always have this done." Two or more files with byte-identical content:
# one copy stays, the rest can go. Proof: the same size and the same full SHA-256 (both read again right before deleting).
R17_PERSONAL = {'videos', 'music', 'pictures'}        # NEVER #9 entries R17 may look in (one copy always stays)
R17_REFUSED_WORDS = tuple(w for w in REFUSED_WORDS if w not in ('downloads', 'documents'))
R17_NEVER_WORDS = ('onedrive', 'google drive', 'googledrive', 'drivefs', 'icloud', '.claude', '.secrets', '.env',
                   'sapling', 'creature', 'tessa')
R17_PRUNE = {'.git', 'node_modules', '.venv', 'venv', '__pycache__', 'site-packages', 'target', 'dist', '.next', '.cache',
             '.chrome', '$recycle.bin'}
R17_PROJECT_FILES = {'package.json', 'cargo.toml', 'pyproject.toml', 'setup.py', 'go.mod', 'workspace.mel'}
R17_PROJECT_EXT = ('.uproject', '.uplugin', '.sln', '.csproj')
# where Windows' own tools save a file: the copy here is the one that stays (Videos\Screen Recordings over the Videos root)
R17_CANON = ('videos/screen recordings', 'videos/captures', 'pictures/screenshots', 'pictures/camera roll', 'pictures/saved pictures')
R17_TIER_WHY = {0: 'it is in the canonical folder, where Windows saves these',
                1: 'it is filed in a personal folder, and Downloads and scratch copies go first',
                2: 'it is in Downloads, and scratch copies go first'}
# a cloud file (OneDrive or Drive placeholder): offline, recall on open, pinned, unpinned, recall on data access. Never read.
CLOUD_ATTRS = 0x1000 | 0x40000 | 0x80000 | 0x100000 | 0x400000


def windows_pictures_folder():
    """Where Windows keeps Pictures (User Shell Folders, 'My Pictures'), or '' if it cannot be read."""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders') as k:
            return os.path.expandvars(str(winreg.QueryValueEx(k, 'My Pictures')[0]))
    except (ImportError, OSError):
        return ''


def pictures_ok(cfg):
    """(looked in, why). Pictures counts only if Windows keeps Pictures at exactly <home>\\Pictures, not inside OneDrive
    (a delete there deletes from the cloud too), and it is a real folder, not a link. Unknown = not looked in."""
    p = os.path.join(cfg.home, 'Pictures')
    target = cfg.pictures_target if cfg.pictures_target is not None else windows_pictures_folder()
    if not target:
        return False, 'could not read where Windows keeps Pictures, so Pictures is not looked in'
    if 'onedrive' in norm(target):
        return False, f'Pictures is backed up by OneDrive ({target}), so it is not looked in (a delete there deletes from the cloud)'
    if norm(target) != norm(p):
        return False, f'Windows keeps Pictures at {target}, not {p}, so it is not looked in'
    if not os.path.isdir(xp(p)) or path_is_link(p):
        return False, 'Pictures is not a real local folder, so it is not looked in'
    return True, 'Pictures is a local folder OneDrive does not back up'


def r17_roots(cfg):
    """Videos, Downloads, Documents, Music (and Pictures only if OneDrive does not back it up), and AI-Shared\\scratch."""
    if cfg._r17_roots is None:
        j = os.path.join
        roots = [j(cfg.home, x) for x in ('Videos', 'Downloads', 'Documents', 'Music')]
        if pictures_ok(cfg)[0]:
            roots.append(j(cfg.home, 'Pictures'))
        roots.append(j(cfg.ai, 'scratch'))
        cfg._r17_roots = roots
    return cfg._r17_roots


def r17_dir_problem(names, is_root=False):
    """A folder (the names inside it, lower case) R17 never looks inside: a git copy, or below a root a program's project
    (a copy there is a working part of the project, not a loose double)."""
    if '.git' in names:
        return 'a git folder'
    if is_root:
        return None
    for n in names:
        if n in R17_PROJECT_FILES or n.endswith(R17_PROJECT_EXT):
            return f'a program project ({n})'
    if 'assets' in names and 'projectsettings' in names:
        return 'a Unity project'
    return None


def r17_tracked(run, p):
    """Is the file tracked by the AI-Shared git repo (scratch sits inside it)? Cannot tell = yes (kept)."""
    cfg = run.cfg
    if not under(p, cfg.ai):
        return False
    if run._r17_tracked is None:
        if not os.path.exists(os.path.join(cfg.ai, '.git')):
            run._r17_tracked = set()
        else:
            rc, out, _ = git(cfg.ai, 'ls-files', '-z', '--', 'scratch', timeout=120)
            run._r17_tracked = {norm(os.path.join(cfg.ai, x)) for x in out.split('\0') if x} if rc == 0 else False
    return True if run._r17_tracked is False else norm(p) in run._r17_tracked


def r17_never(run, p):
    """R17's own never list, checked for every copy it would delete AND for the copy that stays. Returns why, or None."""
    cfg = run.cfg
    a = os.path.abspath(plain(str(p)))
    if os.path.splitdrive(a)[0].lower() != os.path.splitdrive(cfg.home)[0].lower():
        return "not on the user folder's own disk (Google Drive's G: drive and other drives are never touched)"
    n, h = norm(a), norm(cfg.home)
    if not n.startswith(h + '/'):
        return 'outside the user folder'
    rel = n[len(h) + 1:]
    for w in R17_NEVER_WORDS:
        if w in rel:
            return f'the path contains "{w}" (never touched)'
    if '.git' in rel.split('/'):
        return 'inside a git folder'
    root = next((r for r in r17_roots(cfg) if under(a, r)), None)
    if not root:
        return 'outside the places this rule may look'
    d = os.path.dirname(a)
    while True:   # a git copy or a program project anywhere between the file and its root
        try:
            names = {x.lower() for x in os.listdir(xp(d))}
        except OSError:
            return f'could not read {plain(d)}'
        is_root = norm(d) == norm(root) or len(norm(d)) <= len(norm(root))
        why = r17_dir_problem(names, is_root)
        if why:
            return f'inside {why} ({plain(d)})'
        if is_root:
            break
        d = os.path.dirname(d)
    lk = link_on_the_way(a, cfg.home)
    if lk:
        return f'goes through a link ({plain(lk)})'
    try:
        st = os.lstat(xp(a))
    except OSError:
        return 'it is gone'
    attrs = getattr(st, 'st_file_attributes', 0)
    if not stat.S_ISREG(st.st_mode) or attrs & REPARSE:
        return 'not a plain file'
    if attrs & CLOUD_ATTRS:
        return 'a cloud file (OneDrive or Drive placeholder): never read or touched'
    if is_secret_name(os.path.basename(a)):
        return 'a secrets file'
    if r17_tracked(run, a):
        return 'tracked in the AI-Shared git repo (a git folder)'
    return never_reason(rel, 'R17', run)


def r17_keeper_problem(run, k):
    """Can the copy that stays be relied on? Its own never list, real names, and not being cleared by another rule this run."""
    why = r17_never(run, k)
    if why:
        return why
    rel = norm(k)[len(norm(run.cfg.home)) + 1:]
    if any(re.search(r'~\d', part) for part in rel.split('/')) or odd_name(k):
        return 'a short (8.3) or odd name'
    try:
        if norm(os.path.realpath(k)) != norm(k):
            return 'its real name is written differently'
    except (OSError, ValueError):
        return 'could not read its real name'
    if any(under(k, q, strict=False) for q in run.planned):
        return 'another rule clears it this run'
    return None


def r17_other_rule(run, p):
    """A copy inside a _scratch folder or a DONE line's scratch: another rule clears it later, so it is never the one that stays."""
    rel = norm(p)[len(norm(run.cfg.home)) + 1:]
    if any(part.startswith('_scratch') for part in rel.split('/')[:-1]):
        return True
    done = run._walk.done if run._walk is not None and run._walk.done is not None else []
    return any(d.get('scratch') and under(p, d['scratch']) for d in done)


def r17_rank(run, p, born):
    """Which copy stays, best first: the canonical folder, then the oldest created time, then the shortest path."""
    rel = norm(p)[len(norm(run.cfg.home)) + 1:]
    top = rel.split('/')[0]
    if any(rel.startswith(c + '/') for c in R17_CANON):
        tier = 0
    elif top in ('videos', 'music', 'documents', 'pictures'):
        tier = 1
    elif top == 'downloads':
        tier = 2
    else:
        tier = 3   # AI-Shared\scratch
    if r17_other_rule(run, p):
        tier += 10
    return (tier, born, len(plain(p)), norm(p))


def r17_why_kept(ka, kb):
    if ka[0] < kb[0]:
        return R17_TIER_WHY.get(ka[0], 'the others sit in a scratch folder')
    if ka[1] < kb[1]:
        return f'it is the oldest copy, created {fmt_time(ka[1])}'
    if ka[2] < kb[2]:
        return 'it has the shortest path'
    return 'everything else is equal: first by name'


def r17_sha(run, p, fresh=False, deadline=None):
    """Full SHA-256, read in 4 MB pieces. Cached by size + change time; fresh=True reads it again. None = could not read it,
    or it changed while being read."""
    try:
        st = os.stat(xp(p))
    except OSError:
        return None
    sig, key = (st.st_size, st.st_mtime_ns), norm(p)
    hit = run._hashes.get(key)
    if hit and hit[0] == sig and not fresh:
        return hit[1]
    h = hashlib.sha256()
    try:
        with open(xp(p), 'rb') as f:
            for chunk in iter(lambda: f.read(4 * MB), b''):
                h.update(chunk)
                if deadline and time.monotonic() > deadline:
                    raise StepTimeout()
        st2 = os.stat(xp(p))
    except OSError:
        return None
    if (st2.st_size, st2.st_mtime_ns) != sig:
        return None
    run._hashes[key] = (sig, h.hexdigest())
    return h.hexdigest()


def r17_walk(run, deadline):
    """Every plain file of 50 MB or more in R17's places. Never follows a link; never enters a git copy, a program project,
    a rebuildable folder (node_modules ...), a cloud folder or anything on the NEVER list; skips cloud placeholders."""
    cfg = run.cfg
    h = norm(cfg.home)
    out, skipped, n = [], {}, 0
    for root in r17_roots(cfg):
        if not os.path.isdir(xp(root)) or path_is_link(root):
            continue
        stack = [(xp(root), True)]
        while stack:
            d, is_root = stack.pop()
            try:
                with os.scandir(d) as it:
                    entries = list(it)
            except OSError:
                continue
            why = r17_dir_problem({e.name.lower() for e in entries}, is_root)
            if why:
                kind = why.split(' (')[0]
                skipped[kind] = skipped.get(kind, 0) + 1
                continue
            for e in entries:
                n += 1
                if n % 2000 == 0 and time.monotonic() > deadline:
                    raise StepTimeout()
                if entry_link_state(e) is not False:   # links (and cannot tell) are never followed
                    continue
                low = e.name.lower()
                if any(w in low for w in R17_NEVER_WORDS) or '.hb-cleanup-' in low or is_secret_name(low):
                    continue
                try:
                    if e.is_dir(follow_symlinks=False):
                        if low not in R17_PRUNE and not never_reason(norm(e.path)[len(h) + 1:], 'R17', run):
                            stack.append((e.path, False))
                        continue
                    st = e.stat(follow_symlinks=False)
                except OSError:
                    continue
                if st.st_size >= cfg.dup_min and not getattr(st, 'st_file_attributes', 0) & CLOUD_ATTRS:
                    out.append(plain(e.path))
    return out, skipped


def r17_prover(c, keeper, size, sha, why_kept):
    def prove(run):
        u = run.news_busy()
        if u:
            return False, f'the news is running ({u}): duplicates wait until it is done'
        why = r17_keeper_problem(run, keeper)
        if why:
            return False, f'the copy that stays ({plain(keeper)}) cannot be relied on: {why}'
        fresh = run.proving_at_delete   # right before deleting: read both copies again in full
        for f in (c.paths[0], keeper):
            try:
                sz = os.path.getsize(xp(f))
            except OSError:
                return False, f'{plain(f)} is gone'
            if sz != size:
                return False, f'{plain(f)} changed size'
            if r17_sha(run, f, fresh=fresh) != sha:
                return False, f'{plain(f)} is no longer byte-identical (or could not be read)'
        return True, (f'exact duplicate: same size ({size:,} bytes) and same SHA-256 ({sha[:16]}) as {plain(keeper)}, '
                      f'which STAYS because {why_kept}' + ('; both read again in full right before deleting' if fresh else ''))
    return prove


def find_r17(run, deep, opts, deadline):
    """R17. Exact duplicates (Jaron 11/30 12:50 PM: "any doubles can always have this done"). Files of 50 MB or more with the
    same size AND the same full SHA-256: one copy stays (canonical folder, then oldest created, then shortest path), the rest go.
    Only files whose size matches another file are read, so the run stays cheap."""
    cfg = run.cfg
    pic_ok, pic_why = pictures_ok(cfg)
    if not pic_ok:
        run.step_notes.append('R17: ' + pic_why)
    run.done_lines()   # DONE scratch folders: a copy there is never the one that stays
    files, skipped = r17_walk(run, deadline)
    if skipped:
        run.step_notes.append('R17 did not look inside: ' + ', '.join(f'{v} x {k}' for k, v in sorted(skipped.items())) +
                              ' (a copy there is part of that folder, not a loose double)')
    by_size = {}
    for p in files:
        try:
            st = os.stat(xp(p))
        except OSError:
            continue
        by_size.setdefault(st.st_size, []).append((p, st))
    for size in sorted(by_size, reverse=True):
        group = by_size[size]
        if len(group) < 2:
            continue
        by_sha = {}
        for p, st in group:
            if getattr(st, 'st_nlink', 1) > 1 or r17_tracked(run, p):   # a hard link frees nothing; git-tracked = a git folder
                continue
            sha = r17_sha(run, p, deadline=deadline)
            if sha:
                by_sha.setdefault(sha, []).append((p, getattr(st, 'st_birthtime', 0) or st.st_ctime))
        for sha, copies in by_sha.items():
            if len(copies) < 2:
                continue
            ranked = sorted(copies, key=lambda x: r17_rank(run, x[0], x[1]))
            keeper = ranked[0][0]
            kr = r17_rank(run, keeper, ranked[0][1])
            why_kept = r17_why_kept(kr, r17_rank(run, ranked[1][0], ranked[1][1]))
            for p, _ in ranked[1:]:
                rel_h = norm(p)[len(norm(cfg.home)) + 1:]
                needles = [rel_h] + ([norm(p)[len(norm(cfg.ai)) + 1:]] if under(p, cfg.ai) else [])
                c = Cand('R17', f'Exact duplicate of {plain(keeper)} (that copy stays)', [p], scan_r=scan(p), needles=needles)
                if kr[0] >= 10:
                    c.set('keep', 'every copy sits in a scratch folder another rule clears: that rule decides')
                else:
                    c.prove_fn = r17_prover(c, keeper, size, sha, why_kept)
                yield c


WALK_RULES = {'R3', 'R4', 'R5', 'R6', 'R7', 'R8', 'R16', 'R17'}
FINDERS = {'R1': find_r1, 'R2': find_r2, 'R3': find_r3, 'R4': find_r4, 'R5': find_r5, 'R6': find_r6, 'R7': find_r7, 'R8': find_r8,
           'R9': find_r9, 'R10': find_r10, 'R11': find_r11, 'R12': find_r12, 'R13': find_r13, 'R14': find_r14, 'R15': find_r15, 'R16': find_r16,
           'R17': find_r17}


# ============================================================================================================ reports
STATUS_WORDS = {'delete': 'WOULD CLEAR', 'deleted': 'CLEARED', 'keep': 'KEPT', 'refused': 'REFUSED (never list)', 'wait': 'WAITING',
                'covered': 'INSIDE ANOTHER ITEM', 'failed': 'FAILED', 'new': 'NOT CHECKED'}


def report_only(run):
    """Things the sweep never deletes but lists every day."""
    cfg = run.cfg
    lines = []
    cp = os.path.join(cfg.home, '.claude', 'projects', 'C--Users-lilli-AI-Shared')
    try:
        for f in os.listdir(cp):
            if f.endswith('.jsonl') and not f.startswith((MAIN_CHAT, FABLE_CHAT)):
                sz = os.path.getsize(os.path.join(cp, f))
                if sz > 500 * MB:
                    lines.append(f'Extra "(fork)" copy of a chat: {f[:8]} ({gb(sz)}). The main seat checks it byte for byte and removes it with the Claude app\'s own delete.')
    except OSError:
        pass
    tc = os.path.join(cfg.temp, 'claude')
    if os.path.isdir(tc):
        try:
            s = scan(tc, time.monotonic() + 60)
            if s.size > 5 * GIB:
                lines.append(f'Temp\\claude is {gb(s.size)} (over 5 GB). It is a live Claude store: never cleared by the sweep; clear it only when no Claude window is open.')
        except StepTimeout:
            lines.append('Temp\\claude: too big to measure in a minute.')
    mr = os.path.join(cfg.neck, 'Saved', 'MovieRenders')
    try:
        shows = [f for f in os.listdir(mr) if re.fullmatch(r'Ep_\d{8}\.mp4', f)]
        missing = [f for f in shows if not run.show_offsite(parse_day(f[3:7], f[7:9], f[9:11]) or dt.date.min)[0]]
        total = sum(os.path.getsize(os.path.join(mr, f)) for f in missing)
        lines.append(f'Finished news shows with no copy off the MSI: {len(missing)} of {len(shows)} shows, {gb(total)}. '
                     'Until they have one, old news days keep their voices, wall pictures and phone cuts '
                     '(the main seat: add Saved/MovieRenders/Ep_*.mp4 to tools/offsite_backup.py).')
    except OSError:
        pass
    return lines


def history_update(run, free):
    h = run._load_json(run.cfg.history_json, [])
    h.append({'t': round(now_ts()), 'free_gb': round(free / GIB, 2)})
    h = h[-200:]
    run._save_json(run.cfg.history_json, h)
    day_ago = now_ts() - DAY
    recent = [x['free_gb'] for x in h if x['t'] >= day_ago]
    low = min(recent) if recent else None
    pace = None
    old = [x for x in h if x['t'] <= now_ts() - 2 * DAY]
    if old:
        a = old[-1]
        days = (now_ts() - a['t']) / DAY
        if days > 0:
            pace = (free / GIB - a['free_gb']) / days
    return low, pace


def write_reports(run, free_before, free_after, mode):
    cfg = run.cfg
    cands = run.cands
    by = {}
    for c in cands:
        by.setdefault(c.status, []).append(c)
    clear = sorted(by.get('delete', []) + by.get('deleted', []), key=lambda c: -c.size)
    total = sum(c.size if c.status == 'delete' else c.freed for c in clear)
    stamp = fmt_time()
    low, pace = history_update(run, free_after)
    # ---- last-dry-run.md (dry runs only; a news-guard check that found enough room leaves the daily list alone)
    if not run.apply and (cands or not run.guard):
        L = [f'# Daily cleanup: dry run, {stamp}', '',
             f'Mode: {mode}. Nothing was deleted. Free space now: {free_before / GIB:.1f} GB.',
             f'**Would clear {len(by.get("delete", []))} items, {gb(total)}** (free space would go to about {(free_before + total) / GIB:.0f} GB).', '',
             'Every item below matched a rule in `projects/msi-cleanup/RULES.md`. Only "WOULD CLEAR" items passed their proof.', '']
        if run.step_notes:
            L += ['## Notes from this run', ''] + [f'- {n}' for n in run.step_notes] + ['']
        L += ['## Would clear (biggest first)', '', '| # | Size | Rule | What | Proof |', '|---|---|---|---|---|']
        for i, c in enumerate([c for c in clear if c.status == 'delete'], 1):
            L.append(f'| {i} | {gb(c.size)} | {c.rule} | {c.what}<br>`{plain(c.paths[0])}`{" (+%d more)" % (len(c.paths) - 1) if len(c.paths) > 1 else ""} | {c.proof}{" - " + c.note if c.note else ""} |')
        for st in ('wait', 'keep', 'refused', 'covered', 'failed'):
            items = sorted(by.get(st, []), key=lambda c: -c.size)
            if not items:
                continue
            L += ['', f'## {STATUS_WORDS[st]} ({len(items)} items, {gb(sum(c.size for c in items))})', '', '| Size | Rule | What | Why |', '|---|---|---|---|']
            for c in items:
                L.append(f'| {gb(c.size)} | {c.rule} | {c.what}<br>`{plain(c.paths[0]) if c.paths else ""}` | {c.reason} |')
        os.makedirs(os.path.dirname(cfg.dry_md), exist_ok=True)
        with open(cfg.dry_md, 'w', encoding='utf-8') as f:
            f.write('\n'.join(L).replace('\r', '') + '\n')
    # ---- disk-plan.md (every run)
    P = [f'# Disk plan ({stamp})', '', f'**Free space now: {free_after / GIB:.1f} GB** of the MSI\'s disk. The news needs about 86 GB free while it films; the cleanup keeps 100 GB free.']
    if low is not None:
        P.append(f'Lowest free space seen by the cleanup in the last 24 hours: {low:.1f} GB.')
    if pace is not None:
        if pace < -0.05:
            days_left = (free_after / GIB - 100) / -pace
            P.append(f'Pace: free space is shrinking about {-pace:.1f} GB a day' + (f'; about {days_left:.0f} days until under 100 GB.' if days_left > 0 else '; already under 100 GB.'))
        else:
            P.append(f'Pace: free space is steady or growing ({pace:+.1f} GB a day).')
    if run.guard_line:
        P.append(run.guard_line[0].upper() + run.guard_line[1:] + '.')
    P += ['', f'## What was cleaned ({mode})', '']
    if run.apply:
        done = sorted(by.get('deleted', []), key=lambda c: -c.freed)
        if done:
            P.append(f'Cleared {len(done)} items, {gb(run.freed)}. Every one is in `state/cleanup-log.md` with its proof.')
            P += [f'- {gb(c.freed)}: {c.what} ({TITLES[c.rule]})' for c in done[:25]]
        else:
            P.append('Nothing was cleared this run.')
    else:
        P.append(f'This was a dry run: nothing was deleted. It would clear {len(by.get("delete", []))} items, {gb(total)}. List: `projects/msi-cleanup/last-dry-run.md`.')
        P += [f'- {gb(c.size)}: {c.what}' for c in clear[:15]]
    failed = by.get('failed', [])
    if failed:
        P += ['', '## Problems', ''] + [f'- {c.what}: {c.reason}' for c in failed]
    P += ['', '## Waiting (for an AI to look at; nothing here needs Jaron)', '']
    waits = list(dict.fromkeys(run.notes))
    groups = {}
    for c in by.get('wait', []):
        groups.setdefault((c.rule, c.reason), []).append(c)
    for (rule, reason), items in sorted(groups.items(), key=lambda kv: -sum(c.size for c in kv[1])):
        if len(items) == 1:
            waits.append(f'{items[0].what} ({gb(items[0].size)}): {reason}')
        else:
            waits.append(f'{TITLES[rule]}: {len(items)} items ({gb(sum(c.size for c in items))}): {reason}')
    kept_rules = {}
    for c in by.get('keep', []):
        if c.size > 200 * MB:
            kept_rules.setdefault(c.rule, []).append(c)
    for r, items in sorted(kept_rules.items()):
        top = sorted(items, key=lambda c: -c.size)[:3]
        waits.append(f'{TITLES[r]}: {len(items)} items over 0.2 GB kept because their proof did not pass, e.g. ' +
                     '; '.join(f'{c.what} ({gb(c.size)}): {c.reason}' for c in top))
    waits += STATIC_WAITING
    P += [f'- {w}' for w in waits]
    P += ['', '## Listed every day, never deleted by the cleanup', ''] + [f'- {x}' for x in report_only(run)]
    P += ['', 'Rules: `projects/msi-cleanup/RULES.md`. Program: `tools/daily_cleanup.py` (dry run by default; `--apply` deletes only proven items).']
    with open(cfg.plan_md, 'w', encoding='utf-8') as f:
        f.write('\n'.join(P) + '\n')
    if run.seen_changed:
        run._save_json(cfg.seen_json, run.seen)
    cutoff = now_ts() - 30 * DAY   # forget items not listed for 30 days
    run._save_json(cfg.listed_json, {k: v for k, v in run.listed.items() if float(v.get('seen', v.get('t', 0))) >= cutoff})
    if run.showchecks_changed:
        run._save_json(cfg.showcheck_json, run.showchecks)
    return clear, total


def clock_problem(run):
    """A clock that jumped would open every age gate. Compare with the last cleanup run and with the website's own clock
    (the Date line of one HTTPS answer). More than an hour off = this run deletes nothing. Returns why, or None."""
    if run.cfg.test:
        return None
    hist = run._load_json(run.cfg.history_json, [])
    last = max((x.get('t', 0) for x in hist if isinstance(x, dict)), default=0)
    if last and now_ts() < last - 3600:
        return f'the MSI clock is earlier than the last cleanup run ({fmt_time(last)})'
    if run.cfg.network:
        try:
            req = urllib.request.Request(run.cfg.live_site + '/', method='HEAD', headers={'User-Agent': 'hb-daily-cleanup/1.0'})
            with urllib.request.urlopen(req, timeout=20) as r:
                date = r.headers.get('Date')
            if date:
                web = email.utils.parsedate_to_datetime(date).timestamp()
                if abs(web - now_ts()) > 3600:
                    return f'the MSI clock is {abs(web - now_ts()) / 3600:.1f} hours off the website clock'
        except Exception:
            pass   # no answer = only the history check (the network is down; the news has bigger problems)
    return None


def take_lock(run):
    """One cleanup at a time (the task and an AI's manual run never work the same items). Returns why not, or None."""
    if os.name != 'nt':
        return None
    import msvcrt
    try:
        os.makedirs(os.path.dirname(run.cfg.lock_path), exist_ok=True)
        fd = os.open(run.cfg.lock_path, os.O_RDWR | os.O_CREAT)
    except OSError as e:
        return f'could not open the lock file ({e})'
    try:
        msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
    except OSError:
        os.close(fd)
        return 'another cleanup is running'
    run.lock_fd = fd
    return None


def make_safe(run, why):
    """Turn this run into a dry run (nothing deleted) and say why everywhere."""
    if run.apply:
        run.log_line(f'nothing deleted this run: {why}')
    run.apply = False
    run.step_notes.append(f'nothing deleted this run: {why}')


def daily(run):
    free0 = free_bytes(run.cfg)
    if run.apply and not run.cfg.test:
        busy = run.news_busy()
        waited = 0
        while busy and waited < 90 * 60:   # the news first: check again every 5 minutes, up to 90 minutes
            run.out(f'  the news is running ({busy}); waiting 5 minutes')
            time.sleep(300)
            waited += 300
            run.procs(fresh=True)
            busy = run.news_busy()
        run.t0 = time.monotonic()   # the wait does not count against the 45-minute run limit
        if busy:
            make_safe(run, f'the news was still running after {waited // 60} minutes ({busy})')
            run.notes.append('News still running at cleanup time: nothing deleted today. The news lane should look if this repeats.')
    run.done_lines()   # DONE products are protected from the first step on
    for rule, opts in DAILY_STEPS:
        if run.only and rule not in run.only:
            continue
        t = time.monotonic()
        got = run.step(rule, opts, deep=False)
        run.out(f'  {rule} {TITLES[rule]}: {len(got)} items, {time.monotonic() - t:.0f} s')
    free1 = free_bytes(run.cfg)
    if run.apply:
        run.log_line(f'daily run: cleared {gb(run.freed)}; free {free0 / GIB:.1f} -> {free1 / GIB:.1f} GB')
        if run.freed > 10 * GIB and not run.cfg.test:
            try:
                with open(run.cfg.timeline, 'a', encoding='utf-8') as f:
                    f.write(f'- {fmt_time()}: Daily cleanup (tools/daily_cleanup.py) cleared {gb(run.freed)}; free {free0 / GIB:.0f} -> {free1 / GIB:.0f} GB. List: state/cleanup-log.md.\n')
            except OSError:
                pass
    return free0, free1


def news_guard(run):
    cfg = run.cfg
    live = run.apply and not cfg.ignore_clock
    if live and dt.datetime.now().time() >= dt.time(3, 30):   # a late start (missed, or the MSI was asleep): the render owns the disk now
        msg = 'news guard: started at or after 3:30 AM, so it did nothing (the news render starts at 3:50)'
        run.log_line(msg)
        run.guard_line = msg
        f = free_bytes(cfg)
        return f, f
    if live:   # the Integrity Test (1:15, ~34 GB of its own temp) and the off-MSI backup (stops by 2:40) finish first
        while (run.proc_named('integrity_test.py') and dt.datetime.now().time() < dt.time(3, 10)) or \
                (run.proc_named('offsite_backup.py') and dt.datetime.now().time() < dt.time(2, 45)):
            time.sleep(30)
            run.procs(fresh=True)
        run.t0 = time.monotonic()   # the wait does not count against the run limit
    free0 = free_bytes(cfg) if run.pretend_free is None else int(run.pretend_free * GIB)
    extra = 0
    if run.proc_named('integrity_test.py'):   # still running: its temp comes back by itself, so it counts as free
        integ = os.path.join(cfg.temp, 'hb-integrity')
        try:
            extra = scan(integ, time.monotonic() + 60, guard=False).size if os.path.isdir(integ) else 0
        except StepTimeout:
            extra = 0
    if (free0 + extra) / GIB >= GUARD_NEED_GB:
        msg = (f'news guard: {free0 / GIB:.1f} GB free' + (f' (+{gb(extra)} the running Integrity Test gives back)' if extra else '') +
               ', enough for tonight\'s news (needs 100)')
        if run.apply:
            run.log_line(msg)
        run.out('  ' + msg)
        run.guard_line = msg
        return free0, free0
    run.out(f'  news guard: only {free0 / GIB:.1f} GB free; cleaning deeper')
    free = free0
    try:
        run.done_lines()
        for rule, opts in GUARD_STEPS:
            if live and dt.datetime.now().time() >= dt.time(3, 30):
                run.step_notes.append('news guard: reached 3:30 AM, stopped')
                break
            run.out(f'  {rule} {opts or ""} (deep) ...')
            run.step(rule, opts, deep=True)
            free = free_bytes(cfg) if run.apply else free0 + run.planned_bytes
            if (free + extra) / GIB >= GUARD_NEED_GB:
                break
    except Exception as e:   # the buzz below still happens
        run.log_error(f'news guard stopped early: {type(e).__name__}: {e}')
    finally:
        if run.apply:
            free = free_bytes(cfg)
            run.log_line(f'news guard: cleared {gb(run.freed)}; free {free0 / GIB:.1f} -> {free / GIB:.1f} GB')
        if (free + extra) / GIB < GUARD_NEED_GB:
            line = (f"MSI disk: {free / GIB:.0f} GB free before tonight's news, it needs 100. The cleanup cleared everything it safely could. "
                    f"The news will still try, and an AI will clear more after 9 AM. Nothing for you to do.")
            if run.apply:
                try:
                    buzz_once(run, line, free0, free)
                except Exception as e:
                    run.log_error(f'news guard buzz failed: {type(e).__name__}: {e}')
            else:
                run.step_notes.append('news guard (dry): would still be under 100 GB, so it would buzz: ' + line)
    return free0, free


def buzz_once(run, line, free0, free):
    cfg = run.cfg
    state = run._load_json(cfg.buzz_json, {})
    night = run.today.isoformat()
    if state.get('night') == night:
        return
    run._save_json(cfg.buzz_json, {'night': night, 'at': fmt_time()})
    if cfg.test:
        return
    topic = ''
    try:   # the one NTFY_TOPIC line; never printed, never logged
        with open(os.path.join(os.path.expanduser('~'), '.secrets', 'keys.env'), encoding='utf-8-sig') as f:
            for l in f:
                if l.startswith('NTFY_TOPIC='):
                    topic = l.split('=', 1)[1].strip().strip('"')
                    break
    except OSError:
        pass
    if topic:
        try:
            urllib.request.urlopen(urllib.request.Request('https://ntfy.sh/' + topic, data=line.encode('utf-8'),
                                                          headers={'Title': 'MSI disk before the news'}), timeout=20)
        except Exception:
            pass
    biggest = sorted([c for c in run.cands if c.status in ('keep', 'wait')], key=lambda c: -c.size)[:5]
    body = (f'{line}\n\nFree {free0 / GIB:.1f} -> {free / GIB:.1f} GB. Cleared {gb(run.freed)}. Biggest items kept: ' +
            '; '.join(f'{c.what} {gb(c.size)} ({c.reason})' for c in biggest) + '. Details: state/disk-plan.md.')
    run_cmd([sys.executable, os.path.join(cfg.ai, 'tools', 'mailbox.py'), 'send', '--from', 'msi-sweep', '--to', 'claude',
             '--subject', 'MSI disk under 100 GB before the news', '--body', body], timeout=60)


def main(argv=None):
    ap = argparse.ArgumentParser(description='The MSI daily cleanup (dry run by default).')
    ap.add_argument('--apply', action='store_true', help='delete the items whose proof passes (default: dry run)')
    ap.add_argument('--news-guard', action='store_true', help='the 2:50 AM free-space check before the news render')
    ap.add_argument('--test', action='store_true', help='build a fake folder tree in the temp folder and prove the safety rules')
    ap.add_argument('--only', help='comma list of rules, e.g. R1,R14')
    ap.add_argument('--pretend-free', type=float, help="dry runs only: pretend this many GB are free (to try the news guard's deep steps)")
    a = ap.parse_args(argv)
    if a.test:
        return self_test()
    if a.pretend_free is not None and a.apply:
        print('--pretend-free is for dry runs only')
        return 2
    set_background_priority()
    cfg = Cfg(os.path.expanduser('~'))
    only = {x.strip().upper() for x in a.only.split(',')} if a.only else None
    run = Run(cfg, apply=a.apply, guard=a.news_guard, only=only)
    run.pretend_free = a.pretend_free
    mode = ('APPLY' if a.apply else 'DRY RUN') + (' / news guard' if a.news_guard else ' / daily')
    print(f'daily_cleanup {mode} {fmt_time()}  free {free_bytes(cfg) / GIB:.1f} GB')
    busy = take_lock(run)
    if busy:
        print(f'not started: {busy}')
        if a.apply:
            run.log_line(f'{mode}: not started, {busy}')
        return 3
    clock = clock_problem(run)
    if clock:
        make_safe(run, clock)
        mode += ' (made a dry run: ' + clock + ')'
    free0, free1 = news_guard(run) if a.news_guard else daily(run)
    if a.apply and not run.apply and 'made a dry run' not in mode:
        mode += ' (made a dry run: the news was running)'
    clear, total = write_reports(run, free0, free_bytes(cfg), mode)
    print(f'\n{len(run.cands)} candidates checked.')
    if a.apply:
        print(f'Cleared {len([c for c in run.cands if c.status == "deleted"])} items, {gb(run.freed)}. Free now {free_bytes(cfg) / GIB:.1f} GB.')
    else:
        print(f'WOULD CLEAR {len([c for c in clear if c.status == "delete"])} items, {gb(total)}.')
        for c in [c for c in clear if c.status == 'delete'][:15]:
            print(f'  {gb(c.size):>10}  {c.rule:<4} {c.what}')
    counts = {}
    for c in run.cands:
        counts[c.status] = counts.get(c.status, 0) + 1
    print('By result: ' + ', '.join(f'{STATUS_WORDS.get(k, k)} {v}' for k, v in sorted(counts.items())))
    for n in run.step_notes:
        print('note: ' + n)
    print(f'Wrote {cfg.plan_md}' + ('' if a.apply else f' and {cfg.dry_md}'))
    return 0


# =============================================================================================================== test
def set_birth_time(p, t):
    """Tests only: set when a file 'arrived' (Windows creation time), so a fake old file looks old to the arrival check too."""
    if os.name != 'nt':
        return
    ft = ctypes.c_ulonglong(int((t + 11644473600) * 10 ** 7))
    h = _CreateFileW(xp(p), 0x100, 7, None, 3, 0x02000000 | 0x00200000, None)   # WRITE_ATTRIBUTES; backup semantics (folders); no reparse follow
    if h == _INVALID or h is None:
        return
    try:
        _k32.SetFileTime(wintypes.HANDLE(h), ctypes.byref(ft), None, None)
    finally:
        _CloseHandle(wintypes.HANDLE(h))


def self_test():
    """Fake folder tree in the system temp folder. Proves: a rule match with proof deletes; a match without proof does not;
    a NEVER path is refused even if a rule matches, and so is a folder that HOLDS a NEVER thing; a junction is not followed;
    an open file is not deleted; a new rule's first day is list-only; a new item waits one day on the list; short names and
    odd names are refused; old news days keep their pieces until the show has an off-MSI copy; a git copy holding pictures
    that are not in git is kept; a script naming a folder from inside its project keeps it; one error does not stop a run;
    one run at a time; R17 deletes one of two identical files and keeps the right one, keeps same-size files that differ,
    and refuses copies in OneDrive, a OneDrive-backed Pictures and git folders. Touches nothing outside its own temp folder."""
    results = []

    def check(name, ok, detail=''):
        results.append((name, bool(ok), detail))
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f'  ({detail})' if detail and not ok else ''))
    root = tempfile.mkdtemp(prefix='hb-cleanup-test-', dir=tempfile.gettempdir())
    home = os.path.join(root, 'home')
    cfg = Cfg(home)
    cfg.test = True
    cfg.ignore_clock = True
    cfg.network = False
    cfg.show_min = 300
    j = os.path.join
    old = now_ts() - 40 * DAY
    quiet = lambda *a: None

    def write(p, data=b'x' * 2000, t=None):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'wb') as f:
            f.write(data)
        if t:
            os.utime(p, (t, t))
            set_birth_time(p, t)

    def age_tree(p, t):
        for dp, dns, fns in os.walk(p, topdown=False):
            for fn in fns:
                os.utime(j(dp, fn), (t, t))
                set_birth_time(j(dp, fn), t)
            os.utime(dp, (t, t))
            set_birth_time(dp, t)

    def backdate_list(hours):
        lj = run_json(cfg.listed_json)
        for v in lj.values():
            v['t'] = float(v['t']) - hours * 3600
        with open(cfg.listed_json, 'w', encoding='utf-8') as f:
            json.dump(lj, f)

    def run_json(p):
        try:
            with open(p, encoding='utf-8') as f:
                return json.load(f)
        except (OSError, ValueError):
            return {}
    holders = []
    old_finders = dict(FINDERS)
    try:
        for d in (cfg.state, cfg.cleanup_dir, cfg.temp, cfg.projects):
            os.makedirs(d, exist_ok=True)
        today = dt.date.today()
        d_ok = today - dt.timedelta(days=30)        # show + off-MSI copy: every piece may go
        d_noshow = today - dt.timedelta(days=31)    # no show: nothing goes
        d_nooff = today - dt.timedelta(days=32)     # show but no off-MSI copy: only dry\ goes
        d_recent = today - dt.timedelta(days=5)     # inside the last 14 days: never touched
        na = j(cfg.neck, 'NewsAudio')
        mr = j(cfg.neck, 'Saved', 'MovieRenders')
        os.makedirs(mr, exist_ok=True)
        for d in (d_ok, d_noshow, d_nooff, d_recent):
            day = j(na, d.isoformat())
            for f in ('00_00_vex.wav', '00_01_joe.wav', 'episode.wav', j('dry', 'a.wav'), j('walls', 'w_0001.png'), j('vertical', 'youtube.mp4')):
                write(j(day, f))
            write(j(day, 'plan.json'), json.dumps({'date': d.isoformat(), 'fps': 24, 'frames': 48}).encode())
            write(j(day, 'script.json'), b'{"lines": []}')
            write(j(day, 'poster.jpg'))
            age_tree(day, old)
        ff = shutil.which('ffmpeg') or (ffprobe_path().replace('ffprobe', 'ffmpeg') if ffprobe_path() else '')
        shows = {}
        for d in (d_ok, d_nooff, d_recent):
            show = j(mr, f'Ep_{d.strftime("%Y%m%d")}.mp4')
            rc, _, err = run_cmd([ff, '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'color=c=black:s=64x64:r=24', '-t', '2', '-pix_fmt', 'yuv420p', show], timeout=60) if ff else (1, '', 'no ffmpeg')
            os.utime(show, (old, old))
            shows[d] = show
        check('test setup: made 2-second show files with ffmpeg', rc == 0 and all(os.path.isfile(s) for s in shows.values()), err)
        st_ok = os.stat(shows[d_ok])
        with open(cfg.offsite_manifest, 'w', encoding='utf-8') as f:   # the off-MSI backup holds d_ok's show only
            json.dump({'sets': {'shows': {'files': {f'Saved/MovieRenders/Ep_{d_ok.strftime("%Y%m%d")}.mp4': {
                'sha256': 'abc', 'size': st_ok.st_size, 'src_size': st_ok.st_size, 'src_mtime': st_ok.st_mtime}}}},
                'blobs': {'abc': {'complete': True}}}, f)
        show = shows[d_ok]
        T = cfg.temp

        def tdir(name, files=('a.txt',), t=old):
            p = j(T, name)
            for f in files:
                write(j(p, f))
            age_tree(p, t)
            return p
        p_plain = tdir('old-plain')
        p_new = tdir('new-plain', t=now_ts())
        p_sap = tdir('old-sapling-cache')
        p_env = tdir('old-holds-env', files=('a.txt', '.env'))
        p_claude = tdir(j('claude', 'old-store'))
        p_prod = tdir('old-holds-product', files=('a.txt', 'final.mp4'))     # holds a DONE line's product
        p_arrived = tdir('old-dates-but-just-arrived')                      # old change time, arrived now (a copy)
        for dp, dns, fns in os.walk(p_arrived):
            for x in fns + dns:
                set_birth_time(j(dp, x), now_ts())
        keep1 = j(cfg.projects, 'keepme')
        write(j(keep1, 'important.txt'), b'keep me')
        keep2 = j(cfg.projects, 'keepme2')
        write(j(keep2, 'important2.txt'), b'keep me too')
        write(j(cfg.projects, 'proj', 'DONE.md'), f'DONE 2026-11-01 | product: {j(p_prod, "final.mp4")} | scratch: _scratch | by: test\n'.encode())
        p_jin = tdir('old-with-junction')
        lnk = j(p_jin, 'link')
        rcj, _, ej = run_cmd(['cmd', '/c', 'mklink', '/J', lnk, keep1], timeout=30)
        p_jself = j(T, 'old-junction-itself')
        rcj2, _, _ = run_cmd(['cmd', '/c', 'mklink', '/J', p_jself, keep2], timeout=30)
        check('test setup: made two junctions (mklink /J)', rcj == 0 and rcj2 == 0, ej)
        age_tree(p_jin, old)
        p_open = j(T, 'old-open-file.txt')
        write(p_open, t=old)
        holders.append(open(p_open, 'rb'))
        p_dopen = tdir('old-dir-with-open-file', files=('busy.txt', 'other.txt'))
        holders.append(open(j(p_dopen, 'busy.txt'), 'rb'))
        # rules R1 and R14 count as seen yesterday (live); R15 seen today (its first day: list-only)
        yday = (today - dt.timedelta(days=1)).isoformat()
        with open(cfg.seen_json, 'w', encoding='utf-8') as f:
            json.dump({'R1': yday, 'R14': yday, 'R15': today.isoformat()}, f)
        p_r15 = j(cfg.neck, 'Saved', 'Autosaves', 'old-autosave')
        write(j(p_r15, 'x.uasset'))
        age_tree(p_r15, old)

        def snapshot():
            return {p: os.path.lexists(p) for p in (p_plain, p_new, p_sap, p_env, p_claude, p_jin, p_jself, p_open, p_dopen, p_r15, p_prod,
                                                    p_arrived, j(keep1, 'important.txt'), j(keep2, 'important2.txt'))}
        # ---- 1. dry run: nothing changes (it also puts every item on the list: the list day starts)
        before = snapshot()
        wavs_ok = [j(na, d_ok.isoformat(), f) for f in ('00_00_vex.wav', 'dry', 'walls', 'vertical')]
        dry = Run(cfg, apply=False, only={'R1', 'R14', 'R15'}, out=quiet)
        dry.done_lines()
        for rule, opts in DAILY_STEPS:
            dry.step(rule, opts, deep=False)
        write_reports(dry, free_bytes(cfg), free_bytes(cfg), 'TEST DRY RUN')
        check('dry run deletes nothing', snapshot() == before and all(os.path.exists(p) for p in wavs_ok))
        st = {c.what: c for c in dry.cands}

        def status_of(sub):
            for w, c in st.items():
                if sub in w:
                    return c.status, c.reason
            return None, 'not listed'
        check('dry run lists the proven news day as WOULD CLEAR', status_of(f'News {d_ok.isoformat()}: voices')[0] == 'delete', status_of(f'News {d_ok.isoformat()}: voices'))
        check('dry run keeps the news day with no show file', status_of(f'News {d_noshow.isoformat()}:')[0] == 'keep', status_of(f'News {d_noshow.isoformat()}:'))
        check('a news day inside the last 14 days is not even listed', status_of(f'News {d_recent.isoformat()}:')[1] == 'not listed')
        check('Temp\\claude is never even listed', status_of('Temp item claude')[1] == 'not listed')
        check('the show passed a full play-through check (ffmpeg) and it was cached',
              run_json(cfg.showcheck_json).get(os.path.basename(show), {}).get('ok') is True, run_json(cfg.showcheck_json))
        # ---- 2. a day later: apply
        backdate_list(21)
        p_late = tdir('old-plain-appeared-after-the-list')     # never listed before: waits one day even though it is old
        run = Run(cfg, apply=True, only={'R1', 'R14', 'R15'}, out=quiet)
        run.done_lines()
        for rule, opts in DAILY_STEPS:
            run.step(rule, opts, deep=False)
        write_reports(run, free_bytes(cfg), free_bytes(cfg), 'TEST APPLY')
        st = {c.what: c for c in run.cands}
        day_ok = j(na, d_ok.isoformat())
        day_no = j(na, d_noshow.isoformat())
        day_nooff = j(na, d_nooff.isoformat())
        day_recent = j(na, d_recent.isoformat())
        check('rule match WITH proof deletes (R1: old news day whose show exists and has an off-MSI copy -> voices, dry, walls, vertical gone)',
              not any(os.path.exists(p) for p in (j(day_ok, '00_00_vex.wav'), j(day_ok, 'episode.wav'), j(day_ok, 'dry'), j(day_ok, 'walls'), j(day_ok, 'vertical'))),
              status_of(f'News {d_ok.isoformat()}: voices'))
        check("...and that day's kept small files stay (plan.json, script.json, poster.jpg)",
              all(os.path.exists(j(day_ok, f)) for f in ('plan.json', 'script.json', 'poster.jpg')))
        check('...and the finished show itself stays', os.path.exists(show))
        check('rule match WITHOUT proof does not delete (R1: old news day with no show file)',
              all(os.path.exists(j(day_no, f)) for f in ('00_00_vex.wav', 'episode.wav', 'dry', 'walls', 'vertical')), status_of(f'News {d_noshow.isoformat()}:'))
        check('a show with NO off-MSI copy: only dry\\ goes; voices, wall pictures and phone cuts stay (the day can be filmed again)',
              not os.path.exists(j(day_nooff, 'dry')) and all(os.path.exists(j(day_nooff, f)) for f in ('00_00_vex.wav', 'episode.wav', 'walls', 'vertical')),
              status_of(f'News {d_nooff.isoformat()}:'))
        check('a news day inside the last 14 days is untouched', all(os.path.exists(j(day_recent, f)) for f in ('00_00_vex.wav', 'dry', 'walls', 'vertical')))
        check('R14 old plain temp folder is deleted', not os.path.exists(p_plain), status_of('Temp item old-plain'))
        check('R14 temp folder changed today is kept', os.path.exists(p_new), status_of('Temp item new-plain'))
        check('a folder with old dates that just ARRIVED (a copy or unzip) is kept', os.path.exists(p_arrived), status_of('old-dates-but-just-arrived'))
        check('an old item that was not on an earlier list waits one day (listed now, not deleted)',
              os.path.exists(p_late) and status_of('old-plain-appeared-after')[0] == 'wait', status_of('old-plain-appeared-after'))
        check('NEVER path refused even though R14 matches (name contains "sapling")', os.path.exists(p_sap) and status_of('old-sapling-cache')[0] == 'refused', status_of('old-sapling-cache'))
        check('NEVER: folder holding a .env file is refused', os.path.exists(p_env) and status_of('old-holds-env')[0] == 'refused', status_of('old-holds-env'))
        check('NEVER looks INSIDE a folder: one holding a DONE line\'s finished product is refused',
              os.path.exists(j(p_prod, 'final.mp4')) and status_of('old-holds-product')[0] == 'refused', status_of('old-holds-product'))
        check('NEVER: Temp\\claude untouched', os.path.exists(p_claude))
        check('a folder WITH a junction inside is deleted, and the junction target is NOT followed (keepme\\important.txt still there)',
              not os.path.exists(p_jin) and os.path.exists(j(keep1, 'important.txt')), status_of('old-with-junction'))
        check('a candidate that IS a junction is refused, and its target is untouched',
              os.path.lexists(p_jself) and os.path.exists(j(keep2, 'important2.txt')) and status_of('old-junction-itself')[0] == 'refused', status_of('old-junction-itself'))
        check('a file held open by another program is kept (exclusive-open check)', os.path.exists(p_open) and status_of('old-open-file')[0] == 'keep', status_of('old-open-file'))
        check('a folder with an open file inside is kept (Windows refuses the rename)', os.path.exists(j(p_dopen, 'busy.txt')) and os.path.exists(j(p_dopen, 'other.txt')),
              status_of('old-dir-with-open-file'))
        check("R15 was seen only today: its old autosave is not deleted on the first day", os.path.exists(p_r15), status_of('autosave old-autosave'))
        # a brand-new rule (never seen before today): first day is list-only even with --apply
        p_plain2 = tdir('old-plain-2')
        with open(cfg.seen_json, 'w', encoding='utf-8') as f:
            json.dump({}, f)
        run_new = Run(cfg, apply=True, only={'R14'}, out=quiet)
        run_new.step('R14', {}, deep=False)
        st2 = {c.what: c for c in run_new.cands}
        c2 = st2.get('Temp item old-plain-2')
        check("a new rule's first day is list-only (R14 never seen: an old, proven temp folder is NOT deleted)",
              os.path.exists(p_plain2) and c2 is not None and c2.status == 'wait', c2 and (c2.status, c2.reason))
        log = open(cfg.log_md, encoding='utf-8').read() if os.path.exists(cfg.log_md) else ''
        check('every deletion is in cleanup-log.md with rule and proof', 'old-plain' in log and 'R1 Old news-day pieces' in log and 'show Ep_' in log)
        check('disk-plan.md written', os.path.exists(cfg.plan_md))
        # ---- 3. one error in a rule's search keeps that rule's items and the run goes on
        def broken(run, deep, opts, deadline):
            yield Cand('R13', 'Old test browser x', [j(T, 'old-plain-2')], scan_r=scan(j(T, 'old-plain-2')), prove=lambda r: (True, 'x'))
            raise RuntimeError('boom')
        FINDERS['R13'] = broken
        run_err = Run(cfg, apply=True, only={'R13', 'R14'}, out=quiet)
        got = run_err.step('R13', {}, deep=False)
        got2 = run_err.step('R14', {}, deep=False)
        check('an error in one rule keeps its items and the run goes on', got and all(c.status == 'keep' for c in got) and got2 and os.path.exists(p_plain2),
              [(c.status, c.reason) for c in got])
        FINDERS.update(old_finders)
        # ---- 4. NEVER list unit checks (paths a rule could reach)
        fake = Cand('R14', 'unit', [])
        never = [j(mr, 'Ep_20261020.mp4'), j(cfg.projects, 'necklace-voices', '.venv'), j(home, 'Downloads', 'x.exe'),
                 j(home, '.claude', 'projects', 'x.jsonl'), j(home, 'OneDrive', 'doc.txt'), j(cfg.temp, 'claude', 'x'), j(cfg.ai, 'state', 'x.md'),
                 j(cfg.projects, 'sapling', 'data'), j(cfg.projects, 'creature-observatory', 'lab'), j(home, '.secrets', 'keys.env'),
                 j(na, today.isoformat(), 'a.wav'), j(cfg.neck, 'Content', 'Characters', 'Joe.uasset'), j(cfg.site, 'tv'), j(home, '.ollama', 'models'),
                 j(na, d_recent.isoformat(), 'walls'), j(cfg.neck, 'Saved', 'MovieRenders'), j(cfg.neck, 'Saved'), j(cfg.projects, 'turkey-work', 'trailer'),
                 j(cfg.projects, 'some-project'), j(cfg.renders, 'some-render')]
        for rule_name, p in (('R1', never[10]), ('R2', never[11]), ('R3', never[0]), ('R8', never[1]), ('R6', never[12]), ('R1', never[14]),
                             ('R5', never[15]), ('R5', never[16]), ('R5', never[17]), ('R5', never[18]), ('R3', never[19])):
            fake.rule = rule_name
            check(f'NEVER refuses {plain(p)[len(home) + 1:]} for {rule_name}', run.refuse(p, fake) is not None)

        def never_only(p):   # the NEVER list and the refused words alone, without the per-rule places
            n = norm(p)
            if any(w in n for w in REFUSED_WORDS):
                return 'word'
            return never_reason(n[len(norm(home)) + 1:], 'R3', run)
        bad = [p for p in never if never_only(p) is None]
        check(f'the NEVER list by itself (not just the per-rule places) covers all {len(never)} protected paths', not bad, ', '.join(bad))
        fake.rule = 'R1'
        check("R1 may still clear a recent day's throwaway .chrome browser", run.refuse(j(na, d_recent.isoformat(), '.chrome'), fake) is None,
              run.refuse(j(na, d_recent.isoformat(), '.chrome'), fake))
        kept_small = [j(na, d_ok.isoformat(), f) for f in ('plan.json', 'script.json', 'poster.jpg', 'manifest_joe.json')]
        check("NEVER refuses a news day's kept small files even for R1", all(run.refuse(p, fake) for p in kept_small))
        fake.rule = 'R2'
        check('R2 may reach exactly its own per-day pair (Content\\NewsAudio\\E20261001)',
              run.refuse(j(cfg.neck, 'Content', 'NewsAudio', 'E20261001'), fake) is None, run.refuse(j(cfg.neck, 'Content', 'NewsAudio', 'E20261001'), fake))
        g = run.content_guard('R5')
        check('the inside check refuses a finished news show inside any folder', g(j(mr, 'Ep_20261020.mp4')) is not None)
        # ---- 5. short (8.3) names and odd names
        longd = tdir('old-folder-with-a-long-name-for-short')
        buf = ctypes.create_unicode_buffer(600)
        n83 = ctypes.windll.kernel32.GetShortPathNameW(longd, buf, 600) if os.name == 'nt' else 0
        short_last = os.path.basename(buf.value) if n83 else ''
        short = j(T, short_last) if short_last else ''   # only the last part short: the rest of the path matches the user folder
        fake.rule = 'R14'
        if short_last and short_last.lower() != os.path.basename(longd).lower():
            check('a short (8.3) name is refused (the NEVER list reads real names)', run.refuse(short, fake) is not None, short)
        else:
            check('short names are off on this disk (nothing to refuse)', True)
        oc = Cand('R14', 'odd', [j(T, 'claude.')])
        run.evaluate(oc)
        check('an odd name ending in a dot (Windows reads it as another name) is refused', oc.status == 'refused', (oc.status, oc.reason))
        # ---- 6. git copies: pictures not in git keep the copy; small notes are saved
        repo = j(cfg.projects, 'wt-test')
        os.makedirs(repo, exist_ok=True)
        git(repo, 'init', '-q')
        write(j(repo, 'index.html'), b'<html></html>')
        write(j(repo, '.gitignore'), b'qa/\nnode_modules/\n')
        git(repo, 'add', '-A')
        git(repo, '-c', 'user.email=t@t', '-c', 'user.name=t', 'commit', '-q', '-m', 'x')
        write(j(repo, 'notes.md'), b'note')
        write(j(repo, 'node_modules', 'pkg', 'big.bin'), b'x' * (2 * MB))
        ok1, why1, save1 = untracked_report(repo)
        write(j(repo, 'qa', 'shot-1.png'), b'png')   # ignored by git, and a result
        ok2, why2, _ = untracked_report(repo)
        check('a git copy with only small notes outside git may go (the notes are saved first; node_modules ignored)',
              ok1 and save1 == ['notes.md'], (ok1, why1, save1))
        check('a git copy holding a picture that git ignores is KEPT', not ok2, why2)
        # ---- 7. a script naming a folder from inside its own project keeps it (and a bigger folder holding it)
        ep = j(cfg.ai, 'projects', 'chan', 'ep1')
        write(j(ep, 'finish.py'), b'W0 = os.path.join(D, "work")\nalt = os.path.join(W0, "pil", "f_%04d.png")\n')
        pil = j(ep, 'work', 'pil')
        write(j(pil, 'f_0001.png'))
        hu = Run(cfg, apply=False, out=quiet)
        cp = Cand('R3', 'Frames chan/ep1/work/pil', [pil], needles=['chan/ep1/work/pil'])
        cp.local_root = ep
        cp.status, cp.proof = 'delete', 'video proof'
        hu.hidden_users([cp])
        check('a folder its own project\'s script names from inside ("pil") is kept', cp.status == 'keep', (cp.status, cp.reason))
        cw = Cand('R4', 'TV making-of chan/ep1/work', [j(ep, 'work')])
        cw.status = 'delete'
        hu._step_delete('R4', [cw], time.monotonic() + 60)
        check('...and a bigger folder holding it is kept too', cw.status == 'keep', (cw.status, cw.reason))
        hu2 = Run(cfg, apply=False, out=quiet)
        hu2._corpus = hu._corpus
        cw2 = Cand('R4', 'TV making-of chan/ep1/work', [j(ep, 'work')], needles=['chan/ep1/work'])
        cw2.local_root, cw2.local_checks = ep, [pil]
        cw2.status, cw2.proof = 'delete', 'episode live'
        hu2.hidden_users([cw2])
        check('...even on its own: a making-of folder holding a frame folder its script uses is kept', cw2.status == 'keep', (cw2.status, cw2.reason))
        # ---- 8. DONE-line holes
        dl = {'scratch': j(cfg.projects, 'proj')}
        check("a DONE line whose scratch is the project itself is not used", done_scratch_problem(dl, j(cfg.projects, 'proj', 'DONE.md'), 'x') != '')
        dl = {'scratch': j(cfg.projects, 'proj', 'frames')}
        check('a DONE line whose scratch is not a _scratch folder is not used', done_scratch_problem(dl, j(cfg.projects, 'proj', 'DONE.md'), 'x') != '')
        dl = {'scratch': j(cfg.projects, 'proj', '_scratch')}
        check('a DONE line with a _scratch folder inside its project is used', done_scratch_problem(dl, j(cfg.projects, 'proj', 'DONE.md'), 'x') == '')
        # ---- 9. one run at a time
        ra, rb = Run(cfg, out=quiet), Run(cfg, out=quiet)
        la, lb = take_lock(ra), take_lock(rb)
        check('only one cleanup runs at a time (a second one does not start)', la is None and lb == 'another cleanup is running', (la, lb))
        if ra.lock_fd is not None:
            os.close(ra.lock_fd)
        # ---- 10. R17 exact duplicates: one copy stays, the rest go; same size but different content stays; OneDrive refused
        cfg.dup_min = 1000                                       # the real rule: 50 MB
        cfg.pictures_target = j(home, 'OneDrive', 'Pictures')    # like the MSI: Windows' Pictures is backed up by OneDrive
        cfg._r17_roots = None
        V, D = j(home, 'Videos'), j(home, 'Downloads')
        rec, inst = os.urandom(6000), os.urandom(7000)
        rec_keep = j(V, 'Screen Recordings', 'Screen Recording 1.mp4')
        rec_copy = j(V, 'Recording 1.mp4')                       # older, but the canonical folder wins
        write(rec_keep, rec, t=old)
        write(rec_copy, rec, t=old - 5 * DAY)
        inst_keep, inst_copy = j(D, 'setup.exe'), j(D, 'setup (1).exe')
        write(inst_keep, inst, t=old - 3 * DAY)                  # the oldest of two in the same folder stays
        write(inst_copy, inst, t=old)
        same_a, same_b = j(D, 'same-size-a.bin'), j(D, 'same-size-b.bin')
        write(same_a, b'a' * 8000, t=old)                        # same size, different content
        write(same_b, b'b' * 8000, t=old)
        od1 = j(home, 'OneDrive', 'Videos', 'Recording 1.mp4')  # identical copies in OneDrive paths
        od2 = j(D, 'OneDrive backup', 'Recording 1.mp4')
        pic = j(home, 'Pictures', 'Recording 1.mp4')             # Pictures is OneDrive-backed here: never looked in
        gitc = j(D, 'some-repo', 'Recording 1.mp4')              # inside a git copy: never looked in
        small_a, small_b = j(D, 'small-a.bin'), j(D, 'small-b.bin')
        for p in (od1, od2, pic, gitc):
            write(p, rec, t=old)
        os.makedirs(j(D, 'some-repo', '.git'), exist_ok=True)
        write(small_a, b's' * 500, t=old)                        # under the size floor: never looked at
        write(small_b, b's' * 500, t=old)
        r17_files = (rec_keep, rec_copy, inst_keep, inst_copy, same_a, same_b, od1, od2, pic, gitc, small_a, small_b)
        with open(cfg.seen_json, 'w', encoding='utf-8') as f:
            json.dump({'R17': yday}, f)

        def r17_run(apply):
            r = Run(cfg, apply=apply, only={'R17'}, out=quiet)
            r.done_lines()
            r.step('R17', {}, deep=False)
            write_reports(r, free_bytes(cfg), free_bytes(cfg), 'TEST R17')
            return r, {norm(c.paths[0]): c for c in r.cands}
        rd, by = r17_run(False)
        check('R17 dry run deletes nothing and lists both extra copies as WOULD CLEAR',
              all(os.path.exists(p) for p in r17_files) and by.get(norm(rec_copy)) is not None and by[norm(rec_copy)].status == 'delete'
              and by.get(norm(inst_copy)) is not None and by[norm(inst_copy)].status == 'delete',
              {plain(k): (c.status, c.reason) for k, c in by.items()})
        check('R17 never lists the copy that stays, same-size-but-different files, files under the size floor, or copies in OneDrive, '
              'a OneDrive-backed Pictures or a git folder',
              not any(norm(p) in by for p in (rec_keep, inst_keep, same_a, same_b, small_a, small_b, od1, od2, pic, gitc)),
              [plain(k) for k in by])
        backdate_list(21)
        cfg.fake_news_busy = 'a fake news render'
        rb, by = r17_run(True)
        check('R17: while the news runs, no duplicate is deleted', os.path.exists(rec_copy) and os.path.exists(inst_copy),
              {plain(k): (c.status, c.reason) for k, c in by.items()})
        cfg.fake_news_busy = None
        ra17, by = r17_run(True)
        check('R17: identical files -> one deleted, one kept (the Screen Recordings copy stays though the Videos root copy is older: canonical folder first)',
              not os.path.exists(rec_copy) and os.path.exists(rec_keep), by.get(norm(rec_copy)) and (by[norm(rec_copy)].status, by[norm(rec_copy)].reason))
        check('R17: two identical installers in one folder -> the oldest stays, the "(1)" copy goes',
              not os.path.exists(inst_copy) and os.path.exists(inst_keep), by.get(norm(inst_copy)) and (by[norm(inst_copy)].status, by[norm(inst_copy)].reason))
        check('R17: same size but different content -> both kept',
              os.path.exists(same_a) and os.path.exists(same_b) and norm(same_a) not in by and norm(same_b) not in by)
        check('R17: the OneDrive, Pictures (OneDrive-backed), git-folder and small copies are all still there',
              all(os.path.exists(p) for p in (od1, od2, pic, gitc, small_a, small_b)))
        fake17 = Cand('R17', 'unit', [])
        check('R17 refuses a copy inside a fake OneDrive path (even if a search listed it)',
              all(ra17.refuse(p, fake17) for p in (od1, od2)), [ra17.refuse(p, fake17) for p in (od1, od2)])
        oc17 = Cand('R17', 'dup in OneDrive', [od2], scan_r=scan(od2), prove=lambda r: (True, 'same SHA-256'))
        ra17.evaluate(oc17)
        check('...and a candidate there is REFUSED before any proof runs', oc17.status == 'refused' and os.path.exists(od2), (oc17.status, oc17.reason))
        check('R17 refuses a copy in a git folder and in a OneDrive-backed Pictures',
              ra17.refuse(gitc, fake17) is not None and ra17.refuse(pic, fake17) is not None, (ra17.refuse(gitc, fake17), ra17.refuse(pic, fake17)))
        fake_r3 = Cand('R3', 'unit', [])
        check('other rules still never touch personal folders (Videos refused for R3, Downloads for R14)',
              run.refuse(rec_keep, fake_r3) is not None and run.refuse(inst_keep, Cand('R14', 'unit', [])) is not None)
        log = open(cfg.log_md, encoding='utf-8').read() if os.path.exists(cfg.log_md) else ''
        check('R17: the log line names the deleted copy, the copy that STAYS, and says both were read again',
              'Recording 1.mp4' in log and 'R17 Exact duplicates' in log and plain(rec_keep) in log and 'which STAYS' in log
              and 'read again in full' in log, log[-600:])
    finally:
        FINDERS.update(old_finders)
        for h in holders:
            try:
                h.close()
            except OSError:
                pass
        for jn in (j(cfg.temp, 'old-junction-itself'),):
            try:
                if os.path.lexists(jn):
                    os.rmdir(jn)
            except OSError:
                pass
        for dp, dns, fns in os.walk(root):
            for d in list(dns):
                full = j(dp, d)
                if path_is_link(full):
                    try:
                        os.rmdir(full)
                    except OSError:
                        pass
                    dns.remove(d)
        shutil.rmtree(root, ignore_errors=True)
        if os.path.exists(root):   # git marks its object files read-only
            def _onerr(func, path, exc):
                try:
                    os.chmod(path, stat.S_IWRITE)
                    func(path)
                except OSError:
                    pass
            try:
                shutil.rmtree(root, onexc=_onerr)
            except TypeError:
                shutil.rmtree(root, onerror=_onerr)
    n_ok = sum(1 for r in results if r[1])
    print(f'\n{n_ok} of {len(results)} checks passed. Test folder removed: {not os.path.exists(root)}')
    return 0 if n_ok == len(results) else 1


if __name__ == '__main__':
    sys.exit(main())
