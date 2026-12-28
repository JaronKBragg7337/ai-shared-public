# Near and Far, every morning (since Sun Dec 27, 2026)
Jaron's yes was Dec 25, 9:26 AM. Private: hidden from search, nothing links to it, the door on the news page stays off until Jaron says.
- **Newest show:** https://www.heartbeatobservatory.com/news/near-and-far/ . Older days: "Other days" under the stories, or `?show=2026-12-27`.
- **Runs by itself:** Windows task "HB Near and Far", 4:35 AM. It waits until the Vex and Joe show is PUBLISHED (8:15 at the latest) and never touches it.
- **Log:** `out/daily.log`. A mail goes to Claude every day: up, or which step stopped it and why. If it stops, the last good show stays up.
- **Off switch:** disable the task "HB Near and Far".

## The steps (`build/daily.py`)
1. `prep.py`: four towns from `watch/local/<date>.json` (school = ok only), wire headlines through the same filter, feeds that were down, last week's stories, corrections.
2. `write.py`: Claude Sonnet 5.6 writes in an empty folder outside AI-Shared (so nothing private can leak in). Then two checks:
   the machine gate (`gate_test.py` proves it stops bad scripts) and **Codex Luna as a careful teacher** with every source page in hand.
   Problems go back to the writer up to five times. A story that still has a problem is cut. Unchecked scripts never go out.
3. `voice.py` (on the processor, not the graphics card), `lips.py`, `direct.py`, `map.py`, `day_art.mjs` + `day_pack.py`, `music.py`.
4. `play.mjs` opens the page like a phone. Only if that passes: `push_day.sh` puts it up from its own small copy of the site (`Projects/hb-site-near-and-far`).

About 5 minutes to write and check, 6 to make, 3 to go live.
## Pictures
`scenes.mjs` holds 34 places and 163 things in the show's paper style. The writer only names them. `node day_art.mjs --sheet places|things` shows them all.
Missing something the stories need? Draw it there once and every later day can use it.
## Corrections
Add `{"about": "<date of the wrong show>", "text": "..."}` to `show/corrections.json`. The next show reads it on air and the page lists it.
## By hand
`python build/daily.py 2026-12-27 --now` (add `--no-push` to only make it). Delete nothing: to redo a script, move `show/<date>.json` and the TEMP copy aside.
## Not solved yet
- Each day adds about 6.5 MB to the site's repo (2.3 GB a year). Fine for weeks of trying it out; needs a real home before it runs for good.
- Nobody has listened to a daily show yet, or tried one on a real iPhone, Chromebook or classroom TV.
- The hall outside the studio and the windows show winter all year.
