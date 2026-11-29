# Voyager episode "One Light-Day Home" (Science, sister of Pioneer 8.11) - production contract for stage 2 (Claude Code, 11/28/2026)

Jaron approved the plan 5:59 PM Sat 11/28/2026 ("The episode is a go"). Stage 1 (this folder) is done: script, two Codex fact-check passes, voices, clock. Stage 2 = scenes. Same shape as pioneer-episode/PRODUCTION.md.

## Fixed inputs (do not change)
- `script.json` - 15 scenes (text = captions; "say" = how the voice reads numbers). Source of truth is `make_script.py` (edit there, re-run). `SCRIPT-READ.md` = the same, readable.
- `voices/NN_LL_<who>.wav` - every line, already voiced (Joe = Kokoro am_onyx + studio chain, Vex = show eSpeak chain), with the exact Voice Studio settings Pioneer used (`voices/pioneer-settings.json`). NN = scene index 0-14, LL = line index. Re-voice: delete the changed wav(s), run `run_voices.ps1` (CPU only; Vex keeps unchanged lines, Joe redoes all).
- `timeline.json` - THE CLOCK. Every scene's start/end (seconds and frames f0..f1 at 24 fps) and every line's start/dur/f0/frames. **Total 450.6 s (7:30), 10,815 frames.** `voices/dialogue.wav` = all lines on that clock (48 kHz mono).
- Scene places: **studio** = s01 s02 s10 s15; **space** = s03 s05 s07 s12 s14; **board** = s04 s06 s08 s09 s11 s13 (boards are Claude's, drawn in Pillow, like pioneer-episode/boards.py).

| scene | place | frames f0-f1 | length |
|---|---|---|---|
| s01 | studio | 0-1049 | 43.7 s |
| s02 | studio | 1049-1444 | 16.5 s |
| s03 | space | 1444-2127 | 28.5 s |
| s04 | board | 2127-2759 | 26.3 s |
| s05 | space | 2759-3224 | 19.4 s |
| s06 | board | 3224-4124 | 37.5 s |
| s07 | space | 4124-4955 | 34.6 s |
| s08 | board | 4955-5733 | 32.4 s |
| s09 | board | 5733-6576 | 35.1 s |
| s10 | studio | 6576-7056 | 20.0 s |
| s11 | board | 7056-7639 | 24.3 s |
| s12 | space | 7639-8587 | 39.5 s |
| s13 | board | 8587-9620 | 43.1 s |
| s14 | space | 9620-9961 | 14.2 s |
| s15 | studio | 9961-10815 | 35.6 s |

## Who does what
- **Studio scenes (s01, s02, s10, s15): reuse the Joe/Vex rig from Pioneer** (pioneer-episode/movement/plan.py, build_test.py, mux.py; pioneer-episode/studio/build_studio.py, run_studio.ps1, make_atlas.py). s02 is the same walk-and-talk to the parking lot as Pioneer s02 (motion_s02.json), with a NEW roof dish on the truck. s15: truck in the window, dish intact this time.
- **Space scenes (s03, s05, s07, s12, s14): space builder agent.** Reuse the Pioneer live truck (pioneer-episode/space/meshes/truck.glb, roofdish.glb, sky.glb) and the space build approach (space/plan.py, build.py, overlay.py). NEW: a correct Voyager 1 model (rules below). Levels/assets under /Game/Voyager/.
- **Boards, source cards, captions, music bed, end card, final mix, vertical cut, verify_voice, publish: Claude (orchestrator).**

## Output each builder delivers, per scene
- `renders/<id>.mp4`: 1920x1080, 24 fps, H.264 (crf <= 18), NO audio, exactly (f1 - f0) frames for that scene in timeline.json. Frame 0 of the file = frame f0 of the episode.
- Lip-sync / Vex mouth light lines up with the line timings in timeline.json (line f0 minus scene f0 = local frame).
- Keep the bottom ~22% of the frame free of anything important (captions + source card go there).
- `renders/<id>.txt`: one paragraph - what is shown, what is an illustration vs to scale, known weak spots.

## Unreal: ONE editor at a time (8 GB card)
- Lock file `UNREAL.lock` in THIS folder, same rules as Pioneer: create it exclusively with your name + time; if it exists and is younger than 90 min, wait and retry; delete it when your Unreal process exits. Never kill someone else's Unreal.
- **GPU window: nothing touches the GPU between 2:38 AM and 8:00 AM** (the daily news render). Finish or stop before 2:38 AM.
- Don't edit the daily news pipeline files (news_studio.py, episode_render.py, run_rendered_news.ps1); build on top of them in this folder.
- Unreal project: C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject (UE 5.8).
- No commits, no pushes, no posting. Claude publishes.

## Voyager 1 look rules (space scenes)
Match NASA's public-domain Voyager pictures (science.nasa.gov/mission/voyager/) for colours and layout.
- **Body (bus): ten-sided box** ("like a large ten-sided box"; bays numbered 1-10). Source: NASA, science.nasa.gov/mission/voyager/spacecraft/.
- **High-gain dish: 3.7 m across** (12.1 ft), white, on top of the bus, always pointed at Earth (the small blue dot). Source: NASA spacecraft page ("3.7 meter high-gain antenna"); PBS The Farthest, "Voyager's scientific toolkit".
- **Three RTGs, end to end, on their own deployable boom** (the "smaller boom", below the magnetometer boom side). They are plutonium-238 power units; no glow in normal views. Source: NASA spacecraft page ("mounted in tandem (end-to-end) on a deployable boom"); PBS.
- **Magnetometer boom: about 13 m long**, very thin, a sensor at about 7 m and one at the tip. Source: JPL technical report on NTRS (ntrs.nasa.gov/citations/19790013187: 13 m Astromast, sensors at 7 m and 13 m); PBS gives 43 ft (about 13 m).
- **Science boom on the opposite side from the magnetometer boom, with the scan platform at its end** (cameras and other optical instruments). The cameras have been OFF since 1990, so no moving scan platform. Source: PBS; NASA instrument table ("Where are Voyager 1 and 2 now").
- **Two long thin radio / plasma wave antennas, about 10 m each (32 ft), forming a "V" at right angles.** Source: NASA spacecraft page (the "V"); PBS (32 ft). Length is press-level (PBS), keep it about right.
- **Golden Record: gold-plated disc in its cover, mounted on the outside of the bus.** 30 cm across (NASA Voyager 1 page). Exact bay not confirmed in our sources: match a NASA photo.
- **Not to scale:** distances, the Sun, Earth, the Canberra dish, the truck next to Voyager. Label s07 and s12 signal views as illustrations.
- **s12 rules (HARD, from Jaron):** the 2026 signal is a smooth steady tone with NO data. Never show ones and zeros or any repeating pattern in s12 (that belongs ONLY to the 2023 board, s08). No sparks, smoke, damage, warning lights or anything that suggests WHY it stopped; the cause is not known. The Voyager model looks normal and healthy.
- s03 board says the 2026 data problem is Voyager 1 only; Voyager 2 is not shown in space scenes.

## Board rules (Claude)
- Every board carries its source card (source field in script.json). Every date on screen has its year.
- s08 and s09 carry a big "2023" / "2023-2024" stamp; s11 and s12 carry "2026". The ones-and-zeros art appears only on s08.
