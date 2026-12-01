#!/usr/bin/env python3
"""mechanisms.py - the team's mechanism library for Jaron's Layer-Cancel-Merge method (built Mon 11/30/2026).

A TOOL for the AI team's reasoning. It is NOT training data for any model.
The records live in research/jaron-method/mechanisms.jsonl (one JSON object per line).
research/jaron-method/MECHANISMS.md is a readable table made from it (rewritten after every add).

  python tools/mechanisms.py list [--layer L] [--status S]
  python tools/mechanisms.py show <id>                  M-0001, or an old seed id like JM-02
  python tools/mechanisms.py search <words> [--n 10]    ranks by word overlap with name, phenomenon,
                                                        capability, useful_elsewhere and flaw
  python tools/mechanisms.py flaws                      a flaw or waste in one place that is useful elsewhere
  python tools/mechanisms.py brief <words> [--n 8] [--no-method] [--exclude M-0025,JM-01]
                                                        METHOD.md's procedure + the top matches, ready to paste
                                                        (--exclude also works on search: keep a test's answer out)
  python tools/mechanisms.py add --json '<record>' [--by <seat>]
  python tools/mechanisms.py add --file rec.json        (--file - reads stdin; a JSON list adds many at once)
  python tools/mechanisms.py render                     rewrite MECHANISMS.md from the .jsonl

Every command takes --lib <path.jsonl> to work on a copy (tests). Standard library only.
On PowerShell, quoting JSON on the command line is fragile: write the record to a file and use --file.
"""
import argparse
import datetime
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
METHOD_DIR = os.path.join(ROOT, "research", "jaron-method")
DEFAULT_LIB = os.path.join(METHOD_DIR, "mechanisms.jsonl")
METHOD_MD = os.path.join(METHOD_DIR, "METHOD.md")

REQUIRED = ["name", "phenomenon", "origin_system", "origin_problem_or_role", "transferable_capability", "layer",
            "useful_elsewhere", "constraints", "sources", "status"]
TEXT_FIELDS = ["name", "phenomenon", "origin_system", "origin_problem_or_role", "transferable_capability",
               "useful_elsewhere", "constraints", "flaw_or_waste_here"]
KEY_ORDER = ["id", "seed_id", "name", "status", "layer", "phenomenon", "origin_system", "origin_problem_or_role",
             "transferable_capability", "useful_elsewhere", "constraints", "flaw_or_waste_here", "waste_to_input",
             "links_to", "sources", "added", "added_by"]
LAYERS = ["principle", "mechanism", "implementation", "environment", "time"]  # METHOD.md Step 3 (time added in v2, 11/30/2026)
STATUSES = ["CONFIRMED", "NOT ESTABLISHED", "JARON IDEA"]
TAGS_LINE = ("Tags: CONFIRMED = an AI saw a source (linked). NOT ESTABLISHED = no source seen, or the source doesn't "
             "settle it (unknown, not impossible). JARON IDEA = his idea or observation; outside facts inside it carry "
             "their own tag in 'Limits'.")
ID_RE = re.compile(r"^M-(\d{4,})$")
RECORD_REF_RE = re.compile(r"^(JM|M)-\d+$")  # looks like a record id (P-xxxx are ledger refs, not records)

# Search fields and their weights (a hit in the name counts most).
SEARCH_FIELDS = [("name", 3.0), ("transferable_capability", 2.0), ("phenomenon", 1.5),
                 ("useful_elsewhere", 1.0), ("flaw_or_waste_here", 1.0)]
STOP = set("""a an and are as at be been but by can could did do does doing for from had has have how i if in into is it
its it's just like may me might more most my no not of on one only or other our out over same so some such than that
the their them then there these they this those to too up us very was we were what when where which while who why will
with would you your yours also any each every get got make made new use used using about after before between both
here once own still way ways thing things being because should must shall upon via per across""".split())
# For records without an explicit waste_to_input field: words that suggest a waste or flaw becomes an input.
WASTE_WORDS = ["waste", "unwanted", "by-product", "byproduct", "side effect", "parasit", "offcut", "leftover",
               "discard", "rejected"]
# Refuse anything that looks like a secret value (AGENTS.md: names only, never values).
SECRET_PATTERNS = [
    re.compile(r"\b[A-Za-z0-9_]*(?:api|secret|token|password|passwd|private)[A-Za-z0-9_]*\s*=\s*['\"]?[^\s'\"&]{12,}", re.I),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
]


def today():
    return datetime.date.today().isoformat()


# ---------- storage ----------

def md_path(lib):
    return os.path.join(os.path.dirname(os.path.abspath(lib)), "MECHANISMS.md")


def load(lib):
    recs = []
    if not os.path.exists(lib):
        return recs
    with open(lib, encoding="utf-8-sig") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                recs.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise SystemExit("%s line %d is not valid JSON: %s" % (lib, n, e))
    return recs


def ordered(rec):
    out = {k: rec[k] for k in KEY_ORDER if k in rec}
    out.update({k: v for k, v in rec.items() if k not in out})
    return out


def norm_name(s):
    return " ".join(re.findall(r"[a-z0-9]+", (s or "").lower()))


def find(recs, rid):
    rid = rid.strip().upper()
    for r in recs:
        if r.get("id", "").upper() == rid or (r.get("seed_id") or "").upper() == rid:
            return r
    return None


def next_number(recs):
    nums = [int(m.group(1)) for m in (ID_RE.match(r.get("id", "")) for r in recs) if m]
    return (max(nums) if nums else 0) + 1


# ---------- validation ----------

def validate(rec, allow_new_layer=False):
    errs, warns = [], []
    for k in REQUIRED:
        v = rec.get(k)
        if v is None or (isinstance(v, str) and not v.strip()) or (isinstance(v, list) and not v):
            errs.append("missing or empty required field: " + k)
    for k in TEXT_FIELDS:
        if k in rec and not isinstance(rec[k], str):
            errs.append("%s must be text" % k)
    for k in ("sources", "links_to"):
        if k in rec and (not isinstance(rec[k], list) or not all(isinstance(x, str) for x in rec[k])):
            errs.append("%s must be a list of text" % k)
    if "waste_to_input" in rec and rec["waste_to_input"] is not None and not isinstance(rec["waste_to_input"], bool):
        errs.append("waste_to_input must be true or false")
    layer = rec.get("layer")
    if isinstance(layer, str) and layer.strip():
        rec["layer"] = layer.strip().lower()
        if rec["layer"] not in LAYERS:
            msg = "layer '%s' is not one of %s" % (rec["layer"], ", ".join(LAYERS))
            if allow_new_layer:
                warns.append(msg + " (kept: --allow-new-layer)")
            else:
                errs.append(msg + " (METHOD.md Step 3 allows more layers: pass --allow-new-layer)")
    status = rec.get("status")
    if isinstance(status, str) and status.strip():
        rec["status"] = status.strip().upper()
        if rec["status"] not in STATUSES:
            errs.append("status '%s' is not one of %s" % (status, ", ".join(STATUSES)))
        elif rec["status"] == "CONFIRMED" and isinstance(rec.get("sources"), list) and \
                not any(s.strip().lower().startswith(("http://", "https://")) for s in rec["sources"]):
            errs.append("status CONFIRMED needs at least one outside source link (http...) that an AI saw")
    if isinstance(rec.get("name"), str) and len(rec["name"]) > 200:
        errs.append("name is over 200 characters; keep it short")
    for k, v in rec.items():
        vals = v if isinstance(v, list) else [v]
        for x in vals:
            if isinstance(x, str) and any(p.search(x) for p in SECRET_PATTERNS):
                errs.append("field '%s' looks like it holds a secret value; record key NAMES only, never values" % k)
                break
    extra = [k for k in rec if k not in KEY_ORDER]
    if extra:
        warns.append("extra fields kept as-is: " + ", ".join(extra))
    return errs, warns


def remap_refs(rec, mapping):
    """Swap old seed ids (JM-02, M-001 ...) for library ids in links_to and the text fields."""
    if not mapping:
        return
    rec["links_to"] = [mapping.get(x.strip(), x.strip()) for x in rec.get("links_to", [])]
    alt = "|".join(re.escape(k) for k in sorted(mapping, key=len, reverse=True))
    pat = re.compile(r"(?<![A-Za-z0-9-])(%s)(?![0-9])" % alt)
    for k in TEXT_FIELDS:
        if isinstance(rec.get(k), str):
            rec[k] = pat.sub(lambda m: mapping[m.group(1)], rec[k])


# ---------- search ----------

def stem(w):
    for suf, rep in (("ies", "y"), ("ing", ""), ("ed", ""), ("es", ""), ("s", "")):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[:-len(suf)] + rep
    return w


def words(text):
    return [stem(w) for w in re.findall(r"[^\W_]+", (text or "").lower()) if len(w) >= 3 and w not in STOP]


def hit(q, vocab):
    if q in vocab:
        return True
    if len(q) >= 4:
        return any(len(w) >= 4 and (w.startswith(q) or q.startswith(w)) for w in vocab)
    return False


def search(recs, query, n=10):
    """Returns ([(score, words matched, record, matched words)], query words). Words are shown as typed."""
    shown = {}
    for w in re.findall(r"[^\W_]+", (query or "").lower()):
        if len(w) >= 3 and w not in STOP:
            shown.setdefault(stem(w), w)
    qs = list(shown)
    scored = []
    for r in recs:
        vocabs = [(set(words(r.get(f, ""))), wt) for f, wt in SEARCH_FIELDS]
        score, matched = 0.0, []
        for q in qs:
            s = sum(wt for vocab, wt in vocabs if hit(q, vocab))
            if s:
                score += s
                matched.append(shown[q])
        if score:
            scored.append((score, len(matched), r, matched))
    scored.sort(key=lambda t: (-t[0], -t[1], t[2].get("id", "")))
    return scored[:n], [shown[q] for q in qs]


# ---------- commands ----------

def short(s, n):
    s = " ".join((s or "").split())
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(" ", 1)[0]
    return cut.rstrip(",.;:") + " ..."


def unresolved(recs):
    ids = {r.get("id") for r in recs}
    out = []
    for r in recs:
        for x in r.get("links_to", []):
            if RECORD_REF_RE.match(x) and x not in ids:
                out.append((r.get("id"), x))
    return out


def cmd_list(a):
    recs = load(a.lib)
    shown = [r for r in recs if (not a.layer or r.get("layer") == a.layer.lower())
             and (not a.status or r.get("status") == a.status.upper())]
    for r in shown:
        print("%-7s %-15s %-14s %s" % (r.get("id"), r.get("status"), r.get("layer"), r.get("name")))
    print("-- %d of %d records (%s)" % (len(shown), len(recs), os.path.relpath(a.lib, ROOT)))


def cmd_show(a):
    r = find(load(a.lib), a.id)
    if not r:
        raise SystemExit("no record " + a.id)
    for k, v in ordered(r).items():
        if isinstance(v, list):
            v = "\n    " + "\n    ".join(v) if v else "(none)"
        print("%s: %s" % (k, v))


def without(recs, exclude):
    """Drop records named in --exclude (library or seed ids), e.g. to keep a test case's answer out of a brief."""
    drop = {x.strip().upper() for x in (exclude or "").split(",") if x.strip()}
    return [r for r in recs if r.get("id", "").upper() not in drop and (r.get("seed_id") or "").upper() not in drop]


def cmd_search(a):
    recs = without(load(a.lib), a.exclude)
    res, qs = search(recs, " ".join(a.words), a.n)
    if not qs:
        raise SystemExit("no search words left after dropping short and common words")
    if not res:
        print("no records matched: " + ", ".join(qs))
        return
    for score, _, r, matched in res:
        print("%5.1f  %-7s %-15s %-14s %s" % (score, r["id"], r["status"], r["layer"], r["name"]))
        print("       matched: %s" % ", ".join(matched))
        print("       carries over: %s" % short(r.get("transferable_capability"), 150))
    print("-- %d match(es) of %d records for: %s" % (len(res), len(recs), ", ".join(qs)))


def waste_flag(r):
    if isinstance(r.get("waste_to_input"), bool):
        return r["waste_to_input"]
    text = " ".join([r.get("phenomenon", ""), r.get("flaw_or_waste_here", ""),
                     r.get("transferable_capability", "")]).lower()
    return any(w in text for w in WASTE_WORDS)


def has_flaw(r):
    f = (r.get("flaw_or_waste_here") or "").strip()
    return bool(f) and not f.lower().startswith("not applicable")


def cmd_flaws(a):
    recs = load(a.lib)
    turned = [r for r in recs if waste_flag(r) and r.get("useful_elsewhere")]
    print("== A flaw or waste in one place that is useful elsewhere (%d) ==" % len(turned))
    for r in turned:
        print("\n%s [%s, %s] %s" % (r["id"], r["status"], r["layer"], r["name"]))
        print("  what it is: " + short(r.get("phenomenon"), 260))
        print("  turned around: " + short(r.get("transferable_capability"), 260))
        print("  useful elsewhere: " + short(r.get("useful_elsewhere"), 260))
        if has_flaw(r):
            print("  flaw/waste noted: " + short(r.get("flaw_or_waste_here"), 260))
    rest = [r for r in recs if has_flaw(r) and r not in turned]
    print("\n== Other records with a known flaw of their own (%d) - check if someone else needs it ==" % len(rest))
    for r in rest:
        print("%-7s %s\n        flaw: %s" % (r["id"], r["name"], short(r.get("flaw_or_waste_here"), 200)))


def method_procedure():
    """METHOD.md sections 1 (the steps) and 3 (the output template). Falls back to the whole file."""
    if not os.path.exists(METHOD_MD):
        return "[METHOD.md not found at %s]" % METHOD_MD
    text = open(METHOD_MD, encoding="utf-8-sig").read()

    def section(start, end):
        m = re.search(r"^## %s.*?(?=^## %s|\Z)" % (re.escape(start), re.escape(end)), text, re.S | re.M)
        return m.group(0).strip().rstrip("-").strip() if m else None

    s1, s3 = section("1.", "2."), section("3.", "4.")
    if not (s1 and s3):
        return text
    return s1 + "\n\n" + s3


def brief_text(recs, query, n=8, with_method=True):
    res, qs = search(recs, query, n)
    out = []
    if with_method:
        out += ["=== Jaron's Layer-Cancel-Merge method: the procedure ===",
                "(From research/jaron-method/METHOD.md, sections 1 and 3. The full file also has his own words, two "
                "worked examples and what the method is NOT. His words outrank it.)", "", method_procedure(), ""]
    out += ["=== Mechanism library: top %d match(es) for the words: %s (library has %d records) ==="
            % (len(res), ", ".join(qs) or "(none)", len(recs)),
            "A reasoning tool, not training data. Check these before inventing a mechanism; a record is a held piece "
            "(METHOD.md Step 5), not proof it fits your problem. " + TAGS_LINE,
            "If you find a new reusable mechanism, write it up in these same fields so a seat can add it with "
            "python tools/mechanisms.py add.", ""]
    if not res:
        out.append("No records matched. Try function words (what a piece DOES, e.g. 'waste heat', 'receipt', "
                   "'memory'), or list them all: python tools/mechanisms.py list")
    for i, (score, _, r, matched) in enumerate(res, 1):
        out.append("[%d] %s | %s | %s | %s" % (i, r["id"], r["name"], r["status"], r["layer"]))
        out.append("  What it is: " + r.get("phenomenon", ""))
        out.append("  Came from: %s. Problem there: %s" % (r.get("origin_system", "").rstrip(". "),
                                                          r.get("origin_problem_or_role", "")))
        out.append("  Carries over: " + r.get("transferable_capability", ""))
        out.append("  Useful elsewhere: " + r.get("useful_elsewhere", ""))
        out.append("  Limits: " + r.get("constraints", ""))
        if has_flaw(r):
            out.append("  Flaw/waste here: " + r["flaw_or_waste_here"])
        if r.get("links_to"):
            out.append("  Links: " + ", ".join(r["links_to"]))
        out.append("  Sources: " + "; ".join(r.get("sources", [])))
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def cmd_brief(a):
    sys.stdout.write(brief_text(without(load(a.lib), a.exclude), " ".join(a.words), a.n, not a.no_method))


def render(lib):
    recs = load(lib)
    path = md_path(lib)
    lines = ["# Mechanism library (for Jaron's Layer-Cancel-Merge method)", "",
             "Made by `tools/mechanisms.py` from `mechanisms.jsonl` (last written %s). **Don't edit this page by hand:** "
             "add a record with `python tools/mechanisms.py add --json '<record>'` (or `--file`) and this page rewrites "
             "itself." % today(), "",
             "**What it is:** the shelf for METHOD.md Step 5 (hold pieces that have no use yet) and Step 6 (one system's "
             "flaw or waste can be another's input). A TOOL for the AI team's reasoning. **It is NOT training data for "
             "any model.**", "",
             "**" + TAGS_LINE.split(":", 1)[0] + ":**" + TAGS_LINE.split(":", 1)[1], "",
             "**Use it:** `python tools/mechanisms.py search <words>` | `brief <words>` (paste-ready for any AI) | "
             "`flaws` | `show M-0002` | `list --layer principle`. Old seed ids (JM-02, M-001) still work with `show`.", ""]
    by_layer = {}
    for r in recs:
        by_layer.setdefault(r.get("layer", "?"), []).append(r)
    counts_l = ", ".join("%s %d" % (l, len(by_layer[l])) for l in LAYERS + sorted(set(by_layer) - set(LAYERS))
                         if l in by_layer)
    counts_s = ", ".join("%s %d" % (s, sum(1 for r in recs if r.get("status") == s)) for s in STATUSES)
    lines += ["**%d records.** By layer: %s. By status: %s." % (len(recs), counts_l, counts_s), ""]

    def cell(s):
        return (s or "").replace("|", "/").replace("\n", " ")

    for layer in LAYERS + sorted(set(by_layer) - set(LAYERS)):
        rs = by_layer.get(layer)
        if not rs:
            continue
        lines += ["## %s (%d)" % (layer.capitalize(), len(rs)), "",
                  "| ID | Mechanism | Status | What carries over | Waste -> input | Old id |",
                  "|---|---|---|---|---|---|"]
        for r in rs:
            lines.append("| %s | %s | %s | %s | %s | %s |" % (
                r.get("id"), cell(r.get("name")), r.get("status"),
                cell(short(r.get("transferable_capability"), 190)),
                "yes" if waste_flag(r) else "", r.get("seed_id") or ""))
        lines.append("")
    un = unresolved(recs)
    if un:
        lines += ["## Links to records that are not in the library yet", "",
                  "These point at OLD seed ids (JM-xx, or M- with 3 digits) whose records were never added, for example "
                  "because a hand-over was cut off. They are not library ids (M- with 4 digits): M-023 is not M-0023.", ""]
        lines += ["- %s links to %s" % (a, b) for a, b in un]
        lines.append("")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    return path, len(recs)


def cmd_render(a):
    path, n = render(a.lib)
    print("wrote %s (%d records)" % (os.path.relpath(path, ROOT), n))


def cmd_add(a):
    if bool(a.json) == bool(a.file):
        raise SystemExit("give exactly one of --json '<record>' or --file <path> (--file - for stdin)")
    raw = a.json if a.json else (sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8-sig").read())
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        raise SystemExit("not valid JSON: %s" % e)
    batch = data if isinstance(data, list) else [data]
    if not batch or not all(isinstance(x, dict) for x in batch):
        raise SystemExit("expected one JSON object, or a list of objects")
    recs = load(a.lib)
    names = {norm_name(r.get("name")): r.get("id") for r in recs}
    n = next_number(recs)
    mapping = {r["seed_id"]: r["id"] for r in recs if r.get("seed_id")}
    new, failed, skipped = [], 0, 0
    for i, src in enumerate(batch, 1):
        rec = dict(src)
        given = str(rec.pop("id", "") or "").strip()
        label = "record %d (%s)" % (i, given or short(rec.get("name", "?"), 50))
        errs, warns = validate(rec, a.allow_new_layer)
        for w in warns:
            print("note  %s: %s" % (label, w))
        if errs:
            failed += 1
            for e in errs:
                print("ERROR %s: %s" % (label, e))
            continue
        key = norm_name(rec["name"])
        if key in names:
            skipped += 1
            print("skip  %s: same name as %s (dedupe by name)" % (label, names[key]))
            continue
        if given and not ID_RE.match(given):
            rec.setdefault("seed_id", given)
        elif given:
            print("note  %s: ids are assigned by the tool; ignored the given id %s" % (label, given))
        rec["id"] = "M-%04d" % n
        n += 1
        rec.setdefault("flaw_or_waste_here", "")
        rec.setdefault("links_to", [])
        rec.setdefault("added", today())
        rec.setdefault("added_by", a.by)
        names[key] = rec["id"] + " (earlier in this same batch)"
        if rec.get("seed_id"):
            mapping[rec["seed_id"]] = rec["id"]
        new.append(rec)
    if failed:
        raise SystemExit("nothing written: %d record(s) failed checks (fix them and run again)" % failed)
    for rec in new:
        remap_refs(rec, mapping)
    if new:
        os.makedirs(os.path.dirname(os.path.abspath(a.lib)), exist_ok=True)
        with open(a.lib, "a", encoding="utf-8", newline="\n") as f:
            for rec in new:
                f.write(json.dumps(ordered(rec), ensure_ascii=False) + "\n")
        render(a.lib)
    for rec in new:
        print("added %s%s: %s" % (rec["id"], " (was %s)" % rec["seed_id"] if rec.get("seed_id") else "", rec["name"]))
    un = [x for x in unresolved(load(a.lib)) if x[0] in {r["id"] for r in new}]
    for rid, ref in un:
        print("note  %s links to %s, which is not in the library yet" % (rid, ref))
    print("-- added %d, skipped %d duplicate(s); library now %d records%s"
          % (len(new), skipped, len(load(a.lib)), "; MECHANISMS.md rewritten" if new else ""))


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--lib", default=DEFAULT_LIB, help="path to the .jsonl library (default: the team's)")
    p = argparse.ArgumentParser(description="The team's mechanism library (a reasoning tool, not training data).")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("list", parents=[common]); s.add_argument("--layer"); s.add_argument("--status")
    s.set_defaults(fn=cmd_list)
    s = sub.add_parser("show", parents=[common]); s.add_argument("id"); s.set_defaults(fn=cmd_show)
    s = sub.add_parser("search", parents=[common]); s.add_argument("words", nargs="+")
    s.add_argument("--n", type=int, default=10); s.add_argument("--exclude", help="ids to leave out, comma-separated")
    s.set_defaults(fn=cmd_search)
    s = sub.add_parser("flaws", parents=[common]); s.set_defaults(fn=cmd_flaws)
    s = sub.add_parser("brief", parents=[common]); s.add_argument("words", nargs="+")
    s.add_argument("--n", type=int, default=8)
    s.add_argument("--exclude", help="ids to leave out, comma-separated (e.g. a test case's own answer records)")
    s.add_argument("--no-method", action="store_true", help="records only (team_ask.py adds METHOD.md itself)")
    s.set_defaults(fn=cmd_brief)
    s = sub.add_parser("add", parents=[common]); s.add_argument("--json"); s.add_argument("--file")
    s.add_argument("--by", default="unspecified", help="which AI is adding it")
    s.add_argument("--allow-new-layer", action="store_true"); s.set_defaults(fn=cmd_add)
    s = sub.add_parser("render", parents=[common]); s.set_defaults(fn=cmd_render)
    a = p.parse_args(argv)
    a.lib = os.path.abspath(a.lib)
    a.fn(a)


if __name__ == "__main__":
    main()
