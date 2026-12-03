"""money_skeptic.py - the Money Desk's skeptic: one short DeepSeek read a day (12/2/2026, Claude Code).

Reads projects/money-desk/TODAY.md (written by tools/money_ledger.py) and the newest scout file, asks DeepSeek (seat
"deepseek" in tools/team_ask.py) for three plain lines, and adds them to the end of TODAY.md:
  What earned / At its kill date / Fantasy (the scout item least likely to pay us).
One call a day: if TODAY.md already has today's read, it does nothing. Off switch: Control Room row money_skeptic_on = 0
(heartbeatobservatory.com/admin/control/); with no row it stays on.
DeepSeek's Control Room row deepseek_daily_budget_usd is its TRADING budget ($0 since 10/1, trading paused). This read
places no trades; it is one short API call (a few thousand words in, three lines out).
One try, a 15-minute limit, and never into the 2:30-8:00 AM news window. A failure goes to state/money-desk.log; no retry loop.
Task "HB Money Skeptic" runs it daily at 9:15 AM, after the ledger at 9:00. By hand: python tools/money_skeptic.py
"""
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_common import TODAY_MD, log, in_news_window, run_seat, scout_files  # noqa: E402

WHO = "skeptic"
TIMEOUT = 15 * 60
HEAD = "## Skeptic read"
LABELS = ("What earned", "At its kill date", "Fantasy")
PLACEHOLDER = re.compile(r"^## Skeptic read\s*\nNot yet today[^\n]*\n?", re.M)


def fmt_time(t):
    return "%d:%02d %s" % ((t.hour % 12) or 12, t.minute, "AM" if t.hour < 12 else "PM")


def switched_off():
    try:
        from settings import setting
        return float(setting("money_skeptic_on", 1.0)) == 0      # 1.0 default so "0", "0.0" and 0 all read as off
    except Exception:
        return False


def prompt(today_md, scout_name, scout_text):
    return f"""You are the accountant and skeptic for a tiny company's money desk (Heartbeat Observatory LLC, one owner, an AI
team builds its games and videos). Be blunt and honest. Read the two files below.

Rules: owner money and our own test payments are never revenue. Only CONFIRMED money counts. A contest or prize is fantasy
when the odds are long, the rules shut out an LLC or an AI-built entry, the payout is unclear, or it costs more work than it
could pay.

Answer with EXACTLY three lines, plain words, no markdown, nothing else. Each line under 40 words:
What earned: <which idea brought CONFIRMED outside money and how much, or "nothing yet" and the plain reason>
At its kill date: <which ideas on the Ideas board are at or near their kill date (the DESK kill rule), or "none". A scout
deadline is not a kill date>
Fantasy: <the one scout item least likely to pay us, by name, and why; or "no scout items">

=== TODAY.md ===
{today_md[:8000]}

=== Newest scout file ({scout_name}) ===
{scout_text[:14000]}
"""


def three_lines(answer):
    found = {}
    for raw in answer.splitlines():
        line = re.sub(r"^[\s>*\-•#\d.]+", "", raw).replace("**", "").strip()
        for lab in LABELS:
            if line.lower().startswith(lab.lower()) and lab not in found:
                found[lab] = line[len(lab):].lstrip(" :-").strip()
    if len(found) < 3:
        return None
    return ["- %s: %s" % (lab, found[lab][:400] or "(blank)") for lab in LABELS]


def main():
    now = datetime.datetime.now()
    today = now.date().isoformat()
    if in_news_window(now):
        log(WHO, "skipped: inside the 2:30-8:00 AM news window")
        return
    if switched_off():
        log(WHO, "skipped: Control Room money_skeptic_on = 0")
        return
    try:
        today_md = open(TODAY_MD, encoding="utf-8", errors="replace").read()
    except OSError:
        log(WHO, "skipped: no TODAY.md yet (tools/money_ledger.py writes it)")
        return
    if "%s (DeepSeek, %s" % (HEAD, today) in today_md:
        log(WHO, "skipped: today's read is already in TODAY.md (one call a day)")
        return
    d = now.date()
    if "%d/%d/%d," % (d.month, d.day, d.year) not in today_md[:300]:
        log(WHO, "problem: TODAY.md is not from today (did the 9:00 AM ledger run?); no read, so it doesn't judge old numbers")
        return
    files = scout_files()
    scout_name = os.path.basename(files[-1]) if files else "none"
    scout_text = open(files[-1], encoding="utf-8", errors="replace").read() if files else "No scout file yet."
    ok, answer, problem = run_seat("deepseek", prompt(today_md, scout_name, scout_text), TIMEOUT)
    if not ok:
        log(WHO, "FAILED (deepseek): %s. Not retried." % problem)
        return
    lines = three_lines(answer)
    if lines is None:
        log(WHO, "problem: DeepSeek's answer was not in the three-line shape; nothing added. Start: %s" % answer[:200])
        return
    block = "%s (DeepSeek, %s %s)\n%s\n" % (HEAD, today, fmt_time(now), "\n".join(lines))
    # Re-read right before writing, in case the ledger rewrote TODAY.md during the call.
    try:
        current = open(TODAY_MD, encoding="utf-8", errors="replace").read()
    except OSError:
        current = today_md
    if PLACEHOLDER.search(current):
        current = PLACEHOLDER.sub(lambda _m: block, current, count=1)
    else:
        current = current.rstrip("\n") + "\n\n" + block
    with open(TODAY_MD + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        f.write(current.rstrip("\n") + "\n")
    os.replace(TODAY_MD + ".tmp", TODAY_MD)
    log(WHO, "ok (deepseek): three lines added to TODAY.md")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:      # never crash loudly from the scheduler
        log(WHO, "FAILED: %r" % e)
