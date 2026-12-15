"""codex_guard.py - keep room in the OpenAI week for the daily news (12/14/2026, Claude Code).

Why: ChatGPT Pro has no 5-hour window, so nothing stops one long Codex job from using the whole week and leaving the 3 AM news
capture (Watch Codex Writer) with nothing. Jaron 12/14: "codex can keep going till it's out of usage and me not have codex for the
news everyday too... so any job has to be watched just in case."

The cap is the Control Room setting codex_week_cap_pct (default 85). Non-news Codex jobs check it before starting and while running.

    python tools/codex_guard.py check            exit 0 = under the cap, 1 = at/over the cap, 2 = meter unreadable (treated as go)
    python tools/codex_guard.py status           one plain line
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))


def cap():
    try:
        from settings import setting
        return float(setting("codex_week_cap_pct", 85))
    except Exception:
        return 85.0


def week_used():
    try:
        from route import meter_snapshot  # noqa: F401  (newer route.py)
    except Exception:
        pass
    try:
        out = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "route.py"), "x"], capture_output=True, text=True,
                             timeout=60, cwd=ROOT, env={**os.environ, "PYTHONIOENCODING": "utf-8"}).stdout
        for line in out.splitlines():
            line = line.strip()
            if line.startswith("codex:"):
                d = json.loads(line.split(":", 1)[1])
                v = d.get("used_pct_week")
                return None if v is None else float(v)
    except Exception:
        return None
    return None


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "status"
    used, c = week_used(), cap()
    if used is None:
        print(f"codex week: meter unreadable; cap {c:.0f}% (treated as go)")
        sys.exit(2 if mode == "check" else 0)
    ok = used < c
    print(f"codex week: {used:.0f}% used, cap {c:.0f}% for non-news jobs -> {'GO' if ok else 'HOLD (news reserve)'}")
    if mode == "check":
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
