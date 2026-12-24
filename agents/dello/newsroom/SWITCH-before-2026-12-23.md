# How the news would run without Unreal (written Wed 12/23/2026, 1:37 AM by Dello)
**Jaron picks the switch day. Nothing here is turned on.** Where the old night rules are written: `projects/news-show/IF-WE-DROP-UNREAL.md`.

## The night, step by step
Same as now up to "plan done" in `run_rendered_news.ps1` (script, Vex's voice, Joe's voice, plan, wall pictures). Then, instead of Unreal:
1. **Build the day** (about 1 minute): `<voices venv python> agents/dello/newsroom-full/build/day.py C:/Users/lilli/Projects/necklace-unreal/NewsAudio/<date> <day folder>`
2. **Film the plain video**: start `newsroom/build/serve91.mjs`, then `node newsroom/build/episode.mjs <Ep_date.mp4> 0 0 <day folder on the server> <NewsAudio/date>/episode.wav`. About 4 minutes with `BIG=1 SS=1.5`; about 15 on the Intel graphics (estimated from a 20 second test). `BIG=1` uses the NVIDIA card, `SS=1.5` draws larger and shrinks it for cleaner edges. In Git Bash set `MSYS_NO_PATHCONV=1`.
3. **Everything after that stays as it is**: poster, `make_vertical.py`, `publish_video.py`. The file has the same shape as the Unreal one: 1920x1080, 24 a second, no words on it.
4. **New:** upload the day folder and add `drawn` (its address) and `timing` to that day's entry in `news-video/index.json`.
The page needs `newsroom-full/real-page.patch` (and the two small ones beside it) once, before the first drawn day.

## Before the first real night
- [ ] The whole show watched on Jaron's real iPhone (heat, battery, memory).
- [ ] `day.py` and `episode.mjs` run by the nightly script itself on a normal morning, next to the Unreal show, for a day or two.
- [x] A stop rule: missing files, a device that can't draw, or a studio that fails three times all play the finished video instead (tested 12/23, in `real-page.patch`).
- [ ] Poster picture made from the drawn show, so Joe looks the same everywhere.
- [ ] Old night rules changed everywhere on the same day.
