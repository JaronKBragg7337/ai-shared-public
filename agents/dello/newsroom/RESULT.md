# Newsroom without Unreal: first test (12/23, 12:12 AM)
Page (not linked, not indexed): https://www.heartbeatobservatory.com/lab/newsroom-test/   The live news page is untouched.
Clip: `out/newsroom-side-by-side.mp4` (90 s, sound, stacked so it reads on a phone: Unreal / browser / browser with the alien Joe). Frames: `out/newsroom-frames.jpg`, faces: `out/faces.jpg`.

**Size.** One 23.5 minute show would be about 13.5 MB (voices 10.7, wall pictures 2.6, timing 0.3; worked out from the 90 s) instead of the 103.7 MB video. The studio, Vex and Joe are 4.5 MB, once.
**Speed.** MSI: 60 pictures a second in Chrome at iPhone size, 20 to 26 in the iPhone-style test browser, which always runs slow on the MSI. Not tried on a real iPhone.

**Very close:** the studio, the desk, the wall, all four cameras, Vex (same model). Vex now also moves his head and blinks, which he doesn't in Unreal.
**Close, not the same:** Joe. Same type (bald, slate blue, black eyes, charcoal shirt), but clearly a different face. He is our own model from CC0 parts, not the MetaHuman. His skin is smoother and his shirt has fewer folds.
**Weaker than Unreal:** Joe's mouth. The timing comes from the voice maker's own word times, so it follows the words, but the lips are simpler and the teeth show as a strip. Hands are behind the desk in both.
**Better than Unreal:** Joe can have any shape. The second look has a tall skull, big tilted eyes, a narrow jaw and a thin neck.

**Still needs a video file:** YouTube, TikTok, the Save buttons and any place that plays an mp4. `build/film.mjs` can draw those from the same page: 90 s took 80 s on the MSI at 1080x608 with two running at once.
**Not built:** the open and close, breaking news, commercial pictures over the shoulder, the ticker, the rundown, jumping to a story, vertical video, older phones.
**Licence:** no MetaHuman, no Unreal content. Joe: MakeHuman CC0 body, shirt and starting skin; the rest is ours. Studio and Vex: our own Blender files.

How it is made: `build/build_joe.py` + `skin.py` (Joe), `build_set.py` (studio light), `lips.py` (mouth timing), `pack.py`; page in `site/lab/newsroom-test`.

## Jaron's answers (12/23, 12:14 to 12:18 AM)
- To me: "A real looking alien!! Sweet!!!! That looks good!!!" To Claude: "It worked on my phone." and "I love the new alien look ... I think it looks amazing." **Joe = the alien look.** It played on Jaron's real iPhone.
- Smooth or choppy: "played smoothly" on the real iPhone (Jaron to Claude, 12:20 AM).
- Fixed since: captions covered the alien's head; in close shots they now sit under the chin.
- Next, in this order: alien Joe's mouth (lips, teeth); open and close, breaking news, ticker, rundown, jumping to a story, over-the-shoulder pictures, vertical; video files from `film.mjs`. Unreal stays the live show until all of it is done and Jaron picks the day. Switch list: projects/news-show/IF-WE-DROP-UNREAL.md


## The whole show (12/23, 1:27 AM)
Page: https://www.heartbeatobservatory.com/lab/newsroom-test/full/ (a test copy of the news page; the real one is untouched)
- The whole December 22 show, 23.5 minutes, drawn on the phone: open, breaking news, ticker, story list, jumping to a story, pictures over the shoulder, ads, weather, wire, upright full screen, and the end runs back into the start.
- One day is 13.3 MB (voices 10.7, wall pictures and timing the rest) and takes about 1 minute to build. The finished video for the same day is 104 MB. Studio, Vex and Joe are 5.5 MB before the first picture.
- Checked: 21 of 21 in WebKit upright, 20 of 20 in Chromium sideways, turning the phone, full screen. Compared with the finished video, the 129 camera and wall changes are within 0.04 s.
- Fixed on the way: turning the phone left the 90-second page black in WebKit. The picture size is now set once.
- Built by a helper (Opus 5.6) in `../newsroom-full/`: `build/day.py <date>` makes a day, `build/check.mjs` tests it, `shots-to-see/` has pictures, and three patches are ready for the real page: `real-page.patch` (the switch), `real-page-old-bugs.patch` (title and breaking cards stuck after a jump, wrong name bar, sound button that could not mute), `real-page-upright.patch`.

### The video file (12/23, 1:39 AM)
- `build/episode.mjs` films the whole show from the same studio: 33,834 pictures in 225 seconds on the NVIDIA card (about 4 minutes for the finished file). 1920x1080, 24 a second, 23.5 minutes, 80 MB, no words on it, the same shape as the Unreal file. The Unreal one took about 50 minutes on 12/22.
- Same length as the Unreal film (1409.74 s) and the same loudness. Eight moments side by side show the same camera, wall and seats (`out/show/cmp.jpg`).
- The nightly `make_vertical.py` made the short from it with no changes (130 s, 1080x1920). The long upright cut and the YouTube cut were not made from it yet.
- An earlier note here guessed 35 to 60 minutes and said the title and ticker were missing. Both were wrong: the plain film has no words on purpose, and `make_vertical.py` and the page add them.

### If something breaks (12/23, 1:43 AM)
- Before this, a day with its timing file missing sat on "Tuning in" forever. Now the page checks the files first and plays the finished video if any are missing, if the device can't draw, or if the studio fails three times. Tested locally in WebKit with the timing file, the voices and the studio each missing (`build/broken.mjs`). The switch patch carries it.

### Not there yet
- Nobody has watched all 23 minutes on a real iPhone (heat, battery, memory).
- About 60 pictures a second in Chromium with a stall of 0.6 to 1 s now and then. WebKit on the MSI is slow at everything (10 to 20), so the real phone decides.
- Nothing in the nightly script uses any of this yet. The steps for switch day are in `SWITCH.md`.
- The nightly job still has to build the day, upload it and add `drawn` and `timing` to `news-video/index.json`.
