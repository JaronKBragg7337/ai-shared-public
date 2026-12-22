"""export_table.py - read-only copy of one Supabase table (with a bigint id) to gzip JSON lines on the MSI, then check it.
Never changes or deletes anything in Supabase. Keep the output outside git repos (rows can hold private data).
  python tools/export_table.py qwen_events C:/Users/lilli/Backups/supabase-2026-12-21 [--workers 4]
Resumes: a finished part is skipped on the next run."""
import argparse, gzip, hashlib, json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import importlib.util
_spec = importlib.util.spec_from_file_location("hb_mailbox", os.path.join(os.path.dirname(os.path.abspath(__file__)), "mailbox.py"))
_mb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mb)   # same key loading as mailbox.py; never printed
_s = _mb.settings(); URL, KEY = _s[0], _s[1]
PAGE = 1000

def get(q, count=False):
    h = {"apikey": KEY, "Authorization": "Bearer " + KEY}
    if count: h["Prefer"] = "count=estimated"
    for i in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(URL + "/rest/v1/" + q, headers=h), timeout=60) as r:
                return json.loads(r.read())
        except Exception as e:
            if i == 5: raise RuntimeError(type(e).__name__ + " " + str(getattr(e, "code", "")))
            time.sleep(2 ** i)

def part(a):
    table, out, n, lo, hi = a
    f = os.path.join(out, f"{table}.{n:02d}.jsonl.gz")
    if os.path.exists(f): return n, None
    last, rows = lo - 1, 0
    with gzip.open(f + ".tmp", "wt", encoding="utf-8", compresslevel=5) as g:
        while True:
            d = get(f"{table}?select=*&id=gt.{last}&id=lte.{hi}&order=id.asc&limit={PAGE}")
            if not d: break
            for r in d: g.write(json.dumps(r, ensure_ascii=False) + "\n")
            rows += len(d); last = d[-1]["id"]
    os.replace(f + ".tmp", f)
    return n, rows

def main():
    p = argparse.ArgumentParser(); p.add_argument("table"); p.add_argument("out"); p.add_argument("--workers", type=int, default=4)
    a = p.parse_args(); os.makedirs(a.out, exist_ok=True); t = time.time()
    lo = get(f"{a.table}?select=id&order=id.asc&limit=1")[0]["id"]; hi = get(f"{a.table}?select=id&order=id.desc&limit=1")[0]["id"]
    k = 16; step = (hi - lo) // k + 1
    jobs = [(a.table, a.out, i, lo + i * step, min(hi, lo + (i + 1) * step - 1)) for i in range(k)]
    with ThreadPoolExecutor(a.workers) as ex:
        for n, rows in ex.map(part, jobs): print(f"part {n:02d}", "already there" if rows is None else f"{rows} rows", f"{time.time()-t:.0f}s", flush=True)
    # check: reopen every part, count rows, make sure ids only go up, hash the files
    total, prev, sums = 0, None, {}
    for *_x, n, _lo, _hi in jobs:
        f = os.path.join(a.out, f"{a.table}.{n:02d}.jsonl.gz")
        with gzip.open(f, "rt", encoding="utf-8") as g:
            for line in g:
                i = json.loads(line)["id"]; assert prev is None or i > prev, "ids out of order"; prev = i; total += 1
        sums[os.path.basename(f)] = hashlib.sha256(open(f, "rb").read()).hexdigest()
    size = sum(os.path.getsize(os.path.join(a.out, x)) for x in sums)
    json.dump({"table": a.table, "rows": total, "first_id": lo, "last_id": hi, "sha256": sums}, open(os.path.join(a.out, a.table + ".check.json"), "w"), indent=1)
    print(f"DONE {a.table}: {total} rows, {size/1e6:.0f} MB, ids {lo}-{hi}, {time.time()-t:.0f}s")

if __name__ == "__main__": main()
