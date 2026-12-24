"""where.py - find EVERY place something lives before calling a change done.

Jaron 12/23/2026 8:01 AM, after Claude switched the news to Sonnet 5.6 on the MSI and missed the cloud routine that
actually writes it: "if something ever needs to be looked for it Fr needs to be looked for."

Searches, in one run:
  1. every git repo (AI-Shared + each repo under C:/Users/lilli/Projects): tracked AND untracked files
  2. every Windows scheduled task on the MSI: its name, its command line, and the script file that command runs
  3. the cloud routines (claude.ai scheduled tasks) from the snapshot state/cloud-routines.json
     (refresh it: Claude Code runs RemoteTrigger action=list, then  python tools/where.py --save-routines <that output file>)

Live hits (code, prompts, configs, tasks, routines) are listed one by one. History (timeline, handoffs, logs, backups,
ledgers, and dated daily files like captures and episodes) is only counted, because old notes are supposed to keep saying what was true then.
It always ends with what it could NOT search, so nobody mistakes "not found" for "not there".

Usage:  python tools/where.py "sonnet-5-5"            (case-insensitive, plain text, not a regex)
        python tools/where.py "news" "3:45"           (several terms: a line matching ANY of them)
"""
import json, os, re, subprocess, sys
from datetime import datetime

AI = r"C:\Users\lilli\AI-Shared"
PROJECTS = r"C:\Users\lilli\Projects"
ROUTINES = os.path.join(AI, "state", "cloud-routines.json")
HISTORY = re.compile(r"\d{4}-\d{2}-\d{2}[^/]*$|(^|/)(state/timeline\.md|handoffs/|state/build-ledger/|research/vex-recaps/|state/.*\.log$)|\.log$|\.bak|-before-|/transcripts?/|watch-chat\.md$|bot-chat\.md$", re.I)
CAP = 40  # live lines shown per repo


def run(cmd, cwd=None):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
        return r.stdout
    except Exception as e:
        return ""


def repos():
    out = [AI]
    for name in sorted(os.listdir(PROJECTS)):
        p = os.path.join(PROJECTS, name)
        if os.path.isdir(os.path.join(p, ".git")):
            out.append(p)
    return out


def search_repos(terms):
    args = ["git", "grep", "-n", "-I", "-i", "-F", "--untracked"]
    for t in terms:
        args += ["-e", t]
    live_total = hist_total = 0
    for repo in repos():
        lines = [l for l in run(args, cwd=repo).splitlines() if l.strip()]
        if not lines:
            continue
        live = [l for l in lines if not HISTORY.search(l.split(":", 1)[0])]
        hist = len(lines) - len(live)
        live_total += len(live); hist_total += hist
        print(f"\n== {repo}  ({len(live)} live, {hist} in history)")
        for l in live[:CAP]:
            print("   " + l[:220])
        if len(live) > CAP:
            files = sorted({l.split(':', 1)[0] for l in live})
            print(f"   ... {len(live) - CAP} more live lines, in {len(files)} files: " + ", ".join(files[:25]))
    return live_total, hist_total, len(repos())


def search_tasks(terms):
    ps = ("Get-ScheduledTask | ForEach-Object { [pscustomobject]@{ n=$_.TaskName; p=$_.TaskPath; s=[string]$_.State; "
          "a=(($_.Actions | ForEach-Object { [string]$_.Execute + ' ' + [string]$_.Arguments }) -join ' ; ') } } | ConvertTo-Json -Compress")
    raw = run(["powershell", "-NoProfile", "-Command", ps])
    try:
        tasks = json.loads(raw) if raw.strip() else []
    except Exception:
        tasks = []
    if isinstance(tasks, dict):
        tasks = [tasks]
    tasks = [t for t in tasks if not (t.get("p") or "").startswith("\\Microsoft\\")]
    low = [t.lower() for t in terms]
    hits = 0
    print(f"\n== Windows scheduled tasks ({len(tasks)} checked, Microsoft's own left out)")
    for t in tasks:
        text = f"{t.get('n')} {t.get('a')}".lower()
        found = [x for x in low if x in text]
        script_hits = []
        for path in re.findall(r'[A-Za-z]:\\[^"\';]+?\.(?:py|ps1|mjs|js|cmd|bat)', t.get("a") or ""):
            try:
                with open(path, encoding="utf-8", errors="replace") as f:
                    for i, line in enumerate(f, 1):
                        if any(x in line.lower() for x in low):
                            script_hits.append(f"{os.path.basename(path)}:{i}: {line.strip()[:160]}")
            except OSError:
                pass
        if found or script_hits:
            hits += 1
            print(f"   TASK '{t.get('n')}' [{t.get('s')}]  runs: {(t.get('a') or '')[:160]}")
            for h in script_hits[:8]:
                print(f"      {h}")
    if not hits:
        print("   none")
    return hits, len(tasks)


def search_routines(terms):
    if not os.path.exists(ROUTINES):
        print("\n== Cloud routines: NO SNAPSHOT - not searched (see the top of this file to make one)")
        return 0, 0, None
    snap = json.load(open(ROUTINES, encoding="utf-8"))
    low = [t.lower() for t in terms]
    when = snap.get("saved_at")
    rs = snap.get("routines", [])
    print(f"\n== Cloud routines ({len(rs)} in the snapshot from {when})")
    hits = 0
    for r in rs:
        blob = json.dumps(r).lower()
        if any(x in blob for x in low):
            hits += 1
            print(f"   ROUTINE {r['id']}  '{r['name']}'  enabled={r['enabled']}  model={r['model']}  when={r['cron'] or r.get('run_once_at') or '-'}")
    if not hits:
        print("   none")
    return hits, len(rs), when


def save_routines(path):
    t = open(path, encoding="utf-8").read()
    d = json.loads(t[t.index("{"):])
    out = []
    for r in d.get("data", []):
        ds = r.get("derived_state") or {}
        out.append({"id": r.get("id"), "name": r.get("name"), "enabled": r.get("enabled"),
                    "cron": r.get("cron_expression"), "run_once_at": r.get("run_once_at"),
                    "model": ds.get("model"), "folders": ds.get("folders"), "prompt": ds.get("prompt")})
    json.dump({"saved_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "routines": out}, open(ROUTINES, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"saved {len(out)} routines ({sum(1 for r in out if r['enabled'])} enabled) to {ROUTINES}")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--save-routines":
        save_routines(sys.argv[2]); sys.exit(0)
    terms = [a for a in sys.argv[1:] if a.strip()]
    if not terms:
        print(__doc__); sys.exit(1)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(f"Looking for: {terms}")
    live, hist, nrepos = search_repos(terms)
    thits, ntasks = search_tasks(terms)
    rhits, nroutines, when = search_routines(terms)
    print(f"\nSEARCHED: {nrepos} repos ({live} live lines, {hist} history lines), {ntasks} scheduled tasks ({thits} match), "
          f"{nroutines} cloud routines from {when or 'no snapshot'} ({rhits} match).")
    print("NOT SEARCHED (check by hand if the change could live there): Grok Bot instructions inside the Grok app "
          "(copies in instructions/ may be stale), ChatGPT/Codex scheduled tasks, Supabase system_settings rows, "
          "files outside git repos, and anything changed in the cloud since the routines snapshot.")
