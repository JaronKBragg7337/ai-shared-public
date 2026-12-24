"""Makes the test page from the real news page (read only), and the patch for the real page.
python build/make_page.py [folder of the site, default wt-truck]
  PATCH = what the real page needs. TEST = extra lines only this copy has."""
import sys, os, re, difflib
S = sys.argv[1] if len(sys.argv) > 1 else 'C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-truck'
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = R + '/site/lab/newsroom-test/full/'
get = lambda f: open(S + '/news/' + f, encoding='utf8', newline='').read().replace('\r\n', '\n')
def change(t, L):
    for a, b in L:
        assert t.count(a) == 1, (t.count(a), a[:90]); t = t.replace(a, b)
    return t
H = '/lab/newsroom-test/'
PATCH = {
 'show.js': [
  ('import { createNewsroom } from "/news/studio3d.js";\n', 'import { drawnPlayer } from "' + H + 'full/player.js";   // the show drawn in the browser, behaving like a <video>\n'),
  ('  const v = document.createElement("video");\n', '  const v = r.drawn ? drawnPlayer(r.drawn) : document.createElement("video");   // r.drawn = the folder with that day\'s voices, timing and wall pictures\n'),
  # the safety net: a drawn day whose files are missing, or a device that can't draw, plays the finished video
  ('function playRendered(r) {\n', '// Before a drawn day starts: can this device draw, and are the day\'s files there? If not, the finished video plays instead.\nasync function canDraw(r) {\n  if (!r.drawn) return;\n  try {\n    const g = document.createElement("canvas").getContext("webgl2"); if (!g) throw new Error("no webgl2");\n    const x = g.getExtension("WEBGL_lose_context"); if (x) x.loseContext();\n    const [d, a] = await timeout(Promise.all([fetch(r.drawn + "day.json"), fetch(r.drawn + "voices.m4a", { method: "HEAD" })]), 9000);\n    if (!d.ok || !a.ok) throw new Error("files " + d.status + " " + a.status);\n  } catch (e) { console.warn("drawn news: playing the video instead,", String(e.message || e)); useVideo(r); }\n}\nfunction useVideo(r) { r.drawn = null; r.timing = r.video.replace(/\\.mp4$/i, ".timing.json"); }   // the video has its own timing file with the same words\n\nfunction playRendered(r) {\n'),
  ('  v.id = "rv"; v.src = r.video;', '  if (r.drawn && r.video) v.addEventListener("error", () => {   // the studio could not be drawn after three tries: same show, same moment, as a video\n    if (!v.isConnected) return; console.warn("drawn news: the studio failed, playing the video instead"); v.pause(); v.remove(); useVideo(r); playRendered(r);\n  }, { once: true });\n  v.id = "rv"; v.src = r.video;'),
  ('    const t = v.currentTime;\n    let k = -1;', '    const t = (document.getElementById("rv") || v).currentTime;   // looked up each time: a drawn show can hand over to the video\n    let k = -1;'),
  ('    playRendered(rendered);\n', '    await canDraw(rendered);\n    playRendered(rendered);\n'),
  ('    try { studio = createNewsroom($("gl"), { quality }); }', '    try { studio = (await import("/news/studio3d.js")).createNewsroom($("gl"), { quality }); }'),
 ],
 'index.html': [
  ('"three/addons/":"https://cdn.jsdelivr.net/npm/three@0.180.0/examples/jsm/"}}', '"three/addons/":"https://cdn.jsdelivr.net/npm/three@0.180.0/examples/jsm/"},"scopes":{"' + H + 'js/":{"three":"/mall/vendor/three/build/three.module.min.js","three/addons/":"/mall/vendor/three/jsm/"},"/mall/vendor/three/":{"three":"/mall/vendor/three/build/three.module.min.js"}}}'),
  ('<p>Then the show is filmed. On Jaron\'s PC, Unreal Engine builds the studio, puts <b>AI Robot Vex</b> and <b>Alien Joe</b> at the desk, gives them their voices and renders every shot. Vex is a speech synthesizer (eSpeak) with a robot effect chain. Joe is a Kokoro voice (Onyx), and his face moves to his own words through MetaHuman Animator. Commercials and the wire headlines are filmed too. The finished video is stored on Supabase, and this page adds the banners, subtitles, ticker and rundown on top, in time with the video.</p>',
   '<p>Then the show is drawn, not filmed. There is no video. Your phone or computer gets the voices, the pictures for the studio wall and a small timing file, and draws the studio, <b>AI Robot Vex</b> and <b>Alien Joe</b> itself. Vex is a speech synthesizer (eSpeak) with a robot effect chain. Joe is a Kokoro voice (Onyx), and his mouth follows the start and end of each of his own words. The banners, subtitles, ticker and rundown run on top, in time with the voices.</p>'),
  ('<p>Vex was modelled in Blender and Joe is a MetaHuman. Both are characters. The voice settings are set in the Voice Studio and used in the next morning\'s filming.</p>',
   '<p>Both are characters. We made Vex and the studio in Blender. Joe starts from a MakeHuman body, which is free for any use (CC0); his shape, paint, mouth and movement are ours. The voice settings are set in the Voice Studio and used for the next morning\'s show.</p>'),
 ],
 'news.css': [
  ('.cc.off { display: none; }\n', '.cc.off { display: none; }\n/* The drawn show says which camera is on: with one person on screen the subtitles sit under the chin, above the lower third. */\n.screen[data-shot="joe"] .cc, .screen[data-shot="vex"] .cc { top: auto; bottom: calc(var(--u) * 14.8); width: 92%; }\n.screen[data-shot="joe"] .cc span, .screen[data-shot="vex"] .cc span { line-height: 1.4; }\n'),
 ]}
# bugs the real page has today, video or not; the page works without these
FIXES = {
 'show.js': [
  ('if (it.seg.kind === "open") showName(it.who); else showL3(it.seg); }, Math.max(300, l3At));', 'if (it.seg.kind === "open") showName(cur.it.who); else showL3(it.seg); }, Math.max(300, l3At));   // cur: after a jump the other anchor may already be talking'),
  ('    on($("ots"), false); on($("namebar"), false); hideL3();\n', '    on($("ots"), false); on($("namebar"), false); hideL3();\n    on($("titlecard"), false); on($("breaking"), false);   // a jump during the open or a BREAKING slam used to leave that card up\n'),
  ('  if (rv) { rv.muted = false; rv.play().catch(() => {}); $("tap").style.display = "none"; return; }   // rendered episode: its own soundtrack\n', '  if (rv) { if (!rv.muted) { rv.muted = true; return; } rv.muted = false; rv.play().catch(() => {}); $("tap").style.display = "none"; return; }   // rendered episode: its own soundtrack; the button also turns it off again\n'),
  ('  scr.insertBefore(v, scr.firstChild);\n', '  scr.insertBefore(v, scr.firstChild);\n  v.addEventListener("volumechange", () => soundLabel(!v.muted));   // the button used to say "Sound off" while the sound was on\n'),
 ]}
# full screen with the phone held upright: the whole screen is the show, words big enough to read
UPRIGHT = {
 'show.js': [
  ('if (screen.orientation && screen.orientation.lock) screen.orientation.lock("landscape").catch(() => {});', 'if (screen.orientation && screen.orientation.lock && !(document.getElementById("rv") || {}).drawn) screen.orientation.lock("landscape").catch(() => {});'),
 ],
 'news.css': [
  ('/* ---- loading + tap-for-sound ---- */\n', '''/* The drawn show, full screen on a phone held upright: 9:16, not a strip in the middle. */
@media (max-aspect-ratio: 3/4) {
  .tv.max .screen[data-shot] { --u: 1.9vw !important; width: 100vw; height: 100vh; height: 100dvh; aspect-ratio: auto; --lip: env(safe-area-inset-bottom, 0px); }
  .tv.max .screen[data-shot] .top-tag { top: calc(max(12px, env(safe-area-inset-top)) + 5px); font-size: 15px; }
  .tv.max .screen[data-shot] .ticker { height: calc(38px + var(--lip)); padding-bottom: var(--lip); }
  .tv.max .screen[data-shot] .tk-section { display: none; }
  .tv.max .screen[data-shot] .bug { right: 14px; bottom: auto; top: calc(max(12px, env(safe-area-inset-top)) + 56px); }
  .tv.max .screen[data-shot] .l3 { left: 12px; right: 12px; bottom: calc(52px + var(--lip)); flex-direction: column; }
  .tv.max .screen[data-shot] .l3 .tag { align-self: flex-start; min-width: 0; padding: 4px 12px; font-size: 17px; }
  .tv.max .screen[data-shot] .l3 .head { white-space: normal; font-size: 25px !important; padding: 7px 12px; }
  .tv.max .screen[data-shot] .l3 .sub { font-size: 13px; padding: 5px 12px; }
  .tv.max .screen[data-shot] .namebar { left: 12px; bottom: calc(52px + var(--lip)); }
  .tv.max .screen[data-shot] .namebar .nm { font-size: 27px; }
  .tv.max .screen[data-shot] .namebar .ti { font-size: 14px; }
  .tv.max .screen[data-shot] .cc { top: auto; bottom: calc(188px + var(--lip)); width: calc(100% - 28px); }
  .tv.max .screen[data-shot] .cc span { font-size: 18px; line-height: 1.5; }
  .tv.max .screen[data-shot] .ots { right: 14px; top: calc(max(12px, env(safe-area-inset-top)) + 44px); width: 46vw; }
  .tv.max .screen[data-shot="joe"] .bug, .tv.max .screen[data-shot="vex"] .bug { display: none; }
  body:has(.tv.max .screen[data-shot]) .hbp-launch { display: none; }   /* our phone button would sit on the banner */
}

/* ---- loading + tap-for-sound ---- */
'''),
 ]}
TEST = {
 'show.js': [
  ('const RENDERED_INDEX = SUPABASE_URL + "/storage/v1/object/public/news-video/index.json";', 'const RENDERED_INDEX = "' + H + 'full/day/index.json";   // TEST: this page always plays the day in its own folder'),
  ('  if (!btn || !panel || !ep || !ep.date) return;\n', '  return;   // TEST: no "today\'s show is late" note on a page that plays an old day on purpose\n'),
 ],
 'index.html': [
  ('<title>Heartbeat News — AI Robot Vex and Alien Joe</title>', '<meta name="robots" content="noindex" />\n<title>Newsroom test: the whole December 22 show, drawn live</title>'),
  ('<script type="module" src="/news/show.js"></script>', '<script type="module" src="' + H + 'full/show.js"></script>'),
  ('<span class="red">NEWS</span></span>\n  </header>', '<span class="red">NEWS</span></span>\n  </header>\n  <p class="testnote">Test page: the whole December 22 show, drawn live on your device instead of played as a video. Today\'s show is on <a href="/news/">the news page</a>. <a href="/lab/newsroom-test/">Compare 90 seconds with the finished video</a>.</p>'),
 ]}
css = '\n'.join(b.replace(a, '').strip() for a, b in PATCH['news.css'] + UPRIGHT['news.css']); os.makedirs(O, exist_ok=True); diff = []; fixd = []; upd = []
for f, L in PATCH.items():
    a = get(f); b = change(a, L); diff += difflib.unified_diff(a.splitlines(1), b.splitlines(1), 'a/news/' + f, 'b/news/' + f, n=2)
    if f in UPRIGHT: c = change(b, UPRIGHT[f]); upd += difflib.unified_diff(b.splitlines(1), c.splitlines(1), 'a/news/' + f, 'b/news/' + f, n=2); b = c
    if f == 'news.css': continue
    if f in FIXES: c = change(b, FIXES[f]); fixd += difflib.unified_diff(b.splitlines(1), c.splitlines(1), 'a/news/' + f, 'b/news/' + f, n=2); b = c
    b = change(b, TEST[f])
    if f == 'index.html':
        b = re.sub(r'<meta property="og:[^\n]*\n', '', b); b = re.sub(r'<script>window\.va=[^\n]*\n<script defer src="/_vercel/insights/script\.js"></script>\n', '', b)      # the site stamps its own analytics at deploy
        b = b.replace('</head>', '<style>\n' + css + '\n.testnote { width: min(1180px, calc(100% - 32px)); margin: 0 auto 8px; color: #c3cbdb; font: 400 16px/1.45 Barlow, system-ui, sans-serif; }\n.testnote a { color: #9cc8ff; }\n@media (orientation: landscape) and (max-height: 520px) { .testnote { display: none; } }\n</style>\n</head>')
    open(O + f, 'w', encoding='utf8', newline='\n').write(b)
open(R + '/real-page.patch', 'w', encoding='utf8', newline='\n').write(''.join(diff)); open(R + '/real-page-old-bugs.patch', 'w', encoding='utf8', newline='\n').write(''.join(fixd)); open(R + '/real-page-upright.patch', 'w', encoding='utf8', newline='\n').write(''.join(upd)); print('patch lines', len(diff), len(fixd), len(upd))
