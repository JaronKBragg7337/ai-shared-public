"""money_common.py - small shared pieces for the Money Desk scripts (12/2/2026, Claude Code).

Used by tools/money_scout.py and tools/money_skeptic.py (tools/money_ledger.py only uses the log and the news-window check).
- log(): one line to state/money-desk.log. Never prints a key (scrub() hides anything key-shaped).
- in_news_window(): True from 2:30 to 8:00 AM. The daily news render owns that window; desk jobs never run in it.
- run_seat(): one tools/team_ask.py call, windowless, with a hard time limit that kills the whole process tree.
- mail_claude(): one note to claude in the internal Supabase mailbox (the only place these scripts send anything).
Keys are only ever loaded inside team_ask.py / mailbox.py; nothing here reads a key file.
"""
import datetime
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "state", "money-desk.log")
DESK = os.path.join(ROOT, "projects", "money-desk")
TODAY_MD = os.path.join(DESK, "TODAY.md")
SCOUT_DIR = os.path.join(DESK, "scout")
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)   # 11/24 rule: scheduled jobs never open a console
NEWS_START = (2, 30)   # the news render runs 2:38-8:00 AM; start the guard a few minutes early
NEWS_END = (8, 0)


def scrub(text):
    """Hide anything that looks like a key or token before it goes into a log or a file."""
    text = re.sub(r"\b(sk|xai|pk|rk|ghp|gho)[-_][A-Za-z0-9_-]{16,}|\beyJ[A-Za-z0-9_.-]{20,}", "[hidden]", str(text or ""))
    return re.sub(r"(?i)(bearer|authorization|api[_-]?key|token)\s*[:=]\s*\S+", r"\1=[hidden]", text)


def log(who, msg):
    line = "%s | %s | %s\n" % (datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), who, scrub(msg).replace("\n", " ")[:600])
    try:
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    say(line.rstrip())


def say(msg):
    """Print only when there is a console (pythonw has none)."""
    try:
        if sys.stdout:
            print(msg)
    except Exception:
        pass


def in_news_window(now=None):
    now = now or datetime.datetime.now()
    return NEWS_START <= (now.hour, now.minute) < NEWS_END


def seconds_to_news(now=None):
    """Seconds until the next 2:30 AM, so no job can run on into the news window."""
    now = now or datetime.datetime.now()
    start = now.replace(hour=NEWS_START[0], minute=NEWS_START[1], second=0, microsecond=0)
    if now >= start:
        start += datetime.timedelta(days=1)
    return int((start - now).total_seconds())


def console_python():
    """python.exe next to pythonw.exe: started with CREATE_NO_WINDOW it gets a hidden console its children share."""
    exe = sys.executable or "python"
    alt = os.path.join(os.path.dirname(exe), "python.exe")
    return alt if os.path.basename(exe).lower() == "pythonw.exe" and os.path.exists(alt) else exe


def kill_tree(pid):
    try:
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(pid)], capture_output=True, timeout=30, creationflags=NO_WINDOW)
    except Exception:
        pass


def run_seat(seat, prompt, timeout):
    """Ask one crew seat once through tools/team_ask.py. Returns (ok, answer_text, problem). Never raises.
    Its temp folder (prompt + answer) is removed afterwards, so no daily leftovers pile up in %TEMP%."""
    timeout = int(min(timeout, seconds_to_news() - 120))
    if timeout < 120:
        return False, "", "too close to the news window, not started"
    tmp = tempfile.mkdtemp(prefix="money-%s-" % seat)
    try:
        return _run_seat(seat, prompt, timeout, tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _run_seat(seat, prompt, timeout, tmp):
    pfile, ofile = os.path.join(tmp, "prompt.txt"), os.path.join(tmp, "answer.md")
    with open(pfile, "w", encoding="utf-8") as f:
        f.write(prompt)
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    try:
        p = subprocess.Popen([console_python(), os.path.join(ROOT, "tools", "team_ask.py"), seat, pfile, ofile],
                             cwd=ROOT, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                             creationflags=NO_WINDOW)
    except Exception as e:
        return False, "", "could not start team_ask.py: %r" % e
    try:
        _, err = p.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        kill_tree(p.pid)
        try:
            p.communicate(timeout=30)
        except Exception:
            pass
        return False, "", "timed out after %d min (stopped it)" % (timeout // 60)
    err = (err or b"").decode("utf-8", "replace")
    answer = ""
    if os.path.exists(ofile):
        with open(ofile, encoding="utf-8", errors="replace") as f:
            answer = f.read().strip()
    if p.returncode != 0:
        last = [l for l in err.strip().splitlines() if l.strip()][-1:] or ["no error text"]
        return False, answer, "team_ask.py exit %s: %s" % (p.returncode, last[0][:300])
    if not answer or answer.startswith("[no stdout]") or answer.startswith("[codex wrote no answer]") or len(answer) < 40:
        return False, answer, "empty or failed answer: %s" % answer[:300]
    if re.search(r"402|exhausted|usage limit|quota|rate limit|out of credits", answer[:400], re.I) and len(answer) < 800:
        return False, answer, "looks out of usage: %s" % answer[:300]
    return True, answer, ""


def mail_claude(sender, subject, body):
    """One note to claude in the internal Supabase mailbox. Returns True when it went in."""
    try:
        r = subprocess.run([console_python(), os.path.join(ROOT, "tools", "mailbox.py"), "send", "--from", sender, "--to",
                            "claude", "--subject", subject, "--body", body], capture_output=True, timeout=60, cwd=ROOT,
                           creationflags=NO_WINDOW, stdin=subprocess.DEVNULL,
                           env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        if r.returncode != 0:
            log(sender, "mailbox send FAILED: %s" % (r.stderr or b"").decode("utf-8", "replace").strip()[-200:])
            return False
        return True
    except Exception as e:
        log(sender, "mailbox send FAILED: %r" % e)
        return False


def scout_files():
    """Scout files, oldest first: projects/money-desk/scout/YYYY-MM-DD.md."""
    try:
        names = sorted(n for n in os.listdir(SCOUT_DIR) if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.md", n))
    except OSError:
        return []
    return [os.path.join(SCOUT_DIR, n) for n in names]


def table_rows(text):
    """Every markdown table in text as a list of dicts (header -> cell). Odd lines are skipped, never fatal."""
    out, header = [], None
    for raw in (text or "").splitlines():
        line = raw.strip()
        if not line.startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip("|"))]
        if header is None:
            header = [re.sub(r"\s+", " ", c).lower() for c in cells]
            continue
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        row = {header[i] if i < len(header) else "col%d" % i: c for i, c in enumerate(cells)}
        out.append(row)
    return out


def pick(row, *starts):
    """The first cell whose header starts with one of the given words."""
    for s in starts:
        for k, v in row.items():
            if k.startswith(s):
                return v
    return ""


URL_RE = re.compile(r"https?://[^\s|)\]>\"']+")


def url_key(url):
    u = url.lower().split("#")[0].split("?")[0].rstrip("/.,;")
    return re.sub(r"^https?://(www\.)?", "", u)


def name_key(name):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\*|\[|\]|\(.*?\)", "", (name or "").lower()))


def short(text, n):
    """Cut long text at a word boundary, for phone-width lines."""
    text = re.sub(r"\s+", " ", (text or "")).strip()
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0].rstrip(" ,.;:(") + "..."


def scout_items(text):
    """The items in a scout answer: table rows that carry an https link."""
    items = []
    for row in table_rows(text):
        joined = " | ".join(row.values())
        m = URL_RE.search(pick(row, "organizer", "page", "link", "url") or joined)
        if not m:
            continue
        name = re.sub(r"[*_`]", "", pick(row, "name") or "").strip() or m.group(0)
        dl = pick(row, "deadline")
        d = re.search(r"\d{4}-\d{2}-\d{2}", dl)
        items.append({"name": name[:120], "url": m.group(0), "deadline": dl[:80], "date": d.group(0) if d else "",
                      "prize": short(pick(row, "prize"), 70), "fits": short(pick(row, "fits"), 110)})
    return items
