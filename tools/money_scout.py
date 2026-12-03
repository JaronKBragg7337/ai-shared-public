"""money_scout.py - the Money Desk's scout: one headless Grok run a day (12/2/2026, Claude Code).

Asks Grok (seat "grok" in tools/team_ask.py: web + X) for bounties, game jams, hackathons, contests and grant deadlines in
the next 21 days, each one opened on the organizer's own page: prize, deadline, who may enter (an LLC? an AI team?), AI rules
and how it pays. Since 12/2/2026 6:52 PM outside stores, jams and contests count as doors that point back to our site (P-0201).

Writes projects/money-desk/scout/<YYYY-MM-DD>.md. Mails claude (internal Supabase mailbox, from grok-build) ONLY when an
item that may fit is new compared with the earlier scout files (and CHECK.md, so the desk isn't told what it already has).
Silent otherwise. Read-only: nothing is entered, signed up for, posted or sent outside.
One try, a 30-minute limit, and never into the 2:30-8:00 AM news window. A failure goes to state/money-desk.log; no retry loop.
Task "HB Money Scout" runs it daily at 8:30 AM. By hand: python tools/money_scout.py
"""
import datetime
import glob
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_common import (ROOT, DESK, SCOUT_DIR, log, in_news_window, run_seat, mail_claude, scout_files,  # noqa: E402
                          scout_items, url_key, name_key, URL_RE)

WHO = "scout"
TIMEOUT = 30 * 60
WINDOW_DAYS = 21
KEEP_DAYS = 30      # earlier scout files compared against


def fmt_day(d):
    return "%s %d/%d/%d" % (d.strftime("%a"), d.month, d.day, d.year)


def fmt_time(t):
    return "%d:%02d %s" % ((t.hour % 12) or 12, t.minute, "AM" if t.hour < 12 else "PM")


def known(today):
    """What the desk already has: CHECK.md and doors/ links + names, and every item in the scout files of the last 30 days."""
    urls, names, labels = set(), set(), []
    for path in [os.path.join(DESK, "CHECK.md"), os.path.join(DESK, "PLAN.md")] + glob.glob(os.path.join(DESK, "doors", "*.md")):
        try:
            text = open(path, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        urls.update(url_key(u) for u in URL_RE.findall(text))
        if path.endswith("CHECK.md"):
            for m in re.finditer(r"^\| ([EF]\d+) \| \*\*(.+?)\*\*,? ?([^|]*)\|", text, re.M):
                names.add(name_key(m.group(2)))
                note = re.sub(r"\*\*|\((Grok|Fable|Kimi|Codex|MAP|DeepSeek|Dot)[^)]*\)", "", m.group(3)).strip(" ,")
                labels.append("%s (%s)" % (m.group(2).strip(), note[:50] or "in CHECK.md"))
    cutoff = (today - datetime.timedelta(days=KEEP_DAYS)).isoformat()
    for path in scout_files():
        if os.path.basename(path)[:10] < cutoff:
            continue
        for it in scout_items(open(path, encoding="utf-8", errors="replace").read()):
            urls.add(url_key(it["url"]))
            if name_key(it["name"]) not in names:
                names.add(name_key(it["name"]))
                labels.append("%s (%s)" % (it["name"], it["deadline"][:30] or "deadline not given"))
    return urls, names, labels


def is_known(it, urls, names):
    if url_key(it["url"]) in urls:
        return True
    n = name_key(it["name"])
    return bool(n) and any(n == k or (min(len(k), len(n)) >= 8 and (k in n or n in k)) for k in names)


def prompt(today, labels):
    end = today + datetime.timedelta(days=WINDOW_DAYS)
    known_txt = "\n".join("- " + l for l in labels[:60]) or "- (nothing yet)"
    return f"""You are the scout for the money desk of Heartbeat Observatory LLC, a single-member Indiana LLC (owner: Jaron,
in Fort Wayne). Its games, videos and 3D worlds on heartbeatobservatory.com are built by a team of AI agents with Jaron.
Today is {fmt_day(today)}, Eastern time.

Find NEW bounties, game jams, hackathons, contests and grant deadlines whose entry deadline falls between
{today.isoformat()} and {end.isoformat()} (the next {WINDOW_DAYS} days). Since 12/2/2026 Jaron has reopened outside stores, jams
and contests as doors that point back to our own site, so jams and contests on outside sites (itch.io, Devpost and others)
count.

For each one, open the organizer's OWN page (not a listing site, a news story or a post about it) and read:
- prize (the cash amount, or what it is if not cash)
- deadline (date, time and time zone)
- cost to enter, if any
- who may enter: individuals only, teams, can an LLC (a company) enter, can an entry built by AI agents with one human enter
- AI rules: allowed, allowed if disclosed, or banned
- how it pays: bank transfer, PayPal, check, gift card, crypto, or credits, and when, if the page says
Anything you did not see on the organizer's page, write NOT ESTABLISHED. Never guess.

Leave out betting, prediction markets, trading contests and anything that earns from someone else's loss; anything about
selling food, water or land; and anything already closed.
This is read-only: do not sign up, enter, post, message or buy anything.

The desk already knows these. Skip them unless the deadline moved or it closed; then say so under "Changes to known items":
{known_txt}

Answer in plain words, in exactly this shape:

## New items
| Name | Kind | Organizer's page | Prize | Deadline | Cost to enter | Who may enter (LLC? AI team?) | AI rules | How it pays | Fits us? |
|---|---|---|---|---|---|---|---|---|---|
One row per item. "Organizer's page" is the full https link you opened. Start the Deadline cell with the date as YYYY-MM-DD,
then the time and zone. "Fits us?" is YES, MAYBE or NO plus a few words: NO if an LLC or an AI-built entry can't take part,
or AI is banned. If you find nothing new, write "No new items." instead of the table.

## Changes to known items
- one line each, or "none"

## Left out
- one line each with the reason (closed, AI banned, betting, outside the {WINDOW_DAYS} days), or "none"
"""


def main():
    now = datetime.datetime.now()
    today = now.date()
    if in_news_window(now):
        log(WHO, "skipped: inside the 2:30-8:00 AM news window")
        return
    urls, names, labels = known(today)
    cutoff = (today - datetime.timedelta(days=KEEP_DAYS)).isoformat()
    earlier = [p for p in scout_files() if cutoff <= os.path.basename(p)[:10] <= today.isoformat()]
    t0 = time.time()
    ok, answer, problem = run_seat("grok", prompt(today, labels), TIMEOUT)
    mins = max(1, round((time.time() - t0) / 60))
    if not ok:
        log(WHO, "FAILED (grok, %d min): %s. No scout file today; not retried." % (mins, problem))
        return
    items = scout_items(answer)
    new = [it for it in items if not is_known(it, urls, names)]
    fit = sorted((it for it in new if not it["fits"].upper().lstrip("* ").startswith("NO")),
                 key=lambda it: it["date"] or "9999")
    end = today + datetime.timedelta(days=WINDOW_DAYS)
    since = os.path.basename(earlier[0])[:10] if earlier else None
    lines = ["# Money scout - %s" % fmt_day(today),
             "Grok (headless, seat \"grok\"), %s, took about %d min. Window: %d/%d to %d/%d/%d. Read-only: nothing was entered, "
             "signed up for or sent." % (fmt_time(now), mins, today.month, today.day, end.month, end.day, end.year),
             "Facts are as Grok read them on each organizer's page. The desk re-checks a page before anyone builds for it.",
             "Compared with: CHECK.md, PLAN.md, doors/ and %s. Items: %d. New: %d (%d may fit)."
             % ("the scout files since %s" % since if since else "no earlier scout file (first run)", len(items), len(new),
                len(fit)),
             "", "## New since the last scout"]
    if new:
        for it in sorted(new, key=lambda it: it["date"] or "9999"):
            lines.append("- %s %s - %s - fits: %s - %s" % (it["date"] or "date?", it["name"], it["prize"] or "prize not given",
                                                           it["fits"] or "not given", it["url"]))
    else:
        lines.append("- Nothing new.")
    lines += ["", "## Grok's report", "", answer.strip(), ""]
    os.makedirs(SCOUT_DIR, exist_ok=True)
    path = os.path.join(SCOUT_DIR, today.isoformat() + ".md")
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    os.replace(path + ".tmp", path)
    mailed = False
    if fit:
        body = ["The scout found %d new item%s that may fit (window %d/%d to %d/%d). As Grok read them on the organizers' "
                "pages; re-check before building:" % (len(fit), "" if len(fit) == 1 else "s", today.month, today.day,
                                                       end.month, end.day)]
        body += ["- %s %s | %s | fits: %s | %s" % (it["date"] or "date?", it["name"], it["prize"] or "prize?", it["fits"] or "?",
                                                  it["url"]) for it in fit[:10]]
        body.append("Full file: projects/money-desk/scout/%s.md. Nothing was entered or signed up for." % today.isoformat())
        soonest = fit[0]["date"] or "date not given"
        mailed = mail_claude("grok-build", "money: scout found %d new (soonest %s)" % (len(fit), soonest), "\n".join(body))
    log(WHO, "ok (grok, %d min): %d items, %d new, %d may fit; %s" % (
        mins, len(items), len(new), len(fit), "mailed claude" if mailed else ("mail FAILED" if fit else "silent")))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:      # never crash loudly from the scheduler
        log(WHO, "FAILED: %r" % e)
