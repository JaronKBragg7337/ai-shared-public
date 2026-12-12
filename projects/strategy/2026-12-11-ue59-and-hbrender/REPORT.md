# Unreal 5.9 test plan + how far HB Render is from a news episode (12/11/2026)

Asked by Jaron 2:08 PM 12/11. Built by a read-only workflow (4 researchers -> writer -> skeptic checker), nothing installed.

**STATUS: HELD (Jaron 3:54 PM 12/11).** "We can hold off on the unreal thing. I'll see how things go with what others do
with it being out." And a framing correction from him: 5.9 doesn't "break the news"; it conflicts with how the news is set
up TODAY (the editor wait, the shared helper, the 3-6 AM render hours). "Shutting it out as it will kill something seems too
strong when it just would need different optimization." His late-night preference may change too ("Things I set aren't
forever"). So read every "danger to the news" line below as "needs its own scheduling and setup", not as a no.

**READ THE CHECKER'S CORRECTIONS FIRST (bottom of this file).** The main ones:
- The "31 to 93 graphics-card hours for a full show" figure is NOT valid: it came from physics scenes whose frames are slow
  because of per-frame simulation. A newsroom frame time is NOT ESTABLISHED until someone times one. HB Render is still not
  real time and still much slower than Unreal Fast (~0.08 s/frame).
- The browser build needing "a C++ project" is NOT ESTABLISHED (one source says Blueprint-only projects work since Preview 2).
- The iOS 27 / Emscripten / Chromium details come from secondary sources quoting Epic's notes (Epic's page gave 403).
- UE 5.8 and 5.6 folder sizes were not re-verified; 5.9's size is a guess.

---

# HB Render vs the news show, and the Unreal 5.9 test
**Fri 12/11/2026, 2:19 PM.** This answers your two questions from 2:08 PM. It is built only from today's four read-only checks: HB Render, the news pipeline, Epic's 5.9 pages and the MSI. Nothing was installed, started or deleted.

## Warnings first
- **5.9 must never run during news hours.** Three things make it dangerous:
  - If any Unreal editor is open (a 5.9 one counts), the news script waits up to an hour.
  - The news script shuts down Unreal's shared storage helper (called "zen"), which would break a 5.9 session open at the same time.
  - Two Unreals on our one 8 GB graphics card have frozen before.
- **The safe window** is after the news script finishes for the day (on a bad day it retries until noon) and before 2 AM.
- **Your "heavy work runs 3-6 AM" rule clashes with this.** Those are the news's own render hours, so every 5.9 step below runs in the daytime window instead.
- **There isn't enough disk yet.** C: has 127 GB free. Epic doesn't say how big 5.9 is. If it's like 5.8 (78 GB), free space drops to about 49 GB. That is under the 86 GB the news needs at its peak and under the 100 GB the 2 AM guard keeps free.

## A) How far is HB Render from a news episode?
HB Render can already make the room, the lights, the camera moves and the video frames. It can't make a person, can't cut between cameras and has no haze. It also draws frames about 40 to 110 times slower than Unreal's Fast mode on this card.

| Stage | What the news uses now | Can HB Render do it today? | What it would take | Risk |
|---|---|---|---|---|
| 0 Writer | Claude writes the episode file at 3:45 AM | Yes: works with any engine | Nothing | None new |
| 1 Wait for episode | Checks the site every 2 min | Yes: same script | Nothing | None new |
| 2 Running order | Python adds ads; a re-run gives the same show | Yes: works with any engine | Nothing | None new |
| 3 Voices | Vex: eSpeak + browser robot chain. Joe: Kokoro + same chain | Yes: works with any engine | Nothing | Already needs the live site + Supabase at 4 AM |
| 4 Plan | Wall pictures, timing, camera per line, Vex mouth levels | Yes: works with any engine. HB Render would need to read the plan file | A reader (not estimated) | Low |
| 5 Graphics card hand-off | Pauses Sapling so Unreal gets the card alone | Partly: runs one job at a time, but its own tool refuses work 2:45-7:30 AM (the news hours) | A rule change, only if it ever made the news | Two jobs at once freeze the card |
| 6a Newsroom set | Blender set, 62 pieces, LED wall, glossy floor | Likely: reads plain 3D files, has glow and glossy surfaces. Never tried on this set | First test: one still of the set (not estimated) | Unknown look |
| 6b Lights + haze | 7 panel lights, 9 spots, sky light, haze, bloom, grain | Partly: panel, spot and sky lights yes. Haze NO (no fog or smoke). Bloom and grain not established | Fog in the renderer (not estimated) | Won't look like today's show |
| 6c Cameras + cuts | 4 cameras with lens blur, 132 hard cuts | Partly: lens blur yes. Cuts NO (one clip = one camera path) | About 1 session | Low |
| 6d Vex | Rigid robot whose mouth glow follows his voice | Partly: rigid models and glow yes. Its scene language can't change values frame by frame, so a voice-driven glow isn't built | Small (not estimated; the news check calls Vex "easy") | Low |
| 6e LED wall | One 8192x4096 picture sheet, switches per segment | Partly: shows pictures, but shrinks every picture to 2048 size, so wall text may blur (my reading, untested) | Not estimated | Blurry wall text |
| 6f Joe's face | MetaHuman, lip sync from his audio (~3 s per line), idle face | NO: no people, no rigs, no face motion, no believable skin or hair | Body in a clip: 1-2 sessions. Lip sync, blinks, eyes: 2-4. Skin + hair first try: 2-4 | Highest. As real as Joe: not established, far off |
| 6g Draw frames | 37,355 frames in ~50 min (Fast mode) | Yes, it writes frames, but each takes 3-9 s vs Unreal's ~0.08 s | Not estimated | A 26-min show = 31 to 93 graphics-card hours |
| 7 Watchdogs | Restart stuck Unreal, Fast fallback, re-render missing frames | No: written for Unreal | Not estimated | Low |
| 8 Encode | ffmpeg makes the mp4 with voices, plus the short cut | Yes: this also covers HB Render having no audio | Nothing | 50-60 GB of frames a day, as now |
| 9 Publish | Upload to Supabase | Yes | Nothing | None new |
| 10 Extras | 9:16 cut + YouTube version | Yes | Nothing | None new |
| 11 Playback | Site plays the mp4 and draws subtitles + lower thirds live | Yes: titles aren't in the frames | Nothing | None new |

**Bottom line**
- **What's already covered:** writing, voices, planning, encoding, upload and site playback work with any engine. Only the drawing step is missing.
- **A short, stylized episode with simple talking figures:** roughly **8 to 15 AI sessions**. That is an estimate; nothing is built yet. A 3-minute episode would take 3.6 to 11 graphics-card hours to draw, all outside news hours.
- **A daily 26-minute show: not any time soon.** At the speeds we measured, one show takes 31 to 93 hours to draw. Unreal does it in under an hour.
- **The hardest gap is a believable talking face** (skin, hair, lip sync). HB Render has none of it.
  - Our other engine, hb-core, already has bodies, skinning and blend shapes.
  - Its faces and mouth shapes aren't done.
  - Nothing connects hb-core characters to HB Render yet.
- **For new characters in our own engine, start Vex-style:** robots or hard-surface characters with a glowing mouth. That part is easy. Real-looking people are the far part.

## B) Unreal 5.9 test plan (smallest first)
**Hard rule: the live 5.8 news setup is never touched.** That covers UE_5.8, the necklace-unreal project, its finished shows, the shared Unreal caches and the news script. 5.9 never opens the news project; any news test uses a copy.

| # | Step | What it proves | Disk / time | In the 3-6 AM window? | Needs you? |
|---|---|---|---|---|---|
| 1 | Back up the shared zen folder (small). Add a check that closes any 5.9 editor before 2 AM | We can undo it if 5.9 swaps the helper the news uses | ~0 GB, minutes | No | No |
| 2 | Before installing, check: is the Epic launcher signed in? What size does it list for 5.9? Can the phone and Linux targets be skipped? | The real size, so the disk plan is real | 0 GB, minutes | No | **Only if it's signed out:** the sign-in is yours. We never type your password |
| 3 | Free disk space (plan below) | Room for 5.9 without the 2 AM guard deleting more and buzzing you | Frees 5.6 (25.8 GB) + 25-40 GB more. 1-2 AI sessions plus owners' yeses | Not needed | No (the yeses come from other lanes) |
| 4 | Install 5.9 next to 5.8 (launcher build, its own folder) | It installs on this MSI | ~78 GB (guess) + download space (unknown) | No | **License heads-up** (below) |
| 5 | Pause Sapling the way the news does, then open a blank template in 5.9. Check the zen folder; if it changed, put the backup back that same day | 5.9 runs on our 8 GB card, and the news is safe the next morning | +5-15 GB of caches (guess); ~1 session | No | No |
| 6 | Claude Code drives the editor through Unreal MCP (the plug that lets an AI work inside Unreal; we use the terminal route): build a small set, add a camera cut, start a render | An AI can build and render a scene on its own | Small (not estimated) | No | No. The terminal route has no approve button. The editor's Assistant panel needs a click on Allow, so we skip it |
| 7 | News copy test: copy the news project and run one segment of a past day in 5.9 | Our scripts survive the Python change (3.11 to 3.13); Joe's lip sync still works; speed and look compared with 5.8 Fast | Copy size unknown (not estimated) | No | No |
| 8 | Browser build: first check whether our launcher install can build for the web at all. Then install Emscripten 6.0.10, make Epic's Third Person template, package a release (~15 min per Epic) and test in Chrome on the MSI | The browser target works from our install | Emscripten size unknown; ~1 AI session | No | No. **Linking GitHub to Epic is NOT needed:** 5.9's source code is public |
| 9 | iPhone test: host the build on a heartbeatobservatory.com subdomain with the special settings it needs, then you open it | It runs on the phone you actually use | The game file is 140 MB (26 MB compressed). Too big for Cloudflare Pages as is | n/a | **Yes:** one tap on your iPhone, and it needs iOS 27 |

**Disk plan.** Clear the clearly safe items first:
1. uv download cache, 6.48 GB. It downloads itself again. Clear it when uv isn't busy.
2. UE 5.6, 25.76 GB. Only after the Tessera owner says yes, and remove it through the Epic launcher's Uninstall, not by deleting the folder.
3. hb-vision .venv, 5.64 GB, after its one README line.
4. Old Playwright browsers no longer in use, part of 2.55 GB.

That's about 40 GB. We still need another 10-25 GB from the "check first" list, and each item needs its owner's yes:
- Old news-day voices and pictures, 7.5 GB, but only after the finished shows are copied off the MSI.
- Old episode frames in Renders, 23.9 GB.
- Docker, 11.2 GB.
- The older Unity install, 11.55 GB.

**The iPhone question, honestly:**
- Epic says the browser build can run on iPhone with iOS 27. It runs on one processor thread there, and on iOS 26 test builds can run out of memory at startup.
- Phones get Unreal's simplest drawing mode: no Nanite, no virtual shadow maps, no hardware ray tracing. Lumen is probably missing too (not established).
- So a 5.9 world in iPhone Safari would look like a phone game, not like the news show.
- Sound only starts after a tap, and phone testing needs real HTTPS.
- Which iOS your phone runs: not established.
- The news itself needs none of this. It's a video, and iPhone Safari already plays it.

**Heads-up that's yours:** installing 5.9 means accepting Epic's new license (updated 12/10). It says you are responsible for whatever an AI does in Unreal under your license, as if you did it. Your standing rule lets an AI accept terms; I'm flagging it because of that line. On the plus side, no seats are needed while the company is under $10M a year, and rendered videos never owe royalties.

## C) What 5.9 could change for the news, and what stays
**Could change (none of it tested on our machine):**
- **Claude Code inside Unreal:** it could build or fix the studio, look at screenshots and set up and start renders. Limits:
  - one action at a time, about 2 minutes per call;
  - it has no password, so any program on the MSI could use it while it's on. Turn it on only during tests.
- **MetaHuman Animator, fully scriptable:** every step can now be run by Python or an AI, from audio, video or depth. Joe uses the audio path today; 5.9 makes new characters' faces scriptable from start to finish.
- **Body motion from a text description** (GaiA, experimental) could give the anchors gestures. Today Joe has no body motion in the show, and his head movement is off because it tears his neck seam.
- **Render memory stats,** plus a snapshot when a render runs out of video memory. Useful on our 8 GB card.
- **Direct MP4 output** might skip the 50-60 GB of daily frames. Whether our encode and short-cut steps accept it is not established.
- **Unreal Canvas** makes pictures, video and 3D props inside the editor using our own API keys. Our card just meets its 8 GB minimum.

**Stays the same:**
- Writer, voices, plan, encode, upload and site playback.
- The news stays on 5.8.3 until a copy passes the side-by-side test.
- Same graphics card, same morning hours, Fast mode.
- Vex stays simple.
- Python moves from 3.11.8 (the news log shows it) to 3.13 in 5.9, so all three news scripts need checking before any switch.
- No royalties on news videos.
- The browser target doesn't touch the news at all.

## D) Not established
- How big 5.9 is, which parts are optional, and how much space the download needs.
- Whether our Windows launcher install can build for the web. Epic's headline and its own docs disagree.
- Whether 5.9 swaps the shared zen helper, and whether 5.8 still works afterward.
- Whether the Epic launcher is still signed in. Whether a script can pre-click the Assistant panel's Allow.
- How 5.9 runs on our 8 GB card. Whether the news's old render-queue Python calls still work in 5.9.
- Lumen in the web build. Desktop Safari and Firefox. Whether the early web bugs are fixed (a crash above 2 GB of memory, no Bink video).
- Your iPhone's iOS version.
- Whether grants count toward Epic's $10M line. How Epic treats AIs acting with no human user.
- For HB Render:
  - whether the newsroom set loads and looks right;
  - how long one newsroom frame takes (all speeds above come from other scenes);
  - skin and hair quality;
  - whether the /render/ page is still live (not checked today).
- For the news:
  - what Fast mode costs in picture quality;
  - whether Lumen is used;
  - whether Joe's body idles on its own;
  - how fast the lip-sync folder grows.

**Next thing:** the zero-risk 5.9 prep (steps 1 and 2). First step: copy the shared zen folder (`AppData\Local\UnrealEngine\Common\Zen\Install`) as a backup, then read the Epic launcher's sign-in state and the size it lists for 5.9.

---

## Appendix

**A1. HB Render facts (checked 12/11, read-only)**
- **How it draws:** a WebGPU path tracer with its own BVH, so it doesn't use the card's RT cores. It runs in a browser tab, or headless through Playwright + Chromium.
- **Not real time:** 720p at 4 samples takes 363 ms a frame; real time needs 42 ms. There is no interactive camera.
- **Has:**
  - rect, disc, sphere, point, spot, window and mesh lights, plus sky-image lighting;
  - shadow rays, glass and water with Fresnel, photon caustics, depth of field;
  - its own denoiser, ACES tone map, auto-exposure and a firefly clamp.
- **Materials:** metallic-roughness, transmission, sheen, clearcoat, emission, normal maps, alpha cutouts and Poly Haven "look" words. All textures are resampled into one 2048 texture array.
- **Missing (grep of tracer.wgsl and the NOTES):**
  - volumetrics (fog, smoke, mist), subsurface scattering, hair, motion blur, temporal denoising;
  - skinned meshes: src/gltf.js reads only POSITION, NORMAL and TEXCOORD_0;
  - facial animation, audio, object keyframes in the scene language, and cuts between shots.
- `tools/anything-writer.mjs` line 65: people and animals cannot be rendered.
- **hb-core (separate repo, runs on CPU):**
  - has skeletons, linear-blend and dual-quaternion skinning, morph targets, clips, blending, a state machine, retargeting, IK, foot planting, a walk/run controller, MediaPipe pose import, ragdoll, and XPBD cloth, garments and hair strands;
  - facial rigs and visemes are NOT done (`PROGRESS-animation.md` line 40);
  - there's no bridge to HB Render for skinned meshes; `world-to-scene.mjs` handles only meshes and rigid bodies.
- **AI scene writing is proven:** a JSON scene language, an AI writer checked against the asset catalog, the owner lane, and Vex's 300-object room (11/25).
- **MCP server 0.5.0:** 7 tools, stills only, local stdio only, one GPU job at a time, refuses work 02:45-07:30.
- **Tests:** 3 CPU scripts all pass (12/11). There are no render regression tests.
- **Fragile:** the headless runs depend on a Playwright copy inside `C:/Users/lilli/.codex/runtime/unfinished-island/node_modules/playwright`.
- **Best outputs:**
  - `out/bottle-sand-r2.png` is the most photo-like;
  - bedroom-r4 is grainy;
  - the cabin looks game-like;
  - vex-dusk-study-v3 is 640x480 with colored specks.
- Nothing new has been rendered since 11/25.

**A2. Speed math**
- **Unreal Fast, 12/11:** 37,355 frames in 49.6 min, about 12.5 frames/s, or about 0.08 s per frame.
- **HB Render** at the same pixel count (1080x1920):
  - 3.1 s per frame (cabin, 16 samples);
  - 9.1 s per frame (water, 48 samples);
  - 4.4 s per frame at 720p with 48 samples;
  - fastest: 0.31 s per frame on a simple shelf-break scene.
- **Full show:** 37,355 x 3 s = about 31 h; x 9 s = about 93 h.
  - Even at the 0.31 s simple-scene speed it's about 3.2 h, roughly 3x Unreal's whole morning run.
- **3-minute episode** (4,320 frames): 3.6 to 11 h.

**A3. Missing pieces, smallest first (AI time, estimates)**
- (a) Voice into the mp4: under 1 h. The news encode step already does this.
- (b) Shot list with cuts: about 1 session.
- (c) A skinned person in a clip: 1-2 sessions. Bake hb-core skinning into per-frame meshes, starting with person.glb.
- (d) Lip sync, blinks and eye look: 2-4 sessions.
- (e) Skin and hair, first try: 2-4 sessions; quality unknown.
- Crude stylized total: 8-15 sessions.

**A4. How 5.9 could hurt the news (verified in code)**
1. `run_rendered_news.ps1` line 55 waits up to 1 h if any UnrealEditor is running, then goes ahead anyway.
2. Lines 72 and 180: two Unreals, or Unreal plus Sapling, on the 8 GB card froze both.
3. The news script force-stops every zenserver (lines 103-104, 119, 128, 135, 155, 165, 171, 191).
4. All Unreal versions share one zen at `AppData\Local\UnrealEngine\Common\Zen\Install`.
   - In 5.8's source (`ZenServerInterface.cpp` around lines 3953-3975), an engine with a newer zen shuts down the shared one and copies its own over it.
   - Whether 5.9 does that: not established.
5. "HB News GPU Guard" (2:38 AM): the news owns the card 2:40-7:30 AM, and retries can run to noon (line 186).
- The news is pinned to 5.8.3 by two settings. Leave both as they are:
  - the UE_5.8 path in `run_rendered_news.ps1` (line 27);
  - `EngineAssociation 5.8` in `NecklaceFilm.uproject`.
- The 11/30 timeline note says never use the 5.9 Preview for the news.

**A5. Space math** (5.9 assumed to be 78 GB, not established)

| Plan | Free afterward |
|---|---|
| 5.9 added, nothing removed | ~49 GB, not safe |
| 5.6 removed, then 5.9 added | ~75 GB, still under both lines |
| Also skip the Linux, Android and iOS targets (if allowed) | ~87 GB, at the edge |
| First project opened in 5.9 | 5-15 GB more for caches (guess) |

- **The lines:** the news needs 86 GB at its peak; the 2 AM guard keeps 100 GB.
- Free space shrinks about 1 GB a day.

**Check-first list (each needs its owner):**
- `necklace-unreal\NewsAudio`: 7.54 GB measured. `disk-plan.md` estimates about 23 GB of old-day pieces. Copy the `Saved\MovieRenders\Ep_*.mp4` shows off the MSI first.
- `C:\Users\lilli\Renders`: 23.91 GB. Needs a DONE-OLD line for each.
- Hunyuan3D-2mini + rembg: about 8 GB (Fourth Piece owner).
- Docker: 11.2 GB.
- Unity 6000.4.9f1: 11.55 GB (games lead).
- Website worktrees: several GB.
- TV making-of folders: 2.09 GB.

**Never touch:**
- UE_5.8;
- necklace-unreal;
- `Saved\MovieRenders` (7.66 GB);
- `Common\Zen` (8.33 GB), `Common\DerivedDataCache` (7.71 GB), `NVIDIA\DXCache` (1.91 GB);
- `Temp\claude` (5.33 GB);
- UE_5.8 `Engine\Intermediate` (9.6 GB).

G: (Google Drive) is no help: it mirrors C: and syncs to the cloud.

**A6. Browser build facts (Epic, read 12/11)**
- **Status:** experimental, built on WebAssembly + WebGPU.
- **Drawing modes:** desktop GPUs get "mobile deferred", phones get "mobile forward". Full desktop deferred is "under investigation".
- **Not supported:** Nanite, virtual shadow maps, hardware ray tracing.
- **Browsers:** minimums are iOS 27 and Chromium 133. Chrome is the reference browser.
- **On iPhone:** single-threaded, use Shipping builds. Memory is capped at 4 GB because Safari and iOS lack Memory64. Most phones need a second ASTC texture set; only recent iPhones can use BC. A "Mobile Devices" setting can be Warn, Block or Allow.
- **Network and sound:** no raw sockets; multiplayer goes through a WebSocket relay to a native server. Sound starts after a click or key. Phone tests need trusted HTTPS.
- **Hosting:**
  - the Third Person template's `.wasm` is 140 MB, or 26 MB as Brotli;
  - Cloudflare Pages takes files up to 25 MiB;
  - itch.io allows 500 MB total and 200 MB per file;
  - the server must send COOP same-origin, COEP require-corp and CORP same-origin, answer byte ranges with 206, and not compress on the fly;
  - `deploy.py`'s "r2worker" host type only writes a plan; it never uploads.
- **Needs:**
  - Emscripten SDK exactly 6.0.10 (not installed here);
  - Git (present);
  - VS Build Tools 2022 17.14 with MSVC 14.44 (present, meets the minimum);
  - Python 3.8 or newer;
  - a C++ project.
- **Launcher or source build?** The news post says a source build is required. The packaging doc says the Windows Launcher build works from Preview 1 on.
  - The cheap test: `RunUAT.bat Turnkey -command=VerifySdk -platform=Wasm`.
  - The source repo, github.com/UnrealEngine/UnrealEngine, is public, about a 6 GB download, and needs no account linking for 5.9.
  - Forum users (not Epic) report 160-400 GB for a full source build, which won't fit.

**A7. Unreal MCP and the Assistant panel**
- **Where it runs:** inside the editor at `http://127.0.0.1:8000/mcp` (Streamable HTTP or SSE), auto-start on.
- **Setup:** enable the "All Toolsets" plugin (off by default). "Generate Client Config" writes `.mcp.json` (Claude Code is the default) to the project root for Launcher builds.
- **Tools offered:** 4 search tools first, then call_tool.
- **What it covers:** actors, Blueprints, materials, Sequencer, profiling, automation tests, viewport screenshots, starting renders, and the Fab toolset.
- **Limits:** calls run one at a time on the game thread. Claude Code waits about 120 s per call; send a progressToken or split long work. Use `-ModelContextProtocolPort=N` to run several editors.
- **No authentication:** any local process or localhost page can call it.
- **Assistant panel:**
  - starts Claude Code through the third-party npm adapter `@agentclientprotocol/claude-agent-acp`, using our own account;
  - shows an Allow prompt on first run in each project, stored under `HKCU\Software\Epic Games\Unreal Engine\AIAssistant\ApprovedAgentCommands`;
  - Manual mode can hang.

**A8. Epic license (full text dated 12/10/2026)**
- AI agents may use the license, the user is responsible for them, and they need no seats of their own.
- No seats needed under $10M gross revenue in the last 12 months; advances and funds raised count. Rendered video and images never need seats.
- News renders are "Linear Products": no royalties.
- Browser worlds are "Royalty Products":
  - 5% after the first $1M lifetime per product;
  - none in a quarter under $10k;
  - ads and sponsorships count as revenue;
  - file a release form at unrealengine.com/release before one earns money.
- Engine code can be published but not relicensed (so not CC0). Our own code can be CC0.
- If others build or run products on our servers with the engine, that revenue counts as ours.
- Older engine versions keep their older terms.

**A9. Machine**
- **Graphics:** RTX 4060 Laptop with 8,188 MiB of video memory, driver 595.79.
- **Processor and memory:** i9-14900HX capped at 4.6 GHz; 31.7 GB RAM.
- **Disk:** C: is 1 TB with 126.8 GB free. No external drive is plugged in.
- **Unreal installs:**
  - UE_5.8 (5.8.3), 78.06 GB;
  - UE_5.6 (5.6.1), 25.76 GB, still used by `TesseraUE` and `tessera-worldkit`;
  - Epic Launcher 1.3.155.0, not running.

**A10. Sources**
- **HB Render:**
  - `C:/Users/lilli/Projects/hb-render/README.md`
  - `out/NOTES.md`
  - `src/gltf.js`
  - `tools/clip.mjs`
  - `tools/anything-writer.mjs`
  - `mcp/server.mjs`
- **hb-core:**
  - `C:/Users/lilli/Projects/hb-core/PROGRESS-animation.md`
  - `C:/Users/lilli/Projects/hb-core/libraries/animation/skinning.js`
- **News pipeline:**
  - `C:\Users\lilli\AI-Shared\projects\news-show\pipeline\run_rendered_news.ps1`
  - `C:\Users\lilli\AI-Shared\projects\news-show\rendered-runs.log`
  - `C:\Users\lilli\Projects\necklace-unreal\` (`episode_render.py`, `news_studio.py`, `lipsync_line.py`)
- **MSI:**
  - `C:\Users\lilli\AI-Shared\state\disk-plan.md`
  - `C:\Users\lilli\AI-Shared\state\timeline.md`
- **Epic:**
  - unrealengine.com/news/unreal-engine-5-9-is-now-available
  - unrealengine.com/eula/unrealengine
  - dev.epicgames.com docs: 5.9 release notes, WebAssembly packaging, Unreal MCP, Unreal Assistant, Canvas, MetaHuman scripting, source code

---

## Checker's corrections and confirmations (Sonnet skeptic, 2:24 PM)

**Corrections**

1. **HB Render speeds and the "31 to 93 GPU hours" figure are shaky.**
   - **Claim:** the report puts one HB Render frame at 3 to 9 s, so a full show costs 31 to 93 GPU hours.
   - **What I saw:** `out/NOTES.md` lines 37, 42 and 87 give 4.4 to 6.2 s per frame. Those are physics clips: water, a sand footprint, a bottle. I could not find the "3.1 s cabin, 16 samples" or "9.1 s water, 48 samples" figures in README or NOTES. I did not search the per-render stats files for them.
   - **Why it matters:** `_water-v7-preview.stats.json` shows the 9 to 14 s frames are mostly per-frame simulation and BVH rebuild: 1.1 to 1.9M triangles, 3 to 8 s of BVH build, up to 6 s of caustics. The trace itself was about 0.15 to 0.25 s at 360x640.
   - **Correction:** a static newsroom with camera moves would not rebuild the BVH each frame. The 31 to 93 hour range is the wrong basis, and its direction is unknown until someone times a real newsroom frame.
   - **Still true:** HB Render is not real time. README measures 363 ms per frame at 720p and 4 samples. It is still much slower than Unreal's roughly 0.08 s Fast mode, which the report took from the news run log and I did not re-check.
   - **Fix:** say "newsroom frame time not established" and drop the specific hours.

2. **The browser target may not need a C++ project.** The report says it needs "a C++ project".
   - Wccftech says Preview 2 brought browser support to Blueprint-only projects.
   - Other outlets still say source build plus C++.
   - Epic's page returned 403 to me, so I could not settle it.
   - The report's "launcher or source build" doubt is fair, but the C++ line should be marked NOT ESTABLISHED.

3. **"Emscripten 6.0.10", "iOS 27" and "Chromium 133" are corroborated, but only by secondary sources.** Search results quote the release notes; I did not read them directly. Nanite, virtual shadow maps and hardware ray tracing being unsupported is also corroborated. I did not check the Python 3.13 claim or the 140 MB wasm figure.

4. **The "news hours" wording for the HB Render refusal window is a bit off.**
   - `mcp/config.json` has `busyWindows [["02:45","07:30"]]`, and README line 142 says clips share the same curfew.
   - Reserving 2:45 to 7:30 for the news is a reasonable reading, but the config does not say that. The window is a config value that could be changed. The report says it needs a "rule change", which is fair.

5. **The MCP "stills only" claim needs a qualifier.** The MCP server does enforce the curfew. Clips come from `tools/clip.mjs`, a separate tool that uses Playwright from the Codex runtime path, so the "fragile Playwright" point stands.

6. **The two-Unreals freeze is only partly supported.**
   - `run_rendered_news.ps1` line 72 documents Sapling plus Unreal freezing the 8 GB card.
   - Line 181 documents avoiding a second Unreal.
   - So Sapling plus Unreal is verified. Two Unreals freezing has only a comment behind it.
   - A 5.9 editor on the card would add a third load, which is still a real risk.

7. **Disk figures are slightly stale, with no real change to the plan.**
   - Free space is 126.6 GB now (the report says 127 GB).
   - `state/disk-plan.md` confirms 126.8 GB, 86 GB needed, a 100 GB guard and a loss of about 1 GB a day.
   - I did not get a size for UE_5.8 or UE_5.6; the `du` timed out.
   - So 78 GB and 25.8 GB are unverified by me.
   - The report's "5.9 is about 78 GB" is a guess, and it is labelled as one.
   - The "never touch" list, the "safe to free" items, Docker, Unity and Renders were not re-checked.

**Pass items I confirmed**
- **Editor wait:** line 55 waits up to 1 hour if `UnrealEditor` is running, then goes ahead anyway.
- **Zen shutdown:** the news script force-stops `zenserver` at lines 103-104, 119, 128, 135, 155, 165, 171 and 191.
- **Zen folder:** `AppData\Local\UnrealEngine\Common\Zen\Install` exists. 5.9 swapping the shared zen helper is correctly marked NOT ESTABLISHED.
- **Sapling yield:** the news script pauses Sapling through `gpu_yield.py`, as the report describes.
- **Pinned to 5.8:** `$UE` is the UE_5.8 path at line 27, and `EngineAssociation` is `5.8` in `NecklaceFilm.uproject`.
- **Install side-by-side:** only `UE_5.6` and `UE_5.8` are installed under `Program Files\Epic Games`. The 11/30 timeline says never use the 5.9 Preview for the news.
- **Skinned meshes:** `src/gltf.js` reads only POSITION, NORMAL and TEXCOORD_0 (lines 132-135), so HB Render cannot do skinned meshes.
- **No fog or people:** `anything-writer.mjs` line 65 says fog, mist, smoke, fire, rain, people and animals cannot be rendered, and NOTES says volumetrics are not built.
- **Bloom and grain:** no bloom shows up in the tracer or the other source files I searched. The "grain" hits are sand-grain normal tilt, not film grain.
- **Free space:** 126.6 GB free on C: matches the report.
- **Timeline:** the 12/11 2:08 PM decision line exists. Nothing in the report requires Jaron's login or links, apart from the iPhone tap and the launcher sign-in, which it flags.

**Safety notes**
- Step 4 (installing 5.9 beside 5.8) is the first step that can hurt the news, because of the editor wait, the zen swap and the disk guard. The report is right that it needs the safe window, a zen backup and a disk check first.
- I changed nothing, installed nothing and did not open any key file.
