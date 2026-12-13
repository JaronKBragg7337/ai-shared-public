# HB Render step-up: what the X posts have that we don't, and a relay for two flagship AIs

**Fri 12/11/2026, about 9:45 PM.** Written read-only: nothing rendered, nothing started, no graphics card used.
Built from today's HB Render map, today's X-reference notes, the 12/11 report
(`projects/strategy/2026-12-11-ue59-and-hbrender/REPORT.md`) and a fresh look at the code and two stills.
For Jaron, and for the two builders: **Fable 5.2** (Anthropic) and **GPT-6.3 Astra** (OpenAI), working **together**.

**The "fix it first" job is done.** The Necklace trim landed 12/10 (master 63d1120, checker passed, hb-core 200/200 and
proof 44/44 unchanged). Two small leftovers from it remain: an overlay line that gives the wrong number, and old script
flag names (item 8 below). So the engine is clear to work on again.

---

## 1. Warnings first

- **The graphics card belongs to the news from 2:38 AM to 8 AM. No rendering in that window.**
  - HB Render's own lock only refuses 2:45-7:30 AM (`tools/gpu-lock.mjs`), so the builders must watch the wider window themselves.
  - On a bad day the news retries until noon. Before any morning render, check that the day's news is live and that no
    Unreal editor is running.
  - Never use the `--ignore-curfew` flag (`tools/render.mjs` line 27; `tools/clip.mjs` lines 50 and 104 have it too).
  - Never set `HB_GPU_STOP_MINUTE` either: it moves the lock's own curfew start (default 2:45 AM).
- **One job on the graphics card at a time.**
  - The lock file (`C:/Users/lilli/Projects/hb-vision/gpu.lock`) only covers HB Render and hb-vision.
  - Sapling and Unreal don't use that lock. Check `nvidia-smi` first; if anything else big is on the card, wait. Never stop it.
  - Never point the lock somewhere else (the `HB_GPU_LOCK` setting). That would let two jobs share the card, and two jobs on our 8 GB card have frozen before.
- **No new spend.**
  - No RunPod and no paid APIs. That means no World Labs or fal (the Image-Blaster route) and no TRELLIS text-to-3D.
  - Don't call the scene writer or the owner worker (they call a paid model and read the request queue).
  - Free CC0 assets (Poly Haven, Kenney) are fine. Credit them in `ASSETS.md`.
- **Usage meters.**
  - GPT-6.3 Astra used about 43 points of the Codex 5-hour window in one 20-minute build today (bunker run, 5:10 PM).
    A longer round can hit the limit partway, so it must commit after every item.
  - Fable building drew about 25% of the shared 5-hour session per hour (11/19).
  - Codex was at 88% of its 5-hour window at 6:46 PM (timeline), with the window due to reset about 9:37 PM. Read the meter again before Round B starts; do not assume it is fresh.
  - Check both meters before each round. At 70-80% of the week, check in with Jaron first.
- **Process safety.** Each builder stops only the process IDs it started itself. Never stop anything by name: the news,
  Sapling, The Cosmos server and the render worker all run node, python or Chrome too.
- **Don't touch:**
  - `master` (work happens on a branch);
  - the `hb-render-broadside` worktree (the paused 12/6 ship test, Jaron's to restart);
  - the hb-core repo;
  - the water event logs (`out/*.history.jsonl`, `src/history.js`), because hb-core's proof reads them from the master copy;
  - the site's hidden `lab/necklace/` copy.
- **Fog will make frames slower.** Every new effect stays off unless a scene asks for it, so old scenes keep their look and speed.
- **Timing tonight.** It is Friday about 9:45 PM. If Round A starts tonight, its last render must finish before 2:38 AM.
- Never read `.env`, key files or `~/.secrets`.

---

## 2. What the posts have that HB Render doesn't (yet)

"Has / partly / no" is checked against the code today. Every "what it would take" is an **estimate**: none of it has been built or timed.

| Quality | Which posts show it | HB Render today | What it would take (estimate) |
|---|---|---|---|
| **Haze or fog you can see light in** (beams, glow in the air) | Forest (akella), swamp (MabraX), night road, rainy gas station | **No.** No fog, haze or volume anywhere in `src/` (searched today). The writer's prompt says fog can't be rendered (`tools/anything-writer.mjs` line 65). | Even fog plus fog that thins with height, inside the tracer (`src/tracer.wgsl`), set by a new scene key. Light through a window then shows as a beam. **1-2 AI sessions.** Frames get slower when it's on; by how much is not established. |
| **One strong warm light against cool dark** | Forest, glitter face, snow cabin, whiskey glass, night road | **Partly.** All the lights exist: rect, disc, point, sphere, spot, window portal, mesh light, sky image (`src/scene.js` line 558). The Vex dusk room shows the mood. But a room with many bulbs is grainy, because each bounce picks a light at random with equal odds (`tracer.wgsl` 772-776). | Pick brighter, closer lights more often: **under 1 session.** A full "light tree": 1-2 sessions. |
| **Glow around bright lights** (bloom) | Night racer tail lights, gas station lamps, backlit leaves, cabin stove | **No.** The finishing step is only grain clean-up, exposure, film curve and colour encoding (`src/post.wgsl` lines 1-2). | A glow pass in `post.wgsl` (blur the brightest parts, add them back): **under 1 session**, a few milliseconds per frame. |
| **One colour mood** (teal forest, sepia swamp, amber glass, cold night) | Forest, swamp, whiskey glass, night road | **No.** Only the film curve (`post.wgsl` line 86). | Colour balance, tint, contrast, saturation, darker corners (vignette) and fine film grain, as scene keys: **under 1 session.** |
| **Real, worn surfaces** (nothing looks plastic) | Crawlspace, snow cabin, the ground under the cloth, glitter face | **Partly.** There are real scanned texture sets (picked by a "look" word), surface bumps and wetness. But every texture is squeezed to 2048 pixels (README line 279), so things blur up close. Rooms have one flat texture per room (NOTES round 10 says "one texture per room"). The owner bedroom's walls read as moss: confirmed by looking at `out/owner-bedroom-r10.png`. The scene calls the wall "plaster", but the picture it loads is Poly Haven `plaster_brick_01`. | Texture size set in meters, sharper textures for close surfaces, and a light layer of grime or variation: **1-2 sessions.** Watch the 8 GB card's memory. |
| **Real-looking objects, not toys** | Every post | **Partly.** 663 scanned Poly Haven models are listed in the catalog, and 101 of them are furniture (`catalog/polyhaven.json`). Only 5 are downloaded into the repo (`assets/models`); the rest would be fetched from Poly Haven's site when a scene asks. The writer's rule sends furniture to Kenney, the toy-style kit (`anything-writer.mjs` line 65). The room is 6 bare boxes (9 when it has a window hole) with no trim (`src/procedural.js` 88-104). | Prefer Poly Haven furniture in rooms. Add baseboards, window frames, sills and door frames to the room maker: **1 session.** |
| **Tiny moving things** (dust, glitter, rain, sparks, debris) | Forest dust, glitter face, gas station rain, Ashen debris, swamp ripples | **Partly.** Water particles (up to about 152k), splash drops, ripples and replayed breaking pieces exist. No dust, rain or sparks. | Dust specks in light beams, after the fog is in: **small.** Rain: 1 session. |
| **Reflections, wet and shiny surfaces** | Swamp water, gas station, whiskey glass, tail lights | **Has.** Glossy reflections, mirror water, glass, wetness and clearcoat. The canoe lake is the proof. | Already strong. Wet-floor puddles: small (wetness exists). |
| **Camera effects** (blur, depth of field, framed shots) | Whiskey glass, night racer, forest | **Partly.** Depth of field, yes. No motion blur, and no cuts between cameras (one clip = one camera path). | Motion blur for clips: 1 session. Cuts: about 1 session (12/11 report). |
| **Captured from the real world** (splats, scans) | Crawlspace, glitter face, Image-Blaster | **No** inside the engine. A free local photo-to-3D pipeline exists outside it. Photographing real things (backlog L-31) waits on Jaron's go. | Drawing splats in a path tracer: **large.** Not for this run. |
| **Scale and detail count** | Ashen (4.4M triangles, 20,830 pieces), the forest | **Partly.** About 1.04M triangles in the bottle scene and 528k in the cabin. No reuse of one mesh many times (instancing). | Instancing: 1-2 sessions. Not needed for rooms. |
| **Fire and smoke** | Ashen, the cabin stove | **No.** hb-core has a smoke solver, but its output "has no renderer yet" (hb-core `PROGRESS-animation.md` line 69). | Once fog exists, reading hb-core's smoke grid: **1 session.** The ship test owns this. |
| **Open ocean, ships** | Ashen | **No.** Bottle water only. The broadside worktree has only a 3 KB geometry helper. | Large. Belongs to the paused broadside test. |
| **Cloth** | Gianluca Lomarco | **No** in HB Render. hb-core has cloth (`libraries/physics-soft`), but nothing connects it. | Bake the cloth into per-frame meshes the way the shelf break works: 1 session. |
| **People and faces** | Glitter face | **No.** The model loader reads only shape, normals and one texture layout (`src/gltf.js` 132-135), so no skinned bodies. | 8-15 sessions for crude stylized people (12/11 report). Far off. |
| **Honest speed shown** | Night racer (47 FPS on screen) | **Partly.** Every render writes `renderSeconds` and `msPerSample` to a stats file, but nothing shows it on the picture or the page. | A caption line on every before/after sheet ("12 s on one laptop graphics card"): **minutes.** |
| **(Our next use) Tap an object and know what it is** | Not from the posts: Jaron's growing-world idea | **No.** `flattenMeshes` (`src/mesh.js` 263-284) drops object names. The tracer stores only a material number. No object-number picture. Nothing in the scene format says "door" or "cup". **New catch:** the tree that speeds up the tracing re-orders the triangles (`src/bvh.js` lines 2-3, 112-118), so the map's "triangle range to object" table would point at the wrong objects. | Store each triangle's object number in a slot that is unused today (the 4th value of corners 2 and 3 in `flattenMeshes`). It then moves with the triangle. Add an object-number output picture plus a small list (number -> name -> kind), and a `kind` field (door, cup, window...) in the scene format. **About 1 session.** |

**What the posts repeat most** (from the references note): haze with visible light; one warm light against cool dark;
real, worn surfaces; tiny moving things; reflections; one colour mood; camera effects.
Of those, **we already have reflections and the warm-light physics**. **Haze, glow, colour mood and worn surfaces are the
missing ones**, and they are mostly cheap.

---

## 3. Step it up, ranked (biggest visible gain per effort, best first)

Rooms come first, because the next use is tapping an object in a room.

1. **Clean, sharp room pictures** (finishes the open fix L-29, part 1: "brighter, cleaner interiors").
   - Find and remove the red specks in the Vex dusk room. Their cause is not established.
   - Pick brighter, closer lights more often, so rooms with many bulbs stop speckling.
   - Render rooms at full size (the Vex room is only 640x480 today).
   - *Why first:* every room shot gets better, and it is small (estimate: under 1 session).
2. **Camera finish: glow, colour mood, darker corners, fine grain** (in `post.wgsl`, as scene keys).
   - Cheap, and it is the difference between "render" and "photo" in most of the posts.
   - Estimate: under 1 session.
3. **Haze that shows light**: fog in the tracer, plus fog that thins with height, so window light becomes a beam and lamps glow in the air.
   - The quality the posts repeat most.
   - Off unless a scene asks for it.
   - Estimate: 1-2 sessions. Its speed cost must be measured and written down.
4. **Room surfaces that read real**:
   - texture size in meters;
   - sharper textures up close (not everything squeezed to 2048);
   - the right wall material (plaster, not moss);
   - baseboards, window frames, sills and a door frame in the room maker;
   - a light layer of wear.
   - Estimate: 1-2 sessions.
5. **Real furniture instead of toy boxes** (finishes L-29, part 2).
   - Change the writer rule at `anything-writer.mjs` line 65 so rooms prefer the 101 Poly Haven furniture models over Kenney.
   - Swap the furniture in the saved test rooms. This is done by editing files: no writer calls, no spend.
   - Check sizes and drop-to-ground.
   - Estimate: 1 session.
6. **Tap groundwork**: object number per triangle (stored in the slot that moves with the triangle), an object-number picture plus a list, and a `kind` field in the scene format.
   - It adds no visible gain by itself, but it is what the next use needs.
   - Estimate: about 1 session.
7. **Dust specks in the light beams** (after item 3). Small, and it makes the air feel alive (forest post).
8. **Small leftovers** (minutes each):
   - In `web/index.html`, the saved history header says "1 in 10 particles traced" (line 148: `trackMod: o.trackMod || 10`), but the recorder
     a few lines later traces 1 in 25 (line 157). The overlay reads the header number (`src/trails-overlay.js` line 49), so it draws marks for the wrong set. The test-probe lines (238-239) disagree the same way (header 20, recorder 25). Fix: make the header use the same number the recorder uses.
   - `run-water-v6*.sh` still use the old `--necklace` flag name (it still works: `clip.mjs` accepts both, so this is tidiness, not a bug).
   - The `/render/` page title still says "hb-render phone test" (L-27). That page is `web/phone-test.html` (the publish step copies it to `/render/`); `web/index.html` is a different page whose title is just "hb-render". Fix it in `phone-test.html`, and the orchestrator republishes after the merge.
   - Add a speed caption to every before/after sheet.

**Not in this run, on purpose:**
- ocean, ships, fire and smoke (the paused broadside test);
- people and faces (far off);
- splats and photo capture (L-31 waits on Jaron's go);
- cloth;
- cuts and motion blur (they matter for clips and the news, not room stills).

---

## 4. The relay brief (ready to send; the same text goes to all three rounds)

> **HB Render step-up: a relay, not a contest.**
> You are one of two flagship AIs, Fable 5.2 (Anthropic) and GPT-6.3 Astra (OpenAI), improving one engine **together**.
> Round A (Fable) builds first. Round B (Astra) reviews A, fixes and builds the next items. Round C (Fable) reviews B, fixes and finishes.
> You read each other's work on purpose. Help the next round: leave it working code, clear notes and honest gaps.
>
> ### How this will be judged (read this before you start)
> 1. **Visible realism**: the before/after stills, looked at on a phone screen. Do the rooms look more like photos?
> 2. **Touches nobody asked for that add realism**: list each one in your note.
> 3. **Nothing broken**: every test below stays green, and old scenes look the same when the new effects are off.
> 4. **Speed not made worse**: the same scenes with the new effects off are no slower. With effects on, the cost is written down.
> 5. **Honest notes on what's not there yet**: what failed, what's rough, what you didn't get to. "Not established" is a fine answer.
>
> ### Dissect first (read `C:/Users/lilli/AI-Shared/projects/strategy/BRIEF-TEMPLATE.md`)
> ```
> Borrowing from: the X posts Jaron saw (sunlit forest, foggy swamp, night racer, glitter face, crawlspace,
>   Image-Blaster, "Ashen", rainy gas station) and our own Turkey Trouble look recipe.
> TAKE (the spicy piece): how light and air make a picture feel real: haze that shows light, one warm light against cool
>   dark, one colour mood, glow around bright things, worn surfaces. Done physically, in our own path tracer.
> LEAVE BEHIND (the weight): their engines and real-time tricks; their subjects (forest, swamp, cars, ships); their paid
>   services (World Labs, fal); the Ashen ship scope; any Necklace names or story.
> ANALOGY ONLY: "Ashen" shows that one-GPU, code-made scenes draw a crowd. The crawlspace is the bar for "looks like a real place".
> Rejected: fake light cones made of flat planes (our tracer can do the real thing, and fakes break when the camera moves);
>   splats, people, ocean, fire and cloth in this run (too big, or owned by another test).
> Look-alikes tried: write down any you looked at, "just to know what's possible" (for example Blender Cycles fog and glow
>   via tools/blender_yardstick.py on the CPU only, Three.js fog and bloom, Unreal height fog).
> ```
> Name new things for what they do (haze, glow, mood, trim), not after a post or a person.
>
> ### Where you work
> - Repo: `C:/Users/lilli/Projects/hb-render` (local only, no remote). **Never commit to `master`.**
> - Your worktree: `C:/Users/lilli/Projects/hb-render-stepup`, branch `step-up-2026-12-11`. The orchestrator makes it
>   once with `git -C C:/Users/lilli/Projects/hb-render worktree add C:/Users/lilli/Projects/hb-render-stepup -b step-up-2026-12-11 master`.
>   Only part of the assets are in git (hbcore, Kenney, 5 Poly Haven models, a few textures). The two owner scenes
>   (`_owner-bedroom`, `_owner-restaurant`) load 19 and 70 Poly Haven textures and models from the internet (dl.polyhaven.org) at render time, so a
>   builder with no network access can't render them. Vex, bedroom, bottle-sand and cabin-v2 use local files only. If the network is blocked,
>   say so in your note; the orchestrator renders those two.
> - Commit after every item, in small steps with plain messages. If you run out of usage, the next round picks up from your last commit.
> - Everything you make goes in `out/step-up/` in the worktree:
>   - `before/`, `after-A/`, `after-B/`, `after-C/`;
>   - your note: `ROUND-A.md`, `ROUND-B.md` or `ROUND-C.md`.
> - The orchestrator (Claude, main seat) merges to master after Round C, if the checks pass. It also republishes `/render/` if
>   the web files changed, and sends the final sheet to Jaron's phone. You don't merge.
> - **Don't touch:**
>   - `master`;
>   - the `hb-render-broadside` worktree;
>   - the hb-core repo;
>   - `src/history.js` and `out/*.history.jsonl` (hb-core's proof reads them);
>   - the site repo.
>
> ### The graphics card and the clock
> - **Render only between 8 AM and 2:38 AM.** From 2:38 AM to 8 AM the card belongs to the nightly news.
>   - HB Render's lock only blocks 2:45-7:30 AM, so watch the wider window yourself.
>   - Before a morning render, make sure today's news is live (it can retry until noon) and no `UnrealEditor` is running.
>   - Never use `--ignore-curfew`.
> - **One job on the card at a time.**
>   - `tools/render.mjs` takes the shared lock (`C:/Users/lilli/Projects/hb-vision/gpu.lock`) and pauses itself above 85 C.
>   - Never change `HB_GPU_LOCK`.
>   - Before each batch, run `nvidia-smi`. If another big job is on the card (Sapling, Unreal, anything else), wait. Never stop it.
> - **Process safety:** stop only the process IDs you started yourself (a stuck render = your own node process and its own
>   Chromium child). Never stop anything by name.
> - **Don't start:**
>   - `tools/serve.mjs`, `anything-server.mjs`, `owner-worker.mjs` or `mcp/server.mjs`;
>   - the scene writer (it calls a paid model);
>   - `publish-to-site.mjs`.
>
>   `render.mjs` runs its own short-lived local page server inside its process; that is fine.
> - **No new spend:**
>   - no RunPod and no paid APIs;
>   - free CC0 assets only (Poly Haven, Kenney), credited in `ASSETS.md`.
> - Never read `.env`, key files or `~/.secrets`.
> - If your sandbox can't reach the graphics card or can't write the lock file, don't work around it. Put the exact render
>   commands in your note, and the orchestrator runs them and drops the stills back into `out/step-up/` before the next round.
>
> ### The test scenes (the same set, size and samples every time)
> | Scene | Why it's in the set | Size, samples |
> |---|---|---|
> | `scenes/vex-dusk-study-v3.json` | Best room we have (300 objects); red specks | 1280x960, 256 |
> | `scenes/_owner-bedroom.json` | Weakest room: moss-looking walls, box furniture | 1280x720, 256 |
> | `scenes/_owner-restaurant.json` | Big room, six bulbs: tests light picking | 1280x720, 256 |
> | `scenes/bedroom.json` | Poly Haven bedroom with a daylight window | 1280x720, 256 |
> | `scenes/bottle-sand.json` | Our best frame: **must not get worse** | 1280x720, 256 |
> | `scenes/hbcore/cabin-v2.json` | Outdoors, looks like a game: haze test outside | 1280x720, 64 |
>
> - Command: `node tools/render.mjs <scene> --out out/step-up/<round>/<name>.png --width W --height H --samples S`.
>   Each render also writes a `.stats.json` with `renderSeconds` and `msPerSample`.
> - **Leave the original scene files unchanged.** New effects stay off unless a scene asks for them.
>   - Put copies with the new effects turned on in `scenes/step-up/`.
>   - After each round, render both the originals and the copies. Originals: same look, same speed (within about 5%, since
>     the card is shared; re-run once if it's over). Copies: the new look and its time cost.
> - **Before/after sheet for a phone:** one tall image per scene, before on top and after below. Put a plain label on each
>   ("before" / "after Round A") and the seconds per frame. Python with PIL works (`tools/comparison_sheet.py` shows the pattern).
>
> ### Tests that must stay green
> - In the worktree, every round:
>   `node tools/test-rigid-v7.mjs`, `node tools/test-water-film-v7.mjs`, `node tools/test-world-assets.mjs` (run from the
>   worktree root). All 3 passed 12/11.
> - hb-core (read-only; it reads the master copy of hb-render, so the orchestrator runs it before the merge and right after):
>   - In `C:/Users/lilli/Projects/hb-core`: `npm test` from PowerShell. In Git Bash use
>     `node --test --test-timeout=60000 "test/*.test.js" "libraries/**/test/*.test.js"`. Expected **200/200** (12/10).
>   - `node tools/prove.mjs`: expected **44/44** (12/10). The saved `PROOF-OUTPUT.txt` shows 43/43 from an older run.
>     Record today's count first; it must not drop. Takes about a minute and writes a temp folder.
> - There are no render tests yet. A small one that you add (for example: render the set small and compare average
>   brightness and speed with saved numbers) counts as an unrequested touch.
>
> ### Round A: Fable 5.2 (looks lead)
> 1. Before touching code, render the whole test set into `out/step-up/before/` and commit it.
> 2. **Clean, sharp rooms:**
>    - find the cause of the red specks in the Vex room, and fix that cause (not a blanket clamp);
>    - pick brighter, closer lights more often (today's equal-odds pick is in `src/tracer.wgsl` 772-776);
>    - rooms render at full size.
> 3. **Camera finish** in `src/post.wgsl`: glow around bright lights, colour mood (balance, tint, contrast, saturation),
>    darker corners and fine grain. Each one is a scene key, off by default.
> 4. **Haze that shows light**:
>    - even fog plus fog that thins with height, inside the tracer, set by a scene key, off by default;
>    - window light should show as a beam in `scenes/step-up/` copies of the bedroom and the Vex room;
>    - measure and write down the speed cost.
> 5. Render `after-A/`, run the tests, make the sheets, write `ROUND-A.md`.
>    If time or usage runs short, finish steps 2-3 properly and hand step 4 over in a clear state.
>
> ### Round B: GPT-6.3 Astra (reviewer, then builder)
> 1. Read `ROUND-A.md` and A's commits first. **Review:**
>    - With fog density 0, are pixels and speed the same as before?
>    - Is the fog's brightness physically sensible (no light made from nothing)?
>    - Does the glow wash out the picture? Any new specks, black pixels or NaNs?
>    - Did the old scenes stay the same?
>
>    Fix what you find. List each finding and fix in your note.
> 2. **Tap groundwork:**
>    - Store each triangle's object number in the slot that is free today: the 4th value of corners 2 and 3 in
>      `flattenMeshes`, `src/mesh.js` 263-284. **It must move with the triangle:** `src/bvh.js` 112-118 re-orders
>      triangles, so a separate range table would point at the wrong objects.
>    - Add an object-number output picture plus `ids.json` (number -> object name -> kind).
>    - Add an optional `kind` field (door, window, cup, chair...) to the scene format.
>    - Prove it: pick 5 pixels in a room still and show they name the right objects.
> 3. **Room surfaces that read real:**
>    - texture size in meters;
>    - sharper textures up close (not all squeezed to 2048; watch memory on the 8 GB card);
>    - plaster walls that look like plaster;
>    - baseboards, window frames, sills and a door frame in the room maker (`src/procedural.js` 88-104).
> 4. Render `after-B/`, run the tests, make the sheets, write `ROUND-B.md`.
>
> ### Round C: Fable 5.2 (reviewer, then finisher)
> 1. Read `ROUND-B.md` and B's commits. **Review:**
>    - Does the object-number picture line up with the still at the edges?
>    - Do the trims sit flush?
>    - Did the sharper textures cost too much memory or speed?
>
>    Fix what you find, and list it.
> 2. **Real furniture:**
>    - In `tools/anything-writer.mjs` line 65, rooms should prefer the 101 Poly Haven furniture models
>      (`catalog/polyhaven.json`) over Kenney.
>    - Swap the furniture in the `scenes/step-up/` room copies by editing the files. No writer calls.
>    - Check sizes and drop-to-ground.
> 3. **Dust specks** in the light beams (stills: still specks; clips: slow drift).
> 4. **Leftovers:**
>    - the saved history header in `web/index.html` line 148 (says 1 in 10 traced; the recorder at line 157 uses 25; make them match);
>    - `run-water-v6*.sh` flag name;
>    - the `/render/` page title (L-27; the file is `web/phone-test.html`);
>    - speed captions on the sheets.
> 5. Final render of the set into `after-C/`. Final sheets show **before vs after-C**. Run all tests and write `ROUND-C.md`
>    with one short line per scene in plain words, for Jaron.
>
> ### Your note (same shape every round)
> ```
> Round X - <model> - <start and end time> - usage before/after if you can see it
> Done (with commit ids):
> Review findings + fixes (Rounds B and C):
> Unrequested touches that add realism:
> Tests: hb-render 3/3 ... ; anything else run
> Speed (msPerSample, before -> after) for every test scene, effects off, and effects on:
> Not there yet / rough / not established:
> Render commands the orchestrator must run for me (only if my sandbox couldn't reach the card):
> For the next round: start here ...
> ```
>
> ### How this will be judged (the same list as at the top)
> 1. Visible realism of the before/after stills, on a phone screen.
> 2. Touches nobody asked for that add realism.
> 3. Nothing broken (the tests above; old scenes unchanged with the effects off).
> 4. Speed not made worse.
> 5. Honest notes on what's not there yet.

**How the orchestrator starts each round** (from the worktree; the same brief, plus one line saying which round):
- **Round A and Round C:** `claude -p --model claude-fable-5-2 --effort high "<brief> You are Round A."`
  - The Fable line comes from `agents/claude-code/TEAM-CALL.md`.
  - The orchestrator adds the permission flags it uses for build agents.
- **Round B:** `codex exec -m gpt-6.3-astra -c model_reasoning_effort=high -s workspace-write -C C:/Users/lilli/Projects/hb-render-stepup "<brief> You are Round B."`
  - This is the same setup as today's bunker run.
  - Always pass `-m`.
- **Between rounds:**
  1. Run any renders a round couldn't run.
  2. Check `nvidia-smi` and the clock.
  3. Log the round in `state/timeline.md`.

---

## 5. Not established

- What causes the red specks in the Vex dusk room.
- How much slower frames get with fog on, or with sharper textures. Whether bigger textures fit in the 8 GB card next to everything else.
- Whether Codex's `workspace-write` sandbox lets the render tool reach the graphics card and write the lock file (it lives outside the worktree).
- Which permission flags let a `claude -p` Fable round run renders without stopping.
- Whether the 101 Poly Haven furniture models come in the right sizes and load fast enough for room scenes.
- Whether Sapling trains on the graphics card after midnight, which would leave less render time before 2:38 AM.
- The proof count: 44/44 per the 12/10 timeline, but 43/43 in the saved output file (older run).
- Whether `/render/` is live today, and whether `/api/render-anything` answers or returns 503 (L-28; the notes conflict).
- Whether Astra 6.3's "3x more usage" holds on a long build (one 20-minute run measured).
- About the posts:
  - whether the forest and swamp were live pages or offline renders;
  - how the glitter face and crawlspace were made (splat or scan is a guess);
  - phone frame rates for every post except one forest demo;
  - whether the "Ashen" numbers are true (never independently checked).
- How long one newsroom frame would take (not part of this run).
- Whether the tap-an-object use means "draw what's behind it" as in **the next room** (a door opens onto new world) or **hidden from view** (the object removed).
  - The `kind` field and object numbers serve both.
  - A switch that hides one object during tracing would also cover the second meaning. Not built.

---

## Checker corrections (skeptic pass, 12/11, read-only; nothing rendered or run)

Checked against the hb-render source, the 12/11 report, `projects/doors-idea/README.md` and the 10 reference pictures.

**Changed in the text above (old -> new, why):**
1. "Overlay in `web/index.html` says '1 in 10 traced', recorder traces 1 in 25" -> the real mismatch is the saved history header
   (`web/index.html` line 148 `trackMod: o.trackMod || 10`) versus the recorder (line 157, 25); the probe lines 238-239 are 20 versus 25.
   Why: there is no overlay text saying "1 in 10". The overlay reads the header number (`trails-overlay.js` line 49). Fixed in section 3 item 8 and in Round C step 4.
2. "One flat texture per wall (NOTES round 10)" -> "one texture per room". Why: NOTES round 10 says "one texture per room".
3. "Owner bedroom walls read as moss" -> kept, now confirmed by looking at `out/owner-bedroom-r10.png`, with the cause: the scene's "plaster" wall loads
   Poly Haven `plaster_brick_01`. Why: the cause is a good first thing for Round B to fix.
4. Light list: added "point" (the code has rect, disc, point, spot, portal, sphere, mesh).
5. "663 scanned Poly Haven models are available" -> 663 listed, only 5 downloaded in the repo; the rest come from the web when a scene asks.
   Why: Round C's furniture swap needs downloads, which the brief didn't say.
6. "Room is 6 bare boxes" -> 6, or 9 with a window hole.
7. Curfew: `--ignore-curfew` also exists in `tools/clip.mjs` (lines 50, 104), and `HB_GPU_STOP_MINUTE` can move the lock's curfew start. Both are now named as forbidden.
8. Relay brief "The assets are in git, so the worktree has them" -> only partly true. `_owner-bedroom` and `_owner-restaurant` load 19 and 70 textures/models
   from dl.polyhaven.org at render time. A builder with no network can't render those two (Codex's `workspace-write` mode may block network: not established).
9. "`--necklace` flag name is old" -> still true, but `clip.mjs` accepts both names, so it is tidiness, not a bug.
10. "/render/ page title" -> the page is `web/phone-test.html` (`web/index.html`'s title is just "hb-render").
11. Added the Codex meter fact: 88% of the 5-hour window at 6:46 PM, reset due about 9:37 PM.

**Checked and found right (no change):**
- No fog, haze, bloom, vignette, colour grading, motion blur or dust anywhere in `src/` (searched). Post is denoise + exposure + ACES + sRGB (`post.wgsl` lines 1-2, 86).
- Writer's fog line is at `anything-writer.mjs` line 65. Light pick is uniform (`tracer.wgsl` 772-776). Curfew flag at `render.mjs` line 27, window 2:45-7:30, 85 C pause, lock path and `HB_GPU_LOCK`.
- `flattenMeshes` drops names (`mesh.js` 263-284). The tracer reads only the first corner's 4th value (material id, `tracer.wgsl` 119, 432), so the 4th values of the other two corners and all the normals' 4th values are free. BVH reorders triangles (`bvh.js` 112-118).
- gltf loader reads only POSITION, NORMAL, TEXCOORD_0 (`gltf.js` 132-135). Textures squeezed to 2048 (README line 279). Thin-lens depth of field exists; no motion blur; no cuts.
- About 1.04M triangles bottle scene (1,037,112) and 528k cabin (528,162). 101 furniture models (by category). Water 152k particles (README line 247).
- hb-core: smoke "has no renderer yet" is at `PROGRESS-animation.md` line 69; `libraries/physics-soft` exists; `prove.mjs` exists; `npm test` script matches the Git Bash line; `PROOF-OUTPUT.txt` says 43/43 and the 12/10 timeline says 44/44.
- All three hb-render test files exist, and none of them mentions the graphics card (so they probably run without it; not run by me). `tools/comparison_sheet.py` exists (PIL), though it makes hb-render vs Blender side by side, not before/after stacked.
- `codex exec -m gpt-6.3-astra` is valid with CLI 0.177.1 (`state/models.md` 5:07 PM). The Astra bunker run: 1% -> 44% of the 5-hour window in 20 min 10 s.
- Branch `step-up-2026-12-11` and folder `hb-render-stepup` don't exist yet (correct, the orchestrator creates them). Master is 63d1120; `hb-render-broadside` is on branch `codex-broadside` at 69b8e6d.
- Posts, from the pictures: akella forest (haze, light shafts, floating dust, 12/3, 36K views), Gianluca Lomarco cloth on dirt, the night racer with "47 FPS" and red tail lights, whiskey glass (amber, depth of field), MabraX sepia swamp mist, clone2k glitter face, crawlspace and brick window well. The snow cabin is the Image-Blaster demo image (`imageblaster-8.png`).
- Red specks in the Vex room are visible on the desk top in `out/vex-dusk-study-v3-yaw90.png`. The cause is still not established (a firefly clamp from Round 10 already exists, so it is not simply missing).

**Could not be verified from the saved references (stay "not established"):**
- The "rainy gas station" (a 11/24 @threejs post) and the "Ashen" numbers are not among the 10 saved pictures. Only the timeline names them (timeline 11/25 11:42 PM; INDEX 12/6). Treat any detail about them as secondhand.
- "Crawlspace and glitter face are splat/scan" is Jaron's reading; the research said who made what is mostly not established. GAPS already says "a guess".
- The glitter face is shown inside a browser window (a live page); that does not tell us how it was made.
- Sapling's use of the card after midnight, the news retrying until noon, and "two jobs froze the card before" come from other notes, not from the code.

**What the relay brief is missing:**
1. Network: see correction 8. Also the Poly Haven furniture swap (Round C) needs downloads; `tools/fetch-assets.mjs` exists, and the brief should say to use it (free, CC0) and credit in `ASSETS.md`, or to stay with the 5 models already on disk.
2. The 4:29 PM "clean comparison" rule in `state/models.md` (keep the first model's output off the repos until the second has run) is deliberately broken by a relay, because Jaron asked for them to work together. Worth one line so nobody thinks it was forgotten.
3. A stop rule for the clock: tell each round its hard stop (before 2:38 AM) and to commit and write the note when it arrives, not only "if you run out of usage".
4. Which sheet goes to Jaron's phone and how (`SendUserFile`, since file links don't open on his phone). The brief says the orchestrator sends it; fine, but name the file path pattern `out/step-up/sheets/<scene>.png`.
5. Speed numbers are noisy because the card is shared and warm: ask for 2 runs per scene, or note the card temperature, before calling a 5% change real.
6. A memory check for the sharper-texture item: say how to read GPU memory (`nvidia-smi`) and what counts as too much on the 8 GB card (a number).
7. The test scenes' own settings differ (bedroom.json is 1920x1080 at 2048 samples; owner scenes 64 samples; Vex 640x480 at 160). The brief's flags override them; say so, so "before" renders aren't mistaken for the scene defaults.
8. Where `ids.json` and the object-number picture are saved, and that `.stats.json` files in `out/step-up/` are committed (`out/_*` is ignored by git, other `out/` files are not).

## New references Jaron shared, Sat 12/12 7:12 AM (the bar he means)
- **Nick Smith (@mansfieldrv6), "My custom Ashen 3D Engine powered by the all new GPT Astra 6.3"** (the same Ashen engine
  whose 12/6 post started our hb-render "broadside" test): a sunlit farmhouse kitchen with a real-looking fruit bowl,
  "fully deformable soft objects" (fruit bursting into pulp and juice), a ghillie-suit sniper in real grass blades, a brass
  shell casing, a farmhouse with fences and trees. He says 9 min 12 s from prompt to output and his weekly limit didn't move.
  Note: it is his own engine doing the rendering; Astra wrote scenes for it.
- **Ziwen (@ziwenxu_), "Astra 6.3 can make this?"** (12/11 2:04 PM, 28K views): a photoreal stormy sea wall with a cliff-top
  castle, and a huge glass-roofed bath hall full of people. How it was made: not established.
- **Jaron's words:** "When I see looks like this.. graphics that have real blades of grass, objects look like it's a real real
  object... the only way we will ever get engagement is if things look appealing... what I expect with it being 2026 after
  seeing games have graphics like Skyrim, Battlefield and COD while I have this cream soft no texture look like Roblox."
- **For the relay:** this is the target look. HB Render is our engine in the same role as Ashen (an engine that renders,
  with an AI writing scenes for it), so the step-up should be judged against these.
- **Thomas Ricouard (@Dimillian), "Afterlight"** (12/12 4:05 AM, 130K views; live in a browser at
  ...piscine-des-ormes.openai.chatgpt.site): a photoreal derelict swimming hall and squat, golden-hour light leaking through
  broken windows, wet tiles, graffiti, rubble, a rusty van, walkable first person. Built with GPT-6.3 Astra in "a 3H persistent
  job with some steering". His tech list: Three.js only for the base (scene graph, camera, GPU buffers, draw calls); custom
  C++ path tracer that PRE-BAKES multi-bounce diffuse light into lightmaps + volumetric light probes; real-time sun shading,
  filtered cached soft shadows, screen-space ambient occlusion, ray-marched light shafts, planar reflections for water and wet
  tiles, HDR + tone mapping. Textures: generated with an image model (Imagen), then wear, tears and noise added in code. All 3D
  models made in code, "no blender or any other modeling tools". His prompt asked for "the most photorealistic, most
  impressive scene possible of global illumination with HDR... light leak through broken walls... very gritty and
  photorealistic... use as many sub agents as you want". His view: "proper lighting and materials is 80% of how you get a
  breathtaking picture."
