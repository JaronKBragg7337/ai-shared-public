"""Keep every AI command-line tool on the MSI up to date, by itself (Claude Code, 12/28/2026).

Jaron 12/28 10:05 AM, after the Grok CLI turned out to be 24 versions behind (it stopped seeing his SuperGrok plan):
"makes me wonder if we could do something so these things update themselves automatically like the CLI for all AI
applications I use."

Daily (task "HB AI Tools Update", 10:30 AM, after the news). For each tool: check, update, then test it.
If the test fails it goes back to the version before and buzzes Jaron's phone. Never kills a process.
Claude Code, Ollama and the desktop apps update themselves; their versions are only recorded.
Log: state/ai-cli-updates.md (one line per tool per run).
Run by hand: python tools/ai_cli_update.py [--check]   (--check = look only, change nothing)
"""
import datetime, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LOG = os.path.join(ROOT, "state", "ai-cli-updates.md")
HOME = os.path.expanduser("~")
CHECK_ONLY = "--check" in sys.argv
NOWIN = 0x08000000  # CREATE_NO_WINDOW


def run(cmd, timeout=600):
    try:
        p = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=timeout, creationflags=NOWIN)
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except subprocess.TimeoutExpired:
        return 124, "timed out"


def ver(cmd):
    code, out = run(cmd, 120)
    m = re.search(r"\d+\.\d+\.\d+", out)
    return m.group(0) if (code == 0 and m) else None


def log(line):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    new = not os.path.exists(LOG)
    with open(LOG, "a", encoding="utf-8") as f:
        if new:
            f.write("# AI tool updates (tools/ai_cli_update.py, daily 10:30 AM)\n\n")
        f.write(line + "\n")
    print(line)


def buzz(msg):
    env = dict(os.environ, NTFY_PRIORITY="high")
    subprocess.run([sys.executable, os.path.join(HERE, "ntfy-say.py"), "AI tool update failed", msg],
                   env=env, capture_output=True, creationflags=NOWIN)


def npm_latest(pkg):
    code, out = run(f"npm view {pkg} version", 120)
    m = re.search(r"\d+\.\d+\.\d+", out)
    return m.group(0) if m else None


# --- one function per tool: returns (old, new, note) ---

def grok():
    exe = os.path.join(HOME, ".grok", "bin", "grok.exe")
    old = ver(f'"{exe}" --version')
    code, out = run(f'"{exe}" update --check', 120)
    m = re.search(r"->\s*(\d+\.\d+\.\d+)", out)
    if not m:
        return old, old, "up to date"
    if CHECK_ONLY:
        return old, m.group(1), "update waiting (check only)"
    prev = os.path.join(HOME, ".grok", "bin-prev")
    shutil.rmtree(prev, ignore_errors=True)
    shutil.copytree(os.path.join(HOME, ".grok", "bin"), prev)
    run(f'"{exe}" update', 900)
    new = ver(f'"{exe}" --version')
    code, out = run(f'"{exe}" -p "Reply with the single word OK." --max-turns 2 --no-memory', 300)
    if new and "OK" in out:
        return old, new, "updated, test answered"
    shutil.rmtree(os.path.join(HOME, ".grok", "bin"), ignore_errors=True)
    shutil.copytree(prev, os.path.join(HOME, ".grok", "bin"))
    raise RuntimeError(f"grok {new} failed its test ({out.strip()[-120:]}); put back {old}")


def codex():
    old = ver("codex --version")
    latest = npm_latest("@openai/codex")
    if not latest or latest == old:
        return old, old, "up to date"
    if CHECK_ONLY:
        return old, latest, "update waiting (check only)"
    run("scoop update", 600)
    code, out = run("scoop update codex", 900)
    new = ver("codex --version")
    if new and new != old:
        return old, new, "updated"
    if new == old:
        return old, old, "scoop has no newer build yet (or codex was busy): " + out.strip()[-100:]
    run(f"scoop reset codex@{old}", 300)
    raise RuntimeError(f"codex update broke --version; reset to {old}")


def gemini():
    old = ver("gemini --version")
    latest = npm_latest("@google/gemini-cli")
    if not latest or latest == old:
        return old, old, "up to date"
    if CHECK_ONLY:
        return old, latest, "update waiting (check only)"
    run("npm i -g @google/gemini-cli@latest", 900)
    new = ver("gemini --version")
    if new:
        return old, new, "updated"
    run(f"npm i -g @google/gemini-cli@{old}", 900)
    raise RuntimeError(f"gemini update broke --version; put back {old}")


def kimi():
    old = ver("kimi --version")
    if CHECK_ONLY:
        return old, old, "not checked (kimi has no check-only mode)"
    run("kimi upgrade", 900)
    new = ver("kimi --version")
    if new:
        return old, new, "updated" if new != old else "up to date"
    raise RuntimeError(f"kimi --version fails after upgrade (was {old}); reinstall by hand")


def record_only(cmd):
    def f():
        v = ver(cmd)
        return v, v, "updates itself; version recorded"
    return f


TOOLS = [("grok", grok), ("codex", codex), ("gemini", gemini), ("kimi", kimi),
         ("claude", record_only("claude --version")), ("ollama", record_only("ollama --version"))]


def main():
    sys.path.insert(0, HERE)
    try:
        from news_window import news_window_active
        if news_window_active() and not CHECK_ONLY:
            log(f"- {datetime.datetime.now():%Y-%m-%d %H:%M} | skipped: news window is on (2:38 AM until the show is published)")
            return
    except Exception:
        pass
    stamp = f"{datetime.datetime.now():%Y-%m-%d %H:%M}"
    for name, fn in TOOLS:
        try:
            old, new, note = fn()
            log(f"- {stamp} | {name} | {old} -> {new} | {note}")
        except Exception as e:
            log(f"- {stamp} | {name} | FAILED | {e}")
            if not CHECK_ONLY:
                buzz(f"{name}: {e}")


if __name__ == "__main__":
    main()
