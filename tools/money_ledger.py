"""money_ledger.py - the Money Desk's plain counter (12/2/2026, Claude Code). No AI, no network, no cost.

Reads state/money-ledger.md (format and kill rule: projects/money-desk/DESK.md), rebuilds the Totals block, counts days live
per idea, flags anything at its kill date, and writes projects/money-desk/TODAY.md (short, made for a phone).

What counts as money in:
- Only REVENUE rows marked CONFIRMED, minus CONFIRMED REFUND rows.
- Owner money (OWNER-IN), loans, payouts, notes and our own TEST payments are never counted as revenue.
What it changes in the ledger: the "Rebuilt" line, the Totals block, and the counted cells of the Idea board (Days live,
Net so far, Kill date). The Events table is append-only, so the script never touches a row there. A hand-written line in
Totals that the script doesn't own (like "Bluevine, last seen") is kept as it is. A Kill date cell holding your own words
(not a plain date) is kept as it is too.

It never crashes on an empty or odd ledger: rows it can't read are listed in TODAY.md and left alone.
Task "HB Money Ledger" runs it daily at 9:00 AM (out of the 2:30-8:00 AM news window). By hand: python tools/money_ledger.py
"""
import datetime
import os
import re
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_common import (ROOT, TODAY_MD, LOG, log, say, in_news_window, scout_files,  # noqa: E402
                          scout_items)

LEDGER = os.path.join(ROOT, "state", "money-ledger.md")
WHO = "ledger"
SET_ASIDE = 0.19          # rough tax set-aside (CHECK L1; not tax advice)
KINDS = {"REVENUE", "OWNER-IN", "LOAN", "COST", "REFUND", "PAYOUT", "TEST", "NOTE"}
LIVE_STAGES = {"LIVE", "EARNED", "REPEATING"}
OWNED = ("outside revenue, all time", "first outside dollar", "this month (", "tax set-aside",
         "rows the counter could not read")
SKEPTIC_HEAD = "## Skeptic read"


# ---- STRIPE GOES HERE (not live yet, 12/2/2026) ------------------------------------------------------------------------
# When Stripe is live, Codex's webhook writes each payment into a Supabase table (DESK.md "Not yet built"). Read that table
# here, read-only. Turn each payment the ledger doesn't have yet into an Events row: REVENUE (a tip or sale), REFUND,
# PAYOUT (Stripe to Bluevine) or TEST (our own test payment). Mark it CONFIRMED, with Proof like "Stripe, 12/9, $5.00".
# Never write a payment ID, card number or account number. Then append the rows at the end of the Events table before
# the totals are counted. Until then this returns nothing, and the script never calls Stripe or the network.
def stripe_payments():
    return []
# ------------------------------------------------------------------------------------------------------------------------


def fmt_day(d):
    return "%s %d/%d/%d" % (d.strftime("%a"), d.month, d.day, d.year)


def fmt_time(t):
    return "%d:%02d %s" % ((t.hour % 12) or 12, t.minute, "AM" if t.hour < 12 else "PM")


def usd(x):
    return ("-$%.2f" % -x) if x < 0 else ("$%.2f" % x)


def money(cell):
    """(value, odd): value is a float or None for a blank/dash; odd is True when the cell can't be read as money."""
    s = (cell or "").strip().replace("$", "").replace(",", "").replace(" ", "")
    if s.lower() in ("", "-", "--", "n/a", "na", "none"):
        return None, False
    neg = s.startswith("(") and s.endswith(")")
    try:
        v = float(s.strip("()"))
    except ValueError:
        return None, True
    return (-v if neg else v), False


def day(cell, today):
    s = (cell or "").strip()
    try:
        m = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
        if m:
            return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        m = re.search(r"\b(\d{1,2})/(\d{1,2})(?:/(\d{2,4}))?\b", s)
        if m:
            y = int(m.group(3)) if m.group(3) else today.year
            return datetime.date(y + 2000 if y < 100 else y, int(m.group(1)), int(m.group(2)))
    except ValueError:
        return None
    return None


def split_cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def sections(lines):
    """{name: (first line index after the heading, end index)} for every '## ' heading."""
    heads = [(i, l[3:].strip().lower()) for i, l in enumerate(lines) if l.startswith("## ")]
    out = {}
    for n, (i, name) in enumerate(heads):
        end = heads[n + 1][0] if n + 1 < len(heads) else len(lines)
        out.setdefault(name, (i + 1, end))
    return out


def table(lines, start, end):
    """(header, [(line index, cells)]) for the first table in lines[start:end]."""
    header, rows = None, []
    for i in range(start, end):
        line = lines[i].strip()
        if not line.startswith("|"):
            if header is not None and rows:
                break
            continue
        cells = split_cells(line)
        if header is None:
            header = [re.sub(r"\s+", " ", c).lower() for c in cells]
        elif all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        else:
            rows.append((i, cells))
    return header or [], rows


def col(header, *starts):
    for s in starts:
        for i, h in enumerate(header):
            if h.startswith(s):
                return i
    return None


def cell(cells, i):
    return cells[i] if i is not None and i < len(cells) else ""


def read_events(lines, secs, today, odd):
    if "events" not in secs:
        odd.append("no Events section")
        return []
    header, rows = table(lines, *secs["events"])
    c = {k: col(header, k) for k in ("date", "kind", "idea", "from", "gross", "fees", "net", "status", "proof")}
    events = []
    for i, cells in rows:
        kind = cell(cells, c["kind"]).upper().strip("* ")
        status = cell(cells, c["status"]).upper().strip("* ")
        d = day(cell(cells, c["date"]), today)
        vals, bad = {}, []
        for k in ("gross", "fees", "net"):
            vals[k], o = money(cell(cells, c[k]))
            if o:
                bad.append(k)
        why = []
        if kind not in KINDS:
            why.append("kind '%s' is not one of DESK.md's kinds" % (kind or "blank"))
        if d is None:
            why.append("date can't be read")
        if bad:
            why.append("%s can't be read as money" % "/".join(bad))
        if not status.startswith(("CONFIRMED", "NOT ESTABLISHED")):
            why.append("status is neither CONFIRMED nor NOT ESTABLISHED")
        if why:
            odd.append("line %d: %s (not counted)" % (i + 1, "; ".join(why)))
            if kind not in KINDS or bad:
                continue
        g, f, n = vals["gross"], vals["fees"], vals["net"]
        if kind == "REVENUE":
            if n is None and g is not None:
                n = g - (f or 0)
            if g is None and n is not None:
                g = n + (f or 0)
        size = abs(g) if g is not None else (abs(n) if n is not None else 0.0)
        events.append({"line": i + 1, "date": d, "kind": kind, "idea": cell(cells, c["idea"]).strip(),
                       "door": cell(cells, c["from"]), "gross": g or 0.0, "net": n or 0.0, "size": size,
                       "status": status, "confirmed": status.startswith("CONFIRMED") and not why,
                       "proof": cell(cells, c["proof"])})
    return events


def count(events, today):
    t = {"rev_gross": 0.0, "rev_net": 0.0, "refunds": 0.0, "m_rev": 0.0, "m_cost": 0.0, "m_owner": 0.0, "first": None,
         "waiting": [], "by_idea": {}}
    for e in events:
        k, ok = e["kind"], e["confirmed"]
        this_month = e["date"] is not None and (e["date"].year, e["date"].month) == (today.year, today.month)
        if not ok:
            if e["status"].startswith("NOT ESTABLISHED") and k in ("REVENUE", "COST", "REFUND", "OWNER-IN"):
                t["waiting"].append(e)
            continue
        idea = e["idea"].lower()
        if k == "REVENUE":
            t["rev_gross"] += e["gross"]
            t["rev_net"] += e["net"]
            t["by_idea"][idea] = t["by_idea"].get(idea, 0.0) + e["net"]
            if this_month:
                t["m_rev"] += e["gross"]
            if e["net"] > 0 and e["date"] and (t["first"] is None or e["date"] < t["first"]["date"]):
                t["first"] = e
        elif k == "REFUND":
            t["refunds"] += e["size"]
            t["by_idea"][idea] = t["by_idea"].get(idea, 0.0) - e["size"]
            if this_month:
                t["m_rev"] -= e["size"]
        elif k == "COST" and this_month:
            t["m_cost"] += e["size"]
        elif k == "OWNER-IN" and this_month:
            t["m_owner"] += e["size"]
        # LOAN, PAYOUT, TEST and NOTE rows are never money in: counted nowhere.
    t["outside"] = t["rev_gross"] - t["refunds"]
    t["net_rev"] = t["rev_net"] - t["refunds"]
    t["set_aside"] = round(SET_ASIDE * max(0.0, t["net_rev"]), 2)
    return t


def totals_lines(t, today, odd_n):
    first = t["first"]
    out = ["- Outside revenue, all time: %s (CONFIRMED %d/%d/%d)" % (usd(t["outside"]), today.month, today.day, today.year),
           "- First outside dollar: " + ("%s, %s via %s (%s)" % (first["date"].isoformat(), usd(first["net"]),
                                                                 first["idea"] or "-", first["door"] or "-")
                                         if first else "not yet"),
           "- This month (%s) revenue: %s | costs: %s | owner money in: %s"
           % (today.strftime("%b %Y"), usd(t["m_rev"]), usd(t["m_cost"]), usd(t["m_owner"])),
           "- Tax set-aside, rough 19%% of net revenue (CHECK L1; not tax advice): %s" % usd(t["set_aside"])]
    if odd_n:
        out.append("- Rows the counter could not read: %d (listed in projects/money-desk/TODAY.md; fix with a new row)" % odd_n)
    return out


GENERATED_KILL = re.compile(r"^(-|\d{4}-\d{2}-\d{2}( \(.*\))?|no clock \(contest\)|exempt \(jaron's test\)|not live yet)?$",
                            re.I)


def clock_kind(idea_id, text):
    low = text.lower()
    if re.search(r"jaron'?s? test", low):
        return "exempt"
    for k in ("offer", "outreach", "contest", "grant"):
        if "(%s)" % k in low:
            return k
    i = idea_id.upper()
    if i.startswith("E"):
        return "contest"
    if i.startswith("F"):
        return "grant"
    if re.match(r"C1(?![0-9])", i):
        return "outreach"
    return "offer"


def board(lines, secs, t, today):
    """Update the counted cells of the Idea board in place. Returns one plain status line per idea."""
    if "idea board" not in secs:
        return [], ["no Idea board section"]
    header, rows = table(lines, *secs["idea board"])
    c = {k: col(header, k) for k in ("id", "idea", "owner", "stage", "live", "days", "views", "net", "sessions", "kill",
                                     "next")}
    notes, odd = [], []
    for i, cells in rows:
        while len(cells) < len(header):
            cells.append("")
        iid = cell(cells, c["id"]).strip("* ")
        if not iid:
            continue
        text = " ".join([cell(cells, c["idea"]), cell(cells, c["owner"]), cell(cells, c["next"])])
        name = cell(cells, c["idea"]) or iid
        stage = cell(cells, c["stage"]).upper().strip("* ")
        live = day(cell(cells, c["live"]), today)
        net = round(t["by_idea"].get(iid.lower(), 0.0), 2)
        views_m = re.search(r"\d[\d,]*", cell(cells, c["views"]))
        views = int(views_m.group(0).replace(",", "")) if views_m else None
        sess_m = re.search(r"\d+", cell(cells, c["sessions"]))
        sessions = int(sess_m.group(0)) if sess_m else 0
        kind = clock_kind(iid, text)
        old_kill = cell(cells, c["kill"])
        manual = bool(old_kill) and not GENERATED_KILL.match(old_kill.strip())
        if c["net"] is not None:
            cells[c["net"]] = usd(net)
        if stage == "PARKED":
            notes.append("%s %s: parked." % (iid, name))
            lines[i] = "| " + " | ".join(cells) + " |"
            continue
        if stage not in LIVE_STAGES or live is None:
            if stage in LIVE_STAGES:
                odd.append("idea %s is %s but has no Live since date" % (iid, stage))
            if c["days"] is not None:
                cells[c["days"]] = "-"
            if c["kill"] is not None and not manual:
                cells[c["kill"]] = {"contest": "no clock (contest)", "exempt": "exempt (jaron's test)"}.get(kind, "not live yet")
            notes.append("%s %s: %s." % (iid, name, (stage or "no stage").lower()))
            lines[i] = "| " + " | ".join(cells) + " |"
            continue
        days = (today - live).days
        if c["days"] is not None:
            cells[c["days"]] = str(days)
        kill, kill_txt, action = None, "", ""
        if kind == "offer":
            kill = live + datetime.timedelta(days=30)
            action = "park it (kill rule)"
            if views is not None and views < 100 and today >= kill:
                kill = live + datetime.timedelta(days=60)
                kill_txt = " (+30, under 100 views)"
                action = "park it (it already had its one extra 30 days)"
            elif views is None:
                action = "check its views first: under ~100 gets one more placement and 30 days, once; otherwise park it"
        elif kind == "outreach":
            kill, kill_txt, action = live + datetime.timedelta(days=21), " (21 days after send)", "stop this batch"
        elif kind == "grant":
            kill, kill_txt = live + datetime.timedelta(days=60), " (60 days after submit)"
            action = "one follow-up with Jaron's yes, then park it"
        if manual:
            kill = day(old_kill, today)
        elif c["kill"] is not None:
            cells[c["kill"]] = (kill.isoformat() + kill_txt) if kill else (
                "no clock (contest)" if kind == "contest" else "exempt (jaron's test)" if kind == "exempt" else "-")
        line = "%s %s: %s, %d days live, %s CONFIRMED" % (iid, name, stage.lower(), days, usd(net))
        if net > 0:
            line += "."
        elif kill and today >= kill:
            line += ". **AT KILL DATE** (%s): %s." % (kill.isoformat(), action)
        elif kill and (kill - today).days <= 7:
            line += ". Kill date in %d days (%s)." % ((kill - today).days, kill.isoformat())
        elif kill:
            line += ". Kill date %s." % kill.isoformat()
        elif manual:
            line += ". Kill date set by hand: %s." % old_kill
        else:
            line += ". No kill clock (%s)." % ("contest" if kind == "contest" else "Jaron's test")
        if sessions > 5 and net <= 0 and kind != "exempt":
            line += " Over 5 work sessions at $0: the skeptic reads it early."
        notes.append(line)
        lines[i] = "| " + " | ".join(cells) + " |"
    return notes, odd


def rewrite_ledger(lines, secs, t, today, now, odd_n):
    if "totals" not in secs:
        return False
    start, end = secs["totals"]
    kept = [l for l in lines[start:end] if l.strip() and not l.strip().lstrip("- ").lower().startswith(OWNED)]
    new_totals = totals_lines(t, today, odd_n) + kept + [""]
    lines[start:end] = new_totals
    stamp = "Rebuilt %s %s by tools/money_ledger.py (no AI). Rules: projects/money-desk/DESK.md." % (today.isoformat(),
                                                                                                  fmt_time(now))
    for i, l in enumerate(lines[:6]):
        if l.startswith("Rebuilt "):
            lines[i] = stamp
            break
    else:
        lines.insert(1, stamp)
    tmp = LEDGER + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines).rstrip("\n") + "\n")
    os.replace(tmp, LEDGER)
    return True


def scout_part(today):
    files = scout_files()
    if not files:
        return ["- No scout file yet (tools/money_scout.py runs at 8:30 AM)."]
    path = files[-1]
    name = os.path.basename(path)[:-3]
    text = open(path, encoding="utf-8", errors="replace").read()
    items = scout_items(text)
    m = re.search(r"Items: (\d+)\. New: (\d+)", text)
    head = "- Newest: scout/%s.md%s, %s items%s." % (name, "" if name == today.isoformat() else " (not today's)",
                                                   m.group(1) if m else len(items), ", %s new" % m.group(2) if m else "")
    soon = sorted((it for it in items if it["date"] and it["date"] >= today.isoformat()
                   and not it["fits"].upper().startswith("NO")), key=lambda it: it["date"])[:4]
    out = [head]
    if soon:
        out.append("- Soonest that may fit us:")
        for it in soon:
            d = day(it["date"], today)
            out.append("  - %d/%d %s - %s - %s" % (d.month, d.day, it["name"], it["prize"] or "prize not given", it["url"]))
    return out


def problems_today(today):
    try:
        rows = [l.strip() for l in open(LOG, encoding="utf-8", errors="replace")
                if l.startswith(today.isoformat()) and re.search(r"FAILED|timed out|problem|could not|news window|money_skeptic_on", l, re.I)]
    except OSError:
        return []
    return ["- " + r[11:] for r in rows[-3:]]


def old_skeptic(today):
    """Keep today's skeptic read if TODAY.md already has one (the ledger can be re-run by hand during the day)."""
    try:
        text = open(TODAY_MD, encoding="utf-8", errors="replace").read()
    except OSError:
        return None
    i = text.find("%s (DeepSeek, %s" % (SKEPTIC_HEAD, today.isoformat()))
    return text[i:].strip() if i >= 0 else None


def write_today(now, t, notes, odd, events, ledger_ok, ledger_msg="", seen=()):
    today = now.date()
    out = ["# Money desk - today", "%s, %s. Written by tools/money_ledger.py (plain counter, no AI)." % (fmt_day(today),
                                                                                                   fmt_time(now)),
           "Ledger: state/money-ledger.md. Rules: projects/money-desk/DESK.md.", ""]
    out.append("## Money")
    if t is None:
        out.append("- " + (ledger_msg or "The ledger couldn't be read today."))
    else:
        first = t["first"]
        out.append("- Outside money, all time: **%s** (CONFIRMED). First outside dollar: %s."
                   % (usd(t["outside"]), "%s, %s" % (first["date"].isoformat(), usd(first["net"])) if first else "not yet"))
        out.append("- %s: revenue %s, costs %s, owner money in %s (owner money is never revenue)."
                   % (today.strftime("%B"), usd(t["m_rev"]), usd(t["m_cost"]), usd(t["m_owner"])))
        out.append("- Tax set-aside (rough 19%%, not tax advice): %s." % usd(t["set_aside"]))
        for l in seen:                   # hand-kept "last seen" lines from the ledger's Totals (Bluevine and the like)
            out.append("- " + l.strip().lstrip("- ").split(" (")[0] + " (kept by hand in the ledger).")
        if t["waiting"]:
            n = len(t["waiting"])
            out.append("- Reported but not seen yet (NOT ESTABLISHED, not counted): %d row%s, %s."
                       % (n, "" if n == 1 else "s", usd(sum(e["size"] for e in t["waiting"]))))
        out.append("- Stripe: not live yet, so nothing was read from it.")
        if not ledger_ok:
            out.append("- " + (ledger_msg or "The ledger has no Totals section, so it was left as it was."))
    out += ["", "## Ideas"]
    out += ["- " + n for n in notes] if notes else [
        "- No ideas on the board yet." if t is not None else "- Not read today (see Money above)."]
    checks = [e for e in events if e["kind"] == "NOTE" and e["date"] and (today - e["date"]).days <= 14]
    if checks:
        out += ["", "## Recent checks (no money moved)"]
        out += ["- %d/%d %s: %s" % (e["date"].month, e["date"].day, e["door"], e["proof"]) for e in checks[-4:]]
    out += ["", "## Scout"] + scout_part(today)
    probs = problems_today(today)
    if odd or probs:
        out += ["", "## Desk problems"]
        out += ["- Ledger: " + o for o in odd[:5]]
        out += probs
    out.append("")
    out.append(old_skeptic(today) or "%s\nNot yet today (tools/money_skeptic.py adds three lines at 9:15 AM)." % SKEPTIC_HEAD)
    tmp = TODAY_MD + ".tmp"
    os.makedirs(os.path.dirname(TODAY_MD), exist_ok=True)
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out).rstrip("\n") + "\n")
    os.replace(tmp, TODAY_MD)


def build(now):
    today = now.date()
    if not os.path.exists(LEDGER):
        write_today(now, None, [], [], [], False, "No ledger file at state/money-ledger.md. Claude makes it from DESK.md.")
        log(WHO, "problem: no ledger file; wrote TODAY.md only")
        return
    lines = open(LEDGER, encoding="utf-8-sig", errors="replace").read().splitlines()
    secs = sections(lines)
    if "events" not in secs:             # nothing to count: say so instead of showing $0.00 as CONFIRMED
        write_today(now, None, [], ["no Events section"], [], False,
                    "The ledger has no Events table, so nothing could be counted today. The ledger was left as it was.")
        log(WHO, "problem: ledger has no Events section; nothing counted, ledger not rewritten")
        return
    odd = []
    events = read_events(lines, secs, today, odd)
    events += stripe_payments()          # always [] until Stripe is live (see the marked spot above)
    t = count(events, today)
    notes, board_odd = board(lines, secs, t, today)
    odd += board_odd
    secs = sections(lines)               # board() edits lines in place; same length, but stay safe
    seen = []
    if "totals" in secs:
        seen = [l for l in lines[secs["totals"][0]:secs["totals"][1]] if "last seen" in l.lower()]
    ok = rewrite_ledger(lines, secs, t, today, now, len(odd))
    write_today(now, t, notes, odd, events, ok, seen=seen)
    log(WHO, "ok: outside revenue %s, %d events, %d ideas, %d odd rows%s"
        % (usd(t["outside"]), len(events), len(notes), len(odd), "" if ok else ", ledger NOT rewritten (no Totals)"))


def main():
    now = datetime.datetime.now()
    if in_news_window(now):
        log(WHO, "skipped: inside the 2:30-8:00 AM news window")
        return
    try:
        build(now)
    except Exception:
        err = traceback.format_exc().strip().splitlines()
        log(WHO, "FAILED: %s" % (err[-1] if err else "unknown"))
        try:
            write_today(now, None, [], [], [], False, "The counter hit a problem today (%s). The ledger was left as it was."
                        % (err[-1][:200] if err else "unknown"))
        except Exception:
            pass


if __name__ == "__main__":
    main()
