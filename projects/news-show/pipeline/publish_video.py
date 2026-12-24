# Heartbeat News (rendered show) - put a finished episode video in Supabase Storage (bucket news-video, public read).
#   python publish_video.py 2026-09-27 EPISODE.mp4 [POSTER.jpg] [plan.json] [VERTICAL_DIR]  -> news-video/2026-09-27.mp4 (+ .jpg, + .timing.json) and index.json
#   ... --drawn DAY_DIR   (12/23) the show the page draws itself: puts day.json, voices.m4a and walls/ (made by drawn/day.py) in
#                         news-video/drawn/2026-12-24/ and writes that address as "drawn" in the day's index entry. The video stays the backup.
#   python publish_video.py --undraw 2026-12-24   the page goes back to the day's video at once (nothing is removed)
#   python publish_video.py --drawn-only DAY_DIR   puts one day folder up and prints its address; index.json is not touched (a test)
#   --dry                 says what it would do; sends nothing
#   VERTICAL_DIR (from make_vertical.py) adds 2026-09-27-vertical.mp4 (whole show, 9:16) and 2026-09-27-short.mp4 (headlines, for social).
# The timing file lets the news page run its live graphics (rundown, subtitles, lower thirds) in step with the video.
# Uses the MSI's service key from the same secrets file the other tools read (names only; values never printed). Keeps 7 days (Free plan, 12/22).
import os, sys, json, urllib.request, urllib.error
sys.path.insert(0, "C:/Users/lilli/AI-Shared/tools")
import settings as S
env = S._env(); URL, KEY = env["SUPABASE_URL"].rstrip("/"), env["SUPABASE_SERVICE_ROLE_KEY"]
ARGV = sys.argv[1:]; DRY = "--dry" in ARGV
def flag(n):   # takes "--name value" out of the arguments, so the old positions stay as they were
    if n not in ARGV: return None
    i = ARGV.index(n); v = ARGV[i + 1]; del ARGV[i:i + 2]; return v
if DRY: ARGV.remove("--dry")
DRAWN, UNDRAW, ONLY = flag("--drawn"), flag("--undraw"), flag("--drawn-only")
B = "news-video"; H = {"apikey": KEY, "Authorization": "Bearer " + KEY}
class WrongType(Exception): pass
def refused_type(e):
    try: e.words = e.read().decode("utf-8", "replace")
    except Exception: e.words = ""
    return "mime" in e.words.lower()
def put(name, data, ctype):
    if DRY: print("DRY would upload", name, len(data), ctype); return
    r = urllib.request.Request(f"{URL}/storage/v1/object/{B}/{name}", data=data, method="POST", headers={**H, "Content-Type": ctype, "x-upsert": "true", "Cache-Control": "3600"})
    # big uploads sometimes drop mid-way (9/27, 10/20, 10/21: SSL EOF on the 120-135 MB show). 10/21: 4 quick tries all failed at
    # 5:47 AM and the show only went live when Claude re-ran it at 6:04. Now 8 tries, waits growing to ~2 min.
    import time
    for k in range(8):
        try: urllib.request.urlopen(r, timeout=900).read(); break
        except Exception as e:
            if isinstance(e, urllib.error.HTTPError) and refused_type(e): raise WrongType(f"{name}: the bucket does not take {ctype}")   # asking again won't help
            if k == 7: raise
            print("upload retry", name, e); time.sleep(min(15 * (k + 1), 120))
    print("uploaded", name, len(data))
def get_index():
    # 12/23: one dropped connection here used to mean "no episodes yet", and the index was then rewritten with only today in it.
    # Now it asks again; only a real "no such file" answer means empty, and a dead line stops the publish instead of losing the list.
    import time
    for k in range(6):
        try: return json.loads(urllib.request.urlopen(f"{URL}/storage/v1/object/public/{B}/index.json?t={os.getpid()}{k}", timeout=30).read())
        except urllib.error.HTTPError as e:
            if e.code in (400, 404): return {"episodes": []}
        except Exception as e: print("index read retry", str(e)[:100])
        time.sleep(5 * (k + 1))
    raise SystemExit("could not read index.json")
def delete(names):
    # 10/18: this crashed the publish step on 5 of 7 days (after the upload, before index.json), so the day's video never
    # became "latest" and the run stopped before deleting its 50-60 GB of frames. Old-file cleanup must never block publishing.
    if not names: return
    if DRY: print("DRY would remove", names); return
    try:
        r = urllib.request.Request(f"{URL}/storage/v1/object/{B}", data=json.dumps({"prefixes": names}).encode(), method="DELETE", headers={**H, "Content-Type": "application/json"})
        urllib.request.urlopen(r, timeout=60).read(); print("removed", names)
    except Exception as e:
        print("old-file cleanup skipped:", e)
# 12/22 (Supabase Free plan): Free refuses any file over 50 MB, so every video gets a site copy under LIMIT before upload
# (the original stays on the MSI for YouTube and socials). Same length, lower bitrate; checked, retried smaller if needed.
LIMIT = 47_000_000; KEEP_DAYS = 7
import subprocess
def fit(path):
    if not path or os.path.getsize(path) <= LIMIT: return path
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                               capture_output=True, text=True).stdout.strip() or 0)
    if dur <= 0: return path
    out = os.path.splitext(path)[0] + ".site.mp4"; share = 0.92
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(path) and os.path.getsize(out) <= LIMIT:
        return out   # the extras pass calls this again; reuse the copy made minutes ago
    for _ in range(5):
        total = int(LIMIT * share * 8 / dur / 1000)          # kbit/s for picture + sound together
        # 12/23: a big news day can run 45-55 min (Nov shows did). Long shows step down sound and picture size so they still fit;
        # a normal 23-minute day keeps half size and 64k sound exactly as before.
        ak = 64 if total >= 200 else 48 if total >= 130 else 32
        vk = max(50, total - ak)
        scale = ("scale=trunc(iw/2/2)*2:trunc(ih/2/2)*2" if vk >= 140 else
                 "scale=trunc(iw/3/2)*2:trunc(ih/3/2)*2" if vk >= 90 else "scale=trunc(iw/4/2)*2:trunc(ih/4/2)*2")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vf", scale, "-c:v", "libx264", "-preset", "slow", "-b:v", f"{vk}k",
                        "-maxrate", f"{int(vk*1.4)}k", "-bufsize", f"{vk*3}k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", f"{ak}k", "-ac", "1",
                        "-movflags", "+faststart", out], check=True)
        if os.path.getsize(out) <= LIMIT: print("site copy", os.path.basename(out), os.path.getsize(out), f"({vk}k picture, {ak}k sound)"); return out
        share *= 0.88
    raise SystemExit(f"could not fit {path} under {LIMIT} bytes")
def put_as(name, data, types):   # 12/23: the bucket only took mp4, jpeg and json. Say what the file is; if that is refused, use a kind it takes.
    for i, t in enumerate(types):
        try: return put(name, data, t)
        except WrongType:
            if i == len(types) - 1: raise
def put_drawn(date, folder):
    """The day folder for the page that draws the show. Returns its address, or None (the page then plays the video)."""
    import concurrent.futures as cf
    day = json.load(open(os.path.join(folder, "day.json"), encoding="utf-8")); walls = sorted({w["pic"] for w in day["walls"]})
    rd = lambda f: open(os.path.join(folder, f), "rb").read()
    if day["date"] != date: raise ValueError(f"--drawn folder is for {day['date']}, not {date}")
    base = f"drawn/{date}/"
    with cf.ThreadPoolExecutor(4) as ex: list(ex.map(lambda w: put_as(f"{base}walls/{w}.webp", rd(f"walls/{w}.webp"), ("image/webp", "image/jpeg")), walls))
    put_as(base + "voices.m4a", rd("voices.m4a"), ("audio/mp4", "video/mp4")); put(base + "day.json", rd("day.json"), "application/json")
    return f"{URL}/storage/v1/object/public/{B}/{base}"
if ONLY:
    print("day folder is up:", put_drawn(json.load(open(os.path.join(ONLY, "day.json"), encoding="utf-8"))["date"], ONLY)); sys.exit(0)
if UNDRAW:
    idx = get_index(); hit = [e for e in idx.get("episodes", []) if e.get("date") == UNDRAW and e.pop("drawn", None)]
    if hit: put("index.json", json.dumps(idx, indent=1).encode(), "application/json")
    print("back to the video:" if hit else "was not drawn:", UNDRAW); sys.exit(0)
date, mp4 = ARGV[0], ARGV[1]; poster = ARGV[2] if len(ARGV) > 2 else None; planf = ARGV[3] if len(ARGV) > 3 else None
mp4 = fit(mp4)
vdir = ARGV[4] if len(ARGV) > 4 else None
def same_size(name, path):   # 10/20: the extras pass re-uploaded the 122 MB show and kept dropping (SSL EOF); skip what's already there
    try:
        r = urllib.request.urlopen(urllib.request.Request(f"{URL}/storage/v1/object/public/{B}/{name}", method="HEAD"), timeout=30)
        return int(r.headers.get("Content-Length", -1)) == os.path.getsize(path)
    except Exception: return False
if same_size(f"{date}.mp4", mp4): print("already uploaded", f"{date}.mp4")
else: put(f"{date}.mp4", open(mp4, "rb").read(), "video/mp4")
if poster: put(f"{date}.jpg", open(poster, "rb").read(), "image/jpeg")
timing = None
if planf:
    pl = json.load(open(planf)); fps = pl["fps"]; ids = {g["seg"]: g["id"] for g in pl["segments"]}
    tj = {"fps": fps, "lines": [{"seg": ids.get(l["seg"]), "li": l["line"], "who": l["who"], "camera": l["camera"],
                                 "start": round(l["start"] / fps, 3), "dur": round(l["frames"] / fps, 3)} for l in pl["lines"]]}
    # the running order the video was made from (stories + commercials + wires), so the page shows the same rundown, the
    # same commercial banners and the same words in the subtitles as the video
    sc = os.path.join(os.path.dirname(planf), "script.json")
    if os.path.exists(sc): tj["segments"] = json.load(open(sc, encoding="utf-8"))["segments"]
    put(f"{date}.timing.json", json.dumps(tj, ensure_ascii=False).encode("utf-8"), "application/json"); timing = f"{URL}/storage/v1/object/public/{B}/{date}.timing.json"
extra = {}
if vdir:
    for kind in ("vertical", "short"):
        f = os.path.join(vdir, kind + ".mp4")
        if os.path.exists(f):
            f = fit(f)
            put(f"{date}-{kind}.mp4", open(f, "rb").read(), "video/mp4"); extra[kind] = f"{URL}/storage/v1/object/public/{B}/{date}-{kind}.mp4"
drawn = None
if DRAWN:
    try: drawn = put_drawn(date, DRAWN)
    except Exception as e: print("DRAWN FILES NOT UP, the page will play the video:", str(e)[:200])
idx = get_index(); was = next((e for e in idx.get("episodes", []) if e.get("date") == date), {})
drawn = drawn or was.get("drawn")   # the later pass that adds the phone cuts keeps the day drawn
if drawn: extra["drawn"] = drawn
eps = [e for e in idx.get("episodes", []) if e.get("date") != date]
eps.insert(0, {"date": date, "video": f"{URL}/storage/v1/object/public/{B}/{date}.mp4", "poster": f"{URL}/storage/v1/object/public/{B}/{date}.jpg" if poster else None, "bytes": os.path.getsize(mp4), "timing": timing, **extra})
eps.sort(key=lambda e: e["date"], reverse=True); old = eps[KEEP_DAYS:]; eps = eps[:KEEP_DAYS]
delete([f"{e['date']}{x}" for e in old for x in (".mp4", ".jpg", "-vertical.mp4", "-short.mp4")])
put("index.json", json.dumps({"latest": eps[0]["date"], "episodes": eps}, indent=1).encode(), "application/json")
print("latest", eps[0]["video"])
