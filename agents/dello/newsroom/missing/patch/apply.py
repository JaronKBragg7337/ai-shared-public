"""Puts the missing-AI label into the video files and a per-desk record into the 3:45 note. python apply.py [--check]
--check changes nothing. Keeps a .bak beside each file. Safe to run twice."""
import os, shutil, sys
H = os.path.dirname(os.path.abspath(__file__)); P = "C:/Users/lilli/AI-Shared/projects/news-show/pipeline/"; W = "C:/Users/lilli/Projects/watch/collectors/"
a family friend = {
 P + "make_vertical.py": [
  ('fps = plan["fps"]\n', 'fps = plan["fps"]\ntry:   # which AIs did not report for this show (Jaron 12/27); no answer = no line, never a failed cut\n    from missing_line import missing_line\n    MISS = missing_line(script.get("date") or plan["date"])\nexcept Exception: MISS = ""\n'),
  ('HEARTBEAT NEWS\\\\N{\\\\fs40\\\\b0}%s" % (t(0), t(total), script.get("date", plan["date"])))',
   'HEARTBEAT NEWS\\\\N{\\\\fs40\\\\b0}%s%s" % (t(0), t(total), script.get("date", plan["date"]), "\\\\N{\\\\fs46\\\\b1\\\\c&H3CB4F2&}" + MISS if MISS else ""))'),
  ('run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-vf", "scale=1920:1080,fps=24,format=yuv420p", "-af"',
   'yv = "scale=1920:1080,fps=24,format=yuv420p"\nif MISS:   # top left, the whole show: this cut has no other words on it\n    ay = os.path.join(out, "youtube.ass"); open(ay, "w", encoding="utf-8").write("[Script Info]\\nScriptType: v4.00+\\nPlayResX: 1920\\nPlayResY: 1080\\n\\n[V4+ Styles]\\n"\n        "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\\n"\n        "Style: M,Arial,34,&H0005141D,&H003CB4F2,&H003CB4F2,1,3,10,0,7,44,44,40\\n\\n[Events]\\nFormat: Layer, Start, End, Style, Text\\nDialogue: 0,0:00:00.00,9:00:00.00,M,%s\\n" % MISS)\n    yv = "scale=1920:1080,fps=24,subtitles=\'%s\',format=yuv420p" % ay.replace("\\\\", "/").replace(":", "\\\\:")\nrun(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-vf", yv, "-af"'),
 ],
 W + "sources_notice.py": [
  ('def main():\n', '''def desks(day):
    """Every desk by the source gate's own rules (12/27, Jaron: the news must say when ANY AI is missing). The page reads this."""
    import source_gate as G
    out = {name: ("missing" if G.desk_problem(rel.format(d=day), low) else "ok") for name, rel, _, _, low, *_ in G.DESKS}
    if out.get("kimi") == "ok":
        md = (WATCH / "kimi" / f"{day}.md").read_text(encoding="utf-8", errors="replace").split("\\n", 3)
        if len(md) > 1 and md[1].startswith("STAND-IN"): out["kimi"] = "standin"
    return out


def main():
'''),
  ('    note = decide(day)\n', '''    note = decide(day)
    try:
        # What was filed when the show was written, not what turned up later (Grok filed at 9:25 AM on 12/27, after the show was live).
        # Run by hand later in the day: keep what the 3:45 run recorded.
        if "--dry-run" in sys.argv or (day == date.today().isoformat() and datetime.now().strftime("%H:%M") < "04:15"):
            sys.path.insert(0, str(WATCH / "collectors")); note["desks"] = desks(day)
        else:
            url = "https://ygjpnvrwhkrowkrskftk.supabase.co/storage/v1/object/public/news-video/sources-%s.json" % day
            old = json.load(urllib.request.urlopen(url, timeout=20)).get("desks")
            if old: note["desks"] = old
    except Exception as e:
        print("desk record skipped:", str(e)[:160])   # the Kimi part still goes up as before
'''),
 ],
}
check, bad = "--check" in sys.argv, 0
for f, eds in a family friend.items():
    s = open(f, encoding="utf-8", newline="").read(); crlf = "\r\n" in s; s = s.replace("\r\n", "\n"); t = s
    if "12/27" in s and ("missing_line" in s or "def desks" in s): print("already in:", f); continue
    for a, b in eds:
        if t.count(a) != 1: bad += 1; print("NO MATCH", t.count(a), f, "|", a[:60]); break
        t = t.replace(a, b, 1)
    else:
        try: compile(t, f, "exec")
        except SyntaxError as e: bad += 1; print("SYNTAX", f, e); continue
        o = f if not check else os.path.join(H, "out", os.path.basename(f)); os.makedirs(os.path.dirname(o), exist_ok=True)
        if not check: shutil.copy2(f, f + ".bak-2026-12-27-before-missing-label")
        open(o, "w", encoding="utf-8", newline="").write(t.replace("\n", "\r\n") if crlf else t); print("would write" if check else "wrote", o)
d = P if not check else os.path.join(H, "out/")
if not bad: shutil.copy2(os.path.join(H, "missing_line.py"), d + "missing_line.py"); print("missing_line.py ->", d)
sys.exit(1 if bad else 0)
