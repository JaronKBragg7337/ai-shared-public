import sys, json, os, collections
sys.path.insert(0, r"C:\Users\lilli\Projects\watch\collectors")
import story_cluster as sc
W = r"C:\Users\lilli\Projects\watch\wire"
WEST = {"reuters","ap","nytimes","wapo","bbc","guardian","cnn","nbc","cbs","abc","npr","politico","cnbc"}
def meta(day):
    m = {}
    p = os.path.join(W, f"{day}.jsonl")
    for ln in open(p, encoding="utf-8", errors="ignore"):
        try: r = json.loads(ln)
        except: continue
        m[r.get("url","")] = (day, r)
    return m
out = collections.Counter(); leads = []
for day in sys.argv[1:]:
    from datetime import datetime, timedelta
    yday = (datetime.strptime(day, "%Y-%m-%d") - timedelta(days=1)).strftime("%Y-%m-%d")
    M = meta(yday); M.update(meta(day))
    items = sc.load_candidates(day, use_scout=False)
    for it in items:
        d, r = M.get(it["url"], (None, {}))
        it["stamp"] = f"{d} {it['t']}"; it["east"] = bool(r.get("set")); it["region"] = r.get("region"); it["sm"] = bool(r.get("state_media"))
    cl, idf = sc.cluster(items)
    for c in cl:
        e = [x for x in c["items"] if x["east"]]; w = [x for x in c["items"] if x["outlet"] in WEST]
        if e and w:
            fe = min(x["stamp"] for x in e); fw = min(x["stamp"] for x in w)
            if fe < fw:
                out["east_first"] += 1
                t1 = datetime.strptime(fe, "%Y-%m-%d %H:%M"); t2 = datetime.strptime(fw, "%Y-%m-%d %H:%M")
                lag = (t2 - t1).total_seconds() / 3600
                if lag >= 3: leads.append((round(lag,1), day, min(e, key=lambda x:x["stamp"])["title"][:110], min(e, key=lambda x:x["stamp"])["outlet"]))
            elif fe > fw: out["west_first"] += 1
            else: out["same_poll"] += 1
        elif e and not w and len({x["outlet"] for x in e}) >= 2:
            out["east_only_2plus_outlets"] += 1
    print(day, dict(out), flush=True)
leads.sort(reverse=True)
for l in leads[:15]: print(l)
