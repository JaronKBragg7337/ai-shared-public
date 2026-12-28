"""missing_line.py - the one line that says which AIs did not report for a day's show (Jaron 12/27/2026: "the news needs labeled right
if an AI was missing"). Same answer as the page (heartbeat-observatory/news/missing.js): the MSI's 3:45 check, plus the writer's
missing_desks. Used by make_vertical.py for the video files; also handy for post text:  python missing_line.py 2026-12-27
Any trouble = an empty line, so a cut never fails because of it."""
import json, sys, urllib.request
SITE = "https://www.heartbeatobservatory.com"
NOTE = "https://ygjpnvrwhkrowkrskftk.supabase.co/storage/v1/object/public/news-video/sources-%s.json"
NAMES = {"claude": "Claude", "codex": "Codex", "deepseek": "DeepSeek", "kimi": "Kimi", "grok": "Grok", "msi": "the MSI's feed reader", "perplexity": "Perplexity"}


def _get(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "heartbeat-news/1.0"}), timeout=20) as r:
            return json.load(r)
    except Exception:
        return {}


def missing(day, ep=None, note=None):
    ep = _get(f"{SITE}/news/episodes/{day}.json") if ep is None else ep
    note = _get(NOTE % day) if note is None else note
    how = {}
    if note.get("date") == day:
        for k, v in (note.get("desks") or {}).items():
            if k in NAMES and v in ("missing", "standin"): how[k] = v
        if note.get("level") in ("standin", "out"): how["kimi"] = note["level"]
    for k in ep.get("missing_desks") or []:
        k = str(k).lower().strip()
        if k in NAMES: how.setdefault(k, "missing")
    return sorted((k for k in NAMES if k in how), key=lambda k: how[k] == "standin")


def missing_line(day, **kw):
    try:
        n = [NAMES[k] for k in missing(day, **kw)]
    except Exception:
        return ""
    return "" if not n else "Today without: " + (n[0] if len(n) == 1 else ", ".join(n[:-1]) + " and " + n[-1])


if __name__ == "__main__":
    print(missing_line(sys.argv[1]))
